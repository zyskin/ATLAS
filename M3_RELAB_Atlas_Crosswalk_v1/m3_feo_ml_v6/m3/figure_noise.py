"""Noise-sensitivity figure from apply_stage1 summaries of the synthetic fixture cube.

Usage: python -m m3_feo_ml_v6.m3.figure_noise --run none=DIR --run SG5=DIR ... --out PNG
"""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CLASSES = ["clean", "dropouts", "spikes", "white_0.002", "white_0.005", "white_0.010"]
LABELS = ["clean", "dropouts", "spikes", "white\n0.002", "white\n0.005", "white\n0.010"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="append", required=True, help="label=directory")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    for spec in a.run:
        label, d = spec.split("=", 1)
        js = next(Path(d).glob("*_v6_summary.json"))
        v = json.loads(js.read_text())["fixture_validation"]
        ax.plot(range(len(CLASSES)), [v[c]["feo_committee_mae_vs_truth"] for c in CLASSES],
                marker="o", label=label)
    ax.set_xticks(range(len(CLASSES)), LABELS)
    ax.set_ylabel("committee FeO MAE vs truth (wt.%)")
    ax.set_ylim(0, None)
    ax.grid(alpha=0.3)
    ax.legend(title="smoothing", fontsize=8)
    ax.set_title("Synthetic M$^3$-format cube: pipeline noise sensitivity", fontsize=10)
    fig.tight_layout()
    fig.savefig(a.out, dpi=200)


if __name__ == "__main__":
    main()
