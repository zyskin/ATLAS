#!/usr/bin/env python3
"""Fit deployable bounded models on all Apollo/RELAB data and apply them to M3 spectra.

fit:   M3V6_FIRST_BAND=3 python -m m3_feo_ml_v6.deploy fit --out models_v6_m3/
       (M3V6_FIRST_BAND=3: models use M3 bands 3-74 only, matching the Stage-1
        extraction of source bands 3-85; omit for all 74 bands)
       (FeO: SVR-RBF and the 5-member committee, logit link cap 50 wt.%;
        Is/FeO: SVR-RBF logit cap 150 trained on RELAB+Adams, and k-NN on RELAB+Adams)
apply: python -m m3_feo_ml_v6.deploy apply --models models_v6/ --input m3_pixels.csv --output pred.csv
       input = CSV with columns m3_b01..m3_b74 (M3 global bands 1-74, reflectance)

Outputs FeO (wt.%) and Is/FeO, every value inside its admissible interval by
construction, plus domain flags: 1 invalid spectrum, 2 shape-feature Mahalanobis
distance beyond the 99th training percentile, 4 committee spread > 3 wt.%.
Model binaries are not committed; regenerate with ``fit``.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from .common import BAND_COLUMNS, GROUP, parent_weights
from .external import load_adams
from .features import SHAPE_FEATURES, design_matrix, feature_table
from .links import LinkedRegressor
from .models import COMMITTEE, model_zoo
from .run_regression import load_frame, tune_and_fit


def _fit(df, ycol, name, cap):
    pipe, grid, fam, wp = model_zoo()[name]
    X, _ = design_matrix(df, fam); y = df[ycol].to_numpy(float); g = df[GROUP].to_numpy()
    m, best = tune_and_fit(LinkedRegressor(pipe, "logit", cap, wp), grid, X, y, g, parent_weights(g) if wp else None)
    return dict(model=m, family=fam, params=best)


def fit(out: Path):
    out.mkdir(parents=True, exist_ok=True)
    df, ycol, _ = load_frame("feo")
    bundle = {"feo": {n: _fit(df, ycol, n, 50.0) for n in set(COMMITTEE) | {"svr_rbf"}}}
    S = df[SHAPE_FEATURES].to_numpy(float)
    mu, cov = S.mean(0), np.cov(S, rowvar=False)
    icov = np.linalg.pinv(cov)
    d2 = np.einsum("ij,jk,ik->i", S - mu, icov, S - mu)
    bundle["domain"] = dict(mu=mu, icov=icov, d2_p99=float(np.percentile(d2, 99)))
    rel, ycol2, _ = load_frame("is_feo")
    a = load_adams(); a = a[a["literature_is_over_feo"].notna()].copy(); a[ycol2] = a["literature_is_over_feo"]
    a.loc[a[GROUP] < 0, GROUP] = -1000 - np.arange((a[GROUP] < 0).sum())
    cols = list(dict.fromkeys(BAND_COLUMNS + SHAPE_FEATURES + [GROUP, ycol2]))
    both = pd.concat([rel[cols], a[cols]], ignore_index=True)
    bundle["is_feo"] = {n: _fit(both, ycol2, n, 150.0) for n in ("svr_rbf", "knn")}
    # mineral type: random forest on band-shape descriptors + the optimized rule list
    from sklearn.ensemble import RandomForestClassifier
    from . import mineral_types as MT
    md = MT.load_data()
    yt = md["feo_type"].to_numpy()
    rf = RandomForestClassifier(500, min_samples_leaf=2, random_state=0, n_jobs=4)
    rf.fit(md[SHAPE_FEATURES].to_numpy(float), yt, sample_weight=MT.class_weights(yt, md[GROUP].to_numpy()))
    p_rules, _ = MT.fit_rules(md, yt, MT.class_weights(yt, md[GROUP].to_numpy()), seed=123)
    bundle["type"] = {"random_forest_shape": rf, "rule_thresholds": p_rules}
    import os
    bundle["first_band"] = int(os.environ.get("M3V6_FIRST_BAND", "1"))
    path = out / "m3_feo_ml_v6_models.joblib"
    joblib.dump(bundle, path, compress=3)
    _write_info(out, bundle, path)
    print("saved", path)


def _rule_dict(p):
    from .mineral_types import RULE_PARAMS
    return {n: float(x) for (n, _, _), x in zip(RULE_PARAMS, p)}


def _write_info(out: Path, bundle, path: Path):
    import hashlib, json, platform, sys
    import sklearn, scipy
    info = dict(
        bundle_file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        first_band=bundle["first_band"],
        bands_used=f"M3 global bands {bundle['first_band']}-74",
        feo_models={n: dict(family=m["family"], params={k: (v if isinstance(v, (int, float, str, bool)) or v is None else str(v)) for k, v in (m["params"] or {}).items()}) for n, m in bundle["feo"].items()},
        is_feo_models={n: dict(family=m["family"], params={k: (v if isinstance(v, (int, float, str, bool)) or v is None else str(v)) for k, v in (m["params"] or {}).items()}) for n, m in bundle["is_feo"].items()},
        feo_bound_wt_percent=50.0, is_feo_bound=150.0,
        type_rule_thresholds=_rule_dict(bundle["type"]["rule_thresholds"]),
        versions=dict(python=sys.version.split()[0], numpy=np.__version__, pandas=pd.__version__,
                      scikit_learn=sklearn.__version__, scipy=scipy.__version__, joblib=joblib.__version__,
                      platform=platform.platform()),
    )
    (out / "bundle_info.json").write_text(json.dumps(info, indent=1, default=str))


def load_bundle(models: Path):
    import os
    b = joblib.load(models / "m3_feo_ml_v6_models.joblib")
    fb = b.get("first_band", 1)
    if fb != int(os.environ.get("M3V6_FIRST_BAND", "1")):
        raise SystemExit(f"models were fitted with M3V6_FIRST_BAND={fb}; set the same value to apply them")
    return b


def apply(models: Path, inp: Path, outp: Path, chunk=20000):
    b = load_bundle(models)
    res = []
    for d in pd.read_csv(inp, chunksize=chunk):
        X = d[BAND_COLUMNS].to_numpy(float)
        F = feature_table(X, index=d.index)
        flag = np.zeros(len(d), int)
        bad = F.isna().any(axis=1).to_numpy() | (F.shape[1] == 0)
        flag[bad] |= 1
        dd = pd.concat([d[BAND_COLUMNS], F.reindex(columns=SHAPE_FEATURES)], axis=1)
        o = pd.DataFrame(index=d.index)
        ok = ~bad
        for tgt in ("feo", "is_feo"):
            for n, m in b[tgt].items():
                v = np.full(len(d), np.nan)
                if ok.any():
                    Xm, _ = design_matrix(dd[ok], m["family"]); v[ok] = m["model"].predict(Xm)
                o[f"{tgt}_{n}"] = v
        comm = o[[f"feo_{c}" for c in COMMITTEE]]
        o["feo_committee_mean"] = comm.mean(axis=1); o["feo_committee_spread"] = comm.max(axis=1) - comm.min(axis=1)
        S = dd[SHAPE_FEATURES].to_numpy(float)
        dm = b["domain"]; d2 = np.einsum("ij,jk,ik->i", S - dm["mu"], dm["icov"], S - dm["mu"])
        flag[ok & (d2 > dm["d2_p99"])] |= 2
        flag[(o["feo_committee_spread"] > 3).to_numpy()] |= 4
        o["mahalanobis_d2"] = d2; o["domain_flag"] = flag
        if "type" in b:
            from . import mineral_types as MT
            from .mineral_labels import LITERATURE_FEO
            t_rf = np.full(len(d), "", object); t_ru = np.full(len(d), "", object); f_t = np.full(len(d), np.nan)
            if ok.any():
                t_rf[ok] = b["type"]["random_forest_shape"].predict(S[ok])
                t_ru[ok] = MT.apply_rules(dd[ok], b["type"]["rule_thresholds"])
                f_t[ok] = [LITERATURE_FEO[t][0] for t in t_rf[ok]]
            o["type_rf"] = t_rf; o["type_rules"] = t_ru; o["feo_from_type"] = f_t
        keep = [c for c in d.columns if c not in BAND_COLUMNS]
        res.append(pd.concat([d[keep], o], axis=1))
    pd.concat(res).to_csv(outp, index=False)
    print("wrote", outp)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sp = ap.add_subparsers(dest="cmd", required=True)
    f = sp.add_parser("fit"); f.add_argument("--out", type=Path, required=True)
    p = sp.add_parser("apply"); p.add_argument("--models", type=Path, required=True)
    p.add_argument("--input", type=Path, required=True); p.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    fit(a.out) if a.cmd == "fit" else apply(a.models, a.input, a.output)


if __name__ == "__main__":
    main()
