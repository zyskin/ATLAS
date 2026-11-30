# feo_cap50: repeat-averaged parent-level metrics (feo_wt_percent_mean)

| method                           | link      |   n_parents |   parent_mae |   parent_mae_sd |   mae_ci95_lo_rep0 |   mae_ci95_hi_rep0 |   parent_rmse |   parent_r2 |   spectrum_pred_min |   spectrum_pred_max |   parents_outside_0_30 |   coverage |
|:---------------------------------|:----------|------------:|-------------:|----------------:|-------------------:|-------------------:|--------------:|------------:|--------------------:|--------------------:|-----------------------:|-----------:|
| svr_rbf                          | logit     |         107 |        1.99  |           0.125 |              1.496 |              2.31  |         2.972 |       0.762 |               0.204 |              30.064 |                      0 |      1     |
| committee_mean                   | logit     |         107 |        2.038 |           0.055 |              1.61  |              2.392 |         3.032 |       0.753 |               0.4   |              21.545 |                      0 |      1     |
| random_forest                    | logit     |         107 |        2.07  |           0.096 |              1.597 |              2.424 |         3.151 |       0.732 |               0.404 |              20.922 |                      0 |      1     |
| knn                              | logit     |         107 |        2.089 |           0.09  |              1.611 |              2.597 |         3.446 |       0.68  |               0.23  |              21.59  |                      0 |      1     |
| lightgbm                         | logit     |         107 |        2.116 |           0.185 |              1.628 |              2.461 |         3.197 |       0.724 |               0.192 |              22.301 |                      0 |      1     |
| kernel_ridge_rbf                 | logit     |         107 |        2.133 |           0.111 |              1.632 |              2.526 |         3.301 |       0.707 |               0.276 |              33.564 |                      0 |      1     |
| xgboost                          | logit     |         107 |        2.165 |           0.162 |              1.614 |              2.431 |         3.246 |       0.716 |               0.271 |              22.853 |                      0 |      1     |
| extra_trees                      | logit     |         107 |        2.17  |           0.106 |              1.689 |              2.532 |         3.245 |       0.716 |               0.424 |              20.888 |                      0 |      1     |
| gbr_huber                        | logit     |         107 |        2.174 |           0.151 |              1.621 |              2.537 |         3.381 |       0.692 |               0.327 |              21.994 |                      0 |      1     |
| kernel_ridge_laplace             | logit     |         107 |        2.206 |           0.132 |              1.725 |              2.612 |         3.27  |       0.712 |               0.371 |              23.19  |                      0 |      1     |
| hist_gbm                         | logit     |         107 |        2.26  |           0.096 |              1.772 |              2.691 |         3.377 |       0.693 |               0.24  |              22.437 |                      0 |      1     |
| spline_gam                       | logit     |         107 |        2.336 |           0.155 |              1.771 |              2.782 |         3.628 |       0.645 |               0.601 |              25.983 |                      0 |      1     |
| gp_ard                           | logit     |         107 |        2.366 |           0.105 |              1.907 |              2.923 |         3.872 |       0.593 |               0.361 |              24.966 |                      0 |      1     |
| monotone_hgb                     | logit     |         107 |        2.442 |           0.158 |              1.852 |              2.773 |         3.587 |       0.653 |               0.429 |              22.931 |                      0 |      1     |
| mlp                              | logit     |         107 |        2.607 |           0.16  |              1.961 |              2.977 |         3.882 |       0.594 |               0.293 |              42.309 |                      0 |      1     |
| kumar_published_power_principal  | published |         101 |        2.626 |           0     |              2.191 |              3.071 |         3.486 |       0.664 |               0.305 |              18.277 |                      0 |      0.881 |
| huber                            | logit     |         107 |        2.791 |           0.133 |              2.19  |              3.668 |         4.572 |       0.437 |               0.216 |              49.923 |                      1 |      1     |
| elastic_net                      | logit     |         107 |        2.868 |           0.08  |              2.23  |              3.64  |         4.807 |       0.379 |               0.397 |              44.279 |                      1 |      1     |
| ridge                            | logit     |         107 |        2.945 |           0.047 |              2.297 |              3.821 |         5.001 |       0.328 |               0.504 |              46.636 |                      1 |      1     |
| pcr                              | logit     |         107 |        2.963 |           0.136 |              2.451 |              3.915 |         4.306 |       0.495 |               1.202 |              44.642 |                      1 |      1     |
| bayes_ridge                      | logit     |         107 |        3.09  |           0.049 |              2.516 |              3.732 |         4.453 |       0.467 |               0.838 |              31.495 |                      1 |      1     |
| pls                              | logit     |         107 |        3.112 |           0.178 |              2.471 |              3.629 |         4.349 |       0.489 |               0.275 |              44.438 |                      1 |      1     |
| kumar_refit_linear               | refit     |         107 |        3.123 |           0.056 |              2.54  |              3.655 |         4.364 |       0.488 |             -29.156 |              18.701 |                      0 |      1     |
| kumar_refit_bounded              | refit     |         107 |        3.137 |           0.031 |              2.626 |              3.639 |         4.131 |       0.542 |               0.049 |              21.173 |                      0 |      1     |
| lucey_refit_bounded              | refit     |         107 |        3.14  |           0.032 |              2.63  |              3.642 |         4.14  |       0.54  |               0.036 |              21.185 |                      0 |      1     |
| ard                              | logit     |         107 |        3.142 |           0.076 |              2.481 |              3.924 |         4.897 |       0.356 |               0.575 |              49.951 |                      1 |      1     |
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
| svr_rbf[logit]          | kumar_published_power_principal[published]  |         101 |   1.766 |   2.626 | -0.86  |  -1.216 |  -0.505 |            0     |
| svr_rbf[logit]          | kumar_refit_linear[refit]                   |         107 |   1.821 |   3.117 | -1.296 |  -1.758 |  -0.858 |            0     |
| svr_rbf[logit]          | kumar_refit_bounded[refit]                  |         107 |   1.821 |   3.128 | -1.307 |  -1.709 |  -0.943 |            0     |
| svr_rbf[logit]          | lucey_refit_bounded[refit]                  |         107 |   1.821 |   3.13  | -1.309 |  -1.714 |  -0.942 |            0     |
| svr_rbf[logit]          | lucey_refit_linear[refit]                   |         107 |   1.821 |   3.197 | -1.375 |  -1.836 |  -0.936 |            0     |
| svr_rbf[logit]          | kumar_published_linear_atan2_2pi[published] |         107 |   1.821 |   3.647 | -1.826 |  -2.774 |  -1.007 |            0     |
| svr_rbf[logit]          | lucey_published_atan2_2pi[published]        |         107 |   1.821 |   3.874 | -2.053 |  -3.23  |  -1.104 |            0     |
| svr_rbf[logit]          | kumar_published_power_atan2_2pi[published]  |         107 |   1.821 |   4.015 | -2.194 |  -3.435 |  -1.161 |            0     |
| svr_rbf[logit]          | kumar_published_linear_principal[published] |         107 |   1.821 |   5.481 | -3.659 |  -5.498 |  -2.08  |            0     |
| svr_rbf[logit]          | lucey_published_principal[published]        |         107 |   1.821 |   6.575 | -4.754 |  -7.207 |  -2.676 |            0     |
| committee_mean[logit]   | kumar_published_power_principal[published]  |         101 |   1.876 |   2.626 | -0.75  |  -1.123 |  -0.374 |            0     |
| committee_mean[logit]   | kumar_refit_linear[refit]                   |         107 |   2.005 |   3.117 | -1.112 |  -1.544 |  -0.683 |            0     |
| committee_mean[logit]   | kumar_refit_bounded[refit]                  |         107 |   2.005 |   3.128 | -1.122 |  -1.507 |  -0.762 |            0     |
| committee_mean[logit]   | lucey_refit_bounded[refit]                  |         107 |   2.005 |   3.13  | -1.125 |  -1.512 |  -0.762 |            0     |
| committee_mean[logit]   | lucey_refit_linear[refit]                   |         107 |   2.005 |   3.197 | -1.191 |  -1.632 |  -0.762 |            0     |
| committee_mean[logit]   | kumar_published_linear_atan2_2pi[published] |         107 |   2.005 |   3.647 | -1.642 |  -2.566 |  -0.849 |            0     |
| committee_mean[logit]   | lucey_published_atan2_2pi[published]        |         107 |   2.005 |   3.874 | -1.869 |  -3.025 |  -0.946 |            0     |
| committee_mean[logit]   | kumar_published_power_atan2_2pi[published]  |         107 |   2.005 |   4.015 | -2.01  |  -3.222 |  -1.01  |            0     |
| committee_mean[logit]   | kumar_published_linear_principal[published] |         107 |   2.005 |   5.481 | -3.475 |  -5.292 |  -1.911 |            0     |
| committee_mean[logit]   | lucey_published_principal[published]        |         107 |   2.005 |   6.575 | -4.57  |  -6.998 |  -2.493 |            0     |
| random_forest[logit]    | kumar_published_power_principal[published]  |         101 |   1.883 |   2.626 | -0.743 |  -1.083 |  -0.399 |            0     |
| random_forest[logit]    | kumar_refit_linear[refit]                   |         107 |   2.03  |   3.117 | -1.087 |  -1.472 |  -0.715 |            0     |
| random_forest[logit]    | kumar_refit_bounded[refit]                  |         107 |   2.03  |   3.128 | -1.098 |  -1.449 |  -0.766 |            0     |
| random_forest[logit]    | lucey_refit_bounded[refit]                  |         107 |   2.03  |   3.13  | -1.1   |  -1.454 |  -0.769 |            0     |
| random_forest[logit]    | lucey_refit_linear[refit]                   |         107 |   2.03  |   3.197 | -1.166 |  -1.561 |  -0.789 |            0     |
| random_forest[logit]    | kumar_published_linear_atan2_2pi[published] |         107 |   2.03  |   3.647 | -1.617 |  -2.496 |  -0.865 |            0     |
| random_forest[logit]    | lucey_published_atan2_2pi[published]        |         107 |   2.03  |   3.874 | -1.844 |  -2.989 |  -0.948 |            0     |
| random_forest[logit]    | kumar_published_power_atan2_2pi[published]  |         107 |   2.03  |   4.015 | -1.985 |  -3.144 |  -1.034 |            0     |
| random_forest[logit]    | kumar_published_linear_principal[published] |         107 |   2.03  |   5.481 | -3.45  |  -5.249 |  -1.915 |            0     |
| random_forest[logit]    | lucey_published_principal[published]        |         107 |   2.03  |   6.575 | -4.545 |  -6.945 |  -2.502 |            0     |
| knn[logit]              | kumar_published_power_principal[published]  |         101 |   1.88  |   2.626 | -0.746 |  -1.211 |  -0.26  |            0.001 |
| knn[logit]              | kumar_refit_linear[refit]                   |         107 |   2.064 |   3.117 | -1.053 |  -1.565 |  -0.524 |            0     |
| knn[logit]              | kumar_refit_bounded[refit]                  |         107 |   2.064 |   3.128 | -1.063 |  -1.527 |  -0.581 |            0     |
| knn[logit]              | lucey_refit_bounded[refit]                  |         107 |   2.064 |   3.13  | -1.066 |  -1.53  |  -0.581 |            0     |
| knn[logit]              | lucey_refit_linear[refit]                   |         107 |   2.064 |   3.197 | -1.132 |  -1.651 |  -0.602 |            0     |
| knn[logit]              | kumar_published_linear_atan2_2pi[published] |         107 |   2.064 |   3.647 | -1.583 |  -2.439 |  -0.842 |            0     |
| knn[logit]              | lucey_published_atan2_2pi[published]        |         107 |   2.064 |   3.874 | -1.809 |  -2.858 |  -0.937 |            0     |
| knn[logit]              | kumar_published_power_atan2_2pi[published]  |         107 |   2.064 |   4.015 | -1.951 |  -3.059 |  -1.004 |            0     |
| knn[logit]              | kumar_published_linear_principal[published] |         107 |   2.064 |   5.481 | -3.416 |  -5.177 |  -1.91  |            0     |
| knn[logit]              | lucey_published_principal[published]        |         107 |   2.064 |   6.575 | -4.51  |  -6.865 |  -2.52  |            0     |
| lightgbm[logit]         | kumar_published_power_principal[published]  |         101 |   1.889 |   2.626 | -0.737 |  -1.127 |  -0.353 |            0     |
| lightgbm[logit]         | kumar_refit_linear[refit]                   |         107 |   2.07  |   3.117 | -1.047 |  -1.478 |  -0.634 |            0     |
| lightgbm[logit]         | kumar_refit_bounded[refit]                  |         107 |   2.07  |   3.128 | -1.057 |  -1.441 |  -0.683 |            0     |
| lightgbm[logit]         | lucey_refit_bounded[refit]                  |         107 |   2.07  |   3.13  | -1.06  |  -1.444 |  -0.686 |            0     |
| lightgbm[logit]         | lucey_refit_linear[refit]                   |         107 |   2.07  |   3.197 | -1.126 |  -1.561 |  -0.699 |            0     |
| lightgbm[logit]         | kumar_published_linear_atan2_2pi[published] |         107 |   2.07  |   3.647 | -1.577 |  -2.48  |  -0.793 |            0     |
| lightgbm[logit]         | lucey_published_atan2_2pi[published]        |         107 |   2.07  |   3.874 | -1.803 |  -2.908 |  -0.898 |            0     |
| lightgbm[logit]         | kumar_published_power_atan2_2pi[published]  |         107 |   2.07  |   4.015 | -1.945 |  -3.117 |  -0.964 |            0     |
| lightgbm[logit]         | kumar_published_linear_principal[published] |         107 |   2.07  |   5.481 | -3.41  |  -5.192 |  -1.868 |            0     |
| lightgbm[logit]         | lucey_published_principal[published]        |         107 |   2.07  |   6.575 | -4.504 |  -6.89  |  -2.472 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_power_principal[published]  |         101 |   2.047 |   2.626 | -0.58  |  -1.012 |  -0.14  |            0.008 |
| kernel_ridge_rbf[logit] | kumar_refit_linear[refit]                   |         107 |   2.069 |   3.117 | -1.048 |  -1.6   |  -0.528 |            0     |
| kernel_ridge_rbf[logit] | kumar_refit_bounded[refit]                  |         107 |   2.069 |   3.128 | -1.059 |  -1.517 |  -0.634 |            0     |
| kernel_ridge_rbf[logit] | lucey_refit_bounded[refit]                  |         107 |   2.069 |   3.13  | -1.062 |  -1.524 |  -0.637 |            0     |
| kernel_ridge_rbf[logit] | lucey_refit_linear[refit]                   |         107 |   2.069 |   3.197 | -1.128 |  -1.681 |  -0.608 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_linear_atan2_2pi[published] |         107 |   2.069 |   3.647 | -1.578 |  -2.573 |  -0.732 |            0     |
| kernel_ridge_rbf[logit] | lucey_published_atan2_2pi[published]        |         107 |   2.069 |   3.874 | -1.805 |  -2.982 |  -0.835 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_power_atan2_2pi[published]  |         107 |   2.069 |   4.015 | -1.947 |  -3.201 |  -0.882 |            0     |
| kernel_ridge_rbf[logit] | kumar_published_linear_principal[published] |         107 |   2.069 |   5.481 | -3.412 |  -5.279 |  -1.79  |            0     |
| kernel_ridge_rbf[logit] | lucey_published_principal[published]        |         107 |   2.069 |   6.575 | -4.506 |  -6.995 |  -2.402 |            0     |
| xgboost[logit]          | kumar_published_power_principal[published]  |         101 |   1.955 |   2.626 | -0.672 |  -1.034 |  -0.312 |            0     |
| xgboost[logit]          | kumar_refit_linear[refit]                   |         107 |   2.107 |   3.117 | -1.01  |  -1.423 |  -0.615 |            0     |
| xgboost[logit]          | kumar_refit_bounded[refit]                  |         107 |   2.107 |   3.128 | -1.02  |  -1.393 |  -0.667 |            0     |
| xgboost[logit]          | lucey_refit_bounded[refit]                  |         107 |   2.107 |   3.13  | -1.023 |  -1.395 |  -0.668 |            0     |
| xgboost[logit]          | lucey_refit_linear[refit]                   |         107 |   2.107 |   3.197 | -1.089 |  -1.513 |  -0.686 |            0     |
| xgboost[logit]          | kumar_published_linear_atan2_2pi[published] |         107 |   2.107 |   3.647 | -1.54  |  -2.437 |  -0.776 |            0     |
| xgboost[logit]          | lucey_published_atan2_2pi[published]        |         107 |   2.107 |   3.874 | -1.766 |  -2.895 |  -0.862 |            0     |
| xgboost[logit]          | kumar_published_power_atan2_2pi[published]  |         107 |   2.107 |   4.015 | -1.908 |  -3.085 |  -0.936 |            0     |
| xgboost[logit]          | kumar_published_linear_principal[published] |         107 |   2.107 |   5.481 | -3.373 |  -5.151 |  -1.845 |            0     |
| xgboost[logit]          | lucey_published_principal[published]        |         107 |   2.107 |   6.575 | -4.467 |  -6.849 |  -2.439 |            0     |
| extra_trees[logit]      | kumar_published_power_principal[published]  |         101 |   2.015 |   2.626 | -0.611 |  -1.009 |  -0.206 |            0.002 |
| extra_trees[logit]      | kumar_refit_linear[refit]                   |         107 |   2.154 |   3.117 | -0.963 |  -1.375 |  -0.548 |            0     |
| extra_trees[logit]      | kumar_refit_bounded[refit]                  |         107 |   2.154 |   3.128 | -0.973 |  -1.349 |  -0.609 |            0     |
| extra_trees[logit]      | lucey_refit_bounded[refit]                  |         107 |   2.154 |   3.13  | -0.976 |  -1.351 |  -0.611 |            0     |
| extra_trees[logit]      | lucey_refit_linear[refit]                   |         107 |   2.154 |   3.197 | -1.042 |  -1.456 |  -0.617 |            0     |
| extra_trees[logit]      | kumar_published_linear_atan2_2pi[published] |         107 |   2.154 |   3.647 | -1.493 |  -2.399 |  -0.698 |            0     |
| extra_trees[logit]      | lucey_published_atan2_2pi[published]        |         107 |   2.154 |   3.874 | -1.719 |  -2.853 |  -0.766 |            0     |
| extra_trees[logit]      | kumar_published_power_atan2_2pi[published]  |         107 |   2.154 |   4.015 | -1.861 |  -3.056 |  -0.871 |            0     |
| extra_trees[logit]      | kumar_published_linear_principal[published] |         107 |   2.154 |   5.481 | -3.326 |  -5.158 |  -1.764 |            0     |
| extra_trees[logit]      | lucey_published_principal[published]        |         107 |   2.154 |   6.575 | -4.42  |  -6.847 |  -2.367 |            0     |