"""Model zoo for v6: 22 regressors spanning linear, kernel, neighbour, tree,
boosting, neural, additive-spline and monotone-constrained families.

Each entry: name -> (pipeline, small hyper-parameter grid, feature family,
weight-parameter name or None).  HistGradientBoosting models are trained
unweighted: weighted binning in scikit-learn 1.9 is ~25x slower.  Grids are deliberately small because only
~100 independent Apollo parents exist; the inner grouped CV chooses among them.
"""
from __future__ import annotations

import numpy as np
from sklearn.cross_decomposition import PLSRegression
from sklearn.decomposition import PCA
from sklearn.ensemble import (ExtraTreesRegressor, GradientBoostingRegressor,
                              HistGradientBoostingRegressor, RandomForestRegressor)
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, Matern, WhiteKernel
from sklearn.kernel_ridge import KernelRidge
from sklearn.linear_model import ARDRegression, BayesianRidge, ElasticNet, HuberRegressor, Ridge
from sklearn.neighbors import KNeighborsRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import SplineTransformer, StandardScaler
from sklearn.svm import SVR

from .features import SHAPE_FEATURES

SW = "model__sample_weight"


def _p(*steps):
    return Pipeline(list(steps))


def monotone_vector(names):
    """+1: FeO non-decreasing; -1: non-increasing.  Physical prior: stronger
    ferrous 1 um absorption and lower albedo mean more Fe2+."""
    plus = {"b1_depth", "b1_area", "D1_line", "lucey_theta", "kumar_theta"}
    minus = {"R750", "mean_refl", "kumar_R750"}
    return [1 if n in plus else (-1 if n in minus else 0) for n in names]


def model_zoo(seed=0, n_features_shape=len(SHAPE_FEATURES)):
    S = ("scale", StandardScaler())
    zoo = {
        # --- linear / latent-variable
        "ridge": (_p(S, ("model", Ridge())), {"model__alpha": [0.1, 1, 10, 100]}, "shape_raw", SW),
        "elastic_net": (_p(S, ("model", ElasticNet(max_iter=50000))),
                        {"model__alpha": [0.003, 0.03, 0.3], "model__l1_ratio": [0.2, 0.8]}, "shape_raw", SW),
        "bayes_ridge": (_p(S, ("model", BayesianRidge())), {}, "shape", SW),
        "ard": (_p(S, ("model", ARDRegression(max_iter=500))), {}, "shape", None),
        "huber": (_p(S, ("model", HuberRegressor(max_iter=2000))),
                  {"model__alpha": [0.01, 1.0], "model__epsilon": [1.35, 2.0]}, "shape", SW),
        "pls": (_p(S, ("model", PLSRegression(scale=False, max_iter=2000))),
                {"model__n_components": [3, 6, 10, 15]}, "lograw", None),
        "pcr": (_p(S, ("pca", PCA(random_state=seed)), ("model", Ridge(alpha=1.0))),
                {"pca__n_components": [5, 10, 20]}, "lograw", SW),
        "spline_gam": (_p(S, ("spl", SplineTransformer(n_knots=4, degree=3)), ("model", Ridge())),
                       {"model__alpha": [1, 10, 100]}, "shape", SW),
        # --- kernel
        "kernel_ridge_rbf": (_p(S, ("model", KernelRidge(kernel="rbf"))),
                             {"model__alpha": [0.01, 0.1, 1], "model__gamma": [0.003, 0.01, 0.03]}, "shape_raw", SW),
        "kernel_ridge_laplace": (_p(S, ("model", KernelRidge(kernel="laplacian"))),
                                 {"model__alpha": [0.01, 0.1, 1], "model__gamma": [0.001, 0.003, 0.01]}, "shape_raw", SW),
        "svr_rbf": (_p(S, ("model", SVR(kernel="rbf"))),
                    {"model__C": [1, 10, 100], "model__epsilon": [0.05, 0.2], "model__gamma": ["scale", 0.003]},
                    "shape_raw", SW),
        "gp_ard": (_p(S, ("model", GaussianProcessRegressor(
            kernel=ConstantKernel(1.0) * Matern(length_scale=np.full(n_features_shape, 3.0),
                                                length_scale_bounds=(0.05, 1e3), nu=2.5)
            + WhiteKernel(0.1, (1e-4, 10)), normalize_y=True, random_state=seed))), {}, "shape", None),
        "knn": (_p(S, ("model", KNeighborsRegressor(weights="distance"))),
                {"model__n_neighbors": [3, 7, 15]}, "shape", None),
        # --- trees / boosting
        "random_forest": (_p(("model", RandomForestRegressor(n_estimators=300, random_state=seed, n_jobs=1))),
                          {"model__max_features": [0.3, 0.7], "model__min_samples_leaf": [1, 4]}, "shape_raw", SW),
        "extra_trees": (_p(("model", ExtraTreesRegressor(n_estimators=300, random_state=seed, n_jobs=1))),
                        {"model__max_features": [0.3, 0.7], "model__min_samples_leaf": [1, 4]}, "shape_raw", SW),
        "gbr_huber": (_p(("model", GradientBoostingRegressor(loss="huber", random_state=seed, subsample=0.8))),
                      {"model__n_estimators": [200, 500], "model__learning_rate": [0.03], "model__max_depth": [2, 3]},
                      "shape_raw", SW),
        "hist_gbm": (_p(("model", HistGradientBoostingRegressor(random_state=seed))),
                     {"model__max_depth": [2, 3], "model__learning_rate": [0.03, 0.08],
                      "model__min_samples_leaf": [10, 20]}, "shape_raw", None),
        "xgboost": None,  # filled below if available
        "lightgbm": None,
        "monotone_hgb": (_p(("model", HistGradientBoostingRegressor(
            random_state=seed, monotonic_cst=monotone_vector(SHAPE_FEATURES)))),
            {"model__max_depth": [2, 3], "model__learning_rate": [0.03, 0.08]}, "shape", None),
        # --- neural
        "mlp": (_p(S, ("model", MLPRegressor(hidden_layer_sizes=(32, 16), max_iter=3000, early_stopping=True,
                                             random_state=seed))),
                {"model__alpha": [1e-3, 1e-1]}, "shape", None),
    }
    try:
        from xgboost import XGBRegressor
        zoo["xgboost"] = (_p(("model", XGBRegressor(n_estimators=400, subsample=0.8, colsample_bytree=0.5,
                                                    random_state=seed, n_jobs=1, verbosity=0))),
                          {"model__max_depth": [2, 4], "model__learning_rate": [0.03, 0.1]}, "shape_raw", SW)
    except ImportError:
        zoo.pop("xgboost")
    try:
        from lightgbm import LGBMRegressor
        zoo["lightgbm"] = (_p(("model", LGBMRegressor(n_estimators=400, subsample=0.8, subsample_freq=1,
                                                      colsample_bytree=0.5, random_state=seed, n_jobs=1,
                                                      verbose=-1))),
                           {"model__num_leaves": [4, 15], "model__learning_rate": [0.03, 0.1],
                            "model__min_child_samples": [10]}, "shape_raw", SW)
    except ImportError:
        zoo.pop("lightgbm")
    return {k: v for k, v in zoo.items() if v is not None}


# Committee fixed a priori (before any v6 result was seen): diverse strong families
# from v3-v5.  Averaging bounded members in wt.% stays inside the bounds.
COMMITTEE = ["extra_trees", "hist_gbm", "svr_rbf", "kernel_ridge_rbf", "gp_ard"]
