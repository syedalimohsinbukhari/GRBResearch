# Work to do before submission

Written 2026-12-27 by Claude, from two read-only reviews made that day (one of the manuscript, one of the code), for discussion between the user and the co-author.
**Updated later the same day** with the results for A1 to A3. **State on 2026-12-28:** `REWRITE.md` sections I to Q are applied to the paper (N1 and N3 are withdrawn); the PDF checks V-056 to V-063 are confirmed (user). Items that reopen an earlier decision say so. File shorthand: `s4:28` is `tex_files/section-4-*.tex` line 28; `abs` is `abstract_short.tex`. Line numbers are of 2026-12-27.

**Tags.** *Checked*: Claude confirmed it against the files after the review. *Reviewer*: reported by a review agent, not re-checked. *Recorded*: already in `REVIEW_FINDINGS.md` (RF) or another note. *New*: not found in the notes.

## Summary

The calculations hold up. What is exposed is the interpretation: the paper supports "a blackbody improves one-break fits, but identifying it depends on the continuum" better than it supports a measured photosphere.

| ID | Task | Needs | Priority |
|---|---|---|---|
| A1 | LAT counts against the selected models | Nothing further | Applied (V-057) |
| A2 | Continuum + power law, with and without a blackbody | Nothing further | Closed (user), one check made |
| A3 | Calibrate the detection threshold by simulation | Nothing further | Done for TR1 |
| A4 | Second, hotter blackbody solution in GRB231129C and GRB131014A | Nothing further | Applied to the paper, 2026-12-28 |
| A5 | Upper limits on $f_\mathrm{BB}$ for the non-detections | Nothing, unless a referee asks | Not for this paper (user), method prepared |
| A6 | Fit quality and other systematics | Nothing, unless a referee asks | Not for this paper (user), fit quality explained for GRB080916C; RMFIT check done, TR1 just below the threshold with a wider background |
| B1 | $\Gamma$ and $r_\mathrm{ph}$ in the abstract | Nothing further | Applied (V-059) |
| B2 | Threshold caveat | Nothing further | Applied (V-058) |
| B3 | GRB131014A TR2 "outlier" | Nothing further | Applied (V-057) |
| B4 | Effect of the continuum choice on $r_0$, $r_\mathrm{ph}$, $\Gamma$ | Nothing, unless a referee asks | Held (user), answer prepared |
| B5 | Missing papers | - | Applied (V-056, V-057) |
| B6 | Interpretation of the thermal component | Nothing further | Applied (V-060) |
| B7 | Smaller wording points | `REWRITE.md` N6: agreement of the colleague (and credit) and of the co-author | Applied (V-060, V-061) |
| C1 | ApJ format and required sections | Formatting | Before submission |
| C2 | Data and code release | Repo work | Before submission |
| D1 | Independent audit (2026-12-28): F-01 to F-11 and K1 to K13 | Decision on K13 (release, see C2); PDF checks V-065 to V-072; the open points below | Answered, 2026-12-29 (V-064 confirmed) |

**Suggested order:** get the two agreements for `REWRITE.md` N6. C1 comes last.

**Audit:** answers in `audit_scratch/AUDIT_ANSWERED.md`, outside both repos. The Monte Carlo sampling, the formulas of sections 5.4 and 5.6, the numbers in the text (corrected, V-066), the captions (corrected, V-067), the citations (corrected, V-068), the detector angles of section 3 (two corrected, V-069) and the full rebuild on the lab machine are checked. Missing papers (7.4) are searched and four added (V-072). Still open: the detector choices (by a specialist). The 28.74 criterion is confirmed in Siddique et al. (2022).

## A. Analysis

### A1. LAT counts against the selected models (answered)
*Checked, without RMFIT: the counts can be recovered from the `.fit` files (`LAT_analysis/fit_file_counts.md`).*

