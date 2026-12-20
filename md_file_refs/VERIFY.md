# PDF build verification queue

Entries Claude adds when a change needs confirming against the rendered paper PDF, per `CLAUDE.md`'s "PDF build
verification" convention. Claude does not run `pdflatex`/`pdftotext` to check these — build (`pdflatex`→`bibtex`→
`pdflatex`×2 from `GRBResearchPaper/`, per `HANDOFF.md` §1) and check manually, then mark resolved (or report back what
you found).

Status key: **PENDING** (needs a manual check), **CONFIRMED** (checked, matches), **FAILED** (checked, doesn't match —
needs a fix), **SUPERSEDED** (the expectations were replaced by a later entry; kept as the record).

---

## Index

51 entries, 19 PENDING. IDs are `V-XXX`, assigned in date order (ties broken by position in the original file); the next new entry is `V-052`. V-001 to V-022 (all CONFIRMED, 2026-08-31 to 2026-10-25) were archived verbatim on 2026-12-10 to `HISTORIC_VERIFY_2026-12-10.md`, and V-023 to V-031 (all CONFIRMED, 2026-11-25 to 2026-12-07) were appended to it on 2026-12-18; their rows stay in this table, and new entries are added here, at the bottom. For a pending entry the Where column lists the source lines to check, as `file:line` (`s6:41` is line 41 of section 6; `abs` is the abstract; lines as of 2026-12-14); PDF pages are in the entry's own **Where** block. Otherwise it says where the entry is kept (`here`, or the archive file). Regenerate this table rather than hand-editing it; the Status column is the last `Status:` line of each entry (a date appears only if the status line gives one).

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
| V-023 | 2026-11-25 | f_gamma / Y wording and the pure-fireball r_0 threshold made explicit (section 5.7, 5.7 caveats, section 6)                                                             | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md` |
| V-024 | 2026-11-26 | Equations added to the outflow composition subsection (section 5.7)                                                                                                     | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md` |
| V-025 | 2026-11-26 | Equations added to the photospheric radius subsection (section 5.6)                                                                                                     | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md` |
| V-026 | 2026-11-26 | Blackbody fraction subsection reworked (section 5.5)                                                                                                                    | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md` |
| V-027 | 2026-11-26 | Opacity-limit subsection reworked (section 5.4)                                                                                                                         | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md` |
| V-028 | 2026-11-26 | Section 5, second review pass: corrections, SBPL peak energy, Norris citation, axis labels                                                                              | CONFIRMED              | `HISTORIC_VERIFY_2026-12-10.md` |
| V-029 | 2026-11-29 | Review findings, section 1: factual and numerical corrections                                                                                                           | CONFIRMED (2026-12-15) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-030 | 2026-11-29 | Review findings, section 2: stage 2 timescales (BUG-28)                                                                                                                 | CONFIRMED (2026-12-15) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-031 | 2026-12-07 | Review findings, section 5 items 1-3: fitted energy range, SED range, median pure-fireball threshold                                                                    | CONFIRMED (2026-12-15) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-032 | 2026-12-08 | GRB140206B n0+n1 Norris refit: envelope-pulse sentence, regenerated tables and figures, stage 2 range                                                                   | CONFIRMED (2026-12-18) | here |
| V-033 | 2026-12-10 | Review findings, sections 5-7: wording, number and spelling corrections                                                                                                 | PENDING                | `abs:9`; `s1:36`; `s2:17`; `s3:16,17,87,126`; `s4:29,30,32,93,97`; `s5:129,130,685`; `s6:14,45,66`; `s7:9,20,21,23`                                                                                                                          |
| V-034 | 2026-12-10 | Carried over from V-023, V-025, V-026 and V-027: sections 6 and 7 (current wording)                                                                                     | PENDING                | `s6:11,18,33,110`; `s7:9,20`                                                                                                                                                                                                                 |
| V-035 | 2026-12-10 | Size of GRB080916C's redshift uncertainty quoted in section 5                                                                                                           | PENDING                | `s5:15,17`                                                                                                                                                                                                                                   |
| V-036 | 2026-12-11 | Appendix header and episode labels, E_iso axis, light-curve, peak-energy and ΔC-stat labels                                                                             | PENDING                | `s3:58,73`; `s5:50,206`; `s6:66`; `amati_relationship_table.tex:5,7,12`; `amati_relationship_unknown_z_table.tex:5,7,12`; `table_080916C_large.tex:5`; `table_131014A_large.tex:5`; `table_140206B_large.tex:5`; `table_231129C_large.tex:5` |
| V-037 | 2026-12-11 | Unstated cuts and selection rules now stated in sections 4 and 5; LAT table caption                                                                                     | PENDING                | `s4:22,33`; `s5:38,215,359,472,721`; `s6:37`; `lat_info_table.tex:7,32,46`                                                                                                                                                                   |
| V-038 | 2026-12-11 | kT ≲ 10 keV sentence restored in section 4.2 (it had been commented out at 15 keV)                                                                                      | PENDING                | `s4:43`                                                                                                                                                                                                                                      |
| V-039 | 2026-12-11 | GRB140206B TR4 partner row dropped from the appendix partner table (`tab:outflow_partner`)                                                                              | PENDING                | `main:88`; `outflow_partner_table.tex:5`                                                                                                                                                                                                     |
| V-040 | 2026-12-11 | Section 4.3 (SEDs): three wording corrections against the fit tables, and the matching sentence in section 6                                                            | PENDING                | `s4:86,88,100,120,125`; `s6:40`                                                                                                                                                                                                              |
| V-041 | 2026-12-11 | Conclusions against the tables: abstract, sections 6 and 7 reworded (first time-resolved episode, persistence, time resolution, cooling/disappearance, one stale range) | PENDING                | `abs:18`; `s6:8,16,76,81,83,102`; `s7:10,54`                                                                                                                                                                                                 |
| V-042 | 2026-12-12 | Section 3: K-edge exclusion sentence and LAT spectrum, response and background sentences                                                                                | PENDING                | `s3:10,84,85`                                                                                                                                                                                                                                |
| V-043 | 2026-12-12 | Method citations: abstract, section 1 and section 4; new `Nava2011` bib entry                                                                                           | PENDING                | `abs:6`; `s1:60`; `s4:14,24,29,30,32,97`; `main:51`                                                                                                                                                                                          |
| V-044 | 2026-12-13 | General literature: Pass 8 and opacity citations, single-zone wording in sections 3, 5, 6, 7                                                                            | PENDING                | `s3:78`; `s5:270,271,645`; `s6:34`; `s7:20`; `main:51`                                                                                                                                                                                       |
| V-045 | 2026-12-13 | EX episode rule and GRB140206B first pulse: sections 3 and 6                                                                                                            | PENDING                | `s3:25,113`; `s6:73,74`                                                                                                                                                                                                                      |
| V-046 | 2026-12-13 | Opacity point: pulse sensitivity, Abdo comparison and consistency wording in sections 5, 6, 7                                                                           | PENDING                | `s5:300,643`; `s6:28`; `s7:21`                                                                                                                                                                                                               |
| V-047 | 2026-12-13 | Outflow point: values of 1+sigma_0 below unity reworded in abstract and sections 5, 6, 7                                                                                | PENDING                | `abs:14`; `s5:829,840`; `s6:91,92`; `s7:28`; `outflow_stage1_table.tex:39`                                                                                                                                                                   |
| V-048 | 2026-12-13 | Magnetisation bound at fixed R_0: abstract, sections 5, 6, 7, stage 1 and 2 tables, seed table                                                                          | PENDING                | `abs:15`; `s5:865,906,926`; `s6:98,106`; `s7:29`; `outflow_stage1_table.tex:39`; `outflow_stage2_table.tex:5`; `outflow_stage2_unknown_z_table.tex:5`; `seed_table.tex:33`                                                                   |
| V-049 | 2026-12-13 | Magnetisation bound: the eta >= eta_* condition stated, side check of the other branch added                                                                            | PENDING                | `abs:15`; `s5:871,916,924,930,940`; `s6:102,103,108`; `s7:29`                                                                                                                                                                                |
| V-050 | 2026-12-13 | Four text fixes: detector sentence, diffuse-model name, GRB080916C zenith edge, Limit B flag sentence                                                                   | PENDING                | `s3:36,87,97`; `s5:384`                                                                                                                                                                                                                      |
| V-051 | 2026-12-14 | LAT zenith and off-axis angles from the pointing files: sections 3 and 6                                                                                                | PENDING                | `s3:96,105,106,116`; `s6:43`                                                                                                                                                                                                                 |

---

### V-032 — 2026-12-08 — GRB140206B n0+n1 Norris refit: envelope-pulse sentence, regenerated tables and figures, stage 2 range

**What changed:**

- Section 5.4 (variability timescale): three new sentences after "We use the onset on the expectation...". A pulse whose $t_\text{v}$ exceeds the duration of every episode it peaks in takes no part in the assignment; this excludes one pulse, in GRB140206B.
- Synced from the pipeline after the n0+n1 refit: `lorentz_table_unknown_z`, `lorentz_table_limit_b_unknown_z`, `outflow_stage2_table`, `norris_fits_all.png` and `GRB140206B_lightcurve.png`.
- GRB140206B stage 2 range "1.1--25" changed to "1.1--23" in the abstract, section 5 (outflow, after `tab:outflow_stage2`) and the conclusions.

**What to check:**

1. Section 5.4: the three sentences render and read correctly. `\grbfourteenzerotwozerosixB` expands.
2. `fig:norris_fits`, GRB140206B panel: four highlighted pulses (3: TR2, 5: TR3, 6: TR4, 8: TR6), with peak count rate about $9\times10^3$ counts/s (n0+n1, was about $13\times10^3$). The caption still matches the figure.
3. GRB140206B light-curve figure: top panel peaks near 9000 counts/s.
4. GRB140206B rows of the two unknown-z $\Gamma_\text{min}$ tables at $z=1$:
   - Limit A: TR2 138.5, TR3 150.7, TR4 120.3.
   - Limit B: TR2 102.2, TR3 73.3, TR4 55.9.
   - The $t_\text{v}$ column: 1.653, 2.297, 2.371 and 20.83 s (TR6, if shown).
5. `tab:outflow_stage2`, GRB140206B, $z=1$: TR2 22.768, TR3 9.139, TR4 7.614, TR6 8.384. The double daggers are unchanged (T90, TR5, TR6), so "sixteen of the forty-five" still holds.
6. The range is "1.1--23" in all three places, and no "1.1--25" remains.

**Superseded in part (2026-12-13, V-048):** do not check items 5 and 6 (the stage 2 values, "sixteen of the forty-five" and the range "1.1--23"); the table now has three fixed base radii and the GRB140206B range is $3.1-16$. Items 1-4 still apply.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s5:294` p.15
- 2: `s5:308` p.17
- 3: `s3:73` p.7
- 4: `lorentz_table_unknown_z.tex:24` p.18, `lorentz_table_limit_b_unknown_z.tex:24` p.18
- 5-6: superseded

