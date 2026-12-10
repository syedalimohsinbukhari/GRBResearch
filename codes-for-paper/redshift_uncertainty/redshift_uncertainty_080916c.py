"""Size of the redshift uncertainty of GRB080916C in every quantity that depends on z
==================================================================================
GRB080916C's redshift is photometric, z = 4.35 +/- 0.15 (Greiner et al. 2009, GROND).  The pipeline evaluates all
GRB080916C quantities at z = 4.35 and the paper says the redshift uncertainty is not propagated into their errors.
This script measures how large that omitted error is.

Method (see ``redshift_uncertainty.md``): each quantity is evaluated at the *best-fit* spectral parameters at
z - sigma_z, z and z + sigma_z with the pipeline's own functions, and the fractional change relative to z is reported
beside the statistical 1-sigma error already in the committed CSVs.  There is no Monte Carlo and so no seed: z enters
every quantity only through d_L and the (1+z) factors, nothing is refit, and a derivative at the best-fit point is what
the question asks for.

Quantities and where each is computed:
    E_iso               ``mc_e_iso_sampler`` (method=2, one "sample" = the best-fit parameters), as in amati_helpers.py
    f_BB (rest frame)   ``split_energy_flux`` on the rest-frame band shifted to observed energies, as in
                        bb_flux_fraction.py
    Gamma, r_0, r_ph    ``evaluate_at_redshift`` of pe_er_photosphere.py (Pe'er et al. 2007), at Y = 1
    Gamma_min (A, B)    ``compute_gamma_min_full`` of lorentz_factor.py, with each episode's E_max, t_v and alpha
                        read from the committed lorentz_results*.csv, so the episode selection is not re-derived here

Output: redshift_uncertainty_080916c.csv.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

from grb_research import (
    component_energy_fluxes,
    find_project_root,
    get_rng,
    mc_e_iso_sampler,
    prepare_grbs,
    seed_from_name,
)
from grb_research.grb_constants import N_GRID, kev_to_erg
from grb_research.grb_enums import GRBModelsCombinations as gmC

HERE = Path(__file__).resolve().parent
CODES = HERE.parent
# Cross-folder imports by sys.path, following the precedent of reconcile_tv.py and norris_fit_plot.py.
for folder in ("lorentz_factor", "photospheric_radius", "bb_fraction"):
    sys.path.insert(0, str(CODES / folder))

import bb_flux_fraction as bb  # noqa: E402
import lorentz_factor as lf  # noqa: E402
import pe_er_photosphere as pe  # noqa: E402

GRB = "080916C"
Z_NOMINAL = 4.35
SIGMA_Z = 0.15  # Greiner et al. 2009, photometric redshift of GRB080916C, symmetric
Z_SOURCE = "photometric"

# mc_e_iso_sampler requires an ``rng`` argument but draws nothing when ``samples`` is given; the generator is built
# the project's usual way so the call is the same as everywhere else.
RNG = get_rng(seed=seed_from_name(__file__))

PERCENT = 100.0


def episode_label(interval):
    """Short episode label, e.g. T90, EX0, TR1."""
    return lf.episode_label(interval)


def best_values(model):
    """Best-fit parameter values of a model, in its declaration order."""
    return np.array([p.value for p in model.parameters], dtype=float)


def e_iso(model, z):
    """E_iso [erg] at the best-fit parameters, the same call as ``amati_helpers`` with one parameter row."""
    out = mc_e_iso_sampler(model, z, n_samples=1, n_grid=N_GRID, method=2, samples=best_values(model)[None, :], rng=RNG)
    return float(np.asarray(out).ravel()[0])


def f_bb_rest(model, z):
    """Rest-frame f_BB: the rest-frame band evaluated at observed energies E_rest / (1 + z), as in bb_flux_fraction."""
    shift = np.log10(1.0 + z)
    energy = np.logspace(np.log10(bb.E_MIN_KEV_REST) - shift, np.log10(bb.E_MAX_KEV_REST) - shift, N_GRID)[None, :]
    flux_bb, flux_total = bb.split_energy_flux(model.name, best_values(model), energy)
    return float(np.ravel(flux_bb)[0] / np.ravel(flux_total)[0])


def photosphere(model, z):
    """(Gamma, r_0 [cm], r_ph [cm]) at Y = 1 and the best-fit parameters, as in pe_er_photosphere.py."""
    values = best_values(model)
    energy = np.logspace(np.log10(pe.E_MIN_KEV), np.log10(pe.E_MAX_KEV), N_GRID)
    fluxes, total = component_energy_fluxes(model.name, values[None, :], energy)
    flux_bb, flux_total = fluxes[gmC.BB] * kev_to_erg, total * kev_to_erg
    kt = np.array([values[[p.name for p in model.parameters].index("kt_bb")]])
    _, _, gamma, r_zero, r_ph, _, _ = pe.evaluate_at_redshift(flux_bb, flux_total, kt, z)
    return float(gamma[0]), float(r_zero[0]), float(r_ph[0])


def gamma_min(limit, model, row, z):
    """Limit A or B at the best-fit parameters, with the committed row's alpha, t_v and (Limit A) E_max."""
    e_max = row["E_max_MeV"] if limit == "A" else np.nan
    return float(
        np.ravel(
            lf.compute_gamma_min_full(limit, model.name, best_values(model), row["alpha_LS"], e_max, row["t_v_s"], z)
        )[0]
    )


