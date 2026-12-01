"""Overlay all RELAB Apollo spectra (M3 74-band basis) for high-FeO (>14 wt.%) and low-FeO (<=7 wt.%) samples.

Uses the cleaned FeO target (mineral separates that only inherit bulk parent FeO are excluded).
Usage: python -m m3_feo_ml_v6.figure_spectra_by_feo
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .common import GROUP, WL_NM, load_ground_truth
from .features import BAND_COLUMNS

OUT = Path(__file__).resolve().parent / "results" / "figures"


def panel(df, title, fname, vmin, vmax, ymax):
    R = df[BAND_COLUMNS].to_numpy(float)
    feo = df["feo_clean"].to_numpy(float)
    order = np.argsort(feo)
    cmap = plt.get_cmap("viridis")
    fig, ax = plt.subplots(figsize=(8, 5))
    for i in order:
        ax.plot(WL_NM, R[i], color=cmap((feo[i] - vmin) / (vmax - vmin)), lw=0.7, alpha=0.6)
    ax.plot(WL_NM, np.nanmedian(R, axis=0), color="k", lw=2.2, label="median")
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(vmin, vmax))
    fig.colorbar(sm, ax=ax, label="FeO (wt.%)")
    ax.set(xlabel="Wavelength (nm)", ylabel="Reflectance", xlim=(450, 2550), ylim=(0, ymax),
           title=f"{title}: {len(df)} spectra, {df[GROUP].nunique()} Apollo parents")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left")
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / fname, dpi=200)
    plt.close(fig)
    return OUT / fname


def main():
    d = load_ground_truth()
    d = d[d["feo_clean"].notna()]
    d = d[np.isfinite(d[BAND_COLUMNS].to_numpy(float)).all(axis=1)]
    hi = d[d["feo_clean"] > 14]
    lo = d[d["feo_clean"] <= 7]
    ymax = 1.05 * np.nanmax(np.r_[hi[BAND_COLUMNS].to_numpy(float).ravel(), lo[BAND_COLUMNS].to_numpy(float).ravel()])
    vmin, vmax = d["feo_clean"].min(), d["feo_clean"].max()
    print(panel(hi, "FeO > 14 wt.%", "spectra_feo_gt14.png", vmin, vmax, ymax))
    print(panel(lo, "FeO ≤ 7 wt.%", "spectra_feo_le7.png", vmin, vmax, ymax))


if __name__ == "__main__":
    main()
