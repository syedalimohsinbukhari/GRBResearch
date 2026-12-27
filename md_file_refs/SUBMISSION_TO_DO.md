# Work to do before submission

Written 2026-12-27 by Claude, from two read-only reviews made that day (one of the manuscript, one of the code), for discussion between the user and the co-author.
**Nothing here is decided or applied.** Items that reopen an earlier decision say so. File shorthand: `s4:28` is `tex_files/section-4-*.tex` line 28; `abs` is `abstract_short.tex`. Line numbers are of 2026-12-27.

**Tags.** *Checked*: Claude confirmed it against the files after the review. *Reviewer*: reported by a review agent, not re-checked. *Recorded*: already in `REVIEW_FINDINGS.md` (RF) or another note. *New*: not found in the notes.

## Status, 2026-12-27 (later the same day)

Where this differs from the text below, this section is right. Details: `LAT_analysis/fit_file_counts.md` and `REWRITE.md` section I.

- **A1, answered without RMFIT.** The counts can be recovered from the `.fit` files. The mismatch is real: GRB131014A T90 has 10 LAT events against 1.5 predicted, GRB231129C T90 11 against 0.10. The data/model ratios below are therefore ratios of counts, not only of model-dependent points. Text for the paper is drafted, not applied.
- **A2, not done across the sample (user).** A separate high-energy component is outside the aim of the paper, and the 100 keV pivot is kept. One check was made: SBPL+PL for GRB231129C T90 in RMFIT, C-stat 876.12. A blackbody still improves it by 120.34, so the power law does not replace it there.
- **A3, in progress.** Approximate simulation of GRB080916C TR1 from the `.fit` files. In 3,000 spectra, chance gains are about 1.5 times as frequent as $\chi^2(2)$; the largest is 20.3. The user runs 20,000 on another computer.
- **B2, waiting** for that run and for the user's decision on the caveat.

## Summary

The calculations hold up. What is exposed is the interpretation: the paper supports "a blackbody improves one-break fits, but identifying it depends on the continuum" better than it supports a measured photosphere.

| ID | Task | Needs | Priority |
|---|---|---|---|
| A1 | LAT counts against the selected models | Text only (answered) | Before submission |
| A2 | Continuum + power law, with and without a blackbody | None (one check made) | Not done, user |
| A3 | Calibrate the detection threshold by simulation | Run of the script | In progress |
| A4 | Refit GRB231129C T90 with $kT$ started near 90 keV | RMFIT | Strongly advised |
| A5 | Upper limits on $f_\mathrm{BB}$ for the non-detections | Method to be chosen | Advised |
| A6 | Fit quality and other systematics | RMFIT | Advised |
| B1 | $\Gamma$ and $r_\mathrm{ph}$ in the abstract | Text | Before submission |
| B2 | Threshold caveat | Text | Before submission |
| B3 | GRB131014A TR2 "outlier" | Text, existing results | Before submission |
| B4 | Effect of the continuum choice on $r_0$, $r_\mathrm{ph}$, $\Gamma$ | Small calculation | Before submission |
| B5 | Missing papers | Reading, text | Before submission |
| B6 | Interpretation of the thermal component | Text | Before submission |
| B7 | Smaller wording points | Text | Before submission |
| C1 | ApJ format and required sections | Formatting | Before submission |
| C2 | Data and code release | Repo work | Before submission |

**Suggested order:** settle section D, then A1 and A2, because they can change $f_\mathrm{BB}$, $\Gamma$ and $r_0$. B2 and B5 do not depend on them and can start now. Write B1, B3, B4 and B6 after A1 and A2, or accept that they may be rewritten.

## A. Analysis

### A1. LAT counts against the selected models
*Checked. Recorded and deferred (RF §3).*

- [ ] Compare observed and predicted LAT counts, and the LAT share of the C-stat, for GRB131014A and GRB231129C.
- [ ] Show count spectra with residuals for the blackbody episodes, or at least the two worst.
- [ ] State the outcome in the paper, which does not mention this now.

