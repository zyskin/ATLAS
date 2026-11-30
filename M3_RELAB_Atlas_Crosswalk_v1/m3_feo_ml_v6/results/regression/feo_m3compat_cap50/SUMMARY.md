# feo_m3compat_cap50: repeat-averaged parent-level metrics (feo_wt_percent_mean)

| method                           | link      |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_30 |   coverage |
|:---------------------------------|:----------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|-----------------------:|-----------:|
| svr_rbf                          | logit     |         107 |        2.025 |           0.14  |              1.525 |              2.339 |         2.99  |       0.759 |               0.201 |              29.114 |                      0 |      1     |
| committee_mean                   | logit     |         107 |        2.035 |           0.066 |              1.601 |              2.384 |         3.031 |       0.753 |               0.418 |              21.819 |                      0 |      1     |
| random_forest                    | logit     |         107 |        2.066 |           0.099 |              1.572 |              2.406 |         3.148 |       0.733 |               0.43  |              20.865 |                      0 |      1     |
| knn                              | logit     |         107 |        2.102 |           0.084 |              1.66  |              2.687 |         3.478 |       0.675 |               0.23  |              21.589 |                      0 |      1     |
| kernel_ridge_rbf                 | logit     |         107 |        2.148 |           0.1   |              1.663 |              2.572 |         3.315 |       0.704 |               0.277 |              33.225 |                      0 |      1     |
| extra_trees                      | logit     |         107 |        2.167 |           0.116 |              1.694 |              2.53  |         3.247 |       0.716 |               0.439 |              20.821 |                      0 |      1     |
| lightgbm                         | logit     |         107 |        2.182 |           0.122 |              1.642 |              2.479 |         3.286 |       0.709 |               0.199 |              23.379 |                      0 |      1     |
| hist_gbm                         | logit     |         107 |        2.278 |           0.08  |              1.782 |              2.694 |         3.395 |       0.69  |               0.259 |              22.353 |                      0 |      1     |
| gp_ard                           | logit     |         107 |        2.383 |           0.282 |              1.732 |              2.691 |         3.873 |       0.587 |               0.354 |              24.118 |                      0 |      1     |
| kumar_published_power_principal  | published |         101 |        2.626 |           0     |              2.191 |              3.071 |         3.486 |       0.664 |               0.305 |              18.277 |                      0 |      0.881 |
| ridge                            | logit     |         107 |        2.879 |           0.05  |              2.255 |              3.742 |         4.877 |       0.361 |               0.482 |              45.725 |                      1 |      1     |
| kumar_refit_linear               | refit     |         107 |        3.123 |           0.056 |              2.54  |              3.655 |         4.364 |       0.488 |             -29.156 |              18.701 |                      0 |      1     |
| kumar_refit_bounded              | refit     |         107 |        3.137 |           0.031 |              2.626 |              3.639 |         4.131 |       0.542 |               0.049 |              21.173 |                      0 |      1     |
| lucey_refit_bounded              | refit     |         107 |        3.14  |           0.032 |              2.63  |              3.642 |         4.14  |       0.54  |               0.036 |              21.185 |                      0 |      1     |
| lucey_refit_linear               | refit     |         107 |        3.241 |           0.126 |              2.561 |              3.684 |         4.478 |       0.461 |             -30.237 |              18.663 |                      0 |      1     |
| kumar_published_linear_atan2_2pi | published |         107 |        3.647 |           0     |              2.734 |              4.689 |         6.395 |      -0.098 |              -1.421 |              78.955 |                      4 |      1     |
| lucey_published_atan2_2pi        | published |         107 |        3.874 |           0     |              2.844 |              5.092 |         7.223 |      -0.401 |              -6.903 |             101.4   |                      9 |      1     |
| kumar_published_power_atan2_2pi  | published |         107 |        4.015 |           0     |              2.874 |              5.362 |         7.754 |      -0.615 |               0.305 |              97.53  |                      4 |      1     |
| null_parent_mean                 | none      |         107 |        5.469 |           0.011 |              4.909 |              6.003 |         6.156 |      -0.018 |               9.939 |              10.791 |                      0 |      1     |
| kumar_published_linear_principal | published |         107 |        5.481 |           0     |              3.882 |              7.294 |        10.51  |      -1.967 |             -22.391 |              18.184 |                     11 |      1     |
| lucey_published_principal        | published |         107 |        6.575 |           0     |              4.462 |              8.942 |        13.507 |      -3.901 |             -34.935 |              19.806 |                     17 |      1     |

## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)

