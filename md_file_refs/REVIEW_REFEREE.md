# Referee report: "Thermal and Non-Thermal Emission in Bright Fermi Gamma-ray Bursts"

Review date: 2026-11-27.
Material read: `main.tex`, all of `tex_files/`, the generated tables, the four in-sample appendix tables, and all 44 pages of the built `main.pdf` (complete, not partial).
Checks used: `results.json`, the stored RMFIT `.fit` files, the pipeline CSVs, several PDFs in `Literature Review/`, a few public web pages, and small read-only scripts of my own (kept outside the repos).
No project script, LaTeX build or `pdftotext` run on the manuscript was executed.

## 1. Overall verdict

**Recommendation: major revision with new spectral analysis; not publishable in the present form.**
A journal without a long revision window would reasonably return it as "reject, resubmission encouraged".

The paper is unusually transparent about its numbers, and most arithmetic that I spot-checked is correct.
The problem is upstream and downstream of that arithmetic.

- For two of the four bursts the selected "joint GBM+LAT" models do not describe the LAT data (M1).
- Several thermal results depend on which continuum is taken as the reference, an uncertainty the paper does not carry (M2).
- Some headline conclusions contradict the paper's own tables (M3).
- There are factual errors that a referee will find at once, including the status of the only redshift and the content of a key comparison paper (M4).

The scientific contribution is also not yet clear.
No question or hypothesis is stated (the sentences that did so, and the "not a complete sample" caveat, are commented out at `section-1-introduction.tex:59,64-65`).
Three of the four bursts have published work on their thermal emission that is either misreported or not cited (M4).
With N = 4, one (photometric) redshift and no population statistic, the paper needs to say what is learned that was not known.

Tags used below: **[V]** verified by me, **[S]** suspected or inferred, **[K]** already recorded in the project notes or in the parallel consistency review (see section 7).

## 2. Strengths

1. Full parameter tables with C-stat and DOF for the whole fitted grid, with the selected model marked (Appendix B). This is what made the checks below possible.
2. Consistent Monte Carlo propagation from fit covariances, asymmetric errors, and a seed table.
3. Assumed redshifts are swept over a common grid and repeatedly labelled as assumptions (`section-5-data-analysis.tex:12-15,376,676`).
4. Several limitations are stated honestly: r_ph > r_s holds by construction (`section-5:569-578`), the conditional nature of sigma_0 on r_0 (`section-5:775-780`), band-limited entries (`section-5:895`), and the difference between the closed-form and full-spectrum opacity limits (`section-5:385-393`).
5. Solving the opacity condition with the fitted continuum, and not the single power law, is better than common practice.
6. The rest-frame-band version of f_BB is a useful control that many papers omit.
7. My independent recomputation of f_BB from `results.json` reproduces the table values I tested (for example 0.127 for GRB131014A TR2, 0.228 for GRB231129C T90, 0.142-0.143 for its Band+BB alternative). [V]

## 3. Major weaknesses (ranked)

### M1. The selected joint fits fail to describe the LAT data for GRB131014A and GRB231129C [V] [partly K]

Where: Appendix B (PDF pp. 40, 42), Fig. 4 (p. 9), `section-4:51-52,86-121`, everything in section 5 that uses beta or a flux above 10 MeV, and `section-6:34-62` (pp. 30-31).

Evidence 1, from the paper's own LAT likelihood analysis (`LAT_analysis/lat_photons.csv`, 0.1-100 GeV photon flux) against the integral of the selected model over the same band.

| Burst, episode | TS | N(LAT) | gtlike flux / selected model | gtlike flux / plain Band (no BB) |
|---|---|---|---|---|
| 131014A T90 | 137 | 10 | 4.7 | 1.0 |
| 131014A EX0 | 89 | 7 | 5.1 | 1.4 |
| 131014A TR1 | 96 | 7 | 5.5 | 1.8 |
| 131014A TR2 | 40 | 3 | 15.7 | 1.1 |
| 131014A EX1 | 56 | 5 | 5.2 | 1.4 |
| 231129C T90 | 118 | 11 | 1.7e4 | 4.0 |
| 231129C TR2 | 98 | 8 | 8.2 | 6.1 |
| 231129C EX1 | 120 | 10 | 7.7 | 4.7 |
| 231129C EX0 | 9 | 3 | 24 (insecure) | 0.3 |
| 231129C TR1 | 10 | 3 | 1.6e3 (insecure) | 1.5 |

For comparison, all GRB080916C selected models agree with gtlike to within a factor of about 1.6.

Evidence 2, from the stored RMFIT files.
The deconvolved LAT points exceed the folded model by the same sort of factors.
Normalised by the stored errors, the LAT residuals are 356 for 11 bins (131014A T90, Band+BB) and 1360 for 9 bins (231129C T90, SBPL+BB).
SBPL+BB with beta = -4.44 predicts essentially no photon above 100 MeV in a burst with 11 LAT photons and TS = 118.

