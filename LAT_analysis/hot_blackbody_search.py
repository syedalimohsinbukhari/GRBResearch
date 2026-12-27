"""Second blackbody minimum: approximate BAND+BB and SBPL+BB refits from hot starting values (prints only).

For every interval whose selected model has a blackbody, both models are fitted from the RMFIT solution and from a grid
of starts with a blackbody above the continuum peak, as Chen et al. (2024) find for GRB231129C. "blind" leaves the
tested model out of the approximate response. Approximate C-stats; confirm in RMFIT. See ``fit_file_counts.md``.
Run from the repo root: ``PYTHONPATH=src .venv/bin/python LAT_analysis/hot_blackbody_search.py [trigger]``.
Written 2026-12-27 (Claude, at the user's request).
"""

import sys
from itertools import product

import numpy as np
from fit_file_counts import Interval, Response, bb, cstat, fit, natural, spectrum

TRIGGERS = ("GRB231129779", "GRB131014215", "GRB080916009", "GRB140206275")
LABELS = ("T90", "EX0", "TR1", "TR2", "EX1")
KT_FACTORS = (0.3, 0.45, 0.7)  # start kT over the peak energy of the RMFIT Band fit
PEAK_FACTORS = (0.5, 0.75)  # start continuum peak (or break) over the same energy
RATIOS = (0.3, 1.0)  # blackbody over Band photon flux at 1.6 kT
KT = {"BAND_BB": 5, "SBPL_BB": 5}  # position of kT in the parameter list


def hot_starts(iv, model):
    base = spectrum("BAND", iv.start("BAND"))
    e_peak, alpha, beta = iv.results["BAND"]["e_peak_band"][0], *(iv.results["BAND"][k][0] for k in
                                                                  ("index1_band", "index2_band"))
    for f_kt, f_peak, ratio, shift in product(KT_FACTORS, PEAK_FACTORS, RATIOS, (0.0, 0.3)):
        kt, peak, low = f_kt * e_peak, f_peak * e_peak, alpha + shift
        at = np.array([1.6 * kt])
        amp_bb = ratio * base(at)[0] / bb(at, 1.0, kt)[0]
        amp = base(np.array([100.0]))[0]
        if model == "BAND_BB":
            yield [np.log(amp * np.exp(100 * (2 + low) / peak)), np.log(peak), low, beta, np.log(amp_bb), np.log(kt)]
        else:
            yield [np.log(amp), low, np.log(peak), beta, np.log(amp_bb), np.log(kt)]


def report(tag, c, x, model, iv, response):
    mu = response(spectrum(model, x)) + iv.b
    lat = iv.is_lat
    values = " ".join(f"{v:.4g}" for v in natural(model, x))
    print(f"  {tag:14s} {c:8.1f}  GBM {cstat(iv.n[~lat], mu[~lat]):7.1f}  LAT {cstat(iv.n[lat], mu[lat]):6.1f}  "
          f"LAT counts {mu[lat].sum():6.2f}/{iv.n[lat].sum():.1f}  [{values}]", flush=True)


def main():
    for trigger in sys.argv[1:] or TRIGGERS:
        for label in LABELS:
            try:
                iv = Interval(trigger, label)
            except StopIteration:
                continue
            best = next(m for m in iv.results if iv.results[m]["_status"] == "BEST")
            if not best.endswith("BB"):
                continue
            print(f"\n{trigger} {label}, selected {best}", flush=True)
            for model in ("BAND_BB", "SBPL_BB"):
                print(f" {model}, RMFIT {iv.rmfit_cstat[model]:.1f}, kT {iv.results[model]['kt_bb'][0]:.1f}")
                for tag, use in (("full", None), ("blind", [m for m in iv.models if m != model])):
                    response = Response(iv, use)
                    c0, x0 = fit(model, response, iv.n, iv.b, iv.start(model), max_iter=150)
                    report(f"{tag} RMFIT", c0, x0, model, iv, response)
                    runs = [fit(model, response, iv.n, iv.b, x, max_iter=150) for x in hot_starts(iv, model)]
                    runs = [r for r in runs if np.isfinite(r[0]) and r[1][KT[model]] > x0[KT[model]] + 0.3]
                    if runs:
                        report(f"{tag} hot", *min(runs, key=lambda r: r[0]), model, iv, response)
                    else:
                        print(f"  {tag} hot       none: every start returned to the RMFIT temperature or below")


if __name__ == "__main__":
    main()
