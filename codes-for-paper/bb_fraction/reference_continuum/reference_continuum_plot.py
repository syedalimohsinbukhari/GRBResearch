r"""
f_BB under each base continuum -- figure for the reference-continuum experiment (EXPERIMENT)
=============================================================================================
One panel per burst. x: episode, in the order of ``reference_continuum.py``; y: observer-frame f_BB (1 keV - 10 MeV)
with its 16-84% Monte Carlo interval, for every base continuum under which the episode's blackbody extension is
detected by the paper's rule (SAFE models, Delta C-stat >= 28.74, kT >= 15 keV).

Marker shape gives the base: Band circle, SBPL square, CPL triangle (the flagged bracketing case, drawn fainter).
All markers are hollow, the project convention for BB-augmented models.
A black ring marks the base the paper selected.
Episodes whose detection differs between Band and SBPL are shaded.
An episode with no marker has no blackbody detection under any base.

This script computes nothing: it reads ``reference_continuum_fbb.csv`` and ``reference_continuum_flips.csv``.

Outputs:
    reference_continuum_fbb.png
    reference_continuum_fbb.pdf

Run from this folder:  PYTHONPATH=../../../src ../../../.venv/bin/python reference_continuum_plot.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.lines as mlines
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from grb_research import GRBPlotStyle, update_style
from grb_research.grb_constants import LEGEND_FONT_SIZE, LINE_WIDTH, MARKER_SIZE, SAVE_DPI

HERE = Path(__file__).resolve().parent

GRB_LIST = ["GRB080916C", "GRB131014A", "GRB140206B", "GRB231129C"]

BASE_MARKERS = {"BAND": "o", "SBPL": "s", "CPL": "^"}
BASE_LABELS = {"BAND": "BAND+BB", "SBPL": "SBPL+BB", "CPL": "CPL+BB (bracketing)"}
# Horizontal offset of each base within an episode slot, so the three never overlap.
BASE_OFFSETS = {"BAND": -0.22, "SBPL": 0.0, "CPL": 0.22}
BRACKETING_ALPHA = 0.45
BRACKETED = {"CPL"}

MARKER_EDGE_WIDTH = 1.4  # same named constant as bb_flux_fraction.py (not in grb_constants)
RING_SCALE = 1.9  # size of the black ring marking the selected base, relative to the marker
CAPSIZE = 3
SHADE_COLOUR = "0.88"
LEGEND_HEADROOM = 0.03  # in f_BB units, above the highest error bar of any panel
LEGEND_STRIP = 0.06  # bottom fraction of the figure reserved for the shared legend


def main():
    update_style()
    fbb = pd.read_csv(HERE / "reference_continuum_fbb.csv")
    flips = pd.read_csv(HERE / "reference_continuum_flips.csv")

    fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 9))
    # Headroom above the highest error bar.
    y_top = np.ceil((fbb.f_bb + fbb.f_bb_err_upper).max() * 20.0) / 20.0 + LEGEND_HEADROOM

    for axis, grb in zip(axes.flatten(), GRB_LIST):
        colour = GRBPlotStyle.GRB_COLORS[grb]
        episodes = list(flips[flips.grb_name == grb].episode)
        position = {episode: i for i, episode in enumerate(episodes)}

        for episode in flips[(flips.grb_name == grb) & flips.flip_band_vs_sbpl].episode:
            axis.axvspan(position[episode] - 0.5, position[episode] + 0.5, color=SHADE_COLOUR, zorder=0)

        for row in fbb[fbb.grb_name == grb].itertuples():
            x = position[row.episode] + BASE_OFFSETS[row.base]
            if row.is_selected_base:
                axis.plot(
                    x, row.f_bb, marker="o", markersize=MARKER_SIZE * RING_SCALE, markerfacecolor="none",
                    markeredgecolor="k", markeredgewidth=LINE_WIDTH, linestyle="none", zorder=1,
                )
            axis.errorbar(
                x, row.f_bb, yerr=[[row.f_bb_err_lower], [row.f_bb_err_upper]],
                marker=BASE_MARKERS[row.base], markersize=MARKER_SIZE, color=colour, markerfacecolor="none",
                markeredgewidth=MARKER_EDGE_WIDTH, linestyle="none", capsize=CAPSIZE,
                alpha=BRACKETING_ALPHA if row.bracketing else 1.0, zorder=2,
            )

        axis.set_xticks(range(len(episodes)), episodes)
        axis.set_xlim(-0.6, len(episodes) - 0.4)
        axis.set_ylim(0, y_top)

        axis.set_title(grb)

    for axis in axes[1]:
        axis.set_xlabel("Episode")
    for axis in axes[:, 0]:
        axis.set_ylabel(r"$f_\mathrm{BB}$ (observer frame, 1 keV$-$10 MeV)")

    # One shared legend: marker colour is the burst (named in each panel title), so the handles are neutral grey.
    grey = "0.35"
    handles = [
        mlines.Line2D([], [], marker=BASE_MARKERS[b], color=grey, markerfacecolor="none",
                      markeredgewidth=MARKER_EDGE_WIDTH, markersize=MARKER_SIZE, linestyle="none",
                      alpha=BRACKETING_ALPHA if b in BRACKETED else 1.0, label=BASE_LABELS[b])
        for b in BASE_MARKERS
    ]
    handles.append(mlines.Line2D([], [], marker="o", color="k", markerfacecolor="none",
                                 markersize=MARKER_SIZE * RING_SCALE * 0.6, linestyle="none",
                                 label="Base selected in the paper"))
    handles.append(mpatches.Patch(color=SHADE_COLOUR, label="Detection differs, BAND vs SBPL"))
    fig.tight_layout(rect=(0, LEGEND_STRIP, 1, 1))
    fig.legend(handles=handles, loc="lower center", ncols=len(handles), fontsize=LEGEND_FONT_SIZE,
               bbox_to_anchor=(0.5, 0.0))
    for extension in ("pdf", "png"):
        fig.savefig(HERE / f"reference_continuum_fbb.{extension}", dpi=SAVE_DPI)
    plt.close(fig)


if __name__ == "__main__":
    main()
