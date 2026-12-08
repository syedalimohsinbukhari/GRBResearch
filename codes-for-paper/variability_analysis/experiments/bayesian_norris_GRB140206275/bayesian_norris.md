# Bayesian (emcee) Norris fit of GRB140206B, n0+n1 — experiment, started 2026-12-07

**Status: experiment.** Nothing in the pipeline reads these outputs. The user asked for it ("can we use a bayesian
estimator ... using emcee", then "let's take it as an experiment"). The design choices below are Claude's unless noted.

## Why

After n3 was dropped (decision 2026-12-07, `REVIEW_FINDINGS.md`), the least-squares fit (`fitter_GRB140206B.py`) of
the n0+n1 light curve had three problems:

1. **A flat direction.** For a pulse with $\tau_1\gg\tau_2$, $t_s$ slides far before the pulse with little change in
   $t_\text{peak}$ or $t_v$. The optimizer stops at arbitrary points along it: TR6 went to $t_s=-46$ s, then to
   $-133$ s. The linearised covariance there is poor ($\texttt{mc\_kept\_fraction}$ 0.50–0.73).
2. **The TR3 spike.** The old n0+n1+n3 fit's TR3 pulse ($t_\text{peak}=23.8$ s, $t_v=1.02$ s, $A=0.05$) is not
   recovered. n3's light curve has the same shape as n0+n1 (scaled ×2.21; ratio 0.40–0.45 across 11–32 s, including
   22.5–25 s). So the question is whether n0+n1 supports that pulse at all.
3. **An unweighted fit.** `curve_fit` ran with no per-bin errors, so it gives no proper goodness of fit and no
   model comparison.

## What the script does (`bayes_norris.py MODEL [N_STEPS]`)

- **Data.** n0 and n1, 10–400 keV, background-subtracted, summed, and peak-normalised exactly as `get_summed_lc`
  does. The window is $-20\le t\le180$ s (3125 bins of 64 ms). Per-bin $\sigma$ combines the `.dat` files' rate and
  background errors in quadrature, across channels (`lightcurve_data(errors=True)`, post-BUG-22) and across
  detectors. **Check:** before the trigger, the median model $\sigma$ is 0.0190 and the actual scatter of $y$ is
  0.0194.
- **Likelihood.** Gaussian, $-\tfrac12\sum(y-m)^2/\sigma^2$. At 64 ms the counts per bin are in the hundreds or more,
  so a Gaussian is adequate.
- **Parametrisation.** Each pulse is sampled in $(A,\ t_\text{peak},\ \ln s,\ \ln r)$ with
  $s=\sqrt{\tau_1\tau_2}=t_\text{peak}-t_s$ and $r=\tau_1/\tau_2$ (from `../../t_peak_tv_reparametrization_idea.md`).
  $t_\text{peak}$ is then a sampled parameter, and the flat direction runs mainly along $r$.
- **Priors.** All uniform:
  - $A\in[0,2]$, and $A\in[0,1]$ for the spike.
  - $t_\text{peak}$ in a window per pulse. This window fixes the pulse's identity, so labels cannot switch:
    precursor $[-0.5,1]$; TR2 broad $[8,18]$; TR2 narrow $[12.5,15.5]$; TR3 broad $[20,28]$; TR4 $[28,32]$;
    TR6 $[100,140]$; TR3 spike $[22.5,25.5]$.
  - $\ln s\in[\ln10^{-3},\ln300]$ and $\ln r\in[\ln10^{-6},\ln10^{5}]$.
  - $t_s\ge-20$ s, the start of the data window.
  - The spike has $t_v\le3$ s, so that it cannot become a second broad pulse.
- **Models.**
  - **B6:** precursor, TR2 broad, TR2 narrow, TR3 broad, TR4 and TR6. This is the structure the bounded
    least-squares fit converges to.
  - **B7:** B6 plus the TR3 spike. B7 contains B6 (spike $A=0$), so the spike's $A$ posterior is a direct test:
    if it piles up at 0, the data do not need the spike. The BIC at the best sample is also reported. It is only a
    rough guide; a proper Bayes factor would need a nested sampler (dynesty/UltraNest), which is not installed.
