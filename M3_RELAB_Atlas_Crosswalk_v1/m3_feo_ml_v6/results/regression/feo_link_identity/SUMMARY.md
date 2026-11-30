# feo_link_identity: repeat-averaged parent-level metrics (feo_wt_percent_mean)

| method                           | link      |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_30 |   coverage |
|:---------------------------------|:----------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|-----------------------:|-----------:|
| svr_rbf                          | identity  |         107 |        1.981 |             nan |              1.616 |              2.409 |         2.972 |       0.763 |              -0.239 |              23.812 |                      0 |      1     |
| committee_mean                   | identity  |         107 |        2.01  |             nan |              1.661 |              2.426 |         2.899 |       0.774 |               0.372 |              21.569 |                      0 |      1     |
| gbr_huber                        | identity  |         107 |        2.052 |             nan |              1.624 |              2.536 |         3.223 |       0.721 |               0.197 |              22.067 |                      0 |      1     |
| extra_trees                      | identity  |         107 |        2.082 |             nan |              1.71  |              2.492 |         2.992 |       0.76  |               0.618 |              21.152 |                      0 |      1     |
| kernel_ridge_rbf                 | identity  |         107 |        2.091 |             nan |              1.727 |              2.497 |         2.953 |       0.766 |              -2.717 |              23.792 |                      1 |      1     |
| xgboost                          | identity  |         107 |        2.093 |             nan |              1.715 |              2.504 |         2.978 |       0.762 |              -0.254 |              21.902 |                      0 |      1     |
| random_forest                    | identity  |         107 |        2.107 |             nan |              1.686 |              2.603 |         3.208 |       0.724 |               0.581 |              20.705 |                      0 |      1     |
| knn                              | identity  |         107 |        2.124 |             nan |              1.649 |              2.646 |         3.385 |       0.692 |               0.363 |              21.313 |                      0 |      1     |
| lightgbm                         | identity  |         107 |        2.15  |             nan |              1.76  |              2.607 |         3.11  |       0.74  |              -0.943 |              22.114 |                      0 |      1     |
| hist_gbm                         | identity  |         107 |        2.155 |             nan |              1.776 |              2.621 |         3.112 |       0.74  |               0.571 |              21.959 |                      0 |      1     |
| kernel_ridge_laplace             | identity  |         107 |        2.161 |             nan |              1.779 |              2.571 |         3.046 |       0.751 |              -0.137 |              21.809 |                      0 |      1     |
| monotone_hgb                     | identity  |         107 |        2.173 |             nan |              1.805 |              2.598 |         3.038 |       0.752 |               0.095 |              21.121 |                      0 |      1     |
| gp_ard                           | identity  |         107 |        2.309 |             nan |              1.777 |              2.891 |         3.816 |       0.609 |              -1.491 |              21.985 |                      0 |      1     |
| spline_gam                       | identity  |         107 |        2.33  |             nan |              1.897 |              2.824 |         3.385 |       0.692 |              -3.662 |              21.809 |                      0 |      1     |
| mlp                              | identity  |         107 |        2.536 |             nan |              2.07  |              3.037 |         3.629 |       0.646 |               1.694 |              46.832 |                      0 |      1     |
| kumar_published_power_principal  | published |         101 |        2.626 |             nan |              2.191 |              3.071 |         3.486 |       0.664 |               0.305 |              18.277 |                      0 |      0.881 |
| ridge                            | identity  |         107 |        2.756 |             nan |              2.174 |              3.532 |         4.551 |       0.444 |              -2.088 |              54.36  |                      1 |      1     |
| elastic_net                      | identity  |         107 |        2.834 |             nan |              2.244 |              3.611 |         4.655 |       0.418 |              -2.256 |              56.226 |                      1 |      1     |
| huber                            | identity  |         107 |        2.845 |             nan |              2.261 |              3.522 |         4.405 |       0.479 |              -4.979 |              83.954 |                      1 |      1     |
| pcr                              | identity  |         107 |        3.082 |             nan |              2.569 |              3.713 |         4.333 |       0.496 |              -2.111 |              36.949 |                      1 |      1     |
| kumar_refit_linear               | refit     |         107 |        3.082 |             nan |              2.54  |              3.655 |         4.28  |       0.508 |             -26.699 |              17.726 |                      0 |      1     |
| lucey_refit_linear               | refit     |         107 |        3.104 |             nan |              2.561 |              3.684 |         4.307 |       0.502 |             -26.875 |              17.703 |                      0 |      1     |
| kumar_refit_bounded              | refit     |         107 |        3.119 |             nan |              2.639 |              3.645 |         4.114 |       0.545 |               0.734 |              19.609 |                      0 |      1     |
| lucey_refit_bounded              | refit     |         107 |        3.121 |             nan |              2.637 |              3.649 |         4.123 |       0.543 |               0.726 |              19.605 |                      0 |      1     |
| ard                              | identity  |         107 |        3.128 |             nan |              2.587 |              3.705 |         4.345 |       0.493 |             -10.073 |              54.102 |                      1 |      1     |
| bayes_ridge                      | identity  |         107 |        3.196 |             nan |              2.692 |              3.732 |         4.253 |       0.514 |              -0.227 |              30.927 |                      1 |      1     |
| pls                              | identity  |         107 |        3.272 |             nan |              2.644 |              4.011 |         4.821 |       0.376 |             -13.886 |              32.171 |                      2 |      1     |
| kumar_published_linear_atan2_2pi | published |         107 |        3.647 |             nan |              2.734 |              4.689 |         6.395 |      -0.098 |              -1.421 |              78.955 |                      4 |      1     |
| lucey_published_atan2_2pi        | published |         107 |        3.874 |             nan |              2.844 |              5.092 |         7.223 |      -0.401 |              -6.903 |             101.4   |                      9 |      1     |
| kumar_published_power_atan2_2pi  | published |         107 |        4.015 |             nan |              2.874 |              5.362 |         7.754 |      -0.615 |               0.305 |              97.53  |                      4 |      1     |
| null_parent_mean                 | none      |         107 |        5.467 |             nan |              4.909 |              6.003 |         6.163 |      -0.02  |               9.939 |              10.663 |                      0 |      1     |
| kumar_published_linear_principal | published |         107 |        5.481 |             nan |              3.882 |              7.294 |        10.51  |      -1.967 |             -22.391 |              18.184 |                     11 |      1     |
| lucey_published_principal        | published |         107 |        6.575 |             nan |              4.462 |              8.942 |        13.507 |      -3.901 |             -34.935 |              19.806 |                     17 |      1     |