Evidence 3: the model that does fit is discarded.
Band+PL+BB reproduces the LAT points (231129C T90: residual 2 for 9 bins) and improves on the selected model by Delta C = 97.7 (231129C T90), 69.6 (TR2), 61.7 (EX1) and 36.6 (131014A T90, over Band+BB).
These exceed the paper's own thresholds.
They are rejected as UNSAFE, in the cases I inspected mainly because the power-law amplitude, quoted at a 100 keV pivot far below the energies where that component matters, has an error of 390 per cent or more (the index errors are 30-50 per cent in the constrained cases; the Band beta of 231129C TR2 is also unconstrained in that fit).
A bare continuum+PL model without BB was never fitted in `results.json` for any burst, and `BAND_PL.fit`/`SBPL_PL.fit` files exist only for GRB080916C.

Why it matters.
The C-stat of a joint fit that misses one instrument's data cannot support model selection.
Adding the BB steepens beta (131014A T90: -2.60 to -2.90; 231129C T90 SBPL: -2.88 to -4.44) and thereby makes the LAT agreement much worse.
So the BB detection is bought partly at the expense of the LAT data.
The GBM-only test is then read the wrong way round: Delta C being larger without LAT (46 against 30 for EX1) shows that LAT disfavours the BB solution relative to the plain continuum, not that the concern is closed (`section-6:60-62`).
beta, f_BB, the 10 keV-10 GeV thermal fraction and L_gamma (section 5.7), the target spectrum in section 5.4 and Fig. 4 all inherit this.
For example, f_BB of 231129C T90 moves from 0.23 in the selected model to 0.17 in Band+PL+BB, which fits the LAT points.
The photon of 1.2 GeV used for the 131014A opacity limits lies where the selected model has almost no flux, so the co-spatial assumption of Limit A is not supported.

Note on the project record: the beta against LAT-index tension is recorded and was closed without a text change, on the argument that beta need not describe a separate high-energy component.
That argument does not apply to a joint likelihood: the LAT counts are in the fit, so the total model has to describe them.
I found no record of the flux deficit itself.

Fix (new analysis).
Fit BASE+PL and BASE+PL+BB for every episode, with the PL pivot near the pivot energy of the LAT data (or with the PL tied to the gtlike index), and judge SAFE on well-defined quantities.
Show count spectra with residuals for every selected model.
Re-derive all downstream quantities.
Rewrite the GBM-only paragraph.

### M2. The thermal results depend on the reference continuum and on uncalibrated thresholds [V]

Where: `section-4:22-29` (rule), `section-4:30-38` (explanation, Protassov caveat and kT cut all commented out), `section-4:86-121`, `section-5:489-521`, Tables 8-9, 17-20.

The continuum is chosen first among the BASE models and the BB is then tested only on that continuum.
In several episodes Band and SBPL differ by a few units before the BB and reverse order after it; in others the BB gain differs greatly between the two.
All entries below are SAFE fits taken from your own tables.

| Episode | Selected (C) | Alternative (C) | Consequence |
|---|---|---|---|
| 080916C TR3 | SBPL (697.0) | Band+BB (675.4) | 36.5 over Band (**passes** 28.74); 21.6 over the selected SBPL |
| 140206B T90 | Band (1465.8) | SBPL+BB (1457.0) | 64.5 over SBPL (passes); 8.8 over Band |
| 140206B TR2 | Band (480.3) | SBPL+BB (463.1) | 32.8 over SBPL (passes); 17.3 over Band |
| 140206B TR4 | Band (617.8) | SBPL+BB (590.8) | 30.2 over SBPL, 27.0 over Band; kT = 5.1 keV |
| 131014A TR2 | SBPL+BB (704.6) | Band+BB (678.5) | alternative better by 26.2 |
| 131014A EX1 | Band+BB (738.4) | SBPL+BB (715.8) | alternative better by 22.6, kT = 9.7 keV |
| 231129C T90, TR1, EX0 | SBPL+BB | Band+BB | alternative better by 19.0, 9.0, 7.6 |

To be fair to the present rule: comparing the best BB composite with the best continuum would not add detections in the first four rows.
The point is that the measured significance of the BB is degenerate with the assumed curvature of the continuum, so presence against absence is much less secure than the text implies.

Consequences.

