#!/usr/bin/env python3
"""Build a small synthetic M3 Level-2/L1B product set (ENVI RFL/LOC/OBS + VRT)
from RELAB Apollo spectra, so the full chain

  ENVI cube -> M3_stage1_extractor_v2.py -> Stage-1 band tables
            -> m3_noise_score_explorer7.py / m3_mineral_noise_classifier_v1.py
            -> m3_feo_ml_v6.m3.apply_stage1 (FeO, Is/FeO, mineral type)

can be exercised end-to-end while the real PDS product cannot be downloaded.

Pixels: RELAB ground-truth spectra (85 M3 bands, nearest-valid fill beyond the
native range) tiled across the swath, with controlled perturbations by column
block: clean, white noise sigma 0.002/0.005/0.01 (reflectance units), isolated
spikes, and a few -999 dropouts.  The truth (FeO, Is/FeO, RELAB id, noise
class) is written to <out>/fixture_truth.csv.  This is a software test, not M3
science: real orbital spectra differ from laboratory spectra.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from ..common import GROUP, RELAB_M3_LONG, load_ground_truth

NOISE_CLASSES = [("clean", 0.0), ("white_0.002", 0.002), ("white_0.005", 0.005), ("white_0.010", 0.010),
                 ("spikes", 0.0), ("dropouts", 0.0)]


def relab_85(ids):
    s = pd.read_csv(RELAB_M3_LONG, usecols=["measurement_id", "m3_band", "m3_response_centroid_nm",
                                             "m3_reflectance", "usable"])
    wl = s.groupby("m3_band")["m3_response_centroid_nm"].first().reindex(range(1, 86)).to_numpy()
    s = s[s["usable"].astype(str).str.lower().isin(["true", "1", "yes"])]
    w = s.pivot(index="measurement_id", columns="m3_band", values="m3_reflectance").reindex(columns=range(1, 86))
    w = w.loc[ids].ffill(axis=1).bfill(axis=1)
    return wl, w


def envi_header(path, samples, lines, bands, dtype, wl=None, extra=""):
    t = ["ENVI", f"samples = {samples}", f"lines = {lines}", f"bands = {bands}", "header offset = 0",
         "file type = ENVI Standard", f"data type = {dtype}", "interleave = bil", "byte order = 0",
         "data ignore value = -999"]
    if wl is not None:
        t.append("wavelength units = Nanometers")
        t.append("wavelength = {" + ", ".join(f"{v:.6f}" for v in wl) + "}")
    path.write_text("\n".join(t) + extra + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--prefix", default="M3GFIXTURE")
    ap.add_argument("--lines", type=int, default=48)
    ap.add_argument("--samples", type=int, default=304)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    gt = load_ground_truth()
    gt = gt[gt["feo_wt_percent_mean"].notna()].drop_duplicates("relab_measurement_id")
    wl, W = relab_85(gt["relab_measurement_id"].tolist())
    L, S, B = a.lines, a.samples, 85
    cube = np.empty((L, B, S), np.float32)
    rows = []
    nb = len(NOISE_CLASSES)
    for i in range(L):
        for j in range(S):
            k = (i * S + j) % len(gt)
            spec = W.iloc[k].to_numpy(float).copy()
            cls, sig = NOISE_CLASSES[(j * nb) // S]
            if sig:
                spec = spec + rng.normal(0, sig, B)
            if cls == "spikes":
                for b in rng.choice(np.arange(5, 80), 2, replace=False):
                    spec[b] += rng.choice([-1, 1]) * 0.05
            if cls == "dropouts":
                spec[rng.integers(10, 70)] = -999.0
            cube[i, :, j] = spec
            r = gt.iloc[k]
            rows.append(dict(row=i + 1, col=j + 1, relab_measurement_id=r["relab_measurement_id"],
                             apollo_parent=r[GROUP], feo_wt_percent=r["feo_wt_percent_mean"],
                             feo_clean=r["feo_clean"], is_feo=r["is_feo_mean"], noise_class=cls))
    a.out.mkdir(parents=True, exist_ok=True)
    P = a.prefix
    cube.tofile(a.out / f"{P}_V01_RFL.IMG")
    envi_header(a.out / f"{P}_V01_RFL.HDR", S, L, B, 4, wl)
    loc = np.zeros((L, 3, S), np.float64)
    loc[:, 0, :] = 30 + np.arange(S)[None, :] * 1e-3      # lon
    loc[:, 1, :] = -10 + np.arange(L)[:, None] * 1e-3     # lat
    loc[:, 2, :] = 1737400.0                              # radius (m)
    loc.tofile(a.out / f"{P}_V03_LOC.IMG"); envi_header(a.out / f"{P}_V03_LOC.HDR", S, L, 3, 5)
    obs = np.zeros((L, 10, S), np.float32); obs[:, 1, :] = 30.0; obs[:, 9, :] = np.cos(np.radians(30))
    obs.tofile(a.out / f"{P}_V03_OBS.IMG"); envi_header(a.out / f"{P}_V03_OBS.HDR", S, L, 10, 4)
    bands = "".join(
        f'  <VRTRasterBand dataType="Float32" band="{b}"><Description>{wl[b-1]:.6f} nm</Description>'
        f'<SimpleSource><SourceFilename relativeToVRT="1">{P}_V01_RFL.IMG</SourceFilename>'
        f'<SourceBand>{b}</SourceBand><SrcRect xOff="0" yOff="0" xSize="{S}" ySize="{L}"/>'
        f'<DstRect xOff="0" yOff="0" xSize="{S}" ySize="{L}"/></SimpleSource></VRTRasterBand>\n'
        for b in range(1, B + 1))
    (a.out / f"{P}_V01_RFL.IMG.vrt").write_text(f'<VRTDataset rasterXSize="{S}" rasterYSize="{L}">\n{bands}</VRTDataset>\n')
    pd.DataFrame(rows).to_csv(a.out / "fixture_truth.csv", index=False)
    print("fixture written to", a.out, cube.shape)


if __name__ == "__main__":
    main()
