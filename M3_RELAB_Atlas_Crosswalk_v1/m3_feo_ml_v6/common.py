"""Shared constants, data loading, metrics and grouped-CV helpers for v6.

All paths are relative to ``M3_RELAB_Atlas_Crosswalk_v1/``.  Run every script as
a module from that directory, e.g. ``python -m m3_feo_ml_v6.run_regression``.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
V6 = Path(__file__).resolve().parent
RESULTS = V6 / "results"

GT_CSV = ROOT / "data/ml_combined_v2/m3_feo_isfeo_ground_truth_v2.csv"
RELAB_M3_LONG = ROOT / "data/relab_m3_v1/relab_m3_spectra.csv"
RELAB_META = ROOT / "data/lucey_feature_analysis_v1/relab_spectral_features_mineralogy.csv"
BPF_CSV = ROOT / "Calibration/M3G20081211_RDN_BPF.csv"
ADAMS_DIR = ROOT / "data/adams-20220223T225406Z-001/adams/wavelength_corrected_data"
ADAMS_VALIDATED = ROOT / "data/adams_id_lists/adams_atlas_crosswalk_validated.csv"
ADAMS_EXPANDED = V6 / "inputs/adams_measurement_crosswalk_expanded_v2.csv"

GROUP = "i_atlas_sample"
N_BANDS = 74
BAND_COLUMNS = [f"m3_b{i:02d}" for i in range(1, N_BANDS + 1)]

# M3 global band response centroids (nm) for m3_b01..m3_b74 (M3 global bands
# 1..74 in relab_m3_spectra.csv; b09=750.44 nm, b19=950.06 nm).
WL_NM = np.array([
    460.99, 500.92, 540.84, 580.765, 620.69, 660.61, 700.5375, 730.48, 750.44,
    770.40, 790.365, 810.33, 830.29, 850.25, 870.21, 890.175, 910.14, 930.10,
    950.06, 970.02, 989.98, 1009.95, 1029.91, 1049.87, 1069.83, 1089.79,
    1109.76, 1129.72, 1149.68, 1169.64, 1189.60, 1209.57, 1229.53, 1249.49,
    1269.45, 1289.41, 1309.375, 1329.34, 1349.30, 1369.26, 1389.22, 1409.185,
    1429.15, 1449.11, 1469.07, 1489.03, 1508.995, 1528.96, 1548.92, 1578.86,
    1618.7875, 1658.71, 1698.63, 1738.56, 1778.48, 1818.405, 1858.33, 1898.25,
    1938.18, 1978.10, 2018.0225, 2057.95, 2097.87, 2137.7975, 2177.72,
    2217.6425, 2257.57, 2297.49, 2337.415, 2377.34, 2417.26, 2457.19, 2497.11,
    2537.035])
assert WL_NM.size == N_BANDS

EXACT_SCOPES = {"exact_relab_association_only", "mixed_exact_and_parent"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_relab_meta() -> pd.DataFrame:
    cols = ["measurement_id", "specimen_name", "specimen_description", "material_type",
            "material_subtypes", "atlas_sample_type", "atlas_lithology", "i_atlas_sample",
            "atlas_enriched_lithology", "atlas_enriched_description", "comments",
            "metadata_keyword_labels", "feo_wt_percent_mean", "feo_direct_wt_percent_mean",
            "is_feo_mean", "feo_target_scope"]
    return pd.read_csv(RELAB_META, usecols=cols)


def load_ground_truth() -> pd.DataFrame:
    """v2 combined ground truth plus RELAB material metadata and target variants.

    Adds ``feo_clean``: the combined FeO target with one correction -- spectra of
    *mineral separates* (RELAB material_type == 'Mineral') whose FeO is only the
    Apollo-parent bulk value are set to NaN.  A plagioclase or ilmenite separate
    does not have the bulk-rock FeO of its parent, so those targets are known to
    be wrong.  Mineral separates with exact RELAB-associated chemistry are kept.
    """
    gt = pd.read_csv(GT_CSV)
    meta = load_relab_meta()[["measurement_id", "material_type", "material_subtypes",
                              "specimen_description"]]
    gt = gt.merge(meta, left_on="relab_measurement_id", right_on="measurement_id", how="left")
    bad = (gt["material_type"] == "Mineral") & (~gt["feo_target_scope"].isin(EXACT_SCOPES))
    gt = gt.copy()
    gt["feo_clean"] = gt["feo_wt_percent_mean"].where(~bad)
    gt["mineral_separate_parent_feo"] = bad
    return gt


def load_relab_wide(min_band: int = 1, max_band: int = 74) -> pd.DataFrame:
    """All 1437 RELAB measurements on the M3 basis as a wide table (NaN = unusable)."""
    s = pd.read_csv(RELAB_M3_LONG, usecols=["measurement_id", "m3_band", "m3_reflectance", "usable"])
    s = s[s["usable"].astype(str).str.lower().isin(["true", "1", "yes"])]
    w = s.pivot(index="measurement_id", columns="m3_band", values="m3_reflectance")
    w = w.reindex(columns=range(min_band, max_band + 1))
    w.columns = [f"m3_b{i:02d}" for i in w.columns]
    return w


# ----------------------------------------------------------------- metrics

def regression_metrics(y, p) -> dict:
    y = np.asarray(y, float); p = np.asarray(p, float)
    ok = np.isfinite(y) & np.isfinite(p)
    y, p = y[ok], p[ok]
    if y.size == 0:
        return dict(n=0, mae=math.nan, rmse=math.nan, bias=math.nan, r2=math.nan,
                    slope=math.nan, spearman=math.nan)
    e = p - y
    ss = float(np.sum((y - y.mean()) ** 2))
    slope = float(np.polyfit(y, p, 1)[0]) if y.size > 2 else math.nan
    from scipy.stats import spearmanr
    rho = float(spearmanr(y, p).statistic) if y.size > 2 else math.nan
    return dict(n=int(y.size), mae=float(np.mean(np.abs(e))), rmse=float(np.sqrt(np.mean(e * e))),
                bias=float(e.mean()), r2=float(1 - np.sum(e * e) / ss) if ss > 0 else math.nan,
                slope=slope, spearman=rho)


def parent_table(groups, y, p) -> pd.DataFrame:
    d = pd.DataFrame({"g": np.asarray(groups), "y": np.asarray(y, float), "p": np.asarray(p, float)})
    d = d.dropna()
    return d.groupby("g", sort=True).agg(y=("y", "mean"), p=("p", "mean"), n_spectra=("y", "size"))


def parent_metrics(groups, y, p) -> dict:
    t = parent_table(groups, y, p)
    return regression_metrics(t["y"], t["p"])


def bootstrap_mae_ci(groups, y, p, n_boot=2000, seed=0) -> tuple[float, float]:
    t = parent_table(groups, y, p)
    e = np.abs(t["p"].to_numpy() - t["y"].to_numpy())
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, e.size, size=(n_boot, e.size))
    m = e[idx].mean(axis=1)
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def paired_bootstrap(groups, y, pa, pb, n_boot=4000, seed=0) -> dict:
    """Parent-level paired bootstrap of MAE(a) - MAE(b) on parents where both exist."""
    d = pd.DataFrame({"g": groups, "y": y, "a": pa, "b": pb}).dropna()
    t = d.groupby("g").mean()
    ea = np.abs(t["a"] - t["y"]).to_numpy(); eb = np.abs(t["b"] - t["y"]).to_numpy()
    diff = ea - eb
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, diff.size, size=(n_boot, diff.size))
    bm = diff[idx].mean(axis=1)
    return dict(n_parents=int(diff.size), mae_a=float(ea.mean()), mae_b=float(eb.mean()),
                diff=float(diff.mean()), ci_lo=float(np.percentile(bm, 2.5)),
                ci_hi=float(np.percentile(bm, 97.5)), p_a_not_better=float(np.mean(bm >= 0)))


def parent_weights(groups) -> np.ndarray:
    """Sample weights 1/n_g so that every Apollo parent carries equal total weight."""
    g = pd.Series(np.asarray(groups))
    return (1.0 / g.map(g.value_counts())).to_numpy(float)


def outer_splits(groups, n_splits=5, repeat=0):
    """Deterministic shuffled grouped folds: parents are randomly assigned to folds."""
    ug = np.unique(groups)
    rng = np.random.default_rng(1000 + repeat)
    perm = rng.permutation(ug)
    fold_of = {g: i % n_splits for i, g in enumerate(perm)}
    f = np.array([fold_of[g] for g in groups])
    return [(np.where(f != k)[0], np.where(f == k)[0]) for k in range(n_splits)]


def write_json(obj, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, default=str))
