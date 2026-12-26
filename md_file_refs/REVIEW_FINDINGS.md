# Review findings (2026-11-27)

Consolidated working list from three read-only reviews of the manuscript, run on `GRBResearchPaper` `9f32dd3` (with the uncommitted `main.tex` build toggle).
The reviews themselves changed nothing.

**Progress, updated 2026-11-29:** `[x]` means the change is in the working tree (nothing committed) and was checked against the sources.
The rendered-PDF check of these changes is still pending in `VERIFY.md`.
`[ ]` means not done.
Sections 1 and 2 are done; some items of sections 5 and 7 are also done.
*2026-12-11:* the reference-continuum and threshold items of section 4 were worked as an experiment (`codes-for-paper/bb_fraction/reference_continuum/`); the paper keeps its two-stage selection and gains only the restored kT sentence (10 keV) and a corrected commented-out sentence; the GRB140206B TR4 partner row is dropped from the appendix table (`VERIFY.md` V-038, V-039 pending). Work-repo and paper-repo changes of that day are in the working tree unless `HANDOFF.md` §17 says committed.
*2026-12-07:* section 3 is closed by user decision (the `gtlike` comparison is withdrawn, no refit); the joint-fit LAT-residual check is logged there as deferred.
Line numbers below are from before the edits.

| Full report | Content |
|---|---|
| `REVIEW_REFEREE.md` | Strengths, 9 major and 25 minor points, referee questions, suggested LaTeX |
| `REVIEW_CONSISTENCY.md` | Equations, numbers, tables and figures against code and data, with coverage list |
| `REVIEW_SPELLING.md` | Spelling (A, 37 items), consistency (B), grammar (C, 47 items) |

**Status tags**
- **[C]** checked a second time by the coordinating session, against source, data or the cited paper.
- **[A]** reported by one or more review agents, not re-checked.
- **[S]** suspected or inferred by an agent.

**Paths:** `s1`–`s7` are `GRBResearchPaper/tex_files/section-N-*.tex`, `abs` is `tex_files/abstract.tex`, `CFP` is `GRBResearchWork/codes-for-paper`.
Line numbers refer to the sources at the time of review.
Section numbers in the PDF differ because the abstract is numbered.

## Verdict (referee agent)

Major revision with new spectral fits; not publishable in the present form.
A journal might return it as reject and resubmit.
The scientific question and what is new are not stated.
The question sentences and the "not a complete sample" caveat are commented out at `s1:59,64-65`.

Strengths: full fit tables with C-stat/DOF, consistent Monte Carlo errors and seeds, clearly labelled assumed redshifts, honestly stated limitations, opacity limits solved with the fitted continuum, and the rest-frame $f_\mathrm{BB}$ control.

## 1. Factual and numerical errors (text fixes)