- **Sampler.** emcee 3.1.6, installed into the project `.venv` for this experiment and **not** added to
  `pyproject.toml`. It uses 64 walkers, a DE/snooker move mix (better than the default stretch move on long,
  correlated ridges), 20000 steps, the first half discarded, and thinning by half the shortest autocorrelation
  time. Walkers start in a tight ball around least-squares values. The seed is `seed_from_name(__file__)`
  (SEEDING.md convention); it sets both the walker initialisation and emcee's `random_state`. Likelihood
  evaluation takes about 2 ms, run over an 8-process pool.
- **Outputs:**
  - `summary_MODEL.csv`: 16/50/84th percentiles of $A$, $t_\text{peak}$, $t_v$, $t_s$, $\tau_1$ and $\tau_2$ per pulse,
    plus max lnL, $\chi^2_\text{min}$, BIC and autocorrelation.
  - `chain_MODEL.npz`: thinned flat samples and the lnprob trace.
  - `posterior_fit_MODEL.png`: 100 posterior draws over the data, residuals in $\sigma$, and the lnprob trace.

## Judgement calls that could reasonably go another way

- **Prior on $r$.** For a pulse on the flat direction, the $t_s$/$\tau_1$ posteriors are set by the $\ln r$ prior
  range, not by the data. $t_v$ and $t_\text{peak}$ should not be. The 2026-12-07 profile of the TR6 pulse
  (least squares, $t_s$ fixed from $-46$ to $60$ s) gave $t_v$ 22.7–23.1 s for a 1.5% change in residual sum.
- **The $t_\text{peak}$ windows** encode the pulse structure. They are a model choice, the same one the
  least-squares p0 encodes, but stated explicitly here.
- **Data window** $-20$ to $180$ s, not the full $-133$ to $481$ s. Outside it the data are background-level; the
  window only saves likelihood cost.

## Results

### First runs, 2026-12-07: 20000 steps each. Neither run has converged; read the numbers as indicative.

| | B6 | B7 |
|---|---|---|
| sampling time | 722 s | 576 s |
| mean acceptance | 0.089 | 0.047 |
| autocorrelation, max / median (steps) | 1329 / 310 | 2578 / 1926 |
| n_steps / max autocorrelation | 15 | 7.8 |
| $\chi^2_\text{min}$ (3125 bins) | 3738 | 3680 |
| BIC | 3931 | 3906 |

**B6, the better-mixed run.** In B6 the slow parameters are only TR3 broad's (up to 1330 steps) and the precursor's
(about 850). Every other pulse mixes in 260–390 steps. The reparametrisation works for TR6: $t_s=-11.6^{+10}_{-5.9}$
s wanders while $t_v=22.05^{+0.55}_{-0.59}$ s stays put.

$t_v$ in seconds, compared with the least-squares fits:

| pulse | B6 | B7 | bounded LSQ n0+n1 | committed n0+n1+n3 |
|---|---|---|---|---|
| precursor | $0.72\pm0.07$ | $0.65\pm0.06$ | 0.60 | 0.59 |
| TR2 broad | $8.34\pm0.22$ | $6.35^{+0.56}_{-0.35}$ | 6.67 | 7.09 |
| TR2 narrow | $1.73\pm0.04$ | $1.88\pm0.13$ | 1.96 | 1.88 |
| TR3 broad | $17.5^{+1.8}_{-1.5}$ | $26.4\pm3.4$ | 20.7 | — |
| TR3 spike | — | $2.93^{+0.06}_{-0.12}$ (on the 3 s cap) | — | 1.02 |
| TR4 | $3.57\pm0.11$ | $4.40^{+0.09}_{-0.11}$ | 3.47 | 3.23 |
| TR6 | $22.05\pm0.57$ | $20.63\pm0.63$ | 21.9 | 22.6 |

