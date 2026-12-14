"""
Side check of the stage 2 bound: can a pure fireball with eta < eta_* hide the photosphere?
==========================================================================================
``zhang_peer_suppression.py`` adopts the eta >= eta_* branch of Zhang & Pe'er (2009). Their eq. (3) gives the other
branch for a pure baryonic fireball (sigma = 0), eta < eta_*, where adiabatic cooling dims and cools the blackbody by
the same factor:

    q = (eta / eta_*)^(8/3),   L_th = q L_w,   kT_ob = q kT_max

For every episode without a blackbody this script finds, per Monte Carlo draw, the largest eta < eta_* at which that
blackbody lies at or below the best-fit spectrum across the test band (``eta_hide``). A pure fireball has eta >= Gamma,
so it is excluded on both branches when eta = eta_* already violates the spectrum and eta_hide < Gamma_min.

Draws, spectra, L_gamma and the blackbody are those of the production script (same functions, same seed), so only the
branch differs, and there is no seed_registry entry for this script. Section 5 of the paper quotes the result (outflow_composition.md §6.8).

Output: eta_branch_check.csv -- one row per episode per redshift, R_0 and test band.
"""

from __future__ import annotations

import itertools
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import zhang_peer_suppression as m  # noqa: E402
from grb_research.grb_constants import N_SAMPLES  # noqa: E402

L_BAND = "zp09"
# Descending grid in q = (eta / eta_*)^(8/3); 400 points over five decades is 2.9% in q, 1.1% in eta.
Q_GRID = np.logspace(0.0, -5.0, 400)
# The Gamma_min of the single-zone limit may be high by 2-3 (Hascoet et al. 2012), so it is also divided by this.
GAMMA_REDUCTION = 3.0
LORENTZ_DIR = HERE.parent / "lorentz_factor"


def largest_hidden_q(kt0, flux0, obs, energy):
    """Largest q in ``Q_GRID`` at which the blackbody (q F, q kT) lies at or below ``obs``, per draw.

    Also returns whether q = 1 (the eta >= eta_* blackbody) is already hidden.
    """
    q_hide = np.full(kt0.size, np.nan)
    open_draws = np.arange(kt0.size)
    for q in Q_GRID:
        model = m.blackbody_nufnu(energy[None, :], (q * kt0[open_draws])[:, None], (q * flux0[open_draws])[:, None])
        hidden = (model / obs[open_draws]).max(axis=1) <= 1.0
        q_hide[open_draws[hidden]] = q
        open_draws = open_draws[~hidden]
        if open_draws.size == 0:
            break
    if open_draws.size:
        raise RuntimeError(f"{open_draws.size} draws still above the spectrum at q = {Q_GRID[-1]:.0e}")
    return q_hide, q_hide == Q_GRID[0]


def gamma_min_table():
    """Limit A Gamma_min keyed by (burst, episode, z), including the four untabulated episodes."""
    table = {}
    measured = pd.read_csv(LORENTZ_DIR / "lorentz_results.csv")
    for row in measured.itertuples():
        table[(row.GRB, row.episode, 4.35)] = row.Gamma_min
    swept = pd.read_csv(LORENTZ_DIR / "lorentz_results_unknown_z.csv")
    for _, row in swept.iterrows():
        for z in m.Z_VALUES:
            value = row.get(f"Gamma_min_A_z{z:.0f}", np.nan)
            if np.isfinite(value):
                table[(row["GRB"], row["episode"], z)] = float(value)
    for row in pd.read_csv(LORENTZ_DIR / "gamma_min_untested.csv").itertuples():
        key = (row.GRB, row.episode, row.z)
        assert key not in table, f"{key} already has a tabulated limit"
        table[key] = row.Gamma_min
    return table


def solve_task(task):
    """One CSV row; module-level so that a worker process can run it."""
    grb_name, episode, model_name, samples, z, z_source, r0_cm, band_name, gamma_min = task
    band = m.COMPARISON_BANDS[band_name]

    l_gamma = m.isotropic_luminosity(model_name, samples, z, L_BAND)
    energy = np.logspace(*np.log10(band), m.N_COMPARE)
    obs = m.observed_nufnu(model_name, samples, energy)
    usable = np.isfinite(l_gamma) & (l_gamma > 0) & np.all(np.isfinite(obs) & (obs > 0), axis=1)
    l_gamma, obs = l_gamma[usable], obs[usable]

    kt0 = m.kt_max_kev(l_gamma, r0_cm, z)
    q_hide, hidden_at_one = largest_hidden_q(kt0, m.bolometric_flux(l_gamma, z), obs, energy)
    eta_s = m.eta_star(l_gamma, r0_cm)
    eta_hide = eta_s * q_hide ** (3.0 / 8.0)

    record = {
        "grb_name": grb_name,
        "episode": episode,
        "model_name": model_name,
        "z": float(z),
        "z_source": z_source,
        "H0": m.H0,
        "Om0": m.OM0,
        "r0_cm": r0_cm,
        "l_band": L_BAND,
        "band": band_name,
        "band_lo_keV": band[0],
        "band_hi_keV": band[1],
        "gamma_min": gamma_min,
        "eta_ge_eta_star_excluded_fraction": float(np.mean(~hidden_at_one)),
    }
    for column, values in (("eta_star", eta_s), ("eta_hide", eta_hide), ("kT_hide_keV", q_hide * kt0)):
        median, minus, plus = m.summarise(values)
        record.update({column: median, f"{column}_err_lower": minus, f"{column}_err_upper": plus})
    for label, floor in (("gamma_min", gamma_min), ("gamma_min_reduced", gamma_min / GAMMA_REDUCTION)):
        excluded = (~hidden_at_one) & (eta_hide < floor)
        record[f"pure_fireball_excluded_fraction_{label}"] = float(np.mean(excluded)) if np.isfinite(floor) else np.nan
    record["gamma_reduction"] = GAMMA_REDUCTION
    record["hidden_below_band_fraction"] = float(np.mean(m.BB_PEAK_X * q_hide * kt0 < band[0]))
    record["n_samples"] = N_SAMPLES
    record["seed"] = m.SEED
    return record


