#!/usr/bin/env python3
"""Compare target links (identity / logit cap 100 / logit cap 50) on repeat 0 of the
combined FeO target: accuracy and physical admissibility of held-out predictions."""
import pandas as pd

from .common import RESULTS

R = RESULTS / "regression"
runs = {"identity (unbounded)": ("feo_link_identity", "identity"), "logit, cap 100 wt.%": ("feo", "logit"),
        "logit, cap 50 wt.%": ("feo_link_logit_cap50", "logit")}
rows = []
for lab, (d, link) in runs.items():
    m = pd.read_csv(R / d / "metrics_by_run.csv")
    m = m[(m["repeat"] == 0) & (m["link"] == link)]
    for r in m.itertuples():
        rows.append(dict(method=r.method, link=lab, parent_mae=r.parent_mae, parent_r2=r.parent_r2,
                         pred_min=r.pred_min, pred_max=r.pred_max, n_negative_spectra=r.n_negative))
t = pd.DataFrame(rows)
mae = t.pivot(index="method", columns="link", values="parent_mae")
neg = t.pivot(index="method", columns="link", values="n_negative_spectra").add_prefix("neg: ")
mx = t.pivot(index="method", columns="link", values="pred_max").add_prefix("max: ")
out = pd.concat([mae, neg, mx], axis=1).sort_values("logit, cap 100 wt.%")
out.to_csv(R / "link_ablation_feo_repeat0.csv")
(R / "link_ablation_feo_repeat0.md").write_text(out.round(2).to_markdown())
print(out.round(2).to_string())
