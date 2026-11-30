#!/usr/bin/env python3
"""External (Adams) tests and the Adams-augmented Is/FeO experiment.

1. ``--mode external``: models are tuned/fitted on ALL RELAB ground-truth spectra
   (inner grouped CV for hyper-parameters) and applied unchanged to the 93 Adams
   spectra with full M3 coverage.  Truth = Bhatt (2012) literature FeO, Is/FeO.
   Lucey/Kumar published formulas are evaluated on the same Adams spectra, and the
   recalibrated plane models are fitted on all RELAB.  This is a laboratory-shift
   test (different instrument era, preparation, calibration) -- the closest
   Apollo-only analogue of moving to orbital M3 data.

2. ``--mode augment`` (Is/FeO only): Adams spectra are added to the RELAB Is/FeO
   training data, with groups unified by Apollo sample number, and the nested
   grouped CV is repeated; metrics are reported separately for RELAB parents and
   for Adams samples.  This is a clearly-labelled sensitivity experiment: Bhatt
   chemistry is not merged into the RELAB ground truth.
"""
from __future__ import annotations

import argparse
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
from joblib import Parallel, delayed

from . import baselines as B
from .common import BAND_COLUMNS, GROUP, RESULTS, parent_metrics, parent_weights
from .features import design_matrix, feature_table
from .links import LinkedRegressor
from .models import COMMITTEE, model_zoo
from .run_regression import CAPS, load_frame, run_one, summarize, tune_and_fit

ADAMS_TRUTH = {"feo": "literature_feo_wt_percent", "feo_clean": "literature_feo_wt_percent",
               "is_feo": "literature_is_over_feo"}


def load_adams():
    a = pd.read_csv(RESULTS / "adams" / "adams_m3_spectra.csv")
    a = a[a[BAND_COLUMNS].notna().all(axis=1)].reset_index(drop=True)
    F = feature_table(a[BAND_COLUMNS].to_numpy(), index=a.index)
    a = pd.concat([a, F], axis=1)
    a[GROUP] = a["apollo_int"].fillna(-1).astype(int)
    a["sample_key"] = a["apollo_sample_id"].astype(str)
    return a


def published_on(a):
    """Published Lucey/Kumar FeO on arbitrary spectra (principal & atan2 branches)."""
    x, y = a["R750"].to_numpy(), a["R950_R750"].to_numpy()
    kx, ky = a["kumar_R750"].to_numpy(), a["kumar_ratio"].to_numpy()
    th_p = -np.arctan((y - 1.19) / (x - 0.08)); th_2 = np.mod(-np.arctan2(y - 1.19, x - 0.08), 2 * np.pi)
    h_p = -np.arctan((ky - 1.18) / (kx - 0.08)); h_2 = np.mod(-np.arctan2(ky - 1.18, kx - 0.08), 2 * np.pi)
    with np.errstate(invalid="ignore"):
        return {
            "lucey_published_principal": 17.427 * th_p - 7.565,
            "lucey_published_atan2_2pi": 17.427 * th_2 - 7.565,
            "kumar_published_linear_principal": 12.92 * h_p - 2.107,
            "kumar_published_power_principal": np.where(h_p > 0, 10.59 * np.abs(h_p) ** 1.209, np.nan),
            "kumar_published_power_atan2_2pi": 10.59 * h_2 ** 1.209,
        }


def fit_predict(df, ycol, kind, name, spec, link, a):
    pipe, grid, family, wparam = spec
    X, _ = design_matrix(df, family); Xa, _ = design_matrix(a, family)
    y = df[ycol].to_numpy(float); g = df[GROUP].to_numpy()
    w = parent_weights(g) if wparam else None
    m, best = tune_and_fit(LinkedRegressor(pipe, link=link, cap=CAPS[kind], weight_param=wparam), grid, X, y, g, w)
    return name, link, m.predict(Xa), best


