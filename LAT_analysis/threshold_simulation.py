"""Null distribution of the blackbody C-stat gain for GRB080916C TR1 (approximate, from the ``.fit`` files).

Spectra are simulated from the best BAND fit (no blackbody) and fitted with BAND and BAND+BB, through the same
approximate response. Writes ``threshold_simulation.csv`` (summary) and ``threshold_simulation_gains.csv`` (the gain
and kT of every spectrum, in simulation order; provenance is in the summary). See ``LAT_analysis/fit_file_counts.md``.
Run from the repo root: ``PYTHONPATH=src .venv/bin/python LAT_analysis/threshold_simulation.py``.
20,000 spectra took about 50 min on 6 processes. An optional argument sets a different number of spectra (a multiple
of 250) for a trial, which prints the table but writes no CSV. The seeds are assigned in order, so a longer run repeats
the spectra of a shorter one: the first 20,000 of 100,000 are those of the run of 2026-12-27.
Written 2026-12-27 (Claude, at the user's request).
"""

import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd
from fit_file_counts import Interval, Response, bb, fit, natural, spectrum
from scipy.stats import chi2

from grb_research.grb_calculations import seed_from_name

N_SAMPLES = 100_000
CHUNK = 250
N_WORKERS = max(1, (os.cpu_count() or 2) - 2)  # does not affect the result: every chunk has its own seed
KT_BOUNDS_KEV = (10.0, 300.0)  # lower edge: the paper's kT rule (section 4)
KT_STARTS_KEV = (12.0, 25.0, 40.0, 80.0, 180.0)
THRESHOLDS = (2, 4, 6, 9.21, 11.83, 13.82, 16, 18.42, 20, 23.03, 25, 28.74, 28.93)
BAND_LOW = [-40, np.log(20), -1.95, -8.0]  # ln amplitude, ln E_peak, alpha, beta
BAND_HIGH = [10, np.log(2e4), 2.0, -1.6]
SEED = seed_from_name(__file__)
SUMMARY_CSV = Path(__file__).with_suffix(".csv")
GAINS_CSV = Path(__file__).with_name("threshold_simulation_gains.csv")


def setup():
    global IV, RESP, X0, B
    IV = Interval("GRB080916009", "TR1")
    RESP, X0, B = Response(IV), IV.start("BAND"), IV.b


def gain(n):
    """C-stat improvement from adding a blackbody (amplitude >= 0, kT within the bounds), and its kT."""
    c0, x = fit("BAND", RESP, n, B, X0, bounds=(np.array(BAND_LOW), np.array(BAND_HIGH)))
    low = np.array([*BAND_LOW, -60, np.log(KT_BOUNDS_KEV[0])])
    high = np.array([*BAND_HIGH, 10, np.log(KT_BOUNDS_KEV[1])])
    best, kt_best = 0.0, np.nan
    for kt in KT_STARTS_KEV:
        peak = 1.6 * kt  # photon-flux peak of the blackbody; start at 10% of the continuum there
        amp = 0.1 * spectrum("BAND", x)(np.array([peak]))[0] / bb(peak, 1.0, kt)
        c1, y = fit("BAND_BB", RESP, n, B, [*x, np.log(amp), np.log(kt)], bounds=(low, high))
        if c0 - c1 > best:
            best, kt_best = c0 - c1, np.exp(y[-1])
    return best, kt_best


def run(seed_seq):
    rng = np.random.default_rng(seed_seq)
    mu = RESP(spectrum("BAND", X0)) + B
    return [gain(rng.poisson(mu).astype(float)) for _ in range(CHUNK)]


def main(n_samples=N_SAMPLES):
    np.seterr(all="ignore")
    setup()
    observed = gain(IV.n)
    print(f"real data: gain {observed[0]:.2f}, kT {observed[1]:.1f} keV "
          f"(RMFIT {IV.rmfit_cstat['BAND'] - IV.rmfit_cstat['BAND_BB']:.2f}, "
          f"{natural('BAND_BB', IV.start('BAND_BB'))[-1]:.1f} keV)", flush=True)
    seeds, out = np.random.SeedSequence(SEED).spawn(n_samples // CHUNK), []
    with Pool(N_WORKERS, initializer=setup) as pool:
        for i, res in enumerate(pool.imap(run, seeds), 1):
            out += res
            if i % 8 == 0:
                print(f"{len(out)} done, max gain {max(r[0] for r in out):.1f}", flush=True)
    if n_samples == N_SAMPLES:  # a trial run never overwrites the real result
        gains = pd.DataFrame(out, columns=["delta_cstat", "kt_bb_keV"])
        gains.to_csv(GAINS_CSV, index_label="spectrum", float_format="%.6g")
    g = np.array([r[0] for r in out])
    rows = [{"grb_name": "GRB080916C", "episode": "TR1", "null_model": "BAND", "test_model": "BAND_BB",
             "delta_cstat_threshold": t, "n_above": int((g >= t).sum()), "fraction_above": (g >= t).mean(),
             **{f"chi2_{k}dof": chi2.sf(t, k) for k in (2, 3, 4)}, "max_delta_cstat": g.max(),
             "kt_min_keV": KT_BOUNDS_KEV[0], "kt_max_keV": KT_BOUNDS_KEV[1], "n_samples": len(g), "seed": SEED}
            for t in THRESHOLDS]
    table = pd.DataFrame(rows)
    print(table.iloc[:, 4:11].to_string(index=False))
    if n_samples == N_SAMPLES:
        table.to_csv(SUMMARY_CSV, index=False)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else N_SAMPLES)