- [x] Compare observed and predicted LAT counts, and the LAT share of the C-stat.
- [x] State the outcome in the paper: `REWRITE.md` section I (applied 2026-12-28).
- [ ] Optional: show count spectra with residuals for the two worst episodes.

| Episode | LAT events | Selected model predicts | With an extra power law |
|---|---|---|---|
| GRB131014A T90 | 10 | 1.5 | 9.9 |
| GRB131014A TR1 | 7 | 1.0 | 7.3 |
| GRB131014A TR2 | 3 | 0.7 | 3.0 |
| GRB231129C T90 | 11 | 1.5 | 11.0 |
| GRB231129C TR2 | 8 | 0.8 | 8.1 |
| GRB231129C TR1 | 3 | 0.4 | not fitted |

Predictions include background. The selected-model column was updated on 2026-12-28 for the hot fits (`LAT_analysis/lat_counts_check.py`); the power-law column still uses the stored cool +PL+BB fits. The mismatch is real in these two bursts; GRB080916C and GRB140206B show no comparable shortfall. With the earlier cool fit of GRB231129C T90, the blackbody improves the GBM part by 122 and costs 64 in the LAT part; adding a power law repairs the LAT part and leaves GBM and $kT$ unchanged.

### A2. Continuum + power law, with and without a blackbody (closed)
*User, 2026-12-27: not done across the sample. A separate high-energy component is outside the aim of the paper, and the 100 keV pivot is kept for every component.*

- [x] One check on the worst case: SBPL+PL for GRB231129C T90, fitted by the user in RMFIT (`LAT_analysis/rmfit_checks/`). C-stat 876.12 against 755.77 with a blackbody, so the power law does not replace the blackbody there (gain 120.34).

Not tested in the other intervals; the draft in `REWRITE.md` section I says so.

### A3. Calibrate the threshold (done for GRB080916C TR1)
*Approximate: simulated and fitted with a response reconstructed from the `.fit` files. Run by the user.*

- [x] 100,000 spectra from the best Band fit, without a blackbody (2026-12-28; first 20,000 on 2026-12-27). None reaches 28.74; the largest gain is 24.9.

Chance gains are 1.3 to 1.6 times as frequent as $\chi^2(2)$ up to $\Delta C\approx16$ and about twice as frequent at 20 (10 spectra). Extrapolated, TR1 is at about 4.6 to $5.0\sigma$. Zero of 100,000 alone gives better than about $4.2\sigma$, so the paper should say "nominal $5\sigma$". GRB080916C EX0 and GRB131014A EX1 were not simulated; both have larger margins (1.8 and 1.6, against 0.19 for TR1).

### A4. A second blackbody solution in GRB231129C and GRB131014A (adopted, rerun and applied to the paper; PDF check open)
*All fits and numbers: `codes-for-paper/hot_blackbody/hot_blackbody.md`.*

RMFIT fits by the user, 2026-12-27, from starting values found with `LAT_analysis/hot_blackbody_search.py`.

