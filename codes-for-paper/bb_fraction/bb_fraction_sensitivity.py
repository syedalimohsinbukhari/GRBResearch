r"""
Two sensitivity checks on f_BB quoted in the text of the blackbody-fraction subsection
=====================================================================================
1. Band dependence (best-fit parameters, no randomness): f_BB with the total flux integrated over the observer-frame
   1 keV - 10 MeV band of ``bb_flux_fraction.py`` and over 1 keV - 10 GeV, for every BB-inclusive BEST model.
   The blackbody flux is the same in both; only the non-thermal part of the total grows.
   The CSV also gives the implied wide/narrow ratios of the photospheric Gamma, r_ph and r_0.
2. Model dependence (Monte Carlo): f_BB of GRB231129C's BB-detected episodes with BAND_BB in place of the selected
   SBPL_BB, observer-frame and rest-frame at the fiducial z = 2, with the C-stat difference between the two models.

Outputs:
    bb_band_dependence.csv      -- one row per BB-inclusive BEST model
    bb_model_sensitivity.csv    -- one row per GRB231129C episode whose BEST model is SBPL_BB

Run from this folder:  PYTHONPATH=../../src ../../.venv/bin/python bb_fraction_sensitivity.py
"""

from __future__ import annotations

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

GRB_LIST = ["080916C", "131014A", "140206B", "231129C"]

# Observer-frame bands [keV]. The first is bb_flux_fraction.py's; the second extends it to the LAT energies.
E_MIN_KEV, E_MAX_KEV = 1.0, 1.0e4
E_MAX_WIDE_KEV = 1.0e7
# Grid points for the wide band: the same density per decade as N_GRID over the four decades of the narrow one.
N_GRID_WIDE = N_GRID * 7 // 4

MODEL_CHECK_GRB = "231129C"
SELECTED_MODEL, ALTERNATIVE_MODEL = "SBPL_BB", "BAND_BB"
Z_FIDUCIAL = 2.0

PERCENTILES = (16.0, 50.0, 84.0)
SEED = seed_from_name(__file__)
rng = get_rng(seed=SEED)


def episode_label(interval):
    """Short episode label, e.g. T90, EX0, TR1 (copy of bb_flux_fraction.py's)."""
    kind = interval.kind.name
    if kind in ("TR", "SP"):
        return f"{kind}{interval.index}"
    return kind


def fraction(model_name, values, e_max_kev, n_grid, z=0.0):
    """f_BB per parameter set over [E_MIN_KEV, e_max_kev] divided by (1 + z)."""
    energy = np.logspace(np.log10(E_MIN_KEV), np.log10(e_max_kev), n_grid) / (1 + z)
    fluxes, total = component_energy_fluxes(model_name, values, energy)
    return fluxes[gmC.BB] / total


def band_dependence(grb_objects):
    """Best-fit f_BB in the two bands for every BB-inclusive BEST model."""
    rows = []
    for short_name, grb in zip(GRB_LIST, grb_objects):
        for model in grb.get_all_best_models():
            if "BB" not in model.name:
                continue
            values = np.array([p.value for p in model.parameters])
            narrow = float(fraction(model.name, values, E_MAX_KEV, N_GRID)[0])
            wide = float(fraction(model.name, values, E_MAX_WIDE_KEV, N_GRID_WIDE)[0])
            rows.append(
                {
                    "grb_name": f"GRB{short_name}",
                    "episode": episode_label(model.interval),
                    "model_name": model.name,
                    "frame": "observer",
                    "e_min_keV": E_MIN_KEV,
                    "e_max_keV": E_MAX_KEV,
                    "e_max_wide_keV": E_MAX_WIDE_KEV,
                    "f_bb_best_fit": narrow,
                    "f_bb_best_fit_wide": wide,
                    "relative_decrease": 1.0 - wide / narrow,
                    # Pe'er+07 at fixed blackbody flux: Gamma and r_ph ∝ F_total^(1/4), r_0 ∝ F_total^(-3/2),
                    # with F_total(wide) / F_total(narrow) = f_BB(narrow) / f_BB(wide).
                    "gamma_r_ph_ratio_wide_over_narrow": (narrow / wide) ** 0.25,
                    "r0_ratio_wide_over_narrow": (wide / narrow) ** 1.5,
                }
            )
    return pd.DataFrame(rows)


def model_sensitivity(grb):
    """MC f_BB with the alternative model, for each episode whose BEST model is the selected one."""
    rows = []
    for interval in grb.intervals:
        models = {m.name: m for m in interval.models}
        selected = models.get(SELECTED_MODEL)
        if selected is None or selected.status.name != "BEST":
            continue
        alternative = models[ALTERNATIVE_MODEL]
        samples = draw_model_samples(alternative, n_samples=N_SAMPLES, rng=rng)
        row = {
            "grb_name": f"GRB{MODEL_CHECK_GRB}",
            "episode": episode_label(selected.interval),
            "model_name": alternative.name,
            "selected_model": selected.name,
            "delta_cstat_selected_minus_alternative": float(selected.cstat - alternative.cstat),
            "cstat_band": float(models["BAND"].cstat),
            "cstat_sbpl": float(models["SBPL"].cstat),
            "e_min_keV": E_MIN_KEV,
            "e_max_keV": E_MAX_KEV,
            "z_rest": Z_FIDUCIAL,
        }
        for column, z in (("f_bb", 0.0), ("f_bb_rest", Z_FIDUCIAL)):
            values = fraction(alternative.name, samples, E_MAX_KEV, N_GRID, z=z)
            values = values[np.isfinite(values) & (values > 0) & (values < 1)]
            low, mid, high = np.percentile(values, PERCENTILES)
            row[column] = mid
            row[f"{column}_err_lower"] = mid - low
            row[f"{column}_err_upper"] = high - mid
        row["n_samples"] = N_SAMPLES
        row["seed"] = SEED
        rows.append(row)
    return pd.DataFrame(rows)


def main():
    root = find_project_root()
    results = root / "results.json"
    _, _, best_objects, _ = prepare_grbs(grb_list=GRB_LIST, result_file=results, get_best=True)
    bands = band_dependence(best_objects)
    bands.to_csv("bb_band_dependence.csv", index=False)
    print(bands.to_string(index=False))
    print(bands.groupby("grb_name").relative_decrease.agg(["min", "max"]))

    _, _, all_objects = prepare_grbs(grb_list=[MODEL_CHECK_GRB], result_file=results, get_best=False)
    models = model_sensitivity(all_objects[0])
    models.to_csv("bb_model_sensitivity.csv", index=False)
    print(models.T.to_string())


if __name__ == "__main__":
    main()
