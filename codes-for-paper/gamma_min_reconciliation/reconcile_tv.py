"""Reconcile this paper's conservative Gamma_min against a literature value from finer time binning.

This paper adopts an episode's full duration as t_v where no pulse measurement exists -- a deliberately conservative
upper bound on the true variability timescale (see lorentz_factor.py, lorentz_factor.md), which makes Gamma_min a
weaker lower limit. Where a literature source reports a higher Gamma_min for the same burst from finer time bins, the
natural question is whether the two are consistent once t_v is accounted for. This script answers it by finding the t_v
at which this paper's own optical-depth condition (Limit A, solved with the fitted continuum,
``lorentz_factor.compute_gamma_min_full``) returns the literature value.

Until 2026-11-26 it used the closed-form scaling Gamma_min ~ t_v^{-1/(2*alpha+2)}, which holds only while the target
photons lie on the high-energy power law; the paper's tabulated limits no longer use the closed form.

This is a *check*, not a full reconciliation: the spectrum is held at this paper's fit of the episode, when in reality it
also varies between time bins. See the caveat in GRBResearchPaper/tex_files/section-6-discussion.tex.

Episode inputs are read from lorentz_results.csv and results.json, so the script cannot drift from the paper's table.
Only the literature values are hardcoded, in RECONCILIATIONS. No randomness; stdout only.

Run:  PYTHONPATH=src .venv/bin/python codes-for-paper/gamma_min_reconciliation/reconcile_tv.py
"""

import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq

LORENTZ_DIR = Path(__file__).resolve().parent.parent / "lorentz_factor"
# lorentz_factor.py is a script folder, not a package; the solver is shared rather than copied so the two cannot differ.
sys.path.insert(0, str(LORENTZ_DIR))

from grb_research import find_project_root, prepare_grbs  # noqa: E402
from lorentz_factor import compute_gamma_min_full, episode_label  # noqa: E402


@dataclass
class Reconciliation:
    grb: str
    episode: str
    gamma_min_literature: float
    literature_citation: str
    literature_note: str


# Literature Gamma_min values this project's own conservative estimate is being checked against.
# Not derivable from this repo's data -- see module docstring.
RECONCILIATIONS = [
    Reconciliation(
        grb="GRB080916C",
        episode="T90",
        gamma_min_literature=887.0,
        literature_citation="Abdo2009FermiObservations080916C",
        literature_note="finer time bin (this paper's cited higher of their two limits)",
    ),
    Reconciliation(
        grb="GRB080916C",
        episode="T90",
        gamma_min_literature=608.0,
        literature_citation="Abdo2009FermiObservations080916C",
        literature_note="finer time bin (this paper's cited lower of their two limits)",
    ),
]


def required_t_v(model, alpha_ls, e_max_mev, z, gamma_min_literature):
    """t_v [s] at which this paper's Limit A, for the episode's fitted spectrum, equals the literature value."""
    best = [p.value for p in model.parameters]

    def mismatch(log_t_v):
        gamma = compute_gamma_min_full("A", model.name, best, alpha_ls, e_max_mev, 10**log_t_v, z)[0]
        return np.log(gamma / gamma_min_literature)

    return 10 ** brentq(mismatch, -4.0, 4.0, xtol=1e-8)


def main():
    results = pd.read_csv(LORENTZ_DIR / "lorentz_results.csv")
    names = sorted({r.grb.removeprefix("GRB") for r in RECONCILIATIONS})
    *_, grb_objects, _ = prepare_grbs(grb_list=names, result_file=find_project_root() / "results.json", get_best=True)
    models = {(f"GRB{n}", episode_label(m.interval)): m for n, g in zip(names, grb_objects) for m in g.get_all_best_models()}

    for r in RECONCILIATIONS:
        row = results[(results.GRB == r.grb) & (results.episode == r.episode)]
        if row.empty:
            raise KeyError(f"{r.grb} {r.episode} not found in lorentz_results.csv -- has it been renamed?")
        row = row.iloc[0]

        t_v_needed = required_t_v(models[(r.grb, r.episode)], row.alpha_LS, row.E_max_MeV, row.z, r.gamma_min_literature)

        print(f"{r.grb} {r.episode} vs {r.literature_citation} ({r.literature_note})")
        print(f"  ours:       Gamma_min = {row.Gamma_min:.1f} at t_v = {row.t_v_s:.3f} s")
        print(f"  literature: Gamma_min = {r.gamma_min_literature:.1f}")
        print(f"  requires t_v ~= {t_v_needed:.3f} s")
        print()


if __name__ == "__main__":
    main()
