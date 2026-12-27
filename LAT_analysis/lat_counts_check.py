"""Observed against predicted LAT counts for every fitted model of the 26 episodes (diagnostic; prints only).

Run from the repo root: ``PYTHONPATH=src .venv/bin/python LAT_analysis/lat_counts_check.py``.
Method and limits: ``LAT_analysis/fit_file_counts.md``. Written 2026-12-27 (Claude, at the user's request).
"""

import pandas as pd
from fit_file_counts import ROOT, Interval, cstat
from lat_residual_check import BURSTS, selected_models


def main():
    lat = pd.read_csv(ROOT / "LAT_analysis" / "lat_photons.csv").set_index(["grb_name", "episode"])
    for (name, label), (_, best) in selected_models().items():
        iv = Interval(BURSTS[name], label)
        g = iv.is_lat
        print(f"\n{name} {label}: selected {best}, {lat.loc[(name, label)].n_events} LAT events, "
              f"{iv.n[g].sum():.2f} recovered in the fitted channels, background {iv.b[g].sum():.3f}")
        for i, model in enumerate(iv.models):
            if model in ("PL", "CPL", "PL_BB", "CPL_BB") and model != best:
                continue
            mu = iv.s[i][g] + iv.b[g]
            print(f"   {model:11s} predicted {mu.sum():8.3g}   LAT C-stat {cstat(iv.n[g], mu):6.1f}   "
                  f"total C-stat (RMFIT) {iv.rmfit_cstat[model]:7.1f}{'   selected' if model == best else ''}")


if __name__ == "__main__":
    main()
