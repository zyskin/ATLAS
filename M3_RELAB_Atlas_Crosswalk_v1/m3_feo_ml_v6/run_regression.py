#!/usr/bin/env python3
"""Nested, Apollo-parent-grouped comparison of bounded regressors and Lucey/Kumar.

Outer loop: 5 folds of whole Apollo parents (shuffled, seeded by --repeat).
Inner loop: GroupKFold(4) over the outer-training parents chooses hyper-parameters
by parent-mean MAE in original units after the inverse link.
Training rows are weighted 1/n_spectra(parent) (--weighting parent) so each
Apollo parent counts equally, matching the parent-level evaluation.

Example (from M3_RELAB_Atlas_Crosswalk_v1/):
  python -m m3_feo_ml_v6.run_regression --target feo --links logit identity --repeats 0
"""
from __future__ import annotations

import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse
import itertools
import json
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.base import clone
from sklearn.model_selection import GroupKFold, ParameterGrid

from . import baselines as B
from .common import (GROUP, RESULTS, load_ground_truth, outer_splits, parent_metrics,
                     parent_weights, regression_metrics, BAND_COLUMNS)
from .features import design_matrix, feature_table
from .links import LinkedRegressor
from .models import COMMITTEE, model_zoo

TARGETS = {
    "feo": ("feo_wt_percent_mean", "feo"),
    "feo_clean": ("feo_clean", "feo"),
    "feo_direct": ("feo_direct_wt_percent_mean", "feo"),
    "is_feo": ("is_feo_mean", "is_feo"),
}
CAPS = {"feo": 100.0, "is_feo": 150.0}


def load_frame(target):
    col, kind = TARGETS[target]
    gt = load_ground_truth()
    F = feature_table(gt[BAND_COLUMNS].to_numpy(), index=gt.index)
    df = pd.concat([gt, F], axis=1)
    df = df[df[col].notna()].reset_index(drop=True)
    return df, col, kind


def _fit(est, X, y, w):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        if w is not None:
            est.fit(X, y, sample_weight=w)
        else:
            est.fit(X, y)
    return est


def tune_and_fit(base, grid, X, y, g, w, inner=4):
    combos = list(ParameterGrid(grid)) if grid else [{}]
    best = combos[0]
    if len(combos) > 1:
        cv = GroupKFold(n_splits=min(inner, len(np.unique(g))))
        scores = []
        for params in combos:
            maes = []
            for tr, va in cv.split(X, y, g):
                m = clone(base).set_params(**{f"estimator__{k}": v for k, v in params.items()})
                try:
                    _fit(m, X[tr], y[tr], None if w is None else w[tr])
                    maes.append(parent_metrics(g[va], y[va], m.predict(X[va]))["mae"])
                except Exception:
                    maes.append(np.inf)
            scores.append(np.mean(maes))
        best = combos[int(np.argmin(scores))]
    m = clone(base).set_params(**{f"estimator__{k}": v for k, v in best.items()})
    _fit(m, X, y, w)
    return m, best


def run_one(df, ycol, kind, name, spec, link, repeat, weighting, n_outer=5):
    pipe, grid, family, wparam = spec
    X, _ = design_matrix(df, family)
    y = df[ycol].to_numpy(float); g = df[GROUP].to_numpy()
    w_all = parent_weights(g) if (weighting == "parent" and wparam) else None
    base = LinkedRegressor(pipe, link=link, cap=CAPS[kind], weight_param=wparam)
    pred = np.full(len(y), np.nan); fold = np.full(len(y), -1); chosen = []
    t0 = time.time()
    try:
        for k, (tr, te) in enumerate(outer_splits(g, n_outer, repeat)):
            m, best = tune_and_fit(base, grid, X[tr], y[tr], g[tr], None if w_all is None else w_all[tr])
            pred[te] = m.predict(X[te]); fold[te] = k; chosen.append(best)
    except Exception as exc:  # keep the sweep alive; the failure is recorded
        pred[:] = np.nan; chosen.append({"error": repr(exc)})
    return dict(method=name, link=link, repeat=repeat, family=family, pred=pred, fold=fold,
                params=chosen, seconds=time.time() - t0)


def run_baselines(df, ycol, kind, repeat, n_outer=5):
    y = df[ycol].to_numpy(float); g = df[GROUP].to_numpy()
    out = []
    if kind == "feo":
        for name, col in B.FIXED_FEO_COLUMNS.items():
            out.append(dict(method=name, link="published", repeat=repeat, family="lucey_plane",
                            pred=df[col].to_numpy(float), fold=np.full(len(y), -1), params=[], seconds=0))
    coords = {"lucey": (df["R750"].to_numpy(), df["R950_R750"].to_numpy()),
              "kumar": (df["kumar_R750"].to_numpy(), df["kumar_ratio"].to_numpy())}
    for name, (which, model) in B.plane_specs(kind, CAPS[kind]).items():
        x, r = coords[which]
        pred = np.full(len(y), np.nan); fold = np.full(len(y), -1); params = []
        for k, (tr, te) in enumerate(outer_splits(g, n_outer, repeat)):
            m = B.PlaneModel(model.kind, model.origin, model.refit_origin, model.cap).fit(x[tr], r[tr], y[tr], g[tr])
            pred[te] = m.predict(x[te], r[te]); fold[te] = k; params.append(list(map(float, m.params_)))
        out.append(dict(method=name, link="refit", repeat=repeat, family="lucey_plane", pred=pred,
                        fold=fold, params=params, seconds=0))
    # grouped null: training-parent mean
    pred = np.full(len(y), np.nan)
    for tr, te in outer_splits(g, n_outer, repeat):
        pt = pd.Series(y[tr]).groupby(g[tr]).mean()
        pred[te] = pt.mean()
    out.append(dict(method="null_parent_mean", link="none", repeat=repeat, family="none", pred=pred,
                    fold=np.full(len(y), -1), params=[], seconds=0))
    return out


