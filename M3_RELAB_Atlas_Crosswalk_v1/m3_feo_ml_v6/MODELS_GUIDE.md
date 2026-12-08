# FeO, Is/FeO and mineral-type models: what exists, where, and how to run them

Written for the project owner and for another AI picking up the work (2026-12-07).
Repository: `zyskin/ATLAS`. All v6 work is on branch **`claude/feo-ml-v6`** in
`M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/`. Earlier folders (`m3_feo_ml_preliminary`, `v2`–`v5`)
are unchanged and are on branch `claude/bounded-feo-v5` (and inherited by `claude/feo-ml-v6`).

Base URL used below: `https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/`

## 1. Models in one table

| Output | Model actually deployed (v6) | Training data | Validated accuracy (Apollo parents held out) |
|---|---|---|---|
| FeO (wt.%) | RBF **SVR**, logit link, bound 0 < FeO < 50 | 523 RELAB spectra, 107 Apollo parents | MAE 1.99 wt.% (all bands); 2.03 on M3 bands 3–74 |
| FeO (wt.%) | **Committee** = mean of ExtraTrees, HistGB, SVR, kernel ridge, GP (each bounded 0–50) | same | MAE 2.04 |
| FeO uncertainty | committee spread (sd of members), flag when > 3 wt.% | – | – |
| Is/FeO | RBF **SVR**, logit link, bound 0 < Is/FeO < 150 | RELAB (29 parents) + Adams (64 samples) | MAE 8.9 (RELAB-only CV); 9.8 RELAB / 10.3 Adams with Adams added |
| Is/FeO | distance-weighted **k-NN** on band-shape features | RELAB + Adams | MAE 10.6 on Adams when trained on RELAB only |
| Mineral type (8 classes) | **Random forest** on 31 band-shape descriptors | 1022 RELAB spectra, metadata labels | balanced accuracy 0.67 |
| Mineral type | **Optimized rule list** (14 thresholds on band centre/width/depth/BAR, linear fit, mean reflectance) | same | balanced accuracy 0.56 (old `mineral_rules.json`: 0.20) |
| FeO from type | typical FeO per predicted type | – | MAE 2.5 wt.% |
| Baselines | Lucey (2000) and Kumar M3 FeO, published and refitted; OMAT → Is/FeO | – | Kumar 2.63, Lucey 3.87 (published); OMAT 19.5 |

Also evaluated in cross-validation but not deployed: ridge, elastic net, Bayesian ridge, ARD, Huber,
PLS, PCR, spline GAM, kernel ridge (RBF/Laplacian), GP, random forest, ExtraTrees, Huber GBM,
HistGBM, XGBoost, LightGBM, monotone HistGBM, MLP (21 regressors in all).

Every FeO and Is/FeO output is inside its interval by construction (sigmoid of the regressor
output times the bound). Nothing is clipped.

## 2. Where things are

| What | Link |
|---|---|
| Package and README | [m3_feo_ml_v6/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6) |
| Fit / apply deployable models | [deploy.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/deploy.py) |
| Any lab spectrum → M3 74 bands | [spectra_to_m3.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/spectra_to_m3.py) |
| Apply to M3 Stage-1 cube grids | [m3/apply_stage1.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/m3/apply_stage1.py) |
| Synthetic M3 cube for testing | [m3/make_fixture_cube.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/m3/make_fixture_cube.py) |
| Band-shape descriptors | [features.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/features.py) |
| Bounded links | [links.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/links.py) |
| Model zoo | [models.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/models.py) |
| Lucey / Kumar baselines | [baselines.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/baselines.py) |
| Cross-validation runner | [run_regression.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/run_regression.py) |
| Mineral types (rules, classifiers) | [mineral_types.py](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/mineral_types.py) |
| Paper draft (.tex + quick PDF) | [paper/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/paper) |
| Full rerun script | [run_all.sh](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/run_all.sh) |

**Trained models are committed** in [trained_models/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/trained_models)
(see its README). Run them with `python -m m3_feo_ml_v6.predict`. `deploy fit` retrains them in about 2 minutes.

## 3. Running the models on real spectra

Setup (once), from the `M3_RELAB_Atlas_Crosswalk_v1/` directory:

