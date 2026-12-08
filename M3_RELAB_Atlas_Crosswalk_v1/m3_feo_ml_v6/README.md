# m3_feo_ml_v6 — bounded FeO, Is/FeO maturity and mineral type from M3-basis spectra

**Trained models:** [trained_models/README.md](trained_models/README.md) (download and run). **Overview:** [MODELS_GUIDE.md](MODELS_GUIDE.md) lists every model, its accuracy, how to run it on RELAB or M3 spectra, and links to all scatter plots.

v6 is a clean restart on top of the prior attempts (v2–v5, `lucey_feature_analysis_v1`).
It reads the same validated inputs and leaves every earlier folder unchanged.
All code, results, scatter plots and the paper draft live in this folder.

**Priorities, as requested.** (1) FeO predictions that stay inside physical bounds, tested on a
much wider set of models. (2) Is/FeO maturity. (3) Mineralogical type from broad spectral-curve
features, with optimized rules and FeO assigned by type. Everything is compared with
Lucey and Kumar on the same Apollo parents.

Paper draft: [`paper/m3_feo_isfeo_mineral_v6.tex`](paper/m3_feo_isfeo_mineral_v6.tex).
Reproduce everything: `bash m3_feo_ml_v6/run_all.sh` (run from `M3_RELAB_Atlas_Crosswalk_v1/`; about 2–3 h on 4 cores).

## Inputs (read-only)

| input | used for |
|---|---|
| `data/ml_combined_v2/m3_feo_isfeo_ground_truth_v2.csv` | 524 RELAB spectra on 74 M3 bands with FeO (523/107 parents), direct FeO (105/33), Is/FeO (113/29) |
| `data/relab_m3_v1/relab_m3_spectra.csv` | all 1437 RELAB Apollo spectra on the M3 basis (1022 with 0.50–2.50 µm coverage are used for mineral typing) |
| `data/lucey_feature_analysis_v1/relab_spectral_features_mineralogy.csv` | RELAB material type, specimen name and description, used for metadata mineral labels |
| `Calibration/M3G20081211_RDN_BPF.csv` | official M3 band responses, used to convolve the Adams spectra |
| `data/adams-.../wavelength_corrected_data/cls*.txt` + `inputs/adams_measurement_crosswalk_expanded_v2.csv` (copied from branch `claude/adams-atlas-crosswalk-v2`, 7aabc82) + `data/adams_id_lists/adams_atlas_crosswalk_validated.csv` | 95 validated Adams spectra (93 with full coverage, 64 samples) with Bhatt (2012) FeO and Is/FeO, used as an **independent external test** |
| `lucey_feature_analysis_v1/mineral_rules.json` | legacy rules, scored unchanged as a baseline |

**One data correction (target `feo_clean`).** Of the 45 spectra of RELAB *mineral separates* in the v2 table,
28 carry only the bulk-rock FeO of their Apollo parent. For example, a
plagioclase separate from 15058 is labelled 20.1 wt.% FeO. `feo_clean` drops those 28 spectra
(495 spectra and 107 parents remain). The original `feo_wt_percent_mean` is still reported for comparability with v3–v5.

## Code

