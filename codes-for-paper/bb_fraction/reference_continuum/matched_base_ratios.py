r"""
Matched-base version of the GRB231129C / GRB080916C thermal-fraction ratio (EXPERIMENT)
=========================================================================================
The paper (section 5.5, ``eq:fbb_ratio``) defines the ratio of the thermal fraction in any detected episode of GRB231129C
to that in any detected episode of GRB080916C,

    rho_min = min f_BB(231129C) / max f_BB(080916C),    rho_max = max f_BB(231129C) / min f_BB(080916C),

from the median f_BB of each burst's BEST blackbody episodes, so each burst enters with its *own selected* base
continuum (SBPL for GRB231129C, Band or SBPL for GRB080916C).
Here the same two quantities are computed with the *same* base for both bursts, for each base in turn.

Rows
    selected  -- each burst's own selected base; reproduces the paper's 3.0-4.9 (observer) and 2.1-3.3 (rest), as a check
    BAND, SBPL -- matched real bases, once with every detection under that base and once (``paper_episodes_only``)
                  with only the episodes where the paper's own selection has a blackbody
    CPL       -- the flagged bracketing case; GRB080916C has a CPL detection in one episode only

Also written: the ratio of the same episode in the two bursts (paired), where both are detected under the base.

This script computes nothing new: it reads ``reference_continuum_fbb.csv``. Medians only, as in the paper;
the Monte Carlo errors are not propagated into rho (as in the paper).

Outputs
    matched_base_ratios.csv         -- one row per base and frame
    matched_base_ratios_paired.csv  -- one row per base and episode detected in both bursts

Run from this folder:  PYTHONPATH=../../../src ../../../.venv/bin/python matched_base_ratios.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent

NUMERATOR, DENOMINATOR = "GRB231129C", "GRB080916C"
FRAMES = {"observer": "f_bb", "rest": "f_bb_rest"}
BASES = ("BAND", "SBPL", "CPL")


def select(fbb, grb, base, paper_episodes_only=False):
    """Episodes of ``grb`` with a detection under ``base``; base='selected' takes each episode's own selected base.

    With ``paper_episodes_only`` an episode counts only if the paper's own selection has a blackbody there, so that a
    change of base is not mixed with detections that exist only under an alternative base (GRB080916C TR3 under BAND).
    """
    rows = fbb[fbb.grb_name == grb]
    rows = rows[rows.is_selected_base] if base == "selected" else rows[rows.base == base]
    if paper_episodes_only:
        rows = rows[rows.selected_model.str.contains("BB", na=False)]
    return rows


def ratio_rows(fbb):
    rows = []
    cases = [("selected", True)] + [(b, only) for b in BASES for only in (False, True)]
    for base, only in cases:
        top, bottom = select(fbb, NUMERATOR, base, only), select(fbb, DENOMINATOR, base, only)
        for frame, column in FRAMES.items():
            row = {
                "base": base,
                "paper_episodes_only": only,
                "bracketing": base == "CPL",
                "frame": frame,
                "n_episodes_231129C": len(top),
                "n_episodes_080916C": len(bottom),
                "episodes_231129C": " ".join(top.episode),
                "episodes_080916C": " ".join(bottom.episode),
            }
            if len(top) and len(bottom):
                row |= {
                    "f_min_231129C": top[column].min(),
                    "f_max_231129C": top[column].max(),
                    "f_min_080916C": bottom[column].min(),
                    "f_max_080916C": bottom[column].max(),
                    "rho_min": top[column].min() / bottom[column].max(),
                    "rho_max": top[column][top[column].idxmax()] / bottom[column].min(),
                }
            rows.append(row)
    return pd.DataFrame(rows)


def paired_rows(fbb):
    rows = []
    for base in ("selected", *BASES):
        top, bottom = select(fbb, NUMERATOR, base), select(fbb, DENOMINATOR, base)
        for episode in sorted(set(top.episode) & set(bottom.episode)):
            a, b = top[top.episode == episode].iloc[0], bottom[bottom.episode == episode].iloc[0]
            rows.append(
                {
                    "base": base,
                    "bracketing": base == "CPL",
                    "episode": episode,
                    "rho": a.f_bb / b.f_bb,
                    "rho_rest": a.f_bb_rest / b.f_bb_rest,
                }
            )
    return pd.DataFrame(rows)


def main():
    fbb = pd.read_csv(HERE / "reference_continuum_fbb.csv")
    ratios, paired = ratio_rows(fbb), paired_rows(fbb)
    ratios.to_csv(HERE / "matched_base_ratios.csv", index=False)
    paired.to_csv(HERE / "matched_base_ratios_paired.csv", index=False)
    pd.set_option("display.width", 250)
    print(ratios[["base", "paper_episodes_only", "frame", "episodes_231129C", "episodes_080916C", "rho_min", "rho_max"]].round(2).to_string(index=False))
    print(paired.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
