"""Approximate SBPL+PL and BAND+PL fits of GRB231129C T90, from the ``.fit`` files (prints only).

Blind test first: each model is left out of the approximate response and refitted. Then the new models are fitted
with and without a blackbody. RMFIT later gave 876.1 for SBPL+PL (``rmfit_checks/``); see ``LAT_analysis/fit_file_counts.md``.
Run from the repo root: ``PYTHONPATH=src .venv/bin/python LAT_analysis/approx_refit.py``.
Written 2026-12-27 (Claude, at the user's request).
"""

import numpy as np
from fit_file_counts import Interval, Response, fit, natural

PL_STARTS = ((1.8e-4, -1.6), (5e-3, -1.9), (2e-2, -2.0), (5e-2, -2.2))  # amplitude at 100 keV, index


def main():
    iv = Interval("GRB231129779", "T90")
    print("Blind test\nmodel        RMFIT  recovered  blind refit")
    for model in iv.models:
        if model in ("PL", "CPL", "PL_BB"):  # C-stat in the thousands, not useful as a test
            continue
        blind = Response(iv, [m for m in iv.models if m != model])
        c, _ = fit(model, blind, iv.n, iv.b, iv.start(model))
        print(f"{model:11s} {iv.rmfit_cstat[model]:6.1f} {iv.recovered_cstat(model):10.1f} {c:12.1f}")
    response = Response(iv)
    for base in ("SBPL", "BAND"):
        runs = [fit(f"{base}_PL", response, iv.n, iv.b, [*iv.start(base), np.log(a), i], max_iter=200)
                for a, i in PL_STARTS]
        c, x = min(runs, key=lambda r: r[0])
        c_bb, x_bb = fit(f"{base}_PL_BB", response, iv.n, iv.b, iv.start(f"{base}_PL_BB"), max_iter=200)
        starts = [round(r[0], 1) for r in runs]
        print(f"\n{base}+PL {c:.1f} (starts: {starts}) {np.round(natural(f'{base}_PL', x), 5)}")
        print(f"{base}+PL+BB {c_bb:.1f} {np.round(natural(f'{base}_PL_BB', x_bb), 5)}")
        print(f"   blackbody gain {c - c_bb:.1f}")


if __name__ == "__main__":
    main()
