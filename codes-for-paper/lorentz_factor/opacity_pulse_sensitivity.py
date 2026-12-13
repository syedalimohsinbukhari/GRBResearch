"""How much Limit A depends on which Norris pulse supplies t_v (lorentz_factor.md, section 25).

For every episode whose Limit A uses a pulse-based t_v, compare the assigned pulse (latest-onset rule) with the pulse
that has the largest model fluence inside the episode, and recompute Limit A with the latter's t_v (the episode
duration if that pulse peaks outside the episode or is wider than it). Best-fit parameters only; no Monte Carlo.
Bursts without a redshift are evaluated at z = 2. Writes opacity_pulse_sensitivity.csv.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from grb_research import find_project_root, prepare_grbs
from lorentz_factor import GRB_LIST, H0, OM0, episode_label
from opacity_validity_check import continuum, solve_gamma, tabulated_limits

HERE = Path(__file__).resolve().parent
FIDUCIAL_Z = 2
N_TIME = 6000


def norris_pulses(grb):
    """One row per pulse of a burst's Norris fit."""
    path = find_project_root() / "codes-for-paper" / "variability_analysis" / f"norris_fit_results_{grb}.csv"
    return pd.read_csv(path).drop_duplicates("pulse_index").set_index("pulse_index")


def profile(t, pulse):
    """Norris (2005) pulse in counts/s; A_cts_per_s is its peak."""
    x = t - pulse.t_s
    out = np.zeros_like(t)
    on = x > 0
    peak_factor = np.exp(2 * np.sqrt(pulse.tau1 / pulse.tau2))
    out[on] = pulse.A_cts_per_s * peak_factor * np.exp(-pulse.tau1 / x[on] - x[on] / pulse.tau2)
    return out


def main():
    timescales = pd.read_csv(HERE / "variability_timescales.csv")
    *_, grbs, _ = prepare_grbs(grb_list=GRB_LIST, result_file=find_project_root() / "results.json", get_best=True)
    models = {
        (f"GRB{name}", episode_label(m.interval)): m
        for name, grb in zip(GRB_LIST, grbs)
        for m in grb.get_all_best_models()
    }
    limits = tabulated_limits()

    rows = []
    for _, r in timescales[timescales.t_v_source == "norris"].iterrows():
        key = (r.grb_name, r.episode)
        if key not in limits:
            continue
        pulses = norris_pulses(r.grb_name)
        t = np.linspace(r.t_start_s, r.t_end_s, N_TIME)
        fluence = {i: np.trapezoid(profile(t, p), t) for i, p in pulses.iterrows()}
        arrival = np.array([r.lat_t_arr_s])
        at_arrival = {i: profile(arrival, p)[0] for i, p in pulses.iterrows()}
        assigned = int(r.assigned_pulse_index)
        largest = max(fluence, key=fluence.get)

        entry = [x for x in limits[key] if len(limits[key]) == 1 or x[0] == FIDUCIAL_Z][0]
        z, e_max_kev, t_v, _, alpha, gamma_a, _ = entry
        other = pulses.loc[largest]
        duration = r.t_end_s - r.t_start_s
        usable = r.t_start_s <= other.t_peak_s <= r.t_end_s and other.t_v_s < duration
        t_v_largest = other.t_v_s if usable else duration
        model = models[key]
        gamma_largest = solve_gamma(
            "A", lambda energy: continuum(model, energy), alpha, e_max_kev, t_v_largest, z
        )
        rows.append(
            {
                "GRB": key[0],
                "episode": key[1],
                "model": model.name,
                "z": float(z),
                "H0": H0,
                "Om0": OM0,
                "assigned_pulse": assigned,
                "assigned_fluence_share": fluence[assigned] / sum(fluence.values()),
                "assigned_flux_share_at_arrival": at_arrival[assigned] / sum(at_arrival.values()),
                "largest_pulse": int(largest),
                "largest_fluence_share": fluence[largest] / sum(fluence.values()),
                "t_v_assigned_s": t_v,
                "t_v_largest_s": t_v_largest,
                "Gamma_min_A_assigned": gamma_a,
                "Gamma_min_A_largest": gamma_largest,
            }
        )

    table = pd.DataFrame(rows)
    table.to_csv(HERE / "opacity_pulse_sensitivity.csv", index=False)
    print(table.to_string(index=False, float_format=lambda v: f"{v:.3f}"))


if __name__ == "__main__":
    main()