| model                   | baseline                                    |   n_parents |   mae_a |   mae_b |   diff |   ci_lo |   ci_hi |   p_a_not_better |
|:------------------------|:--------------------------------------------|------------:|--------:|--------:|-------:|--------:|--------:|-----------------:|
| svr_rbf[logit]          | kumar_published_power_principal[published]  |         101 |   1.767 |   2.626 | -0.859 |  -1.215 |  -0.502 |            0     |
| svr_rbf[logit]          | kumar_refit_linear[refit]                   |         107 |   1.837 |   3.117 | -1.281 |  -1.741 |  -0.849 |            0     |
| svr_rbf[logit]          | kumar_refit_bounded[refit]                  |         107 |   1.837 |   3.128 | -1.291 |  -1.695 |  -0.927 |            0     |
| svr_rbf[logit]          | lucey_refit_bounded[refit]                  |         107 |   1.837 |   3.13  | -1.294 |  -1.699 |  -0.925 |            0     |
| svr_rbf[logit]          | lucey_refit_linear[refit]                   |         107 |   1.837 |   3.197 | -1.36  |  -1.826 |  -0.921 |            0     |
| svr_rbf[logit]          | kumar_published_linear_atan2_2pi[published] |         107 |   1.837 |   3.647 | -1.811 |  -2.766 |  -1.002 |            0     |
| svr_rbf[logit]          | lucey_published_atan2_2pi[published]        |         107 |   1.837 |   3.874 | -2.037 |  -3.219 |  -1.097 |            0     |
| svr_rbf[logit]          | kumar_published_power_atan2_2pi[published]  |         107 |   1.837 |   4.015 | -2.179 |  -3.42  |  -1.144 |            0     |
| svr_rbf[logit]          | kumar_published_linear_principal[published] |         107 |   1.837 |   5.481 | -3.644 |  -5.468 |  -2.07  |            0     |
| svr_rbf[logit]          | lucey_published_principal[published]        |         107 |   1.837 |   6.575 | -4.738 |  -7.19  |  -2.657 |            0     |
| committee_mean[logit]   | kumar_published_power_principal[published]  |         101 |   1.873 |   2.626 | -0.753 |  -1.124 |  -0.382 |            0     |
| committee_mean[logit]   | kumar_refit_linear[refit]                   |         107 |   2.001 |   3.117 | -1.117 |  -1.55  |  -0.691 |            0     |
| committee_mean[logit]   | kumar_refit_bounded[refit]                  |         107 |   2.001 |   3.128 | -1.127 |  -1.513 |  -0.769 |            0     |
| committee_mean[logit]   | lucey_refit_bounded[refit]                  |         107 |   2.001 |   3.13  | -1.13  |  -1.52  |  -0.769 |            0     |
| committee_mean[logit]   | lucey_refit_linear[refit]                   |         107 |   2.001 |   3.197 | -1.196 |  -1.639 |  -0.766 |            0     |
| committee_mean[logit]   | kumar_published_linear_atan2_2pi[published] |         107 |   2.001 |   3.647 | -1.647 |  -2.565 |  -0.851 |            0     |
| committee_mean[logit]   | lucey_published_atan2_2pi[published]        |         107 |   2.001 |   3.874 | -1.873 |  -3.024 |  -0.947 |            0     |
| committee_mean[logit]   | kumar_published_power_atan2_2pi[published]  |         107 |   2.001 |   4.015 | -2.015 |  -3.223 |  -1.011 |            0     |
| committee_mean[logit]   | kumar_published_linear_principal[published] |         107 |   2.001 |   5.481 | -3.48  |  -5.305 |  -1.922 |            0     |
| committee_mean[logit]   | lucey_published_principal[published]        |         107 |   2.001 |   6.575 | -4.574 |  -7.004 |  -2.506 |            0     |
| random_forest[logit]    | kumar_published_power_principal[published]  |         101 |   1.888 |   2.626 | -0.738 |  -1.059 |  -0.418 |            0     |
| random_forest[logit]    | kumar_refit_linear[refit]                   |         107 |   2.027 |   3.117 | -1.09  |  -1.47  |  -0.731 |            0     |
| random_forest[logit]    | kumar_refit_bounded[refit]                  |         107 |   2.027 |   3.128 | -1.101 |  -1.44  |  -0.788 |            0     |
| random_forest[logit]    | lucey_refit_bounded[refit]                  |         107 |   2.027 |   3.13  | -1.103 |  -1.446 |  -0.79  |            0     |
| random_forest[logit]    | lucey_refit_linear[refit]                   |         107 |   2.027 |   3.197 | -1.17  |  -1.554 |  -0.803 |            0     |
| random_forest[logit]    | kumar_published_linear_atan2_2pi[published] |         107 |   2.027 |   3.647 | -1.62  |  -2.494 |  -0.882 |            0     |
| random_forest[logit]    | lucey_published_atan2_2pi[published]        |         107 |   2.027 |   3.874 | -1.847 |  -2.99  |  -0.96  |            0     |
| random_forest[logit]    | kumar_published_power_atan2_2pi[published]  |         107 |   2.027 |   4.015 | -1.988 |  -3.14  |  -1.026 |            0     |
| random_forest[logit]    | kumar_published_linear_principal[published] |         107 |   2.027 |   5.481 | -3.454 |  -5.248 |  -1.919 |            0     |
| random_forest[logit]    | lucey_published_principal[published]        |         107 |   2.027 |   6.575 | -4.548 |  -6.954 |  -2.518 |            0     |
| knn[logit]              | kumar_published_power_principal[published]  |         101 |   1.908 |   2.626 | -0.719 |  -1.184 |  -0.246 |            0.002 |
| knn[logit]              | kumar_refit_linear[refit]                   |         107 |   2.088 |   3.117 | -1.029 |  -1.535 |  -0.511 |            0     |
| knn[logit]              | kumar_refit_bounded[refit]                  |         107 |   2.088 |   3.128 | -1.039 |  -1.498 |  -0.551 |            0     |
| knn[logit]              | lucey_refit_bounded[refit]                  |         107 |   2.088 |   3.13  | -1.042 |  -1.503 |  -0.554 |            0     |
| knn[logit]              | lucey_refit_linear[refit]                   |         107 |   2.088 |   3.197 | -1.108 |  -1.625 |  -0.583 |            0     |
| knn[logit]              | kumar_published_linear_atan2_2pi[published] |         107 |   2.088 |   3.647 | -1.559 |  -2.412 |  -0.812 |            0     |
| knn[logit]              | lucey_published_atan2_2pi[published]        |         107 |   2.088 |   3.874 | -1.785 |  -2.826 |  -0.918 |            0     |
| knn[logit]              | kumar_published_power_atan2_2pi[published]  |         107 |   2.088 |   4.015 | -1.927 |  -3.036 |  -0.984 |            0     |
| knn[logit]              | kumar_published_linear_principal[published] |         107 |   2.088 |   5.481 | -3.392 |  -5.141 |  -1.887 |            0     |
| knn[logit]              | lucey_published_principal[published]        |         107 |   2.088 |   6.575 | -4.486 |  -6.864 |  -2.494 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_power_principal[published]  |         101 |   2.063 |   2.626 | -0.564 |  -0.99  |  -0.126 |            0.01  |
| kernel_ridge_rbf[logit] | kumar_refit_linear[refit]                   |         107 |   2.087 |   3.117 | -1.03  |  -1.582 |  -0.513 |            0     |
| kernel_ridge_rbf[logit] | kumar_refit_bounded[refit]                  |         107 |   2.087 |   3.128 | -1.041 |  -1.498 |  -0.617 |            0     |
| kernel_ridge_rbf[logit] | lucey_refit_bounded[refit]                  |         107 |   2.087 |   3.13  | -1.044 |  -1.505 |  -0.615 |            0     |
| kernel_ridge_rbf[logit] | lucey_refit_linear[refit]                   |         107 |   2.087 |   3.197 | -1.11  |  -1.663 |  -0.59  |            0     |
| kernel_ridge_rbf[logit] | kumar_published_linear_atan2_2pi[published] |         107 |   2.087 |   3.647 | -1.56  |  -2.562 |  -0.708 |            0     |
| kernel_ridge_rbf[logit] | lucey_published_atan2_2pi[published]        |         107 |   2.087 |   3.874 | -1.787 |  -2.97  |  -0.816 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_power_atan2_2pi[published]  |         107 |   2.087 |   4.015 | -1.929 |  -3.185 |  -0.872 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_linear_principal[published] |         107 |   2.087 |   5.481 | -3.394 |  -5.272 |  -1.767 |            0     |
| kernel_ridge_rbf[logit] | lucey_published_principal[published]        |         107 |   2.087 |   6.575 | -4.488 |  -6.976 |  -2.377 |            0     |
| extra_trees[logit]      | kumar_published_power_principal[published]  |         101 |   2.009 |   2.626 | -0.617 |  -1.017 |  -0.21  |            0.001 |
| extra_trees[logit]      | kumar_refit_linear[refit]                   |         107 |   2.146 |   3.117 | -0.971 |  -1.382 |  -0.558 |            0     |
| extra_trees[logit]      | kumar_refit_bounded[refit]                  |         107 |   2.146 |   3.128 | -0.981 |  -1.358 |  -0.621 |            0     |
| extra_trees[logit]      | lucey_refit_bounded[refit]                  |         107 |   2.146 |   3.13  | -0.984 |  -1.361 |  -0.624 |            0     |
| extra_trees[logit]      | lucey_refit_linear[refit]                   |         107 |   2.146 |   3.197 | -1.05  |  -1.457 |  -0.626 |            0     |
| extra_trees[logit]      | kumar_published_linear_atan2_2pi[published] |         107 |   2.146 |   3.647 | -1.501 |  -2.4   |  -0.708 |            0     |
| extra_trees[logit]      | lucey_published_atan2_2pi[published]        |         107 |   2.146 |   3.874 | -1.727 |  -2.862 |  -0.784 |            0     |
| extra_trees[logit]      | kumar_published_power_atan2_2pi[published]  |         107 |   2.146 |   4.015 | -1.869 |  -3.054 |  -0.875 |            0     |
| extra_trees[logit]      | kumar_published_linear_principal[published] |         107 |   2.146 |   5.481 | -3.334 |  -5.163 |  -1.782 |            0     |
| extra_trees[logit]      | lucey_published_principal[published]        |         107 |   2.146 |   6.575 | -4.428 |  -6.852 |  -2.383 |            0     |
| lightgbm[logit]         | kumar_published_power_principal[published]  |         101 |   1.975 |   2.626 | -0.651 |  -1.031 |  -0.276 |            0     |
| lightgbm[logit]         | kumar_refit_linear[refit]                   |         107 |   2.122 |   3.117 | -0.996 |  -1.419 |  -0.587 |            0     |
| lightgbm[logit]         | kumar_refit_bounded[refit]                  |         107 |   2.122 |   3.128 | -1.006 |  -1.389 |  -0.645 |            0     |
| lightgbm[logit]         | lucey_refit_bounded[refit]                  |         107 |   2.122 |   3.13  | -1.009 |  -1.394 |  -0.648 |            0     |
| lightgbm[logit]         | lucey_refit_linear[refit]                   |         107 |   2.122 |   3.197 | -1.075 |  -1.503 |  -0.659 |            0     |
| lightgbm[logit]         | kumar_published_linear_atan2_2pi[published] |         107 |   2.122 |   3.647 | -1.526 |  -2.429 |  -0.746 |            0     |
| lightgbm[logit]         | lucey_published_atan2_2pi[published]        |         107 |   2.122 |   3.874 | -1.752 |  -2.855 |  -0.852 |            0     |
| lightgbm[logit]         | kumar_published_power_atan2_2pi[published]  |         107 |   2.122 |   4.015 | -1.894 |  -3.077 |  -0.924 |            0     |
| lightgbm[logit]         | kumar_published_linear_principal[published] |         107 |   2.122 |   5.481 | -3.359 |  -5.133 |  -1.829 |            0     |
| lightgbm[logit]         | lucey_published_principal[published]        |         107 |   2.122 |   6.575 | -4.453 |  -6.855 |  -2.433 |            0     |
| hist_gbm[logit]         | kumar_published_power_principal[published]  |         101 |   2.048 |   2.626 | -0.579 |  -1.005 |  -0.156 |            0.004 |
| hist_gbm[logit]         | kumar_refit_linear[refit]                   |         107 |   2.206 |   3.117 | -0.911 |  -1.378 |  -0.454 |            0     |
| hist_gbm[logit]         | kumar_refit_bounded[refit]                  |         107 |   2.206 |   3.128 | -0.922 |  -1.348 |  -0.521 |            0     |
| hist_gbm[logit]         | lucey_refit_bounded[refit]                  |         107 |   2.206 |   3.13  | -0.925 |  -1.352 |  -0.524 |            0     |
| hist_gbm[logit]         | lucey_refit_linear[refit]                   |         107 |   2.206 |   3.197 | -0.991 |  -1.452 |  -0.527 |            0     |
| hist_gbm[logit]         | kumar_published_linear_atan2_2pi[published] |         107 |   2.206 |   3.647 | -1.441 |  -2.363 |  -0.636 |            0     |
| hist_gbm[logit]         | lucey_published_atan2_2pi[published]        |         107 |   2.206 |   3.874 | -1.668 |  -2.798 |  -0.728 |            0     |
| hist_gbm[logit]         | kumar_published_power_atan2_2pi[published]  |         107 |   2.206 |   4.015 | -1.81  |  -2.995 |  -0.794 |            0     |
| hist_gbm[logit]         | kumar_published_linear_principal[published] |         107 |   2.206 |   5.481 | -3.275 |  -5.045 |  -1.737 |            0     |
| hist_gbm[logit]         | lucey_published_principal[published]        |         107 |   2.206 |   6.575 | -4.369 |  -6.766 |  -2.315 |            0     |