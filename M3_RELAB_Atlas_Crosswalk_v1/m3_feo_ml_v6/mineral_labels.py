"""Reference mineralogical-type labels for RELAB Apollo spectra from metadata.

Labels come only from RELAB specimen names/descriptions, RELAB material type and
Atlas lithology -- never from the spectrum -- so they can be used to train and
test spectral classifiers.  Two levels are produced:

``mineral_class`` (8 classes, spectral-mineralogical):
    plagioclase | pyroxene | olivine | opaque | spinel | glass | soil | breccia
``fine_class`` (refines pyroxene into px separate / basalt / norite and soil into
    mare / highland / unknown when metadata allow).

Typical FeO (wt.%) per type (``LITERATURE_FEO``) is assigned from standard lunar
petrology (stoichiometry and Lunar Sourcebook ranges); these are *a priori*
values, not fitted to the ground truth.
"""
from __future__ import annotations

import re

import numpy as np
import pandas as pd

LITERATURE_FEO = {
    # class: (typical FeO wt.%, rationale)
    "plagioclase": (0.4, "lunar anorthite An94-98 carries 0.1-0.6 wt.% FeO; ferroan anorthosite bulk 0.2-1"),
    "pyroxene": (18.0, "mare pyroxene / basalt bulk 15-22 wt.%; Mg-suite orthopyroxene ~8-15"),
    "olivine": (14.0, "Mg-suite Fo86-90 olivine ~10-12 wt.%; mare olivine Fo60-75 ~22-32"),
    "opaque": (46.0, "ilmenite FeTiO3 stoichiometric FeO 47.3 wt.%"),
    "spinel": (10.0, "lunar Mg-Al spinel / pink spinel 3-15 wt.%"),
    "glass": (19.0, "volcanic orange/green glass 19-22 wt.%; impact (ropy) glass ~14"),
    "soil": (10.0, "undifferentiated regolith: mare ~16, highland ~5.5"),
    "soil_mare": (16.0, "mare soils 14-18 wt.% (Apollo 11/12/15/17 mare)"),
    "soil_highland": (5.5, "highland soils 4-7 wt.% (Apollo 16)"),
    "breccia": (8.0, "highland polymict/regolith breccias 4-10; mare regolith breccias ~15"),
}

MARE_PREFIX = ("10", "12", "70", "71", "74", "75", "79")
HIGHLAND_PREFIX = ("14", "6", "72", "73", "76", "77", "78")


def _soil_setting(text, parent):
    if "mare" in text:
        return "soil_mare"
    if "highland" in text:
        return "soil_highland"
    p = "" if pd.isna(parent) else str(int(parent))
    if p.startswith(MARE_PREFIX):
        return "soil_mare"
    if p.startswith(HIGHLAND_PREFIX):
        return "soil_highland"
    return "soil_unknown"


def label_row(r) -> tuple[str, str]:
    name = str(r.get("specimen_name", "") or "")
    desc = str(r.get("specimen_description", "") or "")
    t = f" {name} {desc} ".lower()
    mt = str(r.get("material_type", "") or "")
    lith = str(r.get("atlas_lithology", "") or "").lower().replace("nan", "")
    sub = str(r.get("material_subtypes", "") or "").lower()
    parent = r.get("i_atlas_sample")
    separate = mt == "Mineral" or "separate" in t or " sep" in t
    if separate:
        if "ilmenite" in t:
            return "opaque", "ilmenite_separate"
        if re.search(r"plagioclase|maskelynite|plag sep|anorthosite", t):
            return "plagioclase", "plagioclase_separate"
        if "olivine" in t:
            return "olivine", "olivine_separate"
        if "pyroxene" in t:
            return "pyroxene", "pyroxene_separate"
        if "spinel" in t:
            return "spinel", "spinel_separate"
    if mt == "Amorphous" or re.search(r"orange glass|green glass|black glass|pyroclastic bead|ropy glass", t):
        return "glass", "glass"
    if mt == "Rock" or (mt == "Unconsolidated Mixture" and "soil" not in t and lith not in ("soil", "")):
        if "anorthosite" in t or lith == "anorthite":
            return "plagioclase", "anorthosite"
        if lith in ("dunite", "troctolite"):
            return "olivine", lith
        if lith == "norite":
            return "pyroxene", "norite"
        if "basalt" in lith and "breccia" not in t:
            return "pyroxene", "basalt"
        if "breccia" in lith or "breccia" in t:
            return "breccia", "breccia"
        return "unlabelled", "rock_other"
    if mt == "Unconsolidated Mixture":
        if "breccia powder" in t or "breccia" in sub and "soil" not in t:
            return "breccia", "breccia_powder"
        s = _soil_setting(t + " " + sub, parent)
        return "soil", s
    return "unlabelled", "unknown"


def add_labels(meta: pd.DataFrame) -> pd.DataFrame:
    lab = meta.apply(label_row, axis=1, result_type="expand")
    meta = meta.copy()
    meta["mineral_class"] = lab[0]
    meta["fine_class"] = lab[1]
    # FeO-mapping type: soil split into mare/highland when known
    meta["feo_type"] = np.where(meta["fine_class"].isin(["soil_mare", "soil_highland"]),
                                meta["fine_class"], meta["mineral_class"])
    return meta