- [x] **The selected temperature changes in five episodes, the selected model in none.** GRB231129C: T90 29.9 → 79.8 keV, EX0 31.2 → 106.9, TR1 31.0 → 92.1. GRB131014A: TR2 27.2 → 104.5, EX1 28.0 → 91.7.
- [x] GRB131014A T90, EX0 and TR1 keep the stored fit (hot fit worse by 11.3, 3.3 and 4.5; $\alpha\geq0$ in EX0 and TR1).
- [x] GRB231129C TR2 and EX1 stay without a blackbody (gains 27.14 and 21.16 over SBPL, threshold 28.74).
- GRB080916C and GRB140206B: no better hot solution in the approximation; not checked in RMFIT.
- **Index rule (user):** BASE fits with $\alpha>0$ are kept; BASE+BB fits with $\alpha\geq0$ are reported as ambiguous and are never BEST.
- **Open point:** the selected $kT$ of GRB131014A rises from 44 keV (TR1) to 105 keV (TR2) because the solution changes. It must not be described as heating.
- [x] **Joint T90 of GRB131014A: refitted in RMFIT (2026-12-28), all 14 fits checked, the 11 stored files replaced, `results.json` regenerated, pipeline rerun (`2888f27`), and the paper updated (2026-12-28).** NaI 11 started at 0.896 s in all 11 stored fits and in the 3 hot ones; the other detectors started at 0.960 s. NaI 11 therefore had one 64 ms bin (295 counts, 0.5%) too many. All other episodes of the four bursts, and the GBM-only T90, are consistent. It affects every T90 number of this burst in the paper. Details: `codes-for-paper/hot_blackbody/REPLACEMENT_PLAN.md`.
- [x] Hot +PL+BB checked approximately for both bursts: none can change a selected model (`codes-for-paper/hot_blackbody/APPROX_PLBB.md`).
- [x] RMFIT, GBM only: all 15 hot BASE+BB fits of GRB131014A (2026-12-28). The same solution is preferred as in the joint fits in all five episodes (`codes-for-paper/hot_blackbody/SUMMARY.md`). Section 6 needs new numbers if the hot fits are adopted: `REWRITE.md` P4.
- [x] **Decided yes (user, 2026-12-28).** User and co-author: adopt the hot fits (13 files, 5 of them selected models)? Justification and draft text: `REWRITE.md` section P.
- [x] **Decided yes (user, 2026-12-28); state the dependence in the paper.** User and co-author: keep the two-stage selection for GRB131014A T90, EX0 and TR1? Hot SBPL+BB is 3.8, 8.4 and 7.0 lower there than the selected Band+BB (`codes-for-paper/hot_blackbody/SUMMARY.md`).
- [x] Hot fits swapped in, `results.json` regenerated, index rule coded, pipeline rerun and compared (`2888f27`), affected passages listed (`codes-for-paper/hot_blackbody/PAPER_CHANGES.md`), 2026-12-28.
- [x] Hot 2SBPL+BB fitted (user). The index rule also applies to 2SBPL+BB (user), and no episode passes all criteria for a blackbody on top of two breaks (`codes-for-paper/two_sbpl/two_sbpl.md`).
- [x] The solution that is not selected stays in the paper as a secondary minimum only (user): a few sentences in section 4 and an appendix table (`two_solutions.py`; `REWRITE.md` P2, P3).
- [x] `REWRITE.md` P1 to P4 agreed by the user and the co-author (2026-12-28).
- [x] Drafted the remaining passages of `PAPER_CHANGES.md` (`REWRITE.md` Q) and revised I, L, O4 and N4 to match; N1 and N3 are withdrawn (2026-12-28).
- [x] `REWRITE.md` Q, I, L, O4 and N4 agreed (user and co-author) and applied with P and N2; tables and figures synced (2026-12-28).
- [x] User: check the PDF (V-057), confirmed 2026-12-28.

### A5. Upper limits on $f_\mathrm{BB}$
*Recorded and open (RF §4).*

**Not for this paper (user, 2026-12-28); kept for a referee reply.** The paper no longer explains the non-detections by a fading photosphere (`REWRITE.md` M) and says that this cannot be decided without upper limits (`s6:17-18`, `s6:127`, `s7:10`). No result depends on them.

- [x] Method proposed by Claude, not run: for each of the 13 episodes without a detection, selected continuum plus a blackbody of amplitude at least 0, with $kT$ fixed at the TR1 value of the burst (and down to half of it as a check). Raise the amplitude, refitting the continuum, until the C-stat is 2.71 above its minimum (95%, one-sided). Give the limit as $f_\mathrm{BB}$ and as blackbody flux: only the flux shows whether the thermal emission weakened.
- Before use: the approximate responses are uncertain by 1 to 2 units in C-stat differences, so repeat the blind test in every episode and confirm at least one limit per burst in RMFIT. GRB140206B TR5 (counts poorly determined) and TR6 (no fit with a blackbody) may not work.

