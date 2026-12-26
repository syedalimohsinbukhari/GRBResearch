"""Shared code of the 2SBPL example plots (plot_*.py): model functions, .fit reader, binning, colours, saving.

Reads the RMFIT .fit files of this folder and the stored BAND_BB / SBPL_BB fits. Nothing is refitted and there is no
randomness. Every model curve is checked against the model values stored in its .fit file.

The points are RMFIT's unfolded points, which depend on the model used to unfold them. For display they are combined in
logarithmic energy bins over all detectors; the fits themselves use every channel.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits
from matplotlib import pyplot as plt

from grb_research import update_style
from grb_research.grb_constants import LINE_WIDTH, MARKER_SIZE, SAVE_DPI

HERE = Path(__file__).resolve().parent
WORK_ROOT = HERE.parents[1]
OUT = HERE / "example_plots"

KEV_TO_ERG = 1.602176634e-9
E_PLOT_KEV = np.logspace(np.log10(8), np.log10(4e4), 600)

# One colour per model in every figure; the fixed-slope 2SBPL is the grey reference.
BLUE, ORANGE, AQUA, GREY, INK = "#257de0", "#f47230", "#00b894", "#8a8a8a", "#191919"
POINT_SIZE = MARKER_SIZE / 2  # many binned points per panel, so half the shared size

RAW_DIRS = {
    "GRB080916C TR1": "GRB080916009/Ep1__1.280_4.864",
    "GRB131014A TR1": "GRB131014215/Ep1__0.960_2.432",
    "GRB131014A TR2": "GRB131014215/Ep2__2.432_4.160",
    "GRB140206B TR1": "GRB140206275/Ep1__7.488_11.072",
    "GRB231129C TR1": "GRB231129779/Ep1__0.384_3.136",
}


def band(energy, p):
    amp, e_peak, alpha, beta = p[:4]
    e_break = (alpha - beta) * e_peak / (2 + alpha)
    low = (energy / 100) ** alpha * np.exp(-(2 + alpha) * energy / e_peak)
    high = (e_break / 100) ** (alpha - beta) * np.exp(beta - alpha) * (energy / 100) ** beta
    return amp * np.where(energy < e_break, low, high)


def sbpl(energy, p):
    amp, pivot, index1, e_break, scale, index2 = p[:6]

    def exponent(e):
        q = np.log10(e / e_break) / scale
        return (index2 - index1) / 2 * scale * (np.logaddexp(q, -q) - np.log(2))

    return amp * (energy / pivot) ** ((index1 + index2) / 2) * 10 ** (exponent(energy) - exponent(pivot))


def two_sbpl(energy, p):
    """Ravasio et al. (2018); same formula as two_sbpl.c."""
    amp, alpha1, e_break, alpha2, e_peak, beta, n1, n2, pivot = p[:9]
    ln_ej = np.log(e_peak) + np.log(-(alpha2 + 2) / (beta + 2)) / ((beta - alpha2) * n2)

    def low(ln_e):
        x = n1 * (ln_e - np.log(e_break))
        return n2 / n1 * np.logaddexp(-alpha1 * x, -alpha2 * x)

    def log_shape(e):
        return -np.logaddexp(low(np.log(e)), -beta * n2 * (np.log(e) - ln_ej) + low(ln_ej)) / n2

    return amp * np.exp(log_shape(energy) - log_shape(pivot))


def blackbody(energy, p):
    return p[0] * energy**2 / np.expm1(np.minimum(energy / p[1], 700))


COMPONENTS = {
    "Band's GRB, Epeak": (band, 4),
    "Smoothly Broken Power Law": (sbpl, 6),
    "2SBPL (needs launcher)": (two_sbpl, 10),
    "Black Body": (blackbody, 2),
}


def read_fit(path):
    """Component functions, fitted channels and C-stat of a .fit file, with the curves checked against RMFIT's."""
    with fits.open(path) as hdus:
        header, data = hdus[2].header, hdus[2].data
        names = [header.comments[f"TTYPE{i + 2}"].split(":")[0] for i in range(header["N_PARAM"])]
        values = [float(data[f"PARAM{i}"][0][0]) for i in range(header["N_PARAM"])]
        c_stat = float(data["REDCHSQ"][0][1]) * int(data["CHSQDOF"][0])
        channels = []
        for row in hdus[1].data:
            n = row["CHANNUM"]
            good = row["PHTCNTS"][:n] > -9e36  # RMFIT writes -9.9e36 in channels that are not fitted
            edges = row["E_EDGES"].astype(float)
            channels.append(
                np.array([edges[:n], edges[1 : n + 1], row["PHTCNTS"][:n], row["PHTMODL"][:n], row["PHTERRS"][:n]])[
                    :, good
                ]
            )
    components = {}
    for name in dict.fromkeys(names):
        function, n_param = COMPONENTS[name]
        p = [v for v, owner in zip(values, names) if owner == name]
        if len(p) != n_param:
            raise ValueError(f"{path}: {name} has {len(p)} parameters, expected {n_param}")
        components[name] = lambda e, f=function, q=p: f(e, q)
    lo, hi, counts, model, error = np.concatenate(channels, axis=1).astype(float)

    nodes, weights = np.polynomial.legendre.leggauss(7)
    energy = (lo + hi)[:, None] / 2 + (hi - lo)[:, None] / 2 * nodes
    mine = sum(f(energy) for f in components.values()) @ weights / 2
    gbm = hi < 1e5
    worst = np.max(np.abs(mine[gbm] / model[gbm] - 1))
    print(f"{path.name:42s} C-stat {c_stat:8.2f}  largest curve deviation from RMFIT {worst:.1e}")
    if np.median(np.abs(mine / model - 1)) > 5e-3 or worst > 5e-2:
        raise ValueError(f"{path}: model curve does not reproduce RMFIT")
    return {"components": components, "c_stat": c_stat, "channels": (lo, hi, counts, model, error)}


