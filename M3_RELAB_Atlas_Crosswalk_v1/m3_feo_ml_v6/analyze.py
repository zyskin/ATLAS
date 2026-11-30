#!/usr/bin/env python3
"""Aggregate a regression run: repeat-averaged ranking, parent-bootstrap CIs, and
paired comparisons against Lucey/Kumar on exactly matched parents.

  python -m m3_feo_ml_v6.analyze --run results/regression/feo
writes <run>/SUMMARY.csv, <run>/paired_vs_baselines.csv and <run>/SUMMARY.md
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from .common import GROUP, bootstrap_mae_ci, paired_bootstrap, parent_table

PLAUSIBLE = {"feo": 30.0, "is_feo": 120.0}  # parent-mean predictions above this are lunar-implausible
BASELINE_LINKS = {"published", "refit", "none"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    a = ap.parse_args()
    run = Path(a.run)
    met = pd.read_csv(run / "metrics_by_run.csv")
    oof = pd.read_csv(run / "oof_predictions.csv.gz")
    ycol = [c for c in oof.columns if c in ("feo_wt_percent_mean", "feo_clean", "feo_direct_wt_percent_mean",
                                           "is_feo_mean")][0]
    kind = "is_feo" if ycol == "is_feo_mean" else "feo"
    met = met[met["parent_mae"].notna()]
    agg = met.groupby(["method", "link"]).agg(
        n_parents=("n_parents", "first"), repeats=("repeat", "nunique"),
        parent_mae=("parent_mae", "mean"), parent_mae_sd=("parent_mae", "std"),
        parent_rmse=("parent_rmse", "mean"), parent_r2=("parent_r2", "mean"),
        parent_bias=("parent_bias", "mean"), parent_slope=("parent_slope", "mean"),
        spectrum_pred_min=("pred_min", "min"), spectrum_pred_max=("pred_max", "max"),
        n_negative_spectra=("n_negative", "max"), coverage=("coverage", "mean")).reset_index()
    ci_lo, ci_hi, implaus = [], [], []
    for r in agg.itertuples():
        d = oof[(oof["method"] == r.method) & (oof["link"] == r.link) & (oof["repeat"] == 0)]
        if d.empty:
            d = oof[(oof["method"] == r.method) & (oof["link"] == r.link)]
        lo, hi = bootstrap_mae_ci(d[GROUP], d[ycol], d["prediction"])
        t = parent_table(d[GROUP], d[ycol], d["prediction"])
        ci_lo.append(lo); ci_hi.append(hi)
        implaus.append(int(((t["p"] < 0) | (t["p"] > PLAUSIBLE[kind])).sum()))
    agg["mae_ci95_lo_rep0"] = ci_lo; agg["mae_ci95_hi_rep0"] = ci_hi
    agg[f"parents_outside_0_{int(PLAUSIBLE[kind])}"] = implaus
    agg = agg.sort_values("parent_mae")
    agg.to_csv(run / "SUMMARY.csv", index=False)

    # paired comparisons on matched parents: each ML model vs each baseline (repeat-averaged predictions)
    keyed = oof.assign(row=oof.groupby(["method", "link", "repeat"]).cumcount())
    avg = keyed.groupby(["method", "link", "row"]).agg(g=(GROUP, "first"), y=(ycol, "first"),
                                                         p=("prediction", "mean")).reset_index()
    ml = agg[~agg["link"].isin(BASELINE_LINKS)].head(8)
    bases = agg[agg["link"].isin({"published", "refit"})]
    rows = []
    for m in ml.itertuples():
        A = avg[(avg["method"] == m.method) & (avg["link"] == m.link)].set_index("row")
        for b in bases.itertuples():
            Bt = avg[(avg["method"] == b.method) & (avg["link"] == b.link)].set_index("row")
            res = paired_bootstrap(A["g"].to_numpy(), A["y"].to_numpy(), A["p"].to_numpy(),
                                   Bt["p"].reindex(A.index).to_numpy())
            rows.append(dict(model=f"{m.method}[{m.link}]", baseline=f"{b.method}[{b.link}]", **res))
    pv = pd.DataFrame(rows)
    pv.to_csv(run / "paired_vs_baselines.csv", index=False)

    cols = ["method", "link", "n_parents", "parent_mae", "parent_mae_sd", "mae_ci95_lo_rep0", "mae_ci95_hi_rep0",
            "parent_rmse", "parent_r2", "spectrum_pred_min", "spectrum_pred_max",
            f"parents_outside_0_{int(PLAUSIBLE[kind])}", "coverage"]
    lines = [f"# {run.name}: repeat-averaged parent-level metrics ({ycol})", "",
             agg[cols].round(3).to_markdown(index=False), "",
             "## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)",
             "", pv.round(3).to_markdown(index=False) if len(pv) else "(none)"]
    (run / "SUMMARY.md").write_text("\n".join(lines))
    pd.set_option("display.width", 220)
    print(agg[cols].head(25).round(3).to_string(index=False))
    if len(pv):
        print(pv[pv["baseline"].str.contains("kumar_published_power_principal|lucey_refit_bounded|lucey_published_atan2")]
              .round(3).to_string(index=False))


if __name__ == "__main__":
    main()