| module | what it does |
|---|---|
| `common.py` | paths, M3 band centres, loaders, parent-level metrics, parent bootstrap, shuffled grouped folds |
| `features.py` | **31 broad spectral-curve descriptors**: convex-hull continuum; band I/II centre (quadratic-refined), depth, FWHM width, area, asymmetry; band-area ratio; 1.25 µm inflection; linear fit (slope, intercept, RMS); mean reflectance; UV/NIR log-slopes; legacy straight-line D1/D2/S; Lucey/Kumar plane coordinates, angle and OMAT |
| `links.py` | bounded target links: `logit` with cap U (FeO in (0, U)), `log` (Is/FeO > 0), `identity` (unbounded reference). No clipping. |
| `models.py` | **21 regressors**: ridge, elastic net, Bayesian ridge, ARD, Huber, PLS, PCR, spline-GAM, kernel ridge (RBF, Laplacian), SVR-RBF, GP (ARD Matérn), k-NN, RF, ExtraTrees, GBR-Huber, HistGB, XGBoost, LightGBM, monotone-constrained HistGB, MLP, plus a committee mean (ET, HGB, SVR, KRR, GP) fixed before any v6 result was seen |
| `baselines.py` | published Lucey/Kumar (principal and atan2 branches); Lucey/Kumar **recalibrated per outer fold** (origin + linear, or bounded logistic); for Is/FeO, OMAT mapped to Is/FeO by `log(Is/FeO)=a+b·OMAT` |
| `run_regression.py` | nested parent-grouped CV: 5 outer folds × 3 repeats, inner GroupKFold(4) tuning on parent MAE after the inverse link, training weights 1/n_spectra per parent |
| `analyze.py` | repeat-averaged ranking, parent-bootstrap CIs, **paired bootstrap vs Lucey/Kumar on exactly matched parents** |
| `adams.py`, `external.py` | Adams → M3 convolution; external test (train on all RELAB, predict Adams); Adams-augmented Is/FeO CV |
| `mineral_labels.py`, `mineral_types.py` | metadata labels (8 types), legacy rules, optimized decision list (14 thresholds fitted by differential evolution inside CV), CART, nearest centroid, LDA, logistic, SVM, RF; FeO from type |
| `plots.py`, `figures.py` | truth-vs-held-out-prediction scatters (parent means), comparison panels, confusion matrices |
| `deploy.py` | fit deployable bounded models on all data and apply them to an M3 CSV (`m3_b01..m3_b74`), with domain flags |
| `link_ablation.py` | identity vs logit-100 vs logit-50 on the same folds |

## Headline results (Apollo parents held out; metrics on parent means)

### Priority 1 — FeO (combined target, 107 parents, 3 repeats)

| method | link | parents | MAE (wt.%) | RMSE | R² | held-out range (wt.%) |
|---|---|---:|---:|---:|---:|---|
| **SVR-RBF** | logit, cap 50 | 107 | **1.99 ± 0.13** | 2.97 | 0.76 | 0.20–30.0 |
| SVR-RBF | logit, cap 100 | 107 | 2.03 ± 0.15 | 3.05 | 0.75 | 0.22–35.2 |
| committee mean | logit, cap 50 | 107 | 2.04 ± 0.06 | 3.03 | 0.75 | 0.40–21.5 |
| random forest | logit, cap 50 | 107 | 2.07 ± 0.10 | 3.15 | 0.73 | 0.40–20.9 |
| v5 best (HistGB, logit) | logit | 107 | 2.24 | 3.27 | 0.71 | 0.51–22.5 |
| Kumar published, power, principal | – | **101** | 2.63 | 3.49 | 0.66 | undefined for 6 parents |
| Lucey recalibrated per fold, bounded | logistic | 107 | 3.15 | 4.17 | 0.53 | 0.17–21.6 |
| Lucey published, atan2 branch | – | 107 | 3.87 | 7.22 | −0.40 | −6.9 to 101 |
| Lucey published, principal | – | 107 | 6.57 | 13.5 | −3.90 | −34.9 to 19.8 |
| training-parent mean (null) | – | 107 | 5.47 | 6.16 | −0.02 | – |

On exactly Kumar's 101 parents, SVR-RBF (cap 50) has MAE 1.77 against Kumar's 2.63. The paired
parent-bootstrap difference is −0.86 wt.% (95% CI −1.22 to −0.51). All eight leading ML models beat
Kumar on matched parents with CIs that exclude zero
(`results/regression/feo_cap50/paired_vs_baselines.csv`). Kumar *looks* strong on the scatter plots
partly because the 6 parents where its power law is undefined are dropped.

**Bounds.** With the logit link, no held-out prediction from any of the 21 models is negative
or reaches 100%. Without it (identity link), 14 of 21 models produce negative held-out FeO. A cap of 100 wt.%
still lets linear and kernel models output 50–100 wt.% on unusual spectra. The **50 wt.% "lunar-plausible" cap**
(ilmenite has 47 wt.% FeO) removes this and slightly improves accuracy for 20 of 21 models
(`results/regression/link_ablation_feo_repeat0.md`). We recommend the cap-50 logit link for M3.

Other FeO targets: `feo_clean` gives committee 1.94 and SVR 1.99. On direct-only chemistry
(33 parents), SVR (cap 50) gives 2.71 versus Kumar 3.50 on 31 parents (paired −0.93, CI −1.77 to −0.08).

### Priority 2 — Is/FeO maturity (29 parents, 3 repeats)

