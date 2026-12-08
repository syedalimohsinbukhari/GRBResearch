"""Bayesian (emcee) Norris-pulse fit of GRB140206B, n0+n1 -- experiment, 2026-12-07.

Purpose: posterior distributions for each pulse's t_peak and t_v that marginalise over the Norris
(t_s, tau1, tau2) flat direction, instead of a least-squares point plus a linearised covariance; and a
nested test of whether n0+n1 supports the short TR3 spike of the old n0+n1+n3 fit.

Usage:  python bayes_norris.py MODEL [N_STEPS]      MODEL is B6 (no spike) or B7 (B6 + spike).

Method, priors and caveats: bayesian_norris.md in this folder.
"""

from __future__ import annotations

import sys
import time
from multiprocessing import Pool
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from grb_research.grb_calculations import get_rng, seed_from_name
from light_curves import lightcurve_data

HERE = Path(__file__).resolve().parent
WORK_ROOT = HERE.parents[3]  # GRBResearchWork/
LC_DIR = WORK_ROOT / "light_curves" / "GRB140206275"
DETECTORS = ("n0", "n1")  # the spectral selection (REVIEW_FINDINGS.md, decision 2026-12-07)
E_LOW_KEV, E_HIGH_KEV = 10.0, 400.0  # same band as shared_utilities.E_LOW/E_HIGH
T_WINDOW_S = (-20.0, 180.0)  # data beyond 180 s is background-level; keeps the likelihood cheap

SEED = seed_from_name(__file__)
EXP_ARG_CLIP = 50.0  # same overflow guard as variability_analysis/norris_fit.py (BUG-26)


# --- model --------------------------------------------------------------------------------------------------------
# Copied from variability_analysis/norris_fit.py (norris_pulse, tv_value), vectorised over pulses; not re-derived.
def norris_sum(t: np.ndarray, amp, t_s, tau1, tau2) -> np.ndarray:
    """Sum of Norris pulses; parameter arguments are 1-d arrays, one entry per pulse."""
    dt = t[None, :] - t_s[:, None]
    pos = dt > 0
    safe_dt = np.where(pos, dt, 1.0)
    mu = np.sqrt(tau1 / tau2)[:, None]
    arg = 2 * mu - tau1[:, None] / safe_dt - safe_dt / tau2[:, None]
    val = amp[:, None] * np.exp(np.minimum(arg, EXP_ARG_CLIP))
    return np.where(pos, val, 0.0).sum(axis=0)


def tv_value(tau1, tau2):
    """t_v per Bukhari et al. (2022) eq. (10); copy of norris_fit.tv_value."""
    ratio = tau1 / tau2
    return (tau2 / 2) * np.sqrt((np.log(2) + 2 * np.sqrt(ratio)) ** 2 - 4 * ratio)


# Sampled per pulse: (A, t_peak, ln s, ln r), with s = sqrt(tau1*tau2) = t_peak - t_s and r = tau1/tau2.
def to_norris(theta: np.ndarray):
    p = theta.reshape(-1, 4)
    amp, t_pk, s, r = p[:, 0], p[:, 1], np.exp(p[:, 2]), np.exp(p[:, 3])
    tau1, tau2 = s * np.sqrt(r), s / np.sqrt(r)
    return amp, t_pk - s, tau1, tau2


# --- pulses: identity is fixed by the t_peak prior window ---------------------------------------------------------
# init = (A, t_s, tau1, tau2) from the bounded least-squares fits of 2026-12-07 (6-pulse, all t_s bounded), and for the
# spike from the committed n0+n1+n3 fit's TR3 pulse. They are only walker starting points.
PULSES = {
    "precursor": dict(t_peak=(-0.5, 1.0), amp=(0, 2), init=(0.185, -0.001, 1e-4, 1.584)),
    "TR2_broad": dict(t_peak=(8.0, 18.0), amp=(0, 2), init=(0.418, 1.777, 18.2, 7.72)),
    "TR2_narrow": dict(t_peak=(12.5, 15.5), amp=(0, 2), init=(0.504, 11.362, 4.395, 1.543)),
    "TR3_broad": dict(t_peak=(20.0, 28.0), amp=(0, 2), init=(0.073, 23.007, 0.066, 51.69)),
    "TR4": dict(t_peak=(28.0, 32.0), amp=(0, 2), init=(0.238, 26.785, 2.346, 4.16)),
    "TR6": dict(t_peak=(100.0, 140.0), amp=(0, 2), init=(0.070, 40.0, 872.9, 8.007)),
    # the old n0+n1+n3 TR3 spike; t_v capped at 3 s so it cannot turn into a second broad pulse, and A may go to 0
    "TR3_spike": dict(t_peak=(22.5, 25.5), amp=(0, 1), init=(0.05, 23.257, 0.162, 1.929), tv_max=3.0),
}
MODELS = {
    "B6": ["precursor", "TR2_broad", "TR2_narrow", "TR3_broad", "TR4", "TR6"],
    "B7": ["precursor", "TR2_broad", "TR2_narrow", "TR3_broad", "TR3_spike", "TR4", "TR6"],
}
LN_S_RANGE = (np.log(1e-3), np.log(300.0))  # s = t_peak - t_s, seconds
LN_R_RANGE = (np.log(1e-6), np.log(1e5))  # r = tau1/tau2; wide enough for the precursor (~6e-5) and TR6 (~1e2)


