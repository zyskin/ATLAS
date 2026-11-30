#!/usr/bin/env python3
"""Apply the v6 bounded FeO, Is/FeO and mineral-type models to an M3 Stage-1
directory written by M3_stage1_extractor_v2.py (one headerless TSV grid per
source band, lines x samples, nodata -999), streaming by line chunks.

  export M3V6_FIRST_BAND=3            # Stage-1 keeps source bands 3-85
  python -m m3_feo_ml_v6.deploy fit --out models_v6_m3
  python -m m3_feo_ml_v6.m3.apply_stage1 --stage1-dir STAGE1 --prefix P \\
      --models models_v6_m3 --output-dir OUT \\
      [--noise-grid NOISE/P_noise_smooth_spline_noncurve_score.csv] \\
      [--mineral-dir MINERAL_V1_OUT] [--truth fixture_truth.csv]

M3 source band k is taken as v6 band m3_b{k:02d} (k = 3..74); the header
wavelengths recorded in the Stage-1 manifest are checked against the RELAB
forward-model centroids (tolerance 2 nm).  Interior gaps of <= 2 missing bands
are linearly interpolated and counted; longer gaps make the pixel invalid.

Outputs (OUT/): float32 .npy grids (lines x samples) feo_svr, feo_committee,
feo_committee_spread, feo_from_type, is_feo_svr, is_feo_knn, mahalanobis_d2;
uint8 grids type_rf, type_rules, domain_flag (1 invalid, 2 descriptor-space
outlier, 4 committee spread > 3 wt.%, 8 noisy by v7 noncurve score);
summary JSON and quick-look PNG maps.
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

from ..common import BAND_COLUMNS, WL_NM
from ..deploy import load_bundle
from ..features import SHAPE_FEATURES, design_matrix, feature_table
from ..mineral_labels import LITERATURE_FEO
from ..models import COMMITTEE
from .. import mineral_types as MT

TYPES = MT.TYPES


def open_bands(stage1: Path, prefix: str, first_band: int):
    man = json.loads((stage1 / f"{prefix}_stage1_manifest.json").read_text())
    wl = {}
    for o in man["outputs"]:
        name = Path(o.get("path", "")).name
        if name.startswith(f"{prefix}_band_"):
            b = int(name.split("_band_")[1].split(".")[0])
            wl[b] = o.get("wavelength_nm")
    need = list(range(first_band, 75))
    missing = [b for b in need if not (stage1 / f"{prefix}_band_{b}.tsv").exists()]
    if missing:
        raise SystemExit(f"Stage-1 tables missing for bands {missing}")
    dev = {b: (abs(wl[b] - WL_NM[b - 1]) if wl.get(b) else None) for b in need}
    bad = {b: d for b, d in dev.items() if d is not None and d > 2.0}
    if bad:
        raise SystemExit(f"Stage-1 wavelengths differ from the model band centres by >2 nm: {bad}")
    handles = {b: open(stage1 / f"{prefix}_band_{b}.tsv") for b in need}
    lines = int(man["storage_orientation"]["shape"][0]); samples = int(man["storage_orientation"]["shape"][1])
    return handles, lines, samples, dev


def read_chunk(handles, n, samples):
    out = {}
    for b, h in handles.items():
        rows = list(itertools.islice(h, n))
        if not rows:
            return None
        out[b] = np.loadtxt(rows, delimiter="\t", ndmin=2).reshape(len(rows), samples)
    return out


def fill_gaps(X, max_gap=2):
    X = X.copy(); filled = np.zeros(len(X), int)
    for i in np.where(np.isnan(X).any(axis=1))[0]:
        y = X[i]; nan = np.isnan(y)
        if nan[0] or nan[-1]:
            continue
        runs = np.diff(np.r_[0, nan.astype(int), 0]); starts = np.where(runs == 1)[0]; ends = np.where(runs == -1)[0]
        if (ends - starts).max() > max_gap:
            continue
        idx = np.arange(len(y)); y[nan] = np.interp(idx[nan], idx[~nan], y[~nan]); filled[i] = nan.sum()
    return X, filled


def despike(X, wl, max_spikes=3, z=8.0, floor=0.015):
    """Remove up to ``max_spikes`` isolated one-band reversals per spectrum, in the
    spirit of the v7 noise workflow: a band is a spike if its departure from the
    wavelength-linear interpolation of its two neighbours exceeds both a robust z
    and an absolute floor, and the departure has the opposite sign to both
    neighbouring departures.  Spikes are replaced by the linear interpolation."""
    X = X.copy(); count = np.zeros(len(X), int)
    w = (wl[1:-1] - wl[:-2]) / (wl[2:] - wl[:-2])
    for _ in range(max_spikes):
        lin = X[:, :-2] * (1 - w) + X[:, 2:] * w
        d = X[:, 1:-1] - lin
        med = np.nanmedian(d, axis=1, keepdims=True)
        mad = 1.4826 * np.nanmedian(np.abs(d - med), axis=1, keepdims=True) + 1e-12
        score = np.abs(d - med) / mad
        score[np.abs(d) < floor] = 0
        score = np.nan_to_num(score)
        j = np.argmax(score, axis=1); hit = score[np.arange(len(X)), j] > z
        if not hit.any():
            break
        rows = np.where(hit)[0]
        X[rows, j[rows] + 1] = lin[rows, j[rows]]; count[rows] += 1
    return X, count


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--stage1-dir", type=Path, required=True)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--models", type=Path, required=True)
    ap.add_argument("--output-dir", type=Path, required=True)
    ap.add_argument("--chunk-lines", type=int, default=64)
    ap.add_argument("--max-lines", type=int, default=0)
    ap.add_argument("--noise-grid", type=Path)
    ap.add_argument("--noise-robust-z", type=float, default=8.0)
    ap.add_argument("--mineral-dir", type=Path)
    ap.add_argument("--truth", type=Path)
    ap.add_argument("--despike-max", type=int, default=3, help="0 disables isolated-spike removal")
    ap.add_argument("--smooth-window", type=int, default=0,
                    help="odd Savitzky-Golay window (bands, quadratic) applied before features; 0 = off")
    a = ap.parse_args()
    b = load_bundle(a.models)
    fb = b["first_band"]
    handles, L, S, dev = open_bands(a.stage1_dir, a.prefix, fb)
    if a.max_lines:
        L = min(L, a.max_lines)
    out = a.output_dir; out.mkdir(parents=True, exist_ok=True)
    g = {k: np.full((L, S), np.nan, np.float32) for k in
         ("feo_svr", "feo_committee", "feo_committee_spread", "feo_from_type", "is_feo_svr", "is_feo_knn",
          "mahalanobis_d2")}
    tg = {k: np.zeros((L, S), np.uint8) for k in ("type_rf", "type_rules", "domain_flag")}
    n_filled = 0; n_spiked = 0
    dm = b["domain"]; rf = b["type"]["random_forest_shape"]; rf_cls = list(rf.classes_)
    for y0 in range(0, L, a.chunk_lines):
        n = min(a.chunk_lines, L - y0)
        ch = read_chunk(handles, n, S)
        X = np.full((n * S, 74), np.nan)
        for bnd, arr in ch.items():
            v = arr.reshape(-1).astype(float); v[v <= -998] = np.nan
            X[:, bnd - 1] = v
        X[:, fb - 1:], filled = fill_gaps(X[:, fb - 1:]); n_filled += int((filled > 0).sum())
        if a.despike_max:
            X[:, fb - 1:], nsp = despike(X[:, fb - 1:], WL_NM[fb - 1:], a.despike_max); n_spiked += int((nsp > 0).sum())
        if a.smooth_window:
            from scipy.signal import savgol_filter
            sub = X[:, fb - 1:]; okr = np.isfinite(sub).all(axis=1)
            sub[okr] = savgol_filter(sub[okr], a.smooth_window, 2, axis=1, mode="interp"); X[:, fb - 1:] = sub
        F = feature_table(X)
        F = F.reindex(columns=SHAPE_FEATURES)
        ok = F.notna().all(axis=1).to_numpy()
        flag = np.where(ok, 0, 1).astype(np.uint8)
        d = pd.concat([pd.DataFrame(X, columns=BAND_COLUMNS), F], axis=1)[ok]
        res = {k: np.full(n * S, np.nan) for k in g}
        trf = np.zeros(n * S, np.uint8); tru = np.zeros(n * S, np.uint8)
        if ok.any():
            preds = {}
            for name, m in b["feo"].items():
                Xm, _ = design_matrix(d, m["family"]); preds[name] = m["model"].predict(Xm)
            res["feo_svr"][ok] = preds["svr_rbf"]
            C = np.column_stack([preds[c] for c in COMMITTEE])
            res["feo_committee"][ok] = C.mean(1); res["feo_committee_spread"][ok] = C.max(1) - C.min(1)
            for name, m in b["is_feo"].items():
                Xm, _ = design_matrix(d, m["family"]); res[f"is_feo_{'svr' if name == 'svr_rbf' else name}"][ok] = m["model"].predict(Xm)
            Sx = d[SHAPE_FEATURES].to_numpy(float)
            d2 = np.einsum("ij,jk,ik->i", Sx - dm["mu"], dm["icov"], Sx - dm["mu"]); res["mahalanobis_d2"][ok] = d2
            t_rf = rf.predict(Sx); t_ru = MT.apply_rules(d, b["type"]["rule_thresholds"])
            trf[ok] = [TYPES.index(t) + 1 for t in t_rf]; tru[ok] = [TYPES.index(t) + 1 for t in t_ru]
            res["feo_from_type"][ok] = [LITERATURE_FEO[t][0] for t in t_rf]
            fl = np.zeros(ok.sum(), np.uint8); fl[d2 > dm["d2_p99"]] |= 2
            fl[(C.max(1) - C.min(1)) > 3] |= 4; flag[ok] |= fl
        for k in g:
            g[k][y0:y0 + n] = res[k].reshape(n, S)
        tg["type_rf"][y0:y0 + n] = trf.reshape(n, S); tg["type_rules"][y0:y0 + n] = tru.reshape(n, S)
        tg["domain_flag"][y0:y0 + n] = flag.reshape(n, S)
        print(f"lines {y0 + n}/{L}", flush=True)
    summary = dict(prefix=a.prefix, lines=L, samples=S, first_band=fb, pixels=L * S,
                   wavelength_max_dev_nm=max(v for v in dev.values() if v is not None) if any(dev.values()) else None,
                   gap_filled_pixels=n_filled, despiked_pixels=n_spiked, invalid_pixels=int((tg["domain_flag"] & 1).sum()),
                   type_codes={i + 1: t for i, t in enumerate(TYPES)})
    if a.noise_grid:
        nz = np.loadtxt(a.noise_grid, delimiter=",", ndmin=2)[:L]
        med = np.nanmedian(nz); mad = 1.4826 * np.nanmedian(np.abs(nz - med))
        thr = med + a.noise_robust_z * mad
        tg["domain_flag"][np.nan_to_num(nz, nan=0) > thr] |= 8
        g["noncurve_score"] = nz.astype(np.float32)
        summary["noise_threshold_robust_z"] = dict(z=a.noise_robust_z, median=float(med), mad=float(mad), threshold=float(thr),
                                                   noisy_pixels=int((nz > thr).sum()))
    for k, v in {**g, **tg}.items():
        np.save(out / f"{a.prefix}_{k}.npy", v)
    for k in ("feo_svr", "feo_committee", "feo_from_type", "is_feo_svr", "is_feo_knn"):
        v = g[k][np.isfinite(g[k])]
        summary[k] = dict(min=float(v.min()), p01=float(np.percentile(v, 1)), median=float(np.median(v)),
                          p99=float(np.percentile(v, 99)), max=float(v.max())) if v.size else None
    summary["type_rf_counts"] = {TYPES[i - 1]: int((tg["type_rf"] == i).sum()) for i in range(1, len(TYPES) + 1)}
    summary["type_rules_counts"] = {TYPES[i - 1]: int((tg["type_rules"] == i).sum()) for i in range(1, len(TYPES) + 1)}
    summary["flag_counts"] = {str(f): int(((tg["domain_flag"] & f) > 0).sum()) for f in (1, 2, 4, 8)}
    if a.truth:
        summary["fixture_validation"] = validate(a.truth, g, tg, a.mineral_dir, a.prefix, L, S)
    (out / f"{a.prefix}_v6_summary.json").write_text(json.dumps(summary, indent=2))
    quicklook(out, a.prefix, g, tg)
    print(json.dumps(summary, indent=1)[:4000])


def validate(truth_csv, g, tg, mineral_dir, prefix, L, S):
    t = pd.read_csv(truth_csv)
    t = t[t["row"] <= L]
    r, c = t["row"].to_numpy() - 1, t["col"].to_numpy() - 1
    t["feo_svr"] = g["feo_svr"][r, c]; t["feo_committee"] = g["feo_committee"][r, c]
    t["is_feo_svr"] = g["is_feo_svr"][r, c]; t["type_rf"] = tg["type_rf"][r, c]
    if "noncurve_score" in g:
        t["noncurve"] = g["noncurve_score"][r, c]
    if mineral_dir:
        lab = np.load(Path(mineral_dir) / f"{prefix}_mineral_noise_label.npy")
        t["v1_label"] = lab[r, c]
    out = {}
    for cls, s in t.groupby("noise_class"):
        e = (s["feo_committee"] - s["feo_wt_percent"]).abs()
        out[cls] = dict(pixels=len(s), feo_committee_mae_vs_truth=float(e.mean()),
                        feo_valid=float(s["feo_committee"].notna().mean()),
                        noncurve_median=float(s["noncurve"].median()) if "noncurve" in s else None)
    out["note"] = ("Fixture pixels reuse RELAB training spectra, so FeO errors here test the pipeline "
                   "and noise sensitivity, not generalisation.")
    t.to_csv(Path(truth_csv).with_name("fixture_truth_with_predictions.csv"), index=False)
    return out


def quicklook(out, prefix, g, tg):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    panels = [("feo_committee", "FeO committee (wt.%)", "viridis", (0, 25)),
              ("is_feo_svr", "Is/FeO (SVR)", "magma", (0, 100)),
              ("type_rf", "type (RF)", "tab10", (0, 9)),
              ("domain_flag", "domain flag bits", "Greys", (0, 15))]
    if "noncurve_score" in g:
        panels.append(("noncurve_score", "v7 noncurve score", "inferno", None))
    fig, axes = plt.subplots(len(panels), 1, figsize=(14, 2.2 * len(panels)), dpi=110)
    for ax, (k, t, cm, lim) in zip(axes, panels):
        v = (g.get(k) if k in g else tg[k]).T  # swath displayed longways (display transform only)
        im = ax.imshow(v, aspect="auto", cmap=cm, vmin=None if lim is None else lim[0],
                       vmax=None if lim is None else lim[1], interpolation="nearest")
        ax.set_title(t, fontsize=9); fig.colorbar(im, ax=ax, fraction=0.02)
    fig.tight_layout(); fig.savefig(out / f"{prefix}_v6_quicklook.png"); plt.close(fig)


if __name__ == "__main__":
    main()
