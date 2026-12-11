# Consistency review: manuscript against code, data, tables and figures

Date: 2026-11-27.
Scope: GRB080916C, GRB131014A, GRB140206B, GRB231129C.
Paper paths are relative to `GRBResearchPaper/`; source paths are relative to `GRBResearchWork/`.
Paper state read: HEAD `9f32dd3` plus the uncommitted `main.tex` (all sections enabled).
`CFP` = `codes-for-paper`, `s3`...`s7` = `tex_files/section-3...7-*.tex`.
Check scripts are in the session scratchpad (`.../scratchpad/consistency/check_*.py`); they are temporary.

The generated tables agree with their CSVs.
The problems are in one pipeline input (A1), in prose that disagrees with the data, and in some method statements and captions.

---

## A. Confirmed, high severity

### A1. Stage 2 uses durations where measured t_v exist (GRB080916C TR4 and EX1)

- Paper: `s5:886` ("the episode duration where no pulse measurement is available"), `s5:895-896`; `tex_files/generated/outflow_stage2_table.tex:21-22` (TR4 44.0, EX1 38.7, both daggered) and footnote `:40` ("No pulse-based variability timescale is available").
- Source: `CFP/variability_analysis/norris_fit_results_GRB080916C.csv` has TR4 t_v = 1.192 s (pulse 5, `mc_kept_fraction` 0.53, passes the 0.5 gate) and EX1 t_v = 1.599 s (pulse 6, 0.86).
- Cause: `CFP/outflow_composition/zhang_peer_suppression.py:327` and `:373-377` read t_v only from `lorentz_results.csv`. `lorentz_factor.py:595-601` drops TR4, EX1 and TR5 from that CSV (1 GeV photon floor), so stage 2 falls back to the duration. The comment "No LAT photon, hence no Norris t_v" is false. `outflow_composition.md` section 6.1 repeats it.
- Check: `load_norris_tv()` returns 1.192 and 1.599 s, with both pulses assigned by the paper's own rule. Re-running `suppression_bound()` (no files written, own random stream) gives:

| episode | t_v used / measured [s] | 1+sigma_min published / with measured t_v | edge-limited |
|---|---|---|---|
| TR4 | 4.22 / 1.19 | 44.0 / 16.5 (-4.9 +5.3) | 26% / 0% |
| EX1 | 8.38 / 1.60 | 38.7 / 18.5 (-3.1 +3.6) | yes / no |

- TR5 is a legitimate duration fallback under the code rule (see B8).
- Affected statements: "19-63" (`abstract.tex:15`, `s5:894`, `s6:86`, `s7:29`) becomes about 16-63; "seventeen of forty-five" (`s5:895`, `s6:91`, `s7:29`) becomes 16; "five episodes that use the duration" (`s5:896`, `s6:91`) becomes 3; the 0.19-0.60 factors "for the three episodes of GRB080916C" (`s5:896`) would apply to TR5 only.
- Fix: take t_v from the Norris loader (not the photon-floor-filtered CSV); rerun `zhang_peer_suppression.py`, `tv_sensitivity_stage2.py`, `tables/stage2_to_latex.py` (and the stage 2 figure and snapshot scripts); update the text.

### A2. Conclusions quote stale thermal-to-opacity ratios

- Paper: `s7:25` "exceeds Limit A by factors of 1.1 to 3.6 and Limit B by 2.7 to 9.5"; for the measured-t_v six "1.1 to 2.9 and 2.7 to 6.1".
- Source: `pe_er_photosphere.csv` / `lorentz_results*_unknown_z.csv`: 1.12-2.99 and 2.71-9.39. `s5:646-651` correctly says 1.1-3.0 and 2.7-9.4.
- Likely stale from the closed-form limits (2.99 x 1.195 = 3.6). The six-episode numbers are correct.
- Fix: "1.1 to 3.0 ... 2.7 to 9.4".

### A3. Wrong spectral peak for GRB080916C T90