**The spike test.** The spike amplitude does not pile up at 0: $A=0.123^{+0.019}_{-0.030}$, and only 0.9% of samples
have $A<0.02$. $\Delta\chi^2=58$ for 4 extra parameters, and BIC prefers B7 by 26. However, the component B7 adds is
not the old spike:

- Its $t_v=2.93$ s sits against the $\le3$ s prior cap.
- Its $t_\text{peak}=25.17^{+0.22}_{-0.52}$ s sits near the window's upper edge, 25.5 s.
- The old spike was $t_\text{peak}=23.8$ s, $t_v=1.02$ s, $A=0.05$.

The data therefore want an extra component of about 3 s or wider, filling the dip at about 22–28 s between TR3
broad and TR4. It also shifts TR4 (3.57 → 4.40 s) and TR3 broad. A short, about 1 s, spike at 23.8 s is not what the
data ask for.

**Remaining residuals** (B7 plot): coherent 1–2$\sigma$ excursions near the main peak (13–15 s), on the TR4 rise
(27–30 s) and at about 126 s. $\chi^2_\text{min}/n\approx1.18$.

**What this needs before any number is used.** B7 has not converged. Its lnprob trace still rises until about 10000
steps, and some walkers sit lower than the rest, so the burn-in half is partly contaminated. Needed:

- longer runs, about 100k+ steps, or a better-tuned move mix;
- for the spike question, B7 rerun with the $t_v$ cap and the $t_\text{peak}$ window relaxed, so the extra
  component's preferred shape is not set by the prior;
- a nested sampler for a real Bayes factor.

## Files

- `bayes_norris.py`: the experiment.
- `light_curves.py`: a verbatim copy of `variability_analysis/light_curves.py` (`lightcurve_data`), per the
  "copy, don't `sys.path`" convention. Keep it in sync by hand.
- `run_B6.log`, `run_B7.log`, `summary_*.csv`, `chain_*.npz`, `posterior_fit_*.png`: outputs.

## Nested sampling (`dynesty_norris.py MODEL [N_LIVE]`) — added 2026-12-07

The user asked for the same experiment with dynesty. dynesty 3.2.0 was installed into `.venv`; it is not in
`pyproject.toml`.

**What carries over.** Data, likelihood, parametrisation and box priors are imported from `bayes_norris.py`, so
they are identical. The sampler uses `bound="multi"` and `sample="rslice"`, `dlogz=0.1`, `dynesty.pool.Pool(8)`,
and seed `seed_from_name(__file__)`. It checkpoints to `dynesty_MODEL.save`.