def stat_error(frame, key, column, error_lower, error_upper):
    """(median, lower error, upper error) of one committed row, to express the statistical error as a fraction."""
    row = frame[key]
    return float(row[column].iloc[0]), float(row[error_lower].iloc[0]), float(row[error_upper].iloc[0])


def main():
    root = find_project_root()
    _, _, grb_objects, _ = prepare_grbs(grb_list=[GRB], result_file=root / "results.json", get_best=True)
    models = {episode_label(m.interval): m for m in grb_objects[0].get_all_best_models()}

    amati = pd.read_csv(CODES / "amati_relationship" / "amati_relationship.csv")
    fractions = pd.read_csv(CODES / "bb_fraction" / "bb_flux_fraction.csv")
    fireball = pd.read_csv(CODES / "photospheric_radius" / "pe_er_photosphere.csv")
    limit_a = pd.read_csv(CODES / "lorentz_factor" / "lorentz_results.csv")
    limit_b = pd.read_csv(CODES / "lorentz_factor" / "lorentz_results_limit_b.csv")

    z_grid = (Z_NOMINAL - SIGMA_Z, Z_NOMINAL, Z_NOMINAL + SIGMA_Z)
    rows = []
    store = {}  # (episode, quantity) -> the three values, for the thermal-to-limit ratios below

    def add(episode, quantity, unit, values, committed):
        """One output row: the three values, the fractional shifts, and the committed median and 1-sigma error."""
        low, mid, high = values
        store[(episode, quantity)] = values
        median, err_lo, err_hi = committed
        shift_low, shift_high = (low / mid - 1.0) * PERCENT, (high / mid - 1.0) * PERCENT
        rows.append(
            {
                "grb_name": f"GRB{GRB}",
                "episode": episode,
                "model_name": models[episode].name,
                "quantity": quantity,
                "unit": unit,
                "z": Z_NOMINAL,
                "z_err": SIGMA_Z,
                "z_source": Z_SOURCE,
                "H0": lf.H0,
                "Om0": lf.OM0,
                "method": "best-fit parameters, no Monte Carlo",
                "value_z_lower": low,
                "value_z_nominal": mid,
                "value_z_upper": high,
                "shift_lower_pct": shift_low,
                "shift_upper_pct": shift_high,
                "shift_max_abs_pct": max(abs(shift_low), abs(shift_high)),
                "stat_err_lower_pct": err_lo / median * PERCENT,
                "stat_err_upper_pct": err_hi / median * PERCENT,
                "committed_median": median,
                "nominal_vs_committed_pct": (mid / median - 1.0) * PERCENT,
            }
        )

    # E_iso: the Amati table lists every episode of the burst.
    for episode, model in models.items():
        key = (amati["GRBName"] == f"GRB{GRB}") & (amati["EpisodeName"] == episode)
        committed = stat_error(
            amati, key, "E_0_iso__1e+52_erg", "E_0_iso_err_lower__1e+52_erg", "E_0_iso_err_upper__1e+52_erg"
        )
        values = [e_iso(model, z) for z in z_grid]
        add(episode, "E_iso", "erg", values, tuple(v * 1e52 for v in committed))

    # Blackbody quantities exist for the blackbody-augmented episodes only.
    for episode, model in models.items():
        if "BB" not in model.name:
            continue
        key = (fractions["grb_name"] == f"GRB{GRB}") & (fractions["episode"] == episode)
        committed = stat_error(fractions, key, "f_bb_rest", "f_bb_rest_err_lower", "f_bb_rest_err_upper")
        add(episode, "f_BB_rest", "", [f_bb_rest(model, z) for z in z_grid], committed)

        results = [photosphere(model, z) for z in z_grid]
        key = (fireball["grb_name"] == f"GRB{GRB}") & (fireball["episode"] == episode)
        for index, (name, unit, column, lower, upper) in enumerate(
            [
                ("Gamma_thermal", "", "Gamma", "Gamma_err_lower", "Gamma_err_upper"),
                ("r_0", "cm", "r0_cm", "r0_err_lower_cm", "r0_err_upper_cm"),
                ("r_ph", "cm", "r_ph_cm", "r_ph_err_lower_cm", "r_ph_err_upper_cm"),
            ]
        ):
            add(episode, name, unit, [r[index] for r in results], stat_error(fireball, key, column, lower, upper))

    # Opacity limits: the episodes of the committed Limit A / Limit B tables.
    for limit, frame, column in (("A", limit_a, "Gamma_min"), ("B", limit_b, "Gamma_min_B")):
        for _, row in frame[frame["GRB"] == f"GRB{GRB}"].iterrows():
            episode = row["episode"]
            key = (frame["GRB"] == f"GRB{GRB}") & (frame["episode"] == episode)
            committed = stat_error(frame, key, column, f"{column}_err_lower", f"{column}_err_upper")
            add(
                episode,
                f"Gamma_min_{limit}",
                "",
                [gamma_min(limit, models[episode], row, z) for z in z_grid],
                committed,
            )

    # Thermal Gamma over each opacity limit, the comparison the paper draws; the committed tables give no error on a
    # ratio, so its statistical columns are empty.
    for episode, model in models.items():
        for limit in ("A", "B"):
            if (episode, "Gamma_thermal") in store and (episode, f"Gamma_min_{limit}") in store:
                thermal, bound = store[(episode, "Gamma_thermal")], store[(episode, f"Gamma_min_{limit}")]
                ratio = [t / g for t, g in zip(thermal, bound)]
                add(episode, f"Gamma_thermal_over_Gamma_min_{limit}", "", ratio, (np.nan, np.nan, np.nan))

    table = pd.DataFrame(rows)
    table.to_csv(HERE / "redshift_uncertainty_080916c.csv", index=False)

    table["stat_err_mean_pct"] = (table["stat_err_lower_pct"] + table["stat_err_upper_pct"]) / 2.0
    summary = table.groupby("quantity", sort=False).agg(
        shift_max_abs_pct=("shift_max_abs_pct", "max"),
        stat_err_min_pct=("stat_err_mean_pct", "min"),
        stat_err_max_pct=("stat_err_mean_pct", "max"),
        nominal_vs_committed_max_pct=("nominal_vs_committed_pct", lambda s: s.abs().max()),
    )
    print(summary.round(3).to_string())
    print(f"\nwrote {HERE / 'redshift_uncertainty_080916c.csv'} ({len(table)} rows)")


if __name__ == "__main__":
    main()