- "The BB is confined to the earliest episodes" (GRB080916C, GRB140206B) is convention dependent. With Band as reference, GRB080916C TR3 has a detected BB with kT = 52 keV and f_BB of about 0.10, higher than in T90, EX0 or TR1. SBPL is preferred over Band by 15 units there, so this is not proof of a BB, but it is not evidence of absence either.
- GRB131014A EX1 is a threshold detection (30.4) while a different, better-fitting solution at kT = 9.7 keV exists in the same data.
- The continuum choice moves f_BB by about 3-6 times the quoted errors: 0.072 to 0.092 (131014A TR1), 0.079 to 0.099 (131014A T90), 0.228 to 0.143 (231129C T90), 0.247 to 0.196 (231129C TR1).
- The "70 per cent" excess of 131014A TR2 mixes two continua. With Band throughout it is about 60 per cent, with SBPL throughout about 30-40 per cent.
- The sensitivity test is done only for GRB231129C (`section-5:509-511`), and the ratio rho of `eq:fbb_ratio` is not recomputed under it (it becomes about 2.1-3.9).
- Under the paper's own rule GRB080916C TR1 passes by 0.19 units (28.93) and EX0 by 1.8 units (the gains are 30-38 with SBPL+BB). These carry two of the three measured-redshift Gamma and r_ph values. Calling this a "clear BB detection" (`section-6:20`) is not justified.
- The thresholds are uncalibrated. The BB normalisation is on a parameter boundary, and the caveat that said so is commented out [K].
- The Delta k = 4 threshold is wrong. The two-sided 5 sigma value of chi-square with 4 degrees of freedom is 34.56, not 36.86 (`section-4:28`). `src/grb_research/grb_utils.py` quotes 36.86 in a docstring, but its own formula gives 34.55. I found no selection that changes.
- Appendix C and Table 21 use a "partner" fit for GRB140206B TR4 with kT = 4.97 keV, below the 10 keV edge of the data, and derive 1+sigma_0 = 1.1-24 from it. The kT cut that would have removed it was commented out; restored on 2026-12-11 at 10 keV, worded as "not accepted as blackbody detections", so the partner row (a non-selected model) is still in the appendix table. **Done 2026-12-11:** the TR4 partner row is dropped from the appendix table (table generator filter, `KT_MIN_KEV = 10`; the appendix text names it).

Fix (new analysis plus text).
Either compare all composite models of equal complexity (or use BIC with all bases), or report every thermal quantity under both continua and quote the spread as a systematic.
Calibrate Delta C by simulation at least for the marginal cases.
State and apply a physical kT range.

### M3. Headline conclusions contradict the paper's own tables [V]

1. `main.tex:73` (p. 38) says that in GRB131014A **and GRB231129C** "the thermal component persists across every episode". This is false: GRB231129C TR2 and EX1 are best fit by SBPL without a BB.
2. `section-7:11` says that in both bursts the component "is present across most time-resolved intervals". For GRB231129C it is one of two TR intervals.
3. `section-6:8` calls GRB231129C "persistent" and GRB080916C "confined to the earliest episodes". Both have exactly the same pattern: T90, EX0, TR1. "In every episode in which a blackbody is detected" is circular. **Done 2026-12-11 (V-041):** GRB231129C is now "thermally strong" but "confined to its first episodes (T90, EX0 and TR1)"; only GRB131014A is called persistent.
4. "13 BB episodes" counts overlapping intervals. Only 5 of 15 time-resolved intervals have a BB (080916C TR1; 131014A TR1, TR2; 140206B TR1; 231129C TR1).
5. "Its detection requires time-resolved analysis" (`abstract:17`, `section-6:73-75`, `section-7:16-18,51-53`) is not supported. Three of four bursts already show the BB in T90. GRB080916C, the example given, is one of them. Only GRB140206B supports the statement. **Done 2026-12-11 (V-041):** the abstract and `s6`/`s7` now say time resolution locates the emission (GRB080916C) and is needed to detect it only in GRB140206B.
6. "Confined to the first two emission episodes" (`section-6:73`, `section-7:16`): EX0 contains TR1, so this is one emission episode. **Done 2026-12-11 (V-041):** now "the first time-resolved episode, TR1, and its extension, EX0".
7. "Cooling and expanding photosphere" (`section-6:16`, `section-7:10`): no temperature is measured in the selected late-time models. The stored BB-bearing fits of TR2 and TR3 give kT = 45-52 keV, not lower than the early 40-44 keV. **Done 2026-12-11 (V-041):** now "compatible with a photosphere becoming optically thin", with the detected temperatures "from nested intervals ... do not allow a cooling trend to be tested".
8. "Absent", "disappearance" and "intermittent" (`section-6:64-71`, `section-7:13-14,37-38,53`) are non-detections without upper limits. SAFE partners with Delta C = 21-25 exist (Table 21). **Done in wording 2026-12-11 (V-041):** "not detected above threshold"; for GRB140206B the alternatives are an early-thin photosphere, dissipation broadening, or a thermal fraction below threshold in the later episodes (TR2 and TR3 are at least as bright as TR1). Real upper limits are still missing (open item in `REVIEW_FINDINGS.md` §4).
9. `section-1:62` says non-thermal models "dominate" the best fits. The split is exactly 13 to 13.
10. The inference that intermittency implies a dissipation efficiency varying on pulse timescales (`section-6:71`, `section-7:53`) does not follow from any measurement in the paper. **Softened 2026-12-11 (V-041):** "may indicate ... although a non-detection can also reflect a lower signal-to-noise".

Fix: derive f_BB upper limits for all non-detections (new analysis), then rewrite the claims.
Suggested replacement for items 1-3:

```latex
In \grbthirteentenfourteenA\ a blackbody is part of the best-fit model in every episode.
In \grbtwentythreeeleventwentynineC\ and \grbzeroeightzeroninesixteenC\ it is part of the best-fit model in \tnty, EX0 and TR1 only.
In \grbfourteenzerotwozerosixB\ it is part of the best-fit model in EX0 and TR1 only.
```