**Why:** a miss means the text, tables and figures disagree after the refit.

Closed at the user's request on 2026-12-18 (after the V-029 to V-031 comparison; no paper difference found). Items 1 and 4 match the source (`s5:293-297`; the Gamma_min and t_v values of GRB140206B TR2, TR3, TR4 and TR6 in both tables, shown rounded to integers). Items 2 and 3 are visual and closed on the user's word; items 5 and 6 were superseded by V-048.

Status: **CONFIRMED** (2026-12-18)

### V-033 — 2026-12-10 — Review findings, sections 5-7: wording, number and spelling corrections

**What changed:** abstract and sections 1-7 (`tex_files/`), text only; no pipeline number changed.

**What to check** (rendered PDF):

1. Abstract and conclusions: the rest-frame $f_\mathrm{BB}$ of GRB 080916C reads $0.08-0.10$ (was $0.07-0.10$; the smallest value is $0.0751$); the observer-frame $0.05-0.07$ is unchanged.
2. Section 6, rest-frame paragraph: GRB 140206B lies within GRB 131014A's range "from $z\gtrsim1.9$ onward" (was $z\gtrsim3$; both episodes inside from $z=1.91$).
3. Section 6, GBM-only paragraph: "a factor of $\approx2300-3700$ below the LAT band" (was "four orders of magnitude"); the `gbmonly` figure caption calls the joint-fit markers "(red)".
4. Section 5.6: after the $z=1$ sentence, two new sentences: the offset grows towards $z=7$ because GRB 080916C's radii are fixed at its measured redshift while the others scale with the assumed one, and relative to GRB 140206B it does not depend on $z$.
5. Conclusions: the $\Gamma_{\min}$ sentence now describes the pulse assigned to the highest-energy photon, with "single dominant pulse" gone.
6. Spacing: "The quoted $E_\mathrm{iso}$ values", "the derived $E_\mathrm{iso}$ values", "GRB 080916C $(z=4.35)$" in section 5.
7. Section 3: "a polynomial of degree 1--4" (no degree sign), "provided by Arimoto et al." as a textual citation, "Section~\ref" capitalised, "Pass 8 data with the ... event class", templates listed as `gll_iem_v7.fits` (Galactic) then `iso_P8R3_TRANSIENT020E_V3` (isotropic), "at the 10 s mark".
8. Section 4: "criterion" and "units" in the $\Delta k=2$ and $\Delta k=4$ sentences, "BEST models", "blackbody augmentation", "show the presence", "a statistically better fit in all but the two remaining intervals", "both bursts have statistically significant BB components", and the GRB 131014A paragraph opening with a complete sentence ("... the GRB shows a preference toward BB-augmented models").
9. Sections 1 and 2: the 2SBPL sentence reads "They described this low-energy break with a triple power law, which they term 2SBPL, and interpreted it ..."; "on-ground analysis ... \radec{100.5}{-19.1}, with" (no "respectively").

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `abs:9` p.1, `s7:9` p.35
- 2: `s6:14` p.31
- 3: `s6:45` p.32, `s6:66` p.33
- 4: `s5:685` p.25
- 5: `s7:20` p.35, `s7:21` p.35, `s7:23` p.36
- 6: `s5:129` p.12, `s5:130` p.12
- 7: `s3:16` p.5, `s3:17` p.5, `s3:87` p.5, `s3:126` p.7
- 8: `s4:29` p.8, `s4:32` p.8, `s4:97` p.9, `s4:30` p.8, `s4:93` p.9
- 9: `s1:36` p.2, `s2:17` p.4

