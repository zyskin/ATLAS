# Trained v6 models: download, run, retrain

Self-contained instructions for the project owner and for another AI (2026-12-08).

**Short answer:** yes, the trained models (all fitted parameters) are now on GitHub. Download two
files and run one command. Retraining is optional, takes about 2 minutes, and is only needed if your
scikit-learn version differs from the one used for training (1.9.1).

- Repository: `https://github.com/zyskin/ATLAS`, branch **`claude/feo-ml-v6`**
- Folder: [`M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/trained_models/`](https://github.com/zyskin/ATLAS/tree/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/trained_models)

## 1. What is saved

Two bundles. Each is one `joblib` file holding every fitted model, plus a `bundle_info.json` that
lists bands, hyper-parameters, rule thresholds, library versions and the file's SHA-256.

| Bundle | Use it for | Bands | File |
|---|---|---|---|
| `m3_bands3_74/` | **real M3 data** (Stage-1 drops bands 1–2), and RELAB/lab spectra | M3 global bands 3–74 (535–2537 nm) | [m3_feo_ml_v6_models.joblib](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/trained_models/m3_bands3_74/m3_feo_ml_v6_models.joblib) (6.3 MB), [bundle_info.json](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/trained_models/m3_bands3_74/bundle_info.json) |
| `full_bands1_74/` | lab spectra that cover 461–2537 nm | bands 1–74 | [m3_feo_ml_v6_models.joblib](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/trained_models/full_bands1_74/m3_feo_ml_v6_models.joblib) (9.1 MB), [bundle_info.json](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/trained_models/full_bands1_74/bundle_info.json) |

SHA-256: `m3_bands3_74` 5baacf828def67dcb1ef35133249069cb75a37d19981bc3cf0d4f5f97949ee9b;
`full_bands1_74` c914f575a26689a23c178902e0e2b2eb0686373164e9142bc7f05a9790c786ca.

Contents of each bundle (all trained on every available Apollo sample):

| Key | Model | Output | Held-out Apollo accuracy (parent-grouped CV) |
|---|---|---|---|
| `feo.svr_rbf` | RBF SVR on 31 band-shape descriptors + bands, logit link, 0 < FeO < 50 wt.% | FeO | MAE 2.03 wt.% (bands 3–74), 1.99 (1–74) |
| `feo.{extra_trees,hist_gbm,svr_rbf,kernel_ridge_rbf,gp_ard}` | committee members, each bounded | FeO; mean = committee, max−min = spread | committee MAE 2.04 |
| `is_feo.svr_rbf` | RBF SVR, logit link, 0 < Is/FeO < 150, trained on RELAB + Adams | Is/FeO | MAE 8.7–8.9 (RELAB CV); 9.8 RELAB / 10.3 Adams with Adams added |
| `is_feo.knn` | k-NN (k = 7) on descriptors, RELAB + Adams | Is/FeO cross-check | – |
| `type.random_forest_shape` | random forest, 500 trees, 31 descriptors | 8 mineral types | balanced accuracy 0.67 |
| `type.rule_thresholds` | optimized 14-threshold rule list | 8 mineral types | 0.56 |
| `domain` | descriptor mean, inverse covariance, 99th-percentile distance | out-of-domain flag | – |

For comparison, published Kumar FeO has MAE 2.63 and Lucey 3.87 wt.% on the same samples. Scatter
plots: see [MODELS_GUIDE.md §4](https://github.com/zyskin/ATLAS/blob/claude/feo-ml-v6/M3_RELAB_Atlas_Crosswalk_v1/m3_feo_ml_v6/MODELS_GUIDE.md).

## 2. Setup (once)

The bundles are scikit-learn pickles, so they need the package code and matching library versions.

```bash
git clone -b claude/feo-ml-v6 https://github.com/zyskin/ATLAS.git
cd ATLAS/M3_RELAB_Atlas_Crosswalk_v1          # run every command below from here
python3.13 -m venv .venv && source .venv/bin/activate
pip install -r m3_feo_ml_v6/trained_models/requirements-pinned.txt
```

If you cannot install scikit-learn 1.9.1, install `m3_feo_ml_v6/requirements.txt` instead and retrain
(section 5). Loading a pickle with another scikit-learn version may fail or warn.

Check the install with the bundled example (4 RELAB spectra already on the M3 band basis):

```bash
python -m m3_feo_ml_v6.predict --models m3_feo_ml_v6/trained_models/full_bands1_74 \
    --m3-csv m3_feo_ml_v6/trained_models/example_input_m3_bands.csv --output check.csv
# compare check.csv with m3_feo_ml_v6/trained_models/example_expected_output_full_bands.csv
```

## 3. Predict FeO, Is/FeO and type

`predict.py` reads the band mode from `bundle_info.json`, so no environment variable is needed.

**RELAB or any lab spectrum** (two columns: wavelength in nm or µm, reflectance):
```bash
python -m m3_feo_ml_v6.predict --models m3_feo_ml_v6/trained_models/m3_bands3_74 \
    --spectra my_spectrum1.txt my_spectrum2.csv --output pred.csv
```

**RELAB spectra from the long table in the repo** (id, wavelength_nm, reflectance):
```bash
python -m m3_feo_ml_v6.predict --models m3_feo_ml_v6/trained_models/m3_bands3_74 \
    --long relab_raw_native_2026-10-04/relab_spectral_points.csv --id-col measurement_id \
    --ids c1ls21 c1lr154 --output pred.csv
```
Lab spectra are converted to M3 bands with the official band responses
(`Calibration/M3G20081211_RDN_BPF.csv`), exactly as the training data were.

**M3 pixels as a table**: CSV with columns `m3_b01 … m3_b74` (M3 global-mode bands 1–74, reflectance;
bands 1–2 may be empty for `m3_bands3_74`). Extra columns such as line, sample, lat, lon are copied
through.
```bash
python -m m3_feo_ml_v6.predict --models m3_feo_ml_v6/trained_models/m3_bands3_74 \
    --m3-csv m3_pixels.csv --output pred.csv
```

**Whole M3 cube** (e.g. M3G20090528T213152: 31,166 lines × 304 samples × 85 bands, RFL 3.22 GB):
1. Download the RFL, LOC and OBS files from PDS (`planetarydata.jpl.nasa.gov`).
2. Run Stage-1 extraction and the v7 noise explorer from `M3_noise_mineral_TACC_v7_2026-11-30.tar.gz`,
   following `M3_CLAUDE_CLOUD_RUNBOOK_v1_2026-11-30.txt`. This gives one TSV per band 3–85 (about 10 GB)
   and a non-curve noise score.
3. Apply the models:
```bash
export M3V6_FIRST_BAND=3      # must match the bundle (3 for m3_bands3_74)
python -m m3_feo_ml_v6.m3.apply_stage1 --stage1-dir STAGE1_DIR --prefix M3G20090528T213152 \
    --models m3_feo_ml_v6/trained_models/m3_bands3_74 --output-dir v6out/ \
    --noise-grid NOISE_DIR/M3G20090528T213152_noise_smooth_spline_noncurve_score.csv \
    [--smooth-window 7] [--max-lines 480   # quick test on the first 480 lines]
```
It writes per-pixel `.npy` grids (`feo_svr`, `feo_committee`, `feo_committee_spread`, `feo_from_type`,
`is_feo_svr`, `is_feo_knn`, `type_rf`, `type_rules`, `mahalanobis_d2`, `domain_flag`), a summary JSON
and a quicklook PNG. This exact command was verified on a synthetic M3-format cube.

### Output columns (`predict.py`)

| Column | Meaning |
|---|---|
| `feo_committee_mean` | **recommended FeO** (wt.%), always 0–50 |
| `feo_committee_spread` | max − min of the 5 members, an uncertainty indicator |
| `feo_svr_rbf` | best single FeO model |
| `feo_extra_trees`, `feo_hist_gbm`, `feo_kernel_ridge_rbf`, `feo_gp_ard` | committee members |
| `is_feo_svr_rbf` | **recommended Is/FeO**, always 0–150 |
| `is_feo_knn` | Is/FeO cross-check |
| `type_rf`, `type_rules` | mineral type (plagioclase, pyroxene, olivine, opaque, glass, soil_mare, soil_highland, breccia) |
| `feo_from_type` | typical FeO of the predicted type |
| `mahalanobis_d2` | distance from the training spectra in descriptor space |
| `domain_flag` | bits: 1 invalid spectrum, 2 outside training domain, 4 committee spread > 3 wt.% (cube: 8 noisy) |

## 4. Using a bundle directly in Python

```python
import os; os.environ["M3V6_FIRST_BAND"] = "3"   # set BEFORE importing the package; match the bundle
from pathlib import Path
from m3_feo_ml_v6 import deploy

b = deploy.load_bundle(Path("m3_feo_ml_v6/trained_models/m3_bands3_74"))
print(b.keys())   # feo, is_feo, type, domain, first_band
deploy.apply(Path("m3_feo_ml_v6/trained_models/m3_bands3_74"), Path("m3_pixels.csv"), Path("pred.csv"))
```

Each `b["feo"][name]["model"]` is a fitted `LinkedRegressor` (see `links.py`). Its `.predict(X)` already
returns FeO in wt.%. `X` comes from `features.design_matrix(df, b["feo"][name]["family"])`, where `df`
holds the bands and the 31 descriptors from `features.feature_table`. `deploy.apply` does all of this.

## 5. Retrain locally and save the training state

Training data are in the repository, so no download is needed:
`data/ml_combined_v2/m3_feo_isfeo_ground_truth_v2.csv` (RELAB spectra with FeO and Is/FeO),
`data/relab_m3_v1/relab_m3_spectra.csv` (mineral typing), and the Adams spectra and crosswalk in
`data/adams-20220223T225406Z-001/`, `data/adams_id_lists/` and `m3_feo_ml_v6/inputs/`.

```bash
pip install -r m3_feo_ml_v6/requirements.txt
M3V6_FIRST_BAND=3 python -m m3_feo_ml_v6.deploy fit --out my_models/m3_bands3_74     # about 1–2 minutes
M3V6_FIRST_BAND=1 python -m m3_feo_ml_v6.deploy fit --out my_models/full_bands1_74
```

`fit` tunes hyper-parameters by Apollo-parent-grouped cross-validation, refits on all samples, and saves
`m3_feo_ml_v6_models.joblib` plus `bundle_info.json` in the output folder. That folder is the complete
training state: copy it anywhere and pass it to `--models`.

To rerun the full model comparison and scatter plots (several hours on 4 CPUs): `bash m3_feo_ml_v6/run_all.sh`.

## 6. Caveats

- The models are trained on laboratory spectra. The lab-to-orbit difference (photometric geometry,
  thermal emission beyond about 2 µm, calibration) has not been corrected and has not been tested on
  real M3 data. Watch `domain_flag` and compare with Lucey/Kumar maps.
- Is/FeO rests on 29 RELAB parents plus 64 Adams samples, so treat it as less certain than FeO.
- Mineral labels come from sample metadata. Olivine and opaque have very few training samples.