A scratch estimate gives 0.02–0.17, which overlaps the detections; GRB080916C TR3 (0.098) is above every detected value of that burst. Without limits, B6 cannot say that the thermal component faded. The paper itself says such limits are needed (`s6:108`).

### A6. Fit quality and systematics
*Fit quality: recorded and deferred (RF §4). Background: no test found by the reviewer.*

**Not for this paper (user, 2026-12-28); kept for a referee reply.** Checked for GRB080916C T90 (`codes-for-paper/background_check/background_check.md`): the high C-stat/dof comes from the background, which has only 18 s before the burst. With longer CSPEC intervals it falls from 2.55 to 1.21 (GBM only), and the blackbody stays at 44 to 46 keV.

- **RMFIT check with a wider TTE background (user, 2026-12-28; not in the paper, kept for a referee):** T90 stays above 28.74 (38.3 to 32.4). **TR1 falls just below it (28.93 to 28.14)** and would select Band; $kT$ is unchanged. Table and a draft sentence for section 4.2: last section of `background_check.md`. Not run: the longer CSPEC background in RMFIT, and the other intervals.
- [ ] C-stat/dof reaches 4.16 (GRB140206B T90) and 2.46 (GRB080916C T90): explain it or show residuals.
- [ ] Test one bright and one long episode with a different background order and window.
- [ ] Test free detector normalisations in the same two episodes.
- [x] State that all quoted errors are statistical only (section 4, first paragraph, 2026-12-28).

## B. Text

### B1. $\Gamma$ and $r_\mathrm{ph}$ in the abstract
*Checked. New as a combination.*

- [x] Decided by the user, 2026-12-27: keep $\Gamma$ with a qualification, drop $r_\mathrm{ph}$ from the abstract. Drafted in `REWRITE.md` section K.
- [x] Applied K1 (`abs:9`) and K2 (after `s6:18`), agreed by the co-author (2026-12-28). Section 7 needs no change.

They rest on GRB080916C, whose only independent detection is TR1 (T90 and EX0 contain it). The simulation (A3) supports the detection against a Band continuum. What remains is the second break: a synchrotron 2SBPL is acceptable in TR1, and a blackbody added to the free 2SBPL gains only 7.4.

### B2. Threshold caveat
*Checked. Reopens the 2026-12-11 decision to keep it commented out.*

- [x] Applied (`REWRITE.md` section J, 2026-12-28), with the result of 100,000 simulated spectra; the old commented-out caveat is deleted. Say at `s4:28` that $\chi^2(\Delta k)$ is nominal here, citing Protassov et al. 2002: the blackbody amplitude is on a boundary and $kT$ is undefined under the null.
- [ ] Optional, not in the draft: add the existing scan: the 13 detections are the same for thresholds from 25 to 28.9; at 40, eight remain, none of them in GRB080916C (GRB131014A EX1 and GRB140206B TR1 are also lost).

### B3. GRB131014A TR2 "outlier"
*Checked. New for this claim.*

- [x] Applied (`REWRITE.md` section L, 2026-12-28). The table below has the cool fits. Rewrite `s5:534` ("the only pronounced intra-burst variation", 70%) and check `s5:526`, which uses the same value.

The sentence compares TR2 under SBPL+BB with the others under Band+BB:

| Model throughout | TR2 | T90, EX0, TR1 | EX1 | TR2 excess |
|---|---|---|---|---|
| Band+BB | 0.116 | 0.072–0.078 | 0.072 | 50–60% |
| SBPL+BB | 0.127 | 0.092–0.098 | not usable ($kT=9.7$ keV) | 30–40% |

- [x] Held for the referee, not in the draft (user): the comparison with the same continuum, and that Band+BB fits TR2 better than the selected SBPL+BB by 26 units (678.5 against 704.6), and why the two-stage rule still selects SBPL+BB.

### B4. Continuum choice and $r_0$, $r_\mathrm{ph}$, $\Gamma$ (held for the referee)
*User, 2026-12-27: not in the paper. These quantities are derived from the selected models only; Band+BB is not selected under our criteria.*