def load_data():
    t0, rate, bkg, rate_err, bkg_err = None, 0.0, 0.0, 0.0, 0.0
    for det in DETECTORS:
        t, r, b, (re, be) = lightcurve_data(str(LC_DIR / f"{det}.dat"), E_LOW_KEV, E_HIGH_KEV, errors=True)
        if t0 is not None:
            assert np.array_equal(t0, t), f"{det}'s time grid differs"
        t0, rate, bkg = t, rate + r, bkg + b
        rate_err, bkg_err = rate_err + re**2, bkg_err + be**2  # independent detectors: quadrature
    y = rate - bkg
    sigma = np.sqrt(rate_err + bkg_err)
    y_max = y.max()  # same peak normalisation as the least-squares fitter
    m = (t0 >= T_WINDOW_S[0]) & (t0 <= T_WINDOW_S[1])
    return t0[m], y[m] / y_max, sigma[m] / y_max, y_max


T, Y, SIG, Y_MAX = load_data()
INV_VAR = 1.0 / SIG**2


def make_bounds(names):
    lo, hi, extra = [], [], []
    for n in names:
        p = PULSES[n]
        lo += [p["amp"][0], p["t_peak"][0], LN_S_RANGE[0], LN_R_RANGE[0]]
        hi += [p["amp"][1], p["t_peak"][1], LN_S_RANGE[1], LN_R_RANGE[1]]
        extra.append(p.get("tv_max", np.inf))
    return np.array(lo), np.array(hi), np.array(extra)


def log_prob(theta, lo, hi, tv_max):
    if np.any(theta < lo) or np.any(theta > hi):
        return -np.inf
    amp, t_s, tau1, tau2 = to_norris(theta)
    if np.any(t_s < T_WINDOW_S[0]):
        return -np.inf
    if np.any(tv_value(tau1, tau2) > tv_max):
        return -np.inf
    resid = Y - norris_sum(T, amp, t_s, tau1, tau2)
    return -0.5 * np.sum(resid**2 * INV_VAR)


def init_theta(names):
    out = []
    for n in names:
        a, ts, t1, t2 = PULSES[n]["init"]
        s = np.sqrt(t1 * t2)
        out += [a, ts + s, np.log(s), np.log(t1 / t2)]
    return np.array(out)


def summarise(names, flat, lnp, n_data):
    rows = []
    for i, n in enumerate(names):
        th = flat[:, 4 * i: 4 * i + 4]
        amp, t_s, tau1, tau2 = to_norris(th.ravel())
        q = {
            "A_norm": amp, "t_peak_s": th[:, 1], "t_v_s": tv_value(tau1, tau2),
            "t_s": t_s, "tau1": tau1, "tau2": tau2,
        }
        row = {"pulse": n}
        for k, v in q.items():
            p16, p50, p84 = np.percentile(v, [16, 50, 84])
            row[k] = (p16, p50, p84)
        rows.append(row)
    k = flat.shape[1]
    max_lnl = lnp.max()
    return rows, {"max_lnL": max_lnl, "chi2_min": -2 * max_lnl, "n_data": n_data, "k": k,
                  "BIC": k * np.log(n_data) - 2 * max_lnl}


