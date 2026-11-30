#!/usr/bin/env python3
"""Mineralogical type from broad spectral-curve characteristics, and FeO by type.

Data: every RELAB Apollo spectrum with M3 bands b02..b73 (1024 spectra), labelled
from metadata by ``mineral_labels`` (never from the spectrum).  Validation is
grouped by Apollo parent (StratifiedGroupKFold, 5 folds, 3 repeats).

Classifiers compared
  * legacy_rules_v1      : lucey_feature_analysis_v1/mineral_rules.json unchanged
  * optimized_rules      : an ordered, human-readable decision list on band-shape
                           features whose 13 thresholds are fitted on the training
                           parents of each fold by differential evolution
                           (objective: parent-weighted balanced accuracy)
  * decision_tree_d4     : CART depth 4 on band-shape features (data-driven rules)
  * nearest_centroid     : prototype classifier on standardized band-shape features
  * lda, logistic        : linear discriminants on band-shape features
  * random_forest_shape  : RF on band-shape features
  * random_forest_raw    : RF on the 74 raw bands (pure ML reference)
  * svc_rbf_shape        : RBF SVM on band-shape features

FeO from type (evaluated on the FeO ground-truth spectra, feo_clean target):
  * type_literature      : a-priori typical FeO per predicted type (no fitting)
  * type_empirical       : median training-fold FeO of the predicted type
  * type_plus_lucey      : within-type bounded Lucey-angle regression
"""
from __future__ import annotations

import json
import os
import warnings

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
from scipy.optimize import differential_evolution
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.neighbors import NearestCentroid
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier, export_text

from .common import (BAND_COLUMNS, GROUP, RESULTS, ROOT, EXACT_SCOPES, load_relab_meta,
                     load_relab_wide, parent_metrics, write_json)
from .features import SHAPE_FEATURES, feature_table
from .links import forward, inverse
from .mineral_labels import LITERATURE_FEO, add_labels

OUT = RESULTS / "mineral_types"
TYPES = ["plagioclase", "pyroxene", "olivine", "opaque", "glass", "soil_mare", "soil_highland", "breccia"]


def to_mineral(t):
    return "soil" if str(t).startswith("soil") else t


# ------------------------------------------------------------------ data

def load_data():
    meta = add_labels(load_relab_meta())
    w = load_relab_wide()
    ok = w.loc[:, "m3_b02":"m3_b73"].notna().all(axis=1)
    w = w[ok]
    # fill missing b01/b74 by nearest neighbour band (only for raw-band models)
    w["m3_b01"] = w["m3_b01"].fillna(w["m3_b02"]); w["m3_b74"] = w["m3_b74"].fillna(w["m3_b73"])
    F = feature_table(w[BAND_COLUMNS].to_numpy(), index=w.index)
    d = meta.set_index("measurement_id").join(w, how="inner").join(F)
    gt = pd.read_csv(ROOT / "data/ml_combined_v2/m3_feo_isfeo_ground_truth_v2.csv",
                     usecols=["relab_measurement_id", "feo_wt_percent_mean", "feo_target_scope"])
    gt = gt.drop_duplicates("relab_measurement_id").set_index("relab_measurement_id")
    d = d.drop(columns=["feo_wt_percent_mean", "feo_target_scope"], errors="ignore").join(gt)
    bad = (d["material_type"] == "Mineral") & (~d["feo_target_scope"].isin(EXACT_SCOPES))
    d["feo_clean"] = d["feo_wt_percent_mean"].where(~bad)
    d = d[d["feo_type"].isin(TYPES)].copy()
    d[GROUP] = d[GROUP].fillna(-1).astype(int)
    d.loc[d[GROUP] < 0, GROUP] = -np.arange(1, (d[GROUP] < 0).sum() + 1)  # unknown parents -> own group
    return d


def class_weights(y, g):
    """1/(n spectra of that parent within that class) * 1/(n parents in class)."""
    df = pd.DataFrame({"y": y, "g": g})
    n_pg = df.groupby(["y", "g"])["y"].transform("size")
    n_p = df.groupby("y")["g"].transform("nunique")
    return (1.0 / (n_pg * n_p)).to_numpy()