def total(fit, energy):
    return sum(f(energy) for f in fit["components"].values())


def binned(fit, n_per_decade=9):
    """Inverse-variance mean of data/model in log bins: energy, ratio and its error."""
    lo, hi, counts, model, error = fit["channels"]
    centre = np.sqrt(np.maximum(lo, 1e-3) * hi)
    gbm = (hi < 1e5) & (error > 0)
    index = np.floor(np.log10(centre) * n_per_decade).astype(int)
    out = []
    for i in np.unique(index[gbm]):
        use = gbm & (index == i)
        weight = (model[use] / error[use]) ** 2
        ratio = np.sum(weight * counts[use] / model[use]) / weight.sum()
        out.append((np.exp(np.average(np.log(centre[use]), weights=weight)), ratio, weight.sum() ** -0.5))
    return np.array(out).T


def nu_f_nu(energy, flux):
    return energy**2 * flux * KEV_TO_ERG


def draw_points(ax, fit):
    energy, ratio, error = binned(fit)
    scale = nu_f_nu(energy, total(fit, energy))
    shown = ratio > error  # bins below 1 sigma are left out of the logarithmic panels, not out of the residuals
    ax.errorbar(energy[shown], (ratio * scale)[shown], (error * scale)[shown], fmt="o", ms=POINT_SIZE, color=INK,
                lw=LINE_WIDTH, zorder=4, label="Data (unfolded, binned)")
    return (ratio * scale)[shown]


def best_fit(grb_name, episode, model, df):
    rows = df[(df.grb_name == grb_name) & (df.episode == episode) & (df.model_name == model)]
    return read_fit(HERE / rows.loc[rows.c_stat.idxmin(), "source"])


def best_one_break_bb(episode):
    both = {label: read_fit(WORK_ROOT / RAW_DIRS[episode] / f"{model}.fit")
            for model, label in (("BAND_BB", "Band+BB"), ("SBPL_BB", "SBPL+BB"))}
    label = min(both, key=lambda k: both[k]["c_stat"])
    return label, both[label]


def save(fig, name):
    for suffix in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{suffix}", dpi=SAVE_DPI)
    plt.close(fig)


def load_results():
    """Apply the project style, make the output folder and read two_sbpl_results.csv."""
    update_style()
    OUT.mkdir(exist_ok=True)
    return pd.read_csv(HERE / "two_sbpl_results.csv")
