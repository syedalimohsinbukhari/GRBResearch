"""
Gamma_min for the four non-blackbody episodes that have no tabulated opacity limit
==================================================================================
Side computation for the eta < eta_* check of the magnetisation bound (``outflow_composition/eta_branch_check.py``).
Nothing here enters the Lorentz-factor tables of the paper.

  - GRB080916C TR4, TR5, EX1: highest-energy photon below the 1 GeV floor (lorentz_factor.md section 12).
  - GRB140206B TR6: cutoff power-law best fit, so ``lorentz_factor_unknown_z.py`` finds no high-energy index.

Same condition, continuum solver, t_v precedence and cosmology as ``lorentz_factor.py``. For the cutoff power law the
analytic tail above the flux grid is zero (checked), so no high-energy index enters.

Output: gamma_min_untested.csv -- one row per episode and redshift.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from grb_research import draw_model_samples, find_project_root, get_rng, prepare_grbs, seed_from_name

import lorentz_factor as lf

HERE = Path(__file__).resolve().parent
SEED = seed_from_name(__file__)
Z_UNKNOWN = (1.0, 2.0, 3.0, 5.0, 7.0)
EPISODES = {
    "080916C": {"TR4": "below 1 GeV floor", "TR5": "below 1 GeV floor", "EX1": "below 1 GeV floor"},
    "140206B": {"TR6": "no high-energy index"},
}
# Stands in for the index of a cutoff power law: it only divides the tail above the flux grid, which is zero there.
UNUSED_TAIL_INDEX = 2.0


def index_draws(model, samples):
    """Lithwick & Sari index per draw and at the best fit; a placeholder for a model with a zero tail."""
    name = lf.high_energy_index_param_name(model)
    if name is None:
        top = lf.FLUX_GRID_KEV[-1:]
        assert np.all(lf.continuum_photon_spectrum(model.name, samples, top) == 0), f"{model.name}: tail is not zero"
        return np.full(len(samples), UNUSED_TAIL_INDEX), UNUSED_TAIL_INDEX
    position = [q.name for q in model.parameters].index(name)
    return -samples[:, position], -model.parameters[position].value


def check_against_tabulated(models):
    """The best-fit solve used here must reproduce ``lorentz_results.csv`` for the tabulated GRB080916C episodes."""
    tabulated = pd.read_csv(HERE / "lorentz_results.csv")
    tabulated = tabulated[(tabulated.GRB == "GRB080916C") & tabulated.Gamma_min.notna()]
    for row in tabulated.itertuples():
        model = models[("080916C", row.episode)]
        values = [p.value for p in model.parameters]
        gamma = lf.compute_gamma_min_full(
            "A", model.name, values, -lf.high_energy_index(model), row.E_max_MeV, row.t_v_s, row.z
        )[0]
        assert abs(gamma / row.Gamma_min - 1) < 1e-9, f"{row.episode}: {gamma} != {row.Gamma_min}"
    print(f"Reproduces lorentz_results.csv for {len(tabulated)} tabulated GRB080916C episodes")


def main():
    """Solve Limit A and Limit B for the four episodes and write the CSV."""
    root = find_project_root()
    _, _, grb_objects, _ = prepare_grbs(grb_list=lf.GRB_LIST, result_file=root / "results.json", get_best=True)
    models = {
        (short_name, lf.episode_label(model.interval)): model
        for short_name, grb in zip(lf.GRB_LIST, grb_objects)
        for model in grb.get_all_best_models()
    }
    check_against_tabulated(models)

    rng = get_rng(seed=SEED)
    rows = []
    for short_name, episodes in EPISODES.items():
        redshift = lf.REDSHIFTS[short_name]
        redshifts = Z_UNKNOWN if redshift is None else (redshift,)
        for episode, reason in episodes.items():
            model = models[(short_name, episode)]
            e_max_mev, t_arr = lf.LAT_PHOTONS[short_name][episode]
            t_v, source, err_lo, err_hi = lf.variability_timescale(short_name, episode, model.interval)

            samples = draw_model_samples(model, n_samples=lf.N_SAMPLES, rng=rng)
            alpha_draws, alpha_best = index_draws(model, samples)
            if source == "norris":
                t_v_draws = lf.sample_split_normal(t_v, err_lo, err_hi, lf.N_SAMPLES, rng)
            else:
                t_v_draws = np.full(lf.N_SAMPLES, t_v)
            f1_draws = lf.f1_from_values(model.name, samples)
            usable = np.isfinite(f1_draws) & (f1_draws > 0) & (alpha_draws > 1.0)
            best = [p.value for p in model.parameters]

            solved = {}
            for limit in ("A", "B"):
                central = lf.compute_gamma_min_full(
                    limit, model.name, best, alpha_best, e_max_mev, t_v, np.array(redshifts)
                )[0]
                draws = lf.compute_gamma_min_full(
                    limit, model.name, samples[usable], alpha_draws[usable], e_max_mev, t_v_draws[usable],
                    np.array(redshifts),
                )
                assert np.all(np.isfinite(central)) and np.isfinite(draws).mean() > 0.999, f"{episode}: unsolved"
                lo, med, hi = np.nanpercentile(draws, lf.PERCENTILES, axis=0)
                solved[limit] = (central, med - lo, hi - med)

            for j, z in enumerate(redshifts):
                row = {
                    "GRB": f"GRB{short_name}",
                    "episode": episode,
                    "model": model.name,
                    "z": z,
                    "H0": lf.H0,
                    "Om0": lf.OM0,
                    "E_max_MeV": e_max_mev,
                    "t_arr_s": t_arr,
                    "low_significance": (short_name, episode) in lf.LOW_SIGNIFICANCE,
                    "t_v_s": t_v,
                    "t_v_source": source,
                    "t_v_err_lower_s": err_lo,
                    "t_v_err_upper_s": err_hi,
                }
                for limit, column in (("A", "Gamma_min"), ("B", "Gamma_min_B")):
                    central, minus, plus = solved[limit]
                    row.update({column: central[j], f"{column}_err_lower": minus[j], f"{column}_err_upper": plus[j]})
                row.update(
                    {
                        "not_tabulated_because": reason,
                        "opacity_method": lf.OPACITY_METHOD,
                        "n_samples": lf.N_SAMPLES,
                        "seed": SEED,
                    }
                )
                rows.append(row)

    frame = pd.DataFrame(rows)
    frame.to_csv(HERE / "gamma_min_untested.csv", index=False)
    print(frame[["GRB", "episode", "model", "z", "E_max_MeV", "t_v_s", "t_v_source", "low_significance",
                 "Gamma_min", "Gamma_min_err_lower", "Gamma_min_err_upper", "Gamma_min_B"]].to_string(index=False))


if __name__ == "__main__":
    main()
