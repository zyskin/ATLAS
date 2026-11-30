# feo_direct_cap50: repeat-averaged parent-level metrics (feo_direct_wt_percent_mean)

| method                           | link      |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_30 |   coverage |
|:---------------------------------|:----------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|-----------------------:|-----------:|
| svr_rbf                          | logit     |          33 |        2.711 |           0.262 |              1.775 |              4.025 |         4.25  |       0.457 |               4.572 |              25.085 |                      0 |      1     |
| gp_ard                           | logit     |          33 |        2.777 |           0.23  |              1.881 |              4.246 |         4.481 |       0.394 |               2.564 |              25.623 |                      0 |      1     |
| committee_mean                   | logit     |          33 |        2.778 |           0.16  |              1.746 |              4.139 |         4.603 |       0.364 |               4.059 |              21.587 |                      0 |      1     |
| extra_trees                      | logit     |          33 |        2.951 |           0.081 |              1.801 |              4.316 |         4.752 |       0.323 |               0.23  |              20.674 |                      0 |      1     |
| xgboost                          | logit     |          33 |        3.091 |           0.239 |              1.802 |              4.481 |         4.997 |       0.248 |               0.58  |              20.914 |                      0 |      1     |
| random_forest                    | logit     |          33 |        3.15  |           0.063 |              1.923 |              4.378 |         4.896 |       0.281 |               0.315 |              20.072 |                      0 |      1     |
| gbr_huber                        | logit     |          33 |        3.172 |           0.168 |              1.751 |              4.388 |         5.03  |       0.24  |               0.884 |              20.662 |                      0 |      1     |
| knn                              | logit     |          33 |        3.2   |           0.109 |              2.077 |              4.587 |         4.79  |       0.311 |               0.23  |              21.422 |                      0 |      1     |
| kernel_ridge_laplace             | logit     |          33 |        3.251 |           0.185 |              2.199 |              4.787 |         5.036 |       0.238 |               0.747 |              20.285 |                      0 |      1     |
| kumar_published_power_principal  | published |          31 |        3.498 |           0     |              2.573 |              4.56  |         4.479 |       0.414 |               1.741 |              18.034 |                      0 |      0.924 |
| bayes_ridge                      | logit     |          33 |        3.518 |           0.209 |              2.165 |              4.808 |         5.197 |       0.189 |               0.668 |              25.673 |                      0 |      1     |
| lightgbm                         | logit     |          33 |        3.621 |           0.103 |              2.495 |              5.006 |         5.33  |       0.147 |               0.372 |              22.838 |                      0 |      1     |
| spline_gam                       | logit     |          33 |        3.625 |           0.168 |              2.54  |              5.151 |         5.176 |       0.195 |               0.958 |              21.021 |                      0 |      1     |
| kumar_published_power_atan2_2pi  | published |          33 |        3.643 |           0     |              2.702 |              4.761 |         4.732 |       0.328 |               1.741 |              20.716 |                      0 |      1     |
| kumar_published_linear_atan2_2pi | published |          33 |        3.643 |           0     |              2.711 |              4.767 |         4.716 |       0.333 |               0.795 |              20.399 |                      0 |      1     |
| ridge                            | logit     |          33 |        3.667 |           0.161 |              2.361 |              5.007 |         5.482 |       0.093 |               0.34  |              31.078 |                      0 |      1     |
| hist_gbm                         | logit     |          33 |        3.814 |           0.359 |              2.829 |              5.514 |         5.371 |       0.132 |               0.602 |              20.878 |                      0 |      1     |
| lucey_published_atan2_2pi        | published |          33 |        3.845 |           0     |              2.789 |              5.088 |         5.12  |       0.214 |              -3.446 |              22.221 |                      1 |      1     |
| lucey_refit_bounded              | refit     |          33 |        3.949 |           0.025 |              2.758 |              5.302 |         5.573 |       0.068 |               0.261 |              27.568 |                      0 |      1     |
| kumar_refit_bounded              | refit     |          33 |        3.954 |           0.024 |              2.781 |              5.315 |         5.559 |       0.073 |               0.258 |              26.811 |                      0 |      1     |
| lucey_refit_linear               | refit     |          33 |        4.018 |           0.33  |              2.642 |              5.077 |         5.662 |       0.03  |              -7.666 |              21.497 |                      0 |      1     |
| kumar_refit_linear               | refit     |          33 |        4.028 |           0.3   |              2.656 |              5.094 |         5.619 |       0.047 |              -6.079 |              21.555 |                      0 |      1     |
| elastic_net                      | logit     |          33 |        4.051 |           0.295 |              2.52  |              5.201 |         5.902 |      -0.048 |               0.387 |              31.971 |                      0 |      1     |
| kernel_ridge_rbf                 | logit     |          33 |        4.237 |           0.423 |              2.419 |              5.229 |         6.724 |      -0.372 |               2.68  |              31.864 |                      0 |      1     |
| monotone_hgb                     | logit     |          33 |        4.268 |           0.096 |              2.881 |              5.569 |         5.866 |      -0.032 |               0.704 |              22.156 |                      0 |      1     |
| pcr                              | logit     |          33 |        4.545 |           0.31  |              2.454 |              6.226 |         7.672 |      -0.771 |               1.81  |              43.638 |                      2 |      1     |
| pls                              | logit     |          33 |        4.657 |           0.647 |              3.476 |              7.508 |         7.292 |      -0.604 |               0.901 |              43.211 |                      1 |      1     |
| huber                            | logit     |          33 |        4.763 |           0.233 |              2.749 |              6.597 |         7.67  |      -0.766 |               0.533 |              43.395 |                      1 |      1     |
| mlp                              | logit     |          33 |        5.131 |           0.314 |              3.621 |              7.042 |         6.809 |      -0.394 |               0.166 |              32.406 |                      1 |      1     |
| null_parent_mean                 | none      |          33 |        5.197 |           0.029 |              4.213 |              6.21  |         6.028 |      -0.09  |              10.807 |              13.079 |                      0 |      1     |
| ard                              | logit     |          33 |        5.91  |           0.517 |              3.857 |              8.726 |         9.864 |      -1.927 |               0.018 |              49.804 |                      1 |      1     |
| kumar_published_linear_principal | published |          33 |        6.302 |           0     |              3.641 |              9.651 |        10.985 |      -2.621 |             -22.391 |              17.96  |                      4 |      1     |
| lucey_published_principal        | published |          33 |        7.421 |           0     |              3.732 |             12.033 |        14.336 |      -5.166 |             -34.935 |              19.527 |                      5 |      1     |

## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)

| model                 | baseline                                    |   n_parents |   mae_a |   mae_b |   diff |   ci_lo |   ci_hi |   p_a_not_better |
|:----------------------|:--------------------------------------------|------------:|--------:|--------:|-------:|--------:|--------:|-----------------:|
| svr_rbf[logit]        | kumar_published_power_principal[published]  |          31 |   2.565 |   3.498 | -0.933 |  -1.768 |  -0.076 |            0.018 |
| svr_rbf[logit]        | kumar_published_power_atan2_2pi[published]  |          33 |   2.415 |   3.643 | -1.227 |  -2.196 |  -0.296 |            0.005 |
| svr_rbf[logit]        | kumar_published_linear_atan2_2pi[published] |          33 |   2.415 |   3.643 | -1.227 |  -2.213 |  -0.281 |            0.007 |
| svr_rbf[logit]        | lucey_published_atan2_2pi[published]        |          33 |   2.415 |   3.845 | -1.429 |  -2.501 |  -0.461 |            0.004 |
| svr_rbf[logit]        | lucey_refit_bounded[refit]                  |          33 |   2.415 |   3.821 | -1.406 |  -2.528 |  -0.397 |            0.004 |
| svr_rbf[logit]        | kumar_refit_bounded[refit]                  |          33 |   2.415 |   3.825 | -1.409 |  -2.522 |  -0.408 |            0.003 |
| svr_rbf[logit]        | lucey_refit_linear[refit]                   |          33 |   2.415 |   3.695 | -1.279 |  -2.328 |  -0.265 |            0.004 |
| svr_rbf[logit]        | kumar_refit_linear[refit]                   |          33 |   2.415 |   3.696 | -1.28  |  -2.325 |  -0.288 |            0.004 |
| svr_rbf[logit]        | kumar_published_linear_principal[published] |          33 |   2.415 |   6.302 | -3.886 |  -7.537 |  -1.026 |            0     |
| svr_rbf[logit]        | lucey_published_principal[published]        |          33 |   2.415 |   7.421 | -5.005 |  -9.967 |  -1.222 |            0.001 |
| gp_ard[logit]         | kumar_published_power_principal[published]  |          31 |   2.748 |   3.498 | -0.749 |  -1.615 |   0.098 |            0.041 |
| gp_ard[logit]         | kumar_published_power_atan2_2pi[published]  |          33 |   2.535 |   3.643 | -1.107 |  -2.159 |  -0.123 |            0.015 |
| gp_ard[logit]         | kumar_published_linear_atan2_2pi[published] |          33 |   2.535 |   3.643 | -1.107 |  -2.162 |  -0.092 |            0.018 |
| gp_ard[logit]         | lucey_published_atan2_2pi[published]        |          33 |   2.535 |   3.845 | -1.309 |  -2.477 |  -0.248 |            0.008 |
| gp_ard[logit]         | lucey_refit_bounded[refit]                  |          33 |   2.535 |   3.821 | -1.285 |  -2.511 |  -0.249 |            0.006 |
| gp_ard[logit]         | kumar_refit_bounded[refit]                  |          33 |   2.535 |   3.825 | -1.289 |  -2.51  |  -0.257 |            0.006 |
| gp_ard[logit]         | lucey_refit_linear[refit]                   |          33 |   2.535 |   3.695 | -1.159 |  -2.195 |  -0.212 |            0.009 |
| gp_ard[logit]         | kumar_refit_linear[refit]                   |          33 |   2.535 |   3.696 | -1.16  |  -2.192 |  -0.216 |            0.008 |
| gp_ard[logit]         | kumar_published_linear_principal[published] |          33 |   2.535 |   6.302 | -3.766 |  -7.338 |  -0.936 |            0.001 |
| gp_ard[logit]         | lucey_published_principal[published]        |          33 |   2.535 |   7.421 | -4.885 |  -9.758 |  -1.097 |            0.001 |
| committee_mean[logit] | kumar_published_power_principal[published]  |          31 |   2.887 |   3.498 | -0.61  |  -1.489 |   0.316 |            0.096 |
| committee_mean[logit] | kumar_published_power_atan2_2pi[published]  |          33 |   2.707 |   3.643 | -0.935 |  -1.968 |   0.07  |            0.034 |
| committee_mean[logit] | kumar_published_linear_atan2_2pi[published] |          33 |   2.707 |   3.643 | -0.935 |  -1.984 |   0.092 |            0.039 |
| committee_mean[logit] | lucey_published_atan2_2pi[published]        |          33 |   2.707 |   3.845 | -1.137 |  -2.265 |  -0.073 |            0.017 |
| committee_mean[logit] | lucey_refit_bounded[refit]                  |          33 |   2.707 |   3.821 | -1.114 |  -2.213 |  -0.131 |            0.014 |
| committee_mean[logit] | kumar_refit_bounded[refit]                  |          33 |   2.707 |   3.825 | -1.117 |  -2.213 |  -0.137 |            0.013 |
| committee_mean[logit] | lucey_refit_linear[refit]                   |          33 |   2.707 |   3.695 | -0.987 |  -2.011 |   0.011 |            0.026 |
| committee_mean[logit] | kumar_refit_linear[refit]                   |          33 |   2.707 |   3.696 | -0.988 |  -1.998 |  -0     |            0.025 |
| committee_mean[logit] | kumar_published_linear_principal[published] |          33 |   2.707 |   6.302 | -3.594 |  -7.273 |  -0.745 |            0.004 |
| committee_mean[logit] | lucey_published_principal[published]        |          33 |   2.707 |   7.421 | -4.713 |  -9.687 |  -0.903 |            0.003 |
| extra_trees[logit]    | kumar_published_power_principal[published]  |          31 |   3.047 |   3.498 | -0.45  |  -1.329 |   0.446 |            0.157 |
| extra_trees[logit]    | kumar_published_power_atan2_2pi[published]  |          33 |   2.897 |   3.643 | -0.745 |  -1.827 |   0.248 |            0.069 |
| extra_trees[logit]    | kumar_published_linear_atan2_2pi[published] |          33 |   2.897 |   3.643 | -0.745 |  -1.833 |   0.282 |            0.075 |
| extra_trees[logit]    | lucey_published_atan2_2pi[published]        |          33 |   2.897 |   3.845 | -0.947 |  -2.149 |   0.126 |            0.048 |
| extra_trees[logit]    | lucey_refit_bounded[refit]                  |          33 |   2.897 |   3.821 | -0.924 |  -2.026 |   0.024 |            0.03  |
| extra_trees[logit]    | kumar_refit_bounded[refit]                  |          33 |   2.897 |   3.825 | -0.927 |  -2.027 |   0.017 |            0.028 |
| extra_trees[logit]    | lucey_refit_linear[refit]                   |          33 |   2.897 |   3.695 | -0.797 |  -1.757 |   0.077 |            0.039 |
| extra_trees[logit]    | kumar_refit_linear[refit]                   |          33 |   2.897 |   3.696 | -0.798 |  -1.749 |   0.073 |            0.036 |
| extra_trees[logit]    | kumar_published_linear_principal[published] |          33 |   2.897 |   6.302 | -3.405 |  -7.067 |  -0.592 |            0.007 |
| extra_trees[logit]    | lucey_published_principal[published]        |          33 |   2.897 |   7.421 | -4.523 |  -9.471 |  -0.739 |            0.006 |
| xgboost[logit]        | kumar_published_power_principal[published]  |          31 |   3     |   3.498 | -0.497 |  -1.43  |   0.49  |            0.148 |
| xgboost[logit]        | kumar_published_power_atan2_2pi[published]  |          33 |   2.921 |   3.643 | -0.721 |  -1.728 |   0.261 |            0.074 |
| xgboost[logit]        | kumar_published_linear_atan2_2pi[published] |          33 |   2.921 |   3.643 | -0.721 |  -1.741 |   0.294 |            0.081 |
| xgboost[logit]        | lucey_published_atan2_2pi[published]        |          33 |   2.921 |   3.845 | -0.923 |  -2.046 |   0.112 |            0.039 |
| xgboost[logit]        | lucey_refit_bounded[refit]                  |          33 |   2.921 |   3.821 | -0.9   |  -1.999 |   0.071 |            0.034 |
| xgboost[logit]        | kumar_refit_bounded[refit]                  |          33 |   2.921 |   3.825 | -0.903 |  -1.998 |   0.067 |            0.033 |
| xgboost[logit]        | lucey_refit_linear[refit]                   |          33 |   2.921 |   3.695 | -0.773 |  -1.729 |   0.162 |            0.052 |
| xgboost[logit]        | kumar_refit_linear[refit]                   |          33 |   2.921 |   3.696 | -0.775 |  -1.723 |   0.148 |            0.052 |
| xgboost[logit]        | kumar_published_linear_principal[published] |          33 |   2.921 |   6.302 | -3.381 |  -6.952 |  -0.581 |            0.005 |
| xgboost[logit]        | lucey_published_principal[published]        |          33 |   2.921 |   7.421 | -4.499 |  -9.395 |  -0.764 |            0.006 |
| random_forest[logit]  | kumar_published_power_principal[published]  |          31 |   3.21  |   3.498 | -0.287 |  -1.181 |   0.681 |            0.264 |
| random_forest[logit]  | kumar_published_power_atan2_2pi[published]  |          33 |   3.074 |   3.643 | -0.569 |  -1.534 |   0.434 |            0.133 |
| random_forest[logit]  | kumar_published_linear_atan2_2pi[published] |          33 |   3.074 |   3.643 | -0.569 |  -1.556 |   0.463 |            0.14  |
| random_forest[logit]  | lucey_published_atan2_2pi[published]        |          33 |   3.074 |   3.845 | -0.771 |  -1.867 |   0.326 |            0.085 |
| random_forest[logit]  | lucey_refit_bounded[refit]                  |          33 |   3.074 |   3.821 | -0.747 |  -1.818 |   0.241 |            0.07  |
| random_forest[logit]  | kumar_refit_bounded[refit]                  |          33 |   3.074 |   3.825 | -0.751 |  -1.815 |   0.232 |            0.068 |
| random_forest[logit]  | lucey_refit_linear[refit]                   |          33 |   3.074 |   3.695 | -0.621 |  -1.559 |   0.334 |            0.095 |
| random_forest[logit]  | kumar_refit_linear[refit]                   |          33 |   3.074 |   3.696 | -0.622 |  -1.549 |   0.319 |            0.09  |
| random_forest[logit]  | kumar_published_linear_principal[published] |          33 |   3.074 |   6.302 | -3.228 |  -6.855 |  -0.408 |            0.01  |
| random_forest[logit]  | lucey_published_principal[published]        |          33 |   3.074 |   7.421 | -4.347 |  -9.28  |  -0.557 |            0.01  |
| gbr_huber[logit]      | kumar_published_power_principal[published]  |          31 |   3.18  |   3.498 | -0.318 |  -1.212 |   0.586 |            0.241 |
| gbr_huber[logit]      | kumar_published_power_atan2_2pi[published]  |          33 |   3.03  |   3.643 | -0.613 |  -1.623 |   0.383 |            0.113 |
| gbr_huber[logit]      | kumar_published_linear_atan2_2pi[published] |          33 |   3.03  |   3.643 | -0.613 |  -1.647 |   0.411 |            0.12  |
| gbr_huber[logit]      | lucey_published_atan2_2pi[published]        |          33 |   3.03  |   3.845 | -0.815 |  -1.893 |   0.23  |            0.062 |
| gbr_huber[logit]      | lucey_refit_bounded[refit]                  |          33 |   3.03  |   3.821 | -0.791 |  -1.911 |   0.176 |            0.056 |
| gbr_huber[logit]      | kumar_refit_bounded[refit]                  |          33 |   3.03  |   3.825 | -0.795 |  -1.903 |   0.171 |            0.054 |
| gbr_huber[logit]      | lucey_refit_linear[refit]                   |          33 |   3.03  |   3.695 | -0.665 |  -1.645 |   0.27  |            0.075 |
| gbr_huber[logit]      | kumar_refit_linear[refit]                   |          33 |   3.03  |   3.696 | -0.666 |  -1.643 |   0.26  |            0.073 |
| gbr_huber[logit]      | kumar_published_linear_principal[published] |          33 |   3.03  |   6.302 | -3.272 |  -6.839 |  -0.449 |            0.008 |
| gbr_huber[logit]      | lucey_published_principal[published]        |          33 |   3.03  |   7.421 | -4.391 |  -9.276 |  -0.665 |            0.008 |
| knn[logit]            | kumar_published_power_principal[published]  |          31 |   3.009 |   3.498 | -0.488 |  -1.311 |   0.338 |            0.12  |
| knn[logit]            | kumar_published_power_atan2_2pi[published]  |          33 |   3.002 |   3.643 | -0.641 |  -1.633 |   0.247 |            0.082 |
| knn[logit]            | kumar_published_linear_atan2_2pi[published] |          33 |   3.002 |   3.643 | -0.641 |  -1.639 |   0.283 |            0.088 |
| knn[logit]            | lucey_published_atan2_2pi[published]        |          33 |   3.002 |   3.845 | -0.843 |  -1.887 |   0.04  |            0.031 |
| knn[logit]            | lucey_refit_bounded[refit]                  |          33 |   3.002 |   3.821 | -0.819 |  -1.775 |  -0.013 |            0.022 |
| knn[logit]            | kumar_refit_bounded[refit]                  |          33 |   3.002 |   3.825 | -0.823 |  -1.776 |  -0.018 |            0.02  |
| knn[logit]            | lucey_refit_linear[refit]                   |          33 |   3.002 |   3.695 | -0.693 |  -1.721 |   0.267 |            0.09  |
| knn[logit]            | kumar_refit_linear[refit]                   |          33 |   3.002 |   3.696 | -0.694 |  -1.724 |   0.262 |            0.088 |
| knn[logit]            | kumar_published_linear_principal[published] |          33 |   3.002 |   6.302 | -3.3   |  -6.806 |  -0.56  |            0.006 |
| knn[logit]            | lucey_published_principal[published]        |          33 |   3.002 |   7.421 | -4.419 |  -9.202 |  -0.754 |            0.007 |