**Superseded in part (2026-12-13, V-050):** in item 7 the Galactic template now reads `gll_iem_v07.fits`, not `gll_iem_v7.fits`; the rest of that item still applies.

**Why:** a miss means a correction did not reach the PDF or a macro now renders wrongly.

**Source-checked 2026-12-10** (not visual): rest-frame $f_\mathrm{BB}$, the $z$ at which GRB 140206B enters GRB 131014A's range, the $r_\mathrm{ph}$ ratios against GRB 080916C and GRB 140206B, and the marker colour in `gbm_only_refit_delta_cstat.png` were rechecked against the CSVs and the figure; a scratch build of the sources has no errors.

Status: **PENDING**

### V-034 — 2026-12-10 — Carried over from V-023, V-025, V-026 and V-027: sections 6 and 7 (current wording)

**What changed:** nothing new. These are the checks of V-023, V-025, V-026 and V-027 that were not ticked in `PDF_CHECKLIST.md` (all in section 6, the discussion, or section 7, the conclusions), restated against the text as it stands after V-029 to V-033.

**What to check** (rendered PDF):

1. Section 6, first subsection: GRB 231129C stays the strongest thermal burst in the rest frame and the other three overlap there (after "The contrast among bright LAT-detected bursts...") (V-026).
2. Section 6, GRB 080916C paragraph: the radii are compared with $(1.1\pm0.3)\times10^{12}$ cm for GRB 090902B and $5.6\times10^{11}$--$1.4\times10^{12}$ cm for GRB 100724B, and "squarely within" is gone (V-025).
3. Section 6, same paragraph: $\Gamma_{\min}$ of $377$--$412$; $t_\mathrm{v}\approx1.2$ s and $8.9$ s against Abdo et al.'s 2 s and 20 s; no statement that the same photon is used, in sections 6 or 7 (V-027).
4. Section 6, third limitation: both luminosity conventions are stated, $f_\gamma=0.5$ ($Y=2$) for the inversion and $L_\mathrm{w}=L_\gamma$ ($f_\gamma=1$, $Y=1$) for the bound (V-023).
5. Section 7: the ratios $3.0$--$4.9$ and $2.1$--$3.3$, $\Gamma_{\min}$ of $377$--$741$, and the thermal-over-limit ratios $1.8$--$2.3$ and $3.9$--$6.6$ (V-026, V-027). V-029 and V-033 check other sentences of the same section.

