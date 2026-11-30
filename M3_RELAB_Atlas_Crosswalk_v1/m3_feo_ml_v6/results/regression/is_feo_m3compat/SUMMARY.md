# is_feo_m3compat: repeat-averaged parent-level metrics (is_feo_mean)

| method                  | link   |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_120 |   coverage |
|:------------------------|:-------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|------------------------:|-----------:|
| svr_rbf                 | logit  |          29 |        8.698 |           0.358 |              5.791 |             11.016 |        11.796 |       0.794 |               4.981 |             103.779 |                       0 |          1 |
| committee_mean          | logit  |          29 |       10.82  |           0.204 |              7.319 |             14.86  |        15.39  |       0.652 |              10.184 |              91.969 |                       0 |          1 |
| kernel_ridge_rbf        | logit  |          29 |       11.204 |           0.777 |              6.911 |             14.404 |        16.741 |       0.584 |               6.205 |              96.314 |                       0 |          1 |
| ridge                   | logit  |          29 |       11.254 |           0.375 |              8.514 |             15.031 |        14.495 |       0.691 |               0     |             123.533 |                       0 |          1 |
| extra_trees             | logit  |          29 |       12.413 |           0.442 |              9.405 |             17.033 |        16.514 |       0.599 |               7.813 |              88.428 |                       0 |          1 |
| knn                     | logit  |          29 |       12.487 |           0.92  |              9.391 |             17.548 |        15.928 |       0.626 |               5.7   |              88.547 |                       0 |          1 |
| gp_ard                  | logit  |          29 |       12.951 |           1.158 |              9.647 |             18.575 |        18.173 |       0.514 |               8.06  |             100.51  |                       0 |          1 |
| lightgbm                | logit  |          29 |       13.292 |           1.302 |              9.208 |             18.601 |        19.19  |       0.459 |               4.497 |              96.889 |                       0 |          1 |
| hist_gbm                | logit  |          29 |       14.135 |           1.031 |              9.593 |             19.144 |        19.648 |       0.43  |               7.114 |              89.578 |                       0 |          1 |
| random_forest           | logit  |          29 |       14.276 |           0.723 |             10.249 |             19.621 |        19.282 |       0.454 |               8.739 |              85.611 |                       0 |          1 |
| kumar_omat_refit_origin | refit  |          29 |       19.507 |           0.561 |             15.381 |             25.317 |        23.544 |       0.185 |               0.184 |             108.632 |                       0 |          1 |
| lucey_omat_refit_origin | refit  |          29 |       19.598 |           0.585 |             15.533 |             25.439 |        23.626 |       0.18  |               0.198 |             108.745 |                       0 |          1 |
| lucey_omat_fixed_origin | refit  |          29 |       21.538 |           0.473 |             17.279 |             27.168 |        25.258 |       0.063 |               0.229 |             105.145 |                       0 |          1 |
| kumar_omat_fixed_origin | refit  |          29 |       21.627 |           0.488 |             17.381 |             27.33  |        25.349 |       0.056 |               0.206 |             106.296 |                       0 |          1 |
| null_parent_mean        | none   |          29 |       22.895 |           0.412 |             17.359 |             28.747 |        27.769 |      -0.133 |              45.317 |              55.763 |                       0 |          1 |

## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)

