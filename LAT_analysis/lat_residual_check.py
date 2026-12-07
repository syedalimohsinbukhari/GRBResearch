"""Joint-fit LAT residual check (diagnostic only; feeds no table, figure or paper number).

For every episode's selected model (``codes-for-paper/best_names.txt``) this reads the joint GBM+LAT RMFIT
``.fit`` file and compares, over the LAT channels that fit actually used (``FITCHAN``):

- ``data_over_model_fitband``: the fit's own deconvolved LAT points (``PHTCNTS``) against its own model
  (``PHTMODL``). This is the quantity of interest: a residual of the joint fit in its LAT channels.
- ``gtlike_over_model_*``: the LAT-only ``gtlike`` PowerLaw2 flux (``lat_photons.csv``, fixed 100 MeV - 100 GeV
  bounds) against the joint model, over 0.1-100 GeV and over 100 MeV to the fitted LAT edge. Kept for the record
  only: the two come from different models and are not a test of the joint fit (user decision, 2026-12-07,
  ``md_file_refs/REVIEW_FINDINGS.md`` section 3).

Deconvolved points depend on the model, so the clean version of this check needs observed against predicted LAT
counts and the LAT share of the C-stat, from the original count spectra and responses.

Written 2026-12-07 (Claude, at the user's request); see ``LAT_analysis.md`` section 6.
Run from the repo root: ``PYTHONPATH=src .venv/bin/python LAT_analysis/lat_residual_check.py``.
"""

import re
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits

ROOT = Path(__file__).resolve().parents[1]
BURSTS = {"GRB080916C": "GRB080916009", "GRB131014A": "GRB131014215", "GRB140206B": "GRB140206275",
          "GRB231129C": "GRB231129779"}
E_LAT_MIN_KEV = 1e5  # 100 MeV, the LAT selection floor (gtlike E_min = 100 MeV)
E_LAT_MAX_KEV = 1e8  # 100 GeV, the gtlike PowerLaw2 upper bound (E_max = 100000 MeV)


def selected_models():
    """(paper name, episode label) -> (interval string, selected model), from best_names.txt."""
    best, burst = {}, None
    for line in (ROOT / "codes-for-paper" / "best_names.txt").read_text().splitlines():
        header = re.match(r"=+ (GRB\w+) =+", line)
        if header:
            burst = header.group(1)
            continue
        entry = re.match(r"(T90|TR\d+|EX[01]) (\S+): (\S+)$", line)
        if entry and burst:
            best[(burst, entry.group(1))] = (entry.group(2), entry.group(3))
    return best


def bounds(text):
    """Interval bounds from 'Ep1A__m0.128_4.864' or '-0.128_4.864', rounded to ms."""
    text = text.split("__")[-1].replace("m", "-")
    return tuple(round(float(x), 3) for x in text.split("_"))


def pl_integral(gamma, e_lo, e_hi):
    """Integral of E**gamma from e_lo to e_hi (PowerLaw2 shape; gamma != -1)."""
    return (e_hi ** (gamma + 1) - e_lo ** (gamma + 1)) / (gamma + 1)


def main():
    lat = pd.read_csv(ROOT / "LAT_analysis" / "lat_photons.csv")
    rows = []
    for (name, label), (interval, model) in selected_models().items():
        trig = BURSTS[name]
        dirs = {bounds(d.name): d for d in (ROOT / trig).iterdir() if d.is_dir() and "__" in d.name}
        hdu = fits.open(dirs[bounds(interval)] / f"{model}.fit")["DETECTOR DATA"].data
        row = next(r for r in hdu if r["INSTRUME"].strip() == "LAT")
        lo, hi = row["FITCHAN"]
        edges = row["E_EDGES"].astype(float)  # keV
        sel = slice(lo, hi + 1)
        widths = np.diff(edges)[sel]
        model_ph, data_ph = row["PHTMODL"][sel], row["PHTCNTS"][sel]  # photon cm^-2 s^-1 keV^-1
        e_edge = edges[hi + 1]
        model_fit = np.sum(model_ph * widths)

        # Model above the fitted edge: extrapolate with the model's own slope over the LAT channels.
        # Needs at least two channels; a single-channel LAT fit (GRB140206B TR2) gets no extrapolation.
        n_chan = hi - lo + 1
        if n_chan >= 2:
            centres = np.sqrt(edges[lo:hi + 1] * edges[lo + 1:hi + 2])
            slope = np.polyfit(np.log(centres), np.log(model_ph), 1)[0]
            n_edge = model_ph[-1] * (e_edge / centres[-1]) ** slope
            model_full = model_fit + n_edge * e_edge ** (-slope) * pl_integral(slope, e_edge, E_LAT_MAX_KEV)
        else:
            slope, model_full = np.nan, np.nan

        lat_row = lat[(lat.grb_name == name) & (lat.episode == label)].iloc[0]
        gamma, flux = lat_row.photon_index, lat_row.flux_0p1_100_GeV_ph_cm2_s
        flux_fitband = flux * pl_integral(gamma, E_LAT_MIN_KEV, e_edge) / pl_integral(gamma, E_LAT_MIN_KEV,
                                                                                   E_LAT_MAX_KEV)
        rows.append({
            "grb_name": name, "episode": label, "model_name": model, "lat_edge_MeV": e_edge / 1e3,
            "n_lat_channels": n_chan, "ts": lat_row.ts, "model_lat_slope": slope, "lat_photon_index": gamma,
            "data_over_model_fitband": np.sum(data_ph * widths) / model_fit,
            "gtlike_over_model_fitband": flux_fitband / model_fit,
            "gtlike_over_model_0p1_100_GeV": flux / model_full,
        })
    table = pd.DataFrame(rows)
    pd.set_option("display.width", 200)
    pd.set_option("display.float_format", lambda v: f"{v:.3g}")
    print(table.to_string(index=False))


if __name__ == "__main__":
    main()