**Superseded in part (2026-12-13, V-046):** in item 3, the "$t_\mathrm{v}\approx1.2$ s and $8.9$ s" comparison was replaced by the rewritten Abdo et al. paragraph; check that through V-046. $377$--$412$ and the absence of "same photon" still apply, as do the other items.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s6:11` p.31
- 2: `s6:18` p.31
- 3: `s6:33` p.32
- 4: `s6:110` p.35
- 5: `s7:9` p.35, `s7:20` p.35

**Why:** a miss means the discussion or conclusions still carry a pre-rework statement.

**Source-checked 2026-12-10** (not visual): every string above is present in `section-6-discussion.tex` and `section-7-conclusion.tex` as written (radii, $377$--$412$, $1.2$ s and $8.9$ s, the third limitation, $3.0$--$4.9$, $2.1$--$3.3$, $377$--$741$, "$1.8$ to $2.3$", "$3.9$ to $6.6$"), and "same photon" occurs in neither file.

Status: **PENDING**

### V-035 — 2026-12-10 — Size of GRB080916C's redshift uncertainty quoted in section 5

**What changed:** `tex_files/section-5-data-analysis.tex`, the opening paragraph of section 5: four sentences added after "...the redshift uncertainty is not propagated into their errors." The numbers come from the new `codes-for-paper/redshift_uncertainty/redshift_uncertainty_080916c.py` (`redshift_uncertainty_080916c.csv`, method note `redshift_uncertainty.md`).

**What to check** (rendered PDF):

1. The four sentences follow the redshift sentence and read in order; `\text` subscripts and the macros render.
2. The shifts read: at most $4.8\%$ for $E_\text{iso}$, $2.4\%$ for the thermal $\Gamma$ and for both opacity limits, $1.5\%$ for $r_0$, $1.2\%$ for $r_\text{ph}$ and the rest-frame $f_\text{BB}$.
3. The comparison with the statistical errors: well below those of $r_0$, $r_\text{ph}$ and $f_\text{BB}$; comparable to or larger than those of $E_\text{iso}$ ($2$--$8\%$), the thermal $\Gamma$ ($2$--$4\%$) and the opacity limits ($0.4$--$6\%$).
4. The last sentence gives at most $0.23\%$ for the thermal $\Gamma$ over either limit.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1-3: `s5:15` p.10
- 4: `s5:17` p.11

**Why:** a miss means the sentences are missing or an expression is broken.

**Source-checked 2026-12-10** (not visual): every number was recomputed from `redshift_uncertainty_080916c.csv`; at $z=4.35$ the script reproduces the committed Limit A and B values exactly and the other quantities to within 4.9% of the committed medians (best-fit value against a median); two runs give a byte-identical CSV; a scratch build of the sources has no errors.

Status: **PENDING**

### V-036 — 2026-12-11 — Appendix header and episode labels, E_iso axis, light-curve, peak-energy and ΔC-stat labels

**What changed** (generators in `GRBResearchWork`; outputs synced to `GRBResearchPaper`): `REVIEW_FINDINGS.md` section 5 items on labels and units.

**What to check** (rendered PDF):

1. Appendix B tables (`appendices/table_{080916C,131014A,140206B,231129C}_large.tex`; `main.tex` has them commented out, so enable them to see this): the caption says "values in parentheses are the uncertainties in the measured parameters" (no sentence about $\lambda_1$, $\lambda_2$; section 5 defines them); the group heading reads "BAND/CPL/SBPL" (was SBPL/BAND/CPL), and the fourth column heading "Peak/Break Energy" (was Break/Peak); the shared index columns read "$\alpha$ / $\lambda_1$" and "$\beta$ / $\lambda_2$"; the blackbody amplitude column reads $\times10^{-6}$ with unit ph cm$^{-2}$ s$^{-1}$ keV$^{-3}$; the episode rows read "Episode TR1" to "TR6" (and EX0, EX1, "Time integrated" as before), with the same time ranges as before.
2. `tab:eiso` and the Amati figure (and the three-redshift Amati table): the $E_\text{iso}$ label reads "$E_\text{iso}$ [$10^{52}$ erg]".
3. Peak-energy figure, GRB140206B inset: the TR6 horizontal bar spans the whole interval, 100 to 154 s.
4. Light-curve figures (all four): the x label reads "Time since $T_0$ [s]".
5. $\Delta C$-stat figure: the y label reads "$\Delta C$-stat (BASE $\to$ BASE+BB)" with a hyphen, not a minus sign.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `table_080916C_large.tex:5` p.42, `table_131014A_large.tex:5` p.44, `table_140206B_large.tex:5` p.45, `table_231129C_large.tex:5` p.46
- 2: `amati_relationship_table.tex:5` p.13, `amati_relationship_table.tex:7` p.13, `amati_relationship_table.tex:12` p.13, `amati_relationship_unknown_z_table.tex:5` p.13, `amati_relationship_unknown_z_table.tex:7` p.13, `amati_relationship_unknown_z_table.tex:12` p.13, `s5:206` p.14
- 3: `s5:50` p.11
- 4: `s3:58` p.6, `s3:73` p.7
- 5: `s6:66` p.33

**Why:** misses mean the figure or table copy in the paper repo is stale.

**Source-checked 2026-12-11** (not visual of the PDF): the four appendix tables, regenerated from `cstat_run_20260906_042217.log`, differ from the committed ones only in the lines listed in item 1 (the unmodified generator reproduced the committed tables byte for byte first); Roman numeral $n$ equals TR$n$ by interval for all four bursts; the Amati and peak-energy CSVs reproduce the committed ones to within 2e-9 (restored, not committed); the regenerated PNGs of items 2 to 5 were opened and show the new labels; a scratch build with the appendix tables enabled gives no errors.

Status: **PENDING**

### V-037 — 2026-12-11 — Unstated cuts and selection rules now stated in sections 4 and 5; LAT table caption

**What changed:** `section-4-joint-analysis-results.tex` (BEST models, two additions), `section-5-data-analysis.tex` (peak-energy paragraph, the draws paragraph of 5.x "bb-fraction", the $\Gamma_\text{min}$ draws sentence, the opacity-condition sentence, the Gao & Zhang regime paragraph) and the caption of the LAT table `tab:burst_table` (`tex_files/generated/lat_info_table.tex`, from `LAT_analysis/csv_to_latex.py`).

**What to check** (rendered PDF):

1. Section 4, BEST models: after the opening sentence, "Only SAFE models take part: at every step below, a candidate that is not SAFE (section ref) is removed before its C-stat is compared, and MARGINAL models are not eligible either."; at the end of that part, two sentences on the five PL-augmented models (BAND+PL+BB in GRB131014A T90 and EX1; SBPL+PL+BB in GRB231129C T90, EX1, TR2): not selected although the improvement ($28.8$--$81.4$) exceeds the threshold, because the amplitude of the additional power law is unconstrained (no error figures, by decision of 2026-12-11); and that without a continuum+PL fit the improvement cannot be assigned to the blackbody or the power law alone.
2. Section 5, peak energy: the new sentence "The other Monte Carlo quantities ... slightly stricter cut, described in" the BB-fraction subsection, with a working reference.
3. Section 5, BB fraction, after "share the same underlying draws": three sentences on the constraints, the redraw and the margin ($0.05$; 2--8% of draws in GRB080916C TR4, EX1, TR5; none in the other eight SBPL episodes; median $E_p$ within 1%).
4. Section 5, $\Gamma_\text{min}$ uncertainties: "under the constraints of" the BB-fraction subsection.
5. Section 5, opacity condition: "highest-energy LAT photon of an episode that is associated with the burst at a probability above $0.9$ in that episode's likelihood analysis, since an insecure association would inflate the bound".
6. Section 5, Gao & Zhang: after "reported as having no regime", two sentences: regime from the median inputs, draws in that regime only; 290 of 318 combinations have at least 90% of draws in it, lowest 55% (GRB131014A TR1, regime III).
7. Section 6.1, after "... does not manifest as a resolved second peak": two sentences saying the absence of a blackbody in GRB231129C TR2 and EX1 rests on the SAFE criterion (SBPL+PL+BB improves the C-stat by 62.9 and 51.5, above 34.56, but is not selected), and that the thermal conclusion for these two episodes is conditional on it; the reference to the BEST-models subsection resolves.
8. `tab:burst_table` caption: "(association probability $P>0.9$)" and "the energy and arrival time of the highest-energy high-probability photon".

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s4:22` p.8, `s4:33` p.8
- 2: `s5:38` p.11
- 3: `s5:472` p.19
- 4: `s5:359` p.16
- 5: `s5:215` p.14
- 6: `s5:721` p.26
- 7: `s6:37` p.32
- 8: `lat_info_table.tex:7` p.41, `lat_info_table.tex:32` p.41, `lat_info_table.tex:46` p.41