## Paired parent bootstrap (MAE model - MAE baseline on matched parents; negative = model better)

| model                      | baseline                                    |   n_parents |   mae_a |   mae_b |   diff |   ci_lo |   ci_hi |   p_a_not_better |
|:---------------------------|:--------------------------------------------|------------:|--------:|--------:|-------:|--------:|--------:|-----------------:|
| svr_rbf[identity]          | kumar_published_power_principal[published]  |         101 |   1.994 |   2.626 | -0.633 |  -1.019 |  -0.235 |            0.001 |
| svr_rbf[identity]          | kumar_refit_linear[refit]                   |         107 |   1.981 |   3.082 | -1.101 |  -1.622 |  -0.6   |            0     |
| svr_rbf[identity]          | lucey_refit_linear[refit]                   |         107 |   1.981 |   3.104 | -1.123 |  -1.65  |  -0.614 |            0     |
| svr_rbf[identity]          | kumar_refit_bounded[refit]                  |         107 |   1.981 |   3.119 | -1.138 |  -1.599 |  -0.688 |            0     |
| svr_rbf[identity]          | lucey_refit_bounded[refit]                  |         107 |   1.981 |   3.121 | -1.14  |  -1.601 |  -0.689 |            0     |
| svr_rbf[identity]          | kumar_published_linear_atan2_2pi[published] |         107 |   1.981 |   3.647 | -1.666 |  -2.701 |  -0.769 |            0     |
| svr_rbf[identity]          | lucey_published_atan2_2pi[published]        |         107 |   1.981 |   3.874 | -1.893 |  -3.166 |  -0.848 |            0     |
| svr_rbf[identity]          | kumar_published_power_atan2_2pi[published]  |         107 |   1.981 |   4.015 | -2.034 |  -3.36  |  -0.904 |            0     |
| svr_rbf[identity]          | kumar_published_linear_principal[published] |         107 |   1.981 |   5.481 | -3.5   |  -5.388 |  -1.886 |            0     |
| svr_rbf[identity]          | lucey_published_principal[published]        |         107 |   1.981 |   6.575 | -4.594 |  -7.076 |  -2.453 |            0     |
| committee_mean[identity]   | kumar_published_power_principal[published]  |         101 |   1.966 |   2.626 | -0.66  |  -1.059 |  -0.243 |            0.002 |
| committee_mean[identity]   | kumar_refit_linear[refit]                   |         107 |   2.01  |   3.082 | -1.072 |  -1.544 |  -0.593 |            0     |
| committee_mean[identity]   | lucey_refit_linear[refit]                   |         107 |   2.01  |   3.104 | -1.094 |  -1.568 |  -0.615 |            0     |
| committee_mean[identity]   | kumar_refit_bounded[refit]                  |         107 |   2.01  |   3.119 | -1.108 |  -1.536 |  -0.697 |            0     |
| committee_mean[identity]   | lucey_refit_bounded[refit]                  |         107 |   2.01  |   3.121 | -1.11  |  -1.542 |  -0.696 |            0     |
| committee_mean[identity]   | kumar_published_linear_atan2_2pi[published] |         107 |   2.01  |   3.647 | -1.637 |  -2.626 |  -0.775 |            0     |
| committee_mean[identity]   | lucey_published_atan2_2pi[published]        |         107 |   2.01  |   3.874 | -1.863 |  -3.074 |  -0.881 |            0     |
| committee_mean[identity]   | kumar_published_power_atan2_2pi[published]  |         107 |   2.01  |   4.015 | -2.005 |  -3.284 |  -0.935 |            0     |
| committee_mean[identity]   | kumar_published_linear_principal[published] |         107 |   2.01  |   5.481 | -3.47  |  -5.345 |  -1.871 |            0     |
| committee_mean[identity]   | lucey_published_principal[published]        |         107 |   2.01  |   6.575 | -4.564 |  -7.024 |  -2.445 |            0     |
| gbr_huber[identity]        | kumar_published_power_principal[published]  |         101 |   1.975 |   2.626 | -0.652 |  -1.099 |  -0.2   |            0.003 |
| gbr_huber[identity]        | kumar_refit_linear[refit]                   |         107 |   2.052 |   3.082 | -1.03  |  -1.531 |  -0.498 |            0     |
| gbr_huber[identity]        | lucey_refit_linear[refit]                   |         107 |   2.052 |   3.104 | -1.052 |  -1.553 |  -0.52  |            0     |
| gbr_huber[identity]        | kumar_refit_bounded[refit]                  |         107 |   2.052 |   3.119 | -1.067 |  -1.522 |  -0.615 |            0     |
| gbr_huber[identity]        | lucey_refit_bounded[refit]                  |         107 |   2.052 |   3.121 | -1.069 |  -1.522 |  -0.615 |            0     |
| gbr_huber[identity]        | kumar_published_linear_atan2_2pi[published] |         107 |   2.052 |   3.647 | -1.595 |  -2.606 |  -0.715 |            0     |
| gbr_huber[identity]        | lucey_published_atan2_2pi[published]        |         107 |   2.052 |   3.874 | -1.822 |  -2.982 |  -0.818 |            0     |
| gbr_huber[identity]        | kumar_published_power_atan2_2pi[published]  |         107 |   2.052 |   4.015 | -1.964 |  -3.237 |  -0.872 |            0     |
| gbr_huber[identity]        | kumar_published_linear_principal[published] |         107 |   2.052 |   5.481 | -3.429 |  -5.288 |  -1.805 |            0     |
| gbr_huber[identity]        | lucey_published_principal[published]        |         107 |   2.052 |   6.575 | -4.523 |  -6.977 |  -2.432 |            0     |
| extra_trees[identity]      | kumar_published_power_principal[published]  |         101 |   2.022 |   2.626 | -0.604 |  -1.032 |  -0.165 |            0.004 |
| extra_trees[identity]      | kumar_refit_linear[refit]                   |         107 |   2.082 |   3.082 | -1.001 |  -1.493 |  -0.517 |            0     |
| extra_trees[identity]      | lucey_refit_linear[refit]                   |         107 |   2.082 |   3.104 | -1.022 |  -1.513 |  -0.539 |            0     |
| extra_trees[identity]      | kumar_refit_bounded[refit]                  |         107 |   2.082 |   3.119 | -1.037 |  -1.461 |  -0.634 |            0     |
| extra_trees[identity]      | lucey_refit_bounded[refit]                  |         107 |   2.082 |   3.121 | -1.039 |  -1.464 |  -0.637 |            0     |
| extra_trees[identity]      | kumar_published_linear_atan2_2pi[published] |         107 |   2.082 |   3.647 | -1.566 |  -2.562 |  -0.691 |            0     |
| extra_trees[identity]      | lucey_published_atan2_2pi[published]        |         107 |   2.082 |   3.874 | -1.792 |  -2.985 |  -0.805 |            0     |
| extra_trees[identity]      | kumar_published_power_atan2_2pi[published]  |         107 |   2.082 |   4.015 | -1.934 |  -3.215 |  -0.874 |            0     |
| extra_trees[identity]      | kumar_published_linear_principal[published] |         107 |   2.082 |   5.481 | -3.399 |  -5.264 |  -1.79  |            0     |
| extra_trees[identity]      | lucey_published_principal[published]        |         107 |   2.082 |   6.575 | -4.493 |  -6.955 |  -2.396 |            0     |
| kernel_ridge_rbf[identity] | kumar_published_power_principal[published]  |         101 |   2.062 |   2.626 | -0.564 |  -0.952 |  -0.174 |            0.003 |
| kernel_ridge_rbf[identity] | kumar_refit_linear[refit]                   |         107 |   2.091 |   3.082 | -0.992 |  -1.488 |  -0.52  |            0     |
| kernel_ridge_rbf[identity] | lucey_refit_linear[refit]                   |         107 |   2.091 |   3.104 | -1.013 |  -1.508 |  -0.541 |            0     |
| kernel_ridge_rbf[identity] | kumar_refit_bounded[refit]                  |         107 |   2.091 |   3.119 | -1.028 |  -1.464 |  -0.602 |            0     |
| kernel_ridge_rbf[identity] | lucey_refit_bounded[refit]                  |         107 |   2.091 |   3.121 | -1.03  |  -1.466 |  -0.601 |            0     |
| kernel_ridge_rbf[identity] | kumar_published_linear_atan2_2pi[published] |         107 |   2.091 |   3.647 | -1.557 |  -2.537 |  -0.699 |            0     |
| kernel_ridge_rbf[identity] | lucey_published_atan2_2pi[published]        |         107 |   2.091 |   3.874 | -1.783 |  -3.003 |  -0.784 |            0     |
| kernel_ridge_rbf[identity] | kumar_published_power_atan2_2pi[published]  |         107 |   2.091 |   4.015 | -1.925 |  -3.211 |  -0.858 |            0     |
| kernel_ridge_rbf[identity] | kumar_published_linear_principal[published] |         107 |   2.091 |   5.481 | -3.39  |  -5.226 |  -1.812 |            0     |
| kernel_ridge_rbf[identity] | lucey_published_principal[published]        |         107 |   2.091 |   6.575 | -4.484 |  -6.942 |  -2.384 |            0     |
| xgboost[identity]          | kumar_published_power_principal[published]  |         101 |   2.032 |   2.626 | -0.594 |  -1.012 |  -0.147 |            0.005 |
| xgboost[identity]          | kumar_refit_linear[refit]                   |         107 |   2.093 |   3.082 | -0.989 |  -1.496 |  -0.469 |            0     |
| xgboost[identity]          | lucey_refit_linear[refit]                   |         107 |   2.093 |   3.104 | -1.011 |  -1.517 |  -0.49  |            0     |
| xgboost[identity]          | kumar_refit_bounded[refit]                  |         107 |   2.093 |   3.119 | -1.026 |  -1.472 |  -0.585 |            0     |
| xgboost[identity]          | lucey_refit_bounded[refit]                  |         107 |   2.093 |   3.121 | -1.028 |  -1.48  |  -0.585 |            0     |
| xgboost[identity]          | kumar_published_linear_atan2_2pi[published] |         107 |   2.093 |   3.647 | -1.554 |  -2.548 |  -0.677 |            0     |
| xgboost[identity]          | lucey_published_atan2_2pi[published]        |         107 |   2.093 |   3.874 | -1.781 |  -2.958 |  -0.805 |            0     |
| xgboost[identity]          | kumar_published_power_atan2_2pi[published]  |         107 |   2.093 |   4.015 | -1.922 |  -3.192 |  -0.85  |            0     |
| xgboost[identity]          | kumar_published_linear_principal[published] |         107 |   2.093 |   5.481 | -3.388 |  -5.244 |  -1.779 |            0     |
| xgboost[identity]          | lucey_published_principal[published]        |         107 |   2.093 |   6.575 | -4.482 |  -6.943 |  -2.39  |            0     |
| random_forest[identity]    | kumar_published_power_principal[published]  |         101 |   2.071 |   2.626 | -0.555 |  -1.001 |  -0.079 |            0.011 |
| random_forest[identity]    | kumar_refit_linear[refit]                   |         107 |   2.107 |   3.082 | -0.975 |  -1.475 |  -0.445 |            0     |
| random_forest[identity]    | lucey_refit_linear[refit]                   |         107 |   2.107 |   3.104 | -0.997 |  -1.501 |  -0.469 |            0     |
| random_forest[identity]    | kumar_refit_bounded[refit]                  |         107 |   2.107 |   3.119 | -1.012 |  -1.465 |  -0.55  |            0     |
| random_forest[identity]    | lucey_refit_bounded[refit]                  |         107 |   2.107 |   3.121 | -1.014 |  -1.467 |  -0.55  |            0     |
| random_forest[identity]    | kumar_published_linear_atan2_2pi[published] |         107 |   2.107 |   3.647 | -1.54  |  -2.561 |  -0.635 |            0     |
| random_forest[identity]    | lucey_published_atan2_2pi[published]        |         107 |   2.107 |   3.874 | -1.767 |  -2.981 |  -0.742 |            0     |
| random_forest[identity]    | kumar_published_power_atan2_2pi[published]  |         107 |   2.107 |   4.015 | -1.908 |  -3.195 |  -0.808 |            0     |
| random_forest[identity]    | kumar_published_linear_principal[published] |         107 |   2.107 |   5.481 | -3.373 |  -5.253 |  -1.717 |            0     |
| random_forest[identity]    | lucey_published_principal[published]        |         107 |   2.107 |   6.575 | -4.468 |  -6.93  |  -2.326 |            0     |
| knn[identity]              | kumar_published_power_principal[published]  |         101 |   2     |   2.626 | -0.626 |  -1.118 |  -0.105 |            0.009 |
| knn[identity]              | kumar_refit_linear[refit]                   |         107 |   2.124 |   3.082 | -0.958 |  -1.522 |  -0.398 |            0     |
| knn[identity]              | lucey_refit_linear[refit]                   |         107 |   2.124 |   3.104 | -0.98  |  -1.544 |  -0.419 |            0     |
| knn[identity]              | kumar_refit_bounded[refit]                  |         107 |   2.124 |   3.119 | -0.995 |  -1.51  |  -0.481 |            0     |
| knn[identity]              | lucey_refit_bounded[refit]                  |         107 |   2.124 |   3.121 | -0.997 |  -1.514 |  -0.484 |            0     |
| knn[identity]              | kumar_published_linear_atan2_2pi[published] |         107 |   2.124 |   3.647 | -1.523 |  -2.441 |  -0.713 |            0     |
| knn[identity]              | lucey_published_atan2_2pi[published]        |         107 |   2.124 |   3.874 | -1.75  |  -2.879 |  -0.83  |            0     |
| knn[identity]              | kumar_published_power_atan2_2pi[published]  |         107 |   2.124 |   4.015 | -1.892 |  -3.075 |  -0.886 |            0     |
| knn[identity]              | kumar_published_linear_principal[published] |         107 |   2.124 |   5.481 | -3.357 |  -5.155 |  -1.77  |            0     |
| knn[identity]              | lucey_published_principal[published]        |         107 |   2.124 |   6.575 | -4.451 |  -6.83  |  -2.399 |            0     |