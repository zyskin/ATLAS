#!/usr/bin/env python3
"""One-step prediction with the saved v6 models (FeO, Is/FeO, mineral type).

    python -m m3_feo_ml_v6.predict --models m3_feo_ml_v6/trained_models/m3_bands3_74 \
        (--m3-csv pixels.csv | --spectra s1.txt s2.csv | --long table.csv --id-col measurement_id [--ids ...]) \
        --output predictions.csv

--m3-csv   table with columns m3_b01..m3_b74 (M3 global-mode bands 1-74, reflectance); other
           columns (ids, coordinates) are copied through. Bands 1-2 may be empty for the
           M3-compatible bundle.
--spectra  two-column lab spectra (wavelength nm or um, reflectance); converted to M3 bands first.
--long     long table (id, wavelength_nm, reflectance), e.g. RELAB relab_spectral_points.csv.

The band mode (bands 3-74 or 1-74) is read from the bundle's bundle_info.json, so no
environment variable is needed. For whole M3 Stage-1 cubes use m3/apply_stage1.py.
"""
import argparse
import json
import os
import tempfile
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", type=Path, required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--m3-csv", type=Path)
    g.add_argument("--spectra", type=Path, nargs="+")
    g.add_argument("--long", type=Path)
    ap.add_argument("--id-col", default="id"); ap.add_argument("--wl-col", default="wavelength_nm")
    ap.add_argument("--refl-col", default="reflectance"); ap.add_argument("--ids", nargs="*")
    ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()

    info = json.loads((a.models / "bundle_info.json").read_text())
    os.environ["M3V6_FIRST_BAND"] = str(info["first_band"])  # must be set before the package is imported
    from . import deploy
    from .spectra_to_m3 import to_m3
    import pandas as pd

    inp = a.m3_csv
    if inp is None:
        spectra = {}
        if a.long:
            d = pd.read_csv(a.long, usecols=[a.id_col, a.wl_col, a.refl_col])
            if a.ids:
                d = d[d[a.id_col].astype(str).isin(a.ids)]
            for sid, s in d.groupby(a.id_col):
                spectra[str(sid)] = (s[a.wl_col].to_numpy(), s[a.refl_col].to_numpy())
        else:
            for f in a.spectra:
                t = pd.read_csv(f, sep=None, engine="python", comment="#", header=None)
                t = t.apply(pd.to_numeric, errors="coerce").dropna(how="all")
                spectra[f.stem] = (t.iloc[:, 0].to_numpy(), t.iloc[:, 1].to_numpy())
        tmp = Path(tempfile.mkdtemp()) / "m3_bands.csv"
        to_m3(spectra).to_csv(tmp, index=False)
        inp = tmp
    deploy.apply(a.models, inp, a.output)


if __name__ == "__main__":
    main()
