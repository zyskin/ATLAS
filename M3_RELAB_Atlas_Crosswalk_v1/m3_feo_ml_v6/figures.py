#!/usr/bin/env python3
"""Paper figures beyond the per-run scatter sets (external Adams test, Is/FeO
augmentation, mineral-type confusion matrices, FeO-from-type scatters).
Writes PNGs to results/figures/."""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .common import GROUP, RESULTS
from .plots import limits, scatter

FIG = RESULTS / "figures"


def frame(d, gcol, ycol):
    d = d.dropna(subset=[ycol, "prediction"])
    a = d.groupby(gcol).agg(y=(ycol, "mean"), p=("prediction", "mean"))
    a["scope"] = "other"
    return a


def panel_figure(frames, titles, unit, path, lim=None, ncol=3):
    lim = lim or limits(frames, None)
    nr = int(np.ceil(len(frames) / ncol))
    fig, axes = plt.subplots(nr, ncol, figsize=(4.2 * ncol, 4.4 * nr), dpi=150, squeeze=False)
    for i, (f, t) in enumerate(zip(frames, titles)):
        scatter(axes.flat[i], f, t, unit, lim, show_legend=False)
    for j in range(len(frames), nr * ncol):
        axes.flat[j].axis("off")
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def external():
    for tgt, ycol, unit, panels in [
        ("feo", "literature_feo_wt_percent", "FeO (wt.%)",
         [("committee_mean", "logit"), ("random_forest", "logit"), ("gp_ard", "logit"),
          ("kumar_published_power_principal", "published"), ("lucey_published_atan2_2pi", "published"),
          ("lucey_refit_bounded", "refit")]),
        ("is_feo", "literature_is_over_feo", "Is/FeO",
         [("knn", "logit"), ("svr_rbf", "logit"), ("random_forest", "logit"),
          ("lucey_omat_refit_origin", "refit"), ("kumar_omat_refit_origin", "refit"), ("gp_ard", "logit")])]:
        d = pd.read_csv(RESULTS / "external_adams" / tgt / "adams_external_predictions.csv.gz")
        fr = [frame(d[(d.method == m) & (d.link == l)], "sample_key", ycol) for m, l in panels]
        panel_figure(fr, [f"Adams external: {m} [{l}]" for m, l in panels], unit,
                     FIG / f"adams_external_{tgt}.png", lim=(-2, 26) if tgt == "feo" else None)


def augmented():
    d = pd.read_csv(RESULTS / "regression" / "is_feo_adams_augmented" / "oof_predictions.csv.gz")
    d = d[d["repeat"] == 0]
    panels, titles = [], []
    for m, l in [("svr_rbf", "logit"), ("knn", "logit"), ("kernel_ridge_rbf", "logit")]:
        for src in ("relab", "adams"):
            s = d[(d.method == m) & (d.link == l) & (d.source == src)]
            panels.append(frame(s, GROUP, "is_feo_mean")); titles.append(f"{m} [{l}], RELAB+Adams CV\nscored on {src}")
    panel_figure(panels, titles, "Is/FeO", FIG / "is_feo_adams_augmented.png", ncol=2)


def confusion():
    import matplotlib.colors as mc
    cmap = mc.LinearSegmentedColormap.from_list("blue", ["#ffffff", "#cce3fd", "#84b9f3", "#257de0", "#0e3d7e"])
    names = ["legacy_rules_v1", "optimized_rules", "random_forest_shape"]
    fig, axes = plt.subplots(1, 3, figsize=(17, 5.6), dpi=150)
    for ax, n in zip(axes, names):
        cm = pd.read_csv(RESULTS / "mineral_types" / f"confusion_{n}.csv", index_col=0)
        rown = cm.div(cm.sum(axis=1), axis=0)
        ax.imshow(rown.to_numpy(), cmap=cmap, vmin=0, vmax=1)
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                v = cm.iat[i, j]
                if v:
                    ax.text(j, i, str(v), ha="center", va="center", fontsize=7,
                            color="white" if rown.iat[i, j] > 0.55 else "#191919")
        ax.set_xticks(range(cm.shape[1])); ax.set_xticklabels(cm.columns, rotation=45, ha="right", fontsize=8)
        ax.set_yticks(range(cm.shape[0])); ax.set_yticklabels(cm.index, fontsize=8)
        ax.set_xlabel("predicted type", fontsize=9); ax.set_ylabel("metadata type", fontsize=9)
        ax.set_title(n.replace("_", " ") + " (repeat 0, held-out parents)", fontsize=10)
    fig.tight_layout(); fig.savefig(FIG / "mineral_type_confusion.png"); plt.close(fig)


def feo_by_type():
    d = pd.read_csv(RESULTS / "mineral_types" / "feo_by_type_oof.csv.gz")
    d = d[d["repeat"] == 0]
    panels = ["random_forest_shape+type_literature", "random_forest_shape+soft_literature",
              "optimized_rules+type_literature", "legacy_rules_v1+type_literature",
              "oracle_true_type+type_literature", "oracle_true_type+type_empirical"]
    fr = [frame(d[d.method == m], GROUP, "feo_clean") for m in panels]
    panel_figure(fr, panels, "FeO (wt.%)", FIG / "feo_from_mineral_type.png", lim=(-2, 30))


def main():
    FIG.mkdir(parents=True, exist_ok=True)
    external(); augmented(); confusion(); feo_by_type()
    print("figures in", FIG)


if __name__ == "__main__":
    main()
