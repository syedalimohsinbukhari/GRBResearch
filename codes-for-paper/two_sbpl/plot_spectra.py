"""nu F_nu of all five episodes with the blackbody model, the free 2SBPL and the fixed-slope 2SBPL.

Example plot, not in the paper. Run: PYTHONPATH=src .venv/bin/python codes-for-paper/two_sbpl/plot_spectra.py
Output: example_plots/spectra_all_episodes.png and .pdf
"""

from matplotlib import pyplot as plt
from plot_utils_2sbpl import (
    BLUE,
    E_PLOT_KEV,
    GREY,
    ORANGE,
    RAW_DIRS,
    best_fit,
    best_one_break_bb,
    draw_points,
    load_results,
    nu_f_nu,
    save,
    total,
)

from grb_research.grb_constants import ANNOTATION_FONT_SIZE, FIGURE_SIZE_4x4, LABEL_FONT_SIZE, LINE_WIDTH


def spectra_figure(df):
    """All five episodes: blackbody model, free 2SBPL and fixed-slope 2SBPL."""
    fig, axes = plt.subplots(2, 3, figsize=FIGURE_SIZE_4x4)
    for ax, episode in zip(axes.flat, RAW_DIRS):
        grb_name, label = episode.split()
        free = best_fit(grb_name, label, "2SBPL", df)
        sync = best_fit(grb_name, label, "2SBPLsync", df)
        bb_label, bb_fit = best_one_break_bb(episode)
        y = draw_points(ax, free)
        for fit, name, color, style in (
            (sync, r"2SBPL, slopes fixed at $-2/3$, $-3/2$", GREY, "--"),
            (bb_fit, "Band+BB or SBPL+BB (lower C-stat)", ORANGE, "-"),
            (free, "2SBPL, free slopes", BLUE, "-"),
        ):
            ax.plot(E_PLOT_KEV, nu_f_nu(E_PLOT_KEV, total(fit, E_PLOT_KEV)), style, color=color, lw=LINE_WIDTH,
                    label=name)
        ax.set(xscale="log", yscale="log", xlim=(8, 4e4), ylim=(y.min() / 2, y.max() * 2),
               xlabel="Energy [keV]", ylabel=r"$\nu F_\nu$ [erg cm$^{-2}$ s$^{-1}$]")
        ax.set_title(f"{episode}\n", pad=4)
        ax.text(0.5, 1.02, f"C-stat: {bb_label} {bb_fit['c_stat']:.1f}, 2SBPL {free['c_stat']:.1f} (free), "
                f"{sync['c_stat']:.1f} (fixed)", transform=ax.transAxes, ha="center", va="bottom",
                fontsize=ANNOTATION_FONT_SIZE)
        handles = ax.get_legend_handles_labels()
    axes.flat[-1].axis("off")
    axes.flat[-1].legend(*handles, loc="center", frameon=False, fontsize=LABEL_FONT_SIZE)
    fig.tight_layout()
    save(fig, "spectra_all_episodes")


if __name__ == "__main__":
    spectra_figure(load_results())
