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

- 63 entries, 7 PENDING (V-057 to V-063). IDs are `V-XXX`, assigned in date order (ties broken by position in the original file); the next new entry is `V-064`. 
- V-001 to V-022 (all CONFIRMED, 2026-08-31 to 2026-10-25) were archived verbatim on 2026-12-10 to `HISTORIC_VERIFY_2026-12-10.md`.
- V-023 to V-031 (all CONFIRMED, 2026-11-25 to 2026-12-07) were appended to it on 2026-12-18.
- V-032 to V-044 (all CONFIRMED, 2026-12-08 to 2026-12-13) on 2026-12-24.
- V-045 to V-052 (all CONFIRMED, 2026-12-13 to 2026-12-26) on 2026-12-26, and V-053 to V-055 (CONFIRMED) on 2026-12-27; their rows stay in this table, and new entries are added here, at the bottom. 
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
| V-056 | 2026-12-27 | Missing papers cited in sections 1 and 6; five new bibliography entries | CONFIRMED (2026-12-28) | here |
| V-057 | 2026-12-28 | Hot blackbody fits: text, tables and figures of the whole paper | PENDING | `abs:3-8`, `s4:36-44,123-126,159-161,186-195`, `s5:501-507,663-671`, `s6:54-59,85`, tables 3 and 18 |
| V-058 | 2026-12-28 | Nominal $5\sigma$ threshold and its simulation (section 4.2) | PENDING | `s4:28-32,156` |
| V-059 | 2026-12-28 | $\Gamma$ qualified and $r_\mathrm{ph}$ removed in the abstract | PENDING | `abs:9`, `s6:20-21` |
| V-060 | 2026-12-28 | Interpretation of the thermal component, and a corrected citation | PENDING | `s6:17-19,91-92,107-109`, `s7:10,15,54` |
| V-061 | 2026-12-28 | How the sample was chosen | PENDING | `s1:47-68`, `ref.bib` |
| V-062 | 2026-12-28 | Bursts fitted but not in the sample, with more citations | PENDING | `s1:61-67`, `ref.bib` |
| V-063 | 2026-12-28 | Conversion to AASTeX v7 | PENDING | `main.tex`, `preamble.tex`, `end_matter.tex`, all section references |

---

### V-056 — 2026-12-27 — Missing papers cited in sections 1 and 6

**What changed:** `section-1-introduction.tex`, `section-6-discussion.tex`, `ref.bib` (`REWRITE.md` section O without O4).

**What to check:**
- Section 1, paragraph "An alternative explanation ...": "eight of ten long bursts and in none of ten short ones", and Burgess et al. (2020) with "19 single-pulse Fermi bursts" and "95 %". The words "statistically competitive" must be gone.
- Section 6.1, GRB080916C: Vereshchagin et al. (2022) with "$kT=41^{+4}_{-3}$ keV" and "$\Gamma=1080\pm28$".
- Section 6.1, GRB131014A: Guiriec et al. (2015) with "about half of the total energy", and Bordoloi & Iyyani (2025) with "11-15 keV".
- Section 6.1, after "possible but not required": Macera et al. (2025).
- Section 6.2: Vereshchagin et al. (2022) directly after the Zhang & Pe'er (2009) sentence, with "$2.6\times10^{6}$ cm".
- The two Guiriec et al. (2015) papers must be told apart, as 2015a and 2015b, in the text and in the reference list.
- No "?" in place of a citation. ~~Chen et al. (2024) must not appear yet.~~ *Superseded by V-057: Chen et al. (2024) is now cited, in sections 4 and 6.*
- Since the change to AASTeX (V-063), citations also show initials, for example "G. Vereshchagin et al. (2022)".

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-28 in AASTeX with the figures shown, 44 pages; numbered in the order of the checks above):

- 1: `s1:36` p.2 L; `s1:38` p.2 R
- 2: `s6:32-33` p.27 R
- 3: `s6:50-53` p.28 L
- 4: `s6:99-100` p.29 R
- 5: `s6:122-123` p.30 L, bottom, to p.30 R
- 6: `s6:26` p.27 R (2015b); `s6:50` p.28 L (2015a); reference list p.42-44
- 7: `s4:195` p.12 L; `s6:54` p.28 L

**Why:** a failure means a wrong or missing citation, or the old, incorrect Burgess et al. claim still in the paper.

