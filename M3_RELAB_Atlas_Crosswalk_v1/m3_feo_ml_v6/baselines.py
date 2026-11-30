"""Lucey and Kumar baselines: fixed published formulas and grouped-OOF recalibrations.

Fixed formulas (no fitting; stored in the v2 ground truth and re-derivable):
  Lucey:  theta = -atan((R950/R750 - 1.19)/(R750 - 0.08)),  FeO = 17.427 theta - 7.565
  Kumar:  3-band means, origin (0.08, 1.18),  FeO = 12.92 H - 2.107  or  10.59 H^1.209
Both principal and quadrant-aware (atan2 mod 2 pi) branches are scored.

Recalibrated variants are refitted on the training parents of each outer fold only:
  *_refit_linear : origin (x0, y0) and (a, b) in FeO = a theta + b
  *_refit_bounded: same angle, FeO = U sigmoid(a theta + b), bounded in (0, U)
For Is/FeO (no published Is/FeO formula exists) the optical-maturity radius
  OMAT = sqrt((R750 - x0)^2 + (R950/R750 - y0)^2)
(Lucey et al. 2000; origin (0.08, 1.19), Kumar origin (0.08, 1.18)) is mapped to
Is/FeO by a grouped-OOF fit  log(Is/FeO) = a + b OMAT  (positive by construction),
and a variant that also refits the origin.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import least_squares

from .common import parent_weights
from .links import forward, inverse

FIXED_FEO_COLUMNS = {
    "lucey_published_principal": "lucey_standard_feo_principal",
    "lucey_published_atan2_2pi": "lucey_standard_feo_atan2_2pi",
    "kumar_published_linear_principal": "kumar_feo_linear_principal",
    "kumar_published_power_principal": "kumar_feo_power_principal",
    "kumar_published_linear_atan2_2pi": "kumar_feo_linear_atan2_2pi",
    "kumar_published_power_atan2_2pi": "kumar_feo_power_atan2_2pi",
}


def _angle(x, y, x0, y0):
    return np.arctan2(-(y - y0), x - x0)


def _radius(x, y, x0, y0):
    return np.hypot(x - x0, y - y0)


class PlaneModel:
    """Two-variable Lucey/Kumar-plane calibration fitted by weighted least squares.

    kind: 'angle_linear' | 'angle_logit' | 'omat_log' ; refit_origin: bool.
    """

    def __init__(self, kind, origin=(0.08, 1.19), refit_origin=True, cap=100.0):
        self.kind, self.origin, self.refit_origin, self.cap = kind, origin, refit_origin, cap

    def _feat(self, x, y, x0, y0):
        return _radius(x, y, x0, y0) if self.kind == "omat_log" else _angle(x, y, x0, y0)

    def _link(self):
        return {"angle_linear": "identity", "angle_logit": "logit", "omat_log": "log"}[self.kind]

    def fit(self, x, y, t, groups):
        w = np.sqrt(parent_weights(groups))
        z = forward(t, self._link(), self.cap)
        x0, y0 = self.origin

        def resid(p):
            if self.refit_origin:
                a, b, ox, oy = p
            else:
                a, b = p; ox, oy = x0, y0
            return w * (a * self._feat(x, y, ox, oy) + b - z)

        f0 = self._feat(x, y, x0, y0)
        A = np.column_stack([f0, np.ones_like(f0)])
        ab = np.linalg.lstsq(A * w[:, None], z * w, rcond=None)[0]
        p0 = list(ab) + ([x0, y0] if self.refit_origin else [])
        if self.refit_origin:
            lb = [-np.inf, -np.inf, -0.5, 0.5]; ub = [np.inf, np.inf, 0.5, 2.0]
            r = least_squares(resid, p0, bounds=(lb, ub), loss="soft_l1", f_scale=1.0)
        else:
            r = least_squares(resid, p0, loss="soft_l1", f_scale=1.0)
        self.params_ = r.x
        return self

    def predict(self, x, y):
        if self.refit_origin:
            a, b, ox, oy = self.params_
        else:
            (a, b), (ox, oy) = self.params_, self.origin
        return inverse(a * self._feat(x, y, ox, oy) + b, self._link(), self.cap)


def plane_specs(target_kind, cap):
    """Recalibrated baselines appropriate to the target."""
    if target_kind == "feo":
        return {
            "lucey_refit_linear": ("lucey", PlaneModel("angle_linear", (0.08, 1.19), True, cap)),
            "lucey_refit_bounded": ("lucey", PlaneModel("angle_logit", (0.08, 1.19), True, cap)),
            "kumar_refit_linear": ("kumar", PlaneModel("angle_linear", (0.08, 1.18), True, cap)),
            "kumar_refit_bounded": ("kumar", PlaneModel("angle_logit", (0.08, 1.18), True, cap)),
        }
    return {
        "lucey_omat_fixed_origin": ("lucey", PlaneModel("omat_log", (0.08, 1.19), False, cap)),
        "lucey_omat_refit_origin": ("lucey", PlaneModel("omat_log", (0.08, 1.19), True, cap)),
        "kumar_omat_fixed_origin": ("kumar", PlaneModel("omat_log", (0.08, 1.18), False, cap)),
        "kumar_omat_refit_origin": ("kumar", PlaneModel("omat_log", (0.08, 1.18), True, cap)),
    }