| model                   | baseline                       |   n_parents |   mae_a |   mae_b |    diff |   ci_lo |   ci_hi |   p_a_not_better |
|:------------------------|:-------------------------------|------------:|--------:|--------:|--------:|--------:|--------:|-----------------:|
| svr_rbf[logit]          | kumar_omat_refit_origin[refit] |          29 |   8.564 |  19.399 | -10.835 | -16.16  |  -5.491 |            0     |
| svr_rbf[logit]          | lucey_omat_refit_origin[refit] |          29 |   8.564 |  19.492 | -10.928 | -16.265 |  -5.604 |            0     |
| svr_rbf[logit]          | lucey_omat_fixed_origin[refit] |          29 |   8.564 |  21.538 | -12.975 | -18.199 |  -7.745 |            0     |
| svr_rbf[logit]          | kumar_omat_fixed_origin[refit] |          29 |   8.564 |  21.606 | -13.042 | -18.275 |  -7.783 |            0     |
| committee_mean[logit]   | kumar_omat_refit_origin[refit] |          29 |  10.595 |  19.399 |  -8.804 | -13.337 |  -4.007 |            0     |
| committee_mean[logit]   | lucey_omat_refit_origin[refit] |          29 |  10.595 |  19.492 |  -8.897 | -13.397 |  -4.136 |            0     |
| committee_mean[logit]   | lucey_omat_fixed_origin[refit] |          29 |  10.595 |  21.538 | -10.943 | -15.376 |  -6.317 |            0     |
| committee_mean[logit]   | kumar_omat_fixed_origin[refit] |          29 |  10.595 |  21.606 | -11.011 | -15.502 |  -6.362 |            0     |
| kernel_ridge_rbf[logit] | kumar_omat_refit_origin[refit] |          29 |  10.909 |  19.399 |  -8.49  | -13.308 |  -3.459 |            0     |
| kernel_ridge_rbf[logit] | lucey_omat_refit_origin[refit] |          29 |  10.909 |  19.492 |  -8.583 | -13.387 |  -3.582 |            0     |
| kernel_ridge_rbf[logit] | lucey_omat_fixed_origin[refit] |          29 |  10.909 |  21.538 | -10.629 | -15.381 |  -5.772 |            0     |
| kernel_ridge_rbf[logit] | kumar_omat_fixed_origin[refit] |          29 |  10.909 |  21.606 | -10.697 | -15.504 |  -5.766 |            0     |
| ridge[logit]            | kumar_omat_refit_origin[refit] |          29 |  10.809 |  19.399 |  -8.59  | -14.278 |  -2.95  |            0.003 |
| ridge[logit]            | lucey_omat_refit_origin[refit] |          29 |  10.809 |  19.492 |  -8.683 | -14.368 |  -3.028 |            0.003 |
| ridge[logit]            | lucey_omat_fixed_origin[refit] |          29 |  10.809 |  21.538 | -10.729 | -16.366 |  -5.163 |            0     |
| ridge[logit]            | kumar_omat_fixed_origin[refit] |          29 |  10.809 |  21.606 | -10.797 | -16.452 |  -5.197 |            0     |
| extra_trees[logit]      | kumar_omat_refit_origin[refit] |          29 |  12.143 |  19.399 |  -7.256 | -11.479 |  -2.679 |            0     |
| extra_trees[logit]      | lucey_omat_refit_origin[refit] |          29 |  12.143 |  19.492 |  -7.349 | -11.56  |  -2.8   |            0     |
| extra_trees[logit]      | lucey_omat_fixed_origin[refit] |          29 |  12.143 |  21.538 |  -9.395 | -13.57  |  -4.991 |            0     |
| extra_trees[logit]      | kumar_omat_fixed_origin[refit] |          29 |  12.143 |  21.606 |  -9.463 | -13.715 |  -5.008 |            0     |
| knn[logit]              | kumar_omat_refit_origin[refit] |          29 |  12.012 |  19.399 |  -7.387 | -12.046 |  -2.357 |            0     |
| knn[logit]              | lucey_omat_refit_origin[refit] |          29 |  12.012 |  19.492 |  -7.48  | -12.156 |  -2.468 |            0     |
| knn[logit]              | lucey_omat_fixed_origin[refit] |          29 |  12.012 |  21.538 |  -9.526 | -14.393 |  -4.561 |            0     |
| knn[logit]              | kumar_omat_fixed_origin[refit] |          29 |  12.012 |  21.606 |  -9.594 | -14.488 |  -4.6   |            0     |
| gp_ard[logit]           | kumar_omat_refit_origin[refit] |          29 |  12.382 |  19.399 |  -7.017 | -11.627 |  -2.41  |            0.002 |
| gp_ard[logit]           | lucey_omat_refit_origin[refit] |          29 |  12.382 |  19.492 |  -7.11  | -11.692 |  -2.537 |            0.002 |
| gp_ard[logit]           | lucey_omat_fixed_origin[refit] |          29 |  12.382 |  21.538 |  -9.156 | -13.774 |  -4.409 |            0     |
| gp_ard[logit]           | kumar_omat_fixed_origin[refit] |          29 |  12.382 |  21.606 |  -9.224 | -13.878 |  -4.405 |            0     |
| lightgbm[logit]         | kumar_omat_refit_origin[refit] |          29 |  12.612 |  19.399 |  -6.788 | -11.379 |  -1.631 |            0.005 |
| lightgbm[logit]         | lucey_omat_refit_origin[refit] |          29 |  12.612 |  19.492 |  -6.88  | -11.423 |  -1.774 |            0.003 |
| lightgbm[logit]         | lucey_omat_fixed_origin[refit] |          29 |  12.612 |  21.538 |  -8.927 | -13.654 |  -3.707 |            0     |
| lightgbm[logit]         | kumar_omat_fixed_origin[refit] |          29 |  12.612 |  21.606 |  -8.994 | -13.768 |  -3.726 |            0     |