### M4. Factual errors and literature positioning [V unless tagged]

**(a) The redshift of GRB080916C is photometric.**
z = 4.35 +/- 0.15 comes from GROND multi-band photometry (Greiner et al. 2009; Abdo et al. 2009 state "GROND determined the redshift ... z = 4.35 +/- 0.15").
The paper calls it spectroscopic at `section-2:11` ("through spectroscopic observations"), `abstract:11`, `section-5:12,196,478`, in several generated captions (Tables 8, 10, 11, 13, 15) and in figure captions.
It also underlies the "only measured redshift" logic.
Fix (text plus a small calculation): rename everywhere, quote the uncertainty and propagate it.

```latex
The redshift of \grbzeroeightzeroninesixteenC, $z=4.35\pm0.15$, is a photometric redshift obtained from multi-band GROND observations of its afterglow~\citep{Greiner2009RedshiftAfterglow080916C}.
```

**(b) Guiriec et al. (2015) is reported as saying the opposite of what it says** (`section-6:22`, PDF p. 30) [K: the note on weakness 8 repeats the same reading].
The PDF in `Literature Review/` reports for GRB080916C that Band+BB improves on Band by 74 C-stat units for 2 dof in the time-integrated GBM data, and that C+BB+PL is the globally preferred model, tested with simulations.
Its Table A3 gives Band 618 and Band+BB 569 for 7.5-71 s (kT = 45.5 keV).
Its fine-time analysis follows the BB to 71 s.
This is not a "weak preference in some spectra", and it contradicts rather than supports confinement to the early episodes.
Their comparisons use Band or Comptonized continua, not SBPL, and this agrees with the Band-reference result for TR3 in M2.
Fix: rewrite the paragraph and explain the disagreement (new analysis from M2 will help).

**(c) Burst-specific prior work is missing.**
- Guiriec et al. 2015, ApJ 814, 10 (arXiv:1507.06976): a whole paper on the thermal component of GRB131014A, reporting an unusually strong thermal component, a purely thermal first 0.16 s, and a redshift estimate of about 1.55 (abstract checked).
- Chen, Zhu, Peng & Zhang 2024, ApJ 972, 132: "GRB 231129C: Another Thermal Emission Dominated Gamma-Ray Burst" (title and findings from web search summaries; I did not read the paper). Its claim of thermal dominance conflicts with f_BB of about 0.2.
- Li 2019, ApJS 242, 16: reportedly includes a time-resolved analysis of GRB140206B with a thermal component only at the start [S: from a secondary source; please check].
These must be cited and compared. They also determine what is new here.

**(d) Methodological citations do not support the statements.**
- 28.74 is attributed to Gruber et al. (2014) and Fana Dirirsa et al. (2019) (`section-1:61`, `section-4:28`). Dirirsa et al. require Delta C > 25. Gruber et al. fit only PL, Comptonized, Band and SBPL, with simulation-based criteria.
- "Nine C-stat units per parameter" and the selection procedure are cited to Nava et al. (2012) (`abstract:6`, `section-4:22`), a paper on Swift spectral-energy correlations.
- The Band against SBPL rule is cited to `Gruber2011GCN12221` (`section-4:24`), a GCN circular on GRB 110731A.
- The SAFE definition (40 per cent relative error on every parameter, `section-4:13-17`) is not the Kaneko et al. (2006) criterion, which, as summarised by Gruber et al. (2014), uses absolute limits on the indices (0.4 and 1.0) and relative limits elsewhere. State it as your own variant. A relative error on an index near zero is ill-defined.
- The `PeerMR2006` key holds Giannios (2006), so the text prints "Rees & Meszaros (2005) and Giannios (2006)" for what was probably meant to be Pe'er, Meszaros & Rees (2006) (`section-1:22`).
- The PROMPT non-detection is cited to the ASIM circular (`section-2:43`), which does not mention PROMPT or a limiting magnitude.
- Rees & Meszaros (2005) is cited for magnetisation suppressing the photospheric peak (`section-6:67`) [S: that is a dissipative-photosphere paper].
- `section-7:21` cites Ajello et al. (2019) for tighter time-resolved Lorentz-factor limits on this burst [S: please verify].

**(e) General literature that a referee will expect** [V: not cited in the compiled text].
Opacity: Granot et al. (2008) and Hascoet et al. (2012) show that time-dependent or two-zone treatments lower Gamma_min by a factor of about 2-3.
Pass 8 high-energy photons: Atwood et al. (2013) for the 27 GeV photon.
Statistics: Protassov et al. (2002).
Time-resolved correlations: Ghirlanda et al. (2010).
Also relevant: Pe'er et al. (2012), Iyyani et al. (2013), Acuner et al. (2020), and minimum-variability-timescale work such as Golkhou & Butler (2014).

### M5. Goodness of fit and data reduction are not demonstrated [V numbers, S cause]