**Status:** CONFIRMED (user, 2026-12-28). Found afterwards: the two Guiriec et al. (2015) papers were both printed as "2015", because the first author was written with braces in one entry of `ref.bib` and without in the other. Fixed the same day; the GRB131014A paper is now 2015a and the GRB080916C paper 2015b. To be seen in the next build (V-063).

---

### V-057 — 2026-12-28 — Hot blackbody fits: text, tables and figures of the whole paper

**What changed:** abstract, sections 4 to 7, the appendix (`main.tex`), `ref.bib` (Chen et al. 2024), and all synced tables and figures (`REWRITE.md` I, L, N2, N4, O4, P, Q). A test build of a clean copy had no errors and no undefined references.

**What to check:**
- **Abstract:** "35-107 keV", "5-24 %", "three of the five episodes", and "No episode passes all our criteria for a blackbody in addition to two breaks".
- **Section 4.2:** the paragraph "A blackbody can lie below or above the peak"; "Three PL-augmented models" with "36.5-62.9"; "1.5 predicted against 11 observed"; the paragraph ends with "beyond the scope of this paper", and "98.6" no longer appears (removed later on 2026-12-28).
- **Section 4.3:** gains 82.6, 16.0, 7.4, 2.1 and 74.1, the same as in the last column of the C-stat table; no bold value there for GRB131014A TR2 or GRB231129C TR1.
- **Section 4.4:** no statement that all blackbodies are low-energy shoulders; the paragraph on the two solutions with 59.7, 12.9, 8.9, 39.8, 42.1, 11.3, 3.3 and 4.5; nowhere is the step from 44 to 105 keV called heating.
- **Section 5:** $f_\mathrm{BB}$ from 0.050 to 0.240; GRB231129C 0.20-0.24; ratios 2.9-4.8 and 2.0-3.2; $\Gamma$ ratios 1.4-4.0 and 3.3-8.5; "Four of the ten episodes use a duration-based upper bound". The numbers must agree with the tables next to them.
- **Section 6:** "35-105 keV", "950-2850"; GBM-only 73-382; Chen et al. (2024) after Bordoloi & Iyyani (2025).
- **Appendix, "Two blackbody solutions":** 16 rows, two per episode, inside the page width; the rows with "--" under $\Delta C$ are in bold (*was: gray strip; superseded by V-063*) (cooler in GRB131014A T90, EX0 and TR1, hotter in the other five); footnotes a and b on the hotter solution of GRB131014A EX0 and TR1 only.
- **Figures, with `\setkeys{Gin}{draft}` commented out in `main.tex`** (*the old `draft` option is gone, V-063*): the high-energy index of GRB131014A rises from TR1 to TR2 (-2.95 to -2.71); the GBM-only figures show TR2 and EX1 near 100 keV; the spectra of the two bursts have a single maximum.
- No "?" in place of a reference or citation.

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-28 in AASTeX with the figures shown, 44 pages; numbered in the order of the checks above):

- 1 (abstract): `abs:3-8` p.1
- 2 (section 4.2): `s4:36` p.7 L; `s4:41-44` p.7 R
- 3 (section 4.3): `s4:123-126` p.10 L; table 3 p.11
- 4 (section 4.4): `s4:159-161` p.10 R to p.11 L; `s4:186-187` p.11 R; `s4:194` p.12 L
- 5 (section 5): `s5:501-507` p.20 R; `s5:663-665` p.25 L; `s5:671` p.25 R; the ratios 2.9-4.8 and 2.0-3.2 are written out in `s7:9` p.30 R
- 6 (section 6): `s6:54` p.28 L; `s6:59` p.28 R; `s6:85` p.28 R
- 7 (appendix B.5): table 18 p.39
- 8 (figures): figure 4 p.9; figure 7 p.13 R; figures 15 and 16 p.29

**Why:** a failure means that text, tables and figures come from different fits, or that the paper shows the wrong solution as selected.

**Status:** PENDING

---

### V-058 — 2026-12-28 — Nominal $5\sigma$ threshold and its simulation (section 4.2)

**What changed:** `section-4-joint-analysis-results.tex`: `REWRITE.md` J applied, the old commented-out caveat deleted, and "nominal" added to the $5\sigma$ statement on GRB131014A TR2 in section 4.4.