def external(target, models, links):
    df, ycol, kind = load_frame(target)
    a = load_adams()
    truth = ADAMS_TRUTH[target]
    zoo = model_zoo()
    jobs = [(n, l) for n in models for l in links]
    res = Parallel(n_jobs=4)(delayed(fit_predict)(df, ycol, kind, n, zoo[n], l, a) for n, l in jobs)
    preds = {(n, l): p for n, l, p, _ in res}
    for l in links:
        if all((c, l) in preds for c in COMMITTEE):
            preds[("committee_mean", l)] = np.mean([preds[(c, l)] for c in COMMITTEE], axis=0)
    if kind == "feo":
        for k, v in published_on(a).items():
            preds[(k, "published")] = v
    coords = {"lucey": ("R750", "R950_R750"), "kumar": ("kumar_R750", "kumar_ratio")}
    for name, (which, pm) in B.plane_specs(kind, CAPS[kind]).items():
        cx, cy = coords[which]
        m = B.PlaneModel(pm.kind, pm.origin, pm.refit_origin, pm.cap).fit(
            df[cx].to_numpy(), df[cy].to_numpy(), df[ycol].to_numpy(float), df[GROUP].to_numpy())
        preds[(name, "refit")] = m.predict(a[cx].to_numpy(), a[cy].to_numpy())
    seen = set(df[GROUP])
    rows, long = [], []
    for (n, l), p in preds.items():
        for subset, mask in (("all_adams", np.ones(len(a), bool)),
                             ("adams_parent_not_in_relab_training", ~a[GROUP].isin(seen).to_numpy())):
            pm = parent_metrics(a["sample_key"][mask], a[truth][mask], p[mask])
            rows.append(dict(method=n, link=l, subset=subset, n_samples=pm["n"], mae=pm["mae"], rmse=pm["rmse"],
                             bias=pm["bias"], r2=pm["r2"], slope=pm["slope"], spearman=pm["spearman"],
                             pred_min=float(np.nanmin(p[mask])) if mask.any() else np.nan,
                             pred_max=float(np.nanmax(p[mask])) if mask.any() else np.nan,
                             coverage=float(np.isfinite(p[mask]).mean()) if mask.any() else np.nan))
        d = a[["corrected_measurement_id", "sample_key", GROUP, truth]].copy()
        d["method"] = n; d["link"] = l; d["prediction"] = p
        long.append(d)
    out = RESULTS / "external_adams" / target
    out.mkdir(parents=True, exist_ok=True)
    met = pd.DataFrame(rows).sort_values(["subset", "mae"])
    met.to_csv(out / "adams_external_metrics.csv", index=False)
    L = pd.concat(long)
    L = L.rename(columns={truth: truth})
    L["feo_target_scope"] = "other"
    L.to_csv(out / "adams_external_predictions.csv.gz", index=False, compression="gzip")
    pd.set_option("display.width", 200)
    print(met.to_string(index=False))


def augment(models, links, repeats):
    df, ycol, kind = load_frame("is_feo")
    a = load_adams()
    a = a[a["literature_is_over_feo"].notna()].copy()
    a[ycol] = a["literature_is_over_feo"]
    # groups: RELAB parent ids are Apollo sample numbers; Adams rows use their Apollo sample
    a.loc[a[GROUP] < 0, GROUP] = -1000 - np.arange((a[GROUP] < 0).sum())
    a["source"] = "adams"; df["source"] = "relab"
    a["feo_target_scope"] = "other"
    cols = list(dict.fromkeys(BAND_COLUMNS + [c for c in df.columns if c in a.columns]))
    both = pd.concat([df[cols], a[cols]], ignore_index=True)
    zoo = model_zoo()
    jobs = [(n, l, r) for n in models for l in links for r in repeats]
    runs = Parallel(n_jobs=4)(delayed(run_one)(both, ycol, kind, n, zoo[n], l, r, "parent") for n, l, r in jobs)
    rows = []
    for r in runs:
        for src in ("relab", "adams", "all"):
            m = (both["source"] == src).to_numpy() if src != "all" else np.ones(len(both), bool)
            pm = parent_metrics(both[GROUP][m], both[ycol][m], r["pred"][m])
            rows.append(dict(method=r["method"], link=r["link"], repeat=r["repeat"], evaluated_on=src,
                             n_parents=pm["n"], mae=pm["mae"], rmse=pm["rmse"], r2=pm["r2"],
                             pred_min=float(np.nanmin(r["pred"][m])), pred_max=float(np.nanmax(r["pred"][m]))))
    out = RESULTS / "regression" / "is_feo_adams_augmented"
    out.mkdir(parents=True, exist_ok=True)
    met = pd.DataFrame(rows)
    met.to_csv(out / "metrics_by_run.csv", index=False)
    long = []
    for r in runs:
        d = both[["source", GROUP, ycol, "feo_target_scope"]].copy()
        d["method"] = r["method"]; d["link"] = r["link"]; d["repeat"] = r["repeat"]; d["prediction"] = r["pred"]
        long.append(d)
    pd.concat(long).to_csv(out / "oof_predictions.csv.gz", index=False, compression="gzip")
    print(met.groupby(["method", "link", "evaluated_on"])[["n_parents", "mae", "rmse", "r2"]].mean().round(3).to_string())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mode", choices=["external", "augment"], required=True)
    ap.add_argument("--target", default="feo")
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--links", nargs="+", default=["logit"])
    ap.add_argument("--repeats", nargs="+", type=int, default=[0, 1, 2])
    a = ap.parse_args()
    if a.mode == "external":
        external(a.target, a.models, a.links)
    else:
        augment(a.models, a.links, a.repeats)


if __name__ == "__main__":
    main()