def main():
    import emcee  # here, not at module level: dynesty_norris.py imports this module without needing emcee

    model = sys.argv[1]
    n_steps = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    names = MODELS[model]
    lo, hi, tv_max = make_bounds(names)
    ndim = len(lo)
    n_walkers = max(64, 2 * ndim + 2)

    rng = get_rng(seed=SEED)
    th0 = init_theta(names)
    assert np.isfinite(log_prob(th0, lo, hi, tv_max)), "initial point outside the prior"
    start = th0 + 1e-4 * rng.standard_normal((n_walkers, ndim)) * np.maximum(np.abs(th0), 1.0)
    start = np.clip(start, lo + 1e-9, hi - 1e-9)
    assert all(np.isfinite(log_prob(s, lo, hi, tv_max)) for s in start)

    t0 = time.time()
    for _ in range(200):
        log_prob(th0, lo, hi, tv_max)
    print(f"{model}: ndim={ndim} walkers={n_walkers} steps={n_steps} n_data={T.size} "
          f"lnL eval {1e3 * (time.time() - t0) / 200:.2f} ms; sigma(pre-trigger) model/scatter = "
          f"{np.median(SIG[T < -2]):.4f}/{np.std(Y[T < -2]):.4f}", flush=True)

    with Pool(processes=8) as pool:
        sampler = emcee.EnsembleSampler(n_walkers, ndim, log_prob, args=(lo, hi, tv_max), pool=pool,
                                        moves=[(emcee.moves.DEMove(), 0.8), (emcee.moves.DESnookerMove(), 0.2)])
        sampler.random_state = np.random.RandomState(SEED % 2**32).get_state()
        t0 = time.time()
        sampler.run_mcmc(start, n_steps, progress=False)
    print(f"sampling took {time.time() - t0:.0f} s; mean acceptance {sampler.acceptance_fraction.mean():.3f}")

    tau = sampler.get_autocorr_time(tol=0)
    burn = n_steps // 2
    thin = max(1, int(np.nanmin(tau) / 2))
    flat = sampler.get_chain(discard=burn, thin=thin, flat=True)
    lnp = sampler.get_log_prob(discard=burn, thin=thin, flat=True)
    print(f"autocorr time: max {np.nanmax(tau):.0f}, median {np.nanmedian(tau):.0f} steps; "
          f"n_steps/max_tau = {n_steps / np.nanmax(tau):.1f} (want >~50); kept {flat.shape[0]} samples")

    rows, stats = summarise(names, flat, sampler.get_log_prob(flat=True), T.size)
    print(f"max lnL {stats['max_lnL']:.1f}  chi2_min {stats['chi2_min']:.1f} / {T.size} bins  BIC {stats['BIC']:.1f}")
    for r in rows:
        print(f"  {r['pulse']:11s}  " + "  ".join(
            f"{k}={v[1]:.4g} (-{v[1] - v[0]:.2g}/+{v[2] - v[1]:.2g})" for k, v in r.items()
            if k in ("A_norm", "t_peak_s", "t_v_s", "t_s")))

    np.savez_compressed(HERE / f"chain_{model}.npz", flat=flat, lnp=lnp, names=np.array(names),
                        tau=tau, acceptance=sampler.acceptance_fraction, seed=SEED, n_steps=n_steps,
                        lnp_trace=sampler.get_log_prob())
    with open(HERE / f"summary_{model}.csv", "w") as f:
        f.write("pulse,quantity,p16,p50,p84\n")
        for r in rows:
            for k, v in r.items():
                if k != "pulse":
                    f.write(f"{r['pulse']},{k},{v[0]:.6g},{v[1]:.6g},{v[2]:.6g}\n")
        for k, v in stats.items():
            f.write(f"_fit,{k},,{v:.6g},\n")
        f.write(f"_fit,max_autocorr_steps,,{np.nanmax(tau):.6g},\n_fit,n_steps,,{n_steps},\n")

    plot(model, names, flat, sampler.get_log_prob())


def plot(model, names, flat, lnp_trace):
    rng = get_rng(seed=SEED)
    draws = flat[rng.choice(flat.shape[0], size=min(100, flat.shape[0]), replace=False)]
    med = np.median(flat, axis=0)
    fig, ax = plt.subplots(3, 1, figsize=(13, 10), height_ratios=[3, 1, 1.2])
    ax[0].plot(T, Y, lw=0.4, alpha=0.5, label="n0+n1, 10-400 keV")
    for d in draws:
        ax[0].plot(T, norris_sum(T, *to_norris(d)), c="k", lw=0.3, alpha=0.1)
    m_amp, m_ts, m_t1, m_t2 = to_norris(med)
    for i, n in enumerate(names):
        ax[0].plot(T, norris_sum(T, m_amp[i:i + 1], m_ts[i:i + 1], m_t1[i:i + 1], m_t2[i:i + 1]), "--", label=n)
    ax[0].set_xlim(-5, 180)
    ax[0].set_ylabel("normalised rate")
    ax[0].legend(fontsize=8)
    ax[0].set_title(f"GRB140206B, model {model}: 100 posterior draws (black), median pulses (dashed)")
    r = (Y - norris_sum(T, *to_norris(med))) / SIG
    ax[1].plot(T, np.convolve(r, np.ones(8) / 8, "same"), lw=0.6)
    ax[1].axhline(0, c="k")
    ax[1].set_xlim(-5, 180)
    ax[1].set_ylabel("resid / sigma (8-bin mean)")
    ax[2].plot(lnp_trace, lw=0.2, alpha=0.3)
    ax[2].set_ylim(np.percentile(lnp_trace[-1], 1) - 100, lnp_trace.max() + 10)
    ax[2].set_xlabel("step")
    ax[2].set_ylabel("ln prob (walkers)")
    fig.tight_layout()
    fig.savefig(HERE / f"posterior_fit_{model}.png", dpi=90)


if __name__ == "__main__":
    main()
