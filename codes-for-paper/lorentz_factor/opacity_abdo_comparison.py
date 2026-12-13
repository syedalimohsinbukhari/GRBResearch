"""Why Limit A is lower than Abdo et al. (2009) for GRB080916C (lorentz_factor.md, section 25).

Their derivation (Science 323, 1688, supporting online material, eqs. 3-9) is, with the emission radius
R = c dt Gamma^2 / (1 + z),

    tau = sigma_T (d_L / (c dt))^2 E_c f(E_c) F(beta) (1+z)^(-2(beta+1)) Gamma^(2(beta-1))
          x (E_0 E_c / m_e^2 c^4)^(-beta-1),

where f is the *fluence* of the whole time bin, E_c the Band break energy, E_0 the high-energy photon and F(beta) the
exact angle-averaged cross-section integral (eq. 7). Their eq. 9 prints (1+z)^((beta+1)/(1-beta)); solving eq. 8 gives
(1+z)^((beta+1)/(beta-1)), and only the latter reproduces their published values.

The script applies, on their own Band fits, dt and photon energies, one difference from our equation at a time, then
evaluates our TR3 spectrum at their bin-d dt and photon energy. Project cosmology; no Monte Carlo.
Writes opacity_abdo_comparison.csv.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import quad

from grb_research import find_project_root, prepare_grbs
from grb_research.grb_seds import band_function
from lorentz_factor import H0, OM0, episode_label
from opacity_validity_check import C_LIGHT, ME_C2_KEV, SIGMA_T, continuum, cosmo, solve_gamma, tabulated_limits

HERE = Path(__file__).resolve().parent
Z = 4.35

# Abdo et al. 2009: Band fits from Table 1 of the paper (amp [ph/cm^2/s/keV], e_peak [keV], alpha, beta), bin edges [s];
# dt and photon energies from the caption of supplement Fig. S6 (13.2 GeV is the photon quoted in the paper);
# published Gamma_min from the paper's text.
ABDO_BINS = {
    "b": {"band": (35e-3, 1170, -1.02, -2.21), "edges_s": (3.58, 7.68), "dt_s": 2.0, "e_max_keV": 3.0e6,
          "published": 887},
    "d": {"band": (19.4e-3, 400, -0.92, -2.22), "edges_s": (15.87, 54.78), "dt_s": 20.0, "e_max_keV": 13.2e6,
          "published": 608},
}
# Our episode covering nearly the same interval as their bin d (15.04-55.30 s).
LIKE_FOR_LIKE = {"d": "TR3"}


def cross_section(y):
    """Pair-production cross-section in units of sigma_T (supplement eq. 5)."""
    return 3 / 16 * (1 - y**2) * ((3 - y**4) * np.log((1 + y) / (1 - y)) - 2 * y * (2 - y**2))


def f_beta(beta):
    """Supplement eq. 7."""
    return 4 / (1 - beta) * quad(lambda y: (1 - y**2) ** (-beta - 2) * cross_section(y) * y, 0, 1)[0]


def closed_form(coefficient, band, e_max_kev, dt_s, duration_s):
    """Gamma_min for the high-energy power law; `duration_s` sets how many target photons are counted."""
    _, e_peak, alpha, beta = band
    e_break = (alpha - beta) * e_peak / (2 + alpha)
    flux_at_break = float(band_function(np.array([e_break * (1 + 1e-9)]), *band)[0])
    d_l = cosmo.luminosity_distance(Z).cgs.value
    rhs = SIGMA_T * (d_l / (C_LIGHT * dt_s)) ** 2 * e_break * flux_at_break * duration_s * coefficient
    return (
        rhs ** (1 / (2 * (1 - beta)))
        * (1 + Z) ** ((beta + 1) / (beta - 1))
        * (e_max_kev * e_break / ME_C2_KEV**2) ** ((beta + 1) / (2 * (beta - 1)))
    )


def main():
    *_, grbs, _ = prepare_grbs(grb_list=["080916C"], result_file=find_project_root() / "results.json", get_best=True)
    models = {episode_label(m.interval): m for m in grbs[0].get_all_best_models()}
    limits = tabulated_limits()

    rows = []
    for name, b in ABDO_BINS.items():
        band, dt, e_max = b["band"], b["dt_s"], b["e_max_keV"]
        beta = band[3]
        bin_length = b["edges_s"][1] - b["edges_s"][0]
        lithwick_sari = -(11 / 180) / (1 + beta)
        ours = solve_gamma("A", lambda energy: band_function(energy, *band), -beta, e_max, dt, Z)
        row = {
            "GRB": "GRB080916C",
            "abdo_bin": name,
            "z": Z,
            "H0": H0,
            "Om0": OM0,
            "beta": beta,
            "dt_s": dt,
            "bin_length_s": bin_length,
            "E_max_keV": e_max,
            "Gamma_min_ours_full_continuum": ours,
            "Gamma_min_ours_power_law": closed_form(lithwick_sari, band, e_max, dt, dt),
            "Gamma_min_F_beta": closed_form(f_beta(beta), band, e_max, dt, dt),
            "Gamma_min_F_beta_bin_fluence": closed_form(f_beta(beta), band, e_max, dt, bin_length),
            "Gamma_min_published": b["published"],
            "our_episode": "",
            "Gamma_min_ours_episode_at_their_dt_and_photon": np.nan,
        }
        episode = LIKE_FOR_LIKE.get(name)
        if episode:
            model = models[episode]
            alpha_ls = limits[("GRB080916C", episode)][0][4]
            row["our_episode"] = episode
            row["Gamma_min_ours_episode_at_their_dt_and_photon"] = solve_gamma(
                "A", lambda energy: continuum(model, energy), alpha_ls, e_max, dt, Z
            )
        rows.append(row)

    table = pd.DataFrame(rows)
    table.to_csv(HERE / "opacity_abdo_comparison.csv", index=False)
    print(table.T.to_string(header=False))


if __name__ == "__main__":
    main()
