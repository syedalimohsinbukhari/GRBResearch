r"""
Reference-continuum sensitivity of the blackbody detections and of f_BB  (EXPERIMENT, branch experiment/reference-continuum)
==========================================================================================================================
The pipeline fixes the continuum first (Band, CPL or SBPL, whichever the C-stat and complexity rules prefer) and then
tests only that continuum's own blackbody extension (Delta C-stat >= 28.74, SAFE models only, kT >= 10 keV).
This script repeats the test with every continuum family as the base, for all episodes, to show

1. which blackbody detections change when the base changes (``reference_continuum_cstat.csv``, ``..._flips.csv``), and
2. how far f_BB moves where a detection exists under more than one base (``reference_continuum_fbb.csv``).

Bases.  BAND and SBPL are the two real competing bases.  CPL is a flagged *bracketing* case (user decision,
2026-12-11): it is kept in every table and marked ``bracketing = True``, but it never counts as a flip on its own.

The selected result of the paper is not changed by this script; it only reports what the alternatives would give.

Outputs (all in this folder)
    reference_continuum_cstat.csv  -- one row per episode x base: C-stats, Delta C-stat, SAFE status, kT, verdicts
    reference_continuum_flips.csv  -- one row per episode: the verdict under each base and the flip flags
    reference_continuum_fbb.csv    -- one row per episode x base with a detection: Monte Carlo f_BB, observer and rest frame

Run from this folder:  PYTHONPATH=../../../src ../../../.venv/bin/python reference_continuum.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from grb_research import (
    component_energy_fluxes,
    draw_model_samples,
    find_project_root,
    get_rng,
    prepare_grbs,
    seed_from_name,
)
from grb_research.grb_constants import N_GRID, N_SAMPLES
from grb_research.grb_enums import GRBModelsCombinations as gmC

HERE = Path(__file__).resolve().parent

GRB_LIST = ["080916C", "131014A", "140206B", "231129C"]
# GRB080916C: photometric z = 4.35 (Greiner et al. 2009); the others use the fiducial z = 2 of the paper.
REDSHIFTS = {"080916C": 4.35, "131014A": 2.0, "140206B": 2.0, "231129C": 2.0}

# Continuum families that can be the base.  CPL is the flagged bracketing case.
BASES = ("BAND", "SBPL", "CPL")
BRACKETING = {"CPL"}

# Detection rules of section 4.2 of the paper (the kT criterion: see the note at KT_MIN_KEV).
DELTA_CSTAT_THRESHOLD = 28.74  # 5 sigma for 2 extra parameters; same constant as safe_good_best.py
# kT >= 10 keV: the lower edge of the NaI range, stated in section 4.2 of the paper since 2026-12-11 (it was 15 keV in an
# earlier, commented-out version of the sentence). It is not coded in safe_good_best.py. Values between 10 and 15 keV do not
# occur in this sample, so 10 and 15 give identical results. It changes two SBPL verdicts here (GRB131014A EX1, GRB140206B TR4).
KT_MIN_KEV = 10.0
ELIGIBLE = ("SAFE", "BEST")  # only SAFE models take part; MARGINAL and UNSAFE are not eligible

# Observer-frame band of bb_flux_fraction.py [keV]; the rest-frame columns use the same numbers at the rest frame.
E_MIN_KEV, E_MAX_KEV = 1.0, 1.0e4

PERCENTILES = (16.0, 50.0, 84.0)
SEED = seed_from_name(__file__)
rng = get_rng(seed=SEED)


def episode_label(interval):
    """Short episode label, e.g. T90, EX0, TR1 (copy of bb_flux_fraction.py's)."""
    kind = interval.kind.name
    if kind in ("TR", "SP"):
        return f"{kind}{interval.index}"
    return kind


def fraction(model_name, values, z=0.0):
    """f_BB per parameter set over [E_MIN_KEV, E_MAX_KEV] / (1 + z) (copy of bb_fraction_sensitivity.py's, same band)."""
    energy = np.logspace(np.log10(E_MIN_KEV), np.log10(E_MAX_KEV), N_GRID) / (1 + z)
    fluxes, total = component_energy_fluxes(model_name, values, energy)
    return fluxes[gmC.BB] / total


def selected_base(best_name):
    """Continuum family of the BEST model: BAND_BB -> BAND, SBPL -> SBPL, PL -> PL, None -> None."""
    return None if best_name is None else best_name.split("_")[0]


def kt_of(model):
    """Fitted blackbody temperature [keV] of a model with a blackbody component."""
    return float([p.value for p in model.parameters if p.name == "kt_bb"][0])


def cstat_table(grb_short, grb):
    """One row per episode x base: the extension test of each continuum family."""
    rows = []
    for interval in grb.intervals:
        models = {m.name: m for m in interval.models}
        best = [m.name for m in interval.models if m.status.name == "BEST"]
        best_name = best[0] if best else None
        sel_base = selected_base(best_name)
        eligible_bases = [
            b for b in BASES if b in models and models[b].status.name in ELIGIBLE and models[b].cstat is not None
        ]
        best_base_cstat = min((models[b].cstat for b in eligible_bases), default=np.nan)
        for base in BASES:
            a, b = models.get(base), models.get(f"{base}_BB")
            row = {
                "grb_name": f"GRB{grb_short}",
                "episode": episode_label(interval),
                "selected_model": best_name,
                "selected_base": sel_base,
                "base": base,
                "bracketing": base in BRACKETING,
                "is_selected_base": base == sel_base,
                "base_status": a.status.name if a else None,
                "bb_status": b.status.name if b else None,
                "cstat_base": float(a.cstat) if a else np.nan,
                "cstat_bb": float(b.cstat) if b else np.nan,
                "delta_cstat": float(a.cstat - b.cstat) if a and b else np.nan,
                "base_cstat_above_best_base": float(a.cstat - best_base_cstat) if a else np.nan,
                "kT_keV": kt_of(b) if b else np.nan,
            }
            eligible = bool(a and b and a.status.name in ELIGIBLE and b.status.name in ELIGIBLE)
            row["passes_safe"] = eligible
            row["passes_delta_cstat"] = bool(eligible and row["delta_cstat"] >= DELTA_CSTAT_THRESHOLD)
            row["passes_kT"] = bool(eligible and row["kT_keV"] >= KT_MIN_KEV)
            row["detected"] = bool(row["passes_safe"] and row["passes_delta_cstat"] and row["passes_kT"])
            row["margin_over_threshold"] = row["delta_cstat"] - DELTA_CSTAT_THRESHOLD if eligible else np.nan
            rows.append(row)
    return pd.DataFrame(rows)


def flips_table(cstat):
    """One row per episode: verdict under each base, and flip flags."""
    rows = []
    for (grb, episode), group in cstat.groupby(["grb_name", "episode"], sort=False):
        verdict = group.set_index("base").detected.to_dict()
        first = group.iloc[0]
        sel = first.selected_base
        sel_detected = bool(verdict.get(sel, False)) if sel in BASES else False
        row = {
            "grb_name": grb,
            "episode": episode,
            "selected_model": first.selected_model,
            "selected_base": sel,
            "pipeline_has_bb": bool(first.selected_model and "BB" in first.selected_model),
            "detected_under_selected_base": sel_detected,
            "detected_BAND": verdict["BAND"],
            "detected_SBPL": verdict["SBPL"],
            "detected_CPL": verdict["CPL"],
        }
        # A flip is a disagreement between the two real bases; CPL is reported separately.
        row["flip_band_vs_sbpl"] = verdict["BAND"] != verdict["SBPL"]
        row["flip_selected_vs_other_real_base"] = any(
            verdict[b] != sel_detected for b in BASES if b not in BRACKETING and b != sel
        )
        row["flip_vs_cpl_only"] = verdict["CPL"] != sel_detected and not row["flip_selected_vs_other_real_base"]
        rows.append(row)
    return pd.DataFrame(rows)


def fbb_table(grbs, cstat):
    """Monte Carlo f_BB for every episode x base whose blackbody extension is detected."""
    rows = []
    detected = cstat[cstat.detected]
    for grb_short, grb in zip(GRB_LIST, grbs):
        z_rest = REDSHIFTS[grb_short]
        for interval in grb.intervals:
            label = episode_label(interval)
            models = {m.name: m for m in interval.models}
            for _, entry in detected[(detected.grb_name == f"GRB{grb_short}") & (detected.episode == label)].iterrows():
                model = models[f"{entry.base}_BB"]
                samples = draw_model_samples(model, n_samples=N_SAMPLES, rng=rng)
                row = {
                    "grb_name": entry.grb_name,
                    "episode": label,
                    "base": entry.base,
                    "model_name": model.name,
                    "selected_model": entry.selected_model,
                    "is_selected_base": entry.is_selected_base,
                    "bracketing": entry.bracketing,
                    "delta_cstat": entry.delta_cstat,
                    "kT_keV": entry.kT_keV,
                    "e_min_keV": E_MIN_KEV,
                    "e_max_keV": E_MAX_KEV,
                    "z_rest": z_rest,
                }
                for column, z in (("f_bb", 0.0), ("f_bb_rest", z_rest)):
                    values = fraction(model.name, samples, z=z)
                    values = values[np.isfinite(values) & (values > 0) & (values < 1)]
                    low, mid, high = np.percentile(values, PERCENTILES)
                    row[column] = mid
                    row[f"{column}_err_lower"] = mid - low
                    row[f"{column}_err_upper"] = high - mid
                row["n_samples"] = N_SAMPLES
                row["seed"] = SEED
                rows.append(row)
    table = pd.DataFrame(rows)
    return add_shifts(table)


def add_shifts(table):
    """Shift of f_BB relative to the selected base's own f_BB, in units of the two quoted errors added in quadrature.

    The error of one value is the mean of its lower and upper errors (symmetric approximation, stated in the note).
    Rows without a detection under the selected base have no reference and get NaN.
    """
    table = table.copy()
    for column in ("f_bb", "f_bb_rest"):
        sigma = 0.5 * (table[f"{column}_err_lower"] + table[f"{column}_err_upper"])
        shift_abs, shift_sigma = [], []
        for _, row in table.iterrows():
            ref = table[(table.grb_name == row.grb_name) & (table.episode == row.episode) & table.is_selected_base]
            if ref.empty or row.is_selected_base:
                shift_abs.append(np.nan)
                shift_sigma.append(np.nan)
                continue
            ref_value, ref_sigma = ref[column].iloc[0], sigma[ref.index[0]]
            delta = row[column] - ref_value
            shift_abs.append(delta)
            shift_sigma.append(delta / np.hypot(ref_sigma, sigma[row.name]))
        table[f"{column}_shift_from_selected"] = shift_abs
        table[f"{column}_shift_in_sigma"] = shift_sigma
    return table


def consistency_check(flips):
    """The detection rules coded here must reproduce the pipeline's BEST classification under the selected base."""
    bad = flips[flips.pipeline_has_bb != flips.detected_under_selected_base]
    print(f"\nConsistency with the pipeline: {len(flips) - len(bad)} of {len(flips)} episodes agree.")
    if len(bad):
        print(bad[["grb_name", "episode", "selected_model", "detected_under_selected_base"]].to_string(index=False))


def main():
    root = find_project_root()
    _, _, grbs = prepare_grbs(grb_list=GRB_LIST, result_file=root / "results.json", get_best=False)[:3]

    cstat = pd.concat([cstat_table(short, grb) for short, grb in zip(GRB_LIST, grbs)], ignore_index=True)
    cstat.to_csv(HERE / "reference_continuum_cstat.csv", index=False)

    flips = flips_table(cstat)
    flips.to_csv(HERE / "reference_continuum_flips.csv", index=False)
    consistency_check(flips)
    pd.set_option("display.width", 250)
    print(flips.to_string(index=False))

    fbb = fbb_table(grbs, cstat)
    fbb.to_csv(HERE / "reference_continuum_fbb.csv", index=False)
    print(fbb[["grb_name", "episode", "base", "is_selected_base", "f_bb", "f_bb_shift_in_sigma", "f_bb_rest",
               "f_bb_rest_shift_in_sigma"]].to_string(index=False))


if __name__ == "__main__":
    main()
