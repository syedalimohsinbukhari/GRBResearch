"""Created on Aug 22 14:47:37 2026"""

from pathlib import Path

import numpy as np

from grb_research import update_style, seed_from_name
from norris_fit import NorrisFitter
from shared_utilities import (
    initialize_work,
    grb_name_resolution,
    get_summed_lc,
    lat_details,
    save_data,
    get_pulse_summary,
    get_envelope_pulses,
    norris_plotter,
    grb140206B_bounds,
)

SEED = seed_from_name(__file__)
update_style()

GRB_NAME = "140206B"
FULL_NAME, GRB_PAPER_NAME = grb_name_resolution(grb_name=GRB_NAME)
GRB_PAPER_NAME = f"GRB{GRB_PAPER_NAME}"

ROOT = Path(__file__).resolve()
LAT_FITS = Path(__file__).parent / f"{GRB_PAPER_NAME}_lat.fits"

PROJECT_ROOT, LC_DIR, GRB_LC = initialize_work(root_path=ROOT, grb_full_name=FULL_NAME)
_, TIME, _ = grb140206B_bounds()

T05, T95, T0_MET_S = TIME

PHOTON_E_MIN_MEV = 100
PLOT_PAD_S = 25.0

t, (y, max_y_cps), dat_NaI = get_summed_lc(GRB_LC, norm=True)
t_min, t_max = float(np.min(t)), float(np.max(t))

fitter = NorrisFitter(x_values=t, y_values=y)

# (A_norm, t_s, tau1, tau2) per pulse; the fitted pulse each converges to, 2026-12-08 n0+n1 fit (variability_analysis.md,
# "GRB140206B n0+n1 refit: 8 pulses"). No t_s bounds: this p0 converges without them, and reproducibly.
p0 = [
    (0.18, -6e-4, 1e-4, 1.5),  # 1 precursor (peak ~0 s, tau1 ends on its 1e-4 floor; no episode)
    (0.4, 0.6, 28, 5),  # 2 TR2 broad (peak 12.8 s)
    (0.1, 11, 2, 1.9),  # 3 TR2 narrow (peak 13.9 s): TR2's t_v
    (0.1, 19, 4.48, 22),  # 4 long tail from 12 s (decay ~57 s): an envelope pulse, excluded from photon assignment
    (0.05, 23, 0.15, 2.17),  # 5 TR3 spike (peak 24.6 s): TR3's t_v
    (0.25, 26, 3, 4),  # 6 TR4 peak (30.2 s): TR4's t_v
    (0.08, 1.79, 1372, 0.968),  # 7 TR4 shoulder (38.6 s), seeded from the dynesty B7u best-fit sample
    (0.05, 57, 364, 11),  # 8 TR6 (peak 123 s): TR6's t_v
]

p0 = np.array(p0)
fitter.fit(p0=p0)
parameters = np.reshape(fitter.params, p0.shape)
n_pulses = parameters.shape[0]

photon_energy_MeV, photon_t_arr_s = lat_details(
    lat_fit_path=LAT_FITS, t0_met=T0_MET_S, min_photon_energy=PHOTON_E_MIN_MEV
)

envelope_pulses = get_envelope_pulses(
    fitter=fitter, parameters=parameters, n_pulses=n_pulses, grb_paper_name=GRB_PAPER_NAME, seed_number=SEED
)

photon_summary = get_pulse_summary(
    lat_t_arr=photon_t_arr_s,
    parameters=parameters,
    n_pulses=n_pulses,
    photon_energy=photon_energy_MeV,
    excluded_pulses=envelope_pulses,
)

save_data(
    fitter=fitter,
    parameters=parameters,
    grb_paper_name=GRB_PAPER_NAME,
    t_range=(t_min, t_max),
    max_y_cps=max_y_cps,
    photon_summary=photon_summary,
    n_pulses=n_pulses,
    seed_number=SEED,
    envelope_pulses=envelope_pulses,
)

SAVE_NAME = f"norris_fitted_{GRB_PAPER_NAME}"

norris_plotter(
    fitter=fitter,
    y_max=y.max(),
    nai_dat_files=dat_NaI,
    photon_t_arr_s=photon_t_arr_s,
    photon_energy=photon_energy_MeV,
    t05=T05,
    t95=T95,
    plot_pad=PLOT_PAD_S,
    save_name=SAVE_NAME,
)
