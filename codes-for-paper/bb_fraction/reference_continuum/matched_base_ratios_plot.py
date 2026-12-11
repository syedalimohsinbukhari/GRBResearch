r"""
Matched-base thermal-fraction ratio -- figure (EXPERIMENT)
==========================================================
rho = f_BB(GRB231129C) / f_BB(GRB080916C) for each choice of base continuum, observer frame (left) and rest frame (right).

Floating bar: the range of rho over the detected episodes, rho_min to rho_max, as defined in section 5.5 of the paper
(minimum over maximum and maximum over minimum of the episode medians).
Markers: rho of the same episode in the two bursts (T90 circle, EX0 diamond, TR1 triangle), where both are detected.
Dotted horizontal lines: the paper's range, from each burst on its own selected base.
Dashed line: rho = 1, equal thermal fractions.

CPL is the flagged bracketing case (drawn fainter); it has one episode in common with GRB080916C.
The "BAND, +TR3" case adds GRB080916C TR3, which is thermal only under a Band base that fits worse than the selected one.

This script computes nothing: it reads ``matched_base_ratios.csv`` and ``matched_base_ratios_paired.csv``.

Outputs:
    matched_base_ratios.png
    matched_base_ratios.pdf

Run from this folder:  PYTHONPATH=../../../src ../../../.venv/bin/python matched_base_ratios_plot.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.lines as mlines
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import pandas as pd

from grb_research import GRBPlotStyle, update_style
from grb_research.grb_constants import LABEL_FONT_SIZE, LEGEND_FONT_SIZE, LINE_WIDTH, MARKER_SIZE, SAVE_DPI

HERE = Path(__file__).resolve().parent

COLOUR = GRBPlotStyle.GRB_COLORS["GRB231129C"]  # the numerator burst

# (label, base, paper_episodes_only) in plotting order.
CASES = [
    ("Selected base\nof each burst\n(paper)", "selected", True),
    ("SBPL", "SBPL", True),
    ("BAND", "BAND", True),
    ("BAND,\n+TR3", "BAND", False),
    ("CPL\n(bracketing)", "CPL", True),
]
EPISODE_MARKERS = {"T90": "o", "EX0": "D", "TR1": "^"}  # hollow throughout: all points are BB-augmented
EPISODE_OFFSETS = {"T90": -0.18, "EX0": 0.0, "TR1": 0.18}
FRAMES = {"observer": ("rho_min", "rho_max", "rho", r"$\rho$ (observer frame)"),
          "rest": ("rho_min", "rho_max", "rho_rest", r"$\rho_\mathrm{rest}$ (rest frame)")}

BAR_WIDTH = 0.55
BAR_ALPHA = 0.30
BRACKETING_ALPHA = 0.45
MARKER_EDGE_WIDTH = 1.4  # same named constant as bb_flux_fraction.py (not in grb_constants)
Y_TOP = 5.6


def main():
    update_style()
    ratios = pd.read_csv(HERE / "matched_base_ratios.csv")
    paired = pd.read_csv(HERE / "matched_base_ratios_paired.csv")

    fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(12, 5.2), sharey=True)
    for axis, (frame, (low, high, paired_column, label)) in zip(axes, FRAMES.items()):
        paper = ratios[(ratios.base == "selected") & (ratios.frame == frame)].iloc[0]
        for value in (paper[low], paper[high]):
            axis.axhline(value, color="k", linestyle=":", linewidth=LINE_WIDTH, zorder=0)
        axis.axhline(1.0, color="0.4", linestyle="--", linewidth=LINE_WIDTH, zorder=0)

        for x, (_, base, only) in enumerate(CASES):
            row = ratios[(ratios.base == base) & (ratios.paper_episodes_only == only) & (ratios.frame == frame)].iloc[0]
            alpha = BRACKETING_ALPHA if row.bracketing else 1.0
            axis.bar(x, row[high] - row[low], bottom=row[low], width=BAR_WIDTH, color=COLOUR,
                     alpha=BAR_ALPHA * (alpha if row.bracketing else 1.0), edgecolor=COLOUR, linewidth=LINE_WIDTH)
            if base == "BAND" and not only:
                # The paired points of the two BAND columns coincide; draw them once, in the paper-episodes column.
                continue
            for point in paired[paired.base == base].itertuples():
                axis.plot(x + EPISODE_OFFSETS[point.episode], getattr(point, paired_column),
                          marker=EPISODE_MARKERS[point.episode], markersize=MARKER_SIZE, color=COLOUR,
                          markerfacecolor="none", markeredgewidth=MARKER_EDGE_WIDTH, linestyle="none", alpha=alpha)

        axis.set_xticks(range(len(CASES)), [c[0] for c in CASES], fontsize=LEGEND_FONT_SIZE)
        axis.set_xlim(-0.6, len(CASES) - 0.4)
        axis.set_ylim(0, Y_TOP)
        axis.set_ylabel(label, fontsize=LABEL_FONT_SIZE)
        axis.set_xlabel("Base continuum used for both bursts")

    handles = [
        mpatches.Patch(facecolor=COLOUR, alpha=BAR_ALPHA, edgecolor=COLOUR,
                       label=r"Range of $\rho$ over the detected episodes"),
        *[mlines.Line2D([], [], marker=marker, color=COLOUR, markerfacecolor="none", markeredgewidth=MARKER_EDGE_WIDTH,
                        markersize=MARKER_SIZE, linestyle="none", label=f"{episode}, same episode in both bursts")
          for episode, marker in EPISODE_MARKERS.items()],
        mlines.Line2D([], [], color="k", linestyle=":", linewidth=LINE_WIDTH, label="Range in the paper"),
        mlines.Line2D([], [], color="0.4", linestyle="--", linewidth=LINE_WIDTH, label=r"$\rho=1$"),
    ]
    fig.tight_layout(rect=(0, 0.12, 1, 1))
    fig.legend(handles=handles, loc="lower center", ncols=3, fontsize=LEGEND_FONT_SIZE, bbox_to_anchor=(0.5, 0.0))
    for extension in ("pdf", "png"):
        fig.savefig(HERE / f"matched_base_ratios.{extension}", dpi=SAVE_DPI)
    plt.close(fig)


if __name__ == "__main__":
    main()