```bash
git clone -b claude/feo-ml-v6 https://github.com/zyskin/ATLAS.git && cd ATLAS/M3_RELAB_Atlas_Crosswalk_v1
pip install -r m3_feo_ml_v6/requirements.txt
```

**Choose the band set.** Real M3 Stage-1 data keep source bands 3–85, so bands 1–2 (461, 501 nm)
are missing. Use the M3-compatible models (`M3V6_FIRST_BAND=3`) for M3, which lose no accuracy. For
lab spectra either setting works. The variable must have the same value at `fit` and at `apply`
(the code checks).

```bash
export M3V6_FIRST_BAND=3
python -m m3_feo_ml_v6.deploy fit --out models_v6_m3/
```

### 3a. RELAB or other laboratory spectra (wavelength, reflectance)

```bash
# from the RELAB native point table already in the repo
python -m m3_feo_ml_v6.spectra_to_m3 --long relab_raw_native_2026-10-04/relab_spectral_points.csv \
    --id-col measurement_id --ids c1ls21 c1lr154 --out my_m3.csv
# or from your own two-column files (nm or µm, comma/tab/space separated)
python -m m3_feo_ml_v6.spectra_to_m3 --files spec1.txt spec2.csv --out my_m3.csv

python -m m3_feo_ml_v6.deploy apply --models models_v6_m3/ --input my_m3.csv --output my_pred.csv
```

`spectra_to_m3` uses the same PCHIP + official M3 band-response integration as the training set
(checked: it reproduces the stored training bands to 1e-10). The spectrum must cover 535–2537 nm
(M3-compatible) or 461–2537 nm (full).

### 3b. M3 pixels already as a table

Any CSV with columns `m3_b01 … m3_b74` (M3 global-mode bands 1–74, reflectance; bands 1–2 can be
empty with `M3V6_FIRST_BAND=3`) goes straight into `deploy apply`.

### 3c. Whole M3 cube (M3G20090528T213152, 31,166 × 304 × 85, RFL 3.22 GB)

1. Download RFL/LOC/OBS from PDS (`planetarydata.jpl.nasa.gov`; blocked in the Claude cloud
   environment, so do this on TACC or allowlist the host).
2. Stage-1 extraction and the v7 noise explorer from `M3_noise_mineral_TACC_v7_2026-11-30.tar.gz`,
   per `M3_CLAUDE_CLOUD_RUNBOOK_v1_2026-11-30.txt` (about 10 GB of band TSVs; about 40 minutes for
   the noise step).
3. Apply:

```bash
export M3V6_FIRST_BAND=3
python -m m3_feo_ml_v6.m3.apply_stage1 --stage1-dir STAGE1_DIR --prefix M3G20090528T213152 \
    --models models_v6_m3/ --output-dir v6out/ --noise-grid NOISE_DIR/<prefix>_noncurve_score.tsv \
    [--mineral-dir MINERAL_V1_DIR] [--smooth-window 7] [--max-lines 480   # quick test only]
```

### Outputs

`deploy apply` (CSV), one row per spectrum:
`feo_svr_rbf`, `feo_committee_mean`, `feo_committee_spread`, the five member FeO values,
`is_feo_svr_rbf`, `is_feo_knn`, `mahalanobis_d2`, `domain_flag`.

`apply_stage1` (per-pixel `.npy` grids plus a summary JSON and quicklook PNG): `feo_svr`, `feo_committee`,
`feo_committee_spread`, `feo_from_type`, `is_feo_svr`, `is_feo_knn`, `type_rf`, `type_rules`,
`mahalanobis_d2`, `domain_flag`.

`domain_flag` bits: 1 invalid spectrum; 2 outside the RELAB training domain (Mahalanobis distance in
descriptor space beyond the 99th training percentile); 4 committee spread > 3 wt.%; 8 noisy (v7
non-curve robust z > 8; cube only). Treat flagged pixels with caution.

**Recommended outputs:** FeO from `feo_committee_mean` (or `feo_svr_rbf`), with `feo_committee_spread` as
its uncertainty. Is/FeO from `is_feo_svr_rbf`, cross-checked with `is_feo_knn`. Mineral type from
`type_rf`.