**The constraints.** The two non-box constraints ($t_s\ge-20$ s; the spike's $t_v$ cap) return
$\ln L=-\infty$. They therefore truncate the prior, and $\ln Z$ is relative to the full box. A model pays for the
fraction of its box that the constraints remove, which is the honest Occam cost of those constraints. The printed
lnL leaves out the Gaussian normalisation constant. It is the same for every model, so it cancels in Bayes factors.

**Models.** B6 and B7 as in the emcee runs, plus **B7r**: B7 with the extra component relaxed to $t_v\le10$ s and
$t_\text{peak}\in[22,28]$ s. In the emcee B7 run that component sat against both limits.

**Settings.** CLI: `MODEL [--n-live N] [--dlogz X] [--max-iter N] [--resume]`. The defaults are 250 live points and
`dlogz` 0.5; the user asked for 0.5 rather than 0.1. `--max-iter` marks a smoke test, so outputs get a `_smoke` suffix
and never overwrite a real run. `--resume` continues from the model's checkpoint (written every 60 s); `--max-iter`
on a resume counts from the resume point.

**Identifiability constraints, added after a smoke test.** `TV_ORDER` requires $t_v$(TR2 broad) > $t_v$(TR2 narrow),
$t_v$(TR3 broad) > $t_v$(TR4), and $t_v$(TR3 broad) > $t_v$(spike or extra). Each pair otherwise admits a mirror
solution with the roles swapped. A 25-live-point B6 run without them stopped (at `dlogz` 0.5) in such a mode: TR2
broad and narrow swapped, TR3 broad pinned at the 28 s window edge doing TR4's job, and max lnL $-3648$ against
emcee's $-1869$. Nested sampling ends confidently in whatever mode its live points occupy. Every fit so far satisfies
the orderings. They apply to all three models, so they do not bias the Bayes factors beyond the extra component's
own pairing. The log now compares max lnL with the emcee best (`EMCEE_BEST_LNL`) and warns when it is more than
10 below.

### Smoke tests, 2026-12-07 (outputs deleted; recorded here)

1. B6, B7 and B7r at 50 live points for 300 iterations: all build, sample and write outputs, in 18–22 s each.
2. Resume: B7r was killed after 80 s, with the checkpoint at iteration 1329. `--resume` continued from 1329 to
   4330. (A resume after a run that ended *normally* does nothing: its checkpoint is already final.)
3. Natural `dlogz`=0.5 termination, B6 with ordering constraints at 50 live points: 196 s, 5537 iterations,
   850k calls (about 4300 calls/s), $H=105$ nats, $\ln Z=-2010.3\pm1.4$, max lnL $-1899$. That is 30 below emcee:
   all pulses match emcee except TR3 broad, which sat in a different mode ($t_\text{peak}=20.2$ s at its window
   edge, $t_v=43$ s). Too few live points; more is the fix. Run time scales about linearly with live points
   (roughly 4 min per 50).

### Results

Overnight run, 2026-12-08: 1000 live points, `dlogz` 0.5, run in sequence 00:10–03:57. All three terminated
normally.

| | B6 | B7 | B7r |
|---|---|---|---|
| time, iterations | 3958 s, 99k | 4562 s, 112k | 4617 s, 111k |
| $\ln Z$ | $-1972.46\pm0.31$ | $-1947.18\pm0.33$ | $-1940.95\pm0.33$ |
| $H$ (nats) | 92.3 | 104.5 | 103.8 |
| max lnL ($\chi^2_\text{min}$, 3125 bins) | $-1872.2$ (3744) | $-1833.6$ (3667) | $-1828.1$ (3656) |
| vs emcee best | 3.1 below (ok) | 6.6 *above* | (no emcee run) |

Bayes factors: $\ln B_\text{B7/B6}=25.3\pm0.5$, $\ln B_\text{B7r/B6}=31.5\pm0.5$, $\ln B_\text{B7r/B7}=6.2\pm0.5$.
All exceed the usual "decisive" threshold of 5.

$t_v$ (s) by pulse:

| pulse | B6 | B7 | B7r |
|---|---|---|---|
| precursor | $0.72\pm0.07$ | $0.43\pm0.05$ | $0.71\pm0.08$ |
| TR2 broad | $8.30\pm0.26$ | $6.74^{+0.46}_{-0.35}$ | $8.38\pm0.23$ |
| TR2 narrow | $1.73\pm0.05$ | $1.91\pm0.08$ | $1.72\pm0.04$ |
| TR3 broad | $17.4^{+2.3}_{-1.7}$ ($t_\text{peak}$ 24.1) | $43.2\pm4$ (pedestal, $t_s=-7.4$) | $17.4^{+2.5}_{-1.8}$ ($t_\text{peak}$ 23.7) |
| extra | — | $2.93$ at the 3 s cap, $t_\text{peak}$ 25.2 | $0.99^{+0.14}_{-0.11}$, $t_\text{peak}$ **27.97**, at the 28 s edge |
| TR4 | $3.57\pm0.12$ | $4.33\pm0.13$ | $3.15\pm0.14$ |
| TR6 | $22.0\pm0.6$ | $20.5\pm0.7$ | $22.2\pm0.6$ |

**Reading.**

- **Where the extra component sits.** In B7r, with its prior relaxed, the extra component is a narrow pulse
  ($t_v\approx1$ s) starting at 27.5 s and peaking at 27.97 s, against the window's upper edge (28 s). That is
  *inside TR4* (26.752–59.776 s), on the TR4 rise, and not in TR3. TR4's own rise steepens ($t_s=28.66$ s). The data
  prefer an extra narrow feature at the TR3/TR4 boundary over the old TR3 spike at 23.8 s. B7, with its cap and window,
  instead forces a 3 s component at 25 s, and its TR3 broad pulse falls into the pedestal mode.
- **TR3 broad is stable.** In B6 and B7r alike it is $t_v\approx17.4$ s with $t_\text{peak}\approx24$ s.
- **Stable everywhere.** TR2 narrow, TR6 and the precursor; and TR4 in B6/B7r.

**Caveats.**

1. **A pinned component.** The B7r extra component is on a prior edge, so its location is not settled. A run with
   the window extended to about 32 s is needed.
2. **The Bayes factors.** They measure "one more pulse fits better", not "a physical pulse at this location".
   $\chi^2_\text{min}/n\approx1.17$, with coherent residuals at 13–20 s and at about 125 s. In a misspecified model,
   adding flexibility anywhere is rewarded heavily with 3125 bins, so decisive values are expected.
3. **The downstream rule would switch TR4's pulse.** `lorentz_factor.py` picks the pulse with $t_\text{peak}$ closest
   to the LAT photon. TR4's photon is at 27.498 s, so on B7r it would pick the extra component (0.47 s away; $t_v$
   0.99 s) over TR4 (2.5 s away; $t_v$ 3.15 s).


