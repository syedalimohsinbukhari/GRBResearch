# PDF build verification queue

Entries Claude adds when a change needs confirming against the rendered paper PDF, per `CLAUDE.md`'s "PDF build
verification" convention. Claude does not run `pdflatex`/`pdftotext` to check these — build (`pdflatex`→`bibtex`→
`pdflatex`×2 from `GRBResearchPaper/`, per `HANDOFF.md` §1) and check manually, then mark resolved (or report back what
you found).

Status key: 

- **PENDING** (needs a manual check), 
- **CONFIRMED** (checked, matches), 
- **FAILED** (checked, doesn't match; needs a fix), 
- **SUPERSEDED** (the expectations were replaced by a later entry; kept as the record).

---

## Index

- 72 entries, V-065 to V-072 PENDING. IDs are `V-XXX`, assigned in date order (ties broken by position in the original file); the next new entry is `V-073`. 
- V-001 to V-022 (all CONFIRMED, 2026-08-31 to 2026-10-25) were archived verbatim on 2026-12-10 to `HISTORIC_VERIFY_2026-12-10.md`.
- V-023 to V-031 (all CONFIRMED, 2026-11-25 to 2026-12-07) were appended to it on 2026-12-18.
- V-032 to V-044 (all CONFIRMED, 2026-12-08 to 2026-12-13) on 2026-12-24.
- V-045 to V-052 (all CONFIRMED, 2026-12-13 to 2026-12-26) on 2026-12-26, V-053 to V-055 (CONFIRMED) on 2026-12-27, V-056 to V-063 (CONFIRMED) on 2026-12-28, and V-064 (CONFIRMED) on 2026-12-29; their rows stay in this table, and new entries are added here, at the bottom. 
- For a pending entry the Where column lists the source lines to check, as `file:line` (`s6:41` is line 41 of section 6; `abs` is the abstract; lines as of 2026-12-28 for V-056 onwards); PDF pages are in the entry's own 

**Where** block. Otherwise, it says where the entry is kept (`here`, or the archive file). 
Regenerate this table rather than hand-editing it; the Status column is the last.

`Status:` line of each entry (a date appears only if the status line gives one).

| ID    | Date       | Entry                                                                                                                                                                   | Status                 | Where                                                                                                                                                                                                                                        |
| ----- | ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| V-001 | 2026-08-31 | Protassov caveat for ΔC-stat threshold (weakness #4)                                                                                                                    | CONFIRMED (2026-09-03) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-002 | 2026-08-31 | Rest-frame f_BB, revised "3-4x" claim, new table/figure (weakness #2)                                                                                                   | CONFIRMED (2026-09-04) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-003 | 2026-08-31 | Synchrotron/multi-break alternative caveat (weakness #3)                                                                                                                | CONFIRMED (2026-09-03) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-004 | 2026-08-31 | Supplementary-PL clarification (weakness #5)                                                                                                                            | CONFIRMED (2026-09-04) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-005 | 2026-09-01 | Priority 3 editorial/consistency pass (all 8 items)                                                                                                                     | CONFIRMED (2026-09-03) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-006 | 2026-09-01 | GRB080916C-vs-literature paragraph, Amati softening, N=4 overclaiming pass, one citation fix (weaknesses #8, #9, #10)                                                   | CONFIRMED (2026-09-03) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-007 | 2026-09-01 | GRB131014A off-axis-angle robustness write-up (weakness #6)                                                                                                             | CONFIRMED (2026-09-04) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-008 | 2026-09-03 | RNG-seeding paper integration: paragraph, caption seeds, appendix table                                                                                                 | CONFIRMED (2026-09-04) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-009 | 2026-09-04 | Third panel ($r_\mathrm{ph}$ vs $z$) added to Figure 10 (`fig:photospheric`)                                                                                            | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-010 | 2026-09-04 | r_ph "mild" z-dependence contradiction fixed with explicit z=0.5/z=5 numbers (quick-fixes item 4)                                                                       | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-011 | 2026-09-04 | GRB231129C stepwise-selection sensitivity check (quick-fixes item 1)                                                                                                    | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-012 | 2026-09-04 | kT rejection criterion (§4.2) + 2SBPL added to Conclusions future work (quick-fixes items 2, 5)                                                                         | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-013 | 2026-09-06 | Time-integrated/time-resolved duration table (`table:time-integrated-duration`) automated; one numeric error fixed                                                      | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-014 | 2026-09-06 | Amati relation constants (Eq. 4/§5.2) corrected to match Fig. 8 and cited source                                                                                        | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-015 | 2026-09-06 | Removed per-table wrapper files; main.tex/section-3 now `\input` generated tables directly                                                                              | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-016 | 2026-10-01 | Amati caption/prose edit, and Lorentz-factor redshift-sweep tables (`tab:lorentz_unknown_z`, `tab:lorentz_limit_b_unknown_z`)                                           | CONFIRMED (2026-10-02) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-017 | 2026-10-02 | Line ~221 rewording, and the thermal-vs-limits redshift figure (`fig:gamma_comparison_unknown_z`)                                                                       | CONFIRMED (2026-10-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-018 | 2026-10-02 | Sweep-table values changed for five episodes (pulse-selection rule now the fitters')                                                                                    | CONFIRMED (2026-10-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-019 | 2026-10-02 | redshift-grid unification (z = 1, 2, 3, 5, 7; curves over 1-7)                                                                                                          | CONFIRMED (2026-10-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-020 | 2026-10-24 | Phase 4 narrative re-read of the abstract and sections 5-7: seven rewordings                                                                                            | CONFIRMED (2026-11-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-021 | 2026-10-24 | Phase 6 (outflow composition) stages 1-2: open decisions, nothing in the paper yet                                                                                      | CONFIRMED (2026-11-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-022 | 2026-10-25 | Phase 6 outflow composition drafted into section 5 (subsection 5.7), appendix and registries                                                                            | CONFIRMED (2026-11-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-023 | 2026-11-25 | f_gamma / Y wording and the pure-fireball r_0 threshold made explicit (section 5.7, 5.7 caveats, section 6)                                                             | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-024 | 2026-11-26 | Equations added to the outflow composition subsection (section 5.7)                                                                                                     | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-025 | 2026-11-26 | Equations added to the photospheric radius subsection (section 5.6)                                                                                                     | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-026 | 2026-11-26 | Blackbody fraction subsection reworked (section 5.5)                                                                                                                    | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-027 | 2026-11-26 | Opacity-limit subsection reworked (section 5.4)                                                                                                                         | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-028 | 2026-11-26 | Section 5, second review pass: corrections, SBPL peak energy, Norris citation, axis labels                                                                              | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-029 | 2026-11-29 | Review findings, section 1: factual and numerical corrections                                                                                                           | CONFIRMED (2026-12-15) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-030 | 2026-11-29 | Review findings, section 2: stage 2 timescales (BUG-28)                                                                                                                 | CONFIRMED (2026-12-15) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-031 | 2026-12-07 | Review findings, section 5 items 1-3: fitted energy range, SED range, median pure-fireball threshold                                                                    | CONFIRMED (2026-12-15) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-032 | 2026-12-08 | GRB140206B n0+n1 Norris refit: envelope-pulse sentence, regenerated tables and figures, stage 2 range                                                                   | CONFIRMED (2026-12-18) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-033 | 2026-12-10 | Review findings, sections 5-7: wording, number and spelling corrections                                                                                                 | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-034 | 2026-12-10 | Carried over from V-023, V-025, V-026 and V-027: sections 6 and 7 (current wording)                                                                                     | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-035 | 2026-12-10 | Size of GRB080916C's redshift uncertainty quoted in section 5                                                                                                           | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-036 | 2026-12-11 | Appendix header and episode labels, E_iso axis, light-curve, peak-energy and ΔC-stat labels                                                                             | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-037 | 2026-12-11 | Unstated cuts and selection rules now stated in sections 4 and 5; LAT table caption                                                                                     | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-038 | 2026-12-11 | kT ≲ 10 keV sentence restored in section 4.2 (it had been commented out at 15 keV)                                                                                      | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-039 | 2026-12-11 | GRB140206B TR4 partner row dropped from the appendix partner table (`tab:outflow_partner`)                                                                              | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-040 | 2026-12-11 | Section 4.3 (SEDs): three wording corrections against the fit tables, and the matching sentence in section 6                                                            | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-041 | 2026-12-11 | Conclusions against the tables: abstract, sections 6 and 7 reworded (first time-resolved episode, persistence, time resolution, cooling/disappearance, one stale range) | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-042 | 2026-12-12 | Section 3: K-edge exclusion sentence and LAT spectrum, response and background sentences                                                                                | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-043 | 2026-12-12 | Method citations: abstract, section 1 and section 4; new `Nava2011` bib entry                                                                                           | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-044 | 2026-12-13 | General literature: Pass 8 and opacity citations, single-zone wording in sections 3, 5, 6, 7                                                                            | CONFIRMED (2026-12-24) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-045 | 2026-12-13 | EX episode rule and GRB140206B first pulse: sections 3 and 6                                                                                                            | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-046 | 2026-12-13 | Opacity point: pulse sensitivity, Abdo comparison and consistency wording in sections 5, 6, 7                                                                           | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-047 | 2026-12-13 | Outflow point: values of 1+sigma_0 below unity reworded in abstract and sections 5, 6, 7                                                                                | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-048 | 2026-12-13 | Magnetisation bound at fixed R_0: abstract, sections 5, 6, 7, stage 1 and 2 tables, seed table                                                                          | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-049 | 2026-12-13 | Magnetisation bound: the eta >= eta_* condition stated, side check of the other branch added                                                                            | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-050 | 2026-12-13 | Four text fixes: detector sentence, diffuse-model name, GRB080916C zenith edge, Limit B flag sentence                                                                   | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-051 | 2026-12-14 | LAT zenith and off-axis angles from the pointing files: sections 3 and 6                                                                                                | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-052 | 2026-12-26 | Ranges and percentages through siunitx: en dash as the default, spaced percent signs                                                                                    | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-053 | 2026-12-26 | 2SBPL subsection, equation and results table in section 4                                                                                                               | CONFIRMED (2026-12-26) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-054 | 2026-12-27 | 2SBPL result carried through the paper: abstract, sections 1, 4.3, 5, 6, 7, appendix B; C-stat table and parameter table                                                | CONFIRMED (2026-12-27) | `HISTORIC_VERIFY_2026-12-10.md`                                                                                                                                                                                                              |
| V-055 | 2026-12-27 | Outflow composition section removed; one paragraph kept in section 6.2; short abstract | CONFIRMED (2026-12-27) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-056 | 2026-12-27 | Missing papers cited in sections 1 and 6; five new bibliography entries | CONFIRMED (2026-12-28) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-057 | 2026-12-28 | Hot blackbody fits: text, tables and figures of the whole paper | CONFIRMED (2026-12-28) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-058 | 2026-12-28 | Nominal $5\sigma$ threshold and its simulation (section 4.2) | CONFIRMED (2026-12-28) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-059 | 2026-12-28 | $\Gamma$ qualified and $r_\mathrm{ph}$ removed in the abstract | CONFIRMED (2026-12-28) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-060 | 2026-12-28 | Interpretation of the thermal component, and a corrected citation | CONFIRMED (2026-12-28) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-061 | 2026-12-28 | How the sample was chosen | CONFIRMED (2026-12-28) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-062 | 2026-12-28 | Bursts fitted but not in the sample, with more citations | CONFIRMED (2026-12-28) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-063 | 2026-12-28 | Conversion to AASTeX v7 | CONFIRMED (2026-12-28) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-064 | 2026-12-29 | Changes after the independent audit: wording, fluence errors, seed table | CONFIRMED (2026-12-29) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-065 | 2026-12-29 | Cross-section used in Limit B | PENDING | `s5:348` |
| V-066 | 2026-12-29 | Corrections after the check of the numbers in the text | PENDING | `s4:152,200`, `s5:15-42,387,460`, `s6:15` |
| V-067 | 2026-12-29 | Six captions and one figure legend | PENDING | `s5:47-91,200,652,677`, `s6:68` |
| V-068 | 2026-12-29 | Nine corrections after the check of the citations | PENDING | `s2:9,12,23,40,44`, `s6:25,115`, `s7:25,28` |
| V-069 | 2026-12-29 | Two detector angles in section 3 | PENDING | `s3:94,112` |
| V-070 | 2026-12-29 | Citation for joint GBM and LAT fits in the introduction | PENDING | `s1:44` |
| V-071 | 2026-12-29 | Six corrections to general citations | PENDING | `s1:4,23,25,43`, `s5:215`, `s6:61,109` |
| V-072 | 2026-12-29 | Four papers added | PENDING | `s4:184`, `s6:45,46,47,92,123` |

---

### V-065 — 2026-12-29 — Cross-section used in Limit B

**What changed:** one sentence in section 5, in the subsection on scattering by the created pairs. No value changed.

**What to check:** after the single-power-law equation of Limit B, the text reads "Following Lithwick & Sari (2001), we use the cross-section of Equation (...) for the scattering as well; with σ_T instead, Γ_min,B would be somewhat higher, but still below Limit A in every case evaluated here." The equation reference points to the optical depth τ_γγ.

**Where** (source line as of 2026-12-29; the PDF was not built): `s5:348`

### V-066 — 2026-12-29 — Corrections after the check of the numbers in the text

**What changed:** eight places in sections 4, 5 and 6; no table or figure.

**What to check:**
1. Section 4: peak energy 0.24-0.27 MeV in TR4, EX1 and TR5 of GRB080916C; high-energy index of the other bursts -3.0 to -2.1.
2. Section 5: errors of the opacity limits 0.4-7%; growth of the limits 3.5-3.6 (A) and 3.4-3.5 (B); f_BB falls by about 6% or less for the other two bursts.
3. Section 5.1: the decrease of the peak energy is stated for three bursts, with GRB231129C similar in TR1 (152 +/- 3 keV) and TR2 (157 +/- 2 keV); the 1.3 combined errors have the exception of EX0 and TR1 of GRB231129C (3.0).
4. Section 6: GRB140206B lies within the range of GRB131014A from z of about 2.

### V-067 — 2026-12-29 — Six captions and one figure legend

**What changed:** captions in sections 3, 5 and 6 and in the tables of the opacity limits; the legend position in one figure. No value changed.

**What to check:**
1. Figure of the GBM-only blackbody temperatures (section 6): the legend is at the upper left and covers no point; the caption no longer says that the legend lists the episodes.
2. The three tables of the opacity limits and the figure comparing Limits A and B: the draws include t_v where it is measured.
3. Amati figure: the caption names the 1, 2 and 3 sigma bands and explains the dashed lines that join the assumed redshifts.
4. Figures of the lower and higher index: values and errors are those of the fit.
5. Peak-energy and higher-index figures (GRB140206B): the TR6 inset and the missing points are explained.
6. Table of the durations (section 3): the EX episodes extend beyond T90 and contain the adjacent TR episode.

**Where** (source lines as of 2026-12-29; the PDF was not built): `s5:47,72,86,200,652,677`, `s6:68`, and the generated tables

### V-068 — 2026-12-29 — Nine corrections after the check of the citations

**What changed:** sections 2, 6 and 7, and `ref.bib` (two new circulars, one year). No result changed. BibTeX must be run.

**What to check:**
1. Section 2, GRB080916C: position (119.85, -56.64); "X-ray, optical, and near-infrared".
2. Section 2, GRB131014A: "previously reported 2.3 arcsec" cites two circulars by Evans et al. (15339 and 15351).
3. Section 2, GRB231129C: Source 2 at (11.18, -81.99); the likely afterglow cites the second circular by Gropp et al. (35251).
4. Section 6: Abdo et al. fit Band functions to five time bins up to about T0+101 s, with a power law tested in one; no mention of EX0/EX1. "candidate photospheric emission" has no citation.
5. Section 7: the same sentence has no citation; the tighter limits cite only Abdo et al.
6. References: Abdollahi et al. has the year 2020; no undefined citation.

**Where** (source lines as of 2026-12-29; the PDF was not built): `s2:9,12,23,40,44`, `s6:25,115`, `s7:25,28`

### V-069 — 2026-12-29 — Two detector angles in section 3

**What changed:** angular separations of three NaI detectors. The detectors used are the same.

**What to check:** GRB080916C has n3 at 11 degrees (n4 41); GRB140206B has n0 at 31 and n1 at 25 degrees.

**Where** (source lines as of 2026-12-29; the PDF was not built): `s3:94,112`

### V-070 — 2026-12-29 — Citation for joint GBM and LAT fits in the introduction

**What changed:** one citation; Gruber et al. (2014) and Ajello et al. (2019) are replaced by Fana Dirirsa et al. (2019).

**What to check:** the sentence "Joint GBM+LAT spectral analysis enables tight constraints ..." cites only Fana Dirirsa et al. (2019).

**Where** (source line as of 2026-12-29; the PDF was not built): `s1:44`

### V-071 — 2026-12-29 — Six corrections to general citations

**What changed:** wording and citations in sections 1 and 6, and the entry `Fenimore1993` in `ref.bib` (another paper). BibTeX must be run. No result changed.

**What to check:**
1. Section 1: energies of about 1e50 to 1e54 erg, citing Amati (2006); "neutron decay"; the flat slope "at late times, after the central engine has stopped"; LAT data used above 100 MeV.
2. Section 5: the pair-production sentence cites Lithwick & Sari (2001) and Fenimore et al. (1993), which the reference list gives as "The escape of 100 MeV photons from cosmological gamma-ray bursts", 97, 59.
3. Section 6: "the LAT data used here start at 100 MeV"; the sub-photospheric dissipation sentence cites Rees & Meszaros (2005) and Pe'er et al. (2006) only.

**Where** (source lines as of 2026-12-29; the PDF was not built): `s1:4,23,25,43`, `s5:215`, `s6:61,109`

### V-072 — 2026-12-29 — Four papers added

**What changed:** Preece et al. (1998), Acuner et al. (2019), Li et al. (2021) and Li et al. (2024) are cited in sections 4 and 6, with four new sentences in section 6. Four new entries in `ref.bib`, so BibTeX must be run. No result changed.

**What to check:**
1. The line of death is cited as "(alpha = -2/3; Preece et al. 1998)" in sections 4 and 6.
2. Section 6: simulated spectra of a photosphere without dissipation give -0.4 < alpha < 0.0 (Acuner et al. 2019); Li et al. (2021) for GRB131014A and for the first 26 s of GRB140206B; Li et al. (2024) with 1+sigma0 >= 1.84 at r0 = 1e10 cm for GRB080916C.
3. The reference list has the four papers, and Li (2019), Li et al. (2021) and Li et al. (2024) are distinct.

**Where** (source lines as of 2026-12-29; the PDF was not built): `s4:184`, `s6:45,46,47,92,123`
