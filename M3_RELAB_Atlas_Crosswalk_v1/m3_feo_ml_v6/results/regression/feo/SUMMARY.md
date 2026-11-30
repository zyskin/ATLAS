# feo: repeat-averaged parent-level metrics (feo_wt_percent_mean)

| method                           | link      |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_30 |   coverage |
|:---------------------------------|:----------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|-----------------------:|-----------:|
| svr_rbf                          | logit     |         107 |        2.034 |           0.147 |              1.508 |              2.337 |         3.047 |       0.75  |               0.216 |              35.222 |                      0 |      1     |
| committee_mean                   | logit     |         107 |        2.092 |           0.055 |              1.648 |              2.455 |         3.131 |       0.736 |               0.463 |              22.45  |                      0 |      1     |
| knn                              | logit     |         107 |        2.095 |           0.089 |              1.624 |              2.617 |         3.46  |       0.678 |               0.23  |              21.587 |                      0 |      1     |
| random_forest                    | logit     |         107 |        2.101 |           0.056 |              1.649 |              2.5   |         3.207 |       0.723 |               0.432 |              20.908 |                      0 |      1     |
| lightgbm                         | logit     |         107 |        2.153 |           0.197 |              1.659 |              2.485 |         3.25  |       0.715 |               0.189 |              23.496 |                      0 |      1     |
| extra_trees                      | logit     |         107 |        2.178 |           0.111 |              1.706 |              2.554 |         3.285 |       0.709 |               0.457 |              20.773 |                      0 |      1     |
| xgboost                          | logit     |         107 |        2.209 |           0.106 |              1.739 |              2.597 |         3.36  |       0.696 |               0.26  |              24.01  |                      0 |      1     |
| gbr_huber                        | logit     |         107 |        2.214 |           0.118 |              1.737 |              2.668 |         3.416 |       0.686 |               0.324 |              22.487 |                      0 |      1     |
| kernel_ridge_laplace             | logit     |         107 |        2.282 |           0.181 |              1.751 |              2.683 |         3.41  |       0.686 |               0.375 |              29.863 |                      0 |      1     |
| hist_gbm                         | logit     |         107 |        2.331 |           0.062 |              1.823 |              2.775 |         3.455 |       0.679 |               0.43  |              23.275 |                      0 |      1     |
| spline_gam                       | logit     |         107 |        2.377 |           0.162 |              1.796 |              2.88  |         3.741 |       0.623 |               0.603 |              28.322 |                      0 |      1     |
| kernel_ridge_rbf                 | logit     |         107 |        2.433 |           0.074 |              1.931 |              3.188 |         4.177 |       0.531 |               0.266 |              51.578 |                      1 |      1     |
| gp_ard                           | logit     |         107 |        2.46  |           0.221 |              1.899 |              2.911 |         4.035 |       0.554 |               0.37  |              27.23  |                      0 |      1     |
| monotone_hgb                     | logit     |         107 |        2.491 |           0.13  |              1.884 |              2.846 |         3.644 |       0.643 |               0.395 |              22.751 |                      0 |      1     |
| kumar_published_power_principal  | published |         101 |        2.626 |           0     |              2.191 |              3.071 |         3.486 |       0.664 |               0.305 |              18.277 |                      0 |      0.881 |
| mlp                              | logit     |         107 |        2.844 |           0.09  |              2.184 |              3.332 |         4.183 |       0.53  |               0.279 |              78.974 |                      0 |      1     |
| huber                            | logit     |         107 |        3.027 |           0.156 |              2.332 |              4.327 |         5.499 |       0.18  |               0.264 |              99.056 |                      1 |      1     |
| kumar_refit_linear               | refit     |         107 |        3.123 |           0.056 |              2.54  |              3.655 |         4.364 |       0.488 |             -29.156 |              18.701 |                      0 |      1     |
| bayes_ridge                      | logit     |         107 |        3.139 |           0.044 |              2.533 |              3.853 |         4.647 |       0.42  |               0.856 |              35.069 |                      1 |      1     |
| kumar_refit_bounded              | refit     |         107 |        3.146 |           0.035 |              2.639 |              3.645 |         4.158 |       0.536 |               0.227 |              21.588 |                      0 |      1     |
| pcr                              | logit     |         107 |        3.149 |           0.293 |              2.583 |              4.72  |         5.116 |       0.26  |               1.176 |              67.133 |                      1 |      1     |
| lucey_refit_bounded              | refit     |         107 |        3.149 |           0.035 |              2.637 |              3.649 |         4.167 |       0.534 |               0.171 |              21.611 |                      0 |      1     |
| pls                              | logit     |         107 |        3.233 |           0.254 |              2.587 |              3.673 |         4.654 |       0.408 |               0.322 |              69.877 |                      0 |      1     |
| lucey_refit_linear               | refit     |         107 |        3.241 |           0.126 |              2.561 |              3.684 |         4.478 |       0.461 |             -30.237 |              18.663 |                      0 |      1     |
| elastic_net                      | logit     |         107 |        3.301 |           0.054 |              2.427 |              4.526 |         6.291 |      -0.064 |               0.498 |              66.738 |                      1 |      1     |
| ridge                            | logit     |         107 |        3.302 |           0.084 |              2.375 |              4.749 |         6.9   |      -0.284 |               0.488 |              77.652 |                      1 |      1     |
| ard                              | logit     |         107 |        3.457 |           0.153 |              2.62  |              4.955 |         6.084 |      -0.01  |               0.495 |              99.946 |                      2 |      1     |
| kumar_published_linear_atan2_2pi | published |         107 |        3.647 |           0     |              2.734 |              4.689 |         6.395 |      -0.098 |              -1.421 |              78.955 |                      4 |      1     |
| lucey_published_atan2_2pi        | published |         107 |        3.874 |           0     |              2.844 |              5.092 |         7.223 |      -0.401 |              -6.903 |             101.4   |                      9 |      1     |
| kumar_published_power_atan2_2pi  | published |         107 |        4.015 |           0     |              2.874 |              5.362 |         7.754 |      -0.615 |               0.305 |              97.53  |                      4 |      1     |
| null_parent_mean                 | none      |         107 |        5.469 |           0.011 |              4.909 |              6.003 |         6.156 |      -0.018 |               9.939 |              10.791 |                      0 |      1     |
| kumar_published_linear_principal | published |         107 |        5.481 |           0     |              3.882 |              7.294 |        10.51  |      -1.967 |             -22.391 |              18.184 |                     11 |      1     |
| lucey_published_principal        | published |         107 |        6.575 |           0     |              4.462 |              8.942 |        13.507 |      -3.901 |             -34.935 |              19.806 |                     17 |      1     |

## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)

| model                 | baseline                                    |   n_parents |   mae_a |   mae_b |   diff |   ci_lo |   ci_hi |   p_a_not_better |
|:----------------------|:--------------------------------------------|------------:|--------:|--------:|-------:|--------:|--------:|-----------------:|
| svr_rbf[logit]        | kumar_published_power_principal[published]  |         101 |   1.761 |   2.626 | -0.866 |  -1.228 |  -0.503 |            0     |
| svr_rbf[logit]        | kumar_refit_linear[refit]                   |         107 |   1.833 |   3.117 | -1.284 |  -1.745 |  -0.852 |            0     |
| svr_rbf[logit]        | kumar_refit_bounded[refit]                  |         107 |   1.833 |   3.139 | -1.305 |  -1.717 |  -0.931 |            0     |
| svr_rbf[logit]        | lucey_refit_bounded[refit]                  |         107 |   1.833 |   3.141 | -1.308 |  -1.722 |  -0.934 |            0     |
| svr_rbf[logit]        | lucey_refit_linear[refit]                   |         107 |   1.833 |   3.197 | -1.363 |  -1.826 |  -0.927 |            0     |
| svr_rbf[logit]        | kumar_published_linear_atan2_2pi[published] |         107 |   1.833 |   3.647 | -1.814 |  -2.774 |  -1     |            0     |
| svr_rbf[logit]        | lucey_published_atan2_2pi[published]        |         107 |   1.833 |   3.874 | -2.04  |  -3.216 |  -1.088 |            0     |
| svr_rbf[logit]        | kumar_published_power_atan2_2pi[published]  |         107 |   1.833 |   4.015 | -2.182 |  -3.426 |  -1.143 |            0     |
| svr_rbf[logit]        | kumar_published_linear_principal[published] |         107 |   1.833 |   5.481 | -3.647 |  -5.484 |  -2.079 |            0     |
| svr_rbf[logit]        | lucey_published_principal[published]        |         107 |   1.833 |   6.575 | -4.741 |  -7.207 |  -2.668 |            0     |
| committee_mean[logit] | kumar_published_power_principal[published]  |         101 |   1.906 |   2.626 | -0.72  |  -1.109 |  -0.343 |            0     |
| committee_mean[logit] | kumar_refit_linear[refit]                   |         107 |   2.046 |   3.117 | -1.072 |  -1.504 |  -0.642 |            0     |
| committee_mean[logit] | kumar_refit_bounded[refit]                  |         107 |   2.046 |   3.139 | -1.093 |  -1.478 |  -0.724 |            0     |
| committee_mean[logit] | lucey_refit_bounded[refit]                  |         107 |   2.046 |   3.141 | -1.095 |  -1.48  |  -0.726 |            0     |
| committee_mean[logit] | lucey_refit_linear[refit]                   |         107 |   2.046 |   3.197 | -1.151 |  -1.587 |  -0.724 |            0     |
| committee_mean[logit] | kumar_published_linear_atan2_2pi[published] |         107 |   2.046 |   3.647 | -1.601 |  -2.503 |  -0.816 |            0     |
| committee_mean[logit] | lucey_published_atan2_2pi[published]        |         107 |   2.046 |   3.874 | -1.828 |  -2.983 |  -0.9   |            0     |
| committee_mean[logit] | kumar_published_power_atan2_2pi[published]  |         107 |   2.046 |   4.015 | -1.97  |  -3.177 |  -0.975 |            0     |
| committee_mean[logit] | kumar_published_linear_principal[published] |         107 |   2.046 |   5.481 | -3.435 |  -5.26  |  -1.872 |            0     |
| committee_mean[logit] | lucey_published_principal[published]        |         107 |   2.046 |   6.575 | -4.529 |  -6.964 |  -2.456 |            0     |
| knn[logit]            | kumar_published_power_principal[published]  |         101 |   1.88  |   2.626 | -0.746 |  -1.218 |  -0.255 |            0.001 |
| knn[logit]            | kumar_refit_linear[refit]                   |         107 |   2.068 |   3.117 | -1.05  |  -1.557 |  -0.524 |            0     |
| knn[logit]            | kumar_refit_bounded[refit]                  |         107 |   2.068 |   3.139 | -1.071 |  -1.542 |  -0.587 |            0     |
| knn[logit]            | lucey_refit_bounded[refit]                  |         107 |   2.068 |   3.141 | -1.074 |  -1.545 |  -0.588 |            0     |
| knn[logit]            | lucey_refit_linear[refit]                   |         107 |   2.068 |   3.197 | -1.129 |  -1.65  |  -0.6   |            0     |
| knn[logit]            | kumar_published_linear_atan2_2pi[published] |         107 |   2.068 |   3.647 | -1.58  |  -2.434 |  -0.835 |            0     |
| knn[logit]            | lucey_published_atan2_2pi[published]        |         107 |   2.068 |   3.874 | -1.806 |  -2.857 |  -0.936 |            0     |
| knn[logit]            | kumar_published_power_atan2_2pi[published]  |         107 |   2.068 |   4.015 | -1.948 |  -3.051 |  -1.002 |            0     |
| knn[logit]            | kumar_published_linear_principal[published] |         107 |   2.068 |   5.481 | -3.413 |  -5.162 |  -1.911 |            0     |
| knn[logit]            | lucey_published_principal[published]        |         107 |   2.068 |   6.575 | -4.507 |  -6.864 |  -2.52  |            0     |
| random_forest[logit]  | kumar_published_power_principal[published]  |         101 |   1.927 |   2.626 | -0.7   |  -1.044 |  -0.353 |            0     |
| random_forest[logit]  | kumar_refit_linear[refit]                   |         107 |   2.075 |   3.117 | -1.042 |  -1.431 |  -0.681 |            0     |
| random_forest[logit]  | kumar_refit_bounded[refit]                  |         107 |   2.075 |   3.139 | -1.063 |  -1.416 |  -0.736 |            0     |
| random_forest[logit]  | lucey_refit_bounded[refit]                  |         107 |   2.075 |   3.141 | -1.066 |  -1.418 |  -0.735 |            0     |
| random_forest[logit]  | lucey_refit_linear[refit]                   |         107 |   2.075 |   3.197 | -1.121 |  -1.51  |  -0.748 |            0     |
| random_forest[logit]  | kumar_published_linear_atan2_2pi[published] |         107 |   2.075 |   3.647 | -1.572 |  -2.453 |  -0.819 |            0     |
| random_forest[logit]  | lucey_published_atan2_2pi[published]        |         107 |   2.075 |   3.874 | -1.799 |  -2.935 |  -0.908 |            0     |
| random_forest[logit]  | kumar_published_power_atan2_2pi[published]  |         107 |   2.075 |   4.015 | -1.94  |  -3.088 |  -0.99  |            0     |
| random_forest[logit]  | kumar_published_linear_principal[published] |         107 |   2.075 |   5.481 | -3.405 |  -5.201 |  -1.862 |            0     |
| random_forest[logit]  | lucey_published_principal[published]        |         107 |   2.075 |   6.575 | -4.5   |  -6.904 |  -2.465 |            0     |
| lightgbm[logit]       | kumar_published_power_principal[published]  |         101 |   1.922 |   2.626 | -0.704 |  -1.095 |  -0.324 |            0     |
| lightgbm[logit]       | kumar_refit_linear[refit]                   |         107 |   2.099 |   3.117 | -1.018 |  -1.434 |  -0.615 |            0     |
| lightgbm[logit]       | kumar_refit_bounded[refit]                  |         107 |   2.099 |   3.139 | -1.039 |  -1.414 |  -0.678 |            0     |
| lightgbm[logit]       | lucey_refit_bounded[refit]                  |         107 |   2.099 |   3.141 | -1.042 |  -1.419 |  -0.679 |            0     |
| lightgbm[logit]       | lucey_refit_linear[refit]                   |         107 |   2.099 |   3.197 | -1.097 |  -1.512 |  -0.679 |            0     |
| lightgbm[logit]       | kumar_published_linear_atan2_2pi[published] |         107 |   2.099 |   3.647 | -1.548 |  -2.451 |  -0.768 |            0     |
| lightgbm[logit]       | lucey_published_atan2_2pi[published]        |         107 |   2.099 |   3.874 | -1.774 |  -2.902 |  -0.866 |            0     |
| lightgbm[logit]       | kumar_published_power_atan2_2pi[published]  |         107 |   2.099 |   4.015 | -1.916 |  -3.098 |  -0.942 |            0     |
| lightgbm[logit]       | kumar_published_linear_principal[published] |         107 |   2.099 |   5.481 | -3.381 |  -5.157 |  -1.839 |            0     |
| lightgbm[logit]       | lucey_published_principal[published]        |         107 |   2.099 |   6.575 | -4.475 |  -6.86  |  -2.443 |            0     |
| extra_trees[logit]    | kumar_published_power_principal[published]  |         101 |   2.015 |   2.626 | -0.612 |  -1.023 |  -0.198 |            0.002 |
| extra_trees[logit]    | kumar_refit_linear[refit]                   |         107 |   2.156 |   3.117 | -0.961 |  -1.375 |  -0.549 |            0     |
| extra_trees[logit]    | kumar_refit_bounded[refit]                  |         107 |   2.156 |   3.139 | -0.982 |  -1.365 |  -0.612 |            0     |
| extra_trees[logit]    | lucey_refit_bounded[refit]                  |         107 |   2.156 |   3.141 | -0.985 |  -1.369 |  -0.613 |            0     |
| extra_trees[logit]    | lucey_refit_linear[refit]                   |         107 |   2.156 |   3.197 | -1.04  |  -1.449 |  -0.616 |            0     |
| extra_trees[logit]    | kumar_published_linear_atan2_2pi[published] |         107 |   2.156 |   3.647 | -1.491 |  -2.398 |  -0.696 |            0     |
| extra_trees[logit]    | lucey_published_atan2_2pi[published]        |         107 |   2.156 |   3.874 | -1.717 |  -2.853 |  -0.766 |            0     |
| extra_trees[logit]    | kumar_published_power_atan2_2pi[published]  |         107 |   2.156 |   4.015 | -1.859 |  -3.045 |  -0.856 |            0     |
| extra_trees[logit]    | kumar_published_linear_principal[published] |         107 |   2.156 |   5.481 | -3.324 |  -5.136 |  -1.77  |            0     |
| extra_trees[logit]    | lucey_published_principal[published]        |         107 |   2.156 |   6.575 | -4.418 |  -6.85  |  -2.363 |            0     |
| xgboost[logit]        | kumar_published_power_principal[published]  |         101 |   1.99  |   2.626 | -0.637 |  -1.02  |  -0.253 |            0     |
| xgboost[logit]        | kumar_refit_linear[refit]                   |         107 |   2.155 |   3.117 | -0.963 |  -1.377 |  -0.564 |            0     |
| xgboost[logit]        | kumar_refit_bounded[refit]                  |         107 |   2.155 |   3.139 | -0.984 |  -1.367 |  -0.617 |            0     |
| xgboost[logit]        | lucey_refit_bounded[refit]                  |         107 |   2.155 |   3.141 | -0.987 |  -1.37  |  -0.621 |            0     |
| xgboost[logit]        | lucey_refit_linear[refit]                   |         107 |   2.155 |   3.197 | -1.042 |  -1.464 |  -0.63  |            0     |
| xgboost[logit]        | kumar_published_linear_atan2_2pi[published] |         107 |   2.155 |   3.647 | -1.493 |  -2.378 |  -0.738 |            0     |
| xgboost[logit]        | lucey_published_atan2_2pi[published]        |         107 |   2.155 |   3.874 | -1.719 |  -2.826 |  -0.812 |            0     |
| xgboost[logit]        | kumar_published_power_atan2_2pi[published]  |         107 |   2.155 |   4.015 | -1.861 |  -3.015 |  -0.896 |            0     |
| xgboost[logit]        | kumar_published_linear_principal[published] |         107 |   2.155 |   5.481 | -3.326 |  -5.097 |  -1.798 |            0     |
| xgboost[logit]        | lucey_published_principal[published]        |         107 |   2.155 |   6.575 | -4.42  |  -6.794 |  -2.389 |            0     |
| gbr_huber[logit]      | kumar_published_power_principal[published]  |         101 |   1.9   |   2.626 | -0.726 |  -1.091 |  -0.365 |            0     |
| gbr_huber[logit]      | kumar_refit_linear[refit]                   |         107 |   2.108 |   3.117 | -1.01  |  -1.42  |  -0.606 |            0     |
| gbr_huber[logit]      | kumar_refit_bounded[refit]                  |         107 |   2.108 |   3.139 | -1.031 |  -1.416 |  -0.665 |            0     |
| gbr_huber[logit]      | lucey_refit_bounded[refit]                  |         107 |   2.108 |   3.141 | -1.034 |  -1.422 |  -0.667 |            0     |
| gbr_huber[logit]      | lucey_refit_linear[refit]                   |         107 |   2.108 |   3.197 | -1.089 |  -1.495 |  -0.677 |            0     |
| gbr_huber[logit]      | kumar_published_linear_atan2_2pi[published] |         107 |   2.108 |   3.647 | -1.54  |  -2.408 |  -0.811 |            0     |
| gbr_huber[logit]      | lucey_published_atan2_2pi[published]        |         107 |   2.108 |   3.874 | -1.766 |  -2.862 |  -0.875 |            0     |
| gbr_huber[logit]      | kumar_published_power_atan2_2pi[published]  |         107 |   2.108 |   4.015 | -1.908 |  -3.029 |  -0.966 |            0     |
| gbr_huber[logit]      | kumar_published_linear_principal[published] |         107 |   2.108 |   5.481 | -3.373 |  -5.134 |  -1.856 |            0     |
| gbr_huber[logit]      | lucey_published_principal[published]        |         107 |   2.108 |   6.575 | -4.467 |  -6.85  |  -2.461 |            0     |