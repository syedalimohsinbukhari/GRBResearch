"""RMFIT starting values for hot 2SBPL+BB fits; writes ``codes-for-paper/two_sbpl/APPROX_2SBPL_BB.md``.

GRB131014A TR2 and GRB231129C TR1 have 2SBPL+BB fits with a cool blackbody only. Here the model is fitted from a grid of
hot starts with the approximate response of ``fit_file_counts.py``, which also uses the RMFIT 2SBPL fits and the cool
fits replaced on 2026-12-28. GRB131014A TR1, whose hot fit existed already, is the test. Hot 2SBPL+BB fits made in
RMFIT are always left out of the response, so the output does not change now that the other two exist as well.
C-stats are approximate. Changes no fit or result.
Run from the repo root: ``PYTHONPATH=src .venv/bin/python LAT_analysis/hot_two_sbpl_bb.py``.
Written 2026-12-28 (Claude, at the user's request).
"""

import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from itertools import product  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import fit_file_counts as ffc  # noqa: E402
import hot_starting_points as hsp  # noqa: E402
import numpy as np  # noqa: E402

FOLDER = Path("codes-for-paper/two_sbpl")
COOL = Path("codes-for-paper/hot_blackbody/cool_fits_backup")
N1, N2 = 5.38, 2.69
MODEL = "2SBPL_BB"
NAMES = ("amplitude", "alpha1", "E_break", "alpha2", "E_peak", "beta", "BB amplitude", "kT")
EPISODES = (("GRB131014A", "GRB131014215", "TR1"), ("GRB131014A", "GRB131014215", "TR2"),
            ("GRB231129C", "GRB231129779", "TR1"))


def two_sbpl(e, amp, a1, e_b, a2, e_p, beta):
    """Same function and limits as ``two_sbpl.c``."""
    a2, beta = max(a2, -1.99), min(beta, -2.01)
    ln_ej = np.log(e_p) + np.log(-(a2 + 2) / (beta + 2)) / ((beta - a2) * N2)

    def ln_g(ln_e):
        d = ln_e - np.log(e_b)
        return N2 / N1 * np.logaddexp(-a1 * N1 * d, -a2 * N1 * d)

    def ln_s(ln_e):
        return -np.logaddexp(ln_g(ln_e), -beta * N2 * (ln_e - ln_ej) + ln_g(ln_ej)) / N2

    return amp * np.exp(ln_s(np.log(e)) - ln_s(np.log(ffc.E_PIV_KEV)))


KEYS = ("amp_2sbpl", "alpha1", "e_break", "alpha2", "e_peak", "beta")
for name in ("2SBPL", "COOL2SBPL", "HOT2SBPL"):
    ffc.COMPONENTS[name] = (two_sbpl, KEYS, (True, False, True, False, True, False))
for name in ("SBPL", "BAND", "CPL"):
    ffc.COMPONENTS["COOL" + name] = ffc.COMPONENTS[name]


def load(burst, trigger, label):
    iv, rmfit = ffc.Interval(trigger, label), {}
    for path in sorted(FOLDER.glob(f"{burst}_{label}_2SBPL_Eb*.fit")):
        kind = "HOT" if "BBhot" in path.stem else "COOL" if path.stem.endswith("_BB") else ""
        model = MODEL if kind else "2SBPL"
        if kind + model not in rmfit:
            c, pars = hsp.add_rmfit(iv, path, model, kind)
            if kind:  # RMFIT lists the blackbody before the 2SBPL (term 32)
                pars = [*pars[2:], *pars[:2]]
                iv.results[kind + model] = dict(zip((*KEYS, "amp_bb", "kt_bb"), pars))
            rmfit[kind + model] = c, pars
    for path in sorted(COOL.glob(f"{burst}_{label}_*_cool.fit")):
        model = path.stem.removeprefix(f"{burst}_{label}_").removesuffix("_cool")
        if model in hsp.MODELS:
            rmfit["COOL" + model] = hsp.add_rmfit(iv, path, model, "COOL")
    return iv, rmfit


def bounds():
    lower, upper = np.full(8, -np.inf), np.full(8, np.inf)
    lower[1], upper[1] = -2.0, 2.0
    lower[3], upper[5] = -1.99, -2.01
    lower[2], upper[2] = np.log(10), np.log(3000)
    lower[4], upper[4] = np.log(30), np.log(5000)
    lower[7], upper[7] = np.log(4), np.log(hsp.KT_MAX)
    return lower, upper


def starts(iv):
    """Two-break fit with its peak kept, or lowered so that a blackbody can form the peak; and the hot SBPL+BB fit."""
    x2, sb = iv.start("2SBPL"), iv.start("SBPL_BB")
    base = ffc.spectrum("2SBPL", x2)
    for kt, ratio, f_peak, f_break, d_a in product((55, 80, 110, 160), (0.3, 1.0), (0.6, 1.0), (0.4, 1.0), (0, 0.25)):
        x = np.array([*x2, 0.0, np.log(kt)])
        x[2] += np.log(f_break)
        x[4] += np.log(f_peak)
        x[1] += d_a
        at = np.array([1.6 * kt])
        x[6] = np.log(ratio * base(at)[0] / ffc.bb(at, 1.0, kt)[0])
        yield x
    for e_b, a2, f in product((20, 40, 80, 120), (-1.0, -1.6), (1.3, 2.5)):
        yield np.array([sb[0], sb[1], np.log(e_b), a2, sb[2] + np.log(f), sb[3], *sb[4:]])