**What to check:**
- Section 4.2: "a nominal $5\sigma$ threshold", Protassov et al. (2002) cited, "100,000 spectra", "1.3-1.6 times", "about twice as frequent at 20", "the largest improvement is 24.9". The sentence with the threshold 28.74 follows directly.
- Section 4.4, GRB131014A TR2: "required for a nominal $5\sigma$ detection".

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-28 in AASTeX with the figures shown, 44 pages; numbered in the order of the checks above):

- 1: `s4:28-32` p.6 R, bottom, to p.7 L
- 2: `s4:156` p.10 R

**Why:** a failure means that the paper still claims an exact $5\sigma$, or quotes numbers of the older 20,000 run.

**Status:** PENDING

---

### V-059 — 2026-12-28 — $\Gamma$ qualified and $r_\mathrm{ph}$ removed in the abstract

**What changed:** `abstract_short.tex` line 9 and one new sentence in section 6.1 (`REWRITE.md` K).

**What to check:**
- Abstract: "If the blackbody in GRB080916C is photospheric, it implies a bulk Lorentz factor", 750-860, ending with "synchrotron emission with a second break is an acceptable alternative". No photospheric radius in cm anywhere in the abstract.
- Section 6.1, directly after the sentence with the radii and $\Gamma$ of GRB080916C: "These values are conditional on the blackbody interpretation", with a working reference to the two-break section.

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-28 in AASTeX with the figures shown, 44 pages; numbered in the order of the checks above):

- 1: `abs:9` p.1
- 2: `s6:20-21` p.27 L

**Why:** a failure means that the abstract still presents $\Gamma$ and $r_\mathrm{ph}$ as unconditional results.

**Status:** PENDING

---

### V-060 — 2026-12-28 — Interpretation of the thermal component, and a corrected citation

**What changed:** sections 6 and 7 (`REWRITE.md` M and N5).

**What to check:**
- Sections 6.1 and 7: "optically thin" no longer appears as an explanation of the non-detections in GRB080916C or GRB140206B. Section 6.1 says "we cannot tell whether the thermal component weakened or was only too faint to detect".
- Section 6.1, end of the GRB140206B paragraph: "less of its energy is then carried by the thermal fireball", citing Zhang & Pe'er (2009) and Gao & Zhang (2015), not Rees & Meszaros (2005).
- Section 6.2, after the first sentence: "The photospheric quantities ... do not include this effect", with Pe'er et al. (2007) cited.
- Section 7, last paragraph: "dissipation efficiency" is gone from the sentence on the detection; it now names GRB140206B TR1 and EX0.

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-28 in AASTeX with the figures shown, 44 pages; numbered in the order of the checks above):

- 1: `s6:17-19` p.27 L; `s7:10` p.30 R; `s7:15` p.31 L
- 2: `s6:92` p.29 R
- 3: `s6:107-109` p.30 L
- 4: `s7:54` p.32 L

**Why:** a failure means that the paper still claims a fading photosphere without upper limits, or cites a paper that does not support the statement.

**Status:** PENDING

---

### V-061 — 2026-12-28 — How the sample was chosen

**What changed:** `section-1-introduction.tex`: two new paragraphs after the numbered list, and the line before the list reworded (`REWRITE.md` N6); three new entries in `ref.bib`.

**What to check:**
- Section 1, before the list: "All four bursts meet two requirements of our analysis", and not "were selected to satisfy two criteria". After the new paragraphs: "substantiating requirement (ii)".
- After the list: "186 bursts", "81 are significantly detected", "in 15 of them", "illustrative and not complete", "not chosen by a quantitative criterion".
- *(Covered by V-062, check it there.)* Second new paragraph (rewritten by the user later on 2026-12-28): the four fitted bursts that are left out, with five citations each for GRB110721A and GRB190114C, and working references to section 4.2 and, for GRB080916C, to section 6.1.
- *(Covered by V-062, check it there; these sentences are still in the text.)* Same paragraph: "Neither GRB110731A nor GRB150210A shows a blackbody component by our criteria in any interval". No sentence on continuum+PL competing with continuum+BB. Instead: "we consider an additional PL component only together with a BB component, and not on its own".
- All papers cited in that paragraph are in the reference list with complete details.

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-28 in AASTeX with the figures shown, 44 pages; numbered in the order of the checks above):

- 1: `s1:47` p.2 R; `s1:68` p.3 L
- 2: `s1:54-58` p.2 R, bottom, to p.3 L
- 3 and 4: see V-062
- 5: reference list p.42-44