- Paper: `s4:79` "joint SBPL+BB model, with a spectral peak near 300 keV".
- Source: `CFP/model_parameters/peak_energy.csv` row `GRB080916C,T90`: E_p = 1006 keV (+150 -162); `amati_relationship.csv` E_i,p = 5.38 MeV (/5.35 = 1.006 MeV); break energy 702 keV (`appendices/table_080916C_large.tex`, T90 SBPL+BB row). 272 keV is the break of SBPL without BB.
- Check: independent evaluation of the best-fit model puts the nu F_nu maximum at 1005 keV.
- Fix: "near 1 MeV".

### A4. Appendix introduction: blackbody does not persist in every GRB231129C episode

- Paper: `main.tex:73` "In GRB131014A and GRB231129C the thermal component persists across every episode".
- Source: `results.json` and `appendices/table_231129C_large.tex`: TR2 and EX1 have BEST = SBPL (no BB). This also contradicts `s4:118-119`.
- Fix: say this of GRB131014A only.

### A5. BAND+BB sensitivity ranges do not overlap the SBPL+BB ranges

- Paper: `s5:510` "f_BB ~ 0.14-0.19 ... rest 0.14-0.20, narrower than but overlapping the SBPL+BB-based range".
- Source: `CFP/bb_fraction/bb_model_sensitivity.csv`: medians 0.142-0.195 (rest 0.144-0.196). SBPL+BB: 0.206-0.246. They do not overlap, and the BAND+BB range is wider (0.053 against 0.041).
- Fix: "lower than, and not overlapping, the SBPL+BB range".

---

## B. Confirmed, medium severity

### B1. LAT data are not fitted up to 100 GeV

- Paper: `abstract.tex:3` "fitting over the 10 keV-100 GeV energy range"; also `s3:4`.
- Source: LAT row of `FIT_INT`/`FITCHAN` in every `GRB*/Ep*/*.fit`: fits start at 100 MeV and stop at the top of the channel containing the highest photon.

| burst | upper LAT fit edge by episode |
|---|---|
| GRB080916C | T90, TR3: 31.6 GeV; TR2: 2.5 GeV; EX1: 1.0 GeV; TR4: 501 MeV; TR5: 398 MeV; EX0, TR1: 316 MeV |
| GRB131014A | all: 1.26 GeV |
| GRB140206B | T90, TR3: 794 MeV; TR4, TR6: 631; TR5: 316; EX0, TR1: 251; TR2: 126 MeV |
| GRB231129C | T90, TR2, EX1: 794 MeV; EX0, TR1: 200 MeV |

- Check: headers read with astropy; dof differences match the channel counts (GRB140206B T90 352 with 9 LAT channels, TR2 344 with 1). The event selection itself is 100 MeV-100 GeV (DSVAL keywords of `CFP/variability_analysis/*_lat.fits`), which may be what was meant.
- Knock-on: `s5:902` and `ENERGY_BANDS.md` say only ~40-100 MeV is unconstrained; above the edges listed, the fit also has no LAT bins, including no zero-count bins.
- Fix: decide whether this channel selection is intended; state the fitted ranges.

### B2. SED energy range

- Paper: `s4:75` SEDs "over the energy range 10 keV to 100 GeV".
- Source: `images/section4/butterfly_all.png` spans 10^1-10^7 keV; `src/grb_research/grb_calculations.py:451` `np.logspace(1, 7, ...)`. This is 10 keV-10 GeV.
- Fix: "10 GeV".

### B3. Delta k = 4 threshold is not the stated 5 sigma value

- Paper: `s4:26-28`: 5 sigma under Delta C ~ chi^2(Delta k); 28.74 (k=2) and 36.86 (k=4).
- Source/check: `scipy chi2.ppf(1-2*norm.sf(5), k)` gives 28.74 (k=2) and **34.56** (k=4). `grb_utils.py:620-621` docstring wrongly claims 36.86; `safe_good_best.py:151` hardcodes it.
- Effect: BEST selection is unchanged for all 26 episodes (closest SAFE case: GRB080916C TR3 SBPL+PL+BB, Delta C = 32.99).
- Fix: use 34.56, or state that 36.86 is an adopted literature value with a different significance (check the cited papers).

### B4. "Pure-fireball r0" statements hold only for the median episode

