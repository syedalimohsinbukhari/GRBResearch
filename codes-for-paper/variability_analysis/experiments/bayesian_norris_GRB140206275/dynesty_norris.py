"""Nested-sampling (dynesty) version of bayes_norris.py -- experiment, 2026-12-07.

Same data, likelihood, parametrisation and priors as bayes_norris.py (imported from it, same folder), but gives the
Bayesian evidence ln Z per model, so B6 / B7 / B7r can be compared by Bayes factor rather than BIC, and posteriors
that do not depend on an MCMC chain having converged.

Usage:  python dynesty_norris.py MODEL [--n-live N] [--dlogz X] [--max-iter N] [--resume] [--n-proc N]
        MODEL is B6, B7, B7r, B7w or B7u. --max-iter marks a smoke test: outputs get a "_smoke" suffix and never overwrite a
        real run's. --resume continues from MODEL's checkpoint (dynesty_MODEL[_smoke].save).

B7r is B7 with the extra TR3 component's prior relaxed (t_v <= 10 s, t_peak in [22, 28] s) -- the emcee B7 run put
that component against both of B7's limits (t_v cap 3 s, t_peak upper edge 25.5 s).
B7w widens that window to [22, 32] s (B7r's component sat at the 28 s edge); B7u leaves the extra component free
(t_peak anywhere in the data window, no t_v cap, no ordering) -- both added 2026-12-08.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import dynesty
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from dynesty import plotting as dyplot
from dynesty import utils as dyfunc

import bayes_norris as bn
from grb_research.grb_calculations import get_rng, seed_from_name

HERE = Path(__file__).resolve().parent
SEED = seed_from_name(__file__)

BASE6 = ["precursor", "TR2_broad", "TR2_narrow", "TR3_broad", "TR4", "TR6"]
_INIT_EXTRA = (0.05, 23.257, 0.162, 1.929)  # walker-start placeholder only (old n0+n1+n3 TR3 spike); unused by dynesty
bn.PULSES["TR3_extra"] = dict(t_peak=(22.0, 28.0), amp=(0, 1), init=_INIT_EXTRA, tv_max=10.0)
bn.MODELS["B7r"] = BASE6[:4] + ["TR3_extra"] + BASE6[4:]
# B7w (2026-12-08, user): B7r's extra component sat at its 28 s window edge (t_peak 27.97 s, t_v 0.99 s), so the
# window is widened to 32 s. It now overlaps TR4's [28, 32], hence the extra TV_ORDER pair below.
bn.PULSES["TR34_extra"] = dict(t_peak=(22.0, 32.0), amp=(0, 1), init=_INIT_EXTRA, tv_max=10.0)
bn.MODELS["B7w"] = BASE6[:4] + ["TR34_extra"] + BASE6[4:]
# B7u (2026-12-08, user: "don't bound them"): the extra component is free -- t_peak anywhere in the data window, no
# t_v cap, no ordering against the other pulses. Only t_s >= the window start applies (every pulse has it). The six
# base pulses keep their windows and orderings, without which they swap labels among themselves (smoke test below).
bn.PULSES["free_extra"] = dict(t_peak=bn.T_WINDOW_S, amp=(0, 1), init=_INIT_EXTRA)
bn.MODELS["B7u"] = BASE6 + ["free_extra"]

# Identifiability: (wider, narrower) pairs whose t_v must be ordered. Without these, overlapping t_peak windows let
# pulses swap roles: a 25-live-point B6 smoke test (2026-12-07) stopped in a mode with TR2 broad/narrow swapped and
# TR3 broad doing TR4's job, at lnL -3648 against emcee's -1869. Every fit so far has these orderings.
TV_ORDER = [("TR2_broad", "TR2_narrow"), ("TR3_broad", "TR4"), ("TR3_broad", "TR3_spike"), ("TR3_broad", "TR3_extra"),
            ("TR3_broad", "TR34_extra"), ("TR4", "TR34_extra")]
# Best lnL seen so far for each model (or for a model whose best point lies inside this one's prior), for a
# stuck-mode check: emcee 20000-step runs for B6/B7; dynesty B7r (1000 live, 2026-12-08) for B7w and B7u, whose priors
# both contain B7r's best point (extra t_peak 27.97 s, t_v 0.99 s < TR4's 3.15 s).
REFERENCE_BEST_LNL = {"B6": -1869.1, "B7": -1840.2, "B7w": -1828.1, "B7u": -1828.1}


def order_pairs(names):
    return tuple((names.index(a), names.index(b)) for a, b in TV_ORDER if a in names and b in names)


def prior_transform(u, lo, hi):
    """Unit cube -> the uniform box prior of bayes_norris.make_bounds."""
    return lo + u * (hi - lo)


def log_like(theta, tv_max, pairs):
    """bayes_norris.log_prob without the box check (the transform keeps theta inside the box).

    The non-box constraints (t_s >= window start, t_v <= cap, TV_ORDER) give -inf: they truncate the prior, so ln Z
    is relative to the full box, and each model pays for the fraction of its box that the constraints remove.
    """
    amp, t_s, tau1, tau2 = bn.to_norris(theta)
    tv = bn.tv_value(tau1, tau2)
    if np.any(t_s < bn.T_WINDOW_S[0]) or np.any(tv > tv_max) or any(tv[i] <= tv[j] for i, j in pairs):
        return -np.inf
    resid = bn.Y - bn.norris_sum(bn.T, amp, t_s, tau1, tau2)
    return -0.5 * np.sum(resid**2 * bn.INV_VAR)


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("model", choices=sorted(bn.MODELS))
    ap.add_argument("--n-live", type=int, default=250)
    ap.add_argument("--dlogz", type=float, default=0.5, help="stop when the remaining ln Z is below this")
    ap.add_argument("--max-iter", type=int, default=None, help="smoke tests only; marks outputs '_smoke'")
    ap.add_argument("--resume", action="store_true", help="continue from this model's checkpoint")
    ap.add_argument("--n-proc", type=int, default=8, help="likelihood worker processes (Xeon: up to 40)")
    return ap.parse_args()


def main():
    args = parse_args()
    model, n_live = args.model, args.n_live
    tag = f"{model}_smoke" if args.max_iter is not None else model
    checkpoint = HERE / f"dynesty_{tag}.save"
    names = bn.MODELS[model]
    lo, hi, tv_max = bn.make_bounds(names)
    ndim = len(lo)
    # Gaussian normalisation, so ln Z is a true evidence (constant across models; cancels in Bayes factors)
    ln_norm = -0.5 * np.sum(np.log(2 * np.pi / bn.INV_VAR))
    print(f"{tag}: ndim={ndim} n_live={n_live} dlogz={args.dlogz} max_iter={args.max_iter} resume={args.resume} "
          f"n_proc={args.n_proc} order_pairs={[(names[i], names[j]) for i, j in order_pairs(names)]} "
          f"n_data={bn.T.size} (lnL below excludes the constant {ln_norm:.1f})", flush=True)

    t0 = time.time()
    with dynesty.pool.Pool(args.n_proc, log_like, prior_transform, logl_args=(tv_max, order_pairs(names)), ptform_args=(lo, hi)) as pool:
        if args.resume:
            sampler = dynesty.NestedSampler.restore(str(checkpoint), pool=pool)
        else:
            sampler = dynesty.NestedSampler(pool.loglike, pool.prior_transform, ndim, nlive=n_live, bound="multi",
                                            sample="rslice", rstate=np.random.default_rng(SEED), pool=pool)
        sampler.run_nested(dlogz=args.dlogz, maxiter=args.max_iter, print_progress=False,
                           checkpoint_file=str(checkpoint), resume=args.resume)
    res = sampler.results
    n_live_used = sampler.nlive  # from the checkpoint on --resume, not the CLI flag
    print(f"sampling took {time.time() - t0:.0f} s; niter={res.niter} ncall={int(np.sum(res.ncall))}", flush=True)

    ln_z, ln_z_err = res.logz[-1], res.logzerr[-1]
    info_h = res.information[-1]
    weights = np.exp(res.logwt - ln_z)
    post = dyfunc.resample_equal(res.samples, weights, rstate=get_rng(seed=SEED))
    max_lnl = res.logl.max()
    print(f"ln Z = {ln_z:.2f} +/- {ln_z_err:.2f}  information H = {info_h:.1f} nats  max lnL = {max_lnl:.1f} "
          f"(chi2_min {-2 * max_lnl:.1f}); {post.shape[0]} equal-weight posterior samples")
    if model in REFERENCE_BEST_LNL:
        gap = REFERENCE_BEST_LNL[model] - max_lnl
        print(f"  max lnL vs reference best ({REFERENCE_BEST_LNL[model]}): {abs(gap):.1f} "
              + ("below" if gap > 0 else "above")
              + ("  ** WARNING: far below reference -- likely stuck in a wrong mode **" if gap > 10 else "  (ok)"))

    rows, _ = bn.summarise(names, post, res.logl, bn.T.size)
    for r in rows:
        print(f"  {r['pulse']:11s}  " + "  ".join(
            f"{k}={v[1]:.4g} (-{v[1] - v[0]:.2g}/+{v[2] - v[1]:.2g})" for k, v in r.items()
            if k in ("A_norm", "t_peak_s", "t_v_s", "t_s")))
    for k, n in enumerate(names):
        if n in BASE6:
            continue
        a, t_pk = post[:, 4 * k], post[:, 4 * k + 1]
        print(f"  extra component {n}: A percentiles 1/5/50/95: {np.round(np.percentile(a, [1, 5, 50, 95]), 4)}; "
              f"fraction A<0.02: {np.mean(a < 0.02):.3f}; t_peak 1/16/50/84/99: "
              f"{np.round(np.percentile(t_pk, [1, 16, 50, 84, 99]), 2)}")

    np.savez_compressed(HERE / f"dynesty_{tag}.npz", samples=res.samples, logwt=res.logwt, logl=res.logl,
                        post=post, names=np.array(names), logz=ln_z, logzerr=ln_z_err, information=info_h,
                        seed=SEED, n_live=n_live_used)
    with open(HERE / f"dynesty_summary_{tag}.csv", "w") as f:
        f.write("pulse,quantity,p16,p50,p84\n")
        for r in rows:
            for k, v in r.items():
                if k != "pulse":
                    f.write(f"{r['pulse']},{k},{v[0]:.6g},{v[1]:.6g},{v[2]:.6g}\n")
        for k, v in {"ln_Z": ln_z, "ln_Z_err": ln_z_err, "information_nats": info_h, "max_lnL": max_lnl,
                     "n_live": n_live_used, "dlogz": args.dlogz, "niter": res.niter, "ln_norm_excluded": ln_norm}.items():
            f.write(f"_fit,{k},,{v:.6g},\n")

    plot(tag, names, post)
    # dynesty's run diagnostics: live points, lnL vs ln X, posterior weights, evidence build-up
    fig, _ = dyplot.runplot(res, logplot=True)  # linear evidence underflows at ln Z ~ -2000
    fig.savefig(HERE / f"dynesty_runplot_{tag}.png", dpi=80)


def plot(model, names, post):
    rng = get_rng(seed=SEED)
    draws = post[rng.choice(post.shape[0], size=min(100, post.shape[0]), replace=False)]
    med = np.median(post, axis=0)
    fig, ax = plt.subplots(2, 1, figsize=(13, 8), height_ratios=[3, 1])
    ax[0].plot(bn.T, bn.Y, lw=0.4, alpha=0.5, label="n0+n1, 10-400 keV")
    for d in draws:
        ax[0].plot(bn.T, bn.norris_sum(bn.T, *bn.to_norris(d)), c="k", lw=0.3, alpha=0.1)
    m = bn.to_norris(med)
    for i, n in enumerate(names):
        ax[0].plot(bn.T, bn.norris_sum(bn.T, *(x[i:i + 1] for x in m)), "--", label=n)
    ax[0].set_xlim(-5, 180)
    ax[0].legend(fontsize=8)
    ax[0].set_title(f"GRB140206B, dynesty model {model}: 100 posterior draws (black), median pulses (dashed)")
    r = (bn.Y - bn.norris_sum(bn.T, *bn.to_norris(med))) / bn.SIG
    ax[1].plot(bn.T, np.convolve(r, np.ones(8) / 8, "same"), lw=0.6)
    ax[1].axhline(0, c="k")
    ax[1].set_xlim(-5, 180)
    ax[1].set_ylabel("resid / sigma (8-bin mean)")
    fig.tight_layout()
    fig.savefig(HERE / f"dynesty_fit_{model}.png", dpi=90)


if __name__ == "__main__":
    main()