C-stat/DOF of the selected models rises with interval length.
GRB080916C: 1.19 (TR1, 3.6 s), 1.33 (TR2, 10 s), 1.91 (TR3, 40 s), 2.46 (T90, 63 s).
GRB140206B: 1.14 (EX0, 7 s), 1.76 (TR4, 33 s), 2.45 (TR5, 40 s), 4.16 (T90, 147 s; 1465.8/352).
A value of 4 is not an acceptable description of the data, and Delta C thresholds mean little there.
For GRB080916C, Dirirsa et al. obtain 536/362 with n3+n4+b0+LAT and Band+BB over 0-66 s, against 897.6/363 here for 1.28-64.3 s.
Guiriec et al. (2015) obtain 569/471 for 7.5-71 s.
The analyses differ in detail, but the size of the gap needs an explanation.
I suspect the background model of the long intervals, but did not establish it.

The method section omits or misstates:
- The NaI iodine K-edge channels (about 29-41 keV) are excluded in the fit files but not mentioned.
- The LAT channels in every fit I inspected stop at the bin holding the highest-energy photon (for example 126 MeV for 140206B TR2, 1.26 GeV for 131014A). The fits therefore do not span "10 keV to 100 GeV" (`abstract:3`, `section-3:4`), and the empty higher channels, which would limit the model from above, are not in the likelihood. This can bias beta and any added PL; for 140206B TR2 the selected Band predicts about 13 times the gtlike 0.1-100 GeV flux.
- How the LAT spectra, responses and background were made for RMFIT, whether effective-area corrections were applied, the data type (TTE), and which background intervals were used.
- How the TR bins were defined. "Physical light curve structure" (`section-1:48`) is not a method, and the text never says Bayesian blocks, with which settings. The EX intervals look chosen afterwards.

Fix: add the description (text), include the full LAT range or upper limits, investigate the background, and show residual plots (new analysis).

### M6. Opacity limits and the comparison with the thermal Gamma [V] [pulse choice K]

Where: `section-5:281-289,308-317,620-632,654`, `section-6:23-27`, `section-7:20-23`.

- The pulse that sets t_v is the latest onset above 1 per cent of its peak, not the pulse that produces the flux. From the Norris CSVs, the chosen pulse carries about 8 per cent of the model flux at the photon arrival for 080916C TR2, 7 and 14 per cent for 131014A TR2 and EX1, 30, 16 and 17 per cent for 140206B TR2-TR4, and 10 per cent for 231129C EX0/TR1.
- The optical depth then combines that short t_v with the flux of the whole episode. This is inconsistent and raises Gamma_min. It cannot be called conservative.
- The project notes (`lorentz_factor.md` section 21) give 741 to 447 for 080916C TR2 under a largest-flux rule, and reductions of 18-25 per cent for 140206B. The paper says only that t_v "would change". The statement that TR2 reaches a value comparable with Abdo et al. (`section-6:26`, `section-7:21`) rests on this choice.
- `section-7:20` says t_v is used "where the light curve resolves a single dominant pulse". That is not the rule applied.
- The rule in `section-5:281-283` is also incomplete. `load_norris_tv()` additionally requires the assigned pulse to be one of the episode's own candidate rows, otherwise the duration is used. Under the rule as written, 140206B EX0 and TR1 would take pulse 2 (7.1 s), yet the paper says no pulse timescale exists for them.
- `section-5:373` says Limit B is unaffected by an insecure photon association because it does not use the photon. Its t_v is still selected by that photon's arrival time.
- The Abdo et al. argument is a non sequitur (`section-6:23-25`). The thermal Gamma of TR1 (861) lies below their limit of 887 in an overlapping bin. Our longer t_v explains why **our limit** is lower, not why the **thermal value** is below theirs. Either Y > 1 by a small factor, or one of the assumptions differs. Say which.
- "Thermal Gamma exceeds the limit" is a weak test when several limits rest on durations or on t_v of several seconds (up to 63 s for GRB080916C T90, which sets the lowest quoted ratio). Drop "non-trivial check" (`section-5:629`).
- For GRB080916C, TR4, TR5 and EX1 are left out by a 1 GeV cut that is waived for EX0 and TR1 and not applied to the other bursts (`section-5:346,372`).

Fix: quote both pulse rules as a range, match flux to pulse, tabulate all episodes (new calculation), and revise the text.

### M7. The outflow-composition section does not constrain composition [V]

Where: section 5.7 (pp. 23-29), `section-6:77-93`, `abstract:13-15`.

**Zhang & Pe'er bound.**
- R_0 = c t_v/(1+z) with pulse widths or whole durations gives R_0 from about 2e9 cm (080916C TR2) to 9e10 cm (TR3) and 2.2e12 cm (140206B T90 at z = 1).
  These are 1e2-1e5 times the r_0 derived for the same bursts in section 5.6, and in the last case larger than the photospheric radii quoted for that burst.
  The bound is controlled by this assumption.