- Paper: `s5:781` threshold "at which the inversion returns sigma_0 ~ 0"; `s6:80` "At the pure-fireball r0 of each burst ... no magnetisation is needed"; `s7:28` threshold "below which no magnetisation is required".
- Source: `gao_zhang_inversion.csv`, `r0_set=project_anchor`, multiplier 1. 1+sigma_0 at threshold: GRB080916C T90 1.37 (+0.20 -0.18), EX0 0.85, TR1 0.99; GRB131014A T90 0.75, EX0 1.16, TR1 1.03, EX1 0.98, TR2 0.33; GRB140206B EX0 1.14, TR1 0.87; GRB231129C 0.98, 1.01, 0.78.
- `s5:799-801` correctly defines the threshold as a median.
- Fix: "for the median blackbody episode"; quote the per-episode spread.

### B5. Self-contradiction in the discussion

- Paper: `s6:82` "for the first pair a magnetised outflow is required only if r0 is as large as 10^8 cm", against `s6:80` (any r0 above ~3x10^6 cm requires sigma_0 > 0).
- Fix: "at r0 = 10^8 cm the first pair require 1+sigma_0 ~ 9-14".

### B6. GRB140206B light curve and pulse fit include detector n3

- Paper: `s3:105` "n0 and n1 were selected"; Fig. `lightcurves_b` and the Norris fits (`s5:270`) are presented as the burst's NaI data.
- Source: all spectral `.fit` files use NAI_00, NAI_01, BGO_00. `light_curves/GRB140206275/` also holds `n3.dat`, and both `light_curves/GRB140206B.py` and `shared_utilities.get_summed_lc` sum every `n*.dat`.
- Check: peaks n0+n1 = 9056, n0+n1+n3 = 13038 counts/s; the latter equals `y_max_cts_per_s` in the Norris CSV and the figure. `BUGS.md` BUG-23 shows the sum was deliberate; the paper does not say it.
- Fix: state that n3 is included in the light curve and timing, or drop it and refit.

### B7. Blackbody amplitude units in the appendix tables

- Paper: `appendices/table_*_large.tex:35` BB amplitude [x10^-6] [ph cm^-2 s^-1 keV^-1].
- Source: `s5:404` phi_BB = A E^2/(exp(E/kT)-1) requires A in ph cm^-2 s^-1 keV^-3.
- Fix: `src/grb_research/log_to_latex_parser.py:560` (generator, via `generate_table_from_log.py`).

### B8. Pulse-selection rule is incompletely stated

- Paper: `s5:281-283` t_v is that of the latest-onset pulse still active at t_arr; `s5:307-308` "no pulse-based timescale is available" for T90 and for EX0, TR1, TR5 of GRB140206B.
- Source: `lorentz_factor.py` `load_norris_tv()` also requires the assigned pulse to be one of the episode's own candidate rows, else duration.
- Check (`assigned_pulse()`): under the stated rule GRB140206B EX0/TR1 get pulse 2 (t_v 7.09 s), TR5 gets pulse 7 (22.6 s), GRB080916C TR5 gets pulse 5 (1.19 s). All pass the 0.5 gate.
- Fix: state the membership condition (or change the rule and regenerate).
- Related: `s7:20` says Norris t_v is used "where the light curve resolves a single dominant pulse". The rule is not dominance, and `s5:289` says so. Reword.

### B9. GRB140206B rest-frame range against GRB131014A

- Paper: `s6:14` lies within GRB131014A's range "from z >~ 3 onward".
- Source: `bb_flux_fraction.csv`: already within from z ~ 1.9 (z=2: [0.076, 0.082] inside [0.075, 0.130]; true at every grid point from 1.91 to 7). `bb_fraction.md:199` has the same wrong value.
- Fix: "at and above the fiducial z = 2".

### B10. Limit B does depend on the LAT photon through t_v

- Paper: `s5:373` "Limit B does not use the photon at all, so it is unaffected by this flag" (also `s5:357-358`).
- Source: `lorentz_factor_unknown_z.py` gets t_v from the photon's arrival time for both limits. GRB231129C EX0/TR1 (TS < 25) use t_v = 0.606 s, selected by that photon.
- Fix: "does not use E_GeV, but its t_v is still selected by the photon".