- [x] Calculated for GRB231129C, and the answer is prepared in `codes-for-paper/bb_fraction/reference_continuum/LESSONS_AND_REVIEWER_PREP.md` section 3.
- [ ] Only if a referee asks: repeat it with a saved script and CSV.

### B5. Missing papers
*Read from the PDFs on 2026-12-27 for the relevant passages (`Literature Review/B5_2026-12-27/`). Applied to sections 1 and 6 and `ref.bib` the same day (`REWRITE.md` section O, V-056), except O4 (GRB231129C). Line numbers elsewhere in this file are from before the edit; the shifts are given in section O.*

- [x] **Burgess et al. 2020:** `s1:37` is wrong. They fitted 19 single-pulse bursts, no blackbody, and made no model comparison. Reworded (O1).
- [x] **Ravasio et al. 2019, A&A 625, A60:** break in 8 of the 10 brightest long bursts and none of 10 short ones; none of our four is in that sample. It should also replace Ravasio et al. 2018 at `s1:35`, which covers a single burst (O1).
- [x] **Vereshchagin, Li & Bégué 2022, MNRAS 512, 4846** (GRB080916C): blackbody of 41 keV in 0 to 7 s only, as in our EX0 and TR1. $\Gamma=1080$ against our 850 to 860, probably because they used $Y\approx2$ (inferred). They argue against magnetic dominance (O2, O3).
- [x] **Chen et al. 2024, ApJ 972, 132** (GRB231129C): $kT\approx90$ keV with the Band peak at 137 keV. Our fit has nearly the same two peaks with the roles exchanged, which is a second minimum of the fit (confirmed in A4; O4).
- [x] **O4 rewritten and applied (2026-12-28).** A4 confirms the second minimum, and the lower C-stat agrees broadly with Chen et al. ($kT=79.8\pm2.8$ keV in T90 with SBPL+BB).
- [x] **Guiriec et al. 2015, ApJ 814, 10** (GRB131014A): thermal component with about half of the energy, but with a broader shape than a blackbody and a fixed non-thermal index. New key `Guiriec2015b` (O5).
- [x] **Bordoloi & Iyyani 2025, ApJ 994, 10** (GRB131014A, doi 10.3847/1538-4357/ae073a): two Band functions and a blackbody of 11 to 15 keV, close to our 12 keV in TR2 with two breaks (O5).
- [x] **Macera et al. 2025, arXiv:2501.10507:** synchrotron fits of GRB080916C and also GRB140206B, with no blackbody test reported (O6). Published as A&A 700, A88 (2025), doi 10.1051/0004-6361/202553801; `ref.bib` updated 2026-12-28.
- [x] Applied O1, O2, O3, O5 and O6 (user, 2026-12-27).
- [x] Applied O4 and the `Chen2024` entry (2026-12-28).

### B6. Interpretation
- [x] Applied (M1). **Fading photosphere** (`s6:17`, `s7:10`; recorded): both say the non-detections are "compatible with a photosphere becoming optically thin". `s6:17` already adds that a weaker component is not excluded. Drop the reading or tie it to A5.
- [x] Applied (M2). **Dissipation against Pe'er (2007)** (`s6:92` and section 5.6; new): the text explains the weak blackbody by sub-photospheric dissipation, while the method assumes an unmodified thermal component. State the tension.
- [x] Applied (M3). **`s7:53`** (new): "depends critically on the dissipation efficiency" is not measured here. Soften or remove.