- The abstract and conclusions quote "19-63" and "1.1-25". The values 63 (TR3) and 1.1 (TR5) are band-limited entries which `section-5:895` says "should not be read as measurements". With the 1 keV test band stored in the CSV, 140206B T90 at z = 1 changes from 1.7 to 67.
- **Pipeline inconsistency.** Table 15 marks 080916C TR4, EX1 and TR5 as having no pulse-based t_v and uses durations (4.2, 8.4, 4.7 s). `section-5:308` says that the only such cases are the T90 intervals and EX0, TR1, TR5 of **140206B**. `norris_fit_results_GRB080916C.csv` contains accepted pulse fits for TR4 (1.19 s) and EX1 (1.60 s). The fallback arises because `zhang_peer_suppression.py` reads t_v from `lorentz_results.csv`, which omits the episodes cut at 1 GeV; its comment "No LAT photon" is wrong, since Table 16 lists LAT photons for these episodes. TR5 falls back for a different reason, an unstated code condition (see M6). `REVIEW_CONSISTENCY.md` A1 reports a re-run giving 16.5 for TR4 (published 44.0) and 18.5 for EX1 (38.7), which I did not repeat.

**Gao & Zhang inversion.**
- Table 13 and the abstract report 1+sigma_0 down to 0.45, that is negative sigma_0. These values are unphysical and should be written as "consistent with sigma_0 = 0 (r_0 below threshold)".
- The result is r_0^(2/3) times observables, with r_0 free over decades, so it is not a measurement. The text says so, but then draws conclusions from r_0 = 1e8 cm.
- `section-6:82` ("a magnetised outflow is required only if r_0 is as large as 1e8 cm") contradicts `section-6:80` ("any larger r_0 [than 3e6 cm] requires sigma_0 > 0").
- Section 5.6 assumes a pure fireball to get Gamma, r_0 and r_ph, while the discussion argues for sigma of order 10 or more in GRB080916C (`section-6:82-87`). If the flow is magnetised, the section 5.6 values do not apply as they stand, and the paper should say which description it adopts.
- The thresholds of about 3e6 cm are comparable to or smaller than the innermost stable orbit of a stellar-mass black hole. This is itself an argument against the pure fireball and deserves discussion (Guiriec et al. 2011 make it).

Fix: use a defensible variability timescale (millisecond to sub-second, with its own measurement), fix the fallback, remove band-limited values from summaries, and consider cutting section 5.7 to a short paragraph or an appendix.

### M8. The physical reading of the hard indices is wrong [V]

Where: `section-4:116,121`, `section-6:30-32`, `section-7:44-45`.

- GRB131014A (alpha = -0.24 to -0.42 in T90, EX0, TR1) and GRB231129C (alpha about -0.48 to -0.50 in EX0 and TR1; Band-only +0.16 to +0.18) are not "close to the line of death". They are well harder than -2/3, most by many sigma. Only a few intervals (131014A TR2 and EX1, 231129C T90) lie near it.
- A synchrotron spectrum with an extra cooling break (2SBPL) does not exceed -2/3 below the break, so it is not an obvious alternative explanation for these episodes. Those studies address spectra with softer single-Band indices.
- The consequence is stronger than the paper states: the continuum called "non-thermal" is itself incompatible with optically thin synchrotron. The split into "thermal BB" plus "non-thermal remainder", f_BB and the use of Pe'er et al. all need this caveat.
- `section-5:73-76` (higher index) is speculation. The "shoulder" explanation has no mechanism for beta, and the trend described is not seen in several intervals (140206B TR4, 131014A TR2).

Fix: text; ideally test a non-dissipative or multicolour photosphere for these episodes (new analysis).

### M9. The Amati analysis is not informative as presented [V]

Where: `section-5:169-189`, Fig. 8.

- The relation is for burst-integrated E_iso and E_p. Applying it to TR and EX slices, whose E_iso scales with the chosen duration (`section-5:144`), is not a test of it. A justification recorded in the project notes (Basak & Rao 2012; Ghirlanda et al. 2010) is not in the current text [K].
- The band half-width (0.60 dex) is the mean of sigma_y over the **plotted axis range**. Ending the range at 10 MeV gives 0.53 dex and moves GRB140206B EX0 at z = 2 outside 2 sigma. A scientific classification must not depend on axis limits. Use sigma_y(x) at each point, with the k-m covariance if available.
- A 2 sigma band of +/-1.2 dex (a factor of 16) over a free redshift cannot discriminate.
- The GRB140206B "outliers" EX0 and TR1 are created by the BB model: E_p moves from 0.94 to 2.39 MeV and from 0.79 to 2.17 MeV between Band and Band+BB. Say so.

Fix: restrict the test to T90, show Band-only positions as well, and shorten (text and replot).

## 4. Minor weaknesses

