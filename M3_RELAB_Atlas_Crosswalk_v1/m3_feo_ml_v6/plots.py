#!/usr/bin/env python3
"""Truth-versus-held-out-prediction scatter plots (Apollo-parent means).

  python -m m3_feo_ml_v6.plots --run results/regression/feo --repeat 0
writes one PNG per method into <run>/scatter/ and a multi-panel comparison
figure <run>/scatter_comparison.png (best ML models vs Lucey/Kumar).
"""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .common import GROUP, regression_metrics

SCOPE_STYLE = {  # categorical slots 1-3 of the validated reference palette
    "exact_relab_association_only": ("#257de0", "o", "exact RELAB chemistry"),
    "mixed_exact_and_parent": ("#f47230", "s", "exact + parent chemistry"),
    "parent_level_only": ("#00b894", "^", "parent-level chemistry"),
    "other": ("#666666", "D", "Is/FeO only / other"),
}
TEXT = "#191919"; GRID = "#e6e6e6"

LABELS = {"feo_wt_percent_mean": "FeO (wt.%)", "feo_clean": "FeO (wt.%)",
          "feo_direct_wt_percent_mean": "FeO (wt.%)", "is_feo_mean": "Is/FeO",
          "literature_feo_wt_percent": "FeO (wt.%)", "literature_is_over_feo": "Is/FeO"}


def parent_frame(d, ycol):
    d = d.dropna(subset=[ycol, "prediction"])
    agg = d.groupby(GROUP).agg(y=(ycol, "mean"), p=("prediction", "mean"),
                               scope=("feo_target_scope", lambda s: s.mode().iat[0] if s.notna().any() else "other"))
    agg["scope"] = agg["scope"].where(agg["scope"].isin(SCOPE_STYLE), "other")
    return agg


def scatter(ax, agg, title, unit, lim, n_total=None, show_legend=True):
    m = regression_metrics(agg["y"], agg["p"])
    ax.axhspan(lim[0], 0, color="#fde3e3", zorder=0, lw=0)  # inadmissible region (< 0)
    ax.plot(lim, lim, color="#999999", lw=1.2, ls="--", zorder=1)
    for sc, (col, mk, lab) in SCOPE_STYLE.items():
        s = agg[agg["scope"] == sc]
        if len(s):
            ax.scatter(s["y"], s["p"], s=30, c=col, marker=mk, edgecolors="white", linewidths=0.8,
                       label=f"{lab} ({len(s)})", zorder=3)
    ax.set_xlim(lim); ax.set_ylim(lim); ax.set_aspect("equal")
    ax.grid(color=GRID, lw=0.6); ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    cov = f"{m['n']}" + (f"/{n_total}" if n_total and n_total != m["n"] else "")
    ax.set_title(f"{title}\nparents={cov}  MAE={m['mae']:.2f}  RMSE={m['rmse']:.2f}  R²={m['r2']:.2f}",
                 fontsize=9, color=TEXT)
    ax.set_xlabel(f"Ground truth {unit}", fontsize=9, color=TEXT)
    ax.set_ylabel(f"Held-out prediction {unit}", fontsize=9, color=TEXT)
    ax.tick_params(labelsize=8, colors="#666666")
    n_out = int((agg["p"] < 0).sum())
    n_off = int((agg["p"] > lim[1]).sum() + (agg["p"] < lim[0]).sum())
    msg = [f"{n_out} parent(s) < 0"] if n_out else []
    if n_off:
        msg.append(f"{n_off} off-scale (max {agg['p'].max():.0f})")
    if msg:
        ax.text(0.97, 0.03, "; ".join(msg), transform=ax.transAxes, ha="right", fontsize=8, color="#dc3c3d")
    if show_legend:
        ax.legend(fontsize=7, frameon=False, loc="upper left")
    return m


def limits(frames, ycol):
    lo = min(min(f["y"].min(), f["p"].min()) for f in frames)
    hi = max(max(f["y"].max(), f["p"].max()) for f in frames)
    lo = min(lo, 0) - 0.03 * (hi - lo); hi = hi + 0.03 * (hi - lo)
    return (lo, hi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--repeat", type=int, default=0)
    ap.add_argument("--panels", nargs="*", default=None, help="method|link for the comparison figure")
    ap.add_argument("--clip-view", type=float, nargs=2, default=None, help="fixed axis limits")
    ap.add_argument("--out", type=Path, default=None, help="comparison figure path (default <run>/scatter_comparison.png)")
    ap.add_argument("--ncol", type=int, default=3)
    ap.add_argument("--no-singles", action="store_true")
    a = ap.parse_args()
    run = Path(a.run)
    oof = pd.read_csv(run / "oof_predictions.csv.gz")
    met = pd.read_csv(run / "metrics_by_run.csv")
    ycol = [c for c in oof.columns if c in LABELS][0]
    unit = LABELS[ycol]
    oof = oof[oof["repeat"] == a.repeat]
    n_total = oof[GROUP][oof[ycol].notna()].nunique()
    out = run / "scatter"; out.mkdir(exist_ok=True)
    for (meth, link), d in ([] if a.no_singles else oof.groupby(["method", "link"])):
        agg = parent_frame(d, ycol)
        if agg.empty:
            continue
        fig, ax = plt.subplots(figsize=(4.6, 4.8), dpi=100)
        lim = tuple(a.clip_view) if a.clip_view else limits([agg], ycol)
        scatter(ax, agg, f"{meth} [{link}]", unit, lim, n_total)
        fig.tight_layout(); fig.savefig(out / f"{meth}__{link}.png"); plt.close(fig)
    # comparison figure
    if a.panels:
        panels = [tuple(p.split("|")) for p in a.panels]
    else:
        mm = met[(met["repeat"] == a.repeat) & met["parent_mae"].notna()]
        ml = mm[~mm["link"].isin(["published", "refit", "none"])].nsmallest(3, "parent_mae")
        panels = [(r.method, r.link) for r in ml.itertuples()]
        base = mm[mm["link"].isin(["published", "refit"])].nsmallest(3, "parent_mae")
        panels += [(r.method, r.link) for r in base.itertuples()]
    frames = [parent_frame(oof[(oof["method"] == m) & (oof["link"] == l)], ycol) for m, l in panels]
    lim = tuple(a.clip_view) if a.clip_view else limits(frames, ycol)
    nc = a.ncol; nr = int(np.ceil(len(panels) / nc))
    fig, axes = plt.subplots(nr, nc, figsize=(4.2 * nc, 4.4 * nr), dpi=150, squeeze=False)
    for i, ((m, l), f) in enumerate(zip(panels, frames)):
        scatter(axes.flat[i], f, f"{m} [{l}]", unit, lim, n_total, show_legend=(i == 0))
    for j in range(len(panels), nr * nc):
        axes.flat[j].axis("off")
    target = a.out or (run / "scatter_comparison.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout(); fig.savefig(target); plt.close(fig)
    print("wrote", target)


if __name__ == "__main__":
    main()
