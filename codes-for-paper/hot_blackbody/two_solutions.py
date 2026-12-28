"""Both blackbody solutions of the selected model, for GRB231129C and GRB131014A (appendix table, REWRITE.md P3).

In the eight episodes with a selected blackbody, the selected BASE+BB model has two C-stat minima, one with a cooler and
one with a hotter blackbody. The selected solution is read from results.json and its f_BB from bb_flux_fraction.csv, so
both agree with the other tables. The other solution is read from the RMFIT ``.fit`` files kept in this folder.

f_BB of the other solution is the median of a seeded Monte Carlo over the same band as bb_flux_fraction.py. Its draws
have positive amplitudes, energies and kT, and beta < -2.05 for SBPL, as there; but alpha may be positive, because two
of these fits have alpha = +0.03 and the usual limit alpha < 0 would cut off most of their distribution.

Outputs: two_solutions.csv, two_solutions_table.tex. Run after bb_fraction/bb_flux_fraction.py.
Written 2026-12-28 (Claude, at the user's request).
"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits

from grb_research import component_energy_fluxes, find_project_root, get_rng, seed_from_name
from grb_research.grb_constants import N_GRID, N_SAMPLES, short_to_long
from grb_research.grb_enums import GRBModelsCombinations as gmC
from grb_research.safe_good_best import build_composite_schema
from grb_research.grb_fits_io import get_extra_values, read_cstat_from_fit, read_param_values_errors

HERE = Path(__file__).resolve().parent
ROOT = find_project_root()
E_MIN_KEV, E_MAX_KEV = 1.0, 1.0e4  # observer frame, as in bb_flux_fraction.py
SBPL_BETA_MAX = -2.05
SAFE_LIMIT, MARGINAL_LIMIT = 0.40, 0.50
SEED = seed_from_name(__file__)

GRB_TEX = {"131014A": r"\grbthirteentenfourteenA", "231129C": r"\grbtwentythreeeleventwentynineC"}
EPISODE_TEX = {"T90": r"\tnty"}
# (burst, episode): the fit that was not selected
OTHER = {
    ("131014A", "T90"): "GRB131014A_BAND_BB147_T90.fit",
    ("131014A", "EX0"): "GRB131014A_BAND_BB172_EX0.fit",
    ("131014A", "TR1"): "GRB131014A_BAND_BB174_TR1.fit",
    ("131014A", "TR2"): "cool_fits_backup/GRB131014A_TR2_SBPL_BB_cool.fit",
    ("131014A", "EX1"): "cool_fits_backup/GRB131014A_EX1_BAND_BB_cool.fit",
    ("231129C", "T90"): "cool_fits_backup/GRB231129C_T90_SBPL_BB_cool.fit",
    ("231129C", "EX0"): "cool_fits_backup/GRB231129C_EX0_SBPL_BB_cool.fit",
    ("231129C", "TR1"): "cool_fits_backup/GRB231129C_TR1_SBPL_BB_cool.fit",
}


def data_selection(path):
    """Files, intervals and channels of every detector, to check that two fits use the same data."""
    with fits.open(path) as hdus:
        return sorted((row["DATAFILE"].strip(), row["RSPFILE"].strip(), row["FIT_INT"].strip(), *row["FITCHAN"])
                      for row in hdus["DETECTOR DATA"].data)


def reliability(values, errors):
    """SAFE, MARGINAL or UNSAFE from the relative errors of the free parameters (section 4)."""
    ratios = np.array([abs(e / v) for v, e in zip(values, errors) if e != 0])
    if (ratios < SAFE_LIMIT).all():
        return "SAFE"
    return "MARGINAL" if (ratios >= SAFE_LIMIT).sum() == 1 and ratios.max() < MARGINAL_LIMIT else "UNSAFE"


def monte_carlo_fraction(model, names, values, covariance, rng):
    """Median f_BB and its 16/84 percentile errors."""
    column = {name: i for i, name in enumerate(names)}
    free_sign = [i for name, i in column.items() if name.startswith("index")]
    positive = [i for i in range(len(names)) if i not in free_sign]
    samples = np.empty((0, len(names)))
    while len(samples) < N_SAMPLES:
        draws = rng.multivariate_normal(values, covariance, N_SAMPLES)
        good = (draws[:, positive] > 0).all(axis=1)
        if model.startswith("SBPL"):
            good &= draws[:, column["index2_sbpl"]] < SBPL_BETA_MAX
        samples = np.vstack([samples, draws[good]])
    energy = np.logspace(np.log10(E_MIN_KEV), np.log10(E_MAX_KEV), N_GRID)
    fluxes, total = component_energy_fluxes(model, samples[:N_SAMPLES], energy)
    fractions = fluxes[gmC.BB] / total
    low, mid, high = np.percentile(fractions[(fractions > 0) & (fractions < 1)], (16.0, 50.0, 84.0))
    return mid, mid - low, high - mid


def row(burst, episode, model, selected, parameters, c_stat, dof, fraction):
    base = model.split("_")[0].lower()
    status = reliability(*zip(*parameters.values()))
    out = {"grb_name": f"GRB{burst}", "episode": episode, "model_name": model, "selected": selected}
    for name, key in (("kt_keV", "kt_bb"), ("alpha", f"index1_{base}"), ("beta", f"index2_{base}")):
        out[name], out[f"{name}_err"] = parameters[key]
    return out | {"c_stat": c_stat, "dof": int(dof), "status": status, "f_bb": fraction[0],
                  "f_bb_err_lower": fraction[1], "f_bb_err_upper": fraction[2], "n_samples": N_SAMPLES}


def collect():
    results = json.loads((ROOT / "results.json").read_text())
    stored = pd.read_csv(ROOT / "codes-for-paper/bb_fraction/bb_flux_fraction.csv")
    rng, rows = get_rng(seed=SEED), []
    for (burst, episode), name in OTHER.items():
        trigger = short_to_long[burst]
        key = next(k for k in results[trigger] if k.split()[0] == episode)
        model, best = next((m, v) for m, v in results[trigger][key].items() if v["_status"] == "BEST")
        if f"_{model}" not in name:
            raise ValueError(f"{name} is not a {model} fit, the model selected in {burst} {episode}")
        interval = "_".join(f"{float(t):.3f}" for t in key.split()[1].split("_")).replace("-", "m")
        (selected_fit,) = (ROOT / trigger).glob(f"Ep*__{interval}/{model}.fit")
        path = str(HERE / name)
        if data_selection(path) != data_selection(selected_fit):
            raise ValueError(f"{name} and {selected_fit} do not use the same data")

        parameters = {k: v for k, v in best.items() if k not in ("_status", "c-stat/dof", "covariance_matrix")}
        same = stored[(stored.grb_name == f"GRB{burst}") & (stored.episode == episode)].iloc[0]
        if same.model_name != model or not np.isclose(same.kt_bb_keV, parameters["kt_bb"][0], rtol=1e-6):
            raise ValueError(f"bb_flux_fraction.csv is older than results.json for {burst} {episode}")
        fraction = same.f_bb, same.f_bb_err_lower, same.f_bb_err_upper
        rows.append(row(burst, episode, model, True, parameters, *best["c-stat/dof"], fraction) | {"seed": same.seed})

        names = list(parameters)
        if len(names) != len(build_composite_schema(model)):
            raise ValueError(f"unexpected parameters in results.json for {model}: {names}")
        values, errors = read_param_values_errors(path=path, n_parameters=len(names))
        covariance = np.array(get_extra_values(path=path)[-1], dtype=float)
        c_stat, dof = read_cstat_from_fit(path=path)
        if c_stat <= best["c-stat/dof"][0]:
            raise ValueError(f"{name} has a lower C-stat than the selected fit")
        fraction = monte_carlo_fraction(model, names, np.array(values, float), (covariance + covariance.T) / 2, rng)
        other = dict(zip(names, zip(map(float, values), map(float, errors))))
        rows.append(row(burst, episode, model, False, other, float(c_stat), dof, fraction) | {"seed": SEED})
    df = pd.DataFrame(rows)
    df["delta_c_stat"] = df.c_stat - df.groupby(["grb_name", "episode"]).c_stat.transform("min")
    hotter = df.kt_keV == df.groupby(["grb_name", "episode"]).kt_keV.transform("max")
    df.insert(3, "solution", np.where(hotter, "hotter", "cooler"))
    return df.sort_values(["grb_name"], kind="stable")


def table(df):
    lines = [
        "% AUTO-GENERATED by codes-for-paper/hot_blackbody/two_solutions.py",
        "% Do not edit by hand -- regenerate instead.",
        "\\begin{table*}[!ht]",
        "    \\centering",
        "    \\caption{The two C-stat minima of the BEST model in the episodes of \\grbthirteentenfourteenA\\ and "
        "\\grbtwentythreeeleventwentynineC\\ whose BEST model includes a \\bb\\ component.",
        "        The selected solution is highlighted with a light gray strip.",
        "        $\\alpha$ and $\\beta$ are the low- and high-energy photon indices of the continuum, and "
        "$\\Delta C$ is the C-stat relative to the selected solution.",
        f"        $f_\\mathrm{{BB}}$ is the median with $1\\sigma$ errors from ${N_SAMPLES}$ Monte Carlo samples, in "
        "the observer-frame band of \\cref{tab:bbfraction}.}",
        "    \\label{tab:two_solutions}",
        "    \\renewcommand{\\arraystretch}{1.25}",
        "    \\resizebox{\\textwidth}{!}{",
        "    \\begin{tabular}{llccccccc}",
        "        \\toprule",
        "        Episode & Model & \\bb & $kT$ & $\\alpha$ & $\\beta$ & C-stat/DOF & $\\Delta C$ & "
        "$f_\\mathrm{BB}$ \\\\",
        "         &  &  & [keV] &  &  &  &  &  \\\\",
    ]
    notes = {}
    for burst, group in df.groupby("grb_name", sort=False):
        lines += ["        \\midrule",
                  f"        \\multicolumn{{9}}{{l}}{{\\textbf{{{GRB_TEX[burst[3:]]}}}}} \\\\"]
        for _, pair in group.groupby("episode", sort=False):
            for i, (_, r) in enumerate(pair.sort_values("kt_keV").iterrows()):
                marks = []
                if r.status != "SAFE":
                    marks.append("a")
                    notes["a"] = "Not SAFE by the criterion of Section~\\ref{subsec:safe-marginal-models}."
                if r.alpha >= 0:
                    marks.append("b")
                    notes["b"] = "The low-energy index is not negative, so the fit cannot be selected."
                mark = f"$^{{{','.join(marks)}}}$" if marks else ""
                first = [EPISODE_TEX.get(r.episode, r.episode), "\\" + r.model_name.lower().replace("_", "")]
                cells = [*(first if i == 0 else ["", ""]), r.solution + mark,
                         f"${r.kt_keV:.1f} \\pm {r.kt_keV_err:.1f}$", f"${r.alpha:.2f} \\pm {r.alpha_err:.2f}$",
                         f"${r.beta:.2f} \\pm {r.beta_err:.2f}$", f"{r.c_stat:.2f}/{r.dof}",
                         "--" if r.selected else f"{r.delta_c_stat:.1f}",
                         f"${r.f_bb:.3f}_{{-{r.f_bb_err_lower:.3f}}}^{{+{r.f_bb_err_upper:.3f}}}$"]
                if r.selected:
                    lines.append("        \\rowcolor{lgray}")
                lines.append(f"        {' & '.join(cells)} \\\\")
    lines.append("        \\bottomrule")
    for k, v in sorted(notes.items()):
        lines.append(f"        \\multicolumn{{9}}{{l}}{{\\footnotesize $^{{{k}}}$ {v}}} \\\\")
    return "\n".join([*lines, "    \\end{tabular}", "    }", "\\end{table*}"]) + "\n"


def main():
    df = collect()
    df.to_csv(HERE / "two_solutions.csv", index=False)
    (HERE / "two_solutions_table.tex").write_text(table(df), encoding="utf8")
    print(df.drop(columns=["n_samples", "seed", "dof"]).to_string(index=False))


if __name__ == "__main__":
    main()