### B11. Figure captions that disagree with the figures

- `s6:54`: joint fit is "(gold)"; the figure and `gbm_only_refit.py:121` use red.
- `s5:594`: r0 "(left)", Gamma "(middle)", r_ph "(right)"; `pe_er_photosphere.png` is 2x2: r0 top left, Gamma top right, r_ph bottom left, legend bottom right.
- `s5:197`: Amati points "with 1 sigma asymmetric error bars"; only E_i,p errors are drawn (`amati_helpers.py:138` passes `xerr` only). Add `yerr=y_err` or say so.
- `s3:52-54`: LAT panels "show individual LAT photons"; only T90-window photons are plotted (`light_curves/*/lat.fits` or `*gtsrcprob*` files). EX1 photons after T90 are absent, including the highest ones of GRB080916C (989 MeV, 65.5 s) and GRB131014A (1193 MeV, 4.31 s); GRB231129C also misses its post-T90 EX1 photons.

---

## C. Confirmed, low severity

| # | paper | says | source / check | fix |
|---|---|---|---|---|
| C1 | `abstract.tex:9`, `s7:9` | f_BB^rest of GRB080916C ~ 0.07-0.10 | 0.0751-0.0983 (`bb_flux_fraction.csv`) | 0.08-0.10, or 0.075-0.098 as in `s6:13` |
| C2 | `s7:11`, `s6:29` | thermal component in "most" (or "most or all") time-resolved intervals of GRB231129C | TR1 yes, TR2 no (1 of 2) | reword for GRB231129C |
| C3 | `s5:32` | SBPL draws violating the peak condition are discarded | true only for Fig. 5 (`model_parameters/utils.py:133-161`). E_iso/Amati, f_BB, Gamma_min and outflow scripts redraw draws with lambda2 >= -2.05 (`grb_calculations.py:260-265`), a stricter unstated cut; ~9% of draws for GRB080916C EX1 | state the cut |
| C4 | `s5:209`, `s5:350`, `tab:burst_table` | "highest-energy LAT photon of an episode" | it is the highest with association probability > 0.9 in that episode's own likelihood run (`LAT_analysis.md:37`) | state the cut |
| C5 | Fig. `peakenergybestall` inset | TR6 duration bar | spans ~113.5-140.7 s, not 100.0-154.2 s: `peak_energy.py:107` uses `diff/2` | `xerr=diff` |
| C6 | `tab:eiso`, `tab:eiso-unknown-z`, Amati y-axis | "E^52_iso [erg]" over values such as 361 | unit is 10^52 erg | "E_iso [10^52 erg]": `csv_to_latex.py:123`, `csv_to_latex_unknown_z.py:67`, `amati_relationship.py` |
| C7 | appendix large tables | "Episode I...VI"; SBPL indices headed alpha, beta | text uses TRn and lambda1, lambda2 | `log_to_latex_parser.py` (`_parse_episode_info`, headers) |
| C8 | `s6:36` | kT "roughly four orders of magnitude below the LAT band" | 100 MeV / (27-44 keV) = 2300-3700 | "more than three orders" |
| C9 | Figs. 5-7 | legends list TR5 PL (Figs. 5, 7) and TR6 CPL (Fig. 7) | no point plotted in those panels (NaN in the CSV; Fig. 5 TR6 only in inset) | drop entries or note |

---

## D. Ambiguous, incomplete or unverifiable (not counted as mismatches)

