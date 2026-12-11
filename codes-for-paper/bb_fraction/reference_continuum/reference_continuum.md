# Reference-continuum sensitivity — method notes (EXPERIMENT)

Companion to `reference_continuum.py`. Written for our own understanding, not for the paper.
Branch `experiment/reference-continuum` of `GRBResearchWork`, started 2026-12-11. **Nothing here is wired into the paper, the registries or the runner.**

---

## 1. Why this exists

The pipeline chooses the continuum (Band, CPL or SBPL) first and tests only that continuum's own blackbody extension (section 4.2 of the paper: the two-stage working-group convention).
`REVIEW_FINDINGS.md` section 4, first item, and referee question 3 ask how much the thermal/non-thermal classification and $f_\text{BB}$ depend on that choice.
Only GRB231129C had a check (V-011, `bb_fraction_sensitivity.py`).

**Decision (user, 2026-12-11): the paper keeps the two-stage convention.** It was used in a previous paper, and Band+BB against SBPL is not a nested comparison, so a joint selection by $\Delta$C-stat has no likelihood-ratio meaning (the same argument that excludes BASE+PL as its own branch). This experiment only measures the dependence; it changes no selection.

## 2. What is computed

For every episode ($26$) and every continuum family $X\in\{$BAND, SBPL, CPL$\}$:

$$\Delta C_X = C_X - C_{X+\text{BB}}$$

with the paper's detection rule (section 4.2), applied per base:

1. both $X$ and $X$+BB are SAFE (the BEST model counts as SAFE; MARGINAL and UNSAFE are not eligible);
2. $\Delta C_X \ge 28.74$ (`safe_good_best.py`, $\Delta k=2$, $5\sigma$);
3. $kT \ge 15$ keV (section 4.2; this rule lives only in the paper text, not in `safe_good_best.py`, so it is written out here as `KT_MIN_KEV` and each criterion is a separate column).

Where an episode is detected under a base, $f_\text{BB}$ is drawn by Monte Carlo exactly as in `bb_flux_fraction.py`: observer-frame 1 keV–10 MeV, plus the rest-frame band at $z=4.35$ (GRB080916C) or the fiducial $z=2$ (others). Shifts are $\Delta f=f_\text{alt}-f_\text{sel}$ in units of $\sqrt{\sigma_\text{sel}^2+\sigma_\text{alt}^2}$, with $\sigma=\tfrac12(\sigma_\text{lower}+\sigma_\text{upper})$ per value (a symmetric approximation, as the errors are mildly asymmetric).

Outputs: `reference_continuum_cstat.csv` (episode × base, with `base_cstat_above_best_base`, how much worse the base continuum fits than the best eligible base), `..._flips.csv`, `..._fbb.csv`.

Figure: `reference_continuum_plot.py` reads the two CSVs (no Monte Carlo, no seed) and writes `reference_continuum_fbb.png/.pdf`: observer-frame $f_\text{BB}$ per episode and base, one panel per burst, marker = base (CPL faint), black ring = base selected in the paper, grey band = detection differs between Band and SBPL. The legend is shared and grey because colour is the burst (named in the panel title). Episodes without a marker have no detection under any base. Checked by eye against the CSV on 2026-12-11 (selected-base markers and the four grey episodes match).

## 3. Decisions and who made them

| Decision | By | Rejected alternative |
|---|---|---|
| Keep the two-stage selection; run the alternatives as an experiment only | user | switching the selection to a joint comparison (not a nested test, moves published numbers) |
| CPL is a flagged *bracketing* case: in every table, `bracketing = True`, never counted in the real-base flip flags | user | treating CPL as a third full base |
| Detection rule copied from the paper's section 4.2, kT cut as a separate column | Claude | applying the cut silently |
| $f_\text{BB}$ for the *selected* base is redrawn with this script's seed, not read from `bb_flux_fraction.csv`, so every comparison uses the same estimator | Claude | reading the existing CSV (different seed and sample stream) |
| Own seed via `seed_from_name(__file__)`; script not added to `seed_registry.yaml` on this branch | Claude | registering it (only if the experiment is promoted) |

## 4. Conventions that could have gone the other way

Observer-frame band and the $z$ values as above; shifts use symmetrised errors; $N$ = `N_SAMPLES` (10 000); a detection under a base requires the *same* rules as the pipeline (no relaxation for alternative bases).

## 5. Validation

- The detection rules coded here reproduce the pipeline's own BEST classification under the selected base in **26 of 26 episodes**.
- Two runs give byte-identical CSVs (checked 2026-12-11).
- $\Delta C$ values agree with the numbers already quoted in `REVIEW_FINDINGS.md` (GRB080916C TR3: 36.5 over Band, 24.1 over SBPL; Band+BB lower than SBPL by $36.5-14.8=21.7$, quoted there as 21.6; TR1 and EX0 pass under Band by 0.19 and 1.8).
- Not done: comparing the selected-base $f_\text{BB}$ against `bb_flux_fraction.csv` row by row (they should agree within the quoted errors).

## 6. Result (2026-12-11)

**Classification flips between the two real bases (Band, SBPL), with the cause:**

