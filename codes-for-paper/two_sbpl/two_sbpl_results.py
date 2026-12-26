"""Collect the RMFIT 2SBPL fits and the stored fits they are compared with into two_sbpl_results.csv.

Reads the ``.fit`` files in this folder (one row per file) and, from results.json, the BAND, SBPL, BAND_BB and SBPL_BB
fits of the same episodes. Nothing is refitted and there is no randomness, hence no seed. Errors are RMFIT's symmetric
1 sigma covariance errors. See two_sbpl.md for the model, the fixed parameters and the starting values.
"""

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits

HERE = Path(__file__).resolve().parent
WORK_ROOT = HERE.parents[1]

# Paper name -> key in results.json, which is also the name of the raw-interval directory.
GRB_KEYS = {
    "GRB080916C": "GRB080916009",
    "GRB131014A": "GRB131014215",
    "GRB140206B": "GRB140206275",
    "GRB231129C": "GRB231129779",
}
REFERENCE_MODELS = ("BAND", "SBPL", "BAND_BB", "SBPL_BB")

# RMFIT parameter names (as written in the .fit header) -> CSV column. Energies are in keV, RMFIT's native unit.
PARAMETER_COLUMNS = {
    "2SBPL (needs launcher): 2SBPL Ampl": "amp_ph_cm2_s_keV",
    "2SBPL (needs launcher): alpha1": "alpha1",
    "2SBPL (needs launcher): E_break": "e_break_keV",
    "2SBPL (needs launcher): alpha2": "alpha2",
    "2SBPL (needs launcher): E_peak": "e_peak_keV",
    "2SBPL (needs launcher): beta": "beta",
    "Smoothly Broken Power Law: Amplitude": "amp_ph_cm2_s_keV",
    "Smoothly Broken Power Law: Index1 < BE": "alpha1",
    "Smoothly Broken Power Law: Break E": "sbpl_e_break_keV",
    "Smoothly Broken Power Law: Index2 > BE": "beta",
    "Black Body: Amplitude": "amp_bb_ph_cm2_s_keV3",
    "Black Body: kT": "kt_bb_keV",
}
# results.json keys of the reference models -> CSV column.
REFERENCE_COLUMNS = {
    "amp_band": "amp_ph_cm2_s_keV",
    "index1_band": "alpha1",
    "e_peak_band": "e_peak_keV",
    "index2_band": "beta",
    "amp_sbpl": "amp_ph_cm2_s_keV",
    "index1_sbpl": "alpha1",
    "e_break_sbpl": "sbpl_e_break_keV",
    "index2_sbpl": "beta",
    "amp_bb": "amp_bb_ph_cm2_s_keV3",
    "kt_bb": "kt_bb_keV",
}
VALUE_COLUMNS = list(dict.fromkeys(PARAMETER_COLUMNS.values()))

# Reliability cuts of section 4 of the paper, on the relative error of every free parameter.
SAFE_LIMIT = 0.40
MARGINAL_LIMIT = 0.50


def reliability(values, errors):
    """SAFE / MARGINAL / UNSAFE as defined in the paper, from the free parameters."""
    ratios = np.abs(np.asarray(errors, dtype=float) / np.asarray(values, dtype=float))
    if (ratios < SAFE_LIMIT).all():
        return "SAFE"
    if (ratios > MARGINAL_LIMIT).any() or (ratios >= SAFE_LIMIT).sum() > 1:
        return "UNSAFE"
    return "MARGINAL"


def data_selection(hdus):
    """Data files, responses, intervals and selected channels of a fit, to compare two fits."""
    return [
        (
            row["DATAFILE"].strip(),
            row["RSPFILE"].strip(),
            row["FIT_INT"].strip(),
            tuple(np.asarray(row["PHTCNTS"]) > -9e36),  # RMFIT writes -9.9e36 in channels that are not fitted
        )
        for row in hdus[1].data
    ]


def model_label(stem_parts, slopes_fixed):
    """Model name of a file, checked against which slopes were actually fixed in the fit."""
    base = stem_parts[0]
    if base.startswith("2SBPL"):
        if ("sync" in base) != slopes_fixed:
            raise ValueError(f"file name {'_'.join(stem_parts)} disagrees with the fixed slopes in the fit")
    return base + ("_BB" if any(part.startswith("BB") for part in stem_parts[1:]) else "")


