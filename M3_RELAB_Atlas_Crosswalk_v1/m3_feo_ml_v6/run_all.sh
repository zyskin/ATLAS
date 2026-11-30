#!/usr/bin/env bash
# Reproduce every v6 result from M3_RELAB_Atlas_Crosswalk_v1/ (about 2-3 h on 4 cores).
set -euo pipefail
cd "$(dirname "$0")/.."
pip install -r m3_feo_ml_v6/requirements.txt
python -m m3_feo_ml_v6.adams                                   # Adams spectra -> M3 bands
for T in feo feo_clean feo_direct; do
  python -m m3_feo_ml_v6.run_regression --target $T --links logit --repeats 0 1 2
done
python -m m3_feo_ml_v6.run_regression --target feo --links logit --cap 50 --repeats 0 1 2 --tag cap50
python -m m3_feo_ml_v6.run_regression --target feo_direct --links logit --cap 50 --repeats 0 1 2 --tag cap50
python -m m3_feo_ml_v6.run_regression --target is_feo --links logit log --repeats 0 1 2
python -m m3_feo_ml_v6.run_regression --target feo --links identity --repeats 0 --tag link_identity
python -m m3_feo_ml_v6.run_regression --target feo --links logit --cap 50 --repeats 0 --tag link_logit_cap50
python -m m3_feo_ml_v6.link_ablation
M="svr_rbf extra_trees hist_gbm kernel_ridge_rbf gp_ard random_forest knn lightgbm"
python -m m3_feo_ml_v6.external --mode external --target feo --models $M
python -m m3_feo_ml_v6.external --mode external --target feo_clean --models $M
python -m m3_feo_ml_v6.external --mode external --target is_feo --models $M --links logit log
python -m m3_feo_ml_v6.external --mode augment --models svr_rbf kernel_ridge_rbf extra_trees knn ridge --links logit log
python -m m3_feo_ml_v6.mineral_types
R=m3_feo_ml_v6/results/regression
for r in feo feo_cap50 feo_clean feo_direct feo_direct_cap50 is_feo feo_link_identity feo_link_logit_cap50; do
  python -m m3_feo_ml_v6.analyze --run $R/$r
done
P=("svr_rbf|logit" "committee_mean|logit" "random_forest|logit" "kumar_published_power_principal|published" "lucey_published_atan2_2pi|published" "lucey_refit_bounded|refit")
for r in feo feo_cap50 feo_clean feo_direct feo_direct_cap50; do
  python -m m3_feo_ml_v6.plots --run $R/$r --panels "${P[@]}" --clip-view -6 30
done
python -m m3_feo_ml_v6.plots --run $R/is_feo --panels "svr_rbf|logit" "kernel_ridge_rbf|log" "committee_mean|logit" "lucey_omat_refit_origin|refit" "kumar_omat_refit_origin|refit" "null_parent_mean|none"
python -m m3_feo_ml_v6.figures
