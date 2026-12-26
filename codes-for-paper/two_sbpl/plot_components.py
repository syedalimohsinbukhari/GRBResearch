"""Components and residuals of the blackbody model, the free 2SBPL and the 2SBPL plus blackbody, one figure per episode.

Example plot, not in the paper. Run: PYTHONPATH=src .venv/bin/python codes-for-paper/two_sbpl/plot_components.py
Output: example_plots/components_<GRB>_<episode>.png and .pdf, for each entry of EPISODES.
"""

from matplotlib import pyplot as plt
from plot_utils_2sbpl import (
    AQUA,
    BLUE,
    E_PLOT_KEV,
    INK,
    ORANGE,
    POINT_SIZE,
    best_fit,
    best_one_break_bb,
    binned,
    draw_points,
    load_results,
    nu_f_nu,
    save,
    total,
)

from grb_research.grb_constants import FIGURE_SIZE_4x4, LINE_WIDTH

# Any of the keys of RAW_DIRS in plot_utils_2sbpl.py.
EPISODES = ("GRB131014A TR2", "GRB140206B TR1")


def components_figure(df, episode):
    """One episode: components and residuals of the blackbody model, the free 2SBPL and the 2SBPL plus blackbody."""
    grb_name, label = episode.split()
    bb_label, bb_fit = best_one_break_bb(episode)
    columns = (
        (bb_label, bb_fit, ORANGE),
        ("2SBPL", best_fit(grb_name, label, "2SBPL", df), BLUE),
        ("2SBPL+BB", best_fit(grb_name, label, "2SBPL_BB", df), AQUA),
    )
    fig, axes = plt.subplots(2, 3, figsize=FIGURE_SIZE_4x4, sharex=True, sharey="row",
                             gridspec_kw=dict(height_ratios=(3, 1.3), hspace=0.06, wspace=0.05))
    for (name, fit, color), top, bottom in zip(columns, *axes):
        y = draw_points(top, fit)
        top.plot(E_PLOT_KEV, nu_f_nu(E_PLOT_KEV, total(fit, E_PLOT_KEV)), color=color, lw=LINE_WIDTH,
                 label=f"{name} (total)")
        if len(fit["components"]) > 1:
            for component, function in fit["components"].items():
                is_bb = component == "Black Body"
                top.plot(E_PLOT_KEV, nu_f_nu(E_PLOT_KEV, function(E_PLOT_KEV)), ":" if is_bb else "--", color=color,
                         lw=LINE_WIDTH, label="Blackbody" if is_bb else "Continuum")
        top.set(xscale="log", yscale="log", xlim=(8, 4e4), ylim=(y.min() / 2, y.max() * 2),
                title=f"{name}: C-stat {fit['c_stat']:.1f}")
        top.legend(loc="upper left", bbox_to_anchor=(0, -0.62), frameon=False)
        energy, ratio, error = binned(fit)
        bottom.axhline(0, color=color, lw=LINE_WIDTH)
        bottom.errorbar(energy, (ratio - 1) / error, 1, fmt="o", ms=POINT_SIZE, color=INK, lw=LINE_WIDTH)
        bottom.set(xlabel="Energy [keV]")
    fig.suptitle(episode)
    axes[0, 0].set_ylabel(r"$\nu F_\nu$ [erg cm$^{-2}$ s$^{-1}$]")
    axes[1, 0].set_ylabel(r"(data $-$ model) / $\sigma$")
    save(fig, f"components_{episode.replace(' ', '_')}")


if __name__ == "__main__":
    results = load_results()
    for name in EPISODES:
        components_figure(results, name)