def read_fit(path):
    """One CSV row from one RMFIT .fit file."""
    grb_name, episode, *stem_parts = path.stem.split("_")
    with fits.open(path) as hdus:
        header, data = hdus[2].header, hdus[2].data
        selection = data_selection(hdus)
        covariance = np.diag(np.asarray(data["COVARMAT"][0], dtype=float))
        dof = int(data["CHSQDOF"][0])
        c_stat = float(data["REDCHSQ"][0][1]) * dof
        t_start, t_stop = (float(t) for t in data["TIMEBIN"][0])
        row, free_values, free_errors, free_names = {}, [], [], []
        for i in range(header["N_PARAM"]):
            name = header.comments[f"TTYPE{i + 2}"]
            value, error = (float(x) for x in data[f"PARAM{i}"][0][:2])
            column = PARAMETER_COLUMNS.get(name)
            if column:
                row[column], row[f"{column}_err"] = value, error
            if covariance[i] > 0:
                free_names.append(column)
                free_values.append(value)
                free_errors.append(error)
    n_channels = sum(sum(entry[3]) for entry in selection)
    if n_channels - len(free_values) != dof:
        raise ValueError(f"{path.name}: {n_channels} channels and {len(free_values)} free parameters, but dof {dof}")

    # The comparison with the stored fits is only meaningful on identical data.
    pattern = f"Ep*__{t_start:.3f}_{t_stop:.3f}/SBPL.fit"
    (stored,) = (WORK_ROOT / GRB_KEYS[grb_name]).glob(pattern)
    with fits.open(stored) as hdus:
        if data_selection(hdus) != selection:
            raise ValueError(f"{path.name}: data selection differs from {stored}")

    return {
        "grb_name": grb_name,
        "episode": episode,
        "t_start_s": round(t_start, 3),
        "t_stop_s": round(t_stop, 3),
        "model_name": model_label(stem_parts, "alpha1" not in free_names and "alpha2" not in free_names),
        **row,
        "c_stat": c_stat,
        "dof": dof,
        "n_free": len(free_values),
        "n_channels": n_channels,
        "status": reliability(free_values, free_errors),
        "source": path.name,
    }


def read_reference(results, grb_name, episode, n_channels):
    """CSV rows of the stored reference models of one episode."""
    intervals = results[GRB_KEYS[grb_name]]
    (key,) = (k for k in intervals if k.split()[0] == episode)
    t_start, t_stop = (float(t) for t in key.split()[1].split("_"))
    for model in REFERENCE_MODELS:
        fit = intervals[key][model]
        row = {}
        for name, column in REFERENCE_COLUMNS.items():
            if name in fit:
                row[column], row[f"{column}_err"] = fit[name]
        c_stat, dof = fit["c-stat/dof"]
        yield {
            "grb_name": grb_name,
            "episode": episode,
            "t_start_s": t_start,
            "t_stop_s": t_stop,
            "model_name": model,
            **row,
            "c_stat": c_stat,
            "dof": int(dof),
            "n_free": n_channels - int(dof),
            "n_channels": n_channels,
            "status": "SAFE" if fit["_status"] == "BEST" else fit["_status"],
            "source": "results.json",
        }


def main():
    rows = [read_fit(path) for path in sorted(HERE.glob("GRB*.fit"))]
    results = json.loads((WORK_ROOT / "results.json").read_text())
    for grb_name, episode in dict.fromkeys((r["grb_name"], r["episode"]) for r in rows):
        (n_channels,) = {r["n_channels"] for r in rows if (r["grb_name"], r["episode"]) == (grb_name, episode)}
        rows.extend(read_reference(results, grb_name, episode, n_channels))

    df = pd.DataFrame(rows)
    df["bic"] = df["c_stat"] + df["n_free"] * df["n_channels"].map(math.log)
    df["aic"] = df["c_stat"] + 2 * df["n_free"]
    value_columns = [c for column in VALUE_COLUMNS for c in (column, f"{column}_err")]
    identity = ["grb_name", "episode", "t_start_s", "t_stop_s", "model_name"]
    statistics = ["c_stat", "dof", "n_free", "n_channels", "bic", "aic", "status", "source"]
    df = df[identity + value_columns + statistics].sort_values(["grb_name", "episode", "model_name", "source"])
    df.to_csv(HERE / "two_sbpl_results.csv", index=False)
    print(f"{len(df)} rows written to two_sbpl_results.csv")


if __name__ == "__main__":
    main()
