"""Broad spectral-curve descriptors ("band-shape features") for M3-basis spectra.

Every descriptor is a deterministic function of one reflectance spectrum on the
M3 band centres ``WL_NM``; no target information enters, so the features can be
computed once, outside cross-validation.  Only bands b02..b73 (501-2497 nm) are
required, so RELAB spectra lacking the first or last M3 band remain usable.

Notation (lambda in micrometres, R = reflectance):

* Upper convex hull continuum ``C(lambda)`` over 0.70-2.50 um; continuum-removed
  spectrum ``CR = R / C``.
* Band I (ferrous 1 um band; pyroxene, olivine, glass) searched in 0.80-1.30 um,
  Band II (pyroxene / spinel 2 um band) searched in 1.65-2.45 um.
* centre: wavelength of the CR minimum refined by a 5-point quadratic fit;
  depth = 1 - CR_min; width = full width at half depth (FWHM) of the CR trough;
  area = integral of (1 - CR) over the band window; asymmetry = (right area -
  left area)/area about the centre; BAR = area_II / area_I (band-area ratio).
* Linear growth fit: ordinary least squares R = a + b*lambda over 0.75-2.50 um;
  ``lin_slope`` = b (per um), ``lin_intercept`` = a, ``lin_rms`` = RMS residual.
* ``mean_refl``: trapezoid mean reflectance over 0.75-2.50 um.
* Legacy straight-line measures used by lucey_feature_analysis_v1/mineral_rules.json:
  ``D1_line`` and ``D2_line`` (continua 0.75-1.50 and 1.50-2.50 um, searched in
  0.85-1.25 and 1.80-2.30 um), ``S_line`` = (R1500 - R750)/0.75 um.
* Lucey/Kumar plane quantities: x = R750, y = R950/R750, angle and OMAT radius.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

import os

from .common import BAND_COLUMNS, WL_NM

LAM = WL_NM / 1000.0  # micrometres

# First usable M3 band.  M3 Level-2 global-mode bands 1-2 (461, 501 nm) are
# commonly excluded (the project's Stage-1 extraction keeps source bands 3-85),
# so ``M3V6_FIRST_BAND=3`` builds every feature and raw-band input from
# b03..b74 only ("M3-compatible" models).  Default 1 = all 74 bands.
FIRST_BAND = int(os.environ.get("M3V6_FIRST_BAND", "1"))
MODEL_BANDS = BAND_COLUMNS[FIRST_BAND - 1:]
_EPS = 1e-9


def _idx(lo, hi):
    return np.where((WL_NM >= lo) & (WL_NM <= hi))[0]


def _nearest(nm):
    return int(np.argmin(np.abs(WL_NM - nm)))


I_HULL = _idx(695, 2500)
I_B1 = _idx(795, 1305)
I_B2 = _idx(1640, 2460)
I_B1_AREA = _idx(695, 1560)
I_B2_AREA = _idx(1540, 2500)
I_LIN = _idx(745, 2500)
I_UV = _idx(495 if FIRST_BAND <= 2 else 535, 755)
B750, B950, B1000, B1250, B1500, B2000 = (_nearest(v) for v in (750, 950, 1000, 1250, 1500, 2000))
B1150, B1350 = _nearest(1150), _nearest(1350)


def upper_hull(x, y):
    """Indices of the upper convex hull (monotone chain) of points (x, y)."""
    hull = []
    for i in range(len(x)):
        while len(hull) >= 2:
            i1, i2 = hull[-2], hull[-1]
            cross = (x[i2] - x[i1]) * (y[i] - y[i1]) - (y[i2] - y[i1]) * (x[i] - x[i1])
            if cross >= 0:  # i2 lies on or below the chord -> drop it
                hull.pop()
            else:
                break
        hull.append(i)
    return hull


def _band(cr, lam, idx_search, idx_area):
    """Centre, depth, FWHM width, area and asymmetry of one CR absorption."""
    c = cr[idx_search]
    j = int(np.nanargmin(c))
    k = idx_search[j]
    centre, cmin = lam[k], cr[k]
    if 2 <= j <= len(idx_search) - 3:
        xs = lam[k - 2:k + 3]; ys = cr[k - 2:k + 3]
        a, b, c0 = np.polyfit(xs - lam[k], ys, 2)
        if a > 0:
            xv = -b / (2 * a)
            if abs(xv) <= (xs[-1] - xs[0]) / 2:
                centre = lam[k] + xv
                cmin = c0 - b * b / (4 * a)
    depth = 1.0 - cmin
    # FWHM on the CR curve inside the area window
    half = 1.0 - depth / 2.0
    lo_i, hi_i = idx_area[0], idx_area[-1]
    left = lam[lo_i]
    for i in range(k, lo_i, -1):
        if cr[i - 1] >= half:
            t = (half - cr[i]) / (cr[i - 1] - cr[i] + _EPS)
            left = lam[i] + t * (lam[i - 1] - lam[i]); break
    right = lam[hi_i]
    for i in range(k, hi_i):
        if cr[i + 1] >= half:
            t = (half - cr[i]) / (cr[i + 1] - cr[i] + _EPS)
            right = lam[i] + t * (lam[i + 1] - lam[i]); break
    width = right - left if depth > 0 else 0.0
    xa, ya = lam[idx_area], 1.0 - cr[idx_area]
    area = float(np.trapezoid(ya, xa))
    lm = xa <= centre
    a_left = float(np.trapezoid(ya[lm], xa[lm])) if lm.sum() > 1 else 0.0
    a_right = area - a_left
    asym = (a_right - a_left) / area if area > 1e-6 else 0.0
    return centre, depth, width, area, asym


def _line_depth(y, lam, left_nm, right_nm, s_lo, s_hi):
    a, b = _nearest(left_nm), _nearest(right_nm)
    cont = y[a] + (y[b] - y[a]) * (lam - lam[a]) / (lam[b] - lam[a])
    idx = _idx(s_lo, s_hi)
    r = y[idx] / np.where(cont[idx] > 0, cont[idx], np.nan)
    j = int(np.nanargmin(r))
    return 1.0 - r[j], WL_NM[idx][j]


def spectrum_features(y: np.ndarray) -> dict:
    y = np.asarray(y, float)
    out: dict[str, float] = {}
    lo = max(1, FIRST_BAND - 1)
    if not np.all(np.isfinite(y[lo:73])) or np.any(y[lo:73] <= 0):
        return out
    lam = LAM
    # convex-hull continuum on 0.70-2.50 um
    hi = upper_hull(lam[I_HULL], y[I_HULL])
    hx, hy = lam[I_HULL][hi], y[I_HULL][hi]
    cont = np.interp(lam, hx, hy)
    cr = np.full_like(y, np.nan)
    cr[I_HULL] = y[I_HULL] / cont[I_HULL]
    for name, s, a in (("b1", I_B1, I_B1_AREA), ("b2", I_B2, I_B2_AREA)):
        c, d, w, ar, asy = _band(cr, lam, s, a)
        out[f"{name}_centre_um"] = c; out[f"{name}_depth"] = d
        out[f"{name}_width_um"] = w; out[f"{name}_area"] = ar; out[f"{name}_asym"] = asy
    out["bar"] = out["b2_area"] / max(out["b1_area"], 1e-4)
    # local 1.25 um (plagioclase) inflection relative to 1.15-1.35 chord on CR
    chord = cr[B1150] + (cr[B1350] - cr[B1150]) * (lam[B1250] - lam[B1150]) / (lam[B1350] - lam[B1150])
    out["d1250_local"] = 1.0 - cr[B1250] / chord
    # linear growth fit
    xl, yl = lam[I_LIN], y[I_LIN]
    b, a = np.polyfit(xl, yl, 1)
    out["lin_slope"] = b; out["lin_intercept"] = a
    out["lin_rms"] = float(np.sqrt(np.mean((yl - (a + b * xl)) ** 2)))
    out["lin_rms_rel"] = out["lin_rms"] / max(yl.mean(), _EPS)
    out["mean_refl"] = float(np.trapezoid(yl, xl) / (xl[-1] - xl[0]))
    # UV-VIS log slope (maturity / Ti sensitive)
    xu, yu = lam[I_UV], np.log(y[I_UV])
    out["uv_logslope"] = float(np.polyfit(xu, yu, 1)[0])
    out["nir_logslope"] = float(np.polyfit(xl, np.log(yl), 1)[0])
    # legacy straight-line features (mineral_rules.json conventions)
    out["D1_line"], out["D1_line_min_nm"] = _line_depth(y, lam, 750, 1500, 850, 1250)
    out["D2_line"], out["D2_line_min_nm"] = _line_depth(y, lam, 1500, 2500, 1800, 2300)
    out["S_line"] = (y[B1500] - y[B750]) / (lam[B1500] - lam[B750])
    # Lucey / Kumar plane (single bands b09, b19; Kumar 3-band means)
    r750, r950 = y[B750], y[B950]
    out["R750"] = r750; out["R950_R750"] = r950 / r750
    out["R1500"] = y[B1500]; out["R2000_R1500"] = y[B2000] / y[B1500]
    out["R1000_R750"] = y[B1000] / r750
    out["lucey_theta"] = math.atan2(-(r950 / r750 - 1.19), r750 - 0.08)  # == -atan(dy/dx) for x>x0
    out["lucey_omat"] = math.hypot(r750 - 0.08, r950 / r750 - 1.19)
    k750 = y[B750 - 1:B750 + 2].mean(); k950 = y[B950 - 1:B950 + 2].mean()
    out["kumar_R750"] = k750; out["kumar_ratio"] = k950 / k750
    out["kumar_theta"] = math.atan2(-(k950 / k750 - 1.18), k750 - 0.08)
    out["kumar_omat"] = math.hypot(k750 - 0.08, k950 / k750 - 1.18)
    return out


def feature_table(X: np.ndarray, index=None) -> pd.DataFrame:
    rows = [spectrum_features(r) for r in np.asarray(X, float)]
    return pd.DataFrame(rows, index=index)


SHAPE_FEATURES = [
    "b1_centre_um", "b1_depth", "b1_width_um", "b1_area", "b1_asym",
    "b2_centre_um", "b2_depth", "b2_width_um", "b2_area", "b2_asym", "bar", "d1250_local",
    "lin_slope", "lin_intercept", "lin_rms", "lin_rms_rel", "mean_refl",
    "uv_logslope", "nir_logslope", "D1_line", "D2_line", "S_line",
    "R750", "R950_R750", "R1500", "R2000_R1500", "R1000_R750",
    "lucey_theta", "lucey_omat", "kumar_theta", "kumar_omat",
]


def design_matrix(df: pd.DataFrame, family: str) -> tuple[np.ndarray, list[str]]:
    """Model inputs.  ``df`` must contain BAND_COLUMNS and (for shape) SHAPE_FEATURES."""
    if family == "raw":
        return df[MODEL_BANDS].to_numpy(float), list(MODEL_BANDS)
    if family == "lograw":
        return np.log(np.clip(df[MODEL_BANDS].to_numpy(float), 1e-4, None)), [f"log_{c}" for c in MODEL_BANDS]
    if family == "shape":
        return df[SHAPE_FEATURES].to_numpy(float), list(SHAPE_FEATURES)
    if family == "shape_raw":
        return np.column_stack([df[SHAPE_FEATURES].to_numpy(float), df[MODEL_BANDS].to_numpy(float)]), \
            list(SHAPE_FEATURES) + list(MODEL_BANDS)
    if family == "lucey_plane":
        return df[["R750", "R950_R750"]].to_numpy(float), ["R750", "R950_R750"]
    raise KeyError(family)