**Why:** these are statements of what the code does that the paper did not make; a miss means a stale copy or a broken reference.

**Source-checked 2026-12-11** (not visual): the constraint list from `build_composite_schema` and `ModelResampler`; the margin fractions from $2\times10^5$ covariance draws of every SBPL best-fit model (strict condition: GRB080916C TR4 0.3%, EX1 1.0%, TR5 0.6% fail; with the margin 1.9%, 9.3%, 2.8%; all other SBPL episodes 0.00%); median $E_p$ of the Amati path (margin) against `peak_energy.csv` (strict) for GRB080916C SBPL episodes differs by 0.01--1.0%; the five rejected extensions and their $\Delta$C-stat from `cstat_run_20260906_042217.log` (thresholds 28.74 against an accepted BB model and 34.56 against a base model, from `compare_models`), their failing parameters from the `.fit` files; the regime fractions from `gao_zhang_inversion.csv` (`regime_fraction`; 28 of 318 rows below 0.9, minimum 0.554); a scratch build with every section enabled (stale aux files removed) gives no errors, and the new references resolve (the remaining undefined ones, such as `tab:seed_table`, live in appendix blocks that `main.tex` has commented out). The referee's figures for GRB231129C (97.7, 69.6, 61.7) are reproduced exactly as `BAND_PL_BB` against the selected SBPL models, a cross-family comparison; the pipeline only tests the preferred base's own extension (`pl_bb_map` in `working.py`: SBPL to `SBPL_PL_BB`), so the paper uses the same-family values above (81.4, 62.9, 51.5).

Status: **PENDING**

---

### V-038 — 2026-12-11 — kT ≲ 10 keV sentence restored in section 4.2

**What changed:** `section-4-joint-analysis-results.tex`: the sentence that had been commented out (at 15 keV) is uncommented and now reads "We impose an additional lower bound on the blackbody temperature: fits returning $kT \lesssim 10$\,keV, the lower edge of the NaI energy range, are not accepted as blackbody detections, regardless of their \dcstat\ or SAFE status." The same commit corrects the still-commented Protassov paragraph (three near-threshold detections), which does not show in the PDF.

**What to check** (rendered PDF): the sentence appears as a short paragraph of its own in section 4.2, directly after the paragraph that ends "... to the blackbody or to the power law alone", with `\dcstat` rendered and no stray `%`. If a standalone one-sentence paragraph reads badly, say so and I will move it into that paragraph.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s4:43` p.8

**Why:** user decision (RMFIT also takes about 10 keV as the NaI lower boundary). No fit in the sample has kT between 10 and 15 keV, so the value changes no result; the 13 selected detections have kT of 27 keV or more. The rule is not coded in `safe_good_best.py`.

Status: **PENDING**

---

### V-039 — 2026-12-11 — GRB140206B TR4 partner row dropped from the appendix partner table

**What changed:** `tex_files/generated/outflow_partner_table.tex` (regenerated, synced) lists 6 partners instead of 7: GRB140206B TR4 is gone. `main.tex` (appendix "Blackbody partner models") has one new sentence naming it.

**What to check** (rendered PDF, appendix "Blackbody partner models" and `tab:outflow_partner`): (1) the table has GRB080916C TR2 and TR3, GRB140206B T90, TR2 and TR3 (red, MARGINAL), and GRB231129C EX1, and no TR4; (2) the caption has the new sentence "A partner whose blackbody has $kT<10$\,keV, the lower edge of the NaI range, is not listed."; (3) the new sentence in the appendix text reads "... is not listed either (GRB140206B TR4, $kT=5.0$\,keV)"; (4) numbers in the remaining rows are unchanged, except that three values print one decimal fewer (GRB140206B T90 and TR2 at $r_0=10^9$ cm: 107.3, 38.7; GRB231129C EX1: 11.7), because the number format follows the listed rows.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1, 2, 4: `outflow_partner_table.tex:5` p.47
- 3: `main:88` p.47

**Why:** user decision; the fit's kT is below the 10 keV rule of section 4.2 and a referee already raised it. The partner CSV and figure still hold the row.

Status: **PENDING**

---

### V-040 — 2026-12-11 — Section 4.3 (SEDs): three wording corrections against the fit tables

**What changed:** `section-4-joint-analysis-results.tex`, subsection "Spectral Energy Distributions" (GRB080916C, GRB131014A and GRB231129C paragraphs), and one sentence of `section-6-discussion.tex`.

**What to check** (rendered PDF, §4.3):

1. GRB080916C, third sentence: "In the later episodes the blackbody extension does not clear the $\Delta C$-stat criterion: it improves the fit by 11.4 C-stat units in TR2 and 24.1 in TR3, and its fits to TR4, EX1 and TR5 are UNSAFE, with improvements of only 0.7--5.4 units."

2. GRB131014A: "... sits only a factor of 2.5 to 3.2 below the peak energy of the Band (or SBPL) continuum." (the old text said "break energy").

3. GRB231129C: "... consistent with the low-energy indices of EX0 and TR1, $-0.48\pm0.04$ and $-0.50\pm0.04$, lying beyond the synchrotron line of death ($\alpha=-2/3$), while that of $T_{90}$ ($-0.73\pm0.03$) lies just below it."
   4a. GRB080916C, second paragraph: "As the burst evolves, the later episodes transition to purely non-thermal models (Band and SBPL), with progressively lower fluxes and lower peak energies, from $E_\mathrm{p}\approx1.3$ MeV in TR1 to $\approx0.24$--$0.27$ MeV in TR4, EX1 and TR5, while the spectral indices show no systematic trend." (the old text said "lower peak fluxes and slightly softer spectral shapes"; the indices do not soften).

4. Closing paragraph: "... at or beyond the synchrotron line of death ($\alpha=-2/3$): of their eight blackbody-bearing intervals, five have indices harder than it by more than $3\sigma$, two are consistent with it, and one (GRB231129C $T_{90}$) is softer than it by about $2\sigma$."

5. `section-6-discussion.tex` (the paragraph after the GRB231129C TR2/EX1 limitation): "Both bursts also show low-energy indices at or beyond the synchrotron line of death ($\alpha=-2/3$) in seven of their eight blackbody-bearing intervals (section reference to 4.3), which further reduces the spectral leverage ...", with the cross-reference resolving.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s4:86` p.9
- 2: `s4:100` p.10
- 3: `s4:120` p.10
- 4a: `s4:88` p.9
- 4: `s4:125` p.10
- 5: `s6:40` p.32

