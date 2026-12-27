"""Counts and an approximate detector response, recovered from RMFIT ``.fit`` files (diagnostic only).

The ``.fit`` files hold, per channel and fitted model, the deconvolved data (PHTCNTS), the model (PHTMODL) and the
error (PHTERRS), all in photon cm^-2 s^-1 keV^-1. With n observed, b background and s predicted source counts:

    PHTCNTS / PHTMODL = (n - b) / s        PHTERRS / PHTMODL = sqrt(s + b) / s

n and b are the same for every model of an interval, so several models fix n, b and each model's s. For GBM the
stored error seems to include a background variance, so b is slightly high there (see ``fit_file_counts.md``).

Written 2026-12-27 (Claude, at the user's request). Not in the runner registry; feeds no paper number.
"""

import json
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
E_PIV_KEV = 100.0  # every fit in results.json uses this pivot
SBPL_DELTA = 0.3  # break scale, fixed in every SBPL fit
FIT_CHANNEL_POINTS = (0.1, 0.3, 0.5, 0.7, 0.9)  # log positions inside a channel, for the photon-weighted average


def pl(e, amp, index):
    return amp * (e / E_PIV_KEV) ** index


def bb(e, amp, kt):
    return amp * e ** 2 / np.expm1(np.minimum(e / kt, 600))


def cpl(e, amp, e_peak, index):
    return amp * (e / E_PIV_KEV) ** index * np.exp(-np.minimum((2 + index) * e / e_peak, 600))


def band(e, amp, e_peak, alpha, beta):
    e_break = (alpha - beta) * e_peak / (2 + alpha)
    low = amp * (e / E_PIV_KEV) ** alpha * np.exp(-np.minimum(e * (2 + alpha) / e_peak, 600))
    high = amp * (e_break / E_PIV_KEV) ** (alpha - beta) * np.exp(beta - alpha) * (e / E_PIV_KEV) ** beta
    return np.where(e < e_break, low, high)


def sbpl(e, amp, index1, e_break, index2):
    def ln_cosh(x):
        return np.logaddexp(x, -x) - np.log(2)

    m, b = (index2 - index1) / 2, (index1 + index2) / 2
    a = m * SBPL_DELTA * ln_cosh(np.log10(e / e_break) / SBPL_DELTA)
    a_piv = m * SBPL_DELTA * ln_cosh(np.log10(E_PIV_KEV / e_break) / SBPL_DELTA)
    return amp * (e / E_PIV_KEV) ** b * 10 ** (a - a_piv)


# function, results.json keys, and whether each parameter is positive (fitted as a logarithm)
COMPONENTS = {
    "PL": (pl, ("amp_pl", "add_index_pl"), (True, False)),
    "CPL": (cpl, ("amp_cpl", "e_peak_cpl", "index1_cpl"), (True, True, False)),
    "BAND": (band, ("amp_band", "e_peak_band", "index1_band", "index2_band"), (True, True, False, False)),
    "SBPL": (sbpl, ("amp_sbpl", "index1_sbpl", "e_break_sbpl", "index2_sbpl"), (True, False, True, False)),
    "BB": (bb, ("amp_bb", "kt_bb"), (True, True)),
}


def spectrum(name, x):
    """Photon spectrum of model ``name`` (e.g. BAND_BB) for the transformed parameter vector ``x``."""
    parts, k = [], 0
    for comp in name.split("_"):
        func, _, logs = COMPONENTS[comp]
        parts.append((func, [np.exp(v) if log else v for v, log in zip(x[k:k + len(logs)], logs)]))
        k += len(logs)
    return lambda e: sum(func(e, *p) for func, p in parts)


def natural(name, x):
    logs = [log for comp in name.split("_") for log in COMPONENTS[comp][2]]
    return [float(np.exp(v)) if log else float(v) for v, log in zip(x, logs)]


def cstat(n, mu):
    """Castor C-stat; background treated as known, as in RMFIT."""
    mu = np.maximum(mu, 1e-12)
    return 2 * np.sum(mu - n + np.where(n > 0, n * np.log(np.maximum(n, 1e-12) / mu), 0))


