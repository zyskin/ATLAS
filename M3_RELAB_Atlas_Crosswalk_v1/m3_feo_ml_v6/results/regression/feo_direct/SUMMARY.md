# feo_direct: repeat-averaged parent-level metrics (feo_direct_wt_percent_mean)

| method                           | link      |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_30 |   coverage |
|:---------------------------------|:----------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|-----------------------:|-----------:|
| svr_rbf                          | logit     |          33 |        2.674 |           0.186 |              1.82  |              4.065 |         4.243 |       0.459 |               4.492 |              26.431 |                      0 |      1     |
| gp_ard                           | logit     |          33 |        2.899 |           0.259 |              2.008 |              4.358 |         4.57  |       0.37  |               2.515 |              27.472 |                      0 |      1     |
| extra_trees                      | logit     |          33 |        2.903 |           0.051 |              1.693 |              4.226 |         4.736 |       0.327 |               0.23  |              20.242 |                      0 |      1     |
| committee_mean                   | logit     |          33 |        2.916 |           0.115 |              1.902 |              4.27  |         4.74  |       0.326 |               3.951 |              22.185 |                      0 |      1     |
| random_forest                    | logit     |          33 |        3.041 |           0.023 |              1.921 |              4.345 |         4.703 |       0.336 |               0.308 |              19.911 |                      0 |      1     |
| xgboost                          | logit     |          33 |        3.062 |           0.097 |              1.863 |              4.526 |         4.954 |       0.261 |               0.548 |              21.945 |                      0 |      1     |
| gbr_huber                        | logit     |          33 |        3.091 |           0.102 |              1.848 |              4.329 |         4.916 |       0.274 |               0.632 |              20.698 |                      0 |      1     |
| knn                              | logit     |          33 |        3.228 |           0.146 |              2.177 |              4.687 |         4.801 |       0.308 |               0.23  |              21.41  |                      0 |      1     |
| kernel_ridge_laplace             | logit     |          33 |        3.292 |           0.195 |              2.262 |              4.843 |         5.015 |       0.245 |               0.867 |              20.295 |                      0 |      1     |
| kumar_published_power_principal  | published |          31 |        3.498 |           0     |              2.573 |              4.56  |         4.479 |       0.414 |               1.741 |              18.034 |                      0 |      0.924 |
| bayes_ridge                      | logit     |          33 |        3.555 |           0.175 |              2.174 |              4.95  |         5.297 |       0.158 |               0.658 |              28.8   |                      0 |      1     |
| kumar_published_power_atan2_2pi  | published |          33 |        3.643 |           0     |              2.702 |              4.761 |         4.732 |       0.328 |               1.741 |              20.716 |                      0 |      1     |
| kumar_published_linear_atan2_2pi | published |          33 |        3.643 |           0     |              2.711 |              4.767 |         4.716 |       0.333 |               0.795 |              20.399 |                      0 |      1     |
| spline_gam                       | logit     |          33 |        3.653 |           0.204 |              2.516 |              5.146 |         5.186 |       0.192 |               0.959 |              21.087 |                      0 |      1     |
| lightgbm                         | logit     |          33 |        3.656 |           0.138 |              2.397 |              4.936 |         5.332 |       0.146 |               0.439 |              24.08  |                      0 |      1     |
| ridge                            | logit     |          33 |        3.72  |           0.131 |              2.356 |              5.057 |         5.582 |       0.06  |               0.366 |              37.326 |                      0 |      1     |
| lucey_published_atan2_2pi        | published |          33 |        3.845 |           0     |              2.789 |              5.088 |         5.12  |       0.214 |              -3.446 |              22.221 |                      1 |      1     |
| hist_gbm                         | logit     |          33 |        3.872 |           0.286 |              2.863 |              5.509 |         5.414 |       0.118 |               0.518 |              23.549 |                      0 |      1     |
| lucey_refit_linear               | refit     |          33 |        4.018 |           0.33  |              2.642 |              5.077 |         5.662 |       0.03  |              -7.666 |              21.497 |                      0 |      1     |
| kumar_refit_linear               | refit     |          33 |        4.028 |           0.3   |              2.656 |              5.094 |         5.619 |       0.047 |              -6.079 |              21.555 |                      0 |      1     |
| elastic_net                      | logit     |          33 |        4.043 |           0.161 |              2.586 |              5.325 |         5.884 |      -0.04  |               0.406 |              29.915 |                      0 |      1     |
| lucey_refit_bounded              | refit     |          33 |        4.062 |           0.055 |              2.865 |              5.461 |         5.777 |      -0.002 |               0.29  |              31.575 |                      0 |      1     |
| kumar_refit_bounded              | refit     |          33 |        4.064 |           0.049 |              2.886 |              5.482 |         5.759 |       0.005 |               0.294 |              30.766 |                      0 |      1     |
| monotone_hgb                     | logit     |          33 |        4.412 |           0.22  |              2.911 |              5.59  |         5.994 |      -0.078 |               1.634 |              23.889 |                      0 |      1     |
| null_parent_mean                 | none      |          33 |        5.197 |           0.029 |              4.213 |              6.21  |         6.028 |      -0.09  |              10.807 |              13.079 |                      0 |      1     |
| kernel_ridge_rbf                 | logit     |          33 |        5.209 |           0.471 |              2.883 |              6.88  |         8.52  |      -1.189 |               2.804 |              42.353 |                      1 |      1     |
| pcr                              | logit     |          33 |        5.265 |           0.458 |              2.49  |              7.522 |        10.142 |      -2.121 |               1.791 |              63.817 |                      2 |      1     |
| huber                            | logit     |          33 |        5.474 |           0.372 |              2.986 |              7.677 |         9.498 |      -1.718 |               0.391 |              59.471 |                      1 |      1     |
| mlp                              | logit     |          33 |        5.575 |           0.97  |              4.915 |              8.506 |         7.432 |      -0.677 |               0.012 |              31.348 |                      1 |      1     |
| pls                              | logit     |          33 |        6.058 |           0.618 |              3.759 |             11.283 |        11.184 |      -2.822 |               0.919 |              95.569 |                      1 |      1     |
| kumar_published_linear_principal | published |          33 |        6.302 |           0     |              3.641 |              9.651 |        10.985 |      -2.621 |             -22.391 |              17.96  |                      4 |      1     |
| ard                              | logit     |          33 |        7.148 |           0.168 |              3.369 |             12.575 |        15.844 |      -6.587 |               0.025 |              97.316 |                      1 |      1     |
| lucey_published_principal        | published |          33 |        7.421 |           0     |              3.732 |             12.033 |        14.336 |      -5.166 |             -34.935 |              19.527 |                      5 |      1     |

## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)

| model                 | baseline                                    |   n_parents |   mae_a |   mae_b |   diff |   ci_lo |   ci_hi |   p_a_not_better |
|:----------------------|:--------------------------------------------|------------:|--------:|--------:|-------:|--------:|--------:|-----------------:|
| svr_rbf[logit]        | kumar_published_power_principal[published]  |          31 |   2.53  |   3.498 | -0.968 |  -1.797 |  -0.12  |            0.014 |
| svr_rbf[logit]        | kumar_published_power_atan2_2pi[published]  |          33 |   2.362 |   3.643 | -1.281 |  -2.276 |  -0.343 |            0.005 |
| svr_rbf[logit]        | kumar_published_linear_atan2_2pi[published] |          33 |   2.362 |   3.643 | -1.281 |  -2.287 |  -0.314 |            0.006 |
| svr_rbf[logit]        | lucey_published_atan2_2pi[published]        |          33 |   2.362 |   3.845 | -1.483 |  -2.57  |  -0.498 |            0.002 |
| svr_rbf[logit]        | lucey_refit_linear[refit]                   |          33 |   2.362 |   3.695 | -1.333 |  -2.394 |  -0.323 |            0.002 |
| svr_rbf[logit]        | kumar_refit_linear[refit]                   |          33 |   2.362 |   3.696 | -1.334 |  -2.39  |  -0.337 |            0.002 |
| svr_rbf[logit]        | lucey_refit_bounded[refit]                  |          33 |   2.362 |   3.929 | -1.567 |  -2.763 |  -0.513 |            0.002 |
| svr_rbf[logit]        | kumar_refit_bounded[refit]                  |          33 |   2.362 |   3.934 | -1.572 |  -2.759 |  -0.524 |            0.002 |
| svr_rbf[logit]        | kumar_published_linear_principal[published] |          33 |   2.362 |   6.302 | -3.94  |  -7.618 |  -1.065 |            0     |
| svr_rbf[logit]        | lucey_published_principal[published]        |          33 |   2.362 |   7.421 | -5.059 | -10.049 |  -1.27  |            0     |
| gp_ard[logit]         | kumar_published_power_principal[published]  |          31 |   2.786 |   3.498 | -0.712 |  -1.51  |   0.089 |            0.04  |
| gp_ard[logit]         | kumar_published_power_atan2_2pi[published]  |          33 |   2.578 |   3.643 | -1.065 |  -2.061 |  -0.119 |            0.014 |
| gp_ard[logit]         | kumar_published_linear_atan2_2pi[published] |          33 |   2.578 |   3.643 | -1.065 |  -2.084 |  -0.088 |            0.018 |
| gp_ard[logit]         | lucey_published_atan2_2pi[published]        |          33 |   2.578 |   3.845 | -1.267 |  -2.396 |  -0.263 |            0.008 |
| gp_ard[logit]         | lucey_refit_linear[refit]                   |          33 |   2.578 |   3.695 | -1.117 |  -2.095 |  -0.206 |            0.007 |
| gp_ard[logit]         | kumar_refit_linear[refit]                   |          33 |   2.578 |   3.696 | -1.118 |  -2.081 |  -0.22  |            0.006 |
| gp_ard[logit]         | lucey_refit_bounded[refit]                  |          33 |   2.578 |   3.929 | -1.351 |  -2.548 |  -0.331 |            0.004 |
| gp_ard[logit]         | kumar_refit_bounded[refit]                  |          33 |   2.578 |   3.934 | -1.356 |  -2.541 |  -0.34  |            0.004 |
| gp_ard[logit]         | kumar_published_linear_principal[published] |          33 |   2.578 |   6.302 | -3.724 |  -7.329 |  -0.907 |            0     |
| gp_ard[logit]         | lucey_published_principal[published]        |          33 |   2.578 |   7.421 | -4.843 |  -9.738 |  -1.052 |            0.001 |
| extra_trees[logit]    | kumar_published_power_principal[published]  |          31 |   2.966 |   3.498 | -0.532 |  -1.422 |   0.39  |            0.124 |
| extra_trees[logit]    | kumar_published_power_atan2_2pi[published]  |          33 |   2.807 |   3.643 | -0.835 |  -1.92  |   0.178 |            0.05  |
| extra_trees[logit]    | kumar_published_linear_atan2_2pi[published] |          33 |   2.807 |   3.643 | -0.835 |  -1.941 |   0.197 |            0.056 |
| extra_trees[logit]    | lucey_published_atan2_2pi[published]        |          33 |   2.807 |   3.845 | -1.037 |  -2.251 |   0.074 |            0.034 |
| extra_trees[logit]    | lucey_refit_linear[refit]                   |          33 |   2.807 |   3.695 | -0.887 |  -1.847 |   0.009 |            0.027 |
| extra_trees[logit]    | kumar_refit_linear[refit]                   |          33 |   2.807 |   3.696 | -0.888 |  -1.837 |  -0.003 |            0.025 |
| extra_trees[logit]    | lucey_refit_bounded[refit]                  |          33 |   2.807 |   3.929 | -1.122 |  -2.331 |  -0.085 |            0.015 |
| extra_trees[logit]    | kumar_refit_bounded[refit]                  |          33 |   2.807 |   3.934 | -1.126 |  -2.331 |  -0.098 |            0.013 |
| extra_trees[logit]    | kumar_published_linear_principal[published] |          33 |   2.807 |   6.302 | -3.495 |  -7.17  |  -0.647 |            0.004 |
| extra_trees[logit]    | lucey_published_principal[published]        |          33 |   2.807 |   7.421 | -4.613 |  -9.564 |  -0.823 |            0.005 |
| committee_mean[logit] | kumar_published_power_principal[published]  |          31 |   2.978 |   3.498 | -0.519 |  -1.416 |   0.462 |            0.142 |
| committee_mean[logit] | kumar_published_power_atan2_2pi[published]  |          33 |   2.797 |   3.643 | -0.846 |  -1.9   |   0.203 |            0.054 |
| committee_mean[logit] | kumar_published_linear_atan2_2pi[published] |          33 |   2.797 |   3.643 | -0.846 |  -1.918 |   0.233 |            0.06  |
| committee_mean[logit] | lucey_published_atan2_2pi[published]        |          33 |   2.797 |   3.845 | -1.048 |  -2.182 |   0.055 |            0.032 |
| committee_mean[logit] | lucey_refit_linear[refit]                   |          33 |   2.797 |   3.695 | -0.898 |  -1.956 |   0.164 |            0.043 |
| committee_mean[logit] | kumar_refit_linear[refit]                   |          33 |   2.797 |   3.696 | -0.899 |  -1.937 |   0.139 |            0.042 |
| committee_mean[logit] | lucey_refit_bounded[refit]                  |          33 |   2.797 |   3.929 | -1.132 |  -2.273 |  -0.081 |            0.016 |
| committee_mean[logit] | kumar_refit_bounded[refit]                  |          33 |   2.797 |   3.934 | -1.137 |  -2.27  |  -0.098 |            0.016 |
| committee_mean[logit] | kumar_published_linear_principal[published] |          33 |   2.797 |   6.302 | -3.505 |  -7.191 |  -0.645 |            0.005 |
| committee_mean[logit] | lucey_published_principal[published]        |          33 |   2.797 |   7.421 | -4.624 |  -9.559 |  -0.816 |            0.006 |
| random_forest[logit]  | kumar_published_power_principal[published]  |          31 |   3.038 |   3.498 | -0.46  |  -1.351 |   0.468 |            0.157 |
| random_forest[logit]  | kumar_published_power_atan2_2pi[published]  |          33 |   2.918 |   3.643 | -0.725 |  -1.703 |   0.248 |            0.074 |
| random_forest[logit]  | kumar_published_linear_atan2_2pi[published] |          33 |   2.918 |   3.643 | -0.725 |  -1.735 |   0.271 |            0.082 |
| random_forest[logit]  | lucey_published_atan2_2pi[published]        |          33 |   2.918 |   3.845 | -0.927 |  -2.021 |   0.145 |            0.045 |
| random_forest[logit]  | lucey_refit_linear[refit]                   |          33 |   2.918 |   3.695 | -0.777 |  -1.674 |   0.118 |            0.046 |
| random_forest[logit]  | kumar_refit_linear[refit]                   |          33 |   2.918 |   3.696 | -0.778 |  -1.662 |   0.113 |            0.042 |
| random_forest[logit]  | lucey_refit_bounded[refit]                  |          33 |   2.918 |   3.929 | -1.011 |  -2.184 |   0.024 |            0.028 |
| random_forest[logit]  | kumar_refit_bounded[refit]                  |          33 |   2.918 |   3.934 | -1.016 |  -2.181 |   0.017 |            0.028 |
| random_forest[logit]  | kumar_published_linear_principal[published] |          33 |   2.918 |   6.302 | -3.384 |  -6.994 |  -0.592 |            0.007 |
| random_forest[logit]  | lucey_published_principal[published]        |          33 |   2.918 |   7.421 | -4.503 |  -9.375 |  -0.725 |            0.007 |
| xgboost[logit]        | kumar_published_power_principal[published]  |          31 |   3.004 |   3.498 | -0.493 |  -1.389 |   0.463 |            0.142 |
| xgboost[logit]        | kumar_published_power_atan2_2pi[published]  |          33 |   2.901 |   3.643 | -0.741 |  -1.731 |   0.226 |            0.065 |
| xgboost[logit]        | kumar_published_linear_atan2_2pi[published] |          33 |   2.901 |   3.643 | -0.741 |  -1.744 |   0.261 |            0.07  |
| xgboost[logit]        | lucey_published_atan2_2pi[published]        |          33 |   2.901 |   3.845 | -0.943 |  -2.024 |   0.076 |            0.034 |
| xgboost[logit]        | lucey_refit_linear[refit]                   |          33 |   2.901 |   3.695 | -0.793 |  -1.748 |   0.128 |            0.045 |
| xgboost[logit]        | kumar_refit_linear[refit]                   |          33 |   2.901 |   3.696 | -0.794 |  -1.743 |   0.122 |            0.044 |
| xgboost[logit]        | lucey_refit_bounded[refit]                  |          33 |   2.901 |   3.929 | -1.027 |  -2.153 |  -0.054 |            0.02  |
| xgboost[logit]        | kumar_refit_bounded[refit]                  |          33 |   2.901 |   3.934 | -1.032 |  -2.151 |  -0.059 |            0.02  |
| xgboost[logit]        | kumar_published_linear_principal[published] |          33 |   2.901 |   6.302 | -3.4   |  -6.97  |  -0.6   |            0.005 |
| xgboost[logit]        | lucey_published_principal[published]        |          33 |   2.901 |   7.421 | -4.519 |  -9.454 |  -0.787 |            0.005 |
| gbr_huber[logit]      | kumar_published_power_principal[published]  |          31 |   3.154 |   3.498 | -0.344 |  -1.239 |   0.543 |            0.224 |
| gbr_huber[logit]      | kumar_published_power_atan2_2pi[published]  |          33 |   2.994 |   3.643 | -0.648 |  -1.659 |   0.316 |            0.099 |
| gbr_huber[logit]      | kumar_published_linear_atan2_2pi[published] |          33 |   2.994 |   3.643 | -0.648 |  -1.668 |   0.351 |            0.104 |
| gbr_huber[logit]      | lucey_published_atan2_2pi[published]        |          33 |   2.994 |   3.845 | -0.85  |  -1.939 |   0.175 |            0.05  |
| gbr_huber[logit]      | lucey_refit_linear[refit]                   |          33 |   2.994 |   3.695 | -0.7   |  -1.668 |   0.216 |            0.063 |
| gbr_huber[logit]      | kumar_refit_linear[refit]                   |          33 |   2.994 |   3.696 | -0.701 |  -1.655 |   0.206 |            0.062 |
| gbr_huber[logit]      | lucey_refit_bounded[refit]                  |          33 |   2.994 |   3.929 | -0.934 |  -2.109 |   0.093 |            0.038 |
| gbr_huber[logit]      | kumar_refit_bounded[refit]                  |          33 |   2.994 |   3.934 | -0.939 |  -2.11  |   0.076 |            0.036 |
| gbr_huber[logit]      | kumar_published_linear_principal[published] |          33 |   2.994 |   6.302 | -3.307 |  -6.88  |  -0.52  |            0.007 |
| gbr_huber[logit]      | lucey_published_principal[published]        |          33 |   2.994 |   7.421 | -4.426 |  -9.312 |  -0.752 |            0.006 |
| knn[logit]            | kumar_published_power_principal[published]  |          31 |   3.056 |   3.498 | -0.441 |  -1.275 |   0.392 |            0.144 |
| knn[logit]            | kumar_published_power_atan2_2pi[published]  |          33 |   3.048 |   3.643 | -0.595 |  -1.595 |   0.292 |            0.101 |
| knn[logit]            | kumar_published_linear_atan2_2pi[published] |          33 |   3.048 |   3.643 | -0.595 |  -1.606 |   0.333 |            0.108 |
| knn[logit]            | lucey_published_atan2_2pi[published]        |          33 |   3.048 |   3.845 | -0.797 |  -1.848 |   0.08  |            0.037 |
| knn[logit]            | lucey_refit_linear[refit]                   |          33 |   3.048 |   3.695 | -0.647 |  -1.681 |   0.307 |            0.105 |
| knn[logit]            | kumar_refit_linear[refit]                   |          33 |   3.048 |   3.696 | -0.648 |  -1.691 |   0.302 |            0.103 |
| knn[logit]            | lucey_refit_bounded[refit]                  |          33 |   3.048 |   3.929 | -0.881 |  -1.903 |  -0.019 |            0.021 |
| knn[logit]            | kumar_refit_bounded[refit]                  |          33 |   3.048 |   3.934 | -0.886 |  -1.901 |  -0.03  |            0.02  |
| knn[logit]            | kumar_published_linear_principal[published] |          33 |   3.048 |   6.302 | -3.254 |  -6.745 |  -0.525 |            0.008 |
| knn[logit]            | lucey_published_principal[published]        |          33 |   3.048 |   7.421 | -4.373 |  -9.154 |  -0.701 |            0.007 |