| Episode | Selected | Verdict under the other base | Cause |
|---|---|---|---|
| GRB080916C TR3 | SBPL, no BB | Band: detected ($\Delta C=36.5$; SBPL: 24.1) | the Band base fits 14.8 C-stat units worse than SBPL |
| GRB140206B T90 | Band, no BB | SBPL: detected ($\Delta C=64.5$; Band: 24.9) | the SBPL base fits 55.7 worse |
| GRB140206B TR2 | Band, no BB | SBPL: detected (32.8; Band: 22.0) | the SBPL base fits 15.6 worse |
| GRB131014A EX1 | Band, BB | SBPL: not detected | $\Delta C=62.2$ but $kT=9.7$ keV, below the 15 keV cut |

All other episodes give the same verdict under Band and SBPL.
**In every flip where the alternative base *adds* a detection, that base is the poorer continuum by 15–56 C-stat units**, which is the situation in which the blackbody can absorb continuum misfit. The selected base is the better fit in each such case, which is the reason for choosing the continuum first.

**CPL (bracketing only).** CPL differs from the selected result in GRB080916C T90/TR1 and GRB231129C TR1 only because the CPL+BB fit is UNSAFE or the CPL base is UNSAFE, and in GRB231129C EX1/TR2 because CPL+BB is detected ($\Delta C=45.2$, $72.0$) although CPL fits 58 and 67 worse than SBPL. It is not evidence for a thermal component.

**$f_\text{BB}$ where detections coexist.**
- GRB080916C: the three selected episodes move by $\le0.6\sigma$ under any base.
- GRB131014A: SBPL base raises $f_\text{BB}$ by $2.0$–$2.9\sigma$ (to 0.092–0.098 from 0.072–0.078); CPL by $4$–$6\sigma$ (bracketing).
- GRB140206B EX0, TR1: within $0.8\sigma$.
- GRB231129C: the Band base lowers $f_\text{BB}$ by $4.1\sigma$ (T90, 0.142 against 0.227), $2.2\sigma$ (TR1) and $1.5\sigma$ (EX0), reproducing V-011.
- Compared at the *same* base, GRB231129C stays above GRB131014A with no overlap, for Band against Band (0.142–0.195 against 0.072–0.116) and for SBPL against SBPL (0.206–0.247 against 0.092–0.127). The paper's ratios mix bases (each burst's selected base).

## 6b. Matched-base thermal-fraction ratio (`matched_base_ratios.py`, 2026-12-11)

The paper's $\rho$ and $\rho_\text{rest}$ (`eq:fbb_ratio`: GRB231129C over GRB080916C, minimum over maximum and maximum over minimum of the episode medians) put each burst on its own selected base. Here both bursts use the same base. The "selected" row reproduces the paper (3.01–4.92 and 2.12–3.32 against the quoted 3.0–4.9 and 2.1–3.3), which checks the script and this experiment's own Monte Carlo stream.

| Base | Episodes | $\rho$ (observer) | $\rho_\text{rest}$ |
|---|---|---|---|
| each burst's selected base (paper) | T90, EX0, TR1 | 3.0–4.9 | 2.1–3.3 |
| SBPL | T90, EX0, TR1 | 3.0–4.35 | 2.1–3.0 |
| BAND, paper's episodes only | T90, EX0, TR1 | 2.0–3.9 | 1.4–2.6 |
| BAND, every detection | adds GRB080916C TR3 | 1.3–3.9 | 0.97–2.6 |
| CPL (bracketing), paper's episodes only | GRB231129C T90, EX0; GRB080916C EX0 | 2.6–3.1 | 1.9–2.3 |

Same episode in both bursts, paired (all bases, all episodes with both detected): $\rho=2.0$–4.4, $\rho_\text{rest}=1.4$–3.0; Band gives the lowest values (T90: 2.04 and 1.40).

- The ranking (ratio above one) survives matching in the observer frame under every base and in the rest frame whenever the comparison is restricted to the episodes the paper treats as thermal.
- The multiplier does not: with Band for both bursts the lower end falls from 3.0 to 2.0 (observer) and from 2.1 to 1.4 (rest). With SBPL for both only the upper end moves (4.9 to 4.35, 3.3 to 3.0). The paper's range is therefore the envelope of a mixed-base comparison, not a base-independent number.
- The only case with $\rho_\text{rest}<1$ (0.97) uses the hypothetical GRB080916C TR3 detection under a base that fits 14.8 C-stat units worse than the selected one; it is a consequence of that detection, not of matching the base.
- The CPL row has too few episodes to say anything (one GRB080916C episode).
- Medians only, as in the paper; the Monte Carlo errors are not propagated into $\rho$ in either version.

Figure: `matched_base_ratios_plot.py` reads the two ratio CSVs and writes `matched_base_ratios.png/.pdf` (floating bars: the range of $\rho$ over the detected episodes, which pairs different episodes of the two bursts; markers: the same episode in both bursts; dotted lines: the paper's range). The paired CSV now also carries the "selected" rows.

## 7. Known limitations and open questions

- The $f_\text{BB}$ shift in $\sigma$ treats the two estimates as independent although they come from fits of the same data.
- An alternative base is judged here by the paper's thresholds, which are uncalibrated (`REVIEW_FINDINGS.md` section 4, "Thresholds").
- GRB080916C TR3 under Band has $f_\text{BB}=0.106$, about twice the three selected episodes; it is a hypothetical detection, not a result.
- Not yet done: a decision on whether any of this goes into the paper (suggestion: one appendix table and one sentence in the BB-fraction subsection, giving the matched-base ranges of section 6b).