class Interval:
    """All fitted models of one interval, with recovered counts ``n``, background ``b`` and source counts ``s``."""

    def __init__(self, trigger, label):
        table = json.loads((ROOT / "results.json").read_text())[trigger]
        key = next(k for k in table if k.split()[0] == label)
        self.results = table[key]
        t0, t1 = (float(v) for v in key.split()[1].split("_"))
        folder = next(d for d in (ROOT / trigger).iterdir() if d.is_dir() and "__" in d.name and np.allclose(
            [float(v) for v in d.name.split("__")[1].replace("m", "-").split("_")], [t0, t1], atol=2e-3))
        self.models = [m for m in self.results if (folder / f"{m}.fit").exists()]
        self.rmfit_cstat = {m: self.results[m]["c-stat/dof"][0] for m in self.models}
        self._recover(self._read(folder))

    def _read(self, folder):
        dets = {}
        for model in self.models:
            for row in fits.open(folder / f"{model}.fit")["DETECTOR DATA"].data:
                if row["DETSTAT"].strip() != "INCLUDED":
                    continue
                lo, hi = row["FITCHAN"]
                sel, edges = slice(lo, hi + 1), row["E_EDGES"].astype(float)
                name = "LAT" if row["INSTRUME"].strip() == "LAT" else row["DETNAM"].strip()
                det = dets.setdefault(name, {"lo": edges[lo:hi + 1], "hi": edges[lo + 1:hi + 2], "data": {}})
                det["data"][model] = np.array([row[c][sel] for c in ("PHTCNTS", "PHTMODL", "PHTERRS")], dtype=float)
        return dets

    def _recover(self, dets):
        cols = {k: [] for k in ("det", "lo", "hi", "n", "b", "spread")}
        s_all = []
        for name, det in dets.items():
            arr = np.array([det["data"][m] for m in self.models])  # model, (data, model, error), channel
            with np.errstate(all="ignore"):
                ratio, err = arr[:, 0] / arr[:, 1], arr[:, 2] / arr[:, 1]
            good = np.isfinite(ratio) & np.isfinite(err) & (err > 0) & (err < 1e6) & (np.abs(ratio) < 1e6)
            for j in np.flatnonzero(good.sum(axis=0) >= 3):  # drops the K-edge channels, which have no model
                g = good[:, j]
                r, e = ratio[g, j], err[g, j]

                def solve(b):
                    s = (1 + np.sqrt(1 + 4 * e ** 2 * b)) / (2 * e ** 2)
                    return r * s, s

                def scatter(b):
                    d = solve(b)[0]
                    return np.std(d) / (np.mean(np.abs(d)) + 1e-9)

                grid = np.concatenate([[0], np.geomspace(1e-3, 1e5, 400)])
                i = int(np.argmin([scatter(b) for b in grid]))
                hi_b = grid[min(i + 1, len(grid) - 1)]
                b = minimize_scalar(scatter, bounds=(grid[max(i - 1, 0)], hi_b), method="bounded",
                                    options={"xatol": 1e-9 * max(hi_b, 1)}).x
                d, s = solve(b)
                full = np.zeros(len(self.models))
                full[g] = s
                s_all.append(full)
                for k, v in zip(cols, (name, det["lo"][j], det["hi"][j], d.mean() + b, b, scatter(b))):
                    cols[k].append(v)
        self.det, self.lo, self.hi = np.array(cols["det"]), np.array(cols["lo"]), np.array(cols["hi"])
        self.n, self.b, self.spread = np.array(cols["n"]), np.array(cols["b"]), np.array(cols["spread"])
        self.s = np.array(s_all).T
        self.is_lat = self.det == "LAT"

    def start(self, model):
        """Transformed RMFIT parameters of ``model``."""
        out = []
        for comp in model.split("_"):
            _, keys, logs = COMPONENTS[comp]
            fit = self.results[model]
            if comp == "PL" and "add_index_pl" not in fit:
                keys = ("amp_pl", next(k for k in fit if "index" in k))
            out += [np.log(fit[k][0]) if log else fit[k][0] for k, log in zip(keys, logs)]
        return np.array(out)

    def recovered_cstat(self, model):
        return cstat(self.n, self.s[self.models.index(model)] + self.b)


