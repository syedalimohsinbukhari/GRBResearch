r"""
Full-continuum opacity limits against the closed forms of Lithwick & Sari (2001), and an independent check
==========================================================================================================
Since 2026-11-26 the tabulated Gamma_min (Limits A and B) solve the optical-depth condition with the fitted non-thermal
continuum (``lorentz_factor.compute_gamma_min_full``, which interpolates a cumulative photon flux on a fixed grid):

    tau(Gamma) = (11/180) sigma_T d_L^2 F(> E_star) / (c^2 Gamma^4 t_v) = 1,
    E_an   = (Gamma m_e c^2 / (1+z))^2 / E_max     (Limit A)
    E_self =  Gamma m_e c^2 / (1+z)                (Limit B)

This script, for every episode and redshift of the result tables:

1. re-solves that condition by a second route (``brentq`` on a flux integral recomputed at each trial Gamma) and asserts
   that it agrees with the tabulated value;
2. evaluates the closed forms (their Table 2), which assume a single power law f_1 E^-alpha, and reports their ratio to
   the tabulated value;
3. reports where the closed form's assumption E_an > E_br (their section 2.2) holds, and checks E_an < E_max, which
   the derivation needs in either form.

Best-fit parameters only, hence no randomness and no seed. The blackbody is excluded, as in ``lorentz_factor.py``.

Outputs:
    opacity_validity.csv -- one row per episode per redshift

Run from this folder:  PYTHONPATH=../../src ../../.venv/bin/python opacity_validity_check.py
(after lorentz_factor.py, lorentz_factor_limit_b.py and the two redshift sweeps)
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq

from grb_research import find_project_root, prepare_grbs
from grb_research.grb_constants import model_n_pars
from grb_research.grb_enums import GRBModelsCombinations as gmC
from grb_research.grb_sed import MODEL_MAP

from lorentz_factor import (
    GRB_LIST,
    H0,
    OM0,
    SED_FUNCTIONS,
    compute_gamma_min,
    cosmo,
    episode_label,
)
from lorentz_factor_limit_b import compute_gamma_min_limit_b
from lorentz_factor_unknown_z import Z_VALUES

HERE = Path(__file__).resolve().parent

SIGMA_T = 6.6524587321e-25  # Thomson cross section [cm^2]
C_LIGHT = 2.99792458e10  # speed of light [cm/s]
ME_C2_KEV = 511.0
# Upper end of the photon-flux integral [keV]. Every index here is below -2, so the flux above it is negligible.
E_TOP_KEV = 1.0e9
N_ENERGY = 4000
# Largest tolerated relative difference between the two solvers of the same condition.
SOLVER_TOLERANCE = 1.0e-4


def continuum(model, energy_kev):
    """Best-fit non-thermal photon spectrum [ph/cm^2/s/keV]; any blackbody component is dropped."""
    values = [p.value for p in model.parameters]
    key = gmC(model.name.lower())
    index, total = 0, np.zeros_like(energy_kev)
    for component in MODEL_MAP.get(key, (key,)):
        n_pars = model_n_pars[component]
        if component is not gmC.BB:
            total = total + SED_FUNCTIONS[component](energy_kev, *values[index : index + n_pars])
        index += n_pars
    return total


def spectral_break_kev(model):
    """Energy above which the continuum is its high-energy power law; NaN if it has no break."""
    p = {q.name: q.value for q in model.parameters}
    if "e_peak_band" in p:
        alpha, beta = p["index1_band"], p["index2_band"]
        return (alpha - beta) * p["e_peak_band"] / (alpha + 2.0)
    return p.get("e_break_sbpl", np.nan)


def solve_gamma(limit, spectrum, alpha, e_max_kev, t_v_s, z):
    """Gamma at which the optical depth is unity: root finding on a flux integral recomputed at every trial Gamma."""
    d_l = cosmo.luminosity_distance(z).cgs.value
    constant = (11.0 / 180.0) * SIGMA_T * d_l**2 / (C_LIGHT**2 * t_v_s)

    def target_energy(gamma):
        if limit == "A":
            return (gamma * ME_C2_KEV / (1 + z)) ** 2 / e_max_kev
        return gamma * ME_C2_KEV / (1 + z)

    def log_tau(log_gamma):
        energy = np.logspace(np.log10(target_energy(10**log_gamma)), np.log10(E_TOP_KEV), N_ENERGY)
        integrand = spectrum(energy) * energy
        flux = np.trapezoid(integrand, np.log(energy)) + integrand[-1] / (alpha - 1.0)  # plus the tail above the top
        return np.log10(constant * flux) - 4.0 * log_gamma

    # Upper bracket: the Gamma at which the target energy reaches 1 % of the top of the integral.
    if limit == "A":
        upper = np.log10(np.sqrt(0.01 * E_TOP_KEV * e_max_kev) * (1 + z) / ME_C2_KEV)
    else:
        upper = np.log10(0.01 * E_TOP_KEV * (1 + z) / ME_C2_KEV)
    return 10 ** brentq(log_tau, -0.5, upper, xtol=1e-8)


def tabulated_limits():
    """{(grb, episode): [(z, E_max [keV], t_v [s], f_1, alpha, Gamma_A, Gamma_B)]} from the four result CSVs."""
    out = {}
    fixed = pd.read_csv(HERE / "lorentz_results.csv").merge(
        pd.read_csv(HERE / "lorentz_results_limit_b.csv")[["GRB", "episode", "Gamma_min_B"]], on=["GRB", "episode"]
    )
    for r in fixed.dropna(subset=["Gamma_min"]).itertuples():
        out[(r.GRB, r.episode)] = [
            (r.z, r.E_max_MeV * 1000, r.t_v_s, r.f_1, r.alpha_LS, r.Gamma_min, r.Gamma_min_B)
        ]
    sweep_a = pd.read_csv(HERE / "lorentz_results_unknown_z.csv")
    sweep_b = pd.read_csv(HERE / "lorentz_results_limit_b_unknown_z.csv").set_index(["GRB", "episode"])
    for _, r in sweep_a.dropna(subset=["alpha_LS"]).iterrows():
        b = sweep_b.loc[(r.GRB, r.episode)]
        out[(r.GRB, r.episode)] = [
            (z, r.E_max_MeV * 1000, r.t_v_s, r.f_1, r.alpha_LS, r[f"Gamma_min_A_z{z}"], b[f"Gamma_min_B_z{z}"])
            for z in Z_VALUES
        ]
    return out


def main():
    """Evaluate the validity conditions and the full-continuum limit for every tabulated episode and redshift."""
    *_, grb_objects, _ = prepare_grbs(grb_list=GRB_LIST, result_file=find_project_root() / "results.json", get_best=True)
    limits = tabulated_limits()

    rows, worst = [], 0.0
    for short_name, grb in zip(GRB_LIST, grb_objects):
        for model in grb.get_all_best_models():
            episode = episode_label(model.interval)
            key = (f"GRB{short_name}", episode)
            for z, e_max, t_v, f_1, alpha, gamma_a, gamma_b in limits.get(key, []):
                spectrum = lambda energy: continuum(model, energy)  # noqa: E731
                for limit, tabulated in (("A", gamma_a), ("B", gamma_b)):
                    worst = max(worst, abs(solve_gamma(limit, spectrum, alpha, e_max, t_v, z) / tabulated - 1))
                power_law_a = compute_gamma_min(alpha, f_1, e_max / 1000.0, t_v, z)[0]
                power_law_b = compute_gamma_min_limit_b(alpha, f_1, t_v, z)[0]
                break_kev = spectral_break_kev(model)
                partner = (gamma_a * ME_C2_KEV / (1 + z)) ** 2 / e_max
                rows.append(
                    {
                        "GRB": key[0],
                        "episode": episode,
                        "model": model.name,
                        "z": float(z),
                        "H0": H0,
                        "Om0": OM0,
                        "E_max_keV": e_max,
                        "t_v_s": t_v,
                        "break_energy_keV": break_kev,
                        "partner_energy_keV": partner,
                        "partner_above_break": bool(not partner <= break_kev),
                        "partner_below_E_max": bool(partner < e_max),
                        "Gamma_min_A": gamma_a,
                        "Gamma_min_A_power_law": power_law_a,
                        "ratio_A_full_over_power_law": gamma_a / power_law_a,
                        "Gamma_min_B": gamma_b,
                        "Gamma_min_B_power_law": power_law_b,
                        "ratio_B_full_over_power_law": gamma_b / power_law_b,
                        "e_top_keV": E_TOP_KEV,
                    }
                )

    assert worst < SOLVER_TOLERANCE, f"the two solvers disagree: {worst:.2e}"
    frame = pd.DataFrame(rows)
    assert frame.partner_below_E_max.all(), "E_an >= E_max: the derivation does not apply"
    frame.to_csv(HERE / "opacity_validity.csv", index=False)

    print(f"two solvers of the tabulated condition: max |ratio - 1| = {worst:.2e} over {2 * len(frame)} values")
    print(f"{len(frame)} rows; partner below break: {int((~frame.partner_above_break).sum())}")
    print(frame[~frame.partner_above_break].groupby(["GRB", "episode"]).z.apply(list).to_string())
    columns = ["ratio_A_full_over_power_law", "ratio_B_full_over_power_law"]
    print(frame.groupby(["GRB", "episode"])[columns].agg(["min", "max"]).to_string())


if __name__ == "__main__":
    main()