Data/model in the fitted LAT channels, from `LAT_analysis/lat_residual_check.py`:

| Burst | Episodes | Data/model |
|---|---|---|
| GRB131014A | all five | 4.2–12 |
| GRB231129C | TR2, EX1 | about 8 |
| GRB231129C | T90 | $1.9\times10^4$ |
| GRB231129C | EX0, TR1 | 53, $3.3\times10^3$ (TS below 10, little weight) |
| GRB080916C | all eight | 0.67–1.09 |
| GRB140206B | all eight | 0.33–1.6 |

These use deconvolved points, which depend on the model, so they are a warning and not a proof. The comparison with `gtlike` fluxes that was withdrawn on 2026-12-07 is a different one and is not reopened here.

### A2. Continuum + power law, with and without a blackbody
*Checked (`s4:35` says so). Recorded, closed without refit (RF §3).*

- [ ] Fit Band+PL and SBPL+PL for GRB131014A, GRB231129C and GRB140206B.
- [ ] Repeat the +PL+BB fits with the power-law pivot near the LAT energies: the amplitude error at the 100 keV pivot is the main reason they are UNSAFE.
- [ ] If a power law is needed, recompute $f_\mathrm{BB}$, $\Gamma$, $r_0$, $r_\mathrm{ph}$ and the opacity limits.

Why: `s4:34-35` and `s6:39-40` report improvements of 28.8 to 81.4 that cannot be assigned to the blackbody or the power law. It could also explain A1.

### A3. Calibrate the threshold
*Checked. Recorded, calibration declined on 2026-08-31 and 2026-12-11 (RF §4).*

- [ ] Simulate the no-blackbody best fit of GRB080916C TR1, refit with and without a blackbody, and find how often $\Delta C$ exceeds 28.9.
- [ ] If practical, the same for GRB080916C EX0 and GRB131014A EX1.

| Episode | $\Delta C$ | Margin over 28.74 |
|---|---|---|
| GRB080916C TR1 | 28.93 | 0.19 |
| GRB131014A EX1 | 30.35 | 1.61 |
| GRB080916C EX0 | 30.5 | 1.8 |

Direct confirmation of 5σ would need millions of simulations. A smaller set can only test whether $\chi^2(2)$ describes the distribution, and that limit should be stated.

### A4. GRB231129C temperature
*Recorded and open (RF §4). The 90 keV value is from web summaries.*

- [ ] Read Chen et al. 2024 first, then refit T90 Band+BB with $kT$ started near 90 keV.

They report about 90 keV, against 30 keV here. It may be a second minimum or a real difference in model or interval.

### A5. Upper limits on $f_\mathrm{BB}$
*Recorded and open (RF §4).*

- [ ] Choose a method and compute limits for the episodes without a detection.

A scratch estimate gives 0.02–0.17, which overlaps the detections; GRB080916C TR3 (0.098) is above every detected value of that burst. Without limits, B6 cannot say that the thermal component faded. The paper itself says such limits are needed (`s6:108`).

### A6. Fit quality and systematics
*Fit quality: recorded and deferred (RF §4). Background: no test found by the reviewer.*

- [ ] C-stat/dof reaches 4.16 (GRB140206B T90) and 2.46 (GRB080916C T90): explain it or show residuals.
- [ ] Test one bright and one long episode with a different background order and window.
- [ ] Test free detector normalisations in the same two episodes.
- [ ] State that all quoted errors are statistical only.

## B. Text

### B1. $\Gamma$ and $r_\mathrm{ph}$ in the abstract
*Checked. New as a combination.*

- [ ] Qualify or remove the sentence at `abs:9`, and match `s6:18` and `s7:28`.