### B7. Smaller points
- [x] Drafted (N1). "Three of the five episodes" (`abs:7`): define the comparison. Against the selected model it is four, since 2SBPL and SBPL+BB tie in GRB131014A TR2 (704.29 and 704.63). *Checked.*
- [x] Drafted (N2). `s4:113` compares GRB080916C TR1 with SBPL+BB, but the selected model is Band+BB. *Checked.*
- [x] Drafted (N3). `s5:81` says GRB131014A shows no distinct shoulder and `s4:157` says the blackbody appears as a shallow shoulder. Reconcile. *Checked.*
- [x] Drafted (N4). "Persistent across all five" (`s6:10`): only two of the five intervals are independent. *Checked.*
- [x] Applied (N5). `s6:79` cites Rees & Mészáros (2005) for magnetic suppression of the photosphere; that paper does not support it. Zhang & Pe'er (2009) and Gao & Zhang (2015) do. *Checked.*
- [x] Applied (N6, 2026-12-28): 2FLGC, TS of at least 20 in the GBM window, then selected for a blackbody (user).
- [ ] User: ask the colleague who did the blackbody survey for agreement to use it, and how to credit her (N6). It is cited as unpublished; the thesis is not cited.
- [ ] Co-author: agree on the stated reason for leaving out GRB110721A and GRB190114C, which both have blackbody detections by our criteria. "Contamination" and "too bright" are not supported by what was found (`REWRITE.md` N6). GRB231129C was added as a bright, LAT-detected burst (user). Sample selection: *Reviewer, recorded.*
- [ ] Co-author: agree on the new text on the other bursts of the survey (N6, applied in its short form). The user does not remember why GRB140206B was chosen over GRB150902A, GRB160821A and GRB180720B, so the paper says that there was no quantitative criterion.
- [ ] Hard indices and Amati for time slices: still open in RF §4.

## C. Submission

### C1. ApJ format
*Checked in `main.tex`.*

Checked on 2026-12-28 against the AAS author pages, and with a trial build of a temporary copy in AASTeX v7.0.1.

**Required by the journal**
- [ ] **AI-use disclosure.** *Draft in `tex_files/end_matter.tex`, for the authors to edit.* A statement is required at submission: which tool, and what it was used for (`journals.aas.org/author-llm-guidelines`, posted 2026-09-09). Claude drafted text, wrote code and looked up references here, so it applies. The authors must have read all text and checked the references. The wording is the authors' decision.
- [ ] One `\author`, `\affiliation` and `\email` per author. *Applied for three authors;* still needed: e-mail of the first author (placeholder now), who is corresponding author (S. A. M. Bukhari for now). ORCIDs added for all three.
- [x] Line numbers (class option `linenumbers`). Abstract below 250 words: it has about 200.
- [ ] All files in one folder: the upload system cannot read subfolders, so `tex_files/`, `images/` and `appendices/` must be flattened in an export copy.
- [ ] Cite the archive data used, following the archive's own wording.

**Expected, not strictly required**
- [x] AASTeX v7 with `aasjournalv7.bst` ("strongly encouraged").
- [ ] *Draft in `end_matter.tex`; funding and people are missing.* Acknowledgements, `\facilities{Fermi(GBM), Fermi(LAT)}` and `\software{...}` with citations. Keywords are not written in the paper: 1 to 12 UAT concepts are chosen at submission. A data availability section was not found as a requirement.

**What the trial build showed**
- [x] `cleveref` loses the type of section labels in AASTeX, so every `\cref` to a section fails (18 errors, from three captions that cite two sections). Write `Section~\ref{...}` instead. Equations, figures and tables work.
- [x] Remove from the preamble: `txfonts`, `aastex_hack`, `lineno`, and the `natbib` and `hyperref` options; `\onecolumn` becomes `\onecolumngrid`. The layout is confirmed (V-063).

**Other**
- [x] Turn off `draft`, then check every figure (V-063, confirmed by the user 2026-12-28).
- [ ] Shorten: the reviewer counted 43 pages and suggested the GCN detail in section 2, the Amati section and the seed table. The charge depends on length (350 words, one figure or one table = 1 quantum). The paper has about 17,100 words, 16 figures and 20 tables, so about 85. Rates: 31 to 50 quanta $3,162, 51 to 100 $5,581 (2026). Support can be requested from the AAS Publication Support Fund at submission.
- [x] Clean up: `\newcommand` in the text (`s4:149`; AAS wants it in the preamble), label `subsec:grb131024a` for GRB131014A (`s2:14`), label `acro:GRB` defined twice.