def weighted_bacc(y, p, w):
    s = 0.0; k = 0
    for c in np.unique(y):
        m = y == c
        s += np.sum(w[m] * (p[m] == c)) / np.sum(w[m]); k += 1
    return s / k


# ------------------------------------------------------------------ rules

LEGACY = json.loads((ROOT / "lucey_feature_analysis_v1/mineral_rules.json").read_text())


def legacy_rules(d):
    t = LEGACY["thresholds"]
    D1, D2, M, S = d["D1_line"].to_numpy(), d["D2_line"].to_numpy(), d["mean_refl"].to_numpy(), d["S_line"].to_numpy()
    out = np.full(len(d), "breccia", dtype=object)  # mixed_or_uncertain -> breccia/mixed
    rules = [
        ("pyroxene", (D1 >= t["deep_D1"]) & (D2 >= t["deep_D2"])),
        ("spinel", (D1 <= t["weak_D1"]) & (D2 >= t["deep_D2"])),
        ("olivine", (D1 >= t["deep_D1"]) & (D2 <= t["weak_D2"])),
        ("plagioclase", (D1 <= t["weak_D1"]) & (D2 <= t["weak_D2"]) & (M >= t["bright_mean_reflectivity"])),
        ("soil", (D1 <= t["soil_max_D1"]) & (D2 <= t["soil_max_D2"]) & (M <= t["dark_mean_reflectivity"])
         & (S >= t["soil_min_S_per_micron"])),
    ]
    done = np.zeros(len(d), bool)
    for name, m in rules:
        sel = m & ~done; out[sel] = name; done |= m
    return out


# ordered decision list; (name, lower bound, upper bound) of thresholds
RULE_PARAMS = [
    ("op_max_refl", 0.03, 0.20), ("op_min_rms", 0.05, 0.40), ("op_min_centre", 1.10, 1.30),
    ("pl_min_centre", 1.05, 1.28), ("pl_min_refl", 0.15, 0.70),
    ("ol_min_centre", 0.98, 1.15), ("ol_min_width", 0.25, 0.70), ("ol_max_bar", 0.10, 1.00),
    ("px_min_d1", 0.05, 0.50), ("px_min_bar", 0.20, 1.50),
    ("gl_min_width", 0.20, 0.60), ("gl_min_c2", 1.95, 2.30),
    ("so_max_rms", 0.01, 0.12), ("mare_max_refl", 0.06, 0.30),
]

RULE_TEXT = [
    "opaque       : mean_refl <= op_max_refl and lin_rms_rel >= op_min_rms and b1_centre >= op_min_centre",
    "plagioclase  : b1_centre >= pl_min_centre and mean_refl >= pl_min_refl",
    "olivine      : b1_centre >= ol_min_centre and b1_width >= ol_min_width and BAR <= ol_max_bar",
    "pyroxene     : b1_depth >= px_min_d1 and BAR >= px_min_bar",
    "glass        : b1_width >= gl_min_width and b2_centre >= gl_min_c2",
    "soil_mare    : lin_rms_rel <= so_max_rms and mean_refl <= mare_max_refl",
    "soil_highland: lin_rms_rel <= so_max_rms",
    "breccia/mixed: otherwise",
]


def apply_rules(d, p):
    P = dict(zip([n for n, _, _ in RULE_PARAMS], p))
    M, D1, C1, BAR = (d[c].to_numpy() for c in ("mean_refl", "b1_depth", "b1_centre_um", "bar"))
    W1, RMS, C2 = d["b1_width_um"].to_numpy(), d["lin_rms_rel"].to_numpy(), d["b2_centre_um"].to_numpy()
    out = np.full(len(d), "breccia", dtype=object)
    done = np.zeros(len(d), bool)
    soil = RMS <= P["so_max_rms"]
    rules = [
        ("opaque", (M <= P["op_max_refl"]) & (RMS >= P["op_min_rms"]) & (C1 >= P["op_min_centre"])),
        ("plagioclase", (C1 >= P["pl_min_centre"]) & (M >= P["pl_min_refl"])),
        ("olivine", (C1 >= P["ol_min_centre"]) & (W1 >= P["ol_min_width"]) & (BAR <= P["ol_max_bar"])),
        ("pyroxene", (D1 >= P["px_min_d1"]) & (BAR >= P["px_min_bar"])),
        ("glass", (W1 >= P["gl_min_width"]) & (C2 >= P["gl_min_c2"])),
        ("soil_mare", soil & (M <= P["mare_max_refl"])),
        ("soil_highland", soil),
    ]
    for name, m in rules:
        sel = m & ~done; out[sel] = name; done |= m
    return out


