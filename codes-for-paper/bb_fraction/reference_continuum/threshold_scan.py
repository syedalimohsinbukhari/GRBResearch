r"""
Sensitivity of the blackbody detections to the Delta C-stat threshold (EXPERIMENT)
==================================================================================
Section 4.2 of the paper uses Delta C-stat >= 28.74 (Delta k = 2, nominal 5 sigma under chi^2(2)). The threshold is not
calibrated against these data (no Monte Carlo null distribution, by decision of 2026-08-31).
This script shows how the set of detections depends on it, with no new fits.

Tests: the blackbody extension of each episode's *selected* base continuum (the pipeline's own test), SAFE models only.
Two variants of the kT rule: ``kt_cut = True`` rejects kT < 15 keV (the section 4.2 sentence that is commented out of the
paper source on 2026-12-11 and is not coded), ``kt_cut = False`` ignores kT.

Outputs
    threshold_scan.csv           -- one row per threshold and kT variant: detections in total and per burst, the episodes
                                    gained or lost relative to 28.74, and the number of episodes on which the two real
                                    bases (Band, SBPL) disagree
    threshold_scan_episodes.csv  -- one row per selected-base test: Delta C-stat, margin over 28.74, kT; the largest
                                    threshold at which the episode is still detected is its Delta C-stat

This script computes nothing new: it reads ``reference_continuum_cstat.csv``.

Run from this folder:  ../../../.venv/bin/python threshold_scan.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent

PAPER_THRESHOLD = 28.74  # Delta k = 2, 5 sigma
# 16, 20, 25: below the paper's value; 18 = 9 units per extra parameter (compare_models default); 34.56 and 36.86:
# the Delta k = 4 value now used and the one used before BUG-27; 40: well above.
THRESHOLDS = (16.0, 18.0, 20.0, 25.0, PAPER_THRESHOLD, 30.0, 32.0, 34.56, 36.86, 40.0)
GRBS = ("GRB080916C", "GRB131014A", "GRB140206B", "GRB231129C")
REAL_BASES = ("BAND", "SBPL")


def detections(cstat, threshold, kt_cut):
    """Selected-base tests that pass SAFE, the threshold and (optionally) the kT rule."""
    tests = cstat[cstat.is_selected_base & cstat.passes_safe]
    if kt_cut:
        tests = tests[tests.passes_kT]
    return tests[tests.delta_cstat >= threshold]


def disagreements(cstat, threshold, kt_cut):
    """Number of episodes on which Band and SBPL give different verdicts at this threshold."""
    tests = cstat[cstat.base.isin(REAL_BASES) & cstat.passes_safe]
    if kt_cut:
        tests = tests[tests.passes_kT]
    verdict = tests.assign(d=tests.delta_cstat >= threshold).groupby(["grb_name", "episode"]).d.agg(["min", "max"])
    # An episode with a test under one real base only counts as a disagreement if the other base has no test, since
    # a missing test is a non-detection.
    both = tests.groupby(["grb_name", "episode"]).base.nunique()
    verdict["one_base_only"] = both < len(REAL_BASES)
    return int(((verdict["min"] != verdict["max"]) | (verdict.one_base_only & verdict["max"])).sum())


def label(frame):
    return ", ".join(f"{g[3:]} {e}" for g, e in zip(frame.grb_name, frame.episode))


def main():
    cstat = pd.read_csv(HERE / "reference_continuum_cstat.csv")
    rows = []
    for kt_cut in (True, False):
        reference = set(map(tuple, detections(cstat, PAPER_THRESHOLD, kt_cut)[["grb_name", "episode"]].values))
        for threshold in THRESHOLDS:
            found = detections(cstat, threshold, kt_cut)
            now = set(map(tuple, found[["grb_name", "episode"]].values))
            row = {"threshold": threshold, "kt_cut": kt_cut, "n_detections": len(found)}
            row |= {f"n_{g}": int((found.grb_name == g).sum()) for g in GRBS}
            row["gained_vs_paper_threshold"] = ", ".join(f"{g[3:]} {e}" for g, e in sorted(now - reference))
            row["lost_vs_paper_threshold"] = ", ".join(f"{g[3:]} {e}" for g, e in sorted(reference - now))
            row["episodes_band_sbpl_disagree"] = disagreements(cstat, threshold, kt_cut)
            rows.append(row)
    scan = pd.DataFrame(rows)
    scan.to_csv(HERE / "threshold_scan.csv", index=False)

    tests = cstat[cstat.is_selected_base & cstat.passes_safe][
        ["grb_name", "episode", "selected_model", "base", "delta_cstat", "kT_keV", "passes_kT"]
    ].copy()
    tests["margin_over_28.74"] = tests.delta_cstat - PAPER_THRESHOLD
    tests.sort_values("delta_cstat").to_csv(HERE / "threshold_scan_episodes.csv", index=False)

    pd.set_option("display.width", 250)
    pd.set_option("display.max_colwidth", 60)
    print(scan.round(2).to_string(index=False))
    print(tests.sort_values("delta_cstat").round(1).to_string(index=False))


if __name__ == "__main__":
    main()