## B7w and B7u: extra component widened, and left free — added 2026-12-08, for the Xeon machine

These models were requested by the user after B7r's extra component sat at its 28 s window edge.

- **B7w:** the extra component's $t_\text{peak}\in[22,32]$ s, $t_v\le10$ s. The window now overlaps TR4's $[28,32]$, so
  one more `TV_ORDER` pair applies: TR4 is wider than the extra component, as it was in B7r (0.99 s against 3.15 s).
- **B7u:** the extra component is free. Its $t_\text{peak}$ may lie anywhere in the data window $[-20,180]$ s, with no
  $t_v$ cap and no ordering against the other pulses. Only $t_s\ge-20$ s applies, as for every pulse. The six base
  pulses keep their windows and orderings; without them they swap labels among themselves (B6 smoke test above).
  B7u therefore asks where the data most want a seventh pulse. Expect a multimodal posterior for it: candidates are
  about 28 s, the 13–20 s residuals and about 125 s.
- **Stuck-mode reference.** `REFERENCE_BEST_LNL` uses dynesty B7r's best lnL, $-1828.1$, for both models. Checked:
  B7r's best point lies inside both priors and gives exactly lnL $-1828.12$ in B7r, B7w and B7u. A real run should
  therefore reach about $-1828$ or better, and the log warns if it ends more than 10 below.
- **Other changes.** `--n-proc` sets the pool size (default 8; the Xeon has 40 logical CPUs). `bayes_norris.py` now
  imports emcee inside `main()`, so the dynesty runs need only dynesty installed. The extra-component log line now
  also prints $t_\text{peak}$ percentiles.
- **Smoke tests,** 50 live points for 300 iterations, local machine: B7w 28 s (8 processes) and B7u 33 s
  (4 processes). Both build, sample and write `_smoke` outputs, with the intended ordering pairs.

**To run on the Xeon** (`/mnt/DRIVE1/PycharmProjects/GRBResearchWork`). Copy `bayes_norris.py`, `dynesty_norris.py`,
`light_curves.py` and this file. The folder is untracked; its `.save`/`.npz` outputs are local only. n0/n1 are
tracked in git. Then:

```bash
cd /mnt/DRIVE1/PycharmProjects/GRBResearchWork
uv pip install --python .venv/bin/python dynesty
cd codes-for-paper/variability_analysis/experiments/bayesian_norris_GRB140206275
export PYTHONPATH=/mnt/DRIVE1/PycharmProjects/GRBResearchWork/src
nohup bash -c 'for m in B7w B7u; do ../../../../.venv/bin/python -W ignore dynesty_norris.py $m --n-live 1000 --n-proc 32 > dynesty_run_$m.log 2>&1; done' > /dev/null 2>&1 &
```

### Results