**Why:** a failure means that the paper still claims a selection by criteria that other bursts also meet, or that a citation is broken.

**Status:** PENDING

---

### V-062 — 2026-12-28 — Bursts fitted but not in the sample, with more citations

**What changed:** `section-1-introduction.tex`, the paragraph on the bursts that were fitted but left out, rewritten to the user's outline and then edited by the user; eight new entries in `ref.bib` (`Zhang2012`, `Burgess2014Correlation`, `Chand2020`, `Moradi2021`, `Li2023`, `LiWang2024`, `Hamburg2019GCN23707`, `Ravasio2019GRB190114C`). It replaces the paragraph described in the third and fourth checks of V-061. The sentences quoted there are still in the text (`s1:62`, `s1:65`), so check them here.

**What to check:**
- Section 1: the paragraph starts "We also fitted GRB110721A, GRB110731A, GRB150210A and GRB190114C, but do not include them in the sample".
- Five papers are cited for GRB110721A and five for GRB190114C, each group after the name of its burst, with no "?" in the text.
- "strongly favoured in some intervals even when no blackbody is included" cites Ravasio et al. (2019b); the triple power-law paper is now 2019a here and in section 6.
- The references to section 4.2 (model selection) and section 6.1 (GRB080916C) work.
- The eight new papers are in the reference list with complete details.

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-28 in AASTeX with the figures shown, 44 pages; numbered in the order of the checks above):

- 1: `s1:61` p.3 L
- 2: `s1:63` p.3 L
- 3: `s1:64` p.3 L (2019b); `s1:36` p.2 L and `s6:48` p.28 L (2019a)
- 4: `s1:65-66` p.3 L
- 5: reference list p.42-44

**Why:** a failure means a broken citation, or that the two Ravasio et al. (2019) papers are confused.

**Status:** PENDING

### V-063 — 2026-12-28 — Conversion to AASTeX v7

**What changed:** `main.tex` uses the class `aastex701`; 78 section references written as `Section~\ref` or `Appendix~\ref`; new `tex_files/end_matter.tex`; five software papers and the journal reference of Macera et al. in `ref.bib`. The appendices now come before the reference list. A clean test build has 44 pages (43 before the table fixes), no errors and no undefined references.

**What to check** (with the line `\setkeys{Gin}{draft}` in `main.tex` commented out):
- First page: the title, three authors with their affiliations, and the abstract.
- Every figure and table is readable at the new column width, above all the four parameter tables in Appendix B; no table runs off the page, and floats are near their text.
- All pages are upright with nothing cut off on the right (`lscape` clashed with AASTeX and was removed).
- Wide tables fill the full text width from the left margin, and one-column tables are centred (AASTeX v7.0.1 printed stray spaces before every table; patched in `preamble.tex`).
- In the four parameter tables of Appendix B and the two-solutions table, the selected rows are bold, including their numbers, and nothing is shaded gray (user: bold instead of colour); the captions say "printed in bold".
- Section references read "Section 4.3" or "Appendix B", also in the captions of the $\Gamma_{\min}$ tables ("Sections 5.4.1 and 5.4.3"; this entry first said 5.4.2, which was wrong).
- After section 7: acknowledgements, use of AI tools, facilities, software, then the appendices, then the references.
- Macera et al. (2025) is listed as A&A, 700, A88.
- The two Guiriec et al. (2015) papers are 2015a (GRB131014A) and 2015b (GRB080916C), in the text and in the reference list.

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-28 in AASTeX with the figures shown, 44 pages; numbered in the order of the checks above):

- 1: `main.tex:14-31`, `abs:1-11` p.1
- 2: figures and tables throughout; appendix B tables p.35-38, table 18 p.39, 2SBPL parameters p.40
- 3: every page
- 4: for example table 1 p.3, table 2 p.6, tables p.35-38
- 5: p.35-39; `main.tex:62` p.34
- 6: tables 6 p.18, 7 and 8 p.19
- 7: `end_matter.tex` p.32; appendices from p.33; references p.42-44
- 8 and 9: reference list p.42-44

**Why:** a clean build does not show whether the layout is readable or a reference points to the right section.

**Confirmed by the user (2026-12-28):** upright pages, bold selected rows without gray, full-width tables. The other checks are open.

**Status:** PENDING
