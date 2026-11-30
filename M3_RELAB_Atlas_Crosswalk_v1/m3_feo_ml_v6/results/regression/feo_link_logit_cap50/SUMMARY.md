# feo_link_logit_cap50: repeat-averaged parent-level metrics (feo_wt_percent_mean)

| method                           | link      |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_30 |   coverage |
|:---------------------------------|:----------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|-----------------------:|-----------:|
| svr_rbf                          | logit     |         107 |        1.881 |             nan |              1.496 |              2.31  |         2.883 |       0.777 |               0.301 |              28.928 |                      0 |      1     |
| committee_mean                   | logit     |         107 |        1.987 |             nan |              1.61  |              2.392 |         2.908 |       0.773 |               0.528 |              21.467 |                      0 |      1     |
| random_forest                    | logit     |         107 |        1.999 |             nan |              1.597 |              2.424 |         2.995 |       0.759 |               0.52  |              20.84  |                      0 |      1     |
| xgboost                          | logit     |         107 |        2.013 |             nan |              1.614 |              2.431 |         2.999 |       0.758 |               0.483 |              22.853 |                      0 |      1     |
| lightgbm                         | logit     |         107 |        2.038 |             nan |              1.628 |              2.461 |         3.036 |       0.752 |               0.498 |              22.107 |                      0 |      1     |
| kernel_ridge_rbf                 | logit     |         107 |        2.047 |             nan |              1.632 |              2.526 |         3.164 |       0.731 |               0.298 |              31.61  |                      0 |      1     |
| gbr_huber                        | logit     |         107 |        2.057 |             nan |              1.621 |              2.537 |         3.244 |       0.717 |               0.408 |              21.994 |                      0 |      1     |
| knn                              | logit     |         107 |        2.074 |             nan |              1.611 |              2.597 |         3.357 |       0.697 |               0.322 |              21.313 |                      0 |      1     |
| extra_trees                      | logit     |         107 |        2.097 |             nan |              1.689 |              2.532 |         3.097 |       0.742 |               0.456 |              20.888 |                      0 |      1     |
| kernel_ridge_laplace             | logit     |         107 |        2.154 |             nan |              1.725 |              2.612 |         3.184 |       0.728 |               0.451 |              23.19  |                      0 |      1     |
| hist_gbm                         | logit     |         107 |        2.199 |             nan |              1.772 |              2.691 |         3.303 |       0.707 |               0.517 |              22.437 |                      0 |      1     |
| spline_gam                       | logit     |         107 |        2.25  |             nan |              1.771 |              2.782 |         3.545 |       0.662 |               0.706 |              25.859 |                      0 |      1     |
| monotone_hgb                     | logit     |         107 |        2.289 |             nan |              1.852 |              2.773 |         3.341 |       0.7   |               0.561 |              22.931 |                      0 |      1     |
| gp_ard                           | logit     |         107 |        2.38  |             nan |              1.907 |              2.923 |         3.649 |       0.642 |               0.361 |              22.583 |                      0 |      1     |
| mlp                              | logit     |         107 |        2.457 |             nan |              1.961 |              2.977 |         3.676 |       0.637 |               0.32  |              41.325 |                      0 |      1     |
| kumar_published_power_principal  | published |         101 |        2.626 |             nan |              2.191 |              3.071 |         3.486 |       0.664 |               0.305 |              18.277 |                      0 |      0.881 |
| huber                            | logit     |         107 |        2.86  |             nan |              2.19  |              3.668 |         4.787 |       0.384 |               0.485 |              49.923 |                      1 |      1     |
| elastic_net                      | logit     |         107 |        2.877 |             nan |              2.23  |              3.64  |         4.801 |       0.381 |               0.984 |              44.279 |                      1 |      1     |
| ridge                            | logit     |         107 |        2.992 |             nan |              2.297 |              3.821 |         5.033 |       0.32  |               0.77  |              46.636 |                      1 |      1     |
| pls                              | logit     |         107 |        3.018 |             nan |              2.471 |              3.629 |         4.267 |       0.511 |               1.348 |              36.79  |                      1 |      1     |
| kumar_refit_linear               | refit     |         107 |        3.082 |             nan |              2.54  |              3.655 |         4.28  |       0.508 |             -26.699 |              17.726 |                      0 |      1     |
| bayes_ridge                      | logit     |         107 |        3.095 |             nan |              2.516 |              3.732 |         4.507 |       0.454 |               1.221 |              31.495 |                      1 |      1     |
| lucey_refit_linear               | refit     |         107 |        3.104 |             nan |              2.561 |              3.684 |         4.307 |       0.502 |             -26.875 |              17.703 |                      0 |      1     |
| kumar_refit_bounded              | refit     |         107 |        3.112 |             nan |              2.626 |              3.639 |         4.095 |       0.55  |               0.398 |              19.067 |                      0 |      1     |
| lucey_refit_bounded              | refit     |         107 |        3.114 |             nan |              2.63  |              3.642 |         4.105 |       0.547 |               0.332 |              19.058 |                      0 |      1     |
| pcr                              | logit     |         107 |        3.118 |             nan |              2.451 |              3.915 |         4.99  |       0.331 |               1.342 |              44.642 |                      1 |      1     |
| ard                              | logit     |         107 |        3.152 |             nan |              2.481 |              3.924 |         4.978 |       0.334 |               1.147 |              49.951 |                      1 |      1     |
| kumar_published_linear_atan2_2pi | published |         107 |        3.647 |             nan |              2.734 |              4.689 |         6.395 |      -0.098 |              -1.421 |              78.955 |                      4 |      1     |
| lucey_published_atan2_2pi        | published |         107 |        3.874 |             nan |              2.844 |              5.092 |         7.223 |      -0.401 |              -6.903 |             101.4   |                      9 |      1     |
| kumar_published_power_atan2_2pi  | published |         107 |        4.015 |             nan |              2.874 |              5.362 |         7.754 |      -0.615 |               0.305 |              97.53  |                      4 |      1     |
| null_parent_mean                 | none      |         107 |        5.467 |             nan |              4.909 |              6.003 |         6.163 |      -0.02  |               9.939 |              10.663 |                      0 |      1     |
| kumar_published_linear_principal | published |         107 |        5.481 |             nan |              3.882 |              7.294 |        10.51  |      -1.967 |             -22.391 |              18.184 |                     11 |      1     |
| lucey_published_principal        | published |         107 |        6.575 |             nan |              4.462 |              8.942 |        13.507 |      -3.901 |             -34.935 |              19.806 |                     17 |      1     |

## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)

| model                   | baseline                                    |   n_parents |   mae_a |   mae_b |   diff |   ci_lo |   ci_hi |   p_a_not_better |
|:------------------------|:--------------------------------------------|------------:|--------:|--------:|-------:|--------:|--------:|-----------------:|
| svr_rbf[logit]          | kumar_published_power_principal[published]  |         101 |   1.853 |   2.626 | -0.773 |  -1.135 |  -0.398 |            0     |
| svr_rbf[logit]          | kumar_refit_linear[refit]                   |         107 |   1.881 |   3.082 | -1.201 |  -1.669 |  -0.762 |            0     |
| svr_rbf[logit]          | lucey_refit_linear[refit]                   |         107 |   1.881 |   3.104 | -1.223 |  -1.693 |  -0.783 |            0     |
| svr_rbf[logit]          | kumar_refit_bounded[refit]                  |         107 |   1.881 |   3.112 | -1.23  |  -1.63  |  -0.847 |            0     |
| svr_rbf[logit]          | lucey_refit_bounded[refit]                  |         107 |   1.881 |   3.114 | -1.233 |  -1.634 |  -0.85  |            0     |
| svr_rbf[logit]          | kumar_published_linear_atan2_2pi[published] |         107 |   1.881 |   3.647 | -1.766 |  -2.743 |  -0.926 |            0     |
| svr_rbf[logit]          | lucey_published_atan2_2pi[published]        |         107 |   1.881 |   3.874 | -1.992 |  -3.188 |  -1.03  |            0     |
| svr_rbf[logit]          | kumar_published_power_atan2_2pi[published]  |         107 |   1.881 |   4.015 | -2.134 |  -3.408 |  -1.078 |            0     |
| svr_rbf[logit]          | kumar_published_linear_principal[published] |         107 |   1.881 |   5.481 | -3.599 |  -5.432 |  -1.998 |            0     |
| svr_rbf[logit]          | lucey_published_principal[published]        |         107 |   1.881 |   6.575 | -4.693 |  -7.162 |  -2.608 |            0     |
| committee_mean[logit]   | kumar_published_power_principal[published]  |         101 |   1.892 |   2.626 | -0.735 |  -1.114 |  -0.352 |            0     |
| committee_mean[logit]   | kumar_refit_linear[refit]                   |         107 |   1.987 |   3.082 | -1.095 |  -1.522 |  -0.678 |            0     |
| committee_mean[logit]   | lucey_refit_linear[refit]                   |         107 |   1.987 |   3.104 | -1.117 |  -1.546 |  -0.699 |            0     |
| committee_mean[logit]   | kumar_refit_bounded[refit]                  |         107 |   1.987 |   3.112 | -1.124 |  -1.499 |  -0.769 |            0     |
| committee_mean[logit]   | lucey_refit_bounded[refit]                  |         107 |   1.987 |   3.114 | -1.127 |  -1.502 |  -0.768 |            0     |
| committee_mean[logit]   | kumar_published_linear_atan2_2pi[published] |         107 |   1.987 |   3.647 | -1.66  |  -2.614 |  -0.854 |            0     |
| committee_mean[logit]   | lucey_published_atan2_2pi[published]        |         107 |   1.987 |   3.874 | -1.886 |  -3.063 |  -0.946 |            0     |
| committee_mean[logit]   | kumar_published_power_atan2_2pi[published]  |         107 |   1.987 |   4.015 | -2.028 |  -3.254 |  -1.004 |            0     |
| committee_mean[logit]   | kumar_published_linear_principal[published] |         107 |   1.987 |   5.481 | -3.493 |  -5.338 |  -1.903 |            0     |
| committee_mean[logit]   | lucey_published_principal[published]        |         107 |   1.987 |   6.575 | -4.587 |  -7.028 |  -2.488 |            0     |
| random_forest[logit]    | kumar_published_power_principal[published]  |         101 |   1.902 |   2.626 | -0.724 |  -1.078 |  -0.368 |            0     |
| random_forest[logit]    | kumar_refit_linear[refit]                   |         107 |   1.999 |   3.082 | -1.083 |  -1.475 |  -0.706 |            0     |
| random_forest[logit]    | lucey_refit_linear[refit]                   |         107 |   1.999 |   3.104 | -1.105 |  -1.504 |  -0.72  |            0     |
| random_forest[logit]    | kumar_refit_bounded[refit]                  |         107 |   1.999 |   3.112 | -1.113 |  -1.457 |  -0.784 |            0     |
| random_forest[logit]    | lucey_refit_bounded[refit]                  |         107 |   1.999 |   3.114 | -1.115 |  -1.461 |  -0.784 |            0     |
| random_forest[logit]    | kumar_published_linear_atan2_2pi[published] |         107 |   1.999 |   3.647 | -1.648 |  -2.57  |  -0.876 |            0     |
| random_forest[logit]    | lucey_published_atan2_2pi[published]        |         107 |   1.999 |   3.874 | -1.875 |  -3.021 |  -0.964 |            0     |
| random_forest[logit]    | kumar_published_power_atan2_2pi[published]  |         107 |   1.999 |   4.015 | -2.017 |  -3.212 |  -1.023 |            0     |
| random_forest[logit]    | kumar_published_linear_principal[published] |         107 |   1.999 |   5.481 | -3.482 |  -5.298 |  -1.915 |            0     |
| random_forest[logit]    | lucey_published_principal[published]        |         107 |   1.999 |   6.575 | -4.576 |  -7.017 |  -2.492 |            0     |
| xgboost[logit]          | kumar_published_power_principal[published]  |         101 |   1.919 |   2.626 | -0.707 |  -1.109 |  -0.306 |            0     |
| xgboost[logit]          | kumar_refit_linear[refit]                   |         107 |   2.013 |   3.082 | -1.069 |  -1.491 |  -0.66  |            0     |
| xgboost[logit]          | lucey_refit_linear[refit]                   |         107 |   2.013 |   3.104 | -1.091 |  -1.515 |  -0.679 |            0     |
| xgboost[logit]          | kumar_refit_bounded[refit]                  |         107 |   2.013 |   3.112 | -1.099 |  -1.489 |  -0.735 |            0     |
| xgboost[logit]          | lucey_refit_bounded[refit]                  |         107 |   2.013 |   3.114 | -1.101 |  -1.495 |  -0.739 |            0     |
| xgboost[logit]          | kumar_published_linear_atan2_2pi[published] |         107 |   2.013 |   3.647 | -1.634 |  -2.58  |  -0.822 |            0     |
| xgboost[logit]          | lucey_published_atan2_2pi[published]        |         107 |   2.013 |   3.874 | -1.861 |  -3.002 |  -0.919 |            0     |
| xgboost[logit]          | kumar_published_power_atan2_2pi[published]  |         107 |   2.013 |   4.015 | -2.003 |  -3.242 |  -0.977 |            0     |
| xgboost[logit]          | kumar_published_linear_principal[published] |         107 |   2.013 |   5.481 | -3.468 |  -5.276 |  -1.906 |            0     |
| xgboost[logit]          | lucey_published_principal[published]        |         107 |   2.013 |   6.575 | -4.562 |  -6.998 |  -2.49  |            0     |
| lightgbm[logit]         | kumar_published_power_principal[published]  |         101 |   1.898 |   2.626 | -0.728 |  -1.126 |  -0.34  |            0     |
| lightgbm[logit]         | kumar_refit_linear[refit]                   |         107 |   2.038 |   3.082 | -1.044 |  -1.479 |  -0.624 |            0     |
| lightgbm[logit]         | lucey_refit_linear[refit]                   |         107 |   2.038 |   3.104 | -1.066 |  -1.5   |  -0.646 |            0     |
| lightgbm[logit]         | kumar_refit_bounded[refit]                  |         107 |   2.038 |   3.112 | -1.073 |  -1.471 |  -0.698 |            0     |
| lightgbm[logit]         | lucey_refit_bounded[refit]                  |         107 |   2.038 |   3.114 | -1.076 |  -1.474 |  -0.698 |            0     |
| lightgbm[logit]         | kumar_published_linear_atan2_2pi[published] |         107 |   2.038 |   3.647 | -1.609 |  -2.547 |  -0.794 |            0     |
| lightgbm[logit]         | lucey_published_atan2_2pi[published]        |         107 |   2.038 |   3.874 | -1.835 |  -2.984 |  -0.909 |            0     |
| lightgbm[logit]         | kumar_published_power_atan2_2pi[published]  |         107 |   2.038 |   4.015 | -1.977 |  -3.185 |  -0.972 |            0     |
| lightgbm[logit]         | kumar_published_linear_principal[published] |         107 |   2.038 |   5.481 | -3.442 |  -5.267 |  -1.873 |            0     |
| lightgbm[logit]         | lucey_published_principal[published]        |         107 |   2.038 |   6.575 | -4.536 |  -6.973 |  -2.472 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_power_principal[published]  |         101 |   2.032 |   2.626 | -0.594 |  -1.045 |  -0.133 |            0.008 |
| kernel_ridge_rbf[logit] | kumar_refit_linear[refit]                   |         107 |   2.047 |   3.082 | -1.035 |  -1.588 |  -0.498 |            0     |
| kernel_ridge_rbf[logit] | lucey_refit_linear[refit]                   |         107 |   2.047 |   3.104 | -1.057 |  -1.614 |  -0.519 |            0     |
| kernel_ridge_rbf[logit] | kumar_refit_bounded[refit]                  |         107 |   2.047 |   3.112 | -1.064 |  -1.545 |  -0.602 |            0     |
| kernel_ridge_rbf[logit] | lucey_refit_bounded[refit]                  |         107 |   2.047 |   3.114 | -1.067 |  -1.547 |  -0.601 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_linear_atan2_2pi[published] |         107 |   2.047 |   3.647 | -1.6   |  -2.624 |  -0.731 |            0     |
| kernel_ridge_rbf[logit] | lucey_published_atan2_2pi[published]        |         107 |   2.047 |   3.874 | -1.826 |  -3.033 |  -0.814 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_power_atan2_2pi[published]  |         107 |   2.047 |   4.015 | -1.968 |  -3.261 |  -0.876 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_linear_principal[published] |         107 |   2.047 |   5.481 | -3.433 |  -5.342 |  -1.8   |            0     |
| kernel_ridge_rbf[logit] | lucey_published_principal[published]        |         107 |   2.047 |   6.575 | -4.527 |  -7.012 |  -2.388 |            0     |
| gbr_huber[logit]        | kumar_published_power_principal[published]  |         101 |   1.897 |   2.626 | -0.729 |  -1.112 |  -0.345 |            0     |
| gbr_huber[logit]        | kumar_refit_linear[refit]                   |         107 |   2.057 |   3.082 | -1.026 |  -1.446 |  -0.601 |            0     |
| gbr_huber[logit]        | lucey_refit_linear[refit]                   |         107 |   2.057 |   3.104 | -1.047 |  -1.468 |  -0.622 |            0     |
| gbr_huber[logit]        | kumar_refit_bounded[refit]                  |         107 |   2.057 |   3.112 | -1.055 |  -1.427 |  -0.685 |            0     |
| gbr_huber[logit]        | lucey_refit_bounded[refit]                  |         107 |   2.057 |   3.114 | -1.058 |  -1.431 |  -0.687 |            0     |
| gbr_huber[logit]        | kumar_published_linear_atan2_2pi[published] |         107 |   2.057 |   3.647 | -1.591 |  -2.526 |  -0.792 |            0     |
| gbr_huber[logit]        | lucey_published_atan2_2pi[published]        |         107 |   2.057 |   3.874 | -1.817 |  -2.938 |  -0.896 |            0     |
| gbr_huber[logit]        | kumar_published_power_atan2_2pi[published]  |         107 |   2.057 |   4.015 | -1.959 |  -3.153 |  -0.958 |            0     |
| gbr_huber[logit]        | kumar_published_linear_principal[published] |         107 |   2.057 |   5.481 | -3.424 |  -5.232 |  -1.87  |            0     |
| gbr_huber[logit]        | lucey_published_principal[published]        |         107 |   2.057 |   6.575 | -4.518 |  -6.917 |  -2.468 |            0     |
| knn[logit]              | kumar_published_power_principal[published]  |         101 |   1.921 |   2.626 | -0.706 |  -1.186 |  -0.211 |            0.004 |
| knn[logit]              | kumar_refit_linear[refit]                   |         107 |   2.074 |   3.082 | -1.008 |  -1.546 |  -0.468 |            0     |
| knn[logit]              | lucey_refit_linear[refit]                   |         107 |   2.074 |   3.104 | -1.03  |  -1.571 |  -0.488 |            0     |
| knn[logit]              | kumar_refit_bounded[refit]                  |         107 |   2.074 |   3.112 | -1.037 |  -1.534 |  -0.524 |            0     |
| knn[logit]              | lucey_refit_bounded[refit]                  |         107 |   2.074 |   3.114 | -1.04  |  -1.539 |  -0.527 |            0     |
| knn[logit]              | kumar_published_linear_atan2_2pi[published] |         107 |   2.074 |   3.647 | -1.573 |  -2.466 |  -0.79  |            0     |
| knn[logit]              | lucey_published_atan2_2pi[published]        |         107 |   2.074 |   3.874 | -1.8   |  -2.91  |  -0.908 |            0     |
| knn[logit]              | kumar_published_power_atan2_2pi[published]  |         107 |   2.074 |   4.015 | -1.941 |  -3.088 |  -0.971 |            0     |
| knn[logit]              | kumar_published_linear_principal[published] |         107 |   2.074 |   5.481 | -3.407 |  -5.179 |  -1.862 |            0     |
| knn[logit]              | lucey_published_principal[published]        |         107 |   2.074 |   6.575 | -4.501 |  -6.871 |  -2.478 |            0     |