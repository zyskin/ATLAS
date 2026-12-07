#!/usr/bin/env python3
"""Convert laboratory (or any finely sampled) reflectance spectra to the M3 74-band basis.

Each spectrum is PCHIP-interpolated and integrated against the official M3 global-mode band
responses (Calibration/M3G20081211_RDN_BPF.csv), exactly as the training set was built.
The output CSV (id, m3_b01..m3_b74, coverage_bNN not written; min_coverage) is the input of
``deploy apply``.

Input, one of:
  --long CSV   long table with columns id, wavelength_nm, reflectance (names set by --id-col,
               --wl-col, --refl-col); e.g. relab_raw_native_2026-10-04/relab_spectral_points.csv
               with --id-col measurement_id
  --files F..  two-column text files (wavelength, reflectance; comma/tab/space separated,
               '#' comments); wavelengths in micrometres are detected (max < 10) and converted

Bands whose response is less than --min-coverage covered by the spectrum are set to NaN.
The M3-compatible models need bands 3-74 (535-2537 nm); full models need bands 1-74.

Example:
  python -m m3_feo_ml_v6.spectra_to_m3 --long relab_raw_native_2026-10-04/relab_spectral_points.csv \
      --id-col measurement_id --ids c1ls21 c1lr154 --out my_m3.csv
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from .adams import convolve, load_bpf
from .common import BAND_COLUMNS


def _clean(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    if len(x) and np.nanmax(x) < 10:  # micrometres
        x = x * 1000.0
    o = np.argsort(x); x, y = x[o], y[o]
    keep = np.r_[True, np.diff(x) > 0]
    return x[keep], y[keep]


def to_m3(spectra, min_coverage=0.95):
    wl, B = load_bpf()
    rows = []
    for sid, (x, y) in spectra.items():
        x, y = _clean(x, y)
        if len(x) < 4:
            continue
        r, cov = convolve(x, y, wl, B)
        r = np.where(cov >= min_coverage, r, np.nan)
        row = {"id": sid, "wl_min_nm": x.min(), "wl_max_nm": x.max()}
        row.update(dict(zip(BAND_COLUMNS, r)))
        rows.append(row)
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--long", type=Path)
    g.add_argument("--files", type=Path, nargs="+")
    ap.add_argument("--id-col", default="id"); ap.add_argument("--wl-col", default="wavelength_nm")
    ap.add_argument("--refl-col", default="reflectance"); ap.add_argument("--ids", nargs="*")
    ap.add_argument("--min-coverage", type=float, default=0.95)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    spectra = {}
    if a.long:
        d = pd.read_csv(a.long, usecols=[a.id_col, a.wl_col, a.refl_col])
        if a.ids:
            d = d[d[a.id_col].astype(str).isin(a.ids)]
        for sid, s in d.groupby(a.id_col):
            spectra[str(sid)] = (s[a.wl_col].to_numpy(), s[a.refl_col].to_numpy())
    else:
        for f in a.files:
            t = pd.read_csv(f, sep=None, engine="python", comment="#", header=None)
            t = t.apply(pd.to_numeric, errors="coerce").dropna(how="all")
            spectra[f.stem] = (t.iloc[:, 0].to_numpy(), t.iloc[:, 1].to_numpy())
    out = to_m3(spectra, a.min_coverage)
    out.to_csv(a.out, index=False)
    n3 = out[BAND_COLUMNS[2:]].notna().all(axis=1).sum() if len(out) else 0
    print(f"wrote {a.out}: {len(out)} spectra, {n3} cover bands 3-74 (needed by M3-compatible models)")


if __name__ == "__main__":
    main()
