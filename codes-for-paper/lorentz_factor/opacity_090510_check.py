"""Literature check, not used in the paper: the GRB090510 limits of Ackermann et al. 2010 (ApJ 716, 1178).

That paper's Gamma_min values (Table 2; spectra in Table 3) are reproduced by twice the exact angle-averaged
coefficient with the photons counted as flux x t_v, unlike the GRB080916C supplement, which uses the fluence of the
whole bin (opacity_abdo_comparison.py). The origin of the factor of two is not established. Prints only.

Table 3 prints the 0.8-0.9 s Band amplitudes (0.040, 0.028) in a column headed 10^-2; only 100 times those values
reproduces the published limit, so they are entered that way here.
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import brentq

from grb_research.grb_seds import band_function
from opacity_validity_check import C_LIGHT, ME_C2_KEV, SIGMA_T, cosmo

Z = 0.903


def svensson(beta):
    """Exact angle-averaged coefficient of an isotropic field (Hascoet et al. 2012, eq. 30)."""
    return 7 / (6 * (-beta) ** (5 / 3) * (1 - beta))


def high_energy(amp, e_peak, alpha, beta):
    """High-energy power law of a Band function, extrapolated to all energies."""
    norm = float(band_function(np.array([1.0e7]), amp, e_peak, alpha, beta)[0])
    return lambda energy: norm * (energy / 1.0e7) ** beta, beta


def power_law(amp_at_1gev, index):
    return lambda energy: amp_at_1gev * (energy / 1.0e6) ** index, index


def gamma_min(components, e_max_kev, t_v_s, boost):
    """Gamma at tau = 1, summed over spectral components."""
    d_l = cosmo.luminosity_distance(Z).cgs.value

    def log_tau(log_gamma):
        gamma = 10**log_gamma
        e_an = (gamma * ME_C2_KEV / (1 + Z)) ** 2 / e_max_kev
        density = sum(svensson(beta) * e_an * phi(e_an) for phi, beta in components)
        return np.log10(SIGMA_T * d_l**2 * density * boost / (C_LIGHT**2 * t_v_s)) - 4 * log_gamma

    return 10 ** brentq(log_tau, 1.0, 4.5)


# label, E_max [keV], t_v [s], spectral components, published Gamma_min
CASES = [
    ("0.6-0.8 Band+PL", 3.4e6, 0.014, [high_energy(2.984e-2, 5102, -0.48, -3.09), power_law(1.862e-9, -1.66)], 951),
    ("0.6-0.8 PL", 3.4e6, 0.014, [power_law(1.862e-9, -1.66)], 703),
    ("0.8-0.9 Band", 30.5e6, 0.012, [high_energy(0.040, 1414, -1.00, -1.85)], 1324),
    ("0.8-0.9 Band+PL", 30.5e6, 0.012,
     [high_energy(0.028, 1894, -0.86, -3.09), power_law(6.439e-9, -1.54)], 1218),
    ("0.8-0.9 PL", 30.5e6, 0.012, [power_law(6.439e-9, -1.54)], 1083),
]


def main():
    for label, e_max, t_v, components, published in CASES:
        once, twice = (gamma_min(components, e_max, t_v, boost) for boost in (1.0, 2.0))
        print(f"{label:17s} exact {once:6.0f} | twice {twice:6.0f} | published {published:5d} "
              f"({100 * (twice / published - 1):+.1f}%)")


if __name__ == "__main__":
    main()