def summarize(df, ycol, runs):
    g = df[GROUP].to_numpy(); y = df[ycol].to_numpy(float)
    rows = []
    for r in runs:
        p = r["pred"]
        if not np.isfinite(p).any():
            rows.append(dict(method=r["method"], link=r["link"], repeat=r["repeat"], family=r["family"],
                             coverage=0.0, error=str(r["params"])[-300:]))
            continue
        pm = parent_metrics(g, y, p)
        sm = regression_metrics(y, p)
        ok = np.isfinite(p)
        rows.append(dict(method=r["method"], link=r["link"], repeat=r["repeat"], family=r["family"],
                         n_parents=pm["n"], parent_mae=pm["mae"], parent_rmse=pm["rmse"],
                         parent_bias=pm["bias"], parent_r2=pm["r2"], parent_slope=pm["slope"],
                         parent_spearman=pm["spearman"], spectrum_mae=sm["mae"], spectrum_r2=sm["r2"],
                         coverage=float(ok.mean()), pred_min=float(np.nanmin(p)), pred_max=float(np.nanmax(p)),
                         n_negative=int(np.sum(p[ok] < 0)), seconds=r["seconds"]))
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", choices=list(TARGETS), required=True)
    ap.add_argument("--links", nargs="+", default=["logit"])
    ap.add_argument("--models", nargs="*", default=None)
    ap.add_argument("--repeats", nargs="+", type=int, default=[0])
    ap.add_argument("--weighting", choices=["parent", "none"], default="parent")
    ap.add_argument("--cap", type=float, default=None, help="override the logit cap")
    ap.add_argument("--tag", default="")
    ap.add_argument("--n-jobs", type=int, default=4)
    ap.add_argument("--no-baselines", action="store_true")
    ap.add_argument("--first-band", type=int, default=1,
                    help="3 = M3-compatible models using b03..b74 only (set before features are imported)")
    a = ap.parse_args()
    if a.first_band != int(os.environ.get("M3V6_FIRST_BAND", "1")):
        raise SystemExit("set M3V6_FIRST_BAND=%d in the environment to match --first-band" % a.first_band)

    df, ycol, kind = load_frame(a.target)
    if a.cap:
        CAPS[kind] = a.cap
    zoo = model_zoo()
    names = a.models or list(zoo)
    jobs = list(itertools.product(names, a.links, a.repeats))
    print(f"{a.target}: {len(df)} spectra / {df[GROUP].nunique()} parents; {len(jobs)} model runs", flush=True)
    runs = Parallel(n_jobs=a.n_jobs, verbose=5)(
        delayed(run_one)(df, ycol, kind, n, zoo[n], l, r, a.weighting) for n, l, r in jobs)
    # committee (fixed a priori) for each link/repeat where all members ran
    for l, r in itertools.product(a.links, a.repeats):
        mem = [x for x in runs if x["link"] == l and x["repeat"] == r and x["method"] in COMMITTEE]
        if len(mem) == len(COMMITTEE):
            runs.append(dict(method="committee_mean", link=l, repeat=r, family="mixed",
                             pred=np.mean([m["pred"] for m in mem], axis=0), fold=mem[0]["fold"],
                             params=[], seconds=sum(m["seconds"] for m in mem)))
    if not a.no_baselines:
        for r in a.repeats:
            runs += run_baselines(df, ycol, kind, r)

    tag = a.target + (f"_{a.tag}" if a.tag else "")
    out = RESULTS / "regression" / tag
    out.mkdir(parents=True, exist_ok=True)
    summ = summarize(df, ycol, runs).sort_values(["repeat", "parent_mae"])
    summ.to_csv(out / "metrics_by_run.csv", index=False)
    keep = ["relab_measurement_id", GROUP, "relab_specimen_name", "feo_target_scope", "material_type",
            "atlas_lithology", ycol]
    long = []
    for r in runs:
        d = df[keep].copy(); d["method"] = r["method"]; d["link"] = r["link"]; d["repeat"] = r["repeat"]
        d["prediction"] = r["pred"]; d["fold"] = r["fold"]; long.append(d)
    pd.concat(long).to_csv(out / "oof_predictions.csv.gz", index=False, compression="gzip")
    (out / "chosen_params.json").write_text(json.dumps(
        [{k: r[k] for k in ("method", "link", "repeat", "params")} for r in runs], indent=1, default=str))
    (out / "run_config.json").write_text(json.dumps(dict(vars(a), target_column=ycol, cap=CAPS[kind],
                                                         n_spectra=len(df), n_parents=int(df[GROUP].nunique())),
                                                    indent=1))
    pd.set_option("display.width", 200)
    print(summ[["method", "link", "repeat", "n_parents", "parent_mae", "parent_rmse", "parent_r2",
                "pred_min", "pred_max", "coverage", "seconds"]].to_string(index=False))


if __name__ == "__main__":
    main()