| method | link | MAE | RMSE | R² |
|---|---|---:|---:|---:|
| **SVR-RBF** | logit, cap 150 | **8.91 ± 0.50** | 11.98 | 0.79 |
| kernel ridge RBF | log | 9.54 | 12.91 | 0.76 |
| committee mean | log | 10.80 | 14.46 | 0.69 |
| v4 best (GP raw, unbounded, 6% negative) | – | 14.25 | 17.29 | 0.56 |
| Kumar OMAT → Is/FeO, recalibrated | log | 19.51 | 23.54 | 0.19 |
| Lucey OMAT → Is/FeO, recalibrated | log | 19.60 | 23.63 | 0.18 |
| null | – | 22.90 | 27.77 | −0.13 |

The paired difference of SVR against the best OMAT baseline is −10.7 (CI −15.9 to −5.4). Every bounded Is/FeO prediction is positive.
**Caveat:** in the external test below, the 29-parent Is/FeO models transfer poorly. Train the
deployed Is/FeO model on RELAB+Adams (80 sample groups; `deploy.py` does this).

### External laboratory test — Adams spectra (64 samples, Bhatt 2012 chemistry)

Models trained on all RELAB data were applied unchanged to the Adams spectra:

* **FeO:** Kumar published power gets MAE 2.51. ML gets 2.55–2.75 (GP 2.57, committee 2.56–2.68, RF 2.66).
  All methods, Kumar included, underpredict by about 2.4 wt.% (they compress high-FeO mare soils).
  This is a systematic laboratory/chemistry offset, not an ML artefact. Rank correlation stays high
  (Spearman 0.89–0.93). This is the best Apollo-only proxy for the shift to orbital M3. Expect the ML
  advantage seen in cross-validation to shrink under shift unless the spectra are radiometrically harmonized.
* **Is/FeO:** k-NN gets 10.6 and OMAT-recalibrated baselines 11.5. SVR/GP trained on 29 parents get 17–19,
  so they do not transfer. With Adams added to the training groups (CV over 80 groups),
  SVR reaches 9.8 on RELAB parents and 10.3 on Adams samples.

### Priority 3 — mineralogical type (1022 spectra, 8 metadata types, 3×5 grouped CV)

| classifier | parent-weighted balanced acc. (8 types) | balanced acc. (7 mineral classes) |
|---|---:|---:|
| random forest on band-shape features | **0.67** | 0.65 |
| logistic / LDA on band-shape features | 0.64 / 0.62 | 0.65 / 0.65 |
| nearest centroid (prototype) | 0.56 | 0.57 |
| **optimized rule list (14 thresholds)** | **0.56** | 0.59 |
| CART depth 4 | 0.52 | 0.54 |
| random forest on raw 74 bands | 0.51 | 0.51 |
| legacy `mineral_rules.json` | 0.20 | 0.24 |

The optimized rules (`results/mineral_types/mineral_rules_v6_optimized.json`) almost triple the
legacy rules' balanced accuracy. They identify opaque (100%), olivine (69%), plagioclase (68%) and
pyroxene (62%) well. Their weak point is separating glass, mare soil, highland soil and breccia,
which all have weak bands. Broad band-shape features beat raw bands for every classifier family.

**FeO from type.** Predicted type mapped to an a-priori typical FeO (no fitting) gives FeO MAE
**2.51 wt.%** (RF type + literature value, 107 parents). That is better than Kumar (2.63 on 101) and all Lucey
variants, but behind direct ML regression (1.9–2.0). Knowing the true metadata type gives 2.30 (oracle).
The optimized rules + literature value give 3.39, and the legacy rules 4.55.

## Results layout

```
results/regression/<run>/   metrics_by_run.csv, SUMMARY.md/.csv, paired_vs_baselines.csv,
                            oof_predictions.csv.gz, chosen_params.json, run_config.json,
                            scatter/<method>__<link>.png, scatter_comparison.png
   runs: feo, feo_cap50, feo_clean, feo_direct, feo_direct_cap50, is_feo,
         feo_link_identity, feo_link_logit_cap50, is_feo_adams_augmented
results/regression/link_ablation_feo_repeat0.{csv,md}
results/external_adams/{feo,feo_clean,is_feo}/   adams_external_metrics.csv, predictions
results/adams/adams_m3_spectra.csv               Adams spectra on the M3 basis
results/mineral_types/                           metrics, confusion matrices, OOF types, rule thresholds,
                                                 mineral_rules_v6_optimized.json, FeO-by-type metrics
results/figures/                                 paper figures
paper/                                           first-draft manuscript (LaTeX) + figures it uses
```

