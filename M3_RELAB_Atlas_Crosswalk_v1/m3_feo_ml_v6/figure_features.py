#!/usr/bin/env python3
"""Methods figure: broad spectral-curve descriptors on two RELAB spectra."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .common import BAND_COLUMNS, V6
from .features import I_HULL, LAM, I_LIN, spectrum_features, upper_hull
from .mineral_types import load_data


def main():
    d = load_data()
    picks = [d[d["fine_class"] == "pyroxene_separate"].iloc[0], d[d["fine_class"] == "soil_mare"].iloc[3]]
    fig, axes = plt.subplots(2, 2, figsize=(11, 7), dpi=150)
    for col, r in enumerate(picks):
        y = r[BAND_COLUMNS].to_numpy(float); f = spectrum_features(y)
        h = upper_hull(LAM[I_HULL], y[I_HULL]); hx, hy = LAM[I_HULL][h], y[I_HULL][h]
        cont = np.interp(LAM, hx, hy); cr = y / cont
        ax = axes[0, col]
        ax.plot(LAM, y, color="#257de0", lw=2, label="reflectance (M3 bands)")
        ax.plot(LAM[I_HULL], cont[I_HULL], color="#f47230", lw=1.5, ls="--", label="convex-hull continuum")
        xl = LAM[I_LIN]; ax.plot(xl, f["lin_intercept"] + f["lin_slope"] * xl, color="#666666", lw=1.2,
                                  label=f"linear fit (slope {f['lin_slope']:.3f}/µm)")
        ax.axhline(f["mean_refl"], color="#00b894", lw=1.2, ls=":", label=f"mean reflectance {f['mean_refl']:.3f}")
        ax.set_title(f"{r['specimen_name']} ({r['fine_class']})", fontsize=9)
        ax.set_xlabel("wavelength (µm)", fontsize=9); ax.set_ylabel("reflectance", fontsize=9); ax.legend(fontsize=7, frameon=False)
        ax = axes[1, col]
        ax.plot(LAM[I_HULL], cr[I_HULL], color="#257de0", lw=2)
        for b, c in (("b1", "#f47230"), ("b2", "#6a4ce2")):
            cen, dep, wid = f[f"{b}_centre_um"], f[f"{b}_depth"], f[f"{b}_width_um"]
            ax.vlines(cen, 1 - dep, 1, color=c, lw=1.5)
            ax.annotate(f"{'I' if b == 'b1' else 'II'}: centre {cen:.3f} µm\ndepth {dep:.2f}, FWHM {wid:.2f} µm",
                        (cen, 1 - dep), xytext=(5, -25), textcoords="offset points", fontsize=7, color="#191919")
        ax.axhline(1, color="#999999", lw=0.8)
        ax.set_xlabel("wavelength (µm)", fontsize=9); ax.set_ylabel("continuum-removed", fontsize=9)
        ax.set_title(f"BAR = {f['bar']:.2f}", fontsize=9)
    for ax in axes.flat:
        ax.grid(color="#e6e6e6", lw=0.6); ax.tick_params(labelsize=8)
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig(V6 / "paper/figs/features_illustration.png"); plt.close(fig)


if __name__ == "__main__":
    main()