**Why:** the old text said the indices were "close to" the line of death and that the other GRB080916C episodes "show the presence of a thermal component"; the fit tables do not support either. Source-checked 2026-12-11 against `results.json` (indices and errors; GRB080916C blackbody statuses and $\Delta C$) and `peak_energy.csv`.

Status: **PENDING**

---

### V-041 — 2026-12-11 — Conclusions against the tables

**What changed:** `abstract.tex` (last sentence), `section-6-discussion.tex` (five places plus the stage 2 range) and `section-7-conclusion.tex` (five places).

**What to check** (rendered PDF):

1. Abstract, last sentence: "Locating it within a burst, and in GRB 140206B detecting it at all, requires time-resolved analysis with stringent model-selection criteria."
2. Section 6, bursts paragraph: GRB231129C "is thermally strong, carrying $f_\mathrm{BB}\approx0.21$--$0.25$ in every episode in which a blackbody is detected, but the component is confined to its first episodes ($T_{90}$, EX0 and TR1) and is not detected in TR2 or EX1." (no "persistent" for this burst; GRB131014A keeps "intermediate and persistent").
3. Section 6, GRB080916C paragraph: "the blackbody is detected in the early, highest-flux episodes and not above threshold in the later ones, which is compatible with a photosphere becoming optically thin ... although the detected temperatures ($kT\approx40$--$44$ keV in $T_{90}$, EX0 and TR1) come from nested intervals and do not allow a cooling trend to be tested, and the later non-detections do not exclude ..." (no "cooling and expanding photosphere", no "show no cooling trend").
4. Section 6, GRB140206B: "so a detectable photospheric contribution is confined to ..."; "What distinguishes this burst is therefore that the thermal component is not detected above threshold after the earliest episodes, rather than its weakness where it is detected; ... or a thermal fraction below our detection threshold in the later episodes, including TR2 and TR3, which are at least as bright as TR1 in photon flux; our fits cannot separate these possibilities." (no "rapid disappearance", and no "lower signal-to-noise" for this burst).
5. Section 6, intermittency sentence: "may indicate ... although a non-detection can also reflect a lower signal-to-noise."
6. Section 6, value of time resolution: "Time-resolved analysis locates the thermal emission in GRB080916C: ... confined to the first time-resolved episode, TR1, and its extension, EX0." and a new sentence "In GRB140206B it is needed to detect the component at all, since the time-integrated spectrum is best fit by a Band model alone."
7. Section 6, stage 2 sentence: the GRB140206B bound reads $1.1$--$23$ (was 25), "... to explain the non-detection of its thermal component after the earliest episodes".
8. Section 7: GRB080916C "not made above threshold in the later decay phases, which is compatible with ... although the detected temperatures, which come from nested intervals, do not allow a cooling trend to be tested"; GRB140206B "distinguished by the lack of a detection after its earliest episodes rather than by weakness where the component is detected ... or a thermal fraction below our detection threshold in the later episodes, including TR2 and TR3, which are at least as bright as TR1"; GRB080916C "confined to the first time-resolved episode, TR1, and its extension, EX0"; the new sentence on GRB140206B ending "... can underestimate the incidence of photospheric emission"; the list item "The lack of a detected BB component in GRB140206B after its earliest episodes could reflect a genuinely suppressed photosphere."; and the intermittency sentence with "may indicate ... although a non-detection can also reflect a lower signal-to-noise."

**Revised after discussion (2026-12-11):** the first draft of items 3, 4 and 8 said "lower signal-to-noise" for GRB140206B and "show no cooling trend" for GRB080916C; photon fluxes show GRB140206B TR2 (29.2) and TR3 (15.5) are at least as bright as TR1 (15.1), and GRB080916C's blackbody episodes are nested, so both phrases were replaced as above. No numbers were added to the paper by decision.

**Superseded in part (2026-12-13, V-048):** in item 7 the GRB140206B bound now reads $3.1$--$16$, not $1.1$--$23$; the rest of that sentence and the other items still apply.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `abs:18` p.1
- 2: `s6:8` p.31
- 3: `s6:16` p.31, `s6:76` p.33
- 4: `s6:76` p.33
- 5: `s6:81` p.34
- 6: `s6:83` p.34
- 7: `s6:102` p.34
- 8: `s7:10` p.35, `s7:54` p.37

**Why:** the old wording said "first two emission episodes" for nested episodes, called GRB231129C persistent, said time-integrated spectra miss GRB080916C's blackbody, and read non-detections as disappearance and cooling; the tables support none of these. Source-checked 2026-12-11 against `bb_flux_fraction.csv`, `reference_continuum_cstat.csv`, `flux_fluence.csv`, `zhang_peer_suppression.csv` and `results.json`.

Status: **PENDING**

---

### V-042 — 2026-12-12 — Method gaps in section 3

**What changed:** three sentences added to `section-3-data-preparation-and-analysis.tex`.

**What to check** (rendered PDF):