They rest on GRB080916C, whose only independent detection is TR1 (T90 and EX0 contain it). TR1 passes by 0.19, a synchrotron 2SBPL is acceptable there, and a blackbody added to the free 2SBPL gains only 7.4.

### B2. Threshold caveat
*Checked. Reopens the 2026-12-11 decision to keep it commented out.*

- [ ] Say at `s4:28` that $\chi^2(\Delta k)$ is nominal here, citing Protassov et al. 2002: the blackbody amplitude is on a boundary and $kT$ is undefined under the null.
- [ ] Add the existing scan: the 13 detections are the same for thresholds from 25 to 28.9; at 40, eight remain, none of them in GRB080916C (GRB131014A EX1 and GRB140206B TR1 are also lost).

### B3. GRB131014A TR2 "outlier"
*Checked. New for this claim.*

- [ ] Rewrite `s5:534` ("the only pronounced intra-burst variation", 70%) and check `s5:526`, which uses the same value.

The sentence compares TR2 under SBPL+BB with the others under Band+BB:

| Model throughout | TR2 | T90, EX0, TR1 | EX1 | TR2 excess |
|---|---|---|---|---|
| Band+BB | 0.116 | 0.072–0.078 | 0.072 | 50–60% |
| SBPL+BB | 0.127 | 0.092–0.098 | not usable ($kT=9.7$ keV) | 30–40% |

- [ ] Say that Band+BB fits TR2 better than the selected SBPL+BB by 26 units (678.5 against 704.6), and why the two-stage rule still selects SBPL+BB.

### B4. Continuum choice and $r_0$, $r_\mathrm{ph}$, $\Gamma$
*$r_0$ factor for T90 checked by scaling; the other values are the reviewer's. Only scaling estimates recorded (`HANDOFF.md` §17).*

- [ ] Compute these properly for GRB231129C with Band+BB and add a sentence or small table to section 5.6.

Reviewer's best-fit values at $z=2$, SBPL+BB → Band+BB:

| Episode | $r_0$ [$10^8$ cm] | $r_\mathrm{ph}$ [$10^{12}$ cm] | $\Gamma$ |
|---|---|---|---|
| T90 | 6.4 → 2.4 | 3.5 → 2.9 | 385 → 415 |
| TR1 | 9.0 → 5.4 | not given | not given |

Section 5 makes this check for $f_\mathrm{BB}$ only (`s5:523-526`).

### B5. Missing papers
Read each PDF before citing; so far only abstracts or web summaries were read.

- [ ] **Guiriec et al. 2015, ApJ 814, 10** (GRB131014A; recorded): thermal-like component, estimated redshift about 1.55. The `Guiriec2015` in `ref.bib` is a different paper (ApJ 807, 148), so it needs its own key.
- [ ] **Chen et al. 2024, ApJ 972, 132** (GRB231129C; recorded): see A4.
- [ ] **Vereshchagin, Li & Bégué 2022, MNRAS, arXiv:2201.05062** (GRB080916C; new): finds a photospheric component and argues that magnetic dominance is not required. Bears directly on `s6:105`.
- [ ] **Ravasio et al. 2019, A&A 625, A60** (new): low-energy break in 8 of 10 bright long GBM bursts. Supports the 2SBPL test.
- [ ] **Burgess et al. 2020** (new): `s1:37` says synchrotron was "competitive with phenomenological fits augmented by a blackbody". The abstract mentions no blackbody comparison; confirm in the paper or reword.
- [ ] *Reviewer, search summaries only:* an inverse-Compton study of GRB131014A (doi 10.3847/1538-4357/ae073a) and a synchrotron fit of GRB080916C (arXiv:2501.10507).

### B6. Interpretation
- [ ] **Fading photosphere** (`s6:17`, `s7:10`; recorded): both say the non-detections are "compatible with a photosphere becoming optically thin". `s6:17` already adds that a weaker component is not excluded. Drop the reading or tie it to A5.
- [ ] **Dissipation against Pe'er (2007)** (`s6:92` and section 5.6; new): the text explains the weak blackbody by sub-photospheric dissipation, while the method assumes an unmodified thermal component. State the tension.
- [ ] **`s7:53`** (new): "depends critically on the dissipation efficiency" is not measured here. Soften or remove.

