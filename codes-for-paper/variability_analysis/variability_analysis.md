# Variability timescale (t_v) via manually-seeded joint Norris fit — GRB131014A

> **Status as of 2026-10-20 (header added by the documentation sweep; the body below is historical and is left as written, per this file's append-don't-rewrite convention).**
>
> - **"Not yet wired into `lorentz_factor.py`'s `Gamma_min` pipeline" (and the similar "not yet done / not yet fed back" sentences below) is superseded.** The Norris-measured $t_v$ has fed `Gamma_min` since 2026-09-27 (`lorentz_factor.md` §11), the pulse-to-episode rule was changed to the fitters' own rule on 2026-10-02 (`lorentz_factor.md` §15; last section of this file), and the three no-redshift fitters feed the paper's redshift-sweep tables (`seed_registry.yaml`: `active`).
> - **Current canonical state, read from the four `norris_fit_results_GRB*.csv` and `fitter_GRB*.py` on 2026-10-20** (every fit: summed NaI detectors, 10-400 keV, joint `NorrisFitter` with `max_iterations=20000`, fit window = the light curve's full range, `n_samples=10000`; seeds equal those in `seed_registry.yaml`):
>
> | burst | pulses | fit window [s] | LAT photon floor | seed | episodes with a Norris row in the CSV | write-up in this file |
> |---|---|---|---|---|---|---|
> | GRB080916C | 6 | -25.9 to 300.6 | 1000 MeV | 3806256479 | EX0, TR1-TR5, EX1 (8 rows) | dedicated section, but it describes the superseded 8-pulse and 7-pulse stages |
> | GRB131014A | 5 | -135.9 to 478.4 | 100 MeV | 1210250649 | EX0, TR1, TR2, EX1 (9 rows) | full main-section write-up, for the old `[-1, 10]` s window |
> | GRB140206B | 7 (single COMPLEX-style model) | -133.2 to 481.2 | 100 MeV | 23314306 | TR2, TR3, TR4, TR6 (7 rows; EX0/TR1/TR5 fall back to duration) | none of its own; spread over the window-widening, 2026-09-24 and "Files here" sections |
> | GRB231129C | 6 | -138.5 to 475.8 | 100 MeV | 3915483327 | EX0, TR1, TR2, EX1 (12 rows) | none of its own; window-widening section, 2026-09-27 section and "Files here" |
>
> - **What is still missing (not written up anywhere in this file; stated here rather than invented).** `PHASE5_TV_PLAN.md` says only GRB131014A has main-section coverage and the other three are partial; that remains true. (1) No "What the code computes / judgement calls / validation / results" sections for GRB140206B and GRB231129C. (2) GRB080916C has no write-up of its *current* 6-pulse full-range fit (only the 2026-09-23 re-run bullet and the CSV). (3) The GRB131014A write-up predates the move to the full-range window: the old `[-1, 10]` s window, "5 pulses over the EX0/TR1/TR2/EX1 region" and the 2026-09-07 results table are historical (see the dated update under "Results"). (4) The SIMPLE model for GRB140206B and the 5-pulse GRB231129C model described in "Files here" are no longer the production scripts; the SIMPLE script `fitter_GRB140206275_simple.py` no longer exists (see the restructure note below). (5) The quality gate (`mc_kept_fraction >= 0.5`) and the fallback-to-duration logic live in `lorentz_factor.md` §11.1, not here. Deciding whether to write (1)-(3) up now, or leave this file as a historical log and point readers at the CSVs and `lorentz_factor.md`, is a user call.

**Filenames below are historical, 2026-09-26 restructure note.** The four per-burst top-level scripts
this file's history refers to as `fitter.py`, `fitter_GRB080916C.py`, `fitter_CLAUDE_GRB131014215.py`
and `fitter_GRB140206275_simple.py` (plus the SIMPLE-model outputs) no longer exist under those names.
They were consolidated into a shared `shared_utilities.py` module plus one canonical script per burst,
named after the burst's paper name: `fitter_GRB080916C.py` (rewritten, not the same file the history
below describes), `fitter_GRB131014A.py`, `fitter_GRB140206B.py`, `fitter_GRB231129C.py` — each writing
`norris_fit_results_<paper name>.csv`/`norris_fitted_<paper name>.png/.pdf` (e.g.
`norris_fit_results_GRB080916C.csv`), not the light-curve-directory-named files described in most of
this document. The per-burst `GRB<light-curve-name>/` subfolders (`GRB080916009/`, `GRB131014215/`,
`GRB140206275/`, `GRB231129779/` — the separate normalized-vs-unnormalized full-range comparison track)
are unaffected by this rename. Everything else in this file describes the state as it was found/built at
the time, per this project's append-don't-rewrite convention -- not updated retroactively for the rename.