## M3 application (`m3/`)

Real M3 data (M3G20090528T213152, RFL 3.22 GB, 31,166 lines × 304 samples × 85 bands) could not be
downloaded from this cloud environment: the proxy returns 403 for `planetarydata.jpl.nasa.gov` (and the
ODE / PDS hosts). Run steps 1–3 on TACC (or allowlist the host), following
`M3_CLAUDE_CLOUD_RUNBOOK_v1_2026-11-30.txt` from the v7 archive.

1. Stage-1 extraction (v7 archive script): one headerless TSV per band 3–85 plus `{P}_stage1_manifest.json`
   (≈16 MB per 48 lines, so ≈10 GB for the full cube).
2. v7 noise explorer (`noncurve_score`, definition unchanged) and v1 mineral classifier (optional).
3. Fit M3-compatible models (bands 3–74) and apply:

```bash
export M3V6_FIRST_BAND=3
python -m m3_feo_ml_v6.deploy fit --out models_v6_m3/
python -m m3_feo_ml_v6.m3.apply_stage1 --stage1-dir STAGE1 --prefix M3G20090528T213152 \
    --models models_v6_m3/ --output-dir v6out/ --noise-grid NOISE/..._noncurve_score.tsv \
    [--mineral-dir MINERAL/] [--smooth-window 7] [--max-lines 480 for a test]
```
Outputs `.npy` grids (feo_svr, feo_committee, spread, feo_from_type, is_feo_svr, is_feo_knn, type_rf,
type_rules, mahalanobis_d2, domain_flag), a summary JSON and a quicklook PNG. Domain flag bits: 1 invalid,
2 Mahalanobis outlier, 4 committee spread > 3 wt.%, 8 noisy (non-curve robust z > 8).

M3-compatible CV (bands 3–74): FeO SVR 2.03, committee 2.04, RF 2.07 wt.%; Is/FeO SVR 8.70
(`results/regression/*m3compat*`). No accuracy loss against the full band set.

**Synthetic check** (`m3/make_fixture_cube.py`): a 48×304×85 ENVI cube built from RELAB spectra with clean,
white-noise (0.002/0.005/0.010), spike and dropout columns ran through extractor → v7 noise → v1 classifier →
`apply_stage1`. Committee FeO MAE vs truth: clean 0.79, dropouts 0.78, spikes 0.83 (2.52 without despike),
white 1.34/1.88/2.58 (SG window 7: 1.16/1.63/2.13). These are training spectra, so this tests the pipeline
and noise sensitivity, not accuracy on the Moon. Figure: `m3/figure_noise.py`.

For a CSV of pixels already on the 74-band basis, `python -m m3_feo_ml_v6.deploy apply --models ... --input
pixels.csv --output pred.csv` still works. Binaries and cubes are not committed.

## Paper

`paper/m3_feo_isfeo_mineral_v6.tex` (RELAB-focused draft; Adams is a short side check; M3 section describes
the chain and the synthetic test). `paper/m3_feo_isfeo_mineral_v6_quickread.pdf` is a quick-read rendering made
by `paper/build_quick_pdf.py` (pandoc + matplotlib mathtext + weasyprint), because no TeX distribution could
be installed here. Compile the .tex with pdflatex for the real layout.

## Caveats

* 107 FeO parents and 29 Is/FeO parents. Most FeO targets are parent-level, not specimen-level.
* Paired comparisons use OOF predictions averaged over the 3 repeats (still strictly held out).
* Mineral labels come from metadata. Olivine (3 parents) and opaque (2 parents) are thin, and no spinel spectra qualified.
* Laboratory-to-orbit shift (photometry, space weathering of the regolith surface, calibration, noise) is
  untested here. The Adams test shows that a shift of this kind can remove the ML advantage.
* The ChatGPT share link given for context could not be read: only the page title came through.

Environment used: Python 3.13, scikit-learn 1.9.1, numpy 2.5, pandas 3.0, xgboost 3.4, lightgbm 4.7.