def fit_rules(d, y, w, seed):
    bounds = [(lo, hi) for _, lo, hi in RULE_PARAMS]
    res = differential_evolution(lambda p: -weighted_bacc(y, apply_rules(d, p), w), bounds, seed=seed,
                                 maxiter=150, popsize=20, tol=1e-6, polish=False, updating="deferred",
                                 workers=1)
    return res.x, -res.fun


# ------------------------------------------------------------------ classifiers

def classifiers(seed):
    S = SHAPE_FEATURES
    return {
        "decision_tree_d4": (DecisionTreeClassifier(max_depth=4, min_samples_leaf=3, random_state=seed), S),
        "decision_tree_d6": (DecisionTreeClassifier(max_depth=6, min_samples_leaf=3, random_state=seed), S),
        "nearest_centroid": (make_pipeline(StandardScaler(), NearestCentroid()), S),
        "lda": (make_pipeline(StandardScaler(), LinearDiscriminantAnalysis()), S),
        "logistic": (make_pipeline(StandardScaler(), LogisticRegression(C=1.0, class_weight="balanced",
                                                                        max_iter=5000)), S),
        "svc_rbf_shape": (make_pipeline(StandardScaler(), SVC(C=10, class_weight="balanced")), S),
        "random_forest_shape": (RandomForestClassifier(500, min_samples_leaf=2,
                                                       random_state=seed, n_jobs=4), S),
        "random_forest_raw": (RandomForestClassifier(500, min_samples_leaf=2,
                                                     random_state=seed, n_jobs=4), BAND_COLUMNS),
    }


def fit_clf(est, X, y, w):
    try:
        est.fit(X, y, **({"sample_weight": w} if not hasattr(est, "steps") else {}))
    except TypeError:
        est.fit(X, y)
    return est


# ------------------------------------------------------------------ FeO by type

def feo_from_types(train, test_types, test_theta, kind):
    """FeO for predicted types using only training rows (true types, feo_clean)."""
    tr = train.dropna(subset=["feo_clean"])
    if kind == "type_literature":
        return np.array([LITERATURE_FEO[t][0] for t in test_types])
    med = tr.groupby("feo_type")["feo_clean"].median()
    glob = tr["feo_clean"].median()
    if kind == "type_empirical":
        return np.array([med.get(t, LITERATURE_FEO[t][0]) for t in test_types])
    # type_plus_lucey: logit(FeO/100) = a_t + b_t theta within each training type (>=8 parents)
    out = np.empty(len(test_types))
    coefs = {}
    for t, s in tr.groupby("feo_type"):
        if s[GROUP].nunique() >= 8:
            A = np.column_stack([s["lucey_theta"], np.ones(len(s))])
            coefs[t] = np.linalg.lstsq(A, forward(s["feo_clean"], "logit", 100.0), rcond=None)[0]
    for i, (t, th) in enumerate(zip(test_types, test_theta)):
        if t in coefs:
            out[i] = inverse(np.array([coefs[t][0] * th + coefs[t][1]]), "logit", 100.0)[0]
        else:
            out[i] = med.get(t, LITERATURE_FEO[t][0])
    return out


# ------------------------------------------------------------------ main