Xeon run, pushed as `fe31670` and `91de56b` on `grb140206b-n0n1-bayesian`, 1000 live points. The run logs were
not committed; these numbers are from `dynesty_summary_B7{w,u}.csv`.

| | $\ln Z$ | $\ln B$ vs B6 | max lnL | $H$ |
|---|---|---|---|---|
| B6 | $-1972.46\pm0.31$ | — | $-1872.2$ | 92 |
| B7 | $-1947.18\pm0.33$ | 25.3 | $-1833.6$ | 105 |
| B7r | $-1940.95\pm0.33$ | 31.5 | $-1828.1$ | 104 |
| **B7w** | $-1903.83\pm0.34$ | **68.6** | $-1783.0$ | 111 |
| B7u | $-1913.36\pm0.36$ | 59.1 | $-1775.9$ (best) | 128 |

Both runs pass the stuck-mode check, ending 45 and 52 above the reference of $-1828.1$.

**Where the seventh component goes.** It moves every time its prior is relaxed, and always into TR4
(26.75–59.78 s):

- B7: 25 s, forced there by the window.
- B7r: 28 s, at the window edge.
- **B7w: 30.1 s**, $t_v=1.72\pm0.07$ s. It takes the TR4 peak, and "TR4" becomes a broad $t_v=8.7$ s pulse
  ($t_\text{peak}$ 31.75 s, near its 32 s edge).
- **B7u, free: 38.6 s**, unimodal (99% within 36.1–40.0 s), $t_v=4.7$ s. This is the TR4 decay shoulder
  (35–48 s); TR4 becomes 2.35 s.

The free component never goes near 24 s. With n0+n1 there is no support for a TR3 spike, and the clear need is
for a second component in the 27–48 s TR4 complex. B7u fits best (max lnL), yet B7w has the higher evidence by
9.5. That gap is the Occam cost of B7u's 200 s-wide $t_\text{peak}$ prior with no $t_v$ cap, not evidence that
30 s is the right place.

**Photon assignment under the actual downstream rule.** This is `lorentz_factor.assigned_pulse`: the latest-onset
pulse still active at $t_\text{arr}$. It was applied to 1500 posterior samples per model:

| photon | B6 | B7 | B7r | B7w | B7u |
|---|---|---|---|---|---|
| TR2 (17.9 s) | narrow, 1.73 | narrow, 1.91 | narrow, 1.72 | narrow, 1.82 | narrow, 1.69 |
| TR3 753 MeV (24.0 s) | TR3 broad, 17.5 | spike 80%, 2.9 | TR3 broad, 17.5 | TR3 broad, 29.0 | TR3 broad, 18.6 |
| TR4 (27.5 s) | TR4, 3.57 | TR4, 4.33 | broad 77% / extra 23% | broad 55% / extra 45% | TR4 51% / broad 49% |
| TR6 (105.5 s) | **TR3 broad 99%** | TR3 broad 58% | **TR3 broad 100%** | **TR3 broad 100%** | **TR3 broad 100%** |

**The assignment rule is fragile.** It picks the pulse with the *latest onset* $t_s$, which is the least
constrained Norris parameter. In these posteriors, TR6's $t_s$ wanders over about $-10^{+12}_{-7}$ s, the flat
direction, so TR3 broad (onset about 23 s), whose long tail is still "active" at 105 s, wins the TR6 photon. The
least-squares fits avoid this only because TR6's $t_s$ happened to land later: 28.4 s unbounded, 55 s bounded.
The user's 6-pulse unbounded run, with TR6 at $t_s=-46$ s, likewise gave TR6 zero LAT photons. The TR4 photon is
similarly split about 50/50 in B7r, B7w and B7u. A rule based on $t_\text{peak}$ or flux share would not depend on
$t_s$. The rule was a user decision (2026-10-02). Follow-up (2026-12-08, user decision): `lorentz_factor.py` now drops envelope pulses, whose $t_v$ exceeds every episode they lie in, before applying it (`lorentz_factor.md` §23). This settles the long-tail component; the $t_s$ dependence for ordinary pulses remains.