def errors(response, iv, x):
    mu, jac = response(ffc.spectrum(MODEL, x)) + iv.b, []
    for k in range(8):
        step = np.zeros(8)
        step[k] = 1e-4
        jac.append((response(ffc.spectrum(MODEL, x + step)) - response(ffc.spectrum(MODEL, x - step))) / 2e-4)
    jac = np.array(jac)
    s = np.sqrt(np.abs(np.diag(np.linalg.pinv((jac / mu) @ jac.T, rcond=1e-14))))
    logs = (1, 0, 1, 0, 1, 0, 1, 1)
    return [float(a if log else abs(a / v)) for a, v, log in zip(s, x, logs)]


def blind_response(iv):
    return ffc.Response(iv, [m for m in iv.models if m != "HOT" + MODEL])


def one(task):
    iv, rmfit = load(*task)
    response, limits = blind_response(iv), bounds()
    c_cool, x_cool = ffc.fit(MODEL, response, iv.n, iv.b, iv.start("COOL" + MODEL), max_iter=300, bounds=limits)
    runs = [ffc.fit(MODEL, response, iv.n, iv.b, x, max_iter=400, bounds=limits) for x in starts(iv)]
    runs = sorted((r for r in runs if np.isfinite(r[0])), key=lambda r: r[0])
    minima = []
    for c, x in runs:  # one entry per solution: a different kT, break or peak by more than 10%
        for m in minima:
            if np.abs(x[[2, 4, 7]] - m[1][[2, 4, 7]]).max() < 0.1:
                m[2] += 1
                break
        else:
            minima.append([c, x, 1])
    return task, rmfit, (c_cool, ffc.natural(MODEL, x_cool)), [
        (c, ffc.natural(MODEL, x), n, errors(response, iv, x)) for c, x, n in minima if c < minima[0][0] + 60][:8]


def second_start(iv):
    """The hot SBPL+BB fit of RMFIT with an extra break at 40 keV."""
    sb = iv.start("SBPL_BB")
    return np.array([sb[0], sb[1], np.log(40), -1.0, sb[2] + np.log(1.3), sb[3], *sb[4:]])


def check_second(task):
    iv, _ = load(*task)
    x0 = second_start(iv)
    c, x = ffc.fit(MODEL, blind_response(iv), iv.n, iv.b, x0, max_iter=400, bounds=bounds())
    return ffc.natural(MODEL, x0), c, ffc.natural(MODEL, x)


HEADER = """# Starting values for hot 2SBPL+BB fits in RMFIT (approximate)

Generated by `LAT_analysis/hot_two_sbpl_bb.py`; do not edit by hand. **Approximate, must not be quoted.**

- Free: the six 2SBPL parameters, the BB amplitude and kT. Fixed: n1 = 5.38, n2 = 2.69, pivot 100 keV.
- Use the same detectors, channels and interval as the stored fits, and start RMFIT with `rmfit_2sbpl.sh`.
- The "≈" C-stats are shifted by the difference between RMFIT and the approximation for the cool 2SBPL+BB fit.
- The error in % is the relative error from the Fisher matrix. The paper needs every one below 40% (SAFE).
"""


def main():
    with Pool(4) as pool:
        results = pool.map(one, EPISODES, chunksize=1)
        seconds = pool.map(check_second, EPISODES[1:], chunksize=1)
    text = [HEADER]
    for (task, rmfit, cool, minima), (x0, c2, v2) in zip(results[1:], seconds):
        c_cool, shift = rmfit["COOL" + MODEL][0], rmfit["COOL" + MODEL][0] - cool[0]
        c, v, n, e = next(m for m in minima if 3.92 * m[1][7] > m[1][4])
        text += [f"\n## {task[0]} {task[2]}\n",
                 "| Parameter | Start 1 (the approximate solution) | Error | Start 2 | Start 2 ends at "
                 "| Cool fit, RMFIT |",
                 "|---" * 6 + "|"]
        text += [f"| {k} | {a:.3g} | {100 * b:.0f}% | {d:.3g} | {f:.3g} | {q[0]:.3g} |"
                 for k, a, b, d, f, q in zip(NAMES, v, e, x0, v2, rmfit["COOL" + MODEL][1])]
        text += [f"| C-stat | ≈{c + shift:.1f} | | | ≈{c2 + shift:.1f} | {c_cool:.2f} |",
                 f"\n{n} of 80 starts reach this solution. Gain over the free 2SBPL ({rmfit['2SBPL'][0]:.2f}): "
                 f"≈{rmfit['2SBPL'][0] - c - shift:.0f} (cool fit: {rmfit['2SBPL'][0] - c_cool:.1f}, threshold 28.74)."]
    (task, rmfit, _, minima), (c, v, n, _) = results[0], results[0][3][0]
    c_fit, pars = rmfit["HOT" + MODEL]
    text += [f"\n## Test: {task[0]} {task[2]}, whose hot fit exists\n",
             "The hot RMFIT fit was left out of the calibration of the approximation. C-stats are not shifted.\n",
             "| | C-stat | " + " | ".join(NAMES) + " |", "|---" * 10 + "|",
             f"| RMFIT | {c_fit:.2f} | " + " | ".join(f"{q[0]:.3g}" for q in pars) + " |",
             f"| Approximation | {c:.2f} | " + " | ".join(f"{a:.3g}" for a in v) + " |"]
    (FOLDER / "APPROX_2SBPL_BB.md").write_text("\n".join(text) + "\n")


if __name__ == "__main__":
    main()