def validate_against_zhang_peer():
    """eq. (3) as coded reproduces their eta = 470, 200 temperatures (10, 1 keV), and both violate epoch b."""
    z = m.EPOCH_B_Z
    amp, e_peak, alpha, beta = (m.ABDO_EPOCH_B[k] for k in ("amp", "e_peak", "alpha", "beta"))
    values = np.array([[amp, e_peak, alpha, beta]])
    l_gamma = m.isotropic_luminosity("band", values, z, L_BAND)
    r0 = m.base_radius_cm(m.EPOCH_B_DT_OB_S, z)
    kt0 = m.kt_max_kev(l_gamma, r0, z)
    flux0 = m.bolometric_flux(l_gamma, z)

    print("Zhang & Pe'er check, epoch b of GRB080916C:")
    for eta, quoted_kt in ((470.0, 10.0), (200.0, 1.0)):
        q = (eta / m.EPOCH_B_ETA_STAR) ** (8.0 / 3.0)
        kt = q * m.EPOCH_B_KT_MAX_KEV
        assert abs(kt / quoted_kt - 1) < 0.10, f"eta = {eta:.0f} does not give {quoted_kt} keV"
        ratios = {}
        for name, band in m.COMPARISON_BANDS.items():
            energy = np.logspace(*np.log10(band), m.N_COMPARE)
            obs = m.observed_nufnu("band", values, energy)
            q_own = (eta / m.eta_star(l_gamma, r0)) ** (8.0 / 3.0)
            model = m.blackbody_nufnu(energy[None, :], (q_own * kt0)[:, None], (q_own * flux0)[:, None])
            ratios[name] = float((model / obs).max())
        print(f"  eta = {eta:.0f}: kT = {kt:.2f} keV (quoted {quoted_kt:.0f}); max blackbody / spectrum = "
              f"{ratios['fit']:.2f} (fit band), {ratios['extrapolated']:.2f} (extrapolated)")


def check_against_production(frame):
    """The q = 1 exclusion fraction must equal the production ``needs_suppression_fraction`` row for row."""
    keys = ["grb_name", "episode", "z", "r0_cm", "band"]
    production = pd.read_csv(HERE / "zhang_peer_suppression.csv")
    production = production[production.l_band == L_BAND]
    merged = frame.merge(production[keys + ["needs_suppression_fraction", "eta_star"]], on=keys, suffixes=("", "_prod"))
    assert len(merged) == len(frame) == len(production), "rows do not pair with the production CSV"
    difference = np.abs(merged.eta_ge_eta_star_excluded_fraction - merged.needs_suppression_fraction).max()
    eta_difference = np.abs(merged.eta_star / merged.eta_star_prod - 1).max()
    assert difference < 1e-12 and eta_difference < 1e-9, f"differs from production: {difference}, {eta_difference}"
    print(f"Matches production on all {len(merged)} rows (eta_* to {eta_difference:.1e}; q = 1 fractions identical)")


def main():
    """Validate, run every non-blackbody episode, write the CSV."""
    validate_against_zhang_peer()
    gamma = gamma_min_table()
    tasks = [
        (grb, episode, model, samples, z, z_source, r0, band, gamma.get((grb, episode, z), np.nan))
        for grb, episode, model, samples, z_grid, z_source in m.draw_episodes()
        for z, r0, band in itertools.product(z_grid, m.R0_VALUES_CM, m.COMPARISON_BANDS)
    ]
    with Pool(m.N_WORKERS) as pool:
        frame = pd.DataFrame(pool.map(solve_task, tasks))
    frame.to_csv(HERE / "eta_branch_check.csv", index=False)
    print(f"Saved: eta_branch_check.csv  ({len(frame)} rows)")
    check_against_production(frame)


if __name__ == "__main__":
    main()
