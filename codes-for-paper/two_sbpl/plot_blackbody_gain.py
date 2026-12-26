"""C-stat gain from adding a blackbody to a one-break continuum and to the free 2SBPL, for all five episodes.

Example plot, not in the paper. Run: PYTHONPATH=src .venv/bin/python codes-for-paper/two_sbpl/plot_blackbody_gain.py
Output: example_plots/blackbody_gain (log axis) and blackbody_gain_linear, .png and .pdf
"""

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt

from plot_utils_2sbpl import BLUE, INK, ORANGE, OUT, load_results

from grb_research.grb_constants import ANNOTATION_FONT_SIZE, DEFAULT_FIGURE_SIZE, LINE_WIDTH, MARKER_SIZE
from grb_research.grb_utils import save_fig

THRESHOLD = 28.74  # C-stat gain for a blackbody (two extra parameters), section 4 of the paper


def gain_figure(df, x_scale, name):
    """C-stat gain from adding a blackbody to a one-break continuum and to the free 2SBPL."""
    c_stat = df.groupby(["grb_name", "episode", "model_name"]).c_stat.min().unstack()
    status = df.loc[df.groupby(["grb_name", "episode", "model_name"]).c_stat.idxmin()]
    status = status.set_index(["grb_name", "episode", "model_name"]).status.unstack()["2SBPL_BB"]
    # The paper's stepwise rule: take the better one-break continuum, then test only its own blackbody extension.
    one_break = (c_stat["BAND"] - c_stat["BAND_BB"]).where(
        c_stat["BAND"] < c_stat["SBPL"], c_stat["SBPL"] - c_stat["SBPL_BB"]
    )
    two_breaks = c_stat["2SBPL"] - c_stat["2SBPL_BB"]
    fig, ax = plt.subplots(figsize=DEFAULT_FIGURE_SIZE)
    rows = np.arange(len(c_stat))[::-1]
    ax.hlines(rows, two_breaks, one_break, color="#c2c2c2", lw=LINE_WIDTH, zorder=1)
    ax.scatter(one_break, rows, s=MARKER_SIZE**2, color=ORANGE, zorder=3, label="BASE+BB")
    safe = (status == "SAFE").to_numpy()
    ax.scatter(two_breaks[safe], rows[safe], s=MARKER_SIZE**2, marker="s", color=BLUE, zorder=3, label="2SBPL+BB")
    ax.scatter(two_breaks[~safe], rows[~safe], s=MARKER_SIZE**2, marker="s", facecolor="white", edgecolor=BLUE,
               linewidth=LINE_WIDTH, zorder=3, label="2SBPL+BB (UNSAFE)")
    for row, a, b in zip(rows, one_break, two_breaks):
        for value, offset in ((a, 9), (b, -16)):
            ax.annotate(f"{value:.1f}", (value, row), (0, offset), textcoords="offset points", ha="center",
                        fontsize=ANNOTATION_FONT_SIZE, bbox=dict(facecolor="white", edgecolor="none", pad=1))
    ax.axvline(THRESHOLD, color=INK, ls="--", lw=LINE_WIDTH, label=f"Threshold ({THRESHOLD:.2f})")
    ax.set(xscale=x_scale,
           xlim=(1.4, 300) if x_scale == "log" else (-5, 180),
           ylim=(-0.6, len(rows) - 0.3),
           xlabel=r"$\Delta$C-stat from adding a blackbody")
    ax.set_yticks(rows, [f"{g}\n{e}" for g, e in c_stat.index])
    ax.tick_params(axis="y", which="minor", left=False, right=False)
    ax.grid(False, axis="y", which="both")
    ax.legend(loc="upper right")
    print(pd.DataFrame({"one_break": one_break, "two_breaks": two_breaks, "status": status}).round(2))
    save_fig(fig, OUT / name)


if __name__ == "__main__":
    results = load_results()
    gain_figure(results, "log", "blackbody_gain")
    gain_figure(results, "linear", "blackbody_gain_linear")
