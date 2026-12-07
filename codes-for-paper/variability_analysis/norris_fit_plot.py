r"""
Paper figure of the Norris-pulse fits, one panel per burst
==========================================================
Draws the fits that supply the measured variability timescales of the opacity limits. Nothing is refitted: the pulse
parameters are read from ``norris_fit_results_GRB*.csv`` (written by ``fitter_GRB*.py``),

    I(t) = A exp(2 sqrt(tau1 / tau2)) exp(-tau1 / (t - t_s) - (t - t_s) / tau2),    t > t_s    (Norris et al. 2005)

with A in counts/s, and the data are the background-subtracted 10-400 keV light curves summed over the NaI detectors, as
fitted. A pulse is highlighted if it gives the t_v of any episode (``t_v_source == "norris"`` in
``variability_timescales.csv``, which includes the episodes used only by the magnetisation bound); the dotted line of
the same colour marks the arrival of that episode's highest-energy LAT photon. The pulse of each episode is taken from
``lorentz_factor.NORRIS_TV``, and its t_v is asserted to equal the recorded one and that of the Lorentz-factor result
tables, so the figure cannot disagree with them. No randomness, hence no seed.

Outputs:
    norris_fits_all.png / .pdf

Run from this folder:  PYTHONPATH=../../src ../../.venv/bin/python norris_fit_plot.py
(after the four fitters and the two Lorentz-factor Limit A scripts)
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
LORENTZ_DIR = HERE.parent / "lorentz_factor"
# lorentz_factor.py is a script folder, not a package; the photon-to-pulse rule is shared rather than copied.
sys.path.insert(0, str(LORENTZ_DIR))

from lorentz_factor import NORRIS_TV  # noqa: E402
from norris_fit import norris_pulse  # noqa: E402
from shared_utilities import get_summed_lc  # noqa: E402

from grb_research import (  # noqa: E402
    LABEL_FONT_SIZE,
    LEGEND_FONT_SIZE,
    LINE_WIDTH,
    SAVE_DPI,
    find_project_root,
    prepare_grbs,
    update_style,
)

GRB_LIST = ["080916C", "131014A", "140206B", "231129C"]
LC_FOLDERS = {
    "080916C": "GRB080916009",
    "131014A": "GRB131014215",
    "140206B": "GRB140206275",
    "231129C": "GRB231129779",
}
TIMESCALES_FILE = "variability_timescales.csv"
RESULT_FILES = ("lorentz_results.csv", "lorentz_results_unknown_z.csv")

FIGURE_SIZE = (11.5, 8.5)
COUNT_RATE_UNIT = 1.0e3  # counts/s per axis unit
PULSE_COLOURS = ("C1", "C3", "C2", "C4", "C0")
DATA_COLOUR = "0.68"
OTHER_PULSE_COLOUR = "0.25"
# Fraction of the plotted time span added on each side, and headroom above the data for the legend.
TIME_PAD_FRACTION = 0.04
HEADROOM = 1.35
N_MODEL_POINTS = 6000
# A single pulse is drawn only where it exceeds this fraction of its own peak, so that the pulses do not pile up on the
# zero line. The total fit is drawn everywhere.
PULSE_DRAW_FRACTION = 0.005


def timescale_pulses(short_name):
    """{pulse_index: [(episode, photon arrival [s])]} for the episodes whose recorded t_v is a pulse measurement."""
    record = pd.read_csv(LORENTZ_DIR / TIMESCALES_FILE)
    rows = record[(record.grb_name == f"GRB{short_name}") & (record.t_v_source == "norris")]
    assert not rows.empty, f"no pulse-based t_v for GRB{short_name}"
    # The Limit A result tables cover subsets of the episodes and must agree with the record wherever they overlap.
    tables = pd.concat([pd.read_csv(LORENTZ_DIR / name) for name in RESULT_FILES])
    tables = tables[tables.GRB == f"GRB{short_name}"]
    used = {}
    for row in rows.itertuples():
        assigned = NORRIS_TV[(short_name, row.episode)]
        assert np.isclose(assigned["t_v_s"], row.t_v_s), f"{short_name} {row.episode}: t_v differs from the record"
        tabulated = tables[tables.episode == row.episode]
        assert np.allclose(tabulated.t_v_s, row.t_v_s) and np.allclose(tabulated.t_arr_s, row.lat_t_arr_s), (
            f"{short_name} {row.episode}: a result table disagrees on t_v or the photon arrival"
        )
        used.setdefault(assigned["pulse_index"], []).append((row.episode, row.lat_t_arr_s))
    assert len(used) <= len(PULSE_COLOURS), f"GRB{short_name}: more highlighted pulses than colours"
    return used


def plot_burst(axis, short_name, intervals):
    """One panel: data, total model, pulses, and the photon arrivals of the pulses that supply a t_v."""
    time, rate, _ = get_summed_lc(find_project_root() / "light_curves" / LC_FOLDERS[short_name])
    fits = pd.read_csv(HERE / f"norris_fit_results_GRB{short_name}.csv")
    pulses = fits.drop_duplicates("pulse_index").set_index("pulse_index").sort_index()
    assert len(pulses) == pulses.n_pulses_total.iloc[0], f"GRB{short_name}: not every fitted pulse is in the CSV"

    start = min(0.0, min(i.start for i in intervals))
    stop = max(i.end for i in intervals)
    pad = TIME_PAD_FRACTION * (stop - start)
    window = (time >= start - pad) & (time <= stop + pad)
    grid = np.linspace(start - pad, stop + pad, N_MODEL_POINTS)

    curves = {j: norris_pulse(grid, (p.A_cts_per_s, p.t_s, p.tau1, p.tau2)) for j, p in pulses.iterrows()}
    axis.plot(time[window], rate[window] / COUNT_RATE_UNIT, color=DATA_COLOUR, lw=0.6 * LINE_WIDTH)
    used = timescale_pulses(short_name)
    handles = []
    drawn = {j: np.where(c >= PULSE_DRAW_FRACTION * c.max(), c, np.nan) for j, c in curves.items()}
    for index, curve in drawn.items():
        if index not in used:
            axis.plot(grid, curve / COUNT_RATE_UNIT, color=OTHER_PULSE_COLOUR, ls="--", lw=LINE_WIDTH)
    for colour, index in zip(PULSE_COLOURS, sorted(used)):
        episodes = ", ".join(episode for episode, _ in used[index])
        (line,) = axis.plot(grid, drawn[index] / COUNT_RATE_UNIT, color=colour, lw=1.8 * LINE_WIDTH,
                            label=f"Pulse {index}: {episodes}")
        handles.append(line)
        for arrival in sorted({t for _, t in used[index]}):
            axis.axvline(arrival, color=colour, ls=":", lw=1.5 * LINE_WIDTH)
    axis.plot(grid, sum(curves.values()) / COUNT_RATE_UNIT, color="k", lw=LINE_WIDTH)

    axis.set_xlim(start - pad, stop + pad)
    low = rate[window].min() / COUNT_RATE_UNIT
    axis.set_ylim(low, HEADROOM * rate[window].max() / COUNT_RATE_UNIT)
    axis.legend(handles=handles, title=f"GRB{short_name}", loc="upper right", fontsize=LEGEND_FONT_SIZE,
                title_fontsize=LEGEND_FONT_SIZE, ncols=1)


def main():
    update_style()
    *_, grb_objects, _ = prepare_grbs(grb_list=GRB_LIST, result_file=find_project_root() / "results.json",
                                      get_best=True)
    figure, axes = plt.subplots(2, 2, figsize=FIGURE_SIZE, layout="constrained")
    for axis, short_name, grb in zip(axes.flat, GRB_LIST, grb_objects):
        plot_burst(axis, short_name, [m.interval for m in grb.get_all_best_models()])
    for axis in axes[1]:
        axis.set_xlabel(r"Time since $T_0$ [s]", fontsize=LABEL_FONT_SIZE)
    for axis in axes[:, 0]:
        axis.set_ylabel(r"Count rate [$10^{3}$ counts s$^{-1}$]", fontsize=LABEL_FONT_SIZE)

    shared = [
        Line2D([], [], color=DATA_COLOUR, lw=LINE_WIDTH, label="10-400 keV NaI"),
        Line2D([], [], color="k", lw=LINE_WIDTH, label="Total fit"),
        Line2D([], [], color=OTHER_PULSE_COLOUR, ls="--", lw=LINE_WIDTH, label="Other pulses"),
        Line2D([], [], color="0.25", ls=":", lw=1.5 * LINE_WIDTH, label="LAT photon arrival"),
    ]
    figure.legend(handles=shared, loc="outside upper center", ncols=len(shared), fontsize=LEGEND_FONT_SIZE)
    for extension in ("png", "pdf"):
        figure.savefig(HERE / f"norris_fits_all.{extension}", dpi=SAVE_DPI)
    plt.close(figure)
    print("wrote norris_fits_all.png / .pdf")


if __name__ == "__main__":
    main()