**Caveat:** every model is trained on laboratory spectra. The lab-to-orbit difference (photometry,
thermal tail beyond ~2 µm, calibration) has not been corrected or tested on real M3 yet. Use the
domain flag, and compare with Lucey/Kumar maps.

## 4. Scatter plots (truth vs held-out prediction, Apollo parents)

Every point is an Apollo parent sample predicted by a model that never saw any spectrum of that
parent (nested, parent-grouped cross-validation). Base:
`https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/`

**Deployed models (M3-compatible, bands 3–74):**
- FeO overview: [results/regression/feo_m3compat_cap50/scatter_comparison.png](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/feo_m3compat_cap50/scatter_comparison.png)
- FeO SVR: [.../feo_m3compat_cap50/scatter/svr_rbf__logit.png](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/feo_m3compat_cap50/scatter/svr_rbf__logit.png)
- FeO committee: [.../feo_m3compat_cap50/scatter/committee_mean__logit.png](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/feo_m3compat_cap50/scatter/committee_mean__logit.png)
- Is/FeO overview: [results/regression/is_feo_m3compat/scatter_comparison.png](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/is_feo_m3compat/scatter_comparison.png)
- Is/FeO SVR: [.../is_feo_m3compat/scatter/svr_rbf__logit.png](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/is_feo_m3compat/scatter/svr_rbf__logit.png)
- Is/FeO k-NN: [.../is_feo_m3compat/scatter/knn__logit.png](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/is_feo_m3compat/scatter/knn__logit.png)

**All 21 models and the baselines, full band set** (one PNG per model in each `scatter/` folder):
- FeO, bound 50: [results/regression/feo_cap50/scatter/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/feo_cap50/scatter)
  (Kumar: `kumar_published_power_principal__published.png`; Lucey: `lucey_published_atan2_2pi__published.png`, `lucey_refit_bounded__refit.png`)
- FeO, bound 100: [results/regression/feo/scatter/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/feo/scatter)
- FeO, specimen-direct chemistry (33 parents): [results/regression/feo_direct_cap50/scatter/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/feo_direct_cap50/scatter)
- FeO, cleaned target: [results/regression/feo_clean/scatter/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/feo_clean/scatter)
- Is/FeO (logit and log links, OMAT baselines): [results/regression/is_feo/scatter/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/results/regression/is_feo/scatter)

**Multi-panel figures used in the paper:** [paper/figs/](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/paper/figs)
(`feo_ml_grid.png` 9 ML models, `feo_baselines_grid.png` Lucey/Kumar, `feo_direct_grid.png`,
`feo_m3compat_grid.png`, `link_identity_grid.png` vs `link_logit50_grid.png`, `isfeo_scatter_comparison.png`,
`feo_from_mineral_type.png`, `mineral_type_confusion.png`).

Numeric tables: `results/regression/<run>/SUMMARY.md`; out-of-fold predictions per spectrum:
`results/regression/<run>/oof_predictions.csv.gz`.

## 5. Earlier work (unchanged folders)

| Folder | What it is | Status |
|---|---|---|
| `m3_feo_ml_preliminary/` | first FeO regression on 74 M3-basis bands | superseded |
| `m3_feo_ml_v2/` | builds the combined FeO / Is/FeO ground truth (`data/ml_combined_v2/m3_feo_isfeo_ground_truth_v2.csv`), used by every later version | input to v6 |
| `m3_feo_ml_v3/` | model comparison and interpretation; `apply_feo_models_to_m3_v3.py`; methods paper `M3_FeO_Machine_Learning_Methods.tex` | unbounded; superseded |
| `m3_feo_ml_v4/` | parent-grouped experiments, ExtraTrees FeO MAE 2.29, first Is/FeO tries | superseded |
| `m3_feo_ml_v5/` | bounded FeO (logistic and positive-tanh links), HistGB/ExtraTrees MAE 2.24; `apply_bounded_feo.py` | superseded by v6 (FeO only, fewer models, no Is/FeO) |
| `lucey_feature_analysis_v1/` | `mineral_rules.json` hand-set rules | replaced by v6 optimized rules |
