# GBM-only refit robustness check (GRB131014A) — method notes

> **Provenance of this file (2026-10-20).** This note was found missing from the working tree: it was untracked and gitignored in commit `ec31e4c` ([main-minor-87], 2026-09-06), "file remains on disk, just no longer versioned", and is not on disk on this machine. `bb_fraction`/`photospheric_radius`/`lorentz_factor`'s notes, `HISTORIC_PAPER_REVIEW.md` ("`gbm_only_refit.md` §6-9") and the docstrings of `gbm_only_refit.py` / `gbm_only_refit_3way.py` all still cite it. **§§1-5 below are the last committed version (parent of `ec31e4c`, i.e. as of 2026-09-03 / the 2026-09-01 work), restored from git with dated "Update 2026-10-20" corrections where the CSV or code has since moved. §6 (three-way extension) and §7 are new**: the original §6-9 that covered the three-way work (written 2026-09-06) post-dated the last committed copy and could not be recovered, so §6 is reconstructed from `gbm_only_refit_3way.py`, its CSV, the commit message of `ec31e4c` and `HISTORIC_PAPER_REVIEW.md` item #7. If the original survives on the other machine, prefer diffing against it. The script docstrings cite older section numbers: "Sec 2" (T90 case) = §3 here, "Sec 3" (same-seed rejection) = §4 here, "Sec 6" (three-way reasoning) = §6 here.

> **Pending changes (2026-12-28); the numbers below are not updated.** (1) The joint T90 fits of GRB131014A had a wrong start for NaI 11 and were replaced, also in `results.json`; this folder's outputs still use the old ones. (2) TR2 and EX1 have a hotter solution with a lower C-stat, joint and GBM only; it is adopted and in `results.json` since 2026-12-28, but not in this folder's outputs. (3) The 40 keV set was not checked for hot solutions. See `codes-for-paper/hot_blackbody/SUMMARY.md` and `REPLACEMENT_PLAN.md`.

## 1. What the code computes

Weakness #6 in `review-resolution.md` (now `HISTORIC_PAPER_REVIEW.md` §review-resolution.md) asks whether GRB131014A's blackbody (BB) detections could be
an artefact of the joint GBM+LAT fit, since this burst sits at a large (~70 deg) LAT off-axis angle for its entire
T90. A WebSearch confirmed Fermi-LAT's effective area is ~0 below 100 MeV regardless of off-axis angle, which rules
out the specific mechanism the weakness doc proposed (LAT-band curvature masquerading as GBM-band BB curvature,
since the BB lives at kT ~ 27-59 keV, entirely inside GBM). That leaves a softer, indirect concern: LAT data could
still bias the *other* continuum parameters through the shared joint likelihood in a way that happens to favour a
spurious BB. The only way to close that off is to drop LAT and refit GBM alone.

The user ran that refit in RMFIT (GBM/NaI+BGO only, LAT excluded from the likelihood) for all five of GRB131014A's
episodes and added it to `results.json` under a new top-level key, `GRB131014215GBM`, alongside the existing joint
fit `GRB131014215`. This folder's script, `gbm_only_refit.py`, loads both and compares them episode by episode:

- Does the same model win in both fits (`model_name_joint` vs `model_name_gbm`)?
- Is the fitted kT_BB consistent within 1sigma between the two fits?
- Does BB clear the paper's own selection threshold (Delta-C-stat >= 28.74, Delta k = 2) in the GBM-only fit, using
  the same rule stated in `section-1-introduction.tex`?
- f_BB (observer-frame, bolometric, 1 keV - 10 MeV), recomputed for the GBM-only fit with the identical MC machinery
  `bb_fraction/bb_flux_fraction.py` uses, so the two columns are on the same footing.