1. `s5:509-511` tests the alternative continuum only for GRB231129C. GRB131014A TR2 BAND+BB is better than the selected SBPL+BB by Delta C = 26.2 (more than any quoted case); its best-fit f_BB is 0.117 against 0.127. EX1 SBPL+BB (kT 9.7 keV, f_BB 0.025) is better than BAND+BB by 22.6.
2. `s6:92` names two near-threshold SAFE partners. GRB140206B TR4 (partner Delta C 23.6; SBPL+BB 27.0 against BAND, kT 5 keV) and TR2 (22.0) are close too.
3. `s5:670-671` "offset is smaller at lower z ... grows towards z=7" holds only against GRB080916C (fixed z). Against GRB140206B at the same z the factor is 4.6-13.7 at every z.
4. `s5:147` lists three bursts whose TR intervals tile T90. GRB140206B's also do; it is excluded because TR5 (PL) has no E_iso. Say so.
5. `s5:36` "< 1.3 combined errors": 1.29 from `peak_energy.csv`; 1.30-1.31 from the Amati table's independent draws (GRB231129C EX1/TR2).
6. `s6:73`, `s7:16` "first two emission episodes" means EX0 and TR1, which overlap; TR2 has no BB. **Done 2026-12-11 (V-041):** reworded to "the first time-resolved episode, TR1, and its extension, EX0".
7. (**Done 2026-12-11, V-040**: now "progressively lower fluxes and lower peak energies, from $E_\text{p}\approx1.3$ MeV in TR1 to $\approx0.24$--$0.27$ MeV in TR4, EX1 and TR5, while the spectral indices show no systematic trend"; checked: energy flux 8.8, 4.4, 1.9, 1.0, 0.76 $\times10^{-6}$ erg cm$^{-2}$ s$^{-1}$ for TR1 to TR5, $E_\text{p}$ 1331, 886, 421, 238, 257 keV, $\alpha$ $-0.94$, $-1.15$, $-1.12$, $-0.92$, $-1.22$, $\beta$ $-2.51$, $-2.12$, $-2.22$, $-2.21$, $-2.21$) `s4:83` "slightly softer spectral shapes": TR4's lower index (-0.92) is harder than TR2/TR3, and `s5:74` says the higher index goes soft to hard.
8. `abstract.tex:12` "two independent gamma-gamma limits": they share spectrum and t_v (`s5:357`).
9. `s3:92` zenith ~84 deg with a 12 deg ROI gives 96 deg at the outer edge, not "~94 at most" (largest event zenith 93.6 deg). Check the pointing history.
10. `s3:33` "time durations for each GBM detector are given in" the LAT subsection: that section gives detectors, angles and T90 intervals. Intended reference or wording is unclear.
11. `s3:54` open/filled photons come from the T90 likelihood run, while `tab:burst_table` "High Prob." comes from each episode's run (GRB231129C TR1: three filled circles, table says 2 of 3).
12. Gao & Zhang quoted errors use only draws in the median's regime (`evaluate_trial`); fractions fall to 0.57-0.8 for some tabulated cells (e.g. GRB140206B TR4 partner, GRB231129C TR1 z=7). Not stated.
13. BEST selection accepts only SAFE blackbody extensions (`working.py:81-97`), never MARGINAL ones; `s4:19-30` does not say so (no current selection depends on it).
14. `s5:302` "within 0.15% (summed squared error)": taken from the method note, not recomputed. t_peak (<= 0.13%) and t_v (<= 1.8%) agreement and larger tau differences were confirmed from the CSVs.
15. Outside the paper: the repo ID `GRB231129779` does not match the `.fit` data files (`bn231129799`) or MET to UTC (19:10:18 is day fraction .799).
16. Literature values and attributions (Guiriec, Ryde, Abdo, Dirirsa constants, GCN facts) were not checked against sources. For Gao & Zhang only the three sigma_0 constants and exponents were checked against a secondary source (Li et al. 2024, eq. 8, in `CFP/outflow_composition/literature/`); the other coefficients were checked against the code and a bottom-up round trip, both transcriptions of the same paper.

---

## E. PDF_CHECKLIST.md expectations against the data

Supported by data: abstract ratios; Table 5 Limit A values; 76.8 / 27.4; closed-form percentages; Amati 2 sigma statements and 0.60 dex; E_iso 3.61e54; 10 GeV effects on f_BB, Gamma, r_ph, r0; BAND+BB T90 0.142; thermal-to-limit ratios in section 5; threshold factor 0.35 and 0.7-1; 0.97-0.98 and 1.94-1.96; no regime at 10^9 cm for the two named episodes; band factor 0.35-1.8; flux fractions 0.97-1.00; Gamma_min 377-412 / 377-741 and t_v 1.2 / 8.9 s; seed-table row.