| # | Location | Issue | Fix |
|---|---|---|---|
| m1 | `section-7:25` (p. 33) | Ratios "1.1 to 3.6" and "2.7 to 9.5" disagree with `section-5:647-649` (1.1-3.0, 2.7-9.4). The CSVs give 1.12-2.99 and 2.71-9.39, so section 7 is stale. [V][K] | Text. |
| m2 | `section-4:79` | GRB080916C T90 peak "near 300 keV". E_p is about 1.0 MeV (Table 3, Fig. 5); 272 keV is the break energy of the SBPL without BB. [V] | "near 1 MeV". |
| m3 | `section-4:88-89` (p. 8) | Sentence fragment "Across all the time-resolved and excess emission episodes." [V] | Join with the next sentence. |
| m4 | `section-3:14` (p. 4) | Background polynomial order prints as "1 degree to 4 degrees". [V] | "of order 1-4". |
| m5 | `section-5:123-124` (p. 12) | Prints "Eisovalues". [V] | `\eiso\ values`. |
| m6 | `appendices/table_*_large.tex` header (line 35 for 080916C) | BB amplitude units are given as ph cm^-2 s^-1 keV^-1. With `eq:phi_bb` they are keV^-3. [V] | Change the generator. |
| m7 | Appendix B tables | Rows are "Episode I-VI"; the rest of the paper uses TR1-TR6. [V] | Use TR labels. |
| m8 | `abstract.tex:1`, p. 1 | Abstract is numbered "1 Abstract". Affiliations and corresponding author are commented out; no data-availability or software statement. [V] | Use the journal class. |
| m9 | Figs. 1-2 (pp. 6-7) | Unreadable at print size; the >1 GeV panels of 140206B and 231129C are empty with a -0.05 to 0.05 axis. [V] | Drop empty panels, enlarge. |
| m10 | Figs. 3, 5-8, 10-12, 15 | Legends and ticks illegible at column width; legend markers sit inside error-bar boxes. [V] | Full width, larger fonts. |
| m11 | Tables 4, 6, 7, 17-20 (pp. 12, 17, 39-42) | Roughly 4-pt type. Too many digits in Table 4. [V] | Landscape or split; round. |
| m12 | Main text | No table gives, for all 26 episodes, the selected model together with kT and the Delta C of the BB step. Which episodes need a BB, and how strongly, has to be reconstructed from the grey rows of Appendix B. [V] | Add it to section 4. |
| m13 | Fig. 8 caption | Shaded levels and dashed redshift loci are not identified. [V] | State them. |
| m14 | `section-1:46-50` | Criterion (i), "sufficient LAT statistics for time-resolved analysis", sits poorly with only 3-10 photons per episode in two of the bursts and with TS < 25 intervals; no fluence threshold is given. Why these four of the many bright LAT bursts? [V] | Quantify the selection and its biases. |
| m15 | `section-3:119` | The 231129C ROI crosses the 100-degree zenith cut; the effect is not stated. [V][K] | State or correct. |
| m16 | Norris fits | No goodness of fit or rule for the number of pulses; t_v errors of 0.4 per cent (131014A) look too small for overlapping pulses. [S] | Add fit quality and systematic error. |
| m17 | `table 16` against the 231129C fit files | The fitted LAT channels reach 200 MeV in EX0/TR1 while the listed maximum is 122.9 MeV; the notes mention a 169 MeV photon with P = 0.97 in another photon list. [K] | Reconcile the photon lists. |
| m18 | Paper structure | Section 2 is mostly GCN narrative; section 5 holds most methods and results (about 17 figures and 22 tables in the paper). | Shorten; move formulae and secondary tables to appendices; rename "Physics Calculations". |
| m19 | `section-5:818-828` and Table 12 | eta, r_ph and Gamma_ph from the inversion are defined and eta is quoted (`section-5:830`) but never tabulated. [V] | Tabulate or remove. |
| m20 | `section-5:510` (p. 20) | The Band+BB range 0.14-0.19 is called overlapping with the SBPL+BB range 0.206-0.246. The two do not overlap. [V][K] | "lower than, and not overlapping". |
| m21 | `section-6:54` (p. 31) | Caption says the joint fit is gold; it is red in the figure. [V][K] | Text. |
| m22 | `section-5:594` (p. 21) | Caption says left, middle, right; the figure is a 2 x 2 grid. [V][K] | Text. |
| m23 | `section-5:197`, Fig. 8 | Caption promises 1 sigma error bars on both axes; only E_i,p bars are visible. [V][K] | Plot E_iso errors or say so. |
| m24 | `section-4:75`, Fig. 4 | SEDs are said to reach 100 GeV; the figure ends at 10 GeV. [V][K] | "10 GeV". |
| m25 | `section-6:36` | 27-44 keV to 100 MeV is a factor of 2300-3700, not "roughly four orders of magnitude". [V][K] | "more than three orders". |

## 5. Likely referee questions

1. Plot the count spectra and residuals of GRB131014A T90 and GRB231129C T90. How can the selected models be reconciled with TS > 100 LAT detections?
2. What happens to every BB detection if Band+PL or SBPL+PL is fitted, with and without BB?
3. Why is GRB080916C TR3 not a thermal episode when Band+BB passes your threshold over Band, and Guiriec et al. (2015) find a significant BB over 7.5-71 s?
4. Why is C-stat/DOF 4.2 for GRB140206B T90, and 2.5 for GRB080916C T90 against about 1.5 in the literature?
5. What is the false-positive rate of Delta C >= 28.74 for these data, from simulations?
6. Why do BB temperatures stay in 27-59 keV; do detector effects (K-edge, effective area, NaI/BGO normalisation) change them? A 40 keV threshold test exists in the project but is not reported [K]; it should be, since kT moves in that test.
7. What upper limits on f_BB apply to the non-detections?
8. Which variability timescale do you defend physically, and what are Gamma_min and sigma_min with it?
9. How does your result for GRB131014A compare with Guiriec et al. (2015), and for GRB231129C with Chen et al. (2024)?
10. What conclusion of this paper would change if the sample were chosen differently?