- [x] **[C]** The redshift of GRB080916C is **photometric**, $z = 4.35 \pm 0.15$ ([Greiner et al. 2009](https://arxiv.org/abs/0902.0761), abstract checked by web search).
  Called spectroscopic at `s2:11`, `abs:11`, `s5:12,196,478`, and in generated captions and CSV `z_source` values.
  **Done:** Wording fixed in the abstract, sections 2 and 5–7, the generated captions and the CSV labels (also at `s5:479,819` and `s6:12`, which this list missed). The uncertainty is the separate item below.
- [x] Redshift uncertainty $(\pm0.15)$ is not propagated; `s5` now says so, and (2026-12-10, user chose to quote the size) gives the size.
  Estimate from scaling relations at best-fit values (not a pipeline output): $E_\mathrm{iso}$ about 5%, thermal $\Gamma$ and Limit A about 2.4%, $r_0$ 1.5%, $r_\mathrm{ph}$ and rest-frame $f_\mathrm{BB}$ about 1%.
  **Done 2026-12-10:** `codes-for-paper/redshift_uncertainty/redshift_uncertainty_080916c.py` evaluates each quantity at the best-fit parameters for $z=4.20$ and $4.50$ with the pipeline's own functions (no Monte Carlo). Shifts: $E_\mathrm{iso}$ 4.2-4.8%, thermal $\Gamma$ 2.4%, Limits A and B 2.2-2.4%, $r_0$ 1.5%, $r_\mathrm{ph}$ 0.9%, rest-frame $f_\mathrm{BB}$ 0.9-1.2%; thermal $\Gamma$ over a limit at most 0.23%. The estimate above holds, but the shifts are not below the statistical errors for $E_\mathrm{iso}$, the thermal $\Gamma$ and the opacity limits (errors as small as 0.4% for Limit A), so the paper states both (`s5`, opening paragraph; V-035).
- [x] `tv_sensitivity_stage2.csv` regenerated; apart from the label it differs from the committed file by round-off only (at most $9\times10^{-11}$ relative).
- [x] **[C]** `s6:22` misreports [Guiriec et al. 2015](https://arxiv.org/abs/1501.07028) (ApJ 807, 148) as finding only a weak preference for a blackbody, confined to early episodes.
  The arXiv text identifies a subdominant blackbody throughout the prompt phase.
  It also says C+BB is not significantly better than Band in the second of three coarse intervals, and cautions that fine-interval significance is hard to establish.
  The referee quotes Table A3 for 7.5–71 s (Band 618, Band+BB 569); that range was not confirmed in the second read, so check it in the published paper before rewriting.
  **Done:** Rewritten from the arXiv paper; its Table A3 confirms Band 618 and Band+BB 569 for 7.5–71 s.
  The text now says their fits also favor a blackbody in 7.5–71 s, which overlaps our TR2–TR5.
- [x] **[C]** `s7:25` ratios "1.1 to 3.6" and "2.7 to 9.5" should be **1.1 to 3.0** and **2.7 to 9.4** (recomputed: 1.12–2.99, 2.71–9.39).
  The six measured-$t_\mathrm{v}$ figures (1.1–2.9, 2.7–6.1) are correct.
  **Done:** Now 1.1 to 3.0 and 2.7 to 9.4.
- [x] **[C]** `s4:79` GRB080916C T90 peak "near 300 keV" should be about **1 MeV** $(E_\mathrm{p} = 1006^{+150}_{-162}\,\text{keV})$, `CFP/model_parameters/peak_energy.csv`).
  **Done:** Now "near 1 MeV".
- [x] **[C]** `main.tex:73` says the thermal component persists in every GRB231129C episode; TR2 and EX1 are SBPL without a blackbody.
  Say this of GRB131014A only.
  Related **[A]**: `s7:11` and `s6:29` "most" time-resolved intervals is 1 of 2 for GRB231129C.
  **Done:** Fixed in `main.tex`, `s6:29` and `s7:11`.
- [x] **[C]** `s5:510` calls the BAND+BB range (0.14–0.19) "narrower than but overlapping" the SBPL+BB range (0.21–0.25).
  It is lower, does not overlap, and is wider **[A]**.
  **Done:** Now "both below, and not overlapping" the SBPL+BB ranges, "and slightly wider".
- [x] **[C]** `s4:28` the $\Delta k = 4$ threshold: the stated $5\sigma$ rule gives **34.56**, not 36.86 $(\Delta k = 2$ gives 28.74 as stated).
  **[A]** BEST selection is unchanged (closest case: GRB080916C TR3, 32.99).
  `safe_good_best.py:151` hardcodes 36.86; the `grb_utils.py:620-621` docstring repeats it.
  **Done:** 34.56 in the text, `safe_good_best.py` and the docstring; rerunning the selection reproduces all 300 model statuses (`BUGS.md` BUG-27).
  GRB080916C EX0 Band+PL+BB (35.46) lies between the old and new values but is UNSAFE, so 32.99 is only the closest SAFE case.
  The citations after the number are unchanged (see section 4, method citations).
- [x] **[C]** `s6:82` ("magnetised outflow is required only if $r_0$ is as large as $10^8$ cm") contradicts `s6:80` (any $r_0$ above the threshold requires $\sigma_0 > 0$).
  **Done:** Now "at this radius a strongly magnetised outflow is required only for the first pair".
- [x] **[C]** `s1:22` the key `PeerMR2006` holds a Giannios (2006) entry, so the text does not cite Pe'er, Mészáros & Rees.
  **Done:** `PeerMR2006` now holds Pe'er, Mészáros & Rees (2006, ApJ 642, 995); the old entry is `Giannios2006`.
- [x] **[A]** `s2:43` the PROMPT non-detection is cited to the ASIM circular, which does not mention it.
  **Done:** Confirmed. Now cites GCN 35249 (Corbett et al., new `ref.bib` entry) and says "about T+31 h".
  The circular's table gives a different start time for the 22.5 limit (11-30 00:53) than its text (12-01 01:56); the paper follows the text.

## 2. Pipeline fix: stage 2 magnetisation (needs a decision and a rerun)

- [x] **Done 2026-11-29** (`BUGS.md` BUG-28): TR4 16.3, EX1 18.7, range 16–63, TR5 kept on duration.
  The bullets below describe the state before the fix.
- **[C]** GRB080916C TR4 and EX1 use episode durations although Norris $t_\mathrm{v}$ values exist (1.19 s and 1.60 s).
  `CFP/outflow_composition/zhang_peer_suppression.py:327,373-377` reads $t_\mathrm{v}$ from `lorentz_results.csv`, which has no rows for TR4, TR5 or EX1 (1 GeV photon floor), and falls back to the duration.
  The code comment "No LAT photon, hence no Norris $t_\mathrm{v}$" is wrong.
- **[A]** Rerun by the consistency agent (own random stream, not repeated): $1+\sigma_\mathrm{min}$ 44.0 → 16.5 (TR4) and 38.7 → 18.5 (EX1).
- **[A]** Affected: "19–63" (`abs:15`, `s5:894`, `s6:86`, `s7:29`) becomes about 16–63; "seventeen of forty-five" (`s5:895`, `s6:91`, `s7:29`) becomes 16; "five duration episodes" (`s5:896`, `s6:91`) becomes 3; the 0.19–0.60 sensitivity factors then apply to TR5 only; `outflow_stage2_table.tex` rows and footnote; `outflow_composition.md` §6.1.
- **[A]** TR5 stays on duration under the code's rule, because the assigned pulse is not one of its own candidate rows.
  The text does not state that condition (`s5:281-308`) or list TR5.
- **Decision:** take $t_\mathrm{v}$ from the Norris loader and regenerate (recommended, matches what the text describes), or keep durations and say why.

## 3. LAT description of the selected models (closed 2026-12-07; one deferred item at the end)

- [x] **[C]** Selected models predict far less 0.1–100 GeV photon flux than `gtlike` measures.
  Computed from best-fit parameters in `results.json` against `LAT_analysis/lat_photons.csv`; measured flux errors are about 30–60% in these four rows.

| Episode | Selected model | Measured / selected | Measured / plain Band |
|---|---|---|---|
| GRB131014A T90 | BAND_BB ($\beta=-2.90$) | 4.7 | 1.0 |
| GRB131014A TR2 | SBPL_BB ($\beta=-3.11$) | 16 | 1.1 |
| GRB231129C T90 | SBPL_BB ($\beta=-4.44$) | $1.7\times10^4$ | 4.0 |
| GRB231129C TR2 | SBPL ($\beta=-2.86$) | 10 (agent: 8.2) | 6.2 |

- **[A]** Other episodes: GRB131014A EX0, TR1, EX1 give 5.1–5.5; GRB231129C EX1 gives 7.7; GRB080916C selected models agree within about 1.6.
- **[A]** Band+PL+BB reproduces the LAT points and improves by $\Delta$C-stat up to 98, but is rejected as UNSAFE, mainly through the PL amplitude error at a 100 keV pivot.
- **[A]** Continuum+PL without a blackbody is absent from `results.json` for every burst; `BAND_PL.fit` and `SBPL_PL.fit` exist only for GRB080916C.
- **[A]** The GBM-only argument (`s6:60-62`) reads the other way: a larger $\Delta$C-stat without LAT suggests LAT disfavours the blackbody solution.
- **[A]** Affects $\beta$, $f_\mathrm{BB}$, the opacity limits (the 1.2 GeV photon of GRB131014A), $L_\gamma$, stage 2 and Fig. 4.
- Project record **[A]**: the $\beta$/LAT-index tension and the missing continuum+PL fits were closed earlier (`HISTORIC_PAPER_REVIEW.md` Issue 3, `HANDOFF.md` §12 item 5); the flux deficit itself is not recorded.
- Proposed fix: fit continuum+PL and continuum+PL+BB with a pivot near the LAT energies, show residuals, re-derive downstream quantities.

**Closed 2026-12-07 (user decision): the comparison above is withdrawn; no refit.**
- The "measured" flux is a LAT-only `gtlike` PowerLaw2 fit (`LAT_analysis/*/*_fit_results_*.txt`). All 26 files have fixed bounds of 100 MeV and 100 GeV and fit the integral flux and index; the quoted `Flux (0.1 - 100.0) GeV` equals the fitted integral within 1%.
- The "selected" flux comes from the joint GBM+LAT model. User: a LAT-only fit used to prepare the LAT data should not be compared with a joint GBM+LAT fit made with other models, so the ratios in the table above do not test the selected models.
- The band is not the cause either way. Every joint fit uses LAT channels from 100 MeV up to an episode-specific edge, never 100 GeV: GRB080916C 316 MeV–31.6 GeV, GRB131014A 1.26 GeV, GRB140206B 126–794 MeV, GRB231129C 200–794 MeV, read from `FITCHAN`/`E_EDGES` in the `.fit` files; all models of an episode share the edge. Cutting the comparison at the fitted edge changes the ratios by at most about 20%.

- [ ] **Deferred: residuals of the joint fits in their own LAT channels** (kept so the underlying issue is not lost; not a comparison with `gtlike`).
  The `.fit` files' deconvolved LAT points (`PHTCNTS`) against the same fit's model (`PHTMODL`), over the fitted LAT channels only, give data/model of about 4–12 for GRB131014A, about 8 for GRB231129C EX1/TR2 and about $2\times10^{4}$ for GRB231129C T90; GRB080916C and GRB140206B lie at about 0.3–1.6.
  The selected models of these two bursts have soft $\beta$ (−2.8 to −4.4), so their LAT channels sit well above the model.
  Deconvolved points depend on the model, so the clean version is observed against predicted LAT counts and the LAT share of the C-stat, which needs the original count spectra and responses.
  Possible outcomes: the residuals are acceptable for the few LAT counts and the paper says so, or the paper states that these models are constrained mainly by GBM.
  A likely referee question (section 9, question 1).
  Check script: `LAT_analysis/lat_residual_check.py` (`LAT_analysis.md` section 7).

## 4. Other major referee points

All **[A]** unless tagged.

- [x] **Reference continuum**: detections depend on whether Band or SBPL is the base. **Done as an experiment 2026-12-11; the paper keeps its two-stage selection** (user decision: it was the convention of a previous paper, and Band+BB against SBPL is non-nested). The sensitivity table over all 26 episodes is in `codes-for-paper/bb_fraction/reference_continuum/` (`reference_continuum.md`; `LESSONS_AND_REVIEWER_PREP.md` has the prepared referee answers). Nothing published is invalidated. Four Band/SBPL verdicts differ at 28.74: GRB080916C TR3, GRB140206B T90 and TR2 would be detections under the non-selected base, which fits the continuum 15 to 56 C-stat units worse; GRB131014A EX1 differs only through a kT rule that is not in the code. A joint comparison would not promote the three (improvements 21.6, 8.8 and 17.3, all under 28.74). $f_\mathrm{BB}$ moves 2 to 4σ with the base for GRB131014A and GRB231129C; the 3.0–4.9 multiplier becomes 2.0–3.9 with Band for both bursts (ordering unchanged). Corrections to the earlier wording of this item: GRB080916C TR1 and EX0 pass under their own base by 0.16 and 1.8; the alternative base is now tested for every episode, not only GRB231129C. No paper text added. CPL is kept as a flagged bracketing case.
- [x] **Thresholds** ($\Delta C\geq28.74$ is the nominal $5\sigma$ of $\chi^2(2)$, not calibrated). **Worked 2026-12-11; open on one decision.**
  - *Scan done* (`threshold_scan.py`, `reference_continuum.md` §6c): the 13 detections are identical for every threshold from 25 to 28.9 (28.74 is 0.16 below the lowest accepted episode, GRB080916C TR1 at 28.9). At 30 TR1 drops; from 32 to 36.86 EX0 (30.5) and GRB131014A EX1 (30.4) go as well; at 40 GRB080916C has no detection. GRB080916C is the exposed burst; the other three keep detections up to 40.
  - *Calibration declined:* no Monte Carlo null distribution (needs RMFIT with the count spectra and responses, user-only; decision of 2026-08-31 stands). Prepared referee answer: `LESSONS_AND_REVIEWER_PREP.md` §3 (also §9 questions 3 and 5).
  - *kT sentence restored* in `s4` at 10 keV, the NaI lower edge (no fit has kT between 10 and 15 keV, so the old 15 keV gives the same result; no selected model is affected, the lowest selected kT is 27 keV; the rule is not coded in `safe_good_best.py`). The GRB140206B TR4 partner row (kT = 4.97 keV) is dropped from the appendix partner table (filter in the table generator; the CSV still holds it).
  - *Corrected in the source, still commented out* (`GRBResearchPaper` 4c34c54): the sentence that called the threshold concern "material only for EX1" (three detections lie within 1.8 of 28.74).
  - **Closed 2026-12-11 (user):** "we're safe": the Protassov caveat and the "no Monte Carlo calibration" sentence (`s4:37-39`) stay commented out, held in reserve for a referee; the visible `s4` presents $\Delta C\approx\chi^2(\Delta k)$ without the caveat by choice.
- [x] **Conclusions against tables** (`abs:17`, `s6:8,73`, `s7:16`): GRB231129C and GRB080916C share the T90/EX0/TR1 pattern; "needs time-resolved analysis" is supported only by GRB140206B; "first two episodes" (EX0 and TR1) overlap; cooling, expansion and disappearance need $f_\mathrm{BB}$ upper limits; only 5 of 15 time-resolved intervals have a blackbody.
  **Done 2026-12-11 (V-041): points 1 to 6 below are applied in `abs`, `s6` and `s7`** ("first time-resolved episode, TR1, and its extension, EX0"; GRB231129C strong but confined to its first episodes; time resolution locates the emission in GRB080916C and is needed for GRB140206B; "cooling", "absent" and "disappearance" replaced by "not detected above threshold" with the signal-to-noise alternative; `s6:94` range 1.1–23); a first draft that gave lower signal-to-noise for GRB140206B and "no cooling trend" for GRB080916C was corrected after a flux check (GRB140206B TR2 29.2 and TR3 15.5 ph cm$^{-2}$ s$^{-1}$ against TR1 15.1) to "a thermal fraction below our detection threshold" and "nested intervals ... do not allow a cooling trend to be tested". Not done: real $f_\mathrm{BB}$ upper limits, so the "disappearance" reading stays open as a data question (the separate item in this list), and the partner estimates below are not cited in the paper.
  **Checked 2026-12-11 against `bb_flux_fraction.csv`, `reference_continuum_cstat.csv`, `flux_fluence.csv`, `zhang_peer_suppression.csv` and `results.json` (no paper text changed yet):**
  - *Holds:* $f_\mathrm{BB}$ ranges 0.050–0.246 overall, 0.050–0.068 (GRB080916C), 0.058–0.064 (GRB140206B), 0.072–0.127 (GRB131014A, "0.07–0.13"), 0.206–0.246 (GRB231129C, "0.21–0.25"); $kT$ 27–59 keV; 5 of 15 time-resolved intervals have a blackbody (TR1 of each burst, plus GRB131014A TR2); GRB140206B detections only in TR1 and EX0; BB episodes are the highest-flux ones for GRB080916C (photon flux 8 keV–40 MeV: TR1 15.1, EX0 13.5, then TR2 9.4, TR3 5.7, TR4 3.9, EX1 2.9, TR5 3.5 ph cm$^{-2}$ s$^{-1}$); stage 2 ranges in the abstract (16–63, 1.1–23, 2.1–5.2).
  - *Not supported, or worded beyond the tables:*
    1. **"First two emission episodes" (`s6:79`, `s7:16`).** EX0 ($-0.128$–4.864 s) contains TR1 (1.280–4.864 s), so these are one block and its extension, not two successive episodes; `s6:70` says it correctly for GRB140206B ("TR1 and its corresponding excess episode EX0").
    2. **GRB231129C "thermally strong and persistent" (`s6:8`).** Its blackbody is detected in T90, EX0 and TR1 only, the same pattern as GRB080916C; in time-resolved intervals GRB231129C has 1 of 2 (TR1; TR2 is UNSAFE, $\Delta C=5.2$), GRB131014A 2 of 2, GRB080916C 1 of 5, GRB140206B 1 of 6. Only GRB131014A is persistent. (Also `s7:12` lists T90, TR1 and EX0 for GRB231129C correctly.)
    3. **"Needs time-resolved analysis" (`abs:17`, `s6:79`, `s7:16-18`).** Three bursts (GRB080916C, GRB131014A, GRB231129C) have a blackbody in the time-integrated T90 fit; only GRB140206B (T90 Band, $\Delta C=24.9$, but TR1 and EX0 detected) is found only by time resolution. GRB080916C illustrates that time resolution *locates* the thermal emission, not that the integrated spectrum misses it, so `s7:18` ("population studies relying on time-integrated spectra can underestimate the incidence") rests on GRB140206B alone.
    4. **"Cooling and expanding photosphere" (`s6:16`, `s7:10`).** GRB080916C has no cooling trend in its detections ($kT$ 44.5 T90, 42.5 EX0, 39.8 TR1; TR1 lies inside EX0), and the sub-threshold partner models are hotter, not cooler (TR2 46.0 keV, TR3 49.1 keV). Only GRB131014A shows $kT$ falling (TR1 44.0, TR2 27.2 keV, EX1 28.0 keV).
    5. **"Absent in the later decay phases" and "rapid disappearance" (`s6:16,70-72`, `s7:10,13-14`, `s6:94`, the intermittency sentence of `s6.2`).** A non-detection is not an absence. Scratch estimate (not in the repo, `partner_fbb.py` in the session scratchpad; the reference-continuum functions on the non-detected SAFE and MARGINAL partners of the selected base; median and 95th percentile of $f_\mathrm{BB}$): GRB080916C TR2 0.033 (0.055), TR3 **0.098** (0.133, above every detected value); GRB140206B T90 0.022 (0.031), TR2 0.038 (0.054), TR3 0.044 (0.063, MARGINAL), TR4 0.057 (0.081, $kT=5.0$ keV, below the 10 keV rule); GRB231129C EX1 0.169 (0.225). These are best-fit partner estimates below threshold, not upper limits, but they overlap the detected 0.058–0.064 of GRB140206B, so "disappearance rather than weakness" cannot be told from lower signal-to-noise. This is the $f_\mathrm{BB}$-upper-limit gap already listed above.
    6. **Stale number, `s6:94`:** "$1.1$--$25$" for GRB140206B should be $1.1$--$23$ (abstract and `zhang_peer_suppression.csv`: 1.09–22.8, observer band, fit range).
- [ ] **Missing burst-specific work** (check before citing): Guiriec et al. 2015, ApJ 814, 10 (GRB131014A); Chen et al. 2024, ApJ 972, 132 (GRB231129C, seen only as web summaries); Li 2019, ApJS 242, 16 (GRB140206B **[S]**).
  - *Checked 2026-12-12 (agent):* all three exist; content read from web pages only, so read the PDFs before citing. DOIs: 10.1088/0004-637X/814/1/10, 10.3847/1538-4357/ad5f93, 10.3847/1538-4365/ab1b78. Chen: kT about 90 keV against 30 keV here (GRB231129C T90; refit Band+BB with kT started near 90 keV first). Li: blackbody-only first pulse of GRB140206B at 0 to 4.7 s; do not use Li's redshift.
  - *Li 2019 read from the arXiv PDF (1810.03129v4, 2026-12-13; saved in the paper repo's `Literature Review/`):* single-blackbody fits in three bins, -0.04--0.46, 0.46--1.81, 1.81--4.70 s (kT 55.2, 45.1, 44.2 keV; Table 2); the 0--4.7 s time-integrated fit is CPL only (alpha 0.23, Table 1). GBM only, Bayesian. AIC and BIC prefer BB over CPL, but Table 2 DIC prefers CPL in all three bins, against the text. Their z = 2.73 is GRB 140206**A** (GCN 15800 subject line), not this burst.
    - Cited in `s6` for the first pulse only (2026-12-13, V-045). Guiriec 2015 and Chen 2024 remain unchecked against their PDFs.
  - **GRB140206B early pulse** (confirmed in `light_curves/GRB140206275`, NaI n0+n1: net rate about 1300/s at 0 to 1 s, falling to about 280/s at 3 to 5 s): EX0 starts at 4.29 s, so the pulse is in no fitted interval. This conflicts with `s3` ("from first emission to background without gaps") and with "earliest, most energetic phase" at `s6:70` (the peak is in TR2).
    - **Resolved 2026-12-13 (V-045):** leaving it out is deliberate (user): the analysis is built on $T_{90}$, and EX0/EX1 hold only the emission connected to $T_{05}$ and $T_{95}$. `s3` now states this rule and names the pulse; `s6` no longer says "earliest, most energetic phase". The light-curve figure is unchanged (user), so it starts at about 2.5 s and does not show the pulse.
- [x] **Method citations** (fixed 2026-12-12, V-043; each source re-checked first):
  - 28.74: now `Siddique2022` (IOP page: 28.74 for a 5-sigma detection at 2 dof). 34.56 is stated as the 4 dof value, without a citation.
  - Nine units: now `Nava2011` sec. 3.1 (added to `ref.bib`), 3 sigma for one parameter. `Nava2012` stays in `s5` for the k-correction.
  - Band vs SBPL: now `Gruber2014` p.8.
  - SAFE rule: worded as adapted from `Kaneko2006` and `Gruber2014`; `Bukhari2022` removed there (it states no parameter-error rule).
- [x] **General literature** (closed 2026-12-13, V-044): Granot et al. 2008 and Hascoët et al. 2012 (opacity), Atwood et al. 2013 (Pass 8), Protassov et al. 2002.
  - *Pass 8:* `Atwood2013` and `Bruel2018` (P8R3) cited in `s3`.
  - *Opacity:* "factors of order unity" and "conservative" were not supported. Hascoët et al. find the minimum Lorentz factor lower than single-zone estimates by ≃2–3 (GRB080916C: 340 against 887, re-read pp. 10–11 and conclusions). `s5`, `s6`, `s7` reworded. Granot et al. is cited for the opacity build-up only; it states no such factor.
  - *Protassov:* no change (cited only in commented text, which the user keeps commented).
  - *PDFs:* Granot and the journal version of Hascoët (arXiv) saved to the paper repo's `Literature Review/`.
  - *Note:* commented `s4:39` is wrong: `Guiriec2011` p.4 ran 20,000 simulations, it did not use an analytic threshold.
- [ ] **Goodness of fit** (**deferred**, user, 2026-12-12: no fit-quality sentence is added to the paper, since RMFIT-fitted papers usually do not report one). C-stat/DOF reaches 4.2 (GRB140206B T90).
  - *Checked 2026-12-12* (26 selected models, `results.json`; re-checked): range 0.95 to 4.16, 11 above 1.5, 4 above 2 (GRB080916C T90 2.46; GRB140206B T90 4.16, TR5 2.45, TR6 2.12). No text in `tex_files` discusses it; the values appear only in the appendix tables.
  - *Agent analysis, not re-checked:* "rises with interval length" is only half right (Spearman with duration 0.45, 95% interval about $-0.03$ to 0.76; with total counts 0.86; $n=26$, intervals overlap). The excess $C-$dof per count is 0.001 to 0.004 in every episode, and splitting T90 into TR episodes does not lower it. Background mis-modelling is the best-supported cause for the intervals above 2 (not proven); detector cross-calibration cannot be separated with the repo data. The agent's counts proxy came from `light_curves/*.dat`, whose background may differ from the one used in the fits; its scripts are in a session scratchpad and are not kept.
  - *To settle it (needs RMFIT, user only):* residuals and per-detector C-stat for the worst episodes, a different background order and window, GRB140206B TR5 and TR6 split into shorter pieces, a free detector renormalisation in one bright and one long episode.
- [x] **Method gaps** (closed 2026-12-12, V-042):
  - *K-edge:* sentence added to `s3` (NaI 30–40 keV excluded).
  - *LAT spectrum and response:* added to `s3` from the user's `FermiAnalysisWrapper` (read-only): `gtbin` (30 log channels, 100 MeV–100 GeV), `gtrspgen`, `gtbkg` from the best-fit likelihood model.
  - *Background intervals:* no change (user: the polynomial order is enough).
  - *Bayesian blocks:* not used for the TR bins (user; the paper's only mention was removed 2026-10-01). EX intervals are the onset and fading-tail intervals already defined in `s3`.
  - *GBM response files:* user confirms the fits used their own GBMRSP v2.0 files.
- [x] **Opacity** (closed 2026-12-13, V-046): the pulse supplying $t_\mathrm{v}$ often carries only 7–17% (up to 30%) of the flux; a largest-flux rule moves GRB080916C TR2 from 741 to 447; the Abdo et al. comparison does not follow; "non-trivial check" is too strong.
  - *Checked 2026-12-13:* findings and the applied sentences are in `OPACITY_TO_DO.md`; `s5`, `s6`, `s7` edited. The pulse rule and the Lithwick & Sari equation are unchanged.
- [x] **Outflow section**: $R_0 = ct_\mathrm{v}/(1+z)$ reaches $2\times10^{12}$ cm; abstract range endpoints (63, 1.1) are band-limited entries; $1+\sigma_0 < 1$ is quoted; consider shortening the section.
  - *2026-12-13:* all three claims confirmed and fixed. (a) $\sigma_0<0$ wording (V-047). (b) Bound moved to fixed $R_0=10^8,10^9,10^{10}$ cm, rerun, and the text in `abs`, `s5`, `s6`, `s7` rewritten from the output (V-048): $1+\sigma_\mathrm{min}\approx4.5$--$40$, $3.1$--$16$, $2.2$--$6.4$, no band-limited entry. A radius-free floor was added ($1+\sigma\geq4.5$, $3.1$, $2.0$ for every $R_0$ whose blackbody peaks in the test band). **Left open:** only the 'consider shortening the section' suggestion (user's call).
  - *2026-12-27:* on the last point (length), the section is removed from the paper and one paragraph is kept in section 6.2 (`REWRITE.md` section H, V-055).
- [x] **Stage 2 branch assumption** (added 2026-12-13, found by Claude while discussing the outflow section): the bound assumes $\eta\ge\eta_*$ without saying why, and $\Gamma_\mathrm{min}$ guarantees it only for GRB080916C TR2 and TR3 at $R_0=10^{10}$ cm. A side check of a pure fireball on the other branch (`outflow_composition.md` §6.8): excluded in 2/4/8 of 9 episodes at $10^8/10^9/10^{10}$ cm with $\Gamma_\mathrm{min}$, 0/1/2 with $\Gamma_\mathrm{min}/3$. "All thirteen require $\sigma>0$" and the radius-free floor (`abs`, `s5`, `s6`, `s7`) need the condition stated or the claim narrowed (user's call). **Done 2026-12-13:** condition stated and claim narrowed in `abs`, `s5`, `s6`, `s7` (user approved the drafts; V-049).
- [ ] **Hard indices** (`s4:116,121`, `s6:30-32`): most GRB131014A and GRB231129C values violate the line of death, so 2SBPL synchrotron is not an obvious alternative; the thermal/non-thermal split needs this caveat.
  **Checked 2026-12-11 against `low_index.csv` (§4.3 pass):** with the slow-cooling limit $\alpha=-2/3$, GRB131014A has T90 $-0.42\pm0.01$, TR1 $-0.24\pm0.02$, EX0 $-0.26\pm0.02$ (harder than the limit by 17 to 21$\sigma$), EX1 $-0.64\pm0.03$ and TR2 $-0.70\pm0.03$ (both consistent with it, within 1$\sigma$); GRB231129C has EX0 $-0.48\pm0.04$ and TR1 $-0.50\pm0.04$ (harder by 4.5 and 3.8$\sigma$) and T90 $-0.73\pm0.03$ (softer by 2.2$\sigma$). `s4:116,121` said the indices sit "close to" / "pushed near" the line of death, which understated it for five of these eight episodes. **Fixed in `s4` 2026-12-11 (V-040)**; `s6:37` was fixed the same day ("at or beyond ... in seven of their eight blackbody-bearing intervals"); `s6:30-32` was not re-read.
- [ ] **Amati**: applied to time slices; band width depends on the plotted axis range (0.53 dex to 10 MeV moves GRB140206B EX0 outside $2\sigma$); the GRB140206B outliers arise from adding the blackbody.

**§4.3 (SEDs, `s4:74-125`) read against the CSVs, 2026-12-11:** every checkable number holds (GRB080916C $E_\mathrm{p}$ near 1 MeV; GRB131014A TR2 SBPL over Band by 8.0 C-stat units, $\Delta C=74.3$; $E_\mathrm{p}/(3.92\,kT)$ of 2.5 to 3.2 across the five GRB131014A intervals; GRB140206B detections only in TR1 and EX0 with the ratio $\geq9$ (9.9 and 10.4); no GRB140206B photon above 1 GeV (highest 753 MeV); GRB231129C TS 8.6 and 9.5 for EX0 and TR1, eight photons in TR2, EX1 at 21.2). Wording points, **fixed in `s4` 2026-12-11 (V-040)**: the line-of-death phrase above; "other episodes show the presence of a thermal component" (GRB080916C TR4, EX1 and TR5 have UNSAFE blackbody fits with $\Delta C=0.7$ to 5.4, so only TR2 and TR3 show anything); "or SBPL break" (the ratio uses the SBPL peak energy, not the break energy). Left as is: TR1 of GRB080916C and EX1 of GRB131014A are "significant" by 0.19 and 1.6 units. Numbers re-read from `results.json` before the fix. Also fixed the same day (V-040): "slightly softer spectral shapes" for the later GRB080916C episodes (the lower index is non-monotonic and the high index hardens from TR1 to TR2; only the peak energy falls). Not checked: the TR5 "only the PL had all parameters within errors" statement.

## 5. Medium and low consistency items

All **[A]** unless tagged.

- [x] `abs:3`, `s3:4`: fits do not extend to 100 GeV; LAT channels stop at the highest photon (126 MeV to 31.6 GeV). Decide whether intended.
  **Done 2026-12-07:** intended (user). Checked from the `.fit` files: in 23 of 26 selected fits the LAT channels end at the first edge above the highest P > 0.9 photon; the three TS < 25 episodes run one or two channels further (see the 231129C photon-list item below). The abstract now says "from 10 keV upward, using the LAT data of each interval up to its highest-energy photon (at most 27.4 GeV)"; `s3` keeps 10 keV–100 GeV as the data range and adds a sentence giving the fitted LAT range (100 MeV to an edge set by the highest photon, 126 MeV to 31.6 GeV).
- [x] `s4:75`: SEDs reach 10 GeV, not 100 GeV.
  **Done 2026-12-07:** confirmed, `plot_all_models` draws on `np.logspace(1, 7)` keV (`src/grb_research/grb_calculations.py`) with no wider axis limit; the text now says 10 keV to 10 GeV.
- [x] `s5:781`, `s6:80`, `s7:28`: "no magnetisation at the pure-fireball $r_0$" holds for the median only (per episode 0.33–1.37).
  **Done 2026-12-07:** confirmed from `gao_zhang_inversion.csv` (`r0_set = project_anchor`, multiplier 1): 13 episodes, $1+\sigma_0 = 0.326$–$1.369$, the same at every assumed $z$. `s5` now says $\sigma_0\approx0$ "for the median episode of the burst", says "pure-fireball radius of that episode" where it meant the episode's own radius, and adds the 0.33–1.37 sentence after the list of thresholds; `s6` and `s7` say the median episode needs no magnetisation (`s6` also gives 0.33–1.37 and "well above" for larger $r_0$).
- [x] `s3:105`: GRB140206B light curve and pulse fit also sum detector n3 (the paper names n0 and n1 only). **Resolved 2026-12-07/08 (user): n3 dropped, Norris refit on n0+n1, downstream reruns done; ticked 2026-12-11 after checking that `light_curves/GRB140206275/` holds n0, n1 and b0 only.**
  **Checked 2026-12-07:** `light_curves/GRB140206275/` held n0, n1 and n3, and both `light_curves/GRB140206B.py` and `shared_utilities.get_summed_lc` sum every `n*.dat`, while the `.fit` files use NAI_00, NAI_01 and BGO_00 only (built from `glg_tte_n0/n1/b0`); the other three bursts use the same NaI set in both.
  **Provenance checked 2026-12-07: no reason is recorded** for n3 being in the light-curve set or absent from the spectral fits. The `.fit` files were built from `glg_tte_n0/n1/b0` only; `n0.dat`, `n1.dat` and `n3.dat` arrived together in `[main-minor-92]` (2026-09-22, the resync of BUG-23). BUG-23's fix (user, 2026-09-23) was to sum every NaI file in the folder, so n3 entered the Norris sum by that rule, not by a choice of n3; before it, the single-detector fit happened to use n3. n3 supplies about 30% of the summed peak (9056 against 13038 counts/s, `REVIEW_CONSISTENCY.md` B6). **Decision (user, 2026-12-07): keep the original spectral selection, n0, n1 and b0.** `n3.dat` was deleted from `light_curves/GRB140206275/` (recoverable from git, `[main-minor-92]`), so the unchanged code now sums n0 and n1; no paper text changes. **Pending, user:** refit GRB140206B's Norris pulses on n0+n1 (the user runs this fit; the burst is known to be difficult), then rerun everything that reads its t_v: `lorentz_factor.py` (`variability_timescales.csv`), both redshift sweeps, `opacity_validity_check.py`, `norris_fit_plot.py`, `reconcile_tv.py`, stage 2 and its plot and tables, `gamma_comparison_unknown_z_plot.py`, and the light-curve figure (`light_curves/GRB140206B.py`, not in the runner); then check the GRB140206B numbers in the text. Until then, `norris_fit_results_GRB140206B.csv` and everything after it still reflect n0+n1+n3. **Done 2026-12-08.** The n0+n1 refit has 8 pulses: a TR4 shoulder was added, and the long-tail pulse 4 is excluded from photon assignment by a new envelope-pulse rule (user decision, `lorentz_factor.md` §23; `variability_analysis.md`, "GRB140206B n0+n1 refit"). New $t_v$: TR2 1.653, TR3 2.297, TR4 2.371, TR6 20.83 s (were 1.882, 1.022, 3.230, 22.64). At $z=1$, Γ_min changes as follows:

| Episode | Limit A | Limit B |
|---|---|---|
| TR2 | +2.0% | +2.5% |
| TR3 | −11.6% | −14.2% |
| TR4 | +4.6% | +5.9% |

Every listed downstream script has been rerun, plus the light-curve figure. Only GRB140206B rows changed. The paper copies are synced. The stage 2 range changed from 1.1–25 to 1.1–23 in the abstract, section 5 and the conclusions; the section 5.4 rule sentence was added. `VERIFY.md` has the 2026-12-08 entry, PENDING.
- [x] Appendix tables (2026-12-11, V-036): blackbody amplitude unit should be keV$^{-3}$ (`src/grb_research/log_to_latex_parser.py:560`); rows say "Episode I–VI" and indices $\alpha,\beta$ where the text uses TR$n$ and $\lambda_1,\lambda_2$. **Done:** rows now read "Episode TR$n$" (Roman $n$ = TR$n$ checked by interval for all four bursts); the shared index columns read $\alpha/\lambda_1$ and $\beta/\lambda_2$ the group heading is ordered BAND/CPL/SBPL (no caption sentence, by the user's choice; $\lambda_1,\lambda_2$ are defined in section 5).
- [x] `s6:14`: GRB140206B lies within GRB131014A's rest-frame range from the fiducial $z=2$ (from about 1.9), not $z \gtrsim 3$.
- [x] `s5:357-373`: Limit B still depends on the photon through $t_\mathrm{v}$. **Done 2026-12-13 (V-050).**
- [x] `s7:20`: "single dominant pulse" is not the applied rule.
- [x] `s5:670-671`: "offset grows towards $z=7$" holds only against GRB080916C.
- [ ] Captions: `s6:54` "gold" is red (**fixed**, now "red", V-033); `s5:594` "left/middle/right" for a 2×2 grid (**fixed**, now "top left" etc.; text checked 2026-12-11); `s5:197` Amati $E_\mathrm{iso}$ error bars are not drawn; `s3:52-54` LAT panels show only T90-window photons.
- [x] `abs:9`, `s7:9`: rest-frame $f_\mathrm{BB}$ lower value 0.07 should be 0.08 (0.0751).
- [x] `s5:32`: the extra $\lambda_2 < -2.05$ redraw cut is unstated; `s5:209,350`: so is the LAT probability $>0.9$ photon cut (2026-12-11, V-037). **Done:** `s5` now lists the draw constraints and the margin (2--8% of draws in GRB080916C TR4, EX1, TR5; none in the other eight SBPL episodes; median $E_p$ changes by at most 1%), and the photon cut is stated at the opacity condition and in the LAT table caption.
- [x] Fig. peak-energy inset (2026-12-11, V-036): TR6 duration bar is half length (`peak_energy.py:107`; `diff` is already the half-duration, so the extra `/2` is removed).
- [x] `tab:eiso` and Amati axis (2026-12-11, V-036): "$E^{52}_\mathrm{iso}$ [erg]" should be "$E_\mathrm{iso}$ [$10^{52}$ erg]".
- [x] `s6:36`: "four orders of magnitude" is a factor of 2300–3700.
- [ ] Figs. 5–7: legends list entries with no plotted point.
- [x] `s5:147`: say why GRB140206B is excluded (TR5 has no $E_\mathrm{iso}$): already stated since the section 5 review pass (commit `9f32dd3`): TR5 is a PL with no peak energy, so it is absent from the table and the figure (checked 2026-12-11, V-037).
- [x] `s3:92`: zenith cut and ROI arithmetic ("~94 at most") to check; see also `BUGS.md` OBS-11. **Done 2026-12-13 (V-050):** edge is ~96 (source 83.4-83.7 from `PtPos*`); ~94 was the largest event zenith, 93.6.
- [x] `s3:33`: promises per-detector time durations that the referenced subsection does not give. **Done 2026-12-13 (V-050):** reworded to detectors and angles.
- [x] Minimum $\Delta$C-stat selection accepts only SAFE blackbody extensions (`working.py:81-97`); `s4:19-30` does not say so (2026-12-11, V-037). **Done:** `s4` now says only SAFE models are eligible at every step, MARGINAL ones included, and names the five PL+BB extensions not selected despite exceeding the threshold: GRB131014A T90 (36.6) and EX1 (28.8), GRB231129C T90 (81.4), EX1 (51.5), TR2 (62.9), all with an unconstrained PL amplitude (error 411--751%, not quoted in the paper by decision, 2026-12-11), with the caveat that the improvement cannot be assigned to the blackbody (no continuum+PL fit exists); `s6.1` carries a matching limitation for GRB231129C TR2 and EX1 (the thermal conclusion is conditional on the SAFE criterion).
- [x] Gao & Zhang errors use only draws in the median's regime; unstated (2026-12-11, V-037). **Done:** `s5` states the rule and the fraction (290 of 318 combinations at least 90%; lowest 55%, GRB131014A TR1).
- [ ] 231129C: listed maximum photon 122.9 MeV against fitted channels to 200 MeV in EX0/TR1; reconcile photon lists.
- [ ] Repository ID `GRB231129779` differs from the `.fit` data files (`bn231129799`).
  **Checked 2026-12-07:** the correct trigger is **bn231129799**. Every `light_curves/GRB231129779/*.dat` header says `Event: GRB231129799`, and `TRIGTIME` 722977823.115 is 2023-11-29 19:10:18 UTC, day fraction 0.799; the other three bursts' IDs match their trigger times (0.009, 0.215, 0.275). The paper never uses the ID. In `GRBResearchWork` the transposed `231129779` is in the burst folder names, `results.json` and 51 `.py`/`.yaml`/`.md` files. Open: rename everywhere, or keep the folder ID and note the typo in `CLAUDE.md` (user decision).

## 6. Presentation (referee, all **[A]**)

- [ ] No table lists, for all 26 episodes, the selected model with $kT$ and the blackbody $\Delta$C-stat.
- [ ] Figs. 1–2 are unreadable at print size and have empty $>1$ GeV panels; legends and ticks are small in Figs. 3, 5–8, 10–12, 15.
- [ ] Tables 4, 6, 7, 17–20 use very small type; Table 4 has too many digits.
- [ ] Fig. 8 caption does not identify the shaded levels or dashed redshift loci.
- [ ] Sample selection (`s1:46-50`) is not quantified.
- [ ] Section 2 is mostly GCN narrative; section 5 holds most methods and results.
- [ ] $\eta$, $r_\mathrm{ph}$ and $\Gamma_\mathrm{ph}$ from the inversion are defined but not tabulated.
- [ ] Norris fits show no goodness of fit or pulse-count rule **[S]**.
- [ ] Affiliations, corresponding author and data-availability statement are missing.

## 7. Spelling, consistency and grammar

Full lists are in `REVIEW_SPELLING.md`; all **[A]** unless tagged.

Visible spelling and typo items:
- [x] `s2:11` `\qty{4.35} through` takes "t" as a unit **[C]** (source).
  **Done:** Removed by the redshift rewrite.
- [x] `s5:123,124,605` missing space after a macro; `s5:153` `E_\text{ iso}`.
- [x] `s3:14` polynomial order typeset as angle degrees (V-033; text checked against the sources 2026-12-11).
- [x] `s1:36` broken 2SBPL sentence; `s4:88` sentence fragment (V-033; text checked against the sources 2026-12-11).
- [x] `s2:17`; `s3:4,15,33,75,119`; `s4:27,28,52,53,81,104,121`; `s5:76` wording errors, items A8–A23 (V-033; text checked against the sources 2026-12-11).
- [x] `s3:82` Galactic and isotropic template names: the order is fixed (V-033); still open: check `gll_iem_v7` against `gll_iem_v07` **[S]**. **Done 2026-12-13 (V-050):** changed to v07, the official Pass 8 name.
- [x] Appendix captions (2026-12-11, V-036) "parenthesis are the uncertainty" (`log_to_latex_parser.py:524`).
- [x] Light-curve x label (2026-12-11, V-036) (`light_curves/make_lightcurve.py:110`, now "Time since $T_0$ [s]"); $\Delta$C-stat y label (`CFP/gbm_only_refit/gbm_only_refit.py:513`).
- [ ] `ref.bib:685` Mészáros accents; `ref.bib:1209` GECAM.
- [ ] Source-only and doubtful items A31–A37.
- [ ] Section B: American spelling dominates ("magnetisation" appears 20 times); 12 British/American rows and 48 other consistency items.
- [ ] Section C: 47 grammar and punctuation items, 6 doubtful.

## 8. Effect on `PDF_CHECKLIST.md`

**[A]** The numerical expectations that could be tested against data hold, with these caveats.
- Section 6.5: the sentence at `s5:510` next to the BAND+BB value is wrong (fixed 2026-11-28).
- Section 6.6: "offset growing towards $z=7$" holds only against GRB080916C.
- Section 6.7: the stage 2 table changes if section 2 above is applied; the "$\sigma_0 = 0$" threshold wording needs "median".
- Conclusions: the item does not include the wrong ratios at `s7:25` (fixed 2026-11-28).
- "Only the thermal flux is called bolometric" holds within that subsection only; $S_\mathrm{bol}$ and the fluence caption use the word for total fluence.

## 9. Likely referee questions

1. How are the selected models of GRB131014A T90 and GRB231129C T90 reconciled with their LAT detections (show residuals)?
2. What happens to every blackbody detection with continuum+PL, with and without a blackbody?
3. Why is GRB080916C TR3 not thermal when Band+BB passes the threshold over Band? Prepared answer: Band fits 14.8 C-stat units worse than the selected SBPL, and Band+BB improves on SBPL by only 21.6 (`LESSONS_AND_REVIEWER_PREP.md` §3).
4. Why are the C-stat/DOF values so high for the long intervals? No calibrated answer: the values rise with total counts and are worst in the long, background-dominated intervals; background modelling or calibration are the likely contributors, neither tested (§4 "Goodness of fit", deferred).
5. What is the false-positive rate of $\Delta$C-stat $\geq 28.74$ for these data? Not measured (no calibration); the threshold scan is the partial answer (`LESSONS_AND_REVIEWER_PREP.md` §3).
6. Do detector effects (K-edge, effective area, NaI/BGO normalisation) move $kT$?
7. What are the $f_\mathrm{BB}$ upper limits for the non-detections?
8. Which $t_\mathrm{v}$ is physically defended, and what are $\Gamma_\mathrm{min}$ and $\sigma_\mathrm{min}$ with it?
9. How do the results compare with published work on GRB131014A and GRB231129C?
10. Would any conclusion change with a differently chosen sample?

## 10. Not checked

- No LaTeX build or `pdftotext` was run; rendering effects inferred from source need a look in the PDF.
- Most literature values and attributions, including the Gao & Zhang coefficients beyond the three $\sigma_0$ constants.
- Data-preparation statements (response files, background, detector angles, Fermitools settings, 100 repeated fits).
- Seeded Monte Carlo outputs, Norris fits and the $t_\mathrm{v}$ sensitivity script were not rerun.
- Origin of the LAT flux upper limits.

## Suggested order

1. Finish `PDF_CHECKLIST.md`.
2. ~~Apply section 1.~~ Done 2026-12-10, including the size of the redshift uncertainty (`V-035`).
3. ~~Decide section 2 and rerun stage 2.~~ Done 2026-11-29 (`BUGS.md` BUG-28).
4. ~~Decide section 3 before polishing the discussion, since refitting could change the selected models and everything downstream.~~ Closed 2026-12-07, no refit; the LAT-residual check is deferred (section 3).
5. Work through sections 4–6. **Next (2026-12-11):** Thresholds closed; paper §4.3 (SEDs) is being read, then the section 4 items that can be checked against the repo's own data: *Conclusions against tables*, *Method citations*, *Goodness of fit*, *Amati*; the remaining section 4 items need literature or fits the user supplies.
6. Apply section 7 last.