- How much does dropping LAT actually shift kT_BB and f_BB, as a fractional (%) difference, not just whether the two
  are consistent within error — added 2026-09-01 per user request ("a cool addition" to see the size of the effect,
  not only whether it's statistically indistinguishable from zero).

Output: `gbm_only_refit_comparison.csv` (one row per shared episode; `n_samples=10000`, `seed=3624228654` = `seed_from_name("gbm_only_refit.py")`, matching `seed_registry.yaml`) and three figures, ranked by how directly each
answers the #6 concern (see Sec 3 for the reasoning):

- **`gbm_only_refit_kt_comparison.png/.pdf` (primary)** — kT_BB, joint vs GBM-only, per episode.
- **`gbm_only_refit_delta_cstat.png/.pdf` (primary)** — Delta-C-stat (BB significance), joint vs GBM-only, against
  the 28.74 threshold. Added 2026-09-01 per user request, after discussing that this is the paper's own statistical
  currency for "is BB required," more central to #6 than kT_BB matching.
- **`gbm_only_refit_fractional_diff.png/.pdf` (secondary / optional)** — % difference (GBM-only vs Joint) in kT_BB
  and f_BB, two stacked panels. Useful supporting detail (quantifies *how much* the two fits differ, not just
  whether they're consistent), but not needed to make the #6 case on its own.

## 2. Code walkthrough (for reference, not just the paper)

This section walks through `gbm_only_refit.py` function by function, in plain terms, since the file mixes several
distinct ideas (results.json parsing, C-stat model selection, Monte Carlo flux decomposition) that are each simple
on their own but easy to lose track of together.

**Loading the two fits (`main()`, top half).** `results.json` is a nested dict: GRB name -> episode string ->
model name -> fit numbers. `GRB.from_dictionary()` (from `grb_research.grb_core`, not written in this folder) turns
one GRB's slice of that dict into a `GRB` object whose `.intervals` is a list of `TimeInterval`s (T90, EX0, TR1, ...),
each carrying a `.models` `ModelSet` (BAND, BAND_BB, SBPL_BB, ...) with each model's fitted parameters, its
covariance matrix, its C-stat/dof, and its `_status` flag (`BEST`/`SAFE`/`UNSAFE`, as recorded by RMFIT). This script
calls `GRB.from_dictionary()` twice — once for `"GRB131014215"` (the joint GBM+LAT fit) and once for
`"GRB131014215GBM"` (the GBM-only refit) — giving two independent `GRB` objects to compare episode by episode.
`episode_label()` just turns a `TimeInterval` into the short string used throughout the paper (`"T90"`, `"TR1"`, ...).

**Comparing model selection (`base_bb_delta_cstat`, `any_bb_step_clears_threshold`).** The paper's rule for adding a
blackbody is: fit BASE and BASE+BB, and keep the BB version only if the C-stat improves by at least 28.74 (this is
the "Delta k = 2" threshold from `section-1-introduction.tex`, since BB adds exactly 2 parameters, `amp_bb` and
`kt_bb`). `base_bb_delta_cstat()` looks up one base/BB pair (e.g. `"BAND"` and `"BAND_BB"`) in one episode's model
set and returns their C-stat difference (or `None` if either wasn't fit). `any_bb_step_clears_threshold()` calls
that for all four base models (BAND, CPL, SBPL, PL) and returns `True` if *any* of them clears 28.74 — this is
independent of whichever model `results.json` actually marks as `BEST`, which is what let it catch the T90 labelling
mistake (Sec 4): the recorded winner had no BB in it, but a different BB model in the same episode cleared the
threshold easily.

**The Monte Carlo pieces (`analytic_bb_bolometric_flux`, `split_energy_flux`, `compute_f_bb`,
`paired_ratio_pct`).** These exist because f_BB (what fraction of the total flux is thermal) is *not* a fit
parameter — it has to be computed from the fitted spectrum, and its uncertainty has to come from resampling the fit,
not from a single formula. The mechanism (copied from `bb_fraction/bb_flux_fraction.py`, per this project's
cross-folder-import convention):
1. `draw_model_samples()` (defined in `grb_research`, not here) draws N=10,000 parameter vectors from a model's fit
   covariance matrix (a multivariate Gaussian approximation to the fit's uncertainty), then rejects and re-draws any
   vector that violates a physical constraint (e.g. a negative amplitude) until all N are valid.
2. `split_energy_flux()` evaluates the spectral model at those N parameter vectors over an energy grid and integrates
   it, returning both the blackbody component's flux and the total flux, for all N draws at once.
3. `compute_f_bb()` divides the two to get N samples of f_BB, discards any that landed outside (0, 1) (numerical
   edge cases from the Gaussian tails), and reports the 50th percentile as the value with the 16th/84th as the
   asymmetric 1-sigma interval — the same summarise-by-percentiles pattern used everywhere MC is used in this
   project.
4. `paired_ratio_pct()` does the analogous thing for the *ratio* between the two fits: draw N samples from the joint
   fit's covariance and N samples from the GBM-only fit's covariance (independently — see Sec 4 for why this
   matters), compute kT_BB and f_BB for each, and take percentiles of `(gbm_sample / joint_sample - 1) * 100`
   directly, rather than computing each side's error separately and combining them with a formula. This is what
   produces the fractional-difference plot's (correctly asymmetric) error bars.

**Assembling one row (`build_row`)**: for one episode, this pulls each fit's `_status: BEST` model, calls the pieces
above, checks whether the two fits agree on the winning model and on kT_BB (within combined error), and packages
everything into one `ComparisonRow` — one row of the output CSV.

**The three figures (`make_plot`, `make_delta_cstat_plot`, `make_fractional_diff_plot`)** are matplotlib boilerplate
on top of the CSV: point plots with error bars, coloured by fit type and shaped by episode
(`EpisodeMarkerResolver`, an existing project convention — not invented in this folder), saved to `.png` and `.pdf`
via `update_style()`'s shared rcParams. `make_delta_cstat_plot()` plots `delta_cstat_joint`/`delta_cstat_gbm` on a
log y-axis (the values span roughly an order of magnitude) against a horizontal line at `DELTA_CSTAT_THRESHOLD`.

## 3. Result

**Which figure to use where (decided 2026-09-01, jointly):** `gbm_only_refit_kt_comparison.pdf` and
`gbm_only_refit_delta_cstat.pdf` are the **primary** pair for the paper -- between them they show that the same
model wins with matching kT_BB (physical consistency) *and* that BB clears the selection threshold by a wide margin
in both fits (statistical robustness), which is the whole #6 argument in two panels. `gbm_only_refit_fractional_diff.pdf`
is **secondary / optional** -- it quantifies the size of the (already-established-as-consistent) difference, useful
supporting detail if a reviewer or the text wants a number, but not load-bearing for the argument itself.

**All 5 episodes: clean, positive confirmation.** The same BB-augmented model wins in both the joint and GBM-only
fits in every episode (BAND_BB for T90/EX0/TR1/EX1, SBPL_BB for TR2), kT_BB agrees within 1sigma throughout
(e.g. TR1: 44.05 +/- 1.62 keV joint vs 44.49 +/- 1.54 keV GBM-only; T90: 34.92 +/- 0.80 keV joint vs
35.36 +/- 0.76 keV GBM-only), and the BASE -> BASE+BB step clears the 28.74 threshold by a wide margin in the
GBM-only fit in every episode (Delta-C-stat = 46-382). `status_consistent_with_threshold_gbm` is `True` for all
5 rows. This directly answers the #6 concern: the BB detections do not depend on LAT being in the fit, closing even
the indirect joint-likelihood pathway, not just the effective-area mechanism the weakness doc originally named.

**T90 anomaly (resolved 2026-09-01):** an earlier version of `results.json`'s `GRB131014215GBM` entry had no
`BAND_BB` key for T90 at all -- `any_bb_step_clears_threshold()` (Sec 2) flagged `status_consistent_with_threshold_gbm
= False` for that one row, since `SBPL_BB` was present and cleared the threshold by Delta-C-stat = 491 while the
recorded winner was a non-BB `BAND`. Traced to a labelling mistake on the user's side: the T90 GBM-only BB fit had
been saved as `BAND_PL` instead of `BAND_BB`. Renamed and `results.json` regenerated; BAND_BB is now present
(C-stat = 672.02/448, correctly beating SBPL_BB's 690.20/448) and recorded as `_status: BEST`, matching the joint
fit's own T90 winner. Re-running the script confirms `status_consistent_with_threshold_gbm = True` for all 5
episodes with no remaining exceptions. This is exactly the kind of disagreement the independent
`any_bb_step_clears_threshold()` check exists to catch -- it flagged a real data problem, not the script's.

**BB significance (delta-C-stat plot, added 2026-09-01):** in every episode, GBM-only's Delta-C-stat is *higher*
than the joint fit's, not lower -- T90: 359.7 (joint) vs 381.7 (GBM-only); EX0: 179.6 vs 197.6; TR1: 164.2 vs 180.7;
TR2: 74.3 vs 91.0; EX1 (the weakest case in both fits): 30.4 vs 46.4, still 1.6x the 28.74 threshold. Dropping LAT
does not weaken the case for a blackbody in this burst; if anything the GBM-only likelihood prefers it slightly more
strongly in every single episode, which is the opposite of what the #6 concern (LAT systematics manufacturing a
spurious BB) would predict.

**Size of the effect (fractional-difference plot, paired-MC version):** kT_BB shifts by roughly +0.8% to +3.2% (**Update 2026-10-20, from `gbm_only_refit_comparison.csv` `kt_bb_diff_pct`: 0.85-3.16%; this note originally said +0.7% to +3.1%, before the seeding overhaul re-drew the MC**)
(GBM-only relative to Joint, all consistent with zero within error) across the 5 episodes; f_BB shifts by roughly
+6.7% to +18.0% (**Update 2026-10-20, `f_bb_diff_pct` 6.66-18.01%; originally +6.6% to +17.3%**) (also all consistent with zero within their larger MC errors, but systematically positive in every
episode -- GBM-only always reads *somewhat* higher, never lower). The consistent sign, even though no single episode
is individually significant, is noted as a mild pattern worth keeping in mind rather than a detected effect -- 5
small positive shifts is not itself evidence of a systematic (no combined/stacked significance test was run across
episodes), but it is the kind of pattern a fuller write-up of #6 should mention rather than only quoting the largest
per-episode error bar.

## 4. Judgement calls

- **Log y-axis for the delta-C-stat plot.** Values span roughly one order of magnitude (30-380) across episodes;
  a linear axis would compress EX1 (the case closest to threshold, and therefore the most important one to read
  precisely) into a few pixels while T90 dominates the plot. Log scale keeps the 28.74 threshold line and every
  point legible at once. Decided by Claude.
- **Fractional-difference errors use paired Monte Carlo, not linearized (delta-method) error propagation --
  upgraded 2026-09-01 per user request.** The first version combined each side's already-computed marginal error
  analytically (`sigma(a/b-1) = sqrt((sigma_a/b)^2 + (a*sigma_b/b^2)^2)`), collapsing f_BB's asymmetric MC interval
  to a symmetric proxy to do so. `paired_ratio_pct()` instead draws fresh parameter samples for *each* fit and takes
  percentiles of the ratio distribution directly, which captures whatever asymmetry each side's own posterior has.
  - **A same-seed (common-random-numbers) version was tried first and rejected.** Using the same seed for both
    fits' draws seemed like a reasonable way to "pair" them, but validation showed it was wrong: because both fits
    use the same model form with a similar covariance structure, sharing a seed made the two draws' kt_bb nearly
    perfectly correlated (measured r = 0.9996 for T90's BAND_BB), which collapsed the ratio's spread to an
    artificially tight ~0.15%-wide interval — about 20x tighter than either an independent-draw MC run or the
    original linearized estimate, which agree with each other at the few-percent level. That tightness was a
    seed-sharing artifact (both draws dominated by the same underlying random vector, not by anything physical about
    correlated fits), not a real reduction in uncertainty. Caught by directly checking the correlation coefficient
    and comparing against the earlier delta-method numbers before accepting the result -- the ~20x jump was the
    signal that something was wrong, not a discovery. Fixed by drawing the two fits' samples sequentially from one
    shared, non-reseeded `rng` (Joint's draw advances the generator's state, then GBM-only's draw continues from
    there) rather than two independently-seeded generators (`seed`/`seed + 1`, the original fix, superseded during
    the RNG/seeding overhaul so this file's `rng` is built and threaded the same way as every other script in
    `codes-for-paper/`); the two fits are separate RMFIT optimizations with no actual joint covariance available
    to justify treating them as paired in the first place, and a single advancing generator gives the same
    practical decorrelation as two independent seeds without a per-call reseed.
- **Legend split into fit-type (colour) and episode (marker), per user request (2026-09-01).** Colour: yellow
  (**superseded 2026-09-01 23:33 per the comment in the script: `JOINT_COLOR` is now `"red"`, for contrast; the paper's captions for `fig:gbmonly-kt` / `fig:gbmonly-cstat` still say "gold" — see §7**) (`JOINT_COLOR = "gold"`, not the project's per-GRB `GRBPlotStyle` colour, since both series here are the *same*
  burst -- colour encodes fit type in this folder, not GRB identity) for Joint, black for GBM-only. Marker: taken
  from `EpisodeMarkerResolver` (`grb_research.grb_utils`), the project's existing per-episode marker convention,
  rather than invented locally -- T90 uses `"s"` to match `bb_flux_fraction.py`'s `T90_MARKERS[1]` for this burst.
  The model name (needed per CLAUDE.md's "identify burst/episode/model" legend rule) is carried on each x-tick
  instead of in either legend, since burst is fixed for the whole figure and every episode uses one model in both
  fits (`models_agree` is True throughout) -- a third legend dimension for a value that never varies would be noise.
- **f_BB and MC settings copied from `bb_fraction/bb_flux_fraction.py`**, not imported, per the cross-folder-import
  convention (CLAUDE.md) — `episode_label`, `analytic_bb_bolometric_flux`, `split_energy_flux`, and the percentile
  MC pattern in `compute_f_bb` are verbatim copies. Same energy band (1 keV - 10 MeV observer-frame), same
  `N_SAMPLES=10000`; the seed itself is now derived independently per file (`seed_from_name(__file__)`, RNG/seeding
  overhaul Phase B), so the joint-fit `f_bb_joint` column here should reproduce `bb_flux_fraction.csv`'s values for
  GRB131014A up to MC noise (not bit-for-bit, since the two files draw from differently-seeded generators in a
  differently-shaped call, but the same distribution) — not cross-checked against that file line-by-line,
  since the two are computed independently from the same model objects for a different purpose (a comparison table,
  not the paper's fraction figure). Decided by Claude.
- **No z / cosmology columns.** f_BB in the 1 keV - 10 MeV observer-frame band is redshift- and
  cosmology-independent per-episode (established in `bb_fraction.md`), and this check never touches a rest-frame
  quantity, so those columns would be dead weight per CLAUDE.md's CSV convention. Decided by Claude.
- **`DELTA_CSTAT_THRESHOLD = 28.74` used uniformly.** Every BASE -> BASE+BB step adds exactly 2 free parameters
  (`amp_bb`, `kt_bb`), so the single Delta k = 2 threshold from `section-1-introduction.tex` applies to all four
  base models without needing the Delta k = 4 (34.56; 36.86 until 2026-11-28, BUG-27) threshold used elsewhere for the further BASE+BB+PL step,
  which isn't part of this specific BB-survives-without-LAT question. Decided by Claude.
- **`any_bb_step_clears_threshold()` checks every base/BB pair present, not just the recorded winner's pair.** An
  earlier version only checked the *recorded* winner's own base model, which silently missed the T90 case (the
  recorded winner, BAND, has no BB counterpart at all in the fit output, so the naive check saw nothing to compare
  and reported nothing wrong). Checking every present pair independently of what's recorded is what surfaced the
  anomaly. Decided by Claude, after the first version produced a false "all consistent" read on a manual spot check.
- **Plot scope kept to the 4 confirmed episodes in the kT comparison plot.** T90 has no `kt_bb_keV_gbm` to plot at
  the time this decision was made (no BB model fit for it yet), so it appeared only as the lone joint-fit point;
  adding a placeholder or annotation for the missing GBM-only T90 point was judged more likely to be misread as "T90
  has no BB without LAT" (not established at the time) than to add clarity. Superseded by the T90 fix (Sec 3) --
  all 5 episodes now plot normally -- but the reasoning is kept here since the same judgement would apply again if a
  future episode is ever missing a point.

## 5. Validation

- Re-ran the `any_bb_step_clears_threshold` check by hand for T90 GBM-only from the raw `results.json` values
  (SBPL: 1181.228515625/450, SBPL_BB: 690.1964111328125/448) — Delta-C-stat = 491.03, matches the script's output.
- Cross-checked that the joint-fit `model_name_joint` column matches the independently-established canonical
  per-episode model list for GRB131014A from `bb_fraction/bb_flux_fraction.csv` (BAND_BB for T90/EX0/TR1/EX1,
  SBPL_BB for TR2) — exact agreement, confirming `GRB.from_dictionary` on the `GRB131014215` key reproduces what
  the rest of the paper already uses.
- `kt_consistent_1sigma` uses a simple combined-error check (`|Delta kT| <= sqrt(err_joint^2 + err_gbm^2)`), not a
  full covariance-aware comparison — sufficient for a sanity check across 5 episodes where the differences are all
  well under 1 combined sigma.
- The paired-MC fractional-difference numbers were cross-checked against the original linearized (delta-method)
  numbers before being accepted (Sec 4) — both approaches agree to within about 1 percentage point on the median and
  give similarly-sized error bars, which is the expected behaviour when the underlying quantities are close enough
  to Gaussian for the linear approximation to hold; the two independent calculations agreeing is itself a check that
  neither has a sign or scale error.

## 6. Three-way extension: GBM-only with NaI >= 40 keV (weakness #7) — reconstructed 2026-10-20

**Why (user, 2026-09-06).** `HISTORIC_PAPER_REVIEW.md` item #7 asks for an instrumental-artifact / low-energy-threshold robustness test: GRB131014A's blackbody temperatures (27-59 keV across the sample) sit around the NaI iodine K-edge (33.2 keV), and the burst's geometry is extreme (ROI = 12 deg, zenith = 100 deg per the user). The user re-ran the GBM-only RMFIT refit with the NaI lower bound raised from the standard threshold to 40 keV (NaI 40-900 keV) and stored it as `results.json` key `GRB131014215GBM40keV`.

**What `gbm_only_refit_3way.py` computes.** The same per-episode quantities as §1, for three fits: Joint (`GRB131014215`), GBM-only (`GRB131014215GBM`) and GBM-only NaI >= 40 keV. Helpers are imported from `gbm_only_refit.py` (`import gbm_only_refit as two_way`) rather than copied, on the precedent of `compute_tau_hat` (a same-folder import needs no `sys.path` work). Outputs: `gbm_only_refit_3way_comparison.csv`, `..._kt_comparison`, `..._delta_cstat`, `..._fractional_diff` (`.png`/`.pdf`); fit colours red / black / blue.

**Judgement calls.**
- *Separate script and outputs, not an edit of the two-way one* (jointly, 2026-09-06): the two-way figures are already embedded in the paper with specific numbers quoted in the text; changing them in place would silently invalidate that prose.
- *Two adjacent fractional-difference edges, not all three pairs*: GBM-only vs Joint (the effect of dropping LAT; repeated so the CSV is self-contained) and GBM40 vs GBM-only (the effect of raising the NaI threshold with LAT already excluded). The third edge (GBM40 vs Joint) is recoverable by composing the two ratios and is not separately computed. Same sequential-draw paired-MC scheme as §4.
- *Joint fit's BB status is not re-checked* here (established elsewhere); the independent Delta-C-stat >= 28.74 check is applied to the two GBM-only fits.
- *Not folded into the paper (user decision, 2026-09-06, recorded as #7 CLOSED).* Kept as an internal check; no paper text. Registered as `unused` in `seed_registry.yaml` (`gbm_only_refit_3way`, seed 3661002748) and with `note:` only in `figure_registry.yaml`.

**Results, from `gbm_only_refit_3way_comparison.csv` (read 2026-10-20).**
- BB is still required at every episode at the raised threshold: Delta-C-stat (GBM40) = 241.1 / 134.5 / 121.1 / 81.0 / 49.5 for T90 / EX0 / TR1 / TR2 / EX1, versus 381.7 / 197.6 / 180.7 / 91.0 / 46.4 for the standard-range GBM-only fit, all well above 28.74.
- kT_BB shifts upward in every episode: GBM40 vs GBM-only +6.75% (T90), +2.14% (EX0), +2.25% (TR1), +17.6% (TR2), +16.2% (EX1). It is *not* consistent within 1 sigma of the standard GBM-only value for T90, TR2 and EX1 (`kt_consistent_1sigma_gbm_gbm40` False), e.g. TR2 28.09 -> 33.03 keV. f_BB shifts are +1.1 / -0.3 / -1.5 / +20.3 / +81.5 % (EX1's is large and carries a +/-27-33 % interval).
- EX1's winning model changes BAND_BB -> SBPL_BB at the raised threshold (`models_agree_all3` False only for EX1); the other four agree across all three fits.
- Reading (interpretation, not a claim made in the paper): BB detection is not a low-energy-NaI artefact, but kT_BB carries a modest systematic from the low-energy leverage on the Wien tail, concentrated in the weakest-BB episodes (TR2, EX1). The kT comparison against the *joint* fit is also not consistent for T90, TR2, EX1.

**Cannot be rerun, by design (user decision, 2026-10-20).** `gbm_only_refit_3way.py` does `data[GBM40_KEY]` on `results.json`, but `GRB131014215GBM40keV` was deliberately left out of `results.json` in `ec31e4c` (the key list today is `GRB080916009, GRB131014215, GRB131014215GBM, GRB140206275, GRB231129779`), so a rerun raises `KeyError`. This is accepted rather than fixed: the script is removed from `runner_registry.yaml` (documented in its "Deliberately excluded" block), and the 2026-09-06 CSV and figures on disk are the record. The raw-interval directory `GRB131014215GBM40keV/` is still present.

**Why the test is not in the paper (user, 2026-10-20).** The purpose was to see whether removing the iodine K-edge region (NaI >= 40 keV) changes what the overall GBM-only fit finds. Every blackbody that was verified in the standard-range GBM-only data was also verified in the K-edge-removed data, so a second, near-identical robustness test adds nothing to the paper. The kT_BB and f_BB shifts and the EX1 model flip recorded above remain the 2026-09-06 findings; they were judged not to change the BB detection conclusion. (The reason the entry was left out of `results.json` itself was not recorded anywhere; this paragraph is the user's account of why the experiment is internal-only.)

## 7. Known limitations and open questions

- This folder does not update `review-resolution.md` or the paper text on its own — it produces the comparison data
  the user needs to decide how (or whether) to write up #6, per the division of labor already used for every other
  RMFIT-dependent item in this project (the user runs RMFIT, Claude parses/compares).
- `GRB131014215GBM` is a non-standard results.json key (not in `grb_constants.short_to_long`), so it's loaded here
  via `GRB.from_dictionary` directly rather than through `prepare_grbs`/`GRBCatalog`, which assumes the standard
  short-name mapping. This is fine for a one-off comparison script but would need a name-mapping entry if this key
  is ever consumed by another script in this project.
- The paired-MC ratio still doesn't use the *true* joint covariance between the two fits (which doesn't exist --
  they're separate RMFIT optimizations), so it's still an approximation: sequential draws from one shared,
  non-reseeded generator are a reasonable default in the absence of that information, not a claim that the two
  fits are actually statistically independent
  (they share the same underlying GBM photon counts). No sensitivity check was run on how much the paired-MC
  intervals would change under a partial, hand-specified correlation.
- **Update 2026-10-20 — paper/figure mismatch to resolve.** `section-6-discussion.tex` lines 42 and 51 describe the joint-fit series as "gold" in both `fig:gbmonly-kt` and `fig:gbmonly-cstat`, but `gbm_only_refit.py` has drawn it red since 2026-09-01 (`JOINT_COLOR = "red"`), and `gbm_only_refit_kt_comparison.png` on disk is red/black (checked by viewing it). Either the captions or the colour needs to change; not done here (paper text is outside this note's scope).
- **Update 2026-10-20 — the CSV/figures were last written 2026-09-04 (two-way) and 2026-09-06 (three-way).** They carry the post-overhaul seeds (3624228654 and 3661002748), so no rerun is pending on seeding grounds.