Companion to `GRBResearchWork/PHASE5_TV_PLAN.md`, which documented the earlier automated
(MEPSA/scipy peak-detection + per-window local fit) pipeline for this same Phase 5 goal. That pipeline's
source files (`variability_timescale/norris_fit.py`, `variability_timescale.py`, etc.) have since been
deleted — see `PHASE5_TV_PLAN.md`'s 2026-09-16 status update — so this folder is now the only live track.
This folder is a **separate, manually-driven track**, worked one GRB at a time starting with GRB131014A on
2026-09-07 after the automated pipeline stalled on GRB080916C's TR2 (zero MEPSA detections even with
padding, because TR2's true shape is one broad, smoothly-declining pulse with no local excess for a spike
detector to find — see the MEPSA-fallback discussion in this session's history). GRB140206B
(`fitter_GRB140206B.py` + a `_simple` variant) and GRB231129C (`fitter_GRB231129C.py`) were fit in
this same manual style in a later session (2026-09-15/16), and GRB080916C (`fitter.py`) followed
in a session on 2026-09-16/17, originally as an 8-pulse fit (`norris1`-`norris6` plus a `norris2-1`/
`norris2-2` split of `norris2`'s tail) — **reverted 2026-09-22, user decision**, back to the standard
7-pulse model (`norris1`-`norris6` plus one extra pulse at $t_s\approx20$s inside TR3) already
independently validated via the window-widening/residual-SSE diagnostic in
`experiments/window_sensitivity_GRB080916009/`; see the "Reversion" note atop the dedicated section below
for the (now-superseded) 8-pulse work — **none of the three are yet written up below** — the "What the code
computes" / "Every judgement call" / "Results" sections that follow describe the GRB131014A fit only; see
each script's own docstring/comments and the sections further down for the other three bursts until this
note is extended. Not yet wired into `lorentz_factor.py`'s `Gamma_min` pipeline — same deliverable-boundary
stance as the abandoned automated pipeline.

**Related but separate track, `experiments/new_three_model/` — added 2026-09-25, closed for now
2026-09-26.** A standalone reparametrization exercise: fitting `(A, t_peak, t_v)` at a fixed
asymmetry ratio $r_0=\tau_1/\tau_2$ (chosen per pulse via a $\chi^2$ profile scan) instead of the
standard 4-parameter `(A, t_s, \tau_1, \tau_2)` form used everywhere else in this folder, specifically
to remove the $\tau_1{\leftrightarrow}\tau_2$ degenerate direction behind several findings below (the
"unresolved" GRB131014A pulses 1/2, GRB080916C's dropped 7th pulse, GRB140206B's own sloppy-parameter
`t_v` behavior in the section below). Fully implemented and tested (own spec, `norris_3param_spec.md`
in that folder), validated on synthetic data and two real bursts (GRB231129C, and a blind 5-pulse
discovery test on GRB131014A) — see that folder's own `norris_3param_reduction.md` and `PROGRESS.md`
for the full method note and chronological detail; not duplicated here. **Not wired into
`norris_fit.py`** (what every `fitter*.py` in this folder actually imports) — closed per user decision
once its immediate motivating case (GRB140206B's comparison, resolved a different way below) was
settled, not because the method failed.

**Open cross-burst issue, flagged 2026-09-18 — resolved 2026-09-23.** Every fit in this folder (all four
bursts) used to use only a single NaI detector (`nai_data[0]`) — documented at the time as `n3` for GRB080916C,
`na` for GRB131014A, `n3` for GRB140206B, `n7` for GRB231129C — rather than summing across the GRB's full
NaI detector set, unlike the convention typical of published GRB analyses. This wasn't a deliberate choice
recorded anywhere — it's just what every `fitter*.py`/`window_sensitivity.py` script had done since the
very first one. **The "whichever sorts first alphabetically" part of that original note was itself
wrong — see BUG-23's cross-burst extension below**, found while verifying whether the other three bursts
share GRB080916C's detector-selection bug.

**Fix (2026-09-23, user decision): sum every NaI detector, raw, no per-detector normalization.** Rather than
patch the single-detector pick (which would have meant hardcoding a per-burst detector name, per BUG-23's
original writeup below), every `fitter*.py`/`window_sensitivity.py` script now sums all of a burst's NaI
detectors' background-subtracted count rates directly — each detector's own effective area/viewing angle is
trusted to weight its own contribution, rather than peak- or integral-normalizing each detector to equal
weight first, or applying an angle/effective-area-weighted combination. This was an explicit choice among
those alternatives, not a default — the user picked raw summing specifically because it matches the one
existing precedent already in this file (the GRB080916C ROOT cross-check's "n3+n4 summed" light curve,
described further down). It also closes BUG-23 structurally rather than patching it: there is no longer a
single detector to mis-pick, so `os.listdir()` order can never matter for any burst, present or future.
Each script asserts every detector's time grid matches the first before summing (confirmed identical for
all four bursts' full detector sets by direct check, not assumed, across all 4 files' data). Applied to all
9 affected scripts (5 `fitter*.py` + 4 `window_sensitivity.py`); all compile.

**All four bursts re-run, 2026-09-23 — all converge; every `norris_fit_results_*.csv`/plot in this folder
now reflects the summed-detector fit, not the pre-fix single-detector one.**

- **GRB231129C**: converged cleanly, existing 5-pulse seed unchanged. `mc_kept_fraction` improved for every
  pulse (e.g. 0.35→0.72, 0.94→0.99) — a genuine S/N gain from combining detectors here, not dilution.
- **GRB140206B**: both the SIMPLE/COMPLEX pair (`fitter_GRB140206B.py`) and the `_simple.py` variant
  converged cleanly, existing seeds unchanged.
- **GRB131014A**: initially failed (`RuntimeError: Optimal parameters not found`) with both the original
  seed and one reconverged from the old single-detector fit. Diagnosed as a pure iteration-budget issue —
  both seeds land on the identical solution once `NorrisFitter`'s default `max_iterations=5000` is raised to
  20000 (the summed 3-detector curve peaks at ~130,030 cts/s vs. the single-detector curve's ~44,084, needing
  more optimizer steps to settle). Fixed with `max_iterations=20000` in `fitter_GRB131014A.py`
  (also applied to `fitter.py` as a precaution). Converged parameters match the old single-detector fit
  closely (`t_peak`s agree to <0.01s), confirming this was purely a budget issue, not a different optimum.
- **GRB080916C**: converged, but pulse 7 (`t_s≈20`, inside TR3, the pulse added in the 2026-09-22 7-pulse
  reversion) landed on a genuinely different, degenerate optimum on the summed curve: `tau2` collapsed from
  1.02 to 0.0087 and `mc_kept_fraction` from 0.52 to 0.05 — a visible near-delta-function spike in the plot
  at t≈20.5s. Checked against the raw summed data directly: that region sits at ~1650-1700 cts/s against a
  ~1000-1800 cts/s noisy floor throughout the whole t=17-23s window, i.e. no real standout feature — the fit
  was overfitting two noisy bins. Confirmed this wasn't a seed or iteration-budget artifact: the original
  seed and one reconverged from the old single-detector fit land on the same degenerate solution, at every
  iteration budget tried up to 50000. **User decision (2026-09-23): drop this pulse**, reverting to the
  6-pulse model (`P0_6`, already an independent baseline in
  `experiments/window_sensitivity_GRB080916009/window_sensitivity.py`'s own 6-vs-7-pulse check) rather than
  bound `tau2` or reseed via the residual-subtraction technique used elsewhere in this file. Verified before
  applying: dropping the pulse leaves the other six essentially undisturbed — every other pulse's
  `t_peak`/`t_v`/`A` matches the (still-degenerate) 7-pulse fit's corresponding pulse within ordinary
  `t_s`<->`tau1`-degeneracy noise (largest `t_peak` shift 0.03s), and total SSE rises only ~0.4% (7.202e7 vs
  7.173e7, physical-units counts/s²) — the expected signature of removing a pulse that was fitting noise
  rather than signal. Applied to `fitter.py`; the regenerated plot confirms the spike is gone and the other
  six pulses track the data the same way as before.

**Checked, not assumed: GRB080916C's LAT-photon-to-pulse assignment is unaffected by dropping pulse 7.**
Compared the printed photon-arrival/pulse table between the 7-pulse and 6-pulse runs directly — identical,
all 14 photons assigned to pulse 3 or pulse 4 in both. The removed pulse never had any photons assigned to
it to begin with (its `t_s≈20` onset always lost the nearest-preceding-onset/active-threshold competition to
pulse 4's broad, already-active TR3 pedestal), so dropping it changes nothing about the photon table.

**Not yet done:** none of these four re-fits have been fed into `lorentz_factor.py`'s `Gamma_min` pipeline —
same deliverable-boundary stance as always (§ above).

**Standalone follow-up, 2026-09-23: `experiments/normalized_vs_unnormalized_fit/`.** Prompted by the
question of whether this folder's `y /= Y_MAX_CTS_PER_S` normalization step (used by every `fitter*.py`)
changes the fit result. Full writeup, method, and results in that folder's `comparison.md`; short version:

- Tested a from-scratch unnormalized alternative (raw counts/s, `scipy.optimize.least_squares` with an
  explicit `x_scale` array, bypassing `pymultifit` entirely) against the production normalized method, for
  all four bursts. **Normalization changes nothing about the physics** — SSE agrees to within 0.15% for
  every burst, most pulse parameters agree to <1%. `comparison.md`'s companion file,
  `why_not_unnormalized_fitting.md`, is a standalone reviewer-facing answer to "why wasn't the raw light
  curve fit directly", kept as a backup in case this is ever asked about the paper's methodology.
- The comparison also independently corroborated the GRB080916C pulse-5 drop above (that pulse diverged
  sharply between methods before it was known to be degenerate in production) and led to a GRB140206B
  follow-up: widening the fit window to the light curve's own `t.min()`/`t.max()` resolves pulse 7's
  window-edge pinning but destabilizes pulse 6 instead (same `tau2`-collapse pathology as GRB080916C's
  dropped pulse); re-seeding pulse 6's `(tau1, tau2)` from `(83, 1.1)` to a neutral `(1, 1)` at amplitude
  `A=0.2` (found by trial — `A=0.23` converges too, but lets the pulse drift out of its intended
  $t\approx23$s region and destabilizes two other pulses instead) fixes both pulses 6 and 7 simultaneously,
  with SSE matching the original-seed fit (not an artificially lower one bought with a worse
  decomposition). This is recorded in `comparison.md` as a **diagnosed, recommended configuration for
  GRB140206B — not yet applied to `fitter_GRB140206B.py`/`_simple.py`**, both of which still use their
  original `(-1, 160)` window and converge cleanly there. Pulse 5 remains a known, pre-existing (not newly
  introduced) weak point at the full-range window, unresolved.
- **Paper-facing follow-up, superseded 2026-09-24 — see the new section below.** `full_range_all_bursts_check.py`
  (same folder) was split into `full_range_single_burst.py` (shared logic) + one driver per burst
  (`full_range_check_GRB*.py`), specifically so each burst could run as its own process instead of one
  script blocking on all four — the combined script had been killed twice before finishing. Two of the
  four (GRB080916C, GRB140206B) ran to completion this way and **failed** the user's ≤5% `t_peak`/`t_v`
  tolerance (see below); GRB131014A/GRB231129C were killed mid-run once the session's focus moved to the
  per-burst `GRB*/` folders described next. Full detail in the new section below.

## Session update, 2026-09-24: per-burst normalized-vs-unnormalized full-range treatment

Builds on the two threads above (the `≤5%` full-range tolerance check and
`experiments/normalized_vs_unnormalized_fit/`), but promotes the comparison out of the `experiments/`
sandbox into a proper per-burst treatment with the full production machinery — episode matching,
LAT-photon-to-pulse assignment using each burst's own already-established rule, MC-propagated `t_v`, and
CSV+PNG+PDF outputs — rather than `fit_comparison.py`'s lighter point-estimate-only comparison. **The
user is planning to continue this work on a heavier machine** — this section is written so a fresh
session (here or there) can pick it up without re-deriving anything. **All of this — the split scripts,
the four new `GRB*/` folders, the standalone `fitter_GRB080916C.py`, the `window_sensitivity_GRB140206275`
split, and `t_peak_tv_reparametrization_idea.md` — is exploratory/testing work, and the user intends to
stage it for a git commit**, an explicit exception to this project's usual working-tree-only rule (same
kind of exception already made for §13's RNG/seeding overhaul and the 2026-09-23 Phase 5/BUG-23 commit —
see those sections for precedent). None of it has fed `lorentz_factor.py`'s `Gamma_min` pipeline yet, and
two of four bursts already failed the ≤5% full-range tolerance check below, so "staged for commit" here
means "this testing work is being checkpointed," not "these results are settled or paper-ready."

**`full_range_check_GRB*.py` (split from `full_range_all_bursts_check.py`), run to completion for two of
four bursts:**

- **GRB080916C**: `t_peak` stable across all 6 pulses (≤0.3%), but `t_v` exceeded the 5% tolerance on 4
  of 6 pulses (up to ~17%). **Fails** the ≤5% gate.
- **GRB140206B**: pulses 1/2/3/7 fine; pulses 4/5/6 (the already-fragile 23–28s cluster) blow far past
  tolerance — pulse 6's `t_peak` shifts 37%, `t_v` shifts 86%, even with the pulse-6 reseed from
  `experiments/normalized_vs_unnormalized_fit/comparison.md`. **Fails** the ≤5% gate.
- **GRB131014A, GRB231129C**: killed mid-run (`TaskStop`) once the session's focus moved to the per-burst
  `GRB*/` folders below — no result recorded, per this project's own "an interrupted run proves nothing"
  convention.
- **Net effect**: two of four bursts have now failed the full-range tolerance check outright, so a
  blanket switch of `lorentz_factor.py`'s `Gamma_min` input to the full range is **not** viable as a
  single decision — this looks like it will need to be a burst-by-burst (or even pulse-by-pulse) call,
  not a project-wide toggle.

**New per-burst folders, `GRB080916C/`, `GRB131014215/`, `GRB140206275/`, `GRB231129C/`** (siblings of
this file, each with `_common.py` + `fitter_normalized.py` + `fitter_unnormalized.py`). Each `_common.py`
loads the burst's full-range summed light curve once, reuses that burst's own established P0 and
photon-assignment rule (nearest-preceding-active-onset for GRB080916C, plain nearest-preceding-onset for
GRB131014A, dominant-flux for GRB140206B/GRB231129C — copied from each burst's own production
`fitter*.py`, not standardized across bursts), and exposes a `FitResult` duck-type class so
`norris_fit.tv_mc_summary()` works identically whether the fit came from a real `NorrisFitter` (normalized
method) or a bare `scipy.optimize.least_squares` result (unnormalized method — covariance derived from the
Jacobian the same way `scipy.optimize.curve_fit` does internally, `absolute_sigma=False` convention, so
both methods' `t_v` uncertainties come from the same kind of estimator). `AutoMinorLocator` is set
explicitly (same `n` on both twinned y-axes) so the count-rate/photon-energy axes' minor gridlines
actually align — `update_style()`'s default minor-tick behavior picks a different subdivision count per
axis depending on each axis's own major-tick step, so without this fix the two axes' minor ticks drift
out of alignment even when the (explicitly-set) major ticks match.

- **GRB080916C**: both methods run and agree closely — all pulses within ~2% on `t_peak`/`t_v` except the
  already-known-fragile pulse 5/TR4, whose raw `tau1` differs by 52% between two different P0 seeds tried
  in the standalone `fitter_GRB080916C.py` (see below) while `t_peak` moved only 0.05% and `t_v` only
  ~1–1.7% — a clean illustration of the `t_s`/`tau1`/`tau2` sloppy-parameter behavior discussed in
  `t_peak_tv_reparametrization_idea.md`.
  - Also promoted to a **standalone, self-contained top-level script**, `../fitter_GRB080916C.py` (no
    `_common.py` import, matching every other `fitter_*.py`'s pattern per `CLAUDE.md`'s "copy rather than
    fight sys.path") — same 6-pulse `P0`, full range, outputs suffixed `_fullrange` so they never collide
    with `fitter.py`'s own `(-1, 70)`-window results. The user has been iterating `P0` directly in this
    file since; treat its current on-disk `P0` as a live, possibly-mid-edit value, not a settled one.
- **GRB131014A**: both methods run (slow — the largest dataset of the four, ~21 min/~13 min CPU time for
  normalized/unnormalized). Pulses 3/4/5 (TR1/EX1/EX1) agree well; **pulses 1 and 2 disagree
  substantially between methods** (`t_peak` off by 128%/10%, `t_v` off by 4%/76%) — but this reproduces,
  not contradicts, this file's own already-documented finding above that pulses 1/2 are genuinely
  **unresolved** for this burst (two different seedings already gave two different answers within the
  single-method, single-window production fit; see the GRB131014A "Known limitations" section further
  down). Two different *methods* landing on two different answers here is the same underlying degeneracy
  showing up again, not a new discrepancy introduced by the normalized/unnormalized split.
- **GRB140206B**: COMPLEX (7-pulse) model only — the decomposition `fitter_GRB140206B.py` itself uses
  for its main per-episode results. Fit at the **true** full `x.min()/x.max()` range, deliberately, not
  the `(-20, 300)` partial widening `experiments/normalized_vs_unnormalized_fit/fit_comparison.py` used
  for this burst specifically (that partial widening existed only to avoid pulse 7's window-edge pinning
  at `(-1, 160)` — this folder's `_common.py` flags the true full range as a known risk for exactly that
  reason before it was run).
  - **Pulses 2 and 7 initially looked catastrophically discrepant (821%/89% on `t_peak`) — this is a
    pulse-index label swap between the two fits, not a real disagreement.** Confirmed by matching
    physical identity instead of raw index: normalized-pulse-2 (`t_peak=13.19, t_v=7.10`) matches
    unnormalized-**pulse-7** (`t_peak=13.25, t_v=7.09`) to <0.5%; normalized-pulse-7 (`t_peak=121.68,
    t_v=22.62`) matches unnormalized-**pulse-2** (`t_peak=121.50, t_v=22.80`) to <1%. The unnormalized
    optimizer converged with the ~13s pulse and the broad pedestal swapped in array position relative to
    `COMPLEX_P0`'s original order — worth remembering before trusting any raw index-to-index diff on a
    joint multi-pulse fit across two independently-converged methods.
  - Once corrected for the swap, pulses 2/3/4/6/7 all agree well (`t_peak`/`t_v` within a few percent).
    **Pulse 5 (TR3) has a real, non-swap 21% `t_v` disagreement** (1.089s normalized vs. 0.864s
    unnormalized) despite similar `mc_kept_fraction` (~0.78) in both methods — genuinely open, not yet
    diagnosed. Worth checking first on the heavier machine.
  - Pulse 1 shows a 101% `t_peak` difference but is trivial in absolute terms (0.045s vs 0.091s, both
    essentially at the trigger) — checked against every other pulse and ruled out as a swap.
  - **RESOLVED, 2026-09-26 — this whole bullet describes a stale intermediate state.** Root cause
    traced to `GRB140206275/_common.py`'s `P0` carrying two originally-"# replaceable" pulses (near
    t=0, at t=15s) that were being toggled on/off by hand-editing comment lines in one shared list —
    this caused the 21% (here) and later a 31.5%/5.58% (further iterations, see
    `normalized_vs_unnormalized_full_range_comparison_2026-09-24.md`) `t_v` gap on this same pulse
    depending on which pulses happened to be active, and twice caused a worse failure mode (mismatched
    pulse counts between the normalized/unnormalized CSVs, no valid comparison at all). Fixed by
    replacing the toggle with two permanent, fully-explicit seed arrays: `P0` (near-t=0 pulse out,
    t=15s pulse in — the family of configurations that produced this section's 21%/31.5% gaps;
    historical record only, `fitter_{normalized,unnormalized}_p0.py`) and `Q0` (near-t=0 pulse in,
    t=15s pulse out — worst gap now **2.15%**, **DEFINITIVE**, user decision, via the canonical
    `fitter_{normalized,unnormalized}.py`). No open items remain for this burst. Committed as
    `[main-minor-100]`.
- **GRB231129C**: folder built (`_common.py` + both drivers), **not run to completion in this track**.
  Superseded mid-session: the user found GRB231129C's light curve/detector set had changed significantly
  (more NaI detectors than previously accounted for) and is handling that burst's refit manually, directly
  in production `fitter_GRB231129C.py` (working-tree edits as of this writeup: `START1/END1` widened to
  `(-inf, inf)`; `P0` replaced with converged parameters read off the `window_sensitivity_GRB231129779`
  widest-window run) rather than through the `GRB231129C/` folder. **As of this writeup that file is
  mid-interactive-edit** (`nf.dry_run(); plt.show()`, no `nf.fit()` call active) — not a finished result.
  The `GRB231129C/fitter_normalized.py` driver in the new folder was independently left mid-edit too
  (debug prints, a temporary 4-pulse `P0`, `plt.show()`) by the same exploration — neither should be
  trusted as settled until re-run cleanly.

**`experiments/window_sensitivity_GRB140206275/window_sensitivity.py` also split** the same session, into
`window_sensitivity_common.py` (shared light-curve loading + a `run_model(model_name, p0, also_track=...)`
function) plus `window_sensitivity_simple.py`/`window_sensitivity_complex.py` — same reasoning as the
`full_range_check_GRB*.py` split (independent, individually re-runnable). The original combined script and
its pre-split outputs are preserved verbatim in `_backup_2026-09-24_pre_split/` before removal. Re-running
COMPLEX reproduced the pre-split findings essentially exactly (pulse 6 the fragile one, `mc_kept_fraction`
0.41→0.37→0.58 non-monotonically across narrow/wide/widest; pulse 7 the actual pedestal, healthy monotonic
improvement 0.90→0.97→0.98) — confirms the split didn't change anything, as intended.

**Speculative, not scheduled:** `t_peak_tv_reparametrization_idea.md` (this folder) sketches refitting the
Norris pulse directly in `(t_peak, t_v, r=tau1/tau2)` instead of `(t_s, tau1, tau2)`, with a full
closed-form derivation of the change of variables, and explains why it targets a different (more central)
degeneracy than this project's earlier `(tau, xi)` reparametrization attempt (which left `t_s` as a direct
fit parameter and never actually decoupled the dominant `t_s`<->`tau1` degeneracy — see that section
further down). Written to solicit outside review before deciding whether it's worth a real trial; not
implemented, not on any to-do list.

**BUG-23 extended to all four bursts, 2026-09-22 (verification, no fix applied yet — see `BUGS.md`).**
Checked every burst's *current* `os.listdir()[0]`-picked detector against its *committed* CSV's
`y_max_cts_per_s` (which pins the detector actually used when those results were generated, cross-checked
against each candidate `.dat` file's own peak count rate):

| GRB | documented/committed detector | current `os.listdir()[0]` | live-broken right now? | would `sorted()` fix it? |
|---|---|---|---|---|
| GRB080916C | `n3` | `n4` (pre-fix) | was, now fixed | yes — but only because `n3 < n4`, a coincidence, not a principled fix |
| GRB131014A | `na` | `nb` | **yes, unfixed** | no — `sorted(['n9','na','nb'])[0] = 'n9'`, still wrong |
| GRB140206B | `n3` | `n0` | **yes, unfixed** | no — `sorted(['n0','n1','n3'])[0] = 'n0'`, still wrong |
| GRB231129C | `n7` | `n7` | no, currently correct | **no — would break it**: `sorted(['n3','n6','n7'])[0] = 'n3'` |

Same root cause as GRB080916C's original BUG-23 (`os.listdir()` order is filesystem-dependent, not
alphabetical), but the `sorted()` fix applied to GRB080916C does **not** generalize: for GRB131014A and
GRB140206B, the documented/correct detector is not the alphabetically-first one among that burst's actual
detector set, so `sorted()` would keep them broken (131014A) or leave them broken (140206B) without
actually fixing anything, and applying it to GRB231129C would break a burst that is currently fine. The
correct fix is to hardcode each burst's documented detector name explicitly, not to sort. **Affects 6
files, not yet touched:** `fitter_GRB140206B.py`, `fitter_GRB140206275_simple.py`,
`fitter_GRB231129C.py`, and the three matching `experiments/window_sensitivity_GRB*/window_sensitivity.py`
copies (`fitter_GRB131014A.py` and GRB131014A's own `experiments/window_sensitivity_GRB131014215/`
copy have the same unsorted pattern too, confirmed by inspection, though GRB131014A's case is already
covered by the table above). GRB080916C's own `sorted()` fix should also be revisited to an explicit pin,
since it is currently correct by coincidence rather than by design.

## What the code computes

Same Norris (2005) pulse and $t_v$ definition as `variability_timescale/norris_fit.py` (Bukhari et al. 2022,
Adv. Space Res., eq. 9/10) — this folder's `fitter.py`/`fitter_GRB131014A.py` import that module directly rather
than redefining it. $t_v = (\tau_2/2)\sqrt{(\ln2+2\sqrt{\tau_1/\tau_2})^2-4\tau_1/\tau_2}$, the FWHM/2 of the
fitted pulse.

The fit itself: a single joint `NorrisFitter` (pymultifit `BaseFitter`, 5 pulses, 20 free parameters) over
one fixed window, `[-1, 10]` s since trigger, of the 10–400 keV NaI background-subtracted light curve
(GRB131014215, detectors `na`/`nb`/`n9`), rather than the automated pipeline's per-episode local windows.

## Every judgement call, and who made it

- **Manual joint fit over automated per-window detection.** After the automated MEPSA-based pipeline
  (`variability_timescale/`) hit real, GRB080916C-specific problems (TR2 needing a direct-max fallback,
  TR4 landing on a degenerate solution), the user instead hand-fit GRB131014A directly with carefully
  chosen $p_0$ seeds spanning the whole EX0/TR1/TR2/EX1 region at once. **User decision**, motivated by
  wanting a clean, verifiable reference fit for this burst before deciding whether/how to generalize the
  automated pipeline further.
- **Amplitude/shape decoupling.** The fit runs on the light curve normalized to peak=1 (for numerical
  conditioning — feeding raw counts/s directly into $p_0$ made the optimizer behave badly), and $A$ is
  rescaled back to physical counts/s *after* fitting via the recorded `max_y_cps`, exact since $A$ is
  purely multiplicative in the Norris formula. **Claude decision**, prompted directly by the user's own
  observation that pre-scaling $p_0$'s amplitude by $y_\text{max}$ "screws the fitter over" — confirmed the
  root cause is optimizer conditioning, not a flaw in the rescale itself.
- **Guess-sensitivity used as the actual reliability criterion, not `mc_kept_fraction` alone.** Refitting
  with every $\tau_1=\tau_2=1$ (a neutral, uninformative shape seed, only $A$/$t_s$ roughly hinted) reproduced
  pulses 3, 4, 5 to within 0.01 s in $t_\text{peak}$ and comparable `mc_kept_fraction` (0.77–1.00 either way),
  but landed pulses 1 and 2 on genuinely different $t_\text{peak}$/$t_v$ each time, with `mc_kept_fraction`
  staying poor (0.10–0.21) under both seedings. **Jointly established**: the user proposed the neutral-seed
  test as an argument that careful guessing wasn't load-bearing; the result confirmed it only for pulses
  3–5, and additionally showed pulses 1/2 are unreliable *because* they sit in the earliest, heavily
  overlapping part of the light curve (Hakkila 2026's "overlapping pulses are not unique" failure mode), not
  because of any fitter/seeding problem that better guessing would fix.
- **$(\tau,\xi)$ reparameterization tried and found not to help, for this fit specifically.** Converting the
  same $p_0$ via `norris_reparam.tau_xi()` and refitting with `NorrisReparamFitter` landed pulses 1–3 on
  different local minima entirely (pulse 2 converged to a *worse* degenerate solution, $t_v=252$ s in an
  11 s window), and where it did land near the same point (pulses 4, 5), the $t_s$–$\tau$/$t_s$–$\xi$
  correlations stayed at 0.94–0.99 — no better than the original $t_s$–$\tau_1$ correlation it was meant to
  fix. **Negative result, recorded so it is not re-tried blindly**: Recipe C's premise
  (`variability_timescale/norris_shenanigans.md`) doesn't hold for this joint 5-pulse fit.
- **Photon-to-pulse assignment: nearest preceding pulse onset.** Each LAT photon is assigned to the pulse
  with the largest $t_s \le$ the photon's arrival time — i.e. whichever pulse has "turned on" and not yet
  been superseded by the next pulse's onset. **Claude-proposed, verified against the user's own manual
  identification** of two specific photons (445.28 MeV at $t=2.533$ s → pulse 4; 552.79 MeV at $t=4.111$ s →
  pulse 5) before being generalized to all 10 photons in the window. Not the only possible rule (nearest by
  absolute time, or nearest to $t_\text{peak}$, would be alternatives) but this one is physically motivated
  and reproduced the verified cases exactly.
- **Episode boundaries from `results.json` directly**, not eyeballed or taken from the automated pipeline's
  photon-centered heuristic windows: `EX0 -0.192_2.432`, `TR1 0.960_2.432`, `TR2 2.432_4.160`,
  `EX1 2.432_6.976`. A pulse can match more than one episode (EX0 fully contains TR1's window, EX1 fully
  contains TR2's) — matching is "does this pulse's $t_\text{peak}$ fall inside this episode's boundary", not
  a 1:1 assignment.

## Conventions that could plausibly have gone another way

- The fixed `[-1, 10]` s window and 5-pulse count were chosen by inspection for this burst specifically —
  not derived from a general rule, and not expected to transfer unchanged to another GRB.
- $p_0$ itself (in `fitter.py`) is the user's own hand-tuned values, arrived at by trial and error against
  the normalized light curve; left untouched throughout this session's work per explicit instruction.
- The twin-axis photon overlay's y-limits are set to `(0, data.max())` on both axes (no autoscale padding)
  specifically so 0 and each series' own peak align visually — a display choice, not a data transform.

## Validation performed

- **Neutral-seed reproducibility test** (above): the actual mechanism used to separate "real, data-determined"
  pulses (3, 4, 5) from "seed-dependent, non-unique" ones (1, 2) — not just asserted, run twice with visibly
  different $\tau_1,\tau_2$ starting points and compared.
- **Photon table cross-checked against `LAT_analysis/014__GRB131014215/` and `lorentz_results.csv`**: the
  1232.92 MeV (TR1/EX0), 1021.24 MeV (TR2), 1193.12 MeV (EX1) "defining" photons already used elsewhere in
  the project appear at the same arrival times in this window's full photon list, confirming
  `GRB131014A_lat.fits` (copied here from `light_curves/GRB131014215/lat.fits`, not re-derived) and the
  hardcoded `T0_MET_S = 403420143.2` (read from
  `LAT_analysis/014__GRB131014215/Ep1__0.960_2.432/GRB131014A_fit_results_0.96_2.432.txt`'s own `T_0` line)
  are correct: the FITS file's own GTI (403420144.16–403420147.36) equals `T0_MET_S+0.96` to `T0_MET_S+4.16`,
  exactly the T90 window.
- $A_\text{cts/s} = A_\text{norm}\times Y_\text{MAX\_CTS\_PER\_S}$ is an exact linear identity, not an
  approximation — verified by re-plotting both data and every fitted curve at physical scale and confirming
  the total fit still tracks the data (a scale error would show as a visible mismatch; none appeared).

## Window-widening as a pulse-count diagnostic (found via GRB231129C, applies generally)

Found while investigating a *different* burst (GRB231129C, `experiments/window_sensitivity_GRB231129779/`)
but the conclusion applies to every joint Norris fit in this project, including the GRB131014A one
documented above — recorded here since this is the method note for that fit family.

**The check:** refit the same pulses, from the same $p_0$, over two different window widths (e.g.
$[-1,10]$s vs $[-10,20]$s), and compare not just each pulse's $t_v$ but its `mc_kept_fraction`. This is
possible because of a specific, verified mechanism: `NorrisFitter.fit_boundaries()`
(`codes-for-paper/variability_analysis/norris_fit.py:49-50`) sets $t_s$'s lower bound to `x_values.min()`
— the fit window's own left edge is $t_s$'s box constraint — so widening the window directly widens how
far the optimizer can push $t_s$ along the already-established near-total $t_s$↔$\tau_1$ degeneracy (this
session's correlation matrices, TR4, the $(\tau,\xi)$ reparam test above).

**What it found for GRB231129C, concretely:** a 4-pulse fit's pulse 3 kept its $t_v$ point estimate stable
under the window change (0.505→0.490, ~3%) but its `mc_kept_fraction` collapsed (0.451→0.148) — the median
survived, the reliability didn't, and checking $t_v$ alone would have missed this entirely. Adding a 5th
pulse (there was real structure near $t\approx4.6$–$5.5$s the 4-pulse model had nowhere to put) made the
instability disappear outright: every pulse's $t_v$ shift dropped to <10%, and `mc_kept_fraction` *improved*
for all five pulses going from narrow to wide, instead of collapsing for one.

**The methodological conclusion:** window-sensitivity is a **necessary, not sufficient**, diagnostic for an
under-specified pulse count. If parameters (especially `mc_kept_fraction`, not just $t_v$) are stable
under a window change, that's real evidence the count is right. If they're not, the confirming step is
adding a pulse and checking whether the instability actually goes away — the instability alone is a red
flag, not proof; a genuinely isolated pulse could in principle be unstable for its own unrelated reasons.

**GRB131014A's pulses 1 and 2, checked against this diagnostic (2026-09-16) — no collapse found, and a
third window strengthens the result.** `experiments/window_sensitivity_GRB131014215/window_sensitivity.py`
ran the same comparison on the full 5-pulse fit across **three** window widths — narrow `[-1,10]`s (the
fitter's own default), wide `[-10,20]`s, and widest `[-135.9,478.4]`s (the light curve's own
`np.min(t)`/`np.max(t)`, the most extreme box `fit_boundaries()` can ever present) — using each pulse's
own narrow-window converged parameters as $p_0$ for all three (so only the window bound changes, isolating
it from a seed-choice effect). Result:

| pulse | $t_s$: narrow → wide → widest | `mc_kept_fraction`: narrow → wide → widest |
|---|---|---|
| 1 | −0.680 → −0.683 → −0.682 | 0.206 → 0.342 → **0.860** |
| 2 | −0.028 → −0.028 → −0.014 | 0.127 → 0.209 → **0.650** |
| 3 | 1.185 → 1.185 → 1.184 | 0.998 → 1.000 → 1.000 |
| 4 | 2.471 → 2.471 → 2.471 | 0.999 → 1.000 → 1.000 |
| 5 | 2.659 → 2.658 → 2.658 | 0.774 → 0.908 → 1.000 |

Every pulse's $t_s$ stays essentially anchored even at the widest window (≤0.014 s drift) — nothing here
rides the box-constraint edge the way GRB140206B's SIMPLE pulse 5 does (below) — and `mc_kept_fraction`
climbs *monotonically* for every pulse, including 1 and 2, whose values roughly triple to quadruple by the
widest window. This is the same signature GRB231129C showed only *after* its missing 5th pulse was added,
not the collapse signature that flagged that gap in the first place. By this diagnostic's own logic, that's
real evidence the 5-pulse count is right here — **no hint that a 6th pulse is needed** — and the monotonic
*improvement* specifically argues against a missing-pulse explanation: if pulses 1/2's poor constraint came
from an absent 6th pulse, widening the window should have made things worse or unstable, not steadily
better. The improvement itself is attributable to the extra off-burst baseline in the wider windows
tightening the fit's overall covariance, not to any change in what the pulses themselves resolve to.

This resolves the open question above: pulses 1 and 2's poor *absolute* `mc_kept_fraction` at the narrow
window does not collapse under widening — it improves steadily and their $t_s$ stays fixed — so it reads as
a genuine, irreducible degeneracy in that early overlapping structure (consistent with the Hakkila 2026
"overlapping pulses are not unique" framing already invoked above) rather than an under-fitting artifact.
The "unresolved" call in Known Limitations below now rests on two independent checks (seed-sensitivity and
window-widening) agreeing, not on seed-sensitivity alone. Diagnostic plots (fitted light curve + individual
pulses, one per window) are saved alongside the CSV in that same experiment folder.

**GRB231129C's own fixed 5-pulse model, re-checked at the same third window (2026-09-16).** The two-window
result above was GRB231129C's *post-fix* state; extending it to the widest `[-138.5,475.8]`s window
confirms the same monotonic pattern holds all the way out: every pulse's `mc_kept_fraction` keeps climbing
(e.g. pulse 3 — the one whose collapse originally flagged the missing 5th pulse — goes 0.372→0.479→0.637;
pulse 5 goes 0.896→0.942→0.991), $t_s$ shifts stay small (≤0.24 s, largest for pulse 3), and $t_v$ drifts up
to ~12% by the widest window for pulses 4/5 but with no reversal or instability. No evidence the fix was
incomplete.

**GRB140206B, both candidate models, checked at all three windows (2026-09-16) — the one case where a
pulse's $t_s$ genuinely rides the box edge.** `experiments/window_sensitivity_GRB140206275/window_sensitivity.py`
ran narrow `[-1,160]`s (the fitter's own default, covering all 7 episodes), wide `[-20,300]`s, and widest
`[-133.2,481.2]`s (this burst's own `np.min(t)`/`np.max(t)`) on both SIMPLE (5-pulse) and COMPLEX (7-pulse)
decompositions, using each model's own narrow-window converged parameters as $p_0$ for all three windows.

Both models show the same "no collapse" pattern as the other two bursts for their compact, well-localized
pulses — $t_v$ shifts stay under 2% and `mc_kept_fraction` holds flat or improves. But **SIMPLE's pulse
5** (the broad ~3440 s-$\tau_1$ pedestal underlying the whole burst) is different: its $t_s$ does not
anchor, it drifts continuously along the $t_s$↔$\tau_1$ degenerate ridge as the window opens:

| window | left edge | $t_s$ | $\tau_1$ | $t_v$ | kept |
|---|---|---|---|---|---|
| narrow | −1.0 | −0.960 | 3441 | 17.22 | 0.613 |
| wide | −20.0 | −19.968 | 5509 | 17.09 | 0.647 |
| widest | −133.2 | −60.654 | 11585 | 16.88 | 0.569 |

At the wide window this looked pinned to the box edge (−19.97 vs. a −20 boundary), but the widest window
shows that was coincidental, not a true pin — given more room, $t_s$ moved to −60.65, well short of the
−133.2 boundary, with $\tau_1$ roughly tripling again. $t_s$ and $\tau_1$ are trading off against each
other with the data unable to pin either one; $t_v$ (which depends on both through the eq. 10 combination)
stays comparatively steady, drifting only 2% across the whole three-window span, and `mc_kept_fraction`
wobbles (0.61→0.65→0.57) without a clean collapsing trend, reading as MC noise around a genuinely
poorly-constrained pulse rather than a widening-driven failure.

**COMPLEX's pulse 5 is a different physical object** — one of the narrow 23–28 s-cluster pulses
($t_s\approx23.08$, $\tau_1\approx1.1$), not the pedestal — and it is essentially rock-solid across all
three windows ($t_s$ moves 0.008 s total; kept even improves slightly, 0.607→0.630→0.642). **COMPLEX's
actual pedestal is pulse 7**, and it behaves very differently from SIMPLE's pulse 5 despite similar
$\tau_1$: $t_s$ only creeps from −0.95 to −1.65 (not −60), and $\tau_1$ barely moves (3306→3523 vs.
SIMPLE's 3441→11585). The extra narrow pulses COMPLEX carves out of the 23–28 s region (pulses 4/5/6)
appear to anchor the pedestal in place — splitting that region leaves the optimizer less room to let the
broad component absorb ambiguous flux, so pulse 7's own $t_s$/$\tau_1$ stay far better constrained than
SIMPLE's equivalent pulse. This is a concrete, quantified reason to prefer COMPLEX's decomposition if the
pedestal's $t_s$/$t_v$ ever matters downstream, beyond the photon-anchoring argument already in
`fitter_GRB140206B.py`'s own docstring — and it directly answers that docstring's own open question:
COMPLEX pulses 4/5/6's already-mediocre `mc_kept_fraction` (0.47–0.65) does not get worse under widening,
so the photon-anchored 3-way split is a legitimate resolution-vs-stability tradeoff, not a symptom of a
wrong pulse count or a window artifact.

**Cross-burst comparison.** None of the other 8 pulses checked across GRB131014A and GRB231129C show
anything like SIMPLE pulse 5's runaway drift — everywhere else $t_s$ stays anchored to within a fraction of
a second regardless of window width. GRB140206B's SIMPLE pedestal is a genuine, burst-and-model-specific
finding, not a general property of this fit family.

**GRB080916C, 6-vs-7-pulse question (2026-09-16) — inconclusive via `mc_kept_fraction`, resolved via
residuals instead.** `experiments/window_sensitivity_GRB080916009/window_sensitivity.py` checked whether a
6-pulse model (`fitter.py`'s original decomposition) or a 7-pulse model (an extra pulse at $t_s\approx20$s,
inside TR3's window) is better supported, across narrow `[-1,70]`s, wide `[-20,150]`s, and widest
`[-25.9,300.6]`s. Unlike GRB231129C's original case, **neither model shows a `mc_kept_fraction` collapse**
at any window — the candidate 7th pulse's own reliability is mediocre but stable (0.517→0.604→0.604), so
this diagnostic alone doesn't decide it here. What did: comparing fit residuals directly. The 7-pulse
model's total SSE only improves ~3.2% globally (the amount you'd expect just from 4 more free parameters
soaking up noise everywhere) but ~12% specifically in the `[15,30]`s region the new pulse targets —
disproportionate local improvement is the signature of a real feature, not an overfitting artifact. Plots:
`window_sensitivity_{six,seven}_{narrow_-1_70,wide_-20_150,widest_full_range}.png/.pdf` in that folder.

This same residual-inspection approach, applied next to a *different* region of GRB080916C (the
$t\approx0$–$3$s span, where a single broad pulse was overshadowing two more real peaks), is what led to
the 8-pulse decomposition (later reverted — see the dedicated section below).

**Re-verified 2026-09-22** after the BUG-23 detector fix (see the dedicated section below): rerunning
`window_sensitivity.py` reproduces this section's numbers essentially exactly (SEVEN pulse 5's
`mc_kept_fraction` 0.5172→0.6037→0.6039 vs. the 0.517→0.604→0.604 documented above) — the findings in
this section stand, this was purely a detector mix-up introduced by an unrelated data resync, not a
change to the underlying result.

## GRB080916C: 8-pulse decomposition via residual-seeding, and a CERN ROOT cross-check (2026-09-16/18)

**Reversion, 2026-09-22 (user decision): `fitter.py` no longer uses this 8-pulse decomposition.** The user
judged the `norris2-1`/`norris2-2` split (below) not sound, and `fitter.py` now runs the standard 7-pulse
model instead — identical to the 6-pulse fit below plus one extra pulse at $t_s\approx20$s inside TR3's
window, the same model already independently validated (not via this residual-seeding argument, but via the
window-widening/residual-SSE diagnostic) in `experiments/window_sensitivity_GRB080916009/` (see the
"6-vs-7-pulse question" section above). `light_curves/GRB080916009/`'s NaI `.dat` files were missing on this
machine (`iqra-siddique`) earlier in this same session — see the note above — but were synced in
mid-session; `fitter.py` has now been rerun and `norris_fit_results_GRB080916009.csv` (7 rows, one per
pulse) reflects the 7-pulse fit as of 2026-09-22. Also added in the same session: a LAT-photon overlay
(twin y-axis, red hollow circles, only $E>1$ GeV) on `fitter.py`'s final plot, per user request, matching
`fitter_GRB231129C.py`'s convention; the LAT FITS file was copied locally
(`GRB080916C_lat.fits`, from `light_curves/GRB080916009/lat.fits`) rather than referenced live, same
"copy rather than fight `sys.path`" convention as that file. `T0_MET_S = 243216766.62`, read from
`LAT_analysis/018__GRB080916009/Ep1A__m0.128_4.864/GRB080916C_fit_results_-0.128_4.864.txt`'s own `T_0`
line and cross-checked against the FITS file's own GTI (1.280–64.257s matches the T90 window exactly),
same validation pattern as the other three bursts.

**BUG-23 (see `BUGS.md`), found and fixed 2026-09-22 while re-running the window-sensitivity check below
at the user's request:** the same NaI `.dat` resync that unblocked the above silently made `fitter.py`'s
and `window_sensitivity.py`'s `dat_NaI[0]` pick `n4` instead of the documented `n3` — `os.listdir()`
order is filesystem-dependent, not alphabetical, and the resync happened to change it. This affected the
CSV/plot regeneration described in the paragraph above (both had to be rerun a second time after the
fix); `y_max_cts_per_s` in the current `norris_fit_results_GRB080916009.csv` (1879.6628) confirms `n3` is
now the detector in use. Fixed via `sorted()` in both scripts. **Not yet checked for the other three
bursts** — same scope boundary as the cross-burst single-detector issue above.

**Photon-to-pulse assignment: nearest-preceding-onset (temporal-proximity), not dominant-flux — user
decision, 2026-09-22.** `fitter.py` now assigns each $E>1$ GeV photon to whichever pulse has the largest
$t_s \le$ the photon's arrival time, same rule and same `assign_pulse()` implementation as
`fitter_GRB131014A.py` (GRB131014A), not the dominant-flux rule used for GRB231129C/GRB140206B.
**Why, for this burst specifically:** the two nearest $E>1$ GeV photons to norris3's peak (5.869s) arrive
at 6.072s and 6.857s — only 0.20s/0.99s after it, and inside TR2 (norris3's own episode). The same two
photons sit 3.43s/4.21s after norris2's peak (2.646s, in TR1), yet dominant-flux would still assign them
to norris2, because norris2's broad tail ($\tau_2\approx6.17$) out-predicts norris3's small, narrow pulse
at that time — the same overshadowing behavior already documented for norris2 against the (now-reverted)
8-pulse split's `norris2-1`/`norris2-2`. Temporal proximity assigns both photons to norris3 instead,
matching the episode boundary and the physical expectation that a high-energy photon arrives during or
shortly after the pulse that produced it.

**Found and fixed the same session, user decision:** applied burst-wide with pure onset-recency, the rule
above assigned *every* photon from 6.072s up to pulse 5's onset (19.729s) to pulse 3 — six photons total,
including three (10.215s, 16.538s, 16.798s) that sit well past norris3's own decay and deep inside pulse
4's broad TR3 pedestal, because pulse 4's earlier onset ($t_s=1.010$s) can never "supersede" pulse 3's
later one under pure onset-recency. User caught this by inspection ("6 photons kaise; pulse 3 k kareeb to
sirf 3 photons hain") and asked for a refinement.

**Fix: `ACTIVE_THRESHOLD_FRAC` restricts candidacy to pulses that are still "active."** A pulse is only a
temporal-proximity candidate at time $t$ if its own predicted value is $\ge1\%$ of its own peak value at
that instant; among the pulses that pass this filter, the same largest-preceding-$t_s$ tie-break as before
picks the winner. 1% was picked for margin, not tuned: norris3's own value falls from 11.4% of its own
peak at 7.445s to 0.076% at 10.215s — a $>2$-orders-of-magnitude drop — so any threshold roughly between
0.1% and 10% gives the identical result. Verified directly against each pulse's own predicted flux at
every candidate photon time (not asserted from the formula alone) before adopting it.

**Result: pulse 3 now gets exactly the 3 genuinely-nearby photons** (6.072s, 6.857s, 7.445s — 0.2–1.6s
after its own peak), and its "defining" (max-energy) photon is now 2110.10 MeV @ 6.857s, one of the two
photons that actually motivated the temporal-proximity argument in the first place — resolving the
mismatch the unrestricted rule had introduced. The three displaced photons (10.215s, 16.538s, 16.798s) now
go to pulse 4 (physically sensible — pulse 4's broad pedestal is what's actually producing flux there),
along with the two latest photons (40.502s, 43.992s) that the unrestricted rule had also misassigned to
pulse 5 well after pulse 5's own decay. Pulse 5 keeps the 5 photons genuinely inside its own active window
(22.209–28.203s).

New CSV columns (`norris_fit_results_GRB080916009.csv`): `n_lat_photons_assigned`, `photon_e_max_MeV`,
`photon_t_arr_at_e_max_s`, one row per pulse — pulse 3: 3 photons, max 2110.10 MeV @ 6.857s; pulse 4: 6
photons, max 27428.80 MeV @ 40.502s; pulse 5: 5 photons, max 6721.31 MeV @ 28.203s; every other pulse: 0.

**TR2's candidate for downstream analysis: pulse 3 (norris3), decided 2026-09-22 — user decision.** TR2
has only one pulse matching its boundary (4.864–15.040s) in the first place — pulse 3, $t_\text{peak}=5.869$s
— so there was no TR2-internal ambiguity to resolve (unlike TR3, below, which has two). The decision
recorded here is to use it, on the strength of its now-corrected photon assignment: its defining photon
(2110.10 MeV @ 6.857s) arrives only 0.99s after its own emission peak, the closest peak-to-photon gap of
any pulse/episode pairing worked out in this file so far. **Not yet acted on**: TR2's $t_v$ in
`lorentz_factor.py` is still duration-sourced (see below) — this only fixes *which* pulse TR2 will draw
from once that wiring happens.

**TR3's candidate is still an open decision, not resolved by the above.** TR3 (15.040–55.296s) has two
matching pulses — pulse 4 (broad pedestal, $t_\text{peak}=26.273$s, `kept=0.982`, $t_v=16.08$s) and pulse 5
($t_\text{peak}=22.991$s, `kept=0.517`, $t_v=1.31$s) — and which one (if either) should feed `Gamma_min` for
TR3 has not been decided.

**Known naming bug, pre-existing, not introduced by this revert:** `fitter.py`'s `fig_path`
(`fig_path = Path(__file__).parent / f".norris_fitted_{GRB_080916C.name}"`) has a stray leading dot, so
the plot actually saves as the hidden files `.norris_fitted_GRB080916009.png/.pdf`, not
`norris_fitted_GRB080916009.png/.pdf` as named throughout this document and in every other burst's
equivalent line — not fixed here since it wasn't part of what was asked; flagging so it isn't mistaken for
a missing file.

The CERN ROOT cross-check below was also run against the now-superseded 8-pulse fit — the BUG-22
error-combining fix it surfaced is independent of pulse count and remains valid, but the ROOT macro's own
fitted values are not representative of the current (7-pulse) model. The rest of this section is kept
as-is, unedited, as the historical record of how the 8-pulse decomposition was reached.

Not yet written up as its own "What the code computes" / "Every judgement call" / "Results" set (see the
note at the top of this file) — this section covers two specific, self-contained pieces of that burst's
work: how the final 8-pulse `p0` in `fitter.py` was actually found, and a follow-up cross-check of the
fit in CERN ROOT that surfaced a real, now-fixed bug in `light_curves.py`.

**The problem.** Starting from a 6-pulse fit (`norris1`–`norris6`), `norris2` (a broad envelope/tail,
$\tau_2\approx6.7$) visibly overshadows the pulses after it — the user's own read: "norris2 is overshadowing
[norris3] and is even bleeding into norris3/4/5", with two more real peaks suspected near $t\approx1.5$s and
$t\approx2.4$s that repeated attempts to fit directly (jointly, from hand-typed `p0`) could not recover:
the optimizer kept collapsing the two new pulses to degenerate near-zero-width spikes
($\tau_2\sim10^{-3}$, `kept_fraction=0`), because `norris2`'s tail claims the flux there first.

**The fix: seed from the residual, not the raw light curve.** Subtracting the converged 6-pulse fit from
the data (`fitter_EXPERIMENT.py`) shows two coherent, smoothed residual bumps — `+0.065`..`+0.079` near
$t=1.41$–$1.54$s and `+0.072`..`+0.086` near $t=2.43$–$2.62$s, separated by a `-0.08`..`-0.10` dip — real
structure, not noise (confirmed by 5-bin-moving-average smoothing, same technique used to originally spot
GRB131014A's/GRB231129C's residual bumps). Seeding the two new pulses (`norris2-1`, `norris2-2`) at the
*residual's own amplitude* (~0.08) instead of the raw light curve's amplitude (~0.9), while seeding every
other pulse from the already-converged 6-pulse fit rather than fresh hand-guesses, converges cleanly —
both land close to their target peaks with sane, non-degenerate parameters.

**Neutral-seed reproducibility, the same criterion as GRB131014A's pulses 1/2 (above).** Refitting
`norris2-1`/`norris2-2` from a different, uninformative $\tau_1,\tau_2=0.3,0.3$ seed instead of the
residual-informed one: `norris2-1` reproduces to $t_\text{peak}=1.480$s, $t_v=0.049$s (vs. 1.466s/0.051s) —
**reads as real**, same tight agreement standard as GRB131014A's reliable pulses. `norris2-2` reproduces to
$t_\text{peak}=2.462$s, $t_v=0.177$s (vs. 2.309s/0.148s) — a looser match, **probably real but not yet as
tight**; one more seed trial before trusting its exact numbers. `fitter.py`'s `P0` comment documents both
results and the full recipe directly at the parameter list, so this reasoning isn't lost again (an earlier
hand-edit of that same `p0` had already lost the original 6-pulse values once).

**CERN ROOT cross-check.** To let the fit be reproduced/verified outside this project's Python stack, the
GRB080916C 10–400 keV light curve (NaI `n3+n4`, background-subtracted, summed across detectors — see the
"Open cross-burst issue" note above on why this is still single-burst-only, not yet the project-wide
detector-summing convention) was exported to `GRB080916009_lightcurve_10-400keV.csv`, and
`GRB080916009_norris_fit.C` reproduces the same 8-pulse `TF1` fit in ROOT/Minuit (same `norris_pulse` form,
same `fit_boundaries()`-equivalent parameter limits, seeded from the Python fit's converged values rescaled
to the CSV's own physical count-rate scale). Both live in
`experiments/root_fit_GRB080916009/`, moved there 2026-09-18 (previously sat directly in this folder).

Running the errors-weighted fit (`TGraphErrors`, `use_errors=true`) first came back with
**`chi2/ndf = 33.4/1077 ≈ 0.031`** — far below the ~1 a correctly-weighted fit should give, meaning the
error bars were too large relative to the data's real scatter. An unweighted fit (`TGraph`, ignoring
`net_err_cts_per_s` entirely) tracked the data just as well, with an implied RMS residual of only
`sqrt(chi2/n) ≈ 252` cts/s — much smaller than what the (inflated) `net_err_cts_per_s` column claimed
(~830–1000 cts/s). That discrepancy traced to a real bug in `light_curves.py::lightcurve_data()`:
combining ~89 independent per-channel errors (10–400 keV spans that many energy channels) with a plain
linear `+=` instead of in quadrature, inflating the combined error by close to $\sqrt{89}\approx9.4\times$
— see `BUGS.md` BUG-22 for the full writeup, confirmation, and fix. **Checked before fixing**: every
`lightcurve_data()` call site in the repo (`make_lightcurve.py`, every `fitter*.py`, every
`window_sensitivity.py`) uses `errors=False`, the default — `errors=True` was never actually invoked
anywhere except this ROOT-export exercise, so the bug had zero effect on anything published. After the
fix, the same weighted ROOT fit came back at **`chi2/ndf = 1565.5/1077 ≈ 1.454`** — a physically credible
value, consistent with the unweighted fit's own RMS-residual estimate. `norris2-2` still shows the same
Minuit-flagged degeneracy (`τ₁` pinned at its lower limit, `ERR MATRIX NOT POS-DEF`) in every version of
this fit, weighted or not — expected, not a new problem from any of this.

## Results (this session, 2026-09-07)

| pulse | episode(s) | $t_\text{peak}$ [s] | $t_v$ [s] | kept | anchoring photon |
|---|---|---|---|---|---|
| 3 | TR1 (+EX0) | 1.766–1.774 | $0.375$–$0.381$ | 0.91–0.999 | 1232.92 MeV @ 1.984 s (+6 more, all in decay) |
| 4 | TR2 (+EX1) | 2.697–2.699 | $0.552$–$0.561$ | 0.999–1.00 | 445.28 MeV @ 2.533 s |
| 5 | TR2 (+EX1) | 3.589–3.590 | $0.266$–$0.269$ | 0.77–0.85 | **1021.24 MeV @ 3.184 s** (TR2's existing $\Gamma_\text{min}$ photon) + 552.79 MeV @ 4.111 s |

**Update 2026-10-20 (from `norris_fit_results_GRB131014A.csv`; the table above is the original 2026-09-07 `[-1, 10]` s result and is kept as history).** After the summed-detector refit and the move to the full-range window (-135.9 to 478.4 s), the three photon-bearing pulses read: pulse 3 $t_\text{peak}=1.760$ s, $t_v=0.375$ s, kept 1.000 (7 photons, 1232.92 MeV @ 1.984 s); pulse 4 $t_\text{peak}=2.699$ s, $t_v=0.556$ s, kept 1.000 (445.28 MeV @ 2.533 s); pulse 5 $t_\text{peak}=3.593$ s, $t_v=0.289$ s, kept **1.000** (1021.24 MeV @ 3.184 s) -- i.e. pulse 5's $t_v$ moved from 0.266-0.269 s to 0.289 s and its `mc_kept_fraction` from 0.77-0.85 to 1.00. Pulses 1 and 2 now report kept 0.876 and 0.608, versus 0.10-0.21 in the narrow window quoted in the next section. The $t_v=0.289$ s of pulse 5 is the value `lorentz_results.csv` uses for GRB131014A TR2 (`t_v_s = 0.289`).

## Known limitations and open questions

- **Pulses 1 and 2 are unresolved**, not merely unmeasured: two different, reasonable seedings give two
  different answers, and at the narrow `[-1,10]`s window both stay poorly MC-constrained
  (`mc_kept_fraction` 0.10–0.21 under seed-sensitivity, 0.13–0.21 in the window-widening baseline). No LAT
  photon falls in either pulse's active window (first photon arrives at 1.852 s), so this doesn't block
  feeding TR1/TR2's $\Gamma_\text{min}$ — but it does mean the earliest part of this burst's variability
  structure is not characterized here. **Checked against the window-widening pulse-count diagnostic** (see
  that section above), including a third, most-extreme window pushed to the light curve's own
  `np.min(t)`/`np.max(t)` (2026-09-16): neither pulse's `mc_kept_fraction` collapses under widening — both
  climb monotonically instead, reaching 0.860 (pulse 1) and 0.650 (pulse 2) at the widest window, while
  $t_s$ stays fixed to within 0.014 s — so the diagnostic finds no evidence a missing 6th pulse is the
  cause. The "unresolved" call now rests on two independent checks (seed-sensitivity and window-widening)
  agreeing, not on seed-sensitivity alone.
- **TR2 now has two candidate anchor pulses**, not one: pulse 4 (445 MeV photon, extremely well-constrained,
  $t_v\approx0.56$ s) and pulse 5 (the *already-published* 1021 MeV defining photon, less tightly
  constrained, $t_v\approx0.27$ s). Which one should replace TR2's current duration-based $t_v$ in
  `lorentz_factor.py`, if either, is an open decision — not resolved here, and not yet fed back into that
  pipeline (same as the rest of Phase 5).
- **This is one GRB, hand-tuned.** Whether the neutral-seed reliability test, the photon-assignment rule, or
  the 5-pulse/[-1,10]s window choice generalize to the other three bursts is untested; the user's plan is to
  work through them manually one at a time.

## Session update, 2026-09-27: GRB231129C widest-window re-check — BUG-26 found and fixed, pulse 3 degeneracy deferred as later work

Prompted by `experiments/window_sensitivity_GRB231129779/window_sensitivity.py` raising
`RuntimeWarning: overflow encountered in exp` / `invalid value encountered in multiply` when refit
at the full-range window with the same 6-pulse `P0` copied from the canonical `fitter_GRB231129C.py`.

**Root cause found and fixed: BUG-26.** `norris_fit.py`'s `norris_pulse()` computed two separate
exponentials multiplied together (`A * exp(2*sqrt(tau1/tau2)) * exp(-tau1/x - x/tau2)`) rather than
combining them into one clipped argument before a single `exp()` call. Pulse 2's seed
(`tau1=1065, tau2=0.05`, ratio 21300) doesn't overflow at the seed itself, but the optimizer's own
Jacobian/line-search probing pushes the ratio further during the fit, and once
`2*sqrt(tau1/tau2)` exceeds ~709 the first exponential alone overflows to `inf`, which then
multiplies against the (near-zero) second factor to produce `nan`. Fixed by porting the
already-validated clipped single-exponent form from `experiments/new_three_model/pulse3.py`'s
`norris_raw()` into all 5 copies of `norris_fit.py` — bit-identical to the old form for ordinary
parameters (verified to ~1e-14), only changes behavior in the overflow regime itself. Full
writeup: `BUGS.md` BUG-26.

**Separate, deeper finding, not a bug: pulse 3 is genuinely degenerate at the full-range window.**
Fixing BUG-26 removed the warning but did not fix convergence — re-run with the same `P0` (renamed
`P0_WIDEST` in the script) still failed to converge (`RuntimeError: Optimal parameters not found`),
even after re-seeding from this file's own pre-BUG-23 widest-window converged result and raising
`max_iterations` to 20000. Diagnosed directly (not assumed): a short capped-iteration run showed
pulse 3's parameters running away along the classic `t_s`<->`tau1` degenerate ridge
(`t_s` −1.196→−3.360, `tau1` 93.9→467.5, `tau2` 0.142→0.073, cost barely moving) — the same
pathology already documented above for GRB140206B's SIMPLE pulse 5 ("does not anchor, drifts
continuously along the `t_s`<->`tau1` degenerate ridge as the window opens"). Pulse 3 was already
the most extreme pulse in the narrow-window fit (`tau1=75.7, tau2=0.154`, ratio ~490 even there),
consistent with a narrow, spiky pulse whose tail carries too little information density over a
~600s window to pin `tau1` down.

**Deferred as later work, 2026-09-27 (user decision): not blocking, this session's primary
objectives (the BUG-25 seeding-fix rerun campaign, BUG-26, and the canonical
`fitter_GRB<paper-name>.py` restructuring) are done.** The user cannot get remote access to the
Xeon machine used for the rest of this folder's heavier reruns right now, and resolving pulse 3
(bound `tau1`, drop the pulse from this check, or accept non-convergence as the finding — the three
options originally raised) needs more compute time than is worth spending on a side machine.
`experiments/window_sensitivity_GRB231129779/window_sensitivity.py` is left as-is: `WINDOWS` has
all three windows active again (`narrow_-1_10`, `wide_-10_20`, `widest_full_range`), `narrow`/`wide`
share `P0_THIN` (the original narrow-window converged parameters, both converge fine per every
prior run of this script), and `widest_full_range` uses `P0_WIDEST` — which will still fail to
converge on pulse 3 exactly as described above until that decision is made and applied. The
`WINDOW_ORDER`/`by_window` crash fix from earlier in this session (only compares windows actually
present in `WINDOWS`) remains in place and is unaffected by this.

**Not yet rerun since BUG-26** (see `RERUN_CHECKLIST_seeding_fix.md`): this script's `narrow_-1_10`/
`wide_-10_20` windows should converge cleanly now (they always did before this session's `P0_WIDEST`
detour) and are safe to pick up whenever compute is available; `widest_full_range` will not
converge until the pulse 3 decision above is made.

## Files here

GRB131014A (documented above):
- `fitter.py` — the user's own working file, reused/repurposed across bursts as this track progressed
  (currently set up for GRB140206B, not GRB131014A — see below); not touched by Claude past the two
  changes explicitly requested for the GRB131014A stage (episode-boundary `axvline`s, fixing a broken
  `savefig` path).
- `fitter_GRB131014A.py` — Claude's copy, used for the amplitude-rescale, physical-unit plot, LAT-photon overlay,
  and photon-to-pulse assignment work documented above. Diverges from `fitter.py` from that point on.
- `GRB131014A_lat.fits` — copied from `light_curves/GRB131014215/lat.fits`; the FITS-reading convention
  (`fits.open(...)[1].data`, per-source probability column named after the source) is copied from
  `light_curves/make_lightcurve.py`, not re-derived.
- `norris_fit_results_GRB131014215.csv` — one row per (pulse, episode) match, produced by `fitter_GRB131014A.py`.
- `norris_fitted_GRB131014215.png/.pdf` — the decorated plot (physical units, episode boundaries, LAT
  photon overlay on twin axis).
- `experiments/window_sensitivity_GRB131014215/` — the window-widening pulse-count diagnostic applied to
  this burst (see that section above), added 2026-09-16: `window_sensitivity.py` (+ its own local
  `light_curves.py`/`norris_fit.py` copies), `window_sensitivity_results.csv` (3 windows × 5 pulses), and
  one fitted-light-curve plot per window width (`window_sensitivity_narrow_-1_10.png/.pdf`,
  `window_sensitivity_wide_-10_20.png/.pdf`, `window_sensitivity_widest_full_range.png/.pdf`).

GRB140206B and GRB231129C fits themselves are still **not yet written up** as their own "What the code
computes" / "Every judgement call" / "Results" sections — see the note at the top of this file. The file
inventory below is complete, though, so it's clear what each artifact is and how it was produced.

GRB140206B — two live candidate decompositions, kept side by side rather than one being picked as final
(see `fitter_GRB140206B.py`'s own docstring, and the window-widening section above for the diagnostic
that independently supports COMPLEX for the pedestal pulse specifically):
- `fitter_GRB140206B.py` — the **COMPLEX** model: 7 pulses, splitting the $t\approx23$–$28$s region into
  three (pulses 4/5/6) specifically to give the 753.11 MeV photon at $t=23.998$s (TR3's own $\Gamma_\text{min}$-defining
  photon, already in `lorentz_results.csv`) its own dedicated peak (pulse 5) instead of leaving it buried in
  a single broad pulse's tail. Fits over `[-1, 160]`s (all seven episodes, through TR6's 154.240s end).
  Uses **dominant-flux photon assignment** (`assign_pulse` picks whichever pulse has the largest
  model-predicted flux at the photon's arrival time), not GRB131014A's nearest-preceding-onset rule — see
  `fitter_GRB231129C.py` for why that rule was replaced. Also fits the **SIMPLE** model inline (for the
  diagnostic comparison below) but only writes COMPLEX's results as this file's main results CSV/plot.
- `fitter_GRB140206275_simple.py` — the **SIMPLE** model: 5 pulses, treating that same $t\approx23$–$28$s
  region as one broad pulse (pulse 4) instead of splitting it. More numerically stable there (`kept≈1.0` vs
  COMPLEX's 0.54–0.67 across pulses 4/5/6) but doesn't resolve TR3's photon into its own peak — the
  stability-vs-photon-resolution tradeoff is why both files are kept rather than one being deleted. Same
  dominant-flux photon assignment as the COMPLEX file.
- `GRB140206B_lat.fits` — copied from
  `light_curves/GRB140206275/GRB140206Bfiltered_gti_gtsrcprob_7.488_154.176.fits`; `T0_MET_S = 413361375.84`
  read from `LAT_analysis/007__GRB140206275/Ep1__7.488_11.072/*_fit_results_*.txt`'s own `T_0` line.
- `norris_fit_results_GRB140206275.csv` — COMPLEX model's one-row-per- (pulse, episode) results, produced by
  `fitter_GRB140206B.py`.
- `norris_fit_results_GRB140206275_simple.csv` — SIMPLE model's equivalent, produced by
  `fitter_GRB140206275_simple.py`.
- `norris_fit_diagnostics_GRB140206275.csv` — SIMPLE-vs-COMPLEX comparison, one row per SIMPLE pulse matched
  to its nearest-$t_\text{peak}$ COMPLEX counterpart (`t_peak_offset_s` column), produced by
  `fitter_GRB140206B.py`. This is where the stability tradeoff above is quantified: SIMPLE pulse 4
  (`kept=0.9998`) matches COMPLEX pulse 4 (`kept=0.6727`, `t_peak_offset≈0.34`s), and SIMPLE pulse 5 (the
  broad pedestal, `kept=0.6093`) matches COMPLEX pulse 7 (`kept=0.623`, `t_peak_offset≈0.19`s) — the same
  SIMPLE-pulse-5 / COMPLEX-pulse-7 pedestal pairing independently identified by the window-widening
  diagnostic above.
- `norris_fit_GRB140206275.png` — an earlier, intermediate COMPLEX-model plot (2026-09-07, ~05:42, roughly
  18 minutes before the final `norris_fit_results_GRB140206275.csv`/`norris_fitted_GRB140206275.png` at
  ~06:00). Not reproducible from the current script as written (it only ever saves to
  `norris_fitted_{name}`) — an intermediate/draft output from that session, exact iteration not otherwise
  documented, kept as-is rather than deleted.
- `norris_fitted_GRB140206275.png/.pdf` — COMPLEX model's decorated final plot (physical units, LAT-photon
  overlay on twin axis, same layout as GRB131014A's).
- `norris_fitted_GRB140206275_simple.png/.pdf` — SIMPLE model's equivalent final plot.

GRB231129C:
- `fitter_GRB231129C.py` — the 5-pulse fit (this is already the *corrected* pulse count — see the
  "What it found for GRB231129C" paragraph above; a 4-pulse version was tried first and its `mc_kept_fraction`
  collapse under window-widening is what led to adding this 5th pulse). Fits over `[-1, 10]`s. Introduces
  **dominant-flux photon assignment** (later reused by both GRB140206B scripts above): the earlier
  nearest-preceding-`t_s` rule (used for GRB131014A) broke down specifically on this burst, where a fast
  pulse turning on just before a slower, still-dominant earlier pulse peaks would steal that earlier pulse's
  photons purely because its `t_s` was more recent, even though it barely contributed flux yet.
- `GRB231129C_lat.fits` — copied from
  `light_curves/GRB231129779/GRB231129C_filtered_gti_gtsrcprob_0.384_7.296.fits`; `T0_MET_S = 722977823.114`
  read from `LAT_analysis/GRB231129C/Ep1__0.384_3.136/*_fit_results_*.txt`'s own `T_0` line, cross-checked
  against the FITS file's own GTI the same way as GRB131014A's `T0_MET_S` was (see Validation above).
- `norris_fit_results_GRB231129779.csv` — one row per (pulse, episode) match, produced by
  `fitter_GRB231129C.py`.
- `norris_fit_GRB231129779.png` (narrow window, `[-1,10]`s) and `norris_fit_GRB231129779__bkp.png` (wide
  window, `[-10,20]`s) — **the user's own original manual before/after comparison** (2026-09-07, 03:02–03:13,
  predating the final `norris_fit_results_GRB231129779.csv`/`norris_fitted_GRB231129779.png` at ~05:14 by
  roughly two hours). This is the actual origin of the whole window-widening diagnostic above: the user
  noticed the fit moved visibly between these two plots, which motivated building
  `experiments/window_sensitivity_GRB231129779/window_sensitivity.py` as a controlled, quantified version of
  the same comparison (per that script's own docstring). Not reproducible from the current
  `fitter_GRB231129C.py` (which only saves to `norris_fitted_{name}`) — kept as the original artifact, not
  regenerated.
- `norris_fitted_GRB231129779.png/.pdf` — the decorated final plot.

GRB080916C (see the dedicated section above for the 8-pulse decomposition and ROOT cross-check, and its
"Reversion" note for the 2026-09-22 change described here):
- `fitter.py` — **as of 2026-09-22, the live 7-pulse fit** (`norris1`–`norris6` plus one extra pulse at
  $t_s\approx20$s inside TR3), reverted from the 8-pulse `norris2-1`/`norris2-2` split per user decision.
  The user's own working file, reused/repurposed across bursts as this track progressed (was GRB140206B's
  working file earlier, per GRB131014A's own `fitter.py` entry above). Produces
  `norris_fit_results_GRB080916009.csv`, regenerated at the 7-pulse model 2026-09-22. Its plot output
  actually lands at the hidden filenames `.norris_fitted_GRB080916009.png/.pdf` — see the naming-bug note in
  the dedicated section above.
- `fitter_EXPERIMENT.py` — Claude's diagnostic copy, added 2026-09-17 specifically to plot the 6-pulse
  data-minus-fit residual (raw + 5-bin-smoothed overlay) that motivated `norris2-1`/`norris2-2`; not the
  main fit, a supporting visualization for the section above. Produces
  `fitter_EXPERIMENT_residual_GRB080916009.png/.pdf`.
- `norris_fit_results_GRB080916009.csv` — one row per (pulse, episode) match, produced by `fitter.py`.
- `experiments/window_sensitivity_GRB080916009/` — the window-widening 6-vs-7-pulse diagnostic (see
  section above), added 2026-09-16: `window_sensitivity.py` (+ its own local `light_curves.py`/
  `norris_fit.py` copies), `window_sensitivity_results.csv`, and one fitted-light-curve plot per model per
  window width (`window_sensitivity_{six,seven}_{narrow_-1_70,wide_-20_150,widest_full_range}.png/.pdf`,
  6 plots total).
- `experiments/root_fit_GRB080916009/` — the CERN ROOT cross-check (see section above), added
  2026-09-17, moved into its own experiment folder 2026-09-18: `GRB080916009_lightcurve_10-400keV.csv`
  (NaI `n3+n4` summed, background-subtracted, 10–400 keV, quadrature-combined errors post-BUG-22-fix),
  `GRB080916009_norris_fit.C` (ROOT/Minuit macro, `use_errors` toggle for weighted vs. unweighted fitting),
  and its weighted/unweighted output plots (`GRB080916009_norris_fit_ROOT_{weighted,unweighted}.png/.pdf`;
  the no-suffix `GRB080916009_norris_fit_ROOT.png/.pdf` is a pre-`use_errors`-toggle duplicate of the
  weighted run, superseded but not deleted).

Shared infrastructure (all four bursts above):
- `norris_fit.py` — the local `NorrisFitter`/`norris_pulse`/`tv_value`/`tv_mc_summary` implementation every
  `fitter*.py` script now imports (`from norris_fit import ...`). Fixed 2026-09-16 (BUG-21, `BUGS.md`):
  this used to be the stray-dot `norris..py` (pre-Phase-5, `main-minor-75`), unimported by anything, while
  the scripts imported the broken `from variability_timescale.norris_fit import NorrisFitter` instead — now
  renamed and wired up, per `CLAUDE.md`'s "copy rather than fight `sys.path`" convention. `light_curves.py`
  (copied in alongside it) resolves the matching `variability_timescale.light_curves` import the same way.
  Fixed again 2026-09-18 (BUG-22, `BUGS.md`): `light_curves.py`'s `lightcurve_data()` combined per-channel
  errors linearly instead of in quadrature; patched here and in every copy of this file across this folder
  (the four `experiments/*/` copies plus the original `light_curves/light_curves.py`) to stay in sync.
- `dry_run.png` — a dry-run diagnostic plot (2026-09-07, ~02:57, the earliest timestamp of any file in this
  folder); which script/burst produced it is not documented here.
- `experiments/window_sensitivity_GRB231129779/` — the window-widening pulse-count diagnostic (see
  section above), `window_sensitivity.py` + its `window_sensitivity_results.csv` (3 windows × 5 pulses); a
  fitted-light-curve plot per window width (`window_sensitivity_narrow_-1_10.png/.pdf`,
  `window_sensitivity_wide_-10_20.png/.pdf`, `window_sensitivity_widest_full_range.png/.pdf`) was added
  2026-09-16, same pattern as the GRB131014A experiment above.
- `experiments/window_sensitivity_GRB140206275/` — the window-widening pulse-count diagnostic applied to
  both of this burst's candidate models (see section above), added 2026-09-16: `window_sensitivity.py`
  (+ its own local `light_curves.py`/`norris_fit.py` copies), `window_sensitivity_results.csv` (2 models ×
  3 windows × 5 or 7 pulses = 36 rows), and one fitted-light-curve plot per model per window width
  (`window_sensitivity_{simple,complex}_{narrow_-1_160,wide_-20_300,widest_full_range}.png/.pdf`, 6 plots
  total).

---

## Literature precedent for overlapping Norris fits, and which pulse sets $t_v$ — **added 2026-10-02**

Prompted by the observation that most TR episodes are covered by several overlapping pulses, and that a later pulse can be suppressed by an
earlier pulse's tail (e.g. GRB080916C norris3 in TR2 under norris2 from TR1). Read-only audit; **no code was changed**. The PDFs are in
`GRBResearchPaper/Literature Review/` (gitignored). Only abstracts and the search snippets were checked, not each paper's fitting procedure,
so what they do for $t_v$ specifically is unconfirmed.

### 1. What the literature says

- **Joint decomposition into many overlapping pulses is standard practice.** `Norris1996` (ApJ 459, 393; >400 pulses in 41 bright BATSE bursts),
  `Norris2005` (long-lag, wide-pulse GRBs), `Kocevski2003` (curvature-effect pulse function; `Zhang2005` is the physical follow-up).
- **Non-uniqueness for heavily overlapping pulses is explicitly acknowledged.** `Hakkila2011` (Hakkila & Preece, ApJ 740, 104): unique extraction of
  heavily overlapping and low-S/N pulses is hard and the solutions are inherently non-unique; one apparent pulse can hide several, so one pulse's
  signal becomes noise for another. The project's `Hakkila2026` (systematic-uncertainty case study) is the more recent version of the same point,
  already invoked above for GRB080916C's early structure and for the $t_s$-$\tau_1$ degeneracy.
- **The main alternative avoids decomposition: minimum variability timescale (MVT).** `MacLachlan2012`/`MacLachlan2013`, `Golkhou2014`,
  `Golkhou2015` (Haar-wavelet / structure-function estimators); recent validation in `Maccary2025` and `Bala2026`. MVT is model-independent but is
  a global per-burst number, so there is no natural per-episode value. (An earlier chat message linked arXiv 1409.1232 for this; that is Barnacka's
  size-duration paper, not an MVT paper -- ignore it.)
- **No consensus on which pulse sets $t_v$ for an episode** was found. The $\gamma\gamma$ argument wants the variability scale of the region that
  emitted the photon, which supports tying the pulse to the photon (our rule); using the episode's shortest pulse would give higher $\Gamma_{\min}$
  and is harder to defend. This is an interpretation, not a literature statement.

**Suggested sentence for the paper, if wanted** (not added anywhere): "Pulses were decomposed jointly; where an earlier pulse's tail overlaps and
suppresses a later one, the decomposition is inherently non-unique \citep{Hakkila2011}." (Needs a bib entry for Hakkila & Preece 2011.)

### 2. Which pulse does each episode's $\Gamma_{\min}$ actually use

> **Superseded (note added 2026-12-08).** This subsection describes the nearest-$t_\text{peak}$ rule, which `load_norris_tv()` no longer
> uses. Since 2026-10-02 it applies the fitters' latest-onset rule (§3 below; `lorentz_factor.md` §15, §21). Since 2026-12-08 it first
> drops envelope pulses (`lorentz_factor.md` §23). The GRB140206B rows are also from the n0+n1+n3 fit, replaced on 2026-12-08 (see
> "GRB140206B n0+n1 refit: 8 pulses" below). The table is kept as a record of the 2026-10-02 state; the current selection is in
> `lorentz_factor/variability_timescales.csv` (once rerun).

`lorentz_factor.py::load_norris_tv()` takes, among the episode's candidate pulse rows in `norris_fit_results_GRB*.csv`, the pulse whose `t_peak_s` is
closest to the episode's LAT photon arrival time, gated at `mc_kept_fraction >= 0.5`; otherwise the episode duration. Columns below: `share@peak` =
fraction of the *total* fitted model flux at that pulse's peak that comes from that pulse (low = overlapped/suppressed); `share@t_arr` = same, at the
photon's arrival time.

| burst | episode | pulse used | candidates | $\lvert t_\text{peak}-t_\text{arr}\rvert$ [s] | mc_kept | share@peak | share@t_arr |
|---|---|---|---|---|---|---|---|
| 080916C | EX0 / TR1 | 2 | 2 / 1 | 0.42 | 0.997 | 0.98 | 0.99 |
| 080916C | TR2 | 3 | 1 | 1.01 | 0.686 | **0.26** | **0.08** |
| 080916C | TR3 | 4 | 1 | 14.59 | 1.000 | 0.91 | 0.98 |
| 131014A | EX0 / TR1 | 3 | 3 / 2 | 0.22 | 1.000 | 0.97 | 0.99 |
| 131014A | TR2 | 5 | 2 | 0.41 | 1.000 | 0.53 | **0.07** |
| 131014A | EX1 | 5 | 2 | 0.72 | 1.000 | 0.53 | **0.14** |
| 140206B | TR2 | 3 | 2 | 4.00 | 1.000 | 0.55 | 0.30 |
| 140206B | TR3 | 5 | 1 | 0.18 | 0.808 | **0.17** | **0.16** |
| 140206B | TR4 | 4 | 2 | 1.63 | 1.000 | **0.25** | 0.40 |
| 231129C | EX0 / TR1 | 1 | 3 | 0.03 | 0.996 | 0.93 | 0.90 |
| 231129C | TR2 / EX1 | 4 | 3 | 0.35 | 0.808 | 0.65 | 0.43 |

Episodes with no pulse rows fall back to the duration (T90 everywhere; GRB140206B EX0/TR1/TR5).
Reading: GRB080916C TR2 (the episode behind $\Gamma_{\min}=741$, $t_v=0.43$ s) rests on a pulse that supplies only 26% of the model flux at its peak
and 8% at the photon's arrival -- exactly the suppressed-by-norris2's-tail case. GRB131014A TR2/EX1 and GRB140206B TR3/TR4 are similar.

### 3. Two selection rules existed in the code and disagreed for five episodes -- **RESOLVED 2026-10-02: the fitters' rule is now used everywhere**

**Resolution (user decision, 2026-10-02):** the fitter is the primary selector, so `lorentz_factor.py::load_norris_tv()` now applies the fitters' rule (nearest preceding onset among
still-active pulses) instead of nearest `t_peak`; the five tables below were regenerated and synced. Full account in `lorentz_factor.md` §15. The paragraph and tables
below describe the situation before the change.

- The **fitters** (`shared_utilities.py::assign_pulse`, called identically by all four `fitter_GRB*.py`) assign a photon to the pulse with the latest onset
  `t_s <= t_arr` among pulses still above `ACTIVE_THRESHOLD_FRAC = 0.01` of their own peak -- nearest-preceding-onset, i.e. temporal proximity.
- **`load_norris_tv()`** uses nearest `t_peak` to the photon (the rule locked in `PHASE5_TV_PLAN.md`).

They pick different pulses for (checked 2026-10-02 against the CSV parameters):

| episode | rule used for $\Gamma_{\min}$ (nearest $t_\text{peak}$) | fitter assignment rule (nearest preceding onset) |
|---|---|---|
| GRB231129C EX0 / TR1 | pulse 1: $t_v=0.812$ s | pulse 3: $t_v=0.606$ s |
| GRB231129C TR2 / EX1 | pulse 4: $t_v=0.433$ s (mc_kept 0.81) | pulse 5: $t_v=0.824$ s |
| GRB140206B TR4 | pulse 4: $t_v=14.5$ s | pulse 6: $t_v=3.23$ s |
| GRB080916C TR5 | pulse 6: $t_v=1.60$ s | pulse 5 (not a candidate row in TR5) |

(The GRB080916C TR5 case is moot: TR5 is cut by the 1 GeV floor.) All other episodes agree. **Which rule is right is the user's call; nothing was
changed.** Note the effect on the paper: GRB231129C's TR2/EX1 and GRB140206B's TR4 $\Gamma_{\min}$ (new redshift-sweep tables) would change under the
other rule; GRB080916C's table is unaffected.

### 4. Stale text found while checking

- `assign_pulse`'s docstring said "whichever pulse is dominant at that instant", but the code implements temporal proximity with the 1% active
  threshold (dominant-flux was replaced; see the 2026-09-22 section above). **Docstring corrected 2026-10-02** (docstring only, no behaviour change).
- The "Photon-to-pulse assignment" section above, and later ones, describe **dominant-flux for GRB231129C/GRB140206B**. After the 2026-09-27
  restructure all four fitters call the single shared `assign_pulse`, so that description no longer matches the code.

## Paper figure of the fits — `norris_fit_plot.py` → `norris_fits_all.png` / `.pdf` — **added 2026-11-26**

**What it draws.** Eq. 1 of Norris et al. (2005), $I(t)=A\,\exp(2\sqrt{\tau_1/\tau_2})\exp[-\tau_1/(t-t_s)-(t-t_s)/\tau_2]$, with the parameters read from `norris_fit_results_GRB*.csv` ($A$ in counts/s), over the background-subtracted 10-400 keV light curve summed over the NaI detectors. Nothing is refitted; no randomness. `fig:norris_fits` in paper section 5.4.

**Judgement calls (Claude; the user asked for the figure).**
- A new script rather than the fitters' four plots: those carry a seven-entry parameter legend each that would be unreadable at paper size, and label the peak-normalised curve "counts/s" (`BUGS.md` OBS-15).
- Highlighted pulses are those that give the $t_v$ of any episode (`t_v_source == "norris"` in `lorentz_factor/variability_timescales.csv`). The dotted lines are those episodes' highest-energy LAT photon arrivals. **Changed 2026-11-29 (`BUGS.md` BUG-28):** the selection was read from the two Limit A result files, which left GRB080916C pulses 5 (TR4) and 6 (EX1) drawn as other pulses although the magnetisation bound uses them. GRB080916C now has five highlighted pulses (a fifth colour, `C0`, added); the other three panels select the same pulses as before. TR5 has no pulse-based $t_v$ and gets no dotted line.
- A single pulse is drawn only above 0.5% of its own peak; the total fit is drawn everywhere. Count rates are in $10^3$ counts/s, and the time range runs from $T_0$ or the first episode start to the last episode end, padded by 4%.
- The pulse assignment is imported from `lorentz_factor.py` (a `sys.path` insertion) rather than copied.

**Checks.** The script asserts that every fitted pulse is in the CSV, that each highlighted pulse's $t_v$ equals the recorded value, and that the two Limit A result files agree with the record on $t_v$ and the photon arrival wherever they list the episode; figure viewed (again on 2026-11-29). Visible in the figure and not investigated: the total fit departs from the data near $t\approx25$ s in GRB080916C and between about 2.1 and 2.4 s in GRB131014A.

## Optional per-pulse $t_s$ bounds in `NorrisFitter` (`ts_bounds`) — **added 2026-12-07**

**What changed.** `NorrisFitter(x, y, max_iterations, ts_bounds=None)` now takes an optional dict mapping a 1-indexed pulse number (the same convention as `tv_mc_summary`) to a `(low, high)` bound on that pulse's $t_s$, in seconds since trigger. Pulses not named keep the default bound, the data's full time range. With `ts_bounds=None`, `fit_boundaries()` returns the same tuples as before. Checked: an early-window GRB140206B fit gives bit-identical parameters and covariance to the committed `norris_fit.py`. Out-of-range pulse numbers and `low >= high` raise `ValueError`; a p0 outside its bound is rejected by `curve_fit` itself. The user asked for this; the design is Claude's.

**Why.** A Norris pulse with $\tau_1\gg\tau_2$ has a flat direction: $t_s$ can slide far before the pulse with $\tau_1$ rising and $\tau_2$ falling, while $t_\text{peak}$ and $t_v$ hardly change. For GRB140206B's late pulse (n0+n1), with $t_s$ fixed anywhere from $-46$ to $60$ s and the other pulses held at the 2026-12-07 6-pulse fit, the residual sum changed by only 1.5%. Over the same range $t_\text{peak}$ moved between 122 and 125 s and $t_v$ between 22.7 and 23.1 s. Unbounded, the optimizer drifts along this direction slowly, and stops wherever it stops. In the user's 2026-12-07 runs that was $t_s=-46$ s ($t_v$ 22.1 s), then the first data bin at $-133$ s ($t_v$ 19.8 s); the TR2 broad pulse moved the same way ($t_s=-8.3$ s, $\tau_1=193$, $t_v$ 6.2 s, against 8.1 s the run before). A 7-pulse joint fit unbounded often did not finish. With every pulse's $t_s$ bounded, a 6-pulse GRB140206B fit converged in 2-5 s.

**Caveat.** A pulse that ends on its bound has a $t_s$ set by the bound, not by the data. Its $t_v$ then depends on that bound, though weakly here (late pulse: 21.7 s at $t_s\ge40$, 20.4 s at $t_s\ge60$, both in 7-pulse joint fits). The bound itself is a judgement call and belongs in the fitter script beside the p0. No fitter uses `ts_bounds`: the final GRB140206B fit (2026-12-08, below) converges without it, and its unused `TS_BOUNDS` dict was removed from `fitter_GRB140206B.py`. The `norris_fit.py` copies under `experiments/window_sensitivity_*/` and `norris..py` were not changed.

## GRB140206B n0+n1 refit: 8 pulses, TR4 shoulder, envelope pulse — **2026-12-08**

**Context.** GRB140206B was refit with n0+n1 only, after n3 was dropped (user decision 2026-12-07). With 7 pulses, the 23-25 s TR3 feature came out weak: $A=0.029$, `mc_kept_fraction` 0.47, below the 0.5 gate. TR3 would then fall back to its duration, 6.72 s. The Bayesian experiment (`experiments/bayesian_norris_GRB140206275/bayesian_norris.md`) found that the data need a second component in TR4. A free extra pulse (dynesty B7u) went to the TR4 decay shoulder, $t_\text{peak}=38.55^{+0.62}_{-0.77}$ s, $t_v=4.67^{+0.52}_{-0.42}$ s.

**Fit (user's p0; the shoulder is seeded from the B7u best-fit sample).** Unbounded, default `max_iterations`. It is reproducible: two runs from this p0, at 10:38 and 14:35, gave identical parameters.

| pulse | role | $t_s$ | $t_\text{peak}$ [s] | $t_v$ [s] | kept | used for |
|---|---|---|---|---|---|---|
| 1 | precursor ($\tau_1$ on the $10^{-4}$ floor) | $-0.06$ | $-0.05$ | 0.60 | 0.51 | — |
| 2 | TR2 broad | $-0.24$ | 12.84 | 6.41 | 1.00 | — |
| 3 | TR2 narrow | 12.10 | 13.91 | $1.653\pm0.04$ | 1.00 | TR2 |
| 4 | long tail, decay 57 s ($\tau_1$ on the floor) | 12.03 | 12.11 | 20.0 | 0.51 | none (envelope) |
| 5 | TR3 spike | 21.48 | 24.58 | $2.30^{+0.41}_{-0.67}$ | 0.83 | TR3 (753 MeV) |
| 6 | TR4 peak | 23.88 | 30.15 | $2.37^{+0.20}_{-0.38}$ | 0.94 | TR4 |
| 7 | TR4 shoulder | $-6.2$ | 38.63 | 4.16 | 0.27 | — (no photon) |
| 8 | TR6 | 47.24 | 123.38 | $20.83^{+0.68}_{-1.01}$ | 0.99 | TR6 |

With the shoulder modelled, the TR3 spike passes the gate again, and TR4 narrows from 3.33 to 2.37 s. That agrees with B7u's TR4, $2.35\pm0.15$ s.

**The envelope pulse (pulse 4).** This long-tail component appears in every fit and in every Bayesian model. Its onset is not constrained. In three runs with near-identical p0 it started at 12.03, 15.79 and 20.26 s. Under the latest-onset rule, that alone moved the TR2 photon between pulse 3 (1.65 s) and pulse 4 (20.4 s), and in one run also the TR6 photon. User decision (2026-12-08): `lorentz_factor.py` drops a pulse from photon assignment when its $t_v$ exceeds the duration of every episode it lies in (`envelope_pulses()`, `lorentz_factor.md` §23). This excludes only this pulse in the sample. The fitters apply the same rule since 2026-12-10 (see the section below).

**Comparison** with the committed n0+n1+n3 values: TR2 1.882 → 1.653, TR3 1.022 → 2.30, TR4 3.230 → 2.37, TR6 22.64 → 20.83 s.

**Caveats.**
- TR3's $t_v$ depends on the decomposition. Here the 22-27 s bump is its own pulse. In the Bayesian models it is the rising edge of the long-tail pulse, which would give TR3 17-29 s (more than the episode). An 8-component dynesty run (B7u plus a TR3 spike) would test this; it is not run.
- Pulses 1 and 4 end on the $\tau_1$ floor. The covariance is less reliable for a parameter at a bound, so the errors of the neighbouring pulses 3 and 5 may be slightly underestimated.
- The alternative p0 (pulse 2 $t_s$ 1.5 rather than 0.6) took pulse 4 off the floor. It gave TR2 1.615, TR3 2.39, TR4 2.36 and TR6 21.17 s, all within the errors above, but put a visible kink in the total model at 16 s. The user kept the 0.6 p0.

## Envelope rule adopted in the fitters — **2026-12-10**

**What changed (user decision).** `shared_utilities.py` gained `get_envelope_pulses()`: a pulse is an envelope pulse when its MC $t_v$ exceeds the duration of every episode its peak lies in (a pulse in no episode is kept). `assign_pulse()` and `get_pulse_summary()` take `excluded_pulses`, and each `fitter_GRB*.py` passes the set through. `save_data()` writes an `is_envelope_pulse` column to `norris_fit_results_GRB*.csv`. This is the same rule as `lorentz_factor.py`'s `envelope_pulses()` (`lorentz_factor.md` §23), now implemented in both places; the two must stay in sync.

**Effect.** Only GRB140206B pulse 4 is an envelope pulse; the other three bursts have none, so their photon assignments are unchanged. Of pulse 4's four photons, the 316 MeV photon (49.9 s) goes to pulse 7 (the TR4 shoulder), and the 285, 167 and 195 MeV photons (60.5, 63.4 and 81.6 s) are assigned to no pulse, because no other pulse is above the 1% active threshold there. Pulse 4 now shows 0 photons, pulse 7 one. The envelope sets agree with `lorentz_factor.py`'s for all four bursts, and no limit changes (its inputs do not include these columns).

**Rerun note.** All four fitters were rerun. GRB080916C and GRB140206B reproduced the committed fit parameters and $t_v$ exactly. GRB131014A and GRB231129C reproduced them only to $\le0.15\%$ in $t_v$ (optimizer-level noise on this machine), so their committed CSV values and figures were kept, with the new column added and the photon columns checked identical to the rerun. Rerunning those two fitters here will therefore rewrite their CSVs and figures with changes at that level.
