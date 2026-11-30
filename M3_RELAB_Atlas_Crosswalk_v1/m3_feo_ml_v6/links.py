"""Target links that make every prediction physically admissible by construction.

For a target y with admissible interval (0, U):

* ``identity``  z = y                        (unbounded reference; Lucey-like)
* ``logit``     z = log(y/(U - y)),  y_hat = U / (1 + exp(-z_hat))   in (0, U)
* ``log``       z = log(y),          y_hat = exp(z_hat)               in (0, inf)

For FeO the physical cap is U = 100 wt.% (mass fraction f = y/100 in (0,1));
a "lunar-plausible" variant uses U = 50 wt.% (above every common lunar silicate
and roughly ilmenite FeTiO3, 47 wt.% FeO).  For Is/FeO (FMR intensity
normalised by FeO, arbitrary units, observed 1-110) U = 150 is used.
No post-hoc clipping is ever applied.
"""
from __future__ import annotations

import numpy as np
from sklearn.base import BaseEstimator, RegressorMixin, clone


def forward(y, link, cap):
    y = np.asarray(y, float)
    if link == "identity":
        return y
    if link == "log":
        return np.log(y)
    if link == "logit":
        f = np.clip(y / cap, 1e-6, 1 - 1e-6)
        return np.log(f / (1 - f))
    raise KeyError(link)


def inverse(z, link, cap):
    z = np.asarray(z, float).ravel()
    if link == "identity":
        return z
    if link == "log":
        return np.exp(np.clip(z, -30, 30))
    if link == "logit":
        return cap / (1.0 + np.exp(-np.clip(z, -40, 40)))
    raise KeyError(link)


class LinkedRegressor(BaseEstimator, RegressorMixin):
    """Fit ``estimator`` on z = link(y); predict y_hat = link^{-1}(z_hat)."""

    def __init__(self, estimator=None, link="logit", cap=100.0, weight_param=None):
        self.estimator = estimator
        self.link = link
        self.cap = cap
        self.weight_param = weight_param  # e.g. "model__sample_weight" or None

    def fit(self, X, y, sample_weight=None):
        self.estimator_ = clone(self.estimator)
        kw = {}
        if sample_weight is not None and self.weight_param:
            kw[self.weight_param] = sample_weight
        self.estimator_.fit(X, forward(y, self.link, self.cap), **kw)
        return self

    def predict(self, X):
        return inverse(self.estimator_.predict(X), self.link, self.cap)