1. GBM data: "For the NaI detectors, the channels between 30-40 keV, around the iodine K-edge, were excluded from the spectral fits."
2. LAT data: "For the joint spectral fits, the LAT counts of each episode were binned with gtbin into 30 logarithmically spaced channels between 100 MeV and 100 GeV, and the corresponding response file was generated with gtrspgen."
3. LAT data: "The LAT background spectrum was computed with gtbkg from the best-fit likelihood model, excluding the GRB itself."
   (The `V2` in the wrapper's `LAT_config.yaml` needs no check: the user confirmed it is an old reference file.)

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s3:10` p.4
- 2: `s3:84` p.5
- 3: `s3:85` p.5

**Why:** none of this was described. Source: user (K-edge range), the `.fit` files (channel counts, PHA/RSP per interval), `FermiAnalysisWrapper/LAT/LAT_unbinned_likelihood.py` (tasks and settings).

Status: **PENDING**

---

### V-043 — 2026-12-12 — Method citations

**What changed:** `abstract.tex`, `section-1-introduction.tex`, `section-4-joint-analysis-results.tex`, `ref.bib` (new `Nava2011`).

**What to check** (rendered PDF):

1. No undefined citations; "Nava et al. 2011" appears in the reference list, distinct from Nava et al. 2012.
2. Section 4.1: "We assess the reliability ... adapting the cuts of Kaneko et al. and of the GOOD sample of Gruber et al. Unlike those works, we apply a relative limit to every parameter, including the spectral indices."
3. Section 4.2: nine units cites Nava et al. 2011; Band vs SBPL cites Gruber et al. 2014; 28.74 cites Siddique et al. 2022; 34.56 has no citation.
4. Abstract and section 1 read correctly with the reworded SAFE/UNSAFE sentences.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `main:51` p.37
- 2: `s4:14` p.8
- 3: `s4:24` p.8, `s4:29` p.8, `s4:32` p.8, `s4:97` p.9, `s4:30` p.8
- 4: `abs:6` p.1, `s1:60` p.3

Status: **PENDING**

---

### V-044 — 2026-12-13 — General literature

**What changed:** `section-3`, `section-5`, `section-6`, `section-7` `.tex`; `ref.bib` (new `Atwood2013`, `Bruel2018`, `Granot2008`, `Hascoet2012`).

**What to check** (rendered PDF):

1. No undefined citations; Atwood et al. 2013, Bruel et al. 2018, Granot et al. 2008 and Hascoët et al. 2012 appear in the reference list, with Atwood et al. 2013 distinct from 2009.
2. Section 3: "we used Pass 8 data" cites Atwood et al. 2013 and Bruel et al. 2018.
3. Section 5, Limit A assumptions: "order unity" is gone; the replacement sentence cites Granot et al. 2008 (build-up) and Hascoët et al. 2012 (factor of 2-3); the larger-radius sentence cites Hascoët et al.
4. Section 5, end of the thermal comparison: "single-zone estimates, which for Limit A are likely to be too high rather than too low (Section ...)", with a section number and no "??".
5. Section 6, after the Abdo comparison: the sentence giving a minimum mean Lorentz factor of about 340.
6. Section 7: "evaluated in a single-zone estimate"; "conservative lower limits" is gone.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `main:51` p.37
- 2: `s3:78` p.5
- 3: `s5:270` p.15, `s5:271` p.15
- 4: `s5:270` p.15, `s5:645` p.24
- 5: `s6:34` p.32
- 6: `s7:20` p.35

Status: **PENDING**

---

### V-045 — 2026-12-13 — EX episode rule and the GRB140206B first pulse

**What changed:** `section-3-data-preparation-and-analysis.tex`, `section-6-discussion.tex`, `ref.bib` (new `Li2019`).

**What to check** (rendered PDF):

1. Section 3, episode list: the EX entry names the onset leading into T05 and the tail following T95; "without gaps" and "returns to background" are gone.
2. Section 3, GRB140206B subsection: two new sentences on the faint pulse at T0 (less than 2% of the net counts, not in EX0); T05 and the 10-400 keV range render with no stray spacing.
3. Section 6, GRB140206B paragraph: "so within our episodes a detectable photospheric contribution is confined to the rise of the main emission, before its brightest peak".
4. Section 3 reads "A distinct, faint pulse"; section 6 then says the preceding pulse is well described by a blackbody alone, citing Li 2019, which appears in the reference list with no undefined citation.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s3:25` p.5
- 2: `s3:113` p.7
- 3: `s6:73` p.33
- 4: `s6:74` p.33

Status: **PENDING**

---

### V-046 — 2026-12-13 — Opacity referee point

**What changed:** `section-5-data-analysis.tex`, `section-6-discussion.tex`, `section-7-conclusion.tex`.

**What to check** (rendered PDF):

1. Section 5, variability timescale: after "Where pulses overlap ...", a sentence giving 447 rather than 741 for TR2 of GRB080916C.
2. Section 5, end of the thermal comparison: "a necessary condition for consistency"; "non-trivial check" is gone.
3. Section 6, Abdo paragraph: "has two parts", then First / Second / "With their spectral fits" / "Allowing for both"; the equation references and the section reference render with no "??"; no "likely explanation" or "As a further check" left.
4. Section 7: the TR2 sentence ends with "which pulse is assigned to its highest-energy photon" and a section number.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s5:300` p.16
- 2: `s5:643` p.24
- 3: `s6:28` p.32
- 4: `s7:21` p.35

Status: **PENDING**

---

### V-047 — 2026-12-13 — $1+\sigma_0$ below unity

**What changed:** `abstract.tex`, `section-5-data-analysis.tex`, `section-6-discussion.tex`, `section-7-conclusion.tex`.

**What to check** (rendered PDF):

1. Abstract: "1.6--14", then the sentence about four episodes with no physical solution at $10^8$ cm.
2. Section 5, after the stage 1 numbers: "cannot be smaller than unity" and the sentence giving the radii needed by TR2 of GRB131014A and by GRB231129C; the figure caption says "below which there is no physical solution".
3. Section 6: "consistent with $\sigma_0=0$" at the thresholds; no "compatible with a baryon-dominated fireball" left.
4. Section 7: same range and exception, burst names render.
5. After running `stage1_to_latex.py` and the sync: the stage 1 table marks 0.70, 0.57, 0.58 and 0.45 with a section sign and a note.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `abs:14` p.1
- 2: `s5:829` p.27, `s5:840` p.28
- 3: `s6:91` p.34, `s6:92` p.34
- 4: `s7:28` p.36
- 5: `outflow_stage1_table.tex:39` p.29

Status: **PENDING**

---

### V-048 — 2026-12-13 — Magnetisation bound at fixed $R_0$

**What changed:** `abstract.tex`, `section-5-data-analysis.tex`, `section-6-discussion.tex`, `section-7-conclusion.tex`; synced `outflow_stage2_table.tex`, the new `outflow_stage2_unknown_z_table.tex`, `outflow_stage1_table.tex` and `seed_table.tex`.

**What to check** (rendered PDF):

1. Abstract and Section 7: $4.5$--$40$, $3.1$--$16$, $2.2$--$6.4$; no $16$--$63$ and no "sixteen of the forty-five" left.
2. Section 5, the bound: the $R_0=c\,t_\mathrm{v}/(1+z)$ equation is gone; the paragraph giving the three fixed radii reads well; the Abdo check states $R_0\approx2.8\times10^9$ cm; the paragraph after the two tables.
3. Both stage 2 tables appear (three radii; redshift sweep at $10^9$ cm), fit their width and resolve with no "??".
4. Section 6: the bound paragraphs and the first limitation.
5. Stage 1 table: section sign and note on 0.70, 0.57, 0.58 and 0.45.
6. Seed table: the bound's row lists both stage 2 tables.
7. Section 5, after the paragraph on the floor: the radius-free limit ($4.5$, $3.1$, $2.0$; $1.8$ on the rest-frame band).
8. Section 6, first limitation: the new sentence that $\sigma>0$ does not depend on the choice of $R_0$.

**Superseded in part (2026-12-13, V-049):** do not check item 8; that sentence now carries the condition $\eta\geq\eta_*$. Check it through V-049.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `abs:15` p.1, `s7:29` p.36
- 2: `s5:865` p.28, `s5:906` p.29
- 3: `outflow_stage2_table.tex:5` p.30, `outflow_stage2_unknown_z_table.tex:5` p.30
- 4: `s6:98` p.34, `s6:106` p.34
- 5: `outflow_stage1_table.tex:39` p.29
- 6: `seed_table.tex:33` p.48
- 7: `s5:926` p.30
- 8: superseded

Status: **PENDING**

### V-049 — 2026-12-13 — The $\eta\geq\eta_*$ condition of the magnetisation bound

**What changed:** `abstract.tex`, `section-5-data-analysis.tex`, `section-6-discussion.tex`, `section-7-conclusion.tex` (drafts A–H of `OUTFLOW_TO_DO.md`).

**What to check** (rendered PDF):

1. Abstract: "which takes the dimensionless entropy of the outflow to be at least its critical value", then "For two episodes of GRB 080916C ... without that assumption."; no "each of these episodes requires a magnetised outflow". The abstract got longer, so check any journal word limit.
2. Section 5, after the $\eta_*$ equation: "holds for no episode at $R_0=10^8$ or $10^9$ cm" and "We adopt it for the bound and examine the other branch below"; the opacity section reference resolves.
3. Section 5, after the two stage 2 tables: "With $\eta\geq\eta_*$, all thirteen episodes require ..." and "With $\eta\geq\eta_*$, the values are also conditional on $R_0$ ...".
4. Section 5, new paragraph "On the other branch, $\eta<\eta_*$ ..." before Caveats: the exponent $8/3$; TR2 and TR3; "at the fiducial $z=2$ two at $10^9$ cm and six at $10^{10}$ cm"; the factor-of-3 sentence. No "??".
5. Caveats: "$\eta\geq\eta_*$ in the bound" in the list of assumptions.
6. Section 6: "and $\eta\geq\eta_*$" in the GRB140206B sentence, the sentence ending "a pure fireball with $\eta<\eta_*$", and the first limitation ("only for TR2 and TR3").
7. Section 7: "when the dimensionless entropy is at least its critical value", then "Without that assumption, ... TR2 and TR3".

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `abs:15` p.1
- 2: `s5:871` p.28
- 3: `s5:916` p.30, `s5:924` p.30
- 4: `s5:930` p.30
- 5: `s5:940` p.31
- 6: `s6:102` p.34, `s6:103` p.34, `s6:108` p.34
- 7: `s7:29` p.36

Status: **PENDING**

### V-050 — 2026-12-13 — Four text fixes in sections 3 and 5

**What changed:** `section-3-data-preparation-and-analysis.tex` (three sentences), `section-5-data-analysis.tex` (one).

**What to check** (rendered PDF):

1. Section 3, before the duration table: "The GBM detectors selected for each GRB, and their angular separations from the source, are given in Section ..." with no "??".
2. Section 3, LAT data: "gll_iem_v07.fits". Also confirm that this is the file your LAT run used; no file in the repos records it.
3. Section 3, GRB080916C: the region's outer boundary reaches "$\sim96^\circ$ at most" (source zenith $83.4$--$83.7^\circ$ from the spacecraft position, plus $12^\circ$).
4. Section 5, the unknown-redshift limits: "Limit B does not use the photon energy, although where $t_\mathrm{v}$ comes from a pulse fit the flagged photon's arrival time still selects the pulse."

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s3:36` p.5
- 2: `s3:87` p.5
- 3: `s3:97` p.5
- 4: `s5:384` p.17

Status: **PENDING**

### V-051 — 2026-12-14 — LAT zenith and off-axis angles from the pointing files

**What changed:** `section-3-data-preparation-and-analysis.tex` (five values), `section-6-discussion.tex` (one).

**What to check** (rendered PDF):

1. Section 3, GRB131014A: zenith angle "$\sim76^\circ$" and off-axis angle "$\sim73^\circ$".
2. Section 6, the off-axis discussion: "$\sim73^\circ$"; no "$70^\circ$" left for this burst.
3. Section 3, off-axis angles of the other bursts: GRB080916C "$\sim49^\circ$", GRB140206B "$46^\circ$, decreasing to $34^\circ$", GRB231129C "$49^\circ$".

Computed from `gll_ft2_tr_bn131014215_v00.fit` (zenith 75.5 to 76.3, off-axis 72.5 to 73.6 over T0 to T95, for the analysis and file positions). The other bursts, from their `gll_ft2` files: GRB080916C off-axis 48.8 to 48.9 at trigger, GRB140206B 46.2 at trigger and 33.8 to 33.9 at T95, GRB231129C 49.0 to 49.1 at trigger.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s3:105` p.6, `s3:106` p.6
- 2: `s6:43` p.32
- 3: `s3:96` p.5, `s3:106` p.6, `s3:116` p.7

Status: **PENDING**