### B7. Smaller points
- [ ] "Three of the five episodes" (`abs:7`): define the comparison. Against the selected model it is four, since 2SBPL and SBPL+BB tie in GRB131014A TR2 (704.29 and 704.63). *Checked.*
- [ ] `s4:113` compares GRB080916C TR1 with SBPL+BB, but the selected model is Band+BB. *Checked.*
- [ ] `s5:81` says GRB131014A shows no distinct shoulder and `s4:157` says the blackbody appears as a shallow shoulder. Reconcile. *Checked.*
- [ ] "Persistent across all five" (`s6:10`): only two of the five intervals are independent. *Checked.*
- [ ] Give the sample selection a numerical criterion. *Reviewer, recorded.*
- [ ] Hard indices and Amati for time slices: still open in RF §4.

## C. Submission

### C1. ApJ format
*Checked in `main.tex`.*

- [ ] Move from `article` and the `aa` bibliography style to AASTeX.
- [ ] Restore the affiliations (commented out, `main.tex:20-27`).
- [ ] Add keywords, facilities, software, data availability and acknowledgements.
- [ ] Turn off `draft` in `graphicx`, then check every figure.
- [ ] Shorten: the reviewer counted 43 pages and suggested the GCN detail in section 2, the Amati section and the seed table.
- [ ] Clean up: `\newcommand` in the text (`s4:145`), label `subsec:grb131024a` for GRB131014A (`s2:14`), label `acro:GRB` defined twice.

### C2. Data and code release
*Reviewer, except where noted.*

- [ ] Decide what is released. The TTE/PHA data, responses and backgrounds are not in the repo, so the fits cannot be repeated from it.
- [ ] Track the `cstat_run_*.log` files that feed the appendix tables; `*.log` is git-ignored (`.gitignore:59`, checked).
- [ ] Document the RMFIT edit needed for the 2SBPL.
- [ ] Add a few tests for the main formulas; there are none.

## D. Decisions to discuss

1. **Main message.** Is the paper about photospheric emission, or about how the continuum decides whether a blackbody is found? Recommended: the second, with $\Gamma$ and $r_\mathrm{ph}$ as conditional results. The title and abstract follow from this.
2. **LAT mismatch (A1, A2).** Reopen the 2026-12-07 decision? Recommended: yes.
3. **Threshold (A3, B2).** Restore the caveat? Recommended: yes, even if no simulations are run.
4. **$\Gamma$ in the abstract (B1).** Qualify or remove? Recommended: remove, unless A3 supports TR1.
5. **Two-stage selection.** Keep it? Recommended: yes, and disclose its effect (B3, B4).
6. **Amati section.** Keep, shorten or cut?
7. **Who runs the RMFIT fits, and in what order?**

## E. Sound, keep as is

- Independent recomputation agrees within 2% for $f_\mathrm{BB}$, $\Gamma$, $r_0$, $r_\mathrm{ph}$ and $E_\mathrm{iso}$ (selected episodes), and exactly for all ten GRB080916C opacity limits. *Reviewer.*
- `results.json` matches the `.fit` files, and registered tables and figures are identical in both repos. *Reviewer.*
- Standard synchrotron slopes fail in GRB131014A and GRB231129C.
- GRB131014A TR2 is the strongest blackbody case: a gain of 73.3 on top of two breaks.
- The last sentence of the abstract, on dependence on the continuum.

## F. Not reviewed

Norris pulse fits and $t_\mathrm{v}$; LAT `gtlike` preparation; the 2SBPL fitting code; the assumed-redshift limit sweeps; most figures; the rendered PDF; whether a full rerun reproduces every CSV.