class Response:
    """Approximate folding: diagonal, plus the smallest smooth correction that reproduces every model in ``use``."""

    def __init__(self, interval, use=None, reference=None):
        iv, self.use = interval, use or interval.models
        self.reference = reference if reference in self.use else next(
            m for m in ("SBPL_PL_BB", "BAND_PL_BB", "BAND_BB", "SBPL_BB") if m in self.use)
        ref = spectrum(self.reference, iv.start(self.reference))
        centre = np.sqrt(iv.lo * iv.hi)
        self.e_chan = np.array([iv.lo * (iv.hi / iv.lo) ** t for t in FIT_CHANNEL_POINTS])
        self.w_chan = self.e_chan / self.e_chan.sum(axis=0)
        self.e_grid = np.geomspace(5, 2e6, 260)  # keV
        self.ref_chan, self.ref_grid = self._average(ref), ref(self.e_grid)
        self.s_ref = iv.s[iv.models.index(self.reference)]
        dist = np.log(self.e_grid[None] / centre[:, None])
        # prior: photons mostly redistribute downwards in energy, so weight e_grid above the channel energy
        prior = np.exp(-np.where(dist > 0, dist / 1.5, -dist / 0.15))
        prior /= np.sqrt((prior ** 2).sum(axis=1))[:, None]
        spectra = [spectrum(m, iv.start(m)) for m in self.use]
        grid = np.array([f(self.e_grid) / self.ref_grid for f in spectra])
        diag = np.array([self._average(f) / self.ref_chan for f in spectra])
        true = iv.s[[iv.models.index(m) for m in self.use]] / self.s_ref
        scale = 1 / np.maximum(np.maximum(true, diag), 1)
        coef = []
        for i in range(len(centre)):
            a = grid * prior[i] * scale[:, i][:, None]
            y = (true[:, i] - diag[:, i]) * scale[:, i]
            coef.append(a.T @ np.linalg.solve(a @ a.T + 1e-7 * np.eye(len(self.use)), y) * prior[i])
        self.coef = np.array(coef)

    def _average(self, f):
        return (f(self.e_chan) * self.w_chan).sum(axis=0)

    def __call__(self, f):
        """Predicted source counts per channel for the photon spectrum ``f(E_keV)``."""
        out = self.s_ref * (self._average(f) / self.ref_chan + self.coef @ (f(self.e_grid) / self.ref_grid))
        return np.maximum(out, 1e-9)


def fit(name, response, n, b, x0, max_iter=60, bounds=None):
    """Minimise the C-stat by damped Fisher scoring from ``x0``; returns (C-stat, parameters)."""
    x = np.array(x0, dtype=float)
    lower, upper = bounds if bounds is not None else (np.full(len(x), -np.inf), np.full(len(x), np.inf))

    def predict(v):
        with np.errstate(all="ignore"):
            mu = response(spectrum(name, v)) + b
        return mu if np.all(np.isfinite(mu)) else None

    mu = predict(x)
    if mu is None:
        return np.inf, x
    best, damp = cstat(n, mu), 1e-3
    for _ in range(max_iter):
        jac = np.empty((len(x), len(n)))
        for k in range(len(x)):
            step = np.zeros(len(x))
            step[k] = 1e-4 if x[k] + 1e-4 <= upper[k] else -1e-4
            shifted = predict(x + step)
            if shifted is None:
                return best, x
            jac[k] = (shifted - mu) / step[k]
        grad, info = jac @ (n / mu - 1), (jac / mu) @ jac.T
        improved = False
        for _ in range(12):
            try:
                move = np.linalg.solve(info + damp * np.diag(np.diag(info) + 1e-12), grad)
            except np.linalg.LinAlgError:
                damp *= 10
                continue
            trial = np.clip(x + np.clip(move, -1, 1), lower, upper)
            mu_t = predict(trial)
            c_t = np.inf if mu_t is None else cstat(n, mu_t)
            if c_t < best:
                gain, x, mu, best, damp, improved = best - c_t, trial, mu_t, c_t, max(damp / 10, 1e-9), True
                break
            damp *= 10
        if not improved or gain < 1e-5:
            break
    return best, x
