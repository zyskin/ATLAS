# feo_clean: repeat-averaged parent-level metrics (feo_clean)

| method                           | link      |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_30 |   coverage |
|:---------------------------------|:----------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|-----------------------:|-----------:|
| committee_mean                   | logit     |         107 |        1.936 |           0.018 |              1.524 |              2.377 |         3.037 |       0.752 |               0.353 |              21.425 |                      0 |      1     |
| svr_rbf                          | logit     |         107 |        1.987 |           0.146 |              1.509 |              2.32  |         3.046 |       0.749 |               0.276 |              30.899 |                      0 |      1     |
| knn                              | logit     |         107 |        2.028 |           0.052 |              1.558 |              2.629 |         3.425 |       0.684 |               0.23  |              21.902 |                      0 |      1     |
| gp_ard                           | logit     |         107 |        2.03  |           0.025 |              1.612 |              2.524 |         3.289 |       0.709 |               0.365 |              23.085 |                      0 |      1     |
| random_forest                    | logit     |         107 |        2.091 |           0.059 |              1.622 |              2.539 |         3.247 |       0.716 |               0.33  |              20.368 |                      0 |      1     |
| gbr_huber                        | logit     |         107 |        2.173 |           0.096 |              1.758 |              2.738 |         3.467 |       0.677 |               0.356 |              21.573 |                      0 |      1     |
| extra_trees                      | logit     |         107 |        2.173 |           0.048 |              1.677 |              2.608 |         3.322 |       0.703 |               0.327 |              20.756 |                      0 |      1     |
| xgboost                          | logit     |         107 |        2.216 |           0.084 |              1.753 |              2.8   |         3.489 |       0.672 |               0.273 |              25.041 |                      0 |      1     |
| spline_gam                       | logit     |         107 |        2.221 |           0.14  |              1.665 |              2.645 |         3.497 |       0.671 |               0.442 |              25.216 |                      0 |      1     |
| lightgbm                         | logit     |         107 |        2.243 |           0.036 |              1.796 |              2.831 |         3.478 |       0.675 |               0.29  |              23.321 |                      0 |      1     |
| kernel_ridge_laplace             | logit     |         107 |        2.265 |           0.122 |              1.744 |              2.694 |         3.421 |       0.685 |               0.365 |              25.07  |                      0 |      1     |
| hist_gbm                         | logit     |         107 |        2.333 |           0.026 |              1.863 |              2.897 |         3.599 |       0.652 |               0.284 |              25.214 |                      0 |      1     |
| kernel_ridge_rbf                 | logit     |         107 |        2.349 |           0.183 |              1.708 |              2.88  |         4.146 |       0.531 |               0.25  |              45.886 |                      1 |      1     |
| monotone_hgb                     | logit     |         107 |        2.589 |           0.071 |              1.998 |              3.098 |         3.981 |       0.574 |               0.41  |              22.608 |                      0 |      1     |
| kumar_published_power_principal  | published |         101 |        2.602 |           0     |              2.18  |              3.041 |         3.399 |       0.68  |               0.305 |              18.277 |                      0 |      0.875 |
| huber                            | logit     |         107 |        2.812 |           0.071 |              2.141 |              3.785 |         4.819 |       0.373 |               0.206 |              52.442 |                      1 |      1     |
| mlp                              | logit     |         107 |        2.832 |           0.166 |              2.196 |              3.462 |         4.411 |       0.477 |               0.015 |              33.055 |                      0 |      1     |
| ridge                            | logit     |         107 |        2.844 |           0.095 |              2.14  |              3.348 |         4.779 |       0.382 |               0.088 |              44.152 |                      0 |      1     |
| pcr                              | logit     |         107 |        2.873 |           0.054 |              2.264 |              3.461 |         4.668 |       0.412 |               1.174 |              47.628 |                      1 |      1     |
| elastic_net                      | logit     |         107 |        2.874 |           0.015 |              2.086 |              3.924 |         4.918 |       0.341 |               0.141 |              58.753 |                      1 |      1     |
| lucey_refit_bounded              | refit     |         107 |        2.96  |           0.021 |              2.482 |              3.468 |         3.969 |       0.577 |               0.605 |              22.783 |                      0 |      1     |
| kumar_refit_bounded              | refit     |         107 |        2.962 |           0.022 |              2.484 |              3.468 |         3.965 |       0.578 |               0.61  |              22.738 |                      0 |      1     |
| ard                              | logit     |         107 |        3.005 |           0.198 |              2.61  |              3.904 |         4.292 |       0.502 |               0.224 |              66.333 |                      1 |      1     |
| kumar_refit_linear               | refit     |         107 |        3.023 |           0.044 |              2.484 |              3.535 |         4.192 |       0.528 |             -32.05  |              18.91  |                      1 |      1     |
| lucey_refit_linear               | refit     |         107 |        3.031 |           0.046 |              2.494 |              3.55  |         4.209 |       0.524 |             -33.516 |              18.861 |                      1 |      1     |
| bayes_ridge                      | logit     |         107 |        3.052 |           0.058 |              2.399 |              3.662 |         4.63  |       0.424 |               0.602 |              37.55  |                      1 |      1     |
| pls                              | logit     |         107 |        3.541 |           0.571 |              2.428 |              3.632 |         6.422 |      -0.254 |               0.632 |              97.693 |                      1 |      1     |
| kumar_published_linear_atan2_2pi | published |         107 |        3.687 |           0     |              2.776 |              4.738 |         6.392 |      -0.097 |              -1.421 |              78.955 |                      4 |      1     |
| lucey_published_atan2_2pi        | published |         107 |        3.844 |           0     |              2.799 |              5.094 |         7.197 |      -0.392 |              -6.903 |             101.4   |                      9 |      1     |
| kumar_published_power_atan2_2pi  | published |         107 |        4.054 |           0     |              2.927 |              5.422 |         7.752 |      -0.614 |               0.305 |              97.53  |                      4 |      1     |
| kumar_published_linear_principal | published |         107 |        5.452 |           0     |              3.868 |              7.252 |        10.482 |      -1.952 |             -22.391 |              18.184 |                     11 |      1     |
| null_parent_mean                 | none      |         107 |        5.468 |           0.011 |              4.909 |              6.003 |         6.156 |      -0.018 |               9.939 |              10.791 |                      0 |      1     |
| lucey_published_principal        | published |         107 |        6.471 |           0     |              4.363 |              8.87  |        13.466 |      -3.871 |             -34.935 |              19.806 |                     17 |      1     |

## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)

| model                 | baseline                                    |   n_parents |   mae_a |   mae_b |   diff |   ci_lo |   ci_hi |   p_a_not_better |
|:----------------------|:--------------------------------------------|------------:|--------:|--------:|-------:|--------:|--------:|-----------------:|
| committee_mean[logit] | kumar_published_power_principal[published]  |         101 |   1.732 |   2.602 | -0.87  |  -1.262 |  -0.493 |            0     |
| committee_mean[logit] | lucey_refit_bounded[refit]                  |         107 |   1.899 |   2.958 | -1.058 |  -1.436 |  -0.687 |            0     |
| committee_mean[logit] | kumar_refit_bounded[refit]                  |         107 |   1.899 |   2.96  | -1.061 |  -1.438 |  -0.691 |            0     |
| committee_mean[logit] | kumar_refit_linear[refit]                   |         107 |   1.899 |   3.015 | -1.115 |  -1.513 |  -0.728 |            0     |
| committee_mean[logit] | lucey_refit_linear[refit]                   |         107 |   1.899 |   3.025 | -1.126 |  -1.529 |  -0.736 |            0     |
| committee_mean[logit] | kumar_published_linear_atan2_2pi[published] |         107 |   1.899 |   3.687 | -1.788 |  -2.679 |  -1.033 |            0     |
| committee_mean[logit] | lucey_published_atan2_2pi[published]        |         107 |   1.899 |   3.844 | -1.945 |  -3.071 |  -1.042 |            0     |
| committee_mean[logit] | kumar_published_power_atan2_2pi[published]  |         107 |   1.899 |   4.054 | -2.154 |  -3.322 |  -1.192 |            0     |
| committee_mean[logit] | kumar_published_linear_principal[published] |         107 |   1.899 |   5.452 | -3.552 |  -5.338 |  -2.006 |            0     |
| committee_mean[logit] | lucey_published_principal[published]        |         107 |   1.899 |   6.471 | -4.572 |  -6.987 |  -2.539 |            0     |
| svr_rbf[logit]        | kumar_published_power_principal[published]  |         101 |   1.797 |   2.602 | -0.805 |  -1.176 |  -0.432 |            0     |
| svr_rbf[logit]        | lucey_refit_bounded[refit]                  |         107 |   1.876 |   2.958 | -1.082 |  -1.47  |  -0.725 |            0     |
| svr_rbf[logit]        | kumar_refit_bounded[refit]                  |         107 |   1.876 |   2.96  | -1.084 |  -1.471 |  -0.729 |            0     |
| svr_rbf[logit]        | kumar_refit_linear[refit]                   |         107 |   1.876 |   3.015 | -1.139 |  -1.549 |  -0.754 |            0     |
| svr_rbf[logit]        | lucey_refit_linear[refit]                   |         107 |   1.876 |   3.025 | -1.149 |  -1.562 |  -0.765 |            0     |
| svr_rbf[logit]        | kumar_published_linear_atan2_2pi[published] |         107 |   1.876 |   3.687 | -1.811 |  -2.726 |  -1.047 |            0     |
| svr_rbf[logit]        | lucey_published_atan2_2pi[published]        |         107 |   1.876 |   3.844 | -1.968 |  -3.105 |  -1.062 |            0     |
| svr_rbf[logit]        | kumar_published_power_atan2_2pi[published]  |         107 |   1.876 |   4.054 | -2.178 |  -3.367 |  -1.171 |            0     |
| svr_rbf[logit]        | kumar_published_linear_principal[published] |         107 |   1.876 |   5.452 | -3.576 |  -5.371 |  -2.028 |            0     |
| svr_rbf[logit]        | lucey_published_principal[published]        |         107 |   1.876 |   6.471 | -4.595 |  -7.021 |  -2.54  |            0     |
| knn[logit]            | kumar_published_power_principal[published]  |         101 |   1.795 |   2.602 | -0.807 |  -1.283 |  -0.309 |            0     |
| knn[logit]            | lucey_refit_bounded[refit]                  |         107 |   1.989 |   2.958 | -0.969 |  -1.442 |  -0.476 |            0     |
| knn[logit]            | kumar_refit_bounded[refit]                  |         107 |   1.989 |   2.96  | -0.971 |  -1.445 |  -0.481 |            0     |
| knn[logit]            | kumar_refit_linear[refit]                   |         107 |   1.989 |   3.015 | -1.026 |  -1.528 |  -0.511 |            0     |
| knn[logit]            | lucey_refit_linear[refit]                   |         107 |   1.989 |   3.025 | -1.037 |  -1.538 |  -0.522 |            0     |
| knn[logit]            | kumar_published_linear_atan2_2pi[published] |         107 |   1.989 |   3.687 | -1.698 |  -2.563 |  -0.93  |            0     |
| knn[logit]            | lucey_published_atan2_2pi[published]        |         107 |   1.989 |   3.844 | -1.856 |  -2.911 |  -0.973 |            0     |
| knn[logit]            | kumar_published_power_atan2_2pi[published]  |         107 |   1.989 |   4.054 | -2.065 |  -3.207 |  -1.119 |            0     |
| knn[logit]            | kumar_published_linear_principal[published] |         107 |   1.989 |   5.452 | -3.463 |  -5.228 |  -1.952 |            0     |
| knn[logit]            | lucey_published_principal[published]        |         107 |   1.989 |   6.471 | -4.483 |  -6.838 |  -2.47  |            0     |
| gp_ard[logit]         | kumar_published_power_principal[published]  |         101 |   1.748 |   2.602 | -0.854 |  -1.275 |  -0.424 |            0     |
| gp_ard[logit]         | lucey_refit_bounded[refit]                  |         107 |   1.93  |   2.958 | -1.028 |  -1.459 |  -0.63  |            0     |
| gp_ard[logit]         | kumar_refit_bounded[refit]                  |         107 |   1.93  |   2.96  | -1.03  |  -1.461 |  -0.63  |            0     |
| gp_ard[logit]         | kumar_refit_linear[refit]                   |         107 |   1.93  |   3.015 | -1.085 |  -1.499 |  -0.712 |            0     |
| gp_ard[logit]         | lucey_refit_linear[refit]                   |         107 |   1.93  |   3.025 | -1.096 |  -1.509 |  -0.724 |            0     |
| gp_ard[logit]         | kumar_published_linear_atan2_2pi[published] |         107 |   1.93  |   3.687 | -1.757 |  -2.611 |  -1.029 |            0     |
| gp_ard[logit]         | lucey_published_atan2_2pi[published]        |         107 |   1.93  |   3.844 | -1.915 |  -2.979 |  -1.023 |            0     |
| gp_ard[logit]         | kumar_published_power_atan2_2pi[published]  |         107 |   1.93  |   4.054 | -2.124 |  -3.254 |  -1.187 |            0     |
| gp_ard[logit]         | kumar_published_linear_principal[published] |         107 |   1.93  |   5.452 | -3.522 |  -5.282 |  -2.019 |            0     |
| gp_ard[logit]         | lucey_published_principal[published]        |         107 |   1.93  |   6.471 | -4.542 |  -6.924 |  -2.516 |            0     |
| random_forest[logit]  | kumar_published_power_principal[published]  |         101 |   1.838 |   2.602 | -0.764 |  -1.114 |  -0.409 |            0     |
| random_forest[logit]  | lucey_refit_bounded[refit]                  |         107 |   2.035 |   2.958 | -0.923 |  -1.29  |  -0.58  |            0     |
| random_forest[logit]  | kumar_refit_bounded[refit]                  |         107 |   2.035 |   2.96  | -0.925 |  -1.292 |  -0.584 |            0     |
| random_forest[logit]  | kumar_refit_linear[refit]                   |         107 |   2.035 |   3.015 | -0.98  |  -1.343 |  -0.638 |            0     |
| random_forest[logit]  | lucey_refit_linear[refit]                   |         107 |   2.035 |   3.025 | -0.99  |  -1.355 |  -0.647 |            0     |
| random_forest[logit]  | kumar_published_linear_atan2_2pi[published] |         107 |   2.035 |   3.687 | -1.652 |  -2.496 |  -0.938 |            0     |
| random_forest[logit]  | lucey_published_atan2_2pi[published]        |         107 |   2.035 |   3.844 | -1.809 |  -2.886 |  -0.936 |            0     |
| random_forest[logit]  | kumar_published_power_atan2_2pi[published]  |         107 |   2.035 |   4.054 | -2.019 |  -3.142 |  -1.099 |            0     |
| random_forest[logit]  | kumar_published_linear_principal[published] |         107 |   2.035 |   5.452 | -3.417 |  -5.178 |  -1.891 |            0     |
| random_forest[logit]  | lucey_published_principal[published]        |         107 |   2.035 |   6.471 | -4.436 |  -6.84  |  -2.434 |            0     |
| gbr_huber[logit]      | kumar_published_power_principal[published]  |         101 |   1.9   |   2.602 | -0.702 |  -1.078 |  -0.328 |            0     |
| gbr_huber[logit]      | lucey_refit_bounded[refit]                  |         107 |   2.127 |   2.958 | -0.831 |  -1.221 |  -0.458 |            0     |
| gbr_huber[logit]      | kumar_refit_bounded[refit]                  |         107 |   2.127 |   2.96  | -0.833 |  -1.225 |  -0.461 |            0     |
| gbr_huber[logit]      | kumar_refit_linear[refit]                   |         107 |   2.127 |   3.015 | -0.888 |  -1.284 |  -0.495 |            0     |
| gbr_huber[logit]      | lucey_refit_linear[refit]                   |         107 |   2.127 |   3.025 | -0.898 |  -1.296 |  -0.507 |            0     |
| gbr_huber[logit]      | kumar_published_linear_atan2_2pi[published] |         107 |   2.127 |   3.687 | -1.56  |  -2.421 |  -0.848 |            0     |
| gbr_huber[logit]      | lucey_published_atan2_2pi[published]        |         107 |   2.127 |   3.844 | -1.717 |  -2.785 |  -0.842 |            0     |
| gbr_huber[logit]      | kumar_published_power_atan2_2pi[published]  |         107 |   2.127 |   4.054 | -1.927 |  -3.062 |  -1.007 |            0     |
| gbr_huber[logit]      | kumar_published_linear_principal[published] |         107 |   2.127 |   5.452 | -3.325 |  -5.074 |  -1.825 |            0     |
| gbr_huber[logit]      | lucey_published_principal[published]        |         107 |   2.127 |   6.471 | -4.344 |  -6.728 |  -2.34  |            0     |
| extra_trees[logit]    | kumar_published_power_principal[published]  |         101 |   1.954 |   2.602 | -0.648 |  -1.07  |  -0.215 |            0.002 |
| extra_trees[logit]    | lucey_refit_bounded[refit]                  |         107 |   2.122 |   2.958 | -0.836 |  -1.245 |  -0.45  |            0     |
| extra_trees[logit]    | kumar_refit_bounded[refit]                  |         107 |   2.122 |   2.96  | -0.838 |  -1.246 |  -0.453 |            0     |
| extra_trees[logit]    | kumar_refit_linear[refit]                   |         107 |   2.122 |   3.015 | -0.893 |  -1.297 |  -0.489 |            0     |
| extra_trees[logit]    | lucey_refit_linear[refit]                   |         107 |   2.122 |   3.025 | -0.903 |  -1.311 |  -0.503 |            0     |
| extra_trees[logit]    | kumar_published_linear_atan2_2pi[published] |         107 |   2.122 |   3.687 | -1.565 |  -2.462 |  -0.797 |            0     |
| extra_trees[logit]    | lucey_published_atan2_2pi[published]        |         107 |   2.122 |   3.844 | -1.722 |  -2.849 |  -0.789 |            0     |
| extra_trees[logit]    | kumar_published_power_atan2_2pi[published]  |         107 |   2.122 |   4.054 | -1.932 |  -3.107 |  -0.957 |            0     |
| extra_trees[logit]    | kumar_published_linear_principal[published] |         107 |   2.122 |   5.452 | -3.33  |  -5.115 |  -1.783 |            0     |
| extra_trees[logit]    | lucey_published_principal[published]        |         107 |   2.122 |   6.471 | -4.349 |  -6.773 |  -2.312 |            0     |
| xgboost[logit]        | kumar_published_power_principal[published]  |         101 |   1.902 |   2.602 | -0.7   |  -1.105 |  -0.309 |            0     |
| xgboost[logit]        | lucey_refit_bounded[refit]                  |         107 |   2.141 |   2.958 | -0.816 |  -1.234 |  -0.427 |            0     |
| xgboost[logit]        | kumar_refit_bounded[refit]                  |         107 |   2.141 |   2.96  | -0.819 |  -1.237 |  -0.429 |            0     |
| xgboost[logit]        | kumar_refit_linear[refit]                   |         107 |   2.141 |   3.015 | -0.873 |  -1.287 |  -0.478 |            0     |
| xgboost[logit]        | lucey_refit_linear[refit]                   |         107 |   2.141 |   3.025 | -0.884 |  -1.297 |  -0.491 |            0     |
| xgboost[logit]        | kumar_published_linear_atan2_2pi[published] |         107 |   2.141 |   3.687 | -1.546 |  -2.419 |  -0.817 |            0     |
| xgboost[logit]        | lucey_published_atan2_2pi[published]        |         107 |   2.141 |   3.844 | -1.703 |  -2.763 |  -0.832 |            0     |
| xgboost[logit]        | kumar_published_power_atan2_2pi[published]  |         107 |   2.141 |   4.054 | -1.912 |  -3.058 |  -0.987 |            0     |
| xgboost[logit]        | kumar_published_linear_principal[published] |         107 |   2.141 |   5.452 | -3.31  |  -5.028 |  -1.809 |            0     |
| xgboost[logit]        | lucey_published_principal[published]        |         107 |   2.141 |   6.471 | -4.33  |  -6.683 |  -2.322 |            0     |