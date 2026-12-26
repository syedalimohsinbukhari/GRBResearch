"""
Phase 6 stage 2 LaTeX table (Zhang & Pe'er 2009 minimum-magnetisation bound)
===========================================================================
Pure CSV-in, tex-out: reads ``../zhang_peer_suppression.csv`` and writes two tables next to this script, in the
layout of the stage 1 tables:

    outflow_stage2_table.tex            1 + sigma_min of the episodes whose BEST model has no blackbody at the three
                                        assumed R_0, at the measured z (GRB080916C) or the fiducial z = 2
    outflow_stage2_unknown_z_table.tex  the same episodes of the bursts without a redshift over z = 1, 2, 3, 5, 7,
                                        at one R_0

Only the primary L_gamma band and test band are tabulated; the sensitivity rows stay in the CSV and in
``zhang_peer_tables.generated.md``. No randomness, hence no seed.

A double dagger marks a value whose binding blackbody/spectrum ratio sits at the test band's lower edge in at least half
of the draws.

Run:  python stage2_to_latex.py        (after zhang_peer_suppression.py; not with ``-I``, it imports ``latex_common``)
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from latex_common import (
    BIB_ZHANG_PEER,
    band_si,
    decimals_for,
    format_grb_name,
    format_model_name,
    exponent,
    format_value,
    with_mark,
    wrap_table,
)

HERE = Path(__file__).resolve().parent
CSV = HERE.parent / "zhang_peer_suppression.csv"
OUTPUT = HERE / "outflow_stage2_table.tex"
OUTPUT_SWEEP = HERE / "outflow_stage2_unknown_z_table.tex"
SCRIPT = "codes-for-paper/outflow_composition/tables/stage2_to_latex.py"

PRIMARY_L_BAND, PRIMARY_TEST_BAND = "zp09", "fit"
# Same threshold as `stage2_tables.py`: a value is band-limited when at least this fraction of the draws bind at the
# lower edge of the test band.
EDGE_LIMITED_THRESHOLD = 0.5
Z_FIDUCIAL = 2.0
# R_0 at which the redshift sweep is tabulated (the middle radius, as in stage 1).
R0_SWEEP_CM = 1.0e9
CONSTANT_COLUMNS = ("branch", "r0_convention", "l_w_over_l_gamma", "n_samples", "seed")


def load():
    """Primary-band rows of the CSV; asserts the columns the caption states once are constant."""
    frame = pd.read_csv(CSV)
    for column in CONSTANT_COLUMNS:
        assert frame[column].nunique() == 1, f"{CSV.name}: column {column} is not constant"
    assert frame.l_w_over_l_gamma.iloc[0] == 1.0, "caption states L_w = L_gamma"
    assert frame.branch.iloc[0] == "eta>=eta_star" and frame.r0_convention.iloc[0] == "fixed"
    return frame, frame[(frame.l_band == PRIMARY_L_BAND) & (frame.band == PRIMARY_TEST_BAND)]


def band_of(frame, column_prefix, name_column, name):
    """(lo, hi) keV of a named band."""
    row = frame[frame[name_column] == name].iloc[0]
    return row[f"{column_prefix}_lo_keV"], row[f"{column_prefix}_hi_keV"]


def cell_text(row, decimals):
    """One value with errors, double-daggered when it is set by the lower edge of the test band."""
    text = format_value(
        row.one_plus_sigma_min, row.one_plus_sigma_min_err_lower, row.one_plus_sigma_min_err_upper, decimals
    )
    if row.binding_at_lower_edge_fraction >= EDGE_LIMITED_THRESHOLD:
        text = with_mark(text, r"\ddagger")
    return text


def column_decimals(rows):
    """Decimals from the smallest error among the rows shown in one column."""
    return decimals_for(list(rows.one_plus_sigma_min_err_lower) + list(rows.one_plus_sigma_min_err_upper))


def reference_redshift(group):
    """The measured z for a burst that has one, otherwise the fiducial one."""
    return float(group.z.iloc[0]) if (group.z_source != "assumed").all() else Z_FIDUCIAL


def one_row(group, *, z, r0):
    rows = group[np.isclose(group.z, z) & np.isclose(group.r0_cm, r0)]
    assert len(rows) == 1, f"expected one row, got {len(rows)}"
    return rows.iloc[0]


def edge_note(frame, rows):
    """The double-dagger table note, if any cell carries it."""
    if "ddagger" not in rows:
        return []
    low, _ = band_of(frame, "band", "band", PRIMARY_TEST_BAND)
    return [(
        r"$\ddagger$",
        f"The binding blackbody-to-spectrum ratio lies at the lower edge of the test band "
        f"(\\SI{{{low:g}}}{{\\kilo\\electronvolt}}) in at least "
        f"\\SI{{{100 * EDGE_LIMITED_THRESHOLD:g}}}{{\\percent}} of the Monte Carlo draws.",
    )]


def caption_tail(frame, primary):
    """Sentences shared by both captions."""
    row0 = primary.iloc[0]
    l_lo, l_hi = band_of(frame, "l_band", "l_band", PRIMARY_L_BAND)
    t_lo, t_hi = band_of(frame, "band", "band", PRIMARY_TEST_BAND)
    return (
        f"The test band is the observer-frame {band_si(t_lo, t_hi)}, the gamma-ray luminosity $L_\\gamma$ is "
        f"integrated over the observer-frame {band_si(l_lo, l_hi)}, $L_\\mathrm{{w}}=L_\\gamma$ and the branch is "
        "$\\eta\\geq\\eta_*$.\n"
        f"Errors are asymmetric $1\\sigma$ intervals from ${int(row0.n_samples)}$ Monte Carlo samples "
        f"(seed ${int(row0.seed)}$)."
    )


def main_table(frame, primary):
    """1 + sigma_min at the three assumed R_0, at the reference redshift of each burst."""
    radii = sorted(primary.r0_cm.unique())
    reference = pd.concat(
        [group[np.isclose(group.z, reference_redshift(group))] for _, group in primary.groupby("grb_name", sort=False)]
    )
    decimals = {r0: column_decimals(reference[np.isclose(reference.r0_cm, r0)]) for r0 in radii}

    rows, current, assumed = "", None, False
    for (grb, episode, model), group in primary.groupby(["grb_name", "episode", "model_name"], sort=False):
        z = reference_redshift(group)
        measured = bool((group.z_source != "assumed").all())
        assumed |= not measured
        if grb != current:
            if current is not None:
                rows += "\\midrule\n"
            mark = "" if measured else "^{\\dagger}"
            rows += (f"\\multicolumn{{{2 + len(radii)}}}{{l}}{{\\textbf{{{format_grb_name(grb)}}} "
                     f"($z={z:.2f}{mark}$)}} \\\\\n")
            current = grb
        cells = " & ".join(cell_text(one_row(group, z=z, r0=r0), decimals[r0]) for r0 in radii)
        rows += f"{format_model_name(model)} & {episode} & {cells} \\\\\n"

    notes = []
    if assumed:
        notes.append((r"$\dagger$", "Assumed fiducial redshift; no measured redshift exists for this burst."))
    notes += edge_note(frame, rows)
    caption = (
        f"Minimum magnetisation following \\citet{{{BIB_ZHANG_PEER}}}: the smallest $1+\\sigma$ for which the "
        "photospheric blackbody of the fireball stays below the best-fit spectrum across the test band, for the "
        "episodes whose best-fit model has no blackbody, at an assumed base radius $R_0$.\n"
        + caption_tail(frame, primary)
    )
    n_r0 = len(radii)
    head = (
        f"\\multirow{{2}}{{*}}{{Model}} & \\multirow{{2}}{{*}}{{Episode}} & "
        f"\\multicolumn{{{n_r0}}}{{c}}{{$1+\\sigma_\\mathrm{{min}}$}} \\\\\n"
        f"\\cmidrule(lr){{3-{2 + n_r0}}}\n"
        " & & " + " & ".join(f"$R_0=10^{{{exponent(r0)}}}$ cm" for r0 in radii) + " \\\\\n"
    )
    return wrap_table(
        header_comment=SCRIPT, caption=caption, label="tab:outflow_stage2", colspec="ll" + "c" * n_r0, head=head,
        rows=rows, notes=notes,
    )


def sweep_table(frame, primary):
    """The assumed-redshift bursts over the z grid, at R_0 = R0_SWEEP_CM."""
    swept = primary[(primary.z_source == "assumed") & np.isclose(primary.r0_cm, R0_SWEEP_CM)]
    z_values = sorted(swept.z.unique())
    decimals = {z: column_decimals(swept[np.isclose(swept.z, z)]) for z in z_values}

    rows, current = "", None
    for (grb, episode, model), group in swept.groupby(["grb_name", "episode", "model_name"], sort=False):
        if grb != current:
            if current is not None:
                rows += "\\midrule\n"
            rows += f"\\multicolumn{{{2 + len(z_values)}}}{{l}}{{\\textbf{{{format_grb_name(grb)}}}}} \\\\\n"
            current = grb
        cells = " & ".join(cell_text(one_row(group, z=z, r0=R0_SWEEP_CM), decimals[z]) for z in z_values)
        rows += f"{format_model_name(model)} & {episode} & {cells} \\\\\n"

    caption = (
        f"Minimum magnetisation following \\citet{{{BIB_ZHANG_PEER}}} for the bursts without a measured redshift: "
        f"$1+\\sigma_\\mathrm{{min}}$ at an assumed $R_0=10^{{{exponent(R0_SWEEP_CM)}}}$ cm and the assumed redshifts "
        f"$z={','.join(f'{z:g}' for z in z_values)}$.\n" + caption_tail(frame, primary)
    )
    head = "Model & Episode & " + " & ".join(f"$z={z:g}$" for z in z_values) + " \\\\\n"
    return wrap_table(
        header_comment=SCRIPT, caption=caption, label="tab:outflow_stage2_unknown_z",
        colspec="ll" + "c" * len(z_values), head=head, rows=rows, notes=edge_note(frame, rows),
    )


def main():
    frame, primary = load()
    for path, text in ((OUTPUT, main_table(frame, primary)), (OUTPUT_SWEEP, sweep_table(frame, primary))):
        path.write_text(text)
        print(f"Saved: {path}")


if __name__ == "__main__":
    main()