## 6. Verified against suspected

**Verified by direct inspection or my own calculation.**
LAT flux deficit and residuals (M1); C-stat comparisons and Delta C values (M2); alternative-continuum f_BB; the 34.56 threshold; pattern counts (M3); photometric redshift (Abdo et al. PDF and web check of Greiner et al.); contents of Guiriec et al. 2015 (ApJ 807), Dirirsa et al., Gruber et al., Zhang & Pe'er, Lithwick & Sari (eqs. for tau-hat and both limits agree with the paper); bib entries; ASIM circular text; pulse flux fractions; R_0 values; band-limited entries; the t_v fallback; section 7 ratios; Amati residuals and band width; K-edge exclusion and LAT channel range in the fit files.
Table values spot-checked and found consistent: Pe'er ratios for GRB080916C, E_iso sums, f_BB ranges and rho, the 0.13-0.37 softening of alpha, Guiriec 2011 radii.

**Suspected or not checked.**
The cause of the high C-stat; how much results will change after refitting; the content of Chen et al. (2024) and Li (2019) beyond summaries; what Ajello et al. (2019) gives for this burst; the Gao & Zhang coefficients of Table 12 (not compared with the source); Norris fit uncertainties; the GCN-based statements in section 2 other than the ASIM one.

## 7. What the project notes already record

| Point | Record | Status there |
|---|---|---|
| beta against LAT index tension (part of M1) | `HISTORIC_PAPER_REVIEW.md` Issue 3; `beta_lat_consistency.md` | closed without text change; flux deficit not recorded |
| No BASE+PL fits (part of M1) | `HANDOFF.md` section 12, item 5 | closed by user decision (non-nested argument) |
| Protassov caveat (M2) | `HANDOFF.md` item 4 | recorded as added; commented out in the current source |
| Guiriec et al. 2015 reading (M4b) | `HISTORIC_PAPER_REVIEW.md` item 8 | closed, with the same reading that I dispute |
| Time-resolved Amati justification (M9) | `HISTORIC_PAPER_REVIEW.md` item 9 | recorded as added; absent from the current source |
| Pulse-selection sensitivity (M6) | `lorentz_factor.md` sections 15 and 21 | rule kept by user decision; numbers not in the paper |
| Section 7 ratios (m1) | `REVIEW_SPELLING.md` item at line 232 | open |
| Band-limited entries (M7) | `outflow_composition.md` | disclosed in section 5.7, still in abstract ranges |
| Duration fallback for 080916C TR4, EX1, TR5 (M7) | `outflow_composition.md` | recorded as "no Norris t_v"; the existing pulse fits for TR4 and EX1 are not noted there |
| 40 keV NaI threshold test | `HISTORIC_PAPER_REVIEW.md` item 7 | kept internal |
| Zenith cut (m15) | `BUGS.md` OBS-11 | deferred |

A second file, `REVIEW_CONSISTENCY.md`, dated 2026-11-27, appeared while this review was being written.
I read it only after forming the findings above.
It reports independently: the fitted LAT channel range (part of M5), the Delta k = 4 value (M2), the TR4/EX1 duration fallback (M7), the section 7 ratios (m1), the 300 keV peak (m2), the `main.tex:73` and "most intervals" statements (M3), the contradiction at `section-6:82` (M7), the BB amplitude units and episode labels (m6, m7).
The unstated pulse-membership condition (M6) and items m20-m25 come from that file, and I checked them before including them.
It also lists points that I did not verify and have not included, among them that the GRB140206B light curve and pulse fit include detector n3 although the text names n0 and n1, and that the pure-fireball r_0 statements hold only for the median episode.
Please read it alongside this report.

I found no record in any of these files of: the LAT flux deficit, the GRB080916C TR3 result under a Band reference, the photometric redshift, the Guiriec et al. (2015) misreading, the missing burst-specific papers, or the identical T90/EX0/TR1 pattern of GRB080916C and GRB231129C.
I searched the older notes by keyword and did not read all of them in full.

## 8. Suggested order of work

1. Settle the data side: background, full LAT range, continuum+PL grid, residual plots (M1, M5).
2. Re-run model selection with a base-independent rule and calibrated thresholds (M2).
3. Regenerate all derived quantities, fix the t_v fallback and decide the pulse rule (M6, M7).
4. Correct the redshift, the literature and the citations (M4); these can be done immediately.
5. Rewrite abstract, discussion and conclusions around what survives, and cut section 5.7 and the Amati material (M3, M7-M9).
