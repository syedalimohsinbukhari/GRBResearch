"""Effect of the background intervals on the fit quality and blackbody gain of GRB080916C T90 (GBM only, not RMFIT).

Source counts from TTE, background from CSPEC (one polynomial per channel), folding with the CSPEC ``rsp2`` files.
Fits SBPL and SBPL+BB, with the background taken as exact (as in the Castor C-stat of RMFIT) and with its variance
added.
Diagnostic only: feeds no paper number and is not in the runner registry. See ``background_check.md``.

Needs glg_cspec_*.pha, glg_cspec_*.rsp2 and glg_tte_*.fit of b0, n3 and n4 in one folder (not in the repo). From the
repo root: ``.venv/bin/python codes-for-paper/background_check/background_check.py FOLDER``. Takes several minutes.
Written 2026-12-28 (Claude, at the user's request).
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits
from scipy.optimize import least_squares

DETECTORS = ("n3", "n4", "b0")
SOURCE_S = (1.28, 64.256)
E_PIV_KEV = 100.0
SBPL_DELTA = 0.3
N_CHANNELS = 128
TIME_SCALE_S = 200.0  # only conditions the polynomial fit
PAPER = ((-24.442, -6.366), (109.686, 219.231))  # from the RMFIT .lu file of b0; order 1 (user)
LONG = ((-300, -10), (100, 400))
MID = ((-150, -10), (100, 300))
CASES = (("paper", PAPER, 1), ("paper", PAPER, 2), ("long", LONG, 1), ("long", LONG, 2), ("long", LONG, 3),
         ("mid", MID, 1), ("mid", MID, 2))
OUT_CSV = Path(__file__).with_suffix(".csv")


def find(folder, pattern):
    return next(iter(sorted(folder.glob(pattern))))


class Detector:
    def __init__(self, folder, name):
        with fits.open(find(folder, f"glg_cspec_{name}_*.pha")) as h:
            t0, s, eb = h[0].header["TRIGTIME"], h["SPECTRUM"].data, h["EBOUNDS"].data
            self.start, self.stop = s["TIME"] - t0, s["ENDTIME"] - t0
            self.counts, self.exposure = s["COUNTS"].astype(float), s["EXPOSURE"].astype(float)
            lo, hi = eb["E_MIN"].astype(float), eb["E_MAX"].astype(float)
        nai = (lo >= 8.5) & (hi <= 925) & ~((hi > 30) & (lo < 38))  # keV; without the iodine K-edge
        self.use = (lo >= 245) & (hi <= 40500) if name.startswith("b") else nai
        with fits.open(find(folder, f"glg_tte_{name}_*.fit")) as h:
            t = h["EVENTS"].data["TIME"] - h[0].header["TRIGTIME"]
            pha = h["EVENTS"].data["PHA"][(t >= SOURCE_S[0]) & (t < SOURCE_S[1])]
        self.n = np.bincount(pha, minlength=N_CHANNELS).astype(float)
        dead = 2.6e-6 * (pha < 127).sum() + 1e-5 * (pha == 127).sum()  # s per event; overflow channel 10 us
        self.live = SOURCE_S[1] - SOURCE_S[0] - dead
        self._response(find(folder, f"glg_cspec_{name}_*.rsp2"))

    def _response(self, path):
        """Mean response over the source interval, weighted by the overlap of each matrix with it."""
        total, weight = 0.0, 0.0
        with fits.open(path) as h:
            t0 = h[0].header["TRIGTIME"]
            for x in h[1:]:
                if "MATRIX" not in x.columns.names:
                    continue
                w = min(x.header["TSTOP"] - t0, SOURCE_S[1]) - max(x.header["TSTART"] - t0, SOURCE_S[0])
                if w <= 0:
                    continue
                m = np.zeros((len(x.data), N_CHANNELS))
                for i, row in enumerate(x.data):
                    used = 0
                    for first, num in zip(np.atleast_1d(row["F_CHAN"]), np.atleast_1d(row["N_CHAN"])):
                        m[i, first - 1:first - 1 + num] = np.asarray(row["MATRIX"])[used:used + num]
                        used += num
                total, weight = total + w * m, weight + w
                lo, hi = x.data["ENERG_LO"].astype(float), x.data["ENERG_HI"].astype(float)
        self.matrix = total / weight
        self.grid = lo[:, None] * (hi / lo)[:, None] ** np.linspace(0, 1, 7)[None]

    def fold(self, f):
        y = f(self.grid) * self.grid
        x = np.log(self.grid)
        return (0.5 * (y[:, 1:] + y[:, :-1]) * np.diff(x, axis=1)).sum(axis=1) @ self.matrix * self.live

    def background(self, intervals, order):
        """Background counts in the source interval, and their variance, per channel."""
        k = np.zeros(len(self.start), bool)
        for lo, hi in intervals:
            k |= (self.start >= lo - 0.6) & (self.stop <= hi + 0.6)
        x = np.vander((self.start + self.stop)[k] / 2 / TIME_SCALE_S, order + 1)
        n, y = self.counts[k], self.exposure[k]
        a, b = (v / TIME_SCALE_S for v in SOURCE_S)
        mean = np.array([(b ** (p + 1) - a ** (p + 1)) / (p + 1) for p in range(order, -1, -1)]) / (b - a) * self.live
        value, variance = [], []
        for j in range(N_CHANNELS):
            rate = np.full(k.sum(), n[:, j].sum() / y.sum())
            for _ in range(4):  # weights from the model rate
                w = x * (y / np.maximum(rate, 1e-9))[:, None]
                cov = np.linalg.inv(w.T @ x)
                coef = cov @ (w.T @ (n[:, j] / y))
                rate = np.maximum(x @ coef, 1e-6)
            value.append(mean @ coef)
            variance.append(mean @ cov @ mean)
        return np.array(value), np.array(variance)


def sbpl(e, p):
    """SBPL with parameters ln amplitude, alpha, ln break, beta."""
    def lncosh(z):
        return np.logaddexp(z, -z) - np.log(2)

    q, q_piv = (np.log10(v / np.exp(p[2])) / SBPL_DELTA for v in (e, E_PIV_KEV))
    m = (p[3] - p[1]) / 2
    return np.exp(p[0]) * (e / E_PIV_KEV) ** ((p[1] + p[3]) / 2) * 10 ** (m * SBPL_DELTA * (lncosh(q) - lncosh(q_piv)))


def sbpl_bb(e, p):
    return sbpl(e, p) + np.exp(p[4]) * e ** 2 / np.expm1(np.minimum(e / np.exp(p[5]), 600))


def fit(dets, bkg, with_variance):
    def residuals(p, f):
        out = []
        for det, (b, v) in zip(dets, bkg):
            n, mu = det.n[det.use], np.maximum((det.fold(lambda e: f(e, p)) + b)[det.use], 1e-6)
            if with_variance:
                out.append((n - mu) / np.sqrt(mu + v[det.use]))
            else:
                dev = 2 * (mu - n + n * np.log(np.maximum(n, 1e-9) / mu))
                out.append(np.sign(n - mu) * np.sqrt(np.maximum(dev, 0)))
        return np.concatenate(out)

    def best(f, starts):
        return min((least_squares(residuals, s, args=(f,), x_scale="jac") for s in starts), key=lambda r: r.cost)

    r0 = best(sbpl, ([np.log(0.012), -1.1, np.log(300), -2.2], [np.log(0.012), -1.0, np.log(150), -2.0]))
    r1 = best(sbpl_bb, [[*s, np.log(amp), np.log(kt)] for s in ([np.log(0.01), -1.3, np.log(700), -2.3], r0.x)
                        for amp, kt in ((3e-6, 42), (1e-5, 20))])
    return 2 * r0.cost, 2 * r1.cost, r1.x


def main(folder):
    dets = [Detector(Path(folder), d) for d in DETECTORS]
    n_chan, rows = int(sum(d.use.sum() for d in dets)), []
    for name, intervals, order in CASES:
        bkg = [d.background(intervals, order) for d in dets]
        counts, variance = (sum(x[i][d.use].sum() for d, x in zip(dets, bkg)) for i in (0, 1))
        for with_variance in (False, True):
            c0, c1, x = fit(dets, bkg, with_variance)
            rows.append({
                "grb_name": "GRB080916C", "episode": "T90", "t_start_s": SOURCE_S[0], "t_stop_s": SOURCE_S[1],
                "detectors": "+".join(DETECTORS), "background": name, "background_intervals_s": str(intervals),
                "polynomial_order": order, "background_variance_over_counts": variance / counts,
                "statistic": "chi2_with_background_variance" if with_variance else "cstat_background_exact",
                "stat_SBPL": c0, "dof_SBPL": n_chan - 4, "stat_SBPL_BB": c1, "dof_SBPL_BB": n_chan - 6,
                "gain_BB": c0 - c1, "alpha": x[1], "e_break_keV": np.exp(x[2]), "beta": x[3], "kT_keV": np.exp(x[5])})
            r = rows[-1]
            print(f"{name:5s} order {order} {r['statistic']:30s} SBPL+BB {c1:.1f}/{n_chan - 6}"
                  f" = {c1 / (n_chan - 6):.2f}  gain {c0 - c1:.1f}  kT {r['kT_keV']:.1f}  beta {x[3]:.2f}", flush=True)
    pd.DataFrame(rows).to_csv(OUT_CSV, index=False, float_format="%.6g")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