Needs care:

- p.20-25 "higher bursts by 2.4-14, offset growing towards z=7": 2.4-14 is right at the adopted z; growth is only against GRB080916C (D3).
- p.28-34 conclusions item omits the unknown-z ratios on the same pages, which are wrong (A2).
- p.28-34 "Discussion: ... the other three overlap there": correct, but the next sentence's z >~ 3 is not (B9).
- p.24-30 "threshold text agrees with Fig. 12": the factors are right, the "sigma_0 = 0" wording is not (B4).
- p.24-30 items on Table 13 and the bound are correct as text, but Table 15 inherits A1.
- p.17-20 "only the thermal flux is called bolometric": holds within that subsection; S_bol and the `tab:fluence` caption call total fluence bolometric.

---

## F. Coverage

### Checked and passed

- Registries: all active entries of `table_registry.yaml` (21) and `figure_registry.yaml` (19) are byte-identical between source and paper.
- `results.json` against raw `.fit` files: 259 models (values, errors, C-stat, covariance); no differences. The X_PL fits for GRB080916C are outside the model set.
- Appendix spectral tables: 186 rows, 787 value/error pairs, C-stat/dof, intervals, BEST shading, both red marks and superscripts, SAFE/MARGINAL inclusion rule.
- BEST selection re-derived for all 26 episodes (matches); counts in `all-safe-unsafe.png`.
- Generated tables against CSVs: fluence (4), time intervals (26), LAT (26 rows, TS and pinned-index notes; upper limits only for plausibility), seeds (18, and each equals its name hash), Amati (8 + 17), f_BB (13) and range table, Lorentz (5 + 18 + 18), photospheric (13) and range (20), outflow stage 1 / unknown-z / partner (110 cells), stage 2 (45, including both dagger types as the code defines them).
- Independent recomputation: E_iso for all tabulated episodes (best-fit within 1.8% of MC medians); both opacity limits for every tabulated episode and z (agree to 4e-6); closed-form comparisons; Pe'er quantities (13; Gamma, r_ph within 0.7%, r0 within 5%); Amati offsets; f_BB band dependence; Gao & Zhang round trip and closure; Zhang & Pe'er epoch-b reproduction; L_gamma band factor; t_v sensitivity factors from their CSV.
- Equations, by dimension and algebra: SBPL peak, k-correction, E_iso, Amati sigma, opacity and both closed forms and scalings, Norris pulse and t_v, f_BB and bolometric BB, Pe'er set and scalings, r_ph/r_s = 1.56, sigma_0 scaling, anchor and threshold, Zhang & Pe'er relations. Gao & Zhang table in the paper equals the code coefficients. Trigger times and age at z = 4.35.
- Cosmology, z grid, 10^4 samples, 10^3-point Simpson grid, Lambda = 0.3.
- All 19 included PNGs viewed.
- Cross-references: 138 labels, 210 references, 79 citation keys; no duplicate or missing label or key in the source. The log's only label warning is the duplicate `acro:GRB`. Reference meanings reviewed (exception: D10).

### Not checked

- PDF layout and rendering (no build or text extraction was run).
- Original source papers (except Li et al. 2024 pages 1-5); bibliography entry contents.
- Data-preparation facts: RSP generation, background polynomial degrees, detector angles, Fermitools settings beyond event-file keywords, nearby-source statement, 100 fit repeats, RMFIT version.
- Seeded Monte Carlo outputs were not regenerated; CSVs were checked against independent best-fit calculations and each other.
- Norris fits and `tv_sensitivity_stage2.py` were not rerun.
- LAT raw gtlike text outputs against `lat_photons.csv`; LAT flux upper limits' origin.
- Unused generated files `lorentz_table.tex`, `lorentz_table_limit_b.tex`; other bursts' directories and appendix tables.

### Repository state

No existing file was edited and no git write or project writer script was run.
The only file this review created is this report.
`md_file_refs/REVIEW_SPELLING.md` and `REVIEW_REFEREE.md` appeared during the session from other processes; the other untracked files and the `main.tex` modification were present at the start.
Both HEADs are unchanged.