def main(repeats=(0, 1, 2)):
    OUT.mkdir(parents=True, exist_ok=True)
    d = load_data()
    print(len(d), "labelled spectra;", d[GROUP].nunique(), "parent groups")
    print(d.groupby("feo_type").agg(n=("feo_type", "size"), parents=(GROUP, "nunique")).to_string())
    y = d["feo_type"].to_numpy(); g = d[GROUP].to_numpy()
    w_all = class_weights(y, g)
    preds = {}  # (method, repeat) -> array
    rule_params = []
    tree_texts = []
    feo_rows = []
    for rep in repeats:
        cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=rep)
        P = {m: np.empty(len(d), dtype=object) for m in
             ["legacy_rules_v1", "optimized_rules"] + list(classifiers(rep))}
        P["legacy_rules_v1"][:] = legacy_rules(d)
        for k, (tr, te) in enumerate(cv.split(d, y, g)):
            dtr, dte = d.iloc[tr], d.iloc[te]
            wtr = class_weights(y[tr], g[tr])
            p, score = fit_rules(dtr, y[tr], wtr, seed=rep * 10 + k)
            P["optimized_rules"][te] = apply_rules(dte, p)
            rule_params.append(dict(repeat=rep, fold=k, train_weighted_bacc=score,
                                    **dict(zip([n for n, _, _ in RULE_PARAMS], map(float, p)))))
            for name, (est, cols) in classifiers(rep).items():
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    m = fit_clf(est, dtr[cols].to_numpy(), y[tr], wtr)
                P[name][te] = m.predict(dte[cols].to_numpy())
                if name == "random_forest_shape":
                    proba = m.predict_proba(dte[cols].to_numpy()); rf_classes = m.classes_
                if name == "decision_tree_d4" and rep == 0 and k == 0:
                    tree_texts.append(export_text(m, feature_names=list(cols), decimals=3))
            # FeO by type on test rows with FeO truth
            has = dte["feo_clean"].notna().to_numpy()
            if has.any():
                for meth in ("optimized_rules", "decision_tree_d4", "random_forest_shape", "legacy_rules_v1"):
                    types = np.asarray(P[meth][te][has], dtype=object)  # legacy: undivided 'soil'/'spinel'
                    for kind in ("type_literature", "type_empirical", "type_plus_lucey"):
                        if meth == "legacy_rules_v1" and kind != "type_literature":
                            continue
                        f = feo_from_types(dtr, types, dte["lucey_theta"].to_numpy()[has], kind)
                        feo_rows.append(pd.DataFrame({"measurement_id": dte.index[has], GROUP: g[te][has],
                                                      "feo_clean": dte["feo_clean"].to_numpy()[has],
                                                      "true_type": y[te][has], "pred_type": types,
                                                      "method": f"{meth}+{kind}", "repeat": rep,
                                                      "prediction": f}))
                lit = np.array([LITERATURE_FEO[c][0] for c in rf_classes])
                med = dtr.dropna(subset=["feo_clean"]).groupby("feo_type")["feo_clean"].median()
                emp = np.array([med.get(c, LITERATURE_FEO[c][0]) for c in rf_classes])
                for kind, vals in (("soft_literature", lit), ("soft_empirical", emp)):
                    feo_rows.append(pd.DataFrame({"measurement_id": dte.index[has], GROUP: g[te][has],
                                                  "feo_clean": dte["feo_clean"].to_numpy()[has],
                                                  "true_type": y[te][has], "pred_type": P["random_forest_shape"][te][has],
                                                  "method": f"random_forest_shape+{kind}", "repeat": rep,
                                                  "prediction": proba[has] @ vals}))
                # oracle: true type with literature / empirical value (upper bound for type approach)
                for kind in ("type_literature", "type_empirical"):
                    f = feo_from_types(dtr, y[te][has], dte["lucey_theta"].to_numpy()[has], kind)
                    feo_rows.append(pd.DataFrame({"measurement_id": dte.index[has], GROUP: g[te][has],
                                                  "feo_clean": dte["feo_clean"].to_numpy()[has],
                                                  "true_type": y[te][has], "pred_type": y[te][has],
                                                  "method": f"oracle_true_type+{kind}", "repeat": rep,
                                                  "prediction": f}))
            print(f"repeat {rep} fold {k} done", flush=True)
        for m, v in P.items():
            preds[(m, rep)] = v

    # ---------------- classification metrics (8-type and 7-mineral-class levels)
    rows = []
    cms = {}
    ym = np.array([to_mineral(t) for t in y])
    for (m, rep), p in preds.items():
        p = np.asarray(p, dtype=object)
        pm = np.array([to_mineral(t) for t in p])
        rec = dict(method=m, repeat=rep,
                   accuracy_type=float(np.mean(p == y)),
                   balanced_acc_type=float(balanced_accuracy_score(y, p)),
                   parent_weighted_bacc_type=float(weighted_bacc(y, p, w_all)),
                   macro_f1_type=float(f1_score(y, p, average="macro", labels=TYPES, zero_division=0)),
                   accuracy_mineral=float(np.mean(pm == ym)),
                   balanced_acc_mineral=float(balanced_accuracy_score(ym, pm)),
                   parent_weighted_bacc_mineral=float(weighted_bacc(ym, pm, class_weights(ym, g))))
        for c in TYPES:
            rec[f"recall_{c}"] = float(np.mean(p[y == c] == c))
        rows.append(rec)
        if rep == 0:
            labs = TYPES + (["soil", "spinel"] if m == "legacy_rules_v1" else [])
            cms[m] = pd.DataFrame(confusion_matrix(y, p, labels=labs), index=TYPES + (["soil", "spinel"] if m == "legacy_rules_v1" else []),
                                  columns=labs).loc[TYPES]
    met = pd.DataFrame(rows)
    met.to_csv(OUT / "classification_metrics_by_repeat.csv", index=False)
    summ = met.drop(columns="repeat").groupby("method").mean().sort_values("parent_weighted_bacc_type", ascending=False)
    summ.to_csv(OUT / "classification_metrics_summary.csv")
    for m, cm in cms.items():
        cm.to_csv(OUT / f"confusion_{m}.csv")
    pd.DataFrame(rule_params).to_csv(OUT / "optimized_rule_thresholds_by_fold.csv", index=False)
    (OUT / "decision_tree_rep0_fold0.txt").write_text(tree_texts[0] if tree_texts else "")
    pr = pd.DataFrame({"measurement_id": d.index, GROUP: g, "true_type": y,
                       "specimen_name": d["specimen_name"].to_numpy(), "fine_class": d["fine_class"].to_numpy()})
    for (m, rep), p in preds.items():
        if rep == 0:
            pr[m] = p
    pr.to_csv(OUT / "oof_type_predictions_repeat0.csv", index=False)
    # rules fitted on all data (deployable rule set)
    p_all, sc = fit_rules(d, y, w_all, seed=123)
    final = {n: float(v) for (n, _, _), v in zip(RULE_PARAMS, p_all)}
    write_json(dict(schema="m3-feo-ml-v6-optimized-mineral-rules-1.0",
                    warning="Spectral-shape type labels; validated only against RELAB metadata labels.",
                    features={"mean_refl": "trapezoid mean reflectance 0.75-2.50 um",
                              "b1_depth": "1 - min convex-hull CR in 0.80-1.30 um",
                              "b1_centre_um": "quadratic-refined CR minimum (um)",
                              "b1_width_um": "FWHM of band I trough (um)",
                              "b2_centre_um": "quadratic-refined CR minimum in 1.65-2.45 um",
                              "bar": "band II area / band I area",
                              "lin_rms_rel": "RMS residual of linear fit 0.75-2.5 um / mean reflectance"},
                    rules_in_order=RULE_TEXT,
                    thresholds=final, train_weighted_balanced_accuracy=sc,
                    typical_feo_wt_percent={k: v[0] for k, v in LITERATURE_FEO.items()}),
               OUT / "mineral_rules_v6_optimized.json")

    # ---------------- FeO by type metrics
    fr = pd.concat(feo_rows)
    fr.to_csv(OUT / "feo_by_type_oof.csv.gz", index=False, compression="gzip")
    frows = []
    for (m, rep), s in fr.groupby(["method", "repeat"]):
        pm = parent_metrics(s[GROUP], s["feo_clean"], s["prediction"])
        frows.append(dict(method=m, repeat=rep, n_parents=pm["n"], parent_mae=pm["mae"], parent_rmse=pm["rmse"],
                          parent_r2=pm["r2"], parent_bias=pm["bias"], pred_min=s["prediction"].min(),
                          pred_max=s["prediction"].max()))
    fm = pd.DataFrame(frows)
    fm.to_csv(OUT / "feo_by_type_metrics_by_repeat.csv", index=False)
    fms = fm.drop(columns="repeat").groupby("method").mean().sort_values("parent_mae")
    fms.to_csv(OUT / "feo_by_type_metrics_summary.csv")
    pd.set_option("display.width", 220)
    print(summ[["accuracy_type", "balanced_acc_type", "parent_weighted_bacc_type", "macro_f1_type",
                "balanced_acc_mineral"]].round(3).to_string())
    print(fms.round(3).to_string())
    print(json.dumps(final, indent=1))


if __name__ == "__main__":
    main()
