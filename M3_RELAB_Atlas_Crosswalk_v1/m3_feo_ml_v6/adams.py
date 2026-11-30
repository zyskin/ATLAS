#!/usr/bin/env python3
"""Adams (Brown/RELAB LS-JBA CLS) spectra as an independent laboratory test set.

Inputs
  * 95 validated Adams CLS spectra (68 Bhatt-2012 exact specimen+CLS pairs plus 27
    same-specimen measurements; adams_measurement_crosswalk_expanded_v2.csv copied
    from branch claude/adams-atlas-crosswalk-v2, commit 7aabc82).
  * Literature FeO and Is/FeO per specimen from Bhatt (2012) Table B.1
    (data/adams_id_lists/adams_atlas_crosswalk_validated.csv).  These values are
    used ONLY as an external test target (and in one clearly-labelled Is/FeO
    augmentation experiment), never silently merged into the RELAB ground truth.

The native spectra (0.351-2.515 um) are forward-modelled through the official
M3 global bandpasses exactly like relab_to_m3_bandpasses.py:
    R_b = sum_l B_b(l) R(l) / sum_l B_b(l)  over wavelengths covered by the spectrum,
with PCHIP reconstruction.  Band 74 (2537 nm) is only partly covered; its value
is the covered-part weighted mean and its coverage is reported.

Writes results/adams/adams_m3_spectra.csv.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.interpolate import PchipInterpolator

from .common import ADAMS_DIR, ADAMS_EXPANDED, ADAMS_VALIDATED, BAND_COLUMNS, BPF_CSV, RESULTS, ROOT


def load_bpf():
    b = pd.read_csv(BPF_CSV)
    wl = b["wavelength_nm"].to_numpy(float)
    cols = [f"M3_global_band_{i}" for i in range(1, 75)]
    return wl, b[cols].to_numpy(float).T  # (74, n_wl)


def read_cls(path):
    d = pd.read_csv(path, sep="\t", skiprows=1)
    x = d.iloc[:, 0].to_numpy(float) * 1000.0
    y = d.iloc[:, 1].to_numpy(float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    o = np.argsort(x); x, y = x[o], y[o]
    keep = np.r_[True, np.diff(x) > 0]
    return x[keep], y[keep]


def convolve(x, y, wl, B):
    f = PchipInterpolator(x, y, extrapolate=False)
    r = f(wl)
    cov = np.isfinite(r)
    num = np.where(cov, r, 0.0) @ B.T
    den = (B * cov).sum(axis=1)
    return num / np.where(den > 0, den, np.nan), den / B.sum(axis=1)


def build():
    ex = pd.read_csv(ADAMS_EXPANDED)
    val = pd.read_csv(ADAMS_VALIDATED)
    chem = val[["adams_specimen_id", "literature_description", "literature_feo_wt_percent",
                "literature_is_over_feo", "literature_tio2_wt_percent", "site"]].drop_duplicates("adams_specimen_id")
    d = ex.merge(chem, on="adams_specimen_id", how="left")
    wl, B = load_bpf()
    rows = []
    for _, r in d.iterrows():
        p = ADAMS_DIR / f"{r['corrected_measurement_id'].lower()}.txt"
        if not p.exists():
            continue
        x, y = read_cls(p)
        refl, cov = convolve(x, y, wl, B)
        rec = r.to_dict()
        rec.update({c: v for c, v in zip(BAND_COLUMNS, refl)})
        rec["b74_coverage"] = cov[-1]; rec["min_coverage_b01_b73"] = cov[:73].min()
        rows.append(rec)
    out = pd.DataFrame(rows)
    # Atlas parent used by RELAB ground truth (exact sample-number match only)
    gt = pd.read_csv(ROOT / "data/ml_combined_v2/m3_feo_isfeo_ground_truth_v2.csv", usecols=["i_atlas_sample"])
    parents = set(gt["i_atlas_sample"].dropna().astype(int))
    out["apollo_int"] = pd.to_numeric(out["apollo_sample_id"], errors="coerce")
    out["in_relab_training_parents"] = out["apollo_int"].isin(parents)
    return out


def main():
    out = build()
    path = RESULTS / "adams" / "adams_m3_spectra.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(path, index=False)
    print(len(out), "spectra;", out["apollo_sample_id"].nunique(), "samples;",
          out["literature_feo_wt_percent"].notna().sum(), "with FeO;",
          out["literature_is_over_feo"].notna().sum(), "with Is/FeO;",
          int(out["in_relab_training_parents"].sum()), "rows share a RELAB parent")
    print("b74 coverage", out["b74_coverage"].describe().round(3).to_dict(),
          "min cov b01-73", out["min_coverage_b01_b73"].min())


if __name__ == "__main__":
    main()