**arXiv copy** (user, 2026-12-28; AAS and arXiv pages checked that day)
- [ ] Decide when to post. AAS allows preprints; no current rule on the timing was found. Suggested by Claude: after acceptance, or at least after the first referee report, because every arXiv version stays public and TR1 of GRB080916C depends on the background (A6, RMFIT check done 2026-12-28). For anonymous review, do not post before the review.
- [ ] Licence: CC-BY or the arXiv non-exclusive licence only (AAS rule).
- [ ] Make the copy from the same source as the ApJ one: without `linenumbers`, without comments and TODO notes (the source is public), with `aastex701.cls` and the `.bbl` file, and with the AI disclosure kept.
- [ ] Check the "Figure" and "Table" references in arXiv's preview: arXiv warns that `cleveref` can print wrong names with its default TeX Live 2025. TeX Live 2023 can be selected instead.
- [ ] Submitter: an author who has already posted in astro-ph.HE, if there is one; a first-time submitter may need endorsement.

### C2. Data and code release
*Reviewer, except where noted.*

- [ ] Decide what is released. The TTE/PHA data, responses and backgrounds are not in the repo, so the fits cannot be repeated from it.
- [ ] Track the `cstat_run_*.log` files that feed the appendix tables; `*.log` is git-ignored (`.gitignore:59`, checked).
- [ ] Document the RMFIT edit needed for the 2SBPL.
- [ ] Add a few tests for the main formulas; there are none.

## D. Decisions to discuss

1. **Main message.** Is the paper about photospheric emission, or about how the continuum decides whether a blackbody is found? Recommended: the second, with $\Gamma$ and $r_\mathrm{ph}$ as conditional results. The title and abstract follow from this.
2. **LAT mismatch (A1, A2).** *Settled by the user:* no comparison across the sample. The text of `REWRITE.md` section I is applied (2026-12-28).
3. **Threshold (A3, B2).** *Settled (user and co-author, 2026-12-28):* restored, with the simulation result.
4. **$\Gamma$ in the abstract (B1).** *Settled by the user:* qualify it, and drop $r_\mathrm{ph}$ from the abstract. Agreed by the co-author and applied (2026-12-28).
5. **Two-stage selection.** Keep it? Recommended: yes, and disclose its effect (B3). The effect on $\Gamma$, $r_0$ and $r_\mathrm{ph}$ is held for the referee (B4, user).
6. **Amati section.** Keep, shorten or cut?
7. **Hot blackbody solutions (A4).** *Settled: adopted and applied.* **RMFIT work (A6).** *Done for T90 and TR1 of GRB080916C (2026-12-28); the result is kept for a referee.*

## E. Sound, keep as is

- Independent recomputation agrees within 2% for $f_\mathrm{BB}$, $\Gamma$, $r_0$, $r_\mathrm{ph}$ and $E_\mathrm{iso}$ (selected episodes), and exactly for all ten GRB080916C opacity limits. *Reviewer.*
- `results.json` matches the `.fit` files, and registered tables and figures are identical in both repos. *Reviewer.*
- Standard synchrotron slopes fail in GRB131014A and GRB231129C.
- The blackbody models beat two breaks alone in GRB131014A TR2 (by 39.4) and GRB231129C TR1 (by 48.7), with equal numbers of parameters. (Replaces "TR2 is the strongest case: a gain of 73.3 on top of two breaks"; the new fit has 82.6 but does not pass our criteria.)
- The last sentence of the abstract, on dependence on the continuum.

## F. Not reviewed

Norris pulse fits and $t_\mathrm{v}$; LAT `gtlike` preparation; the 2SBPL fitting code; the assumed-redshift limit sweeps; most figures; the rendered PDF; whether a full rerun reproduces every CSV.
