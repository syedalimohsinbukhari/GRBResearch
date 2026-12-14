# PDF build verification queue

Entries Claude adds when a change needs confirming against the rendered paper PDF, per `CLAUDE.md`'s "PDF build
verification" convention. Claude does not run `pdflatex`/`pdftotext` to check these — build (`pdflatex`→`bibtex`→
`pdflatex`×2 from `GRBResearchPaper/`, per `HANDOFF.md` §1) and check manually, then mark resolved (or report back what
you found).

Status key: **PENDING** (needs a manual check), **CONFIRMED** (checked, matches), **FAILED** (checked, doesn't match —
needs a fix), **SUPERSEDED** (the expectations were replaced by a later entry; kept as the record).

---

## Index

51 entries, 23 PENDING. IDs are `V-XXX`, assigned in date order (ties broken by position in the original file); the next new entry is `V-052`. V-001 to V-022 (all CONFIRMED, 2026-08-31 to 2026-10-25) were archived verbatim on 2026-12-10 to `HISTORIC_VERIFY_2026-12-10.md`; their rows stay in this table, and new entries are added here, at the bottom. Regenerate this table rather than hand-editing it; the Status column is the last `Status:` line of each entry (a date appears only if the status line gives one).

| ID | Date | Entry | Status | Where |
|---|---|---|---|---|
| V-001 | 2026-08-31 | Protassov caveat for ΔC-stat threshold (weakness #4) | CONFIRMED (2026-09-03) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-002 | 2026-08-31 | Rest-frame f_BB, revised "3-4x" claim, new table/figure (weakness #2) | CONFIRMED (2026-09-04) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-003 | 2026-08-31 | Synchrotron/multi-break alternative caveat (weakness #3) | CONFIRMED (2026-09-03) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-004 | 2026-08-31 | Supplementary-PL clarification (weakness #5) | CONFIRMED (2026-09-04) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-005 | 2026-09-01 | Priority 3 editorial/consistency pass (all 8 items) | CONFIRMED (2026-09-03) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-006 | 2026-09-01 | GRB080916C-vs-literature paragraph, Amati softening, N=4 overclaiming pass, one citation fix (weaknesses #8, #9, #10) | CONFIRMED (2026-09-03) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-007 | 2026-09-01 | GRB131014A off-axis-angle robustness write-up (weakness #6) | CONFIRMED (2026-09-04) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-008 | 2026-09-03 | RNG-seeding paper integration: paragraph, caption seeds, appendix table | CONFIRMED (2026-09-04) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-009 | 2026-09-04 | Third panel ($r_\mathrm{ph}$ vs $z$) added to Figure 10 (`fig:photospheric`) | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-010 | 2026-09-04 | r_ph "mild" z-dependence contradiction fixed with explicit z=0.5/z=5 numbers (quick-fixes item 4) | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-011 | 2026-09-04 | GRB231129C stepwise-selection sensitivity check (quick-fixes item 1) | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-012 | 2026-09-04 | kT rejection criterion (§4.2) + 2SBPL added to Conclusions future work (quick-fixes items 2, 5) | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-013 | 2026-09-06 | Time-integrated/time-resolved duration table (`table:time-integrated-duration`) automated; one numeric error fixed | CONFIRMED | `HISTORIC_VERIFY_2026-12-10.md` |
| V-014 | 2026-09-06 | Amati relation constants (Eq. 4/§5.2) corrected to match Fig. 8 and cited source | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-015 | 2026-09-06 | Removed per-table wrapper files; main.tex/section-3 now `\input` generated tables directly | CONFIRMED (2026-09-06) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-016 | 2026-10-01 | Amati caption/prose edit, and Lorentz-factor redshift-sweep tables (`tab:lorentz_unknown_z`, `tab:lorentz_limit_b_unknown_z`) | CONFIRMED (2026-10-02) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-017 | 2026-10-02 | Line ~221 rewording, and the thermal-vs-limits redshift figure (`fig:gamma_comparison_unknown_z`) | CONFIRMED (2026-10-24) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-018 | 2026-10-02 | Sweep-table values changed for five episodes (pulse-selection rule now the fitters') | CONFIRMED (2026-10-24) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-019 | 2026-10-02 | redshift-grid unification (z = 1, 2, 3, 5, 7; curves over 1-7) | CONFIRMED (2026-10-24) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-020 | 2026-10-24 | Phase 4 narrative re-read of the abstract and sections 5-7: seven rewordings | CONFIRMED (2026-11-24) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-021 | 2026-10-24 | Phase 6 (outflow composition) stages 1-2: open decisions, nothing in the paper yet | CONFIRMED (2026-11-24) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-022 | 2026-10-25 | Phase 6 outflow composition drafted into section 5 (subsection 5.7), appendix and registries | CONFIRMED (2026-11-24) | `HISTORIC_VERIFY_2026-12-10.md` |
| V-023 | 2026-11-25 | f_gamma / Y wording and the pure-fireball r_0 threshold made explicit (section 5.7, 5.7 caveats, section 6) | CONFIRMED | here |
| V-024 | 2026-11-26 | Equations added to the outflow composition subsection (section 5.7) | CONFIRMED | here |
| V-025 | 2026-11-26 | Equations added to the photospheric radius subsection (section 5.6) | CONFIRMED | here |
| V-026 | 2026-11-26 | Blackbody fraction subsection reworked (section 5.5) | CONFIRMED | here |
| V-027 | 2026-11-26 | Opacity-limit subsection reworked (section 5.4) | CONFIRMED | here |
| V-028 | 2026-11-26 | Section 5, second review pass: corrections, SBPL peak energy, Norris citation, axis labels | CONFIRMED | here |
| V-029 | 2026-11-29 | Review findings, section 1: factual and numerical corrections | PENDING | here |
| V-030 | 2026-11-29 | Review findings, section 2: stage 2 timescales (BUG-28) | PENDING | here |
| V-031 | 2026-12-07 | Review findings, section 5 items 1-3: fitted energy range, SED range, median pure-fireball threshold | PENDING | here |
| V-032 | 2026-12-08 | GRB140206B n0+n1 Norris refit: envelope-pulse sentence, regenerated tables and figures, stage 2 range | PENDING | here |
| V-033 | 2026-12-10 | Review findings, sections 5-7: wording, number and spelling corrections | PENDING | here |
| V-034 | 2026-12-10 | Carried over from V-023, V-025, V-026 and V-027: sections 6 and 7 (current wording) | PENDING | here |
| V-035 | 2026-12-10 | Size of GRB080916C's redshift uncertainty quoted in section 5 | PENDING | here |
| V-036 | 2026-12-11 | Appendix header and episode labels, E_iso axis, light-curve, peak-energy and ΔC-stat labels | PENDING | here |
| V-037 | 2026-12-11 | Unstated cuts and selection rules now stated in sections 4 and 5; LAT table caption | PENDING | here |
| V-038 | 2026-12-11 | kT ≲ 10 keV sentence restored in section 4.2 (it had been commented out at 15 keV) | PENDING | here |
| V-039 | 2026-12-11 | GRB140206B TR4 partner row dropped from the appendix partner table (`tab:outflow_partner`) | PENDING | here |
| V-040 | 2026-12-11 | Section 4.3 (SEDs): three wording corrections against the fit tables, and the matching sentence in section 6 | PENDING | here |
| V-041 | 2026-12-11 | Conclusions against the tables: abstract, sections 6 and 7 reworded (first time-resolved episode, persistence, time resolution, cooling/disappearance, one stale range) | PENDING | here |
| V-042 | 2026-12-12 | Section 3: K-edge exclusion sentence and LAT spectrum, response and background sentences | PENDING | here |
| V-043 | 2026-12-12 | Method citations: abstract, section 1 and section 4; new `Nava2011` bib entry | PENDING | here |
| V-044 | 2026-12-13 | General literature: Pass 8 and opacity citations, single-zone wording in sections 3, 5, 6, 7 | PENDING | here |
| V-045 | 2026-12-13 | EX episode rule and GRB140206B first pulse: sections 3 and 6 | PENDING | here |
| V-046 | 2026-12-13 | Opacity point: pulse sensitivity, Abdo comparison and consistency wording in sections 5, 6, 7 | PENDING | here |
| V-047 | 2026-12-13 | Outflow point: values of 1+sigma_0 below unity reworded in abstract and sections 5, 6, 7 | PENDING | here |
| V-048 | 2026-12-13 | Magnetisation bound at fixed R_0: abstract, sections 5, 6, 7, stage 1 and 2 tables, seed table | PENDING | here |
| V-049 | 2026-12-13 | Magnetisation bound: the eta >= eta_* condition stated, side check of the other branch added | PENDING | here |
| V-050 | 2026-12-13 | Four text fixes: detector sentence, diffuse-model name, GRB080916C zenith edge, Limit B flag sentence | PENDING | here |
| V-051 | 2026-12-14 | LAT zenith and off-axis angles from the pointing files: sections 3 and 6 | PENDING | here |

---

### V-023 — 2026-11-25 — f_gamma / Y wording and the pure-fireball r_0 threshold made explicit (section 5.7, 5.7 caveats, section 6)

**What changed** (`GRBResearchPaper`, `tex_files/`; no number changed):

1. `section-5-data-analysis.tex`, outflow-composition subsection, where $f_\gamma$ is introduced (~line 421): $f_\gamma=L_\gamma/L_\mathrm{w}$ is now glossed as "the fraction of the wind luminosity radiated in $\gamma$-rays", and a new sentence states $f_\gamma=1/Y$ for the $Y$ of `subsec:photospheric` (taking $L_\mathrm{w}$ and $L_\gamma$ as the rates of the total and radiated fireball energy), so $f_\gamma=0.5$ is $Y=2$.
2. Same subsection, after the sentence defining the burst-specific threshold (~lines 424-427): new text explaining that (a) because $1+\sigma_0\propto r_0^{2/3}/f_\gamma$ in every regime the $\sigma_0=0$ radius scales as $f_\gamma^{3/2}$, the same as $r_0\propto Y^{-3/2}$ with $Y=1/f_\gamma$, so the $Y=1$ values of `subsec:photospheric` are multiplied by $f_\gamma^{3/2}\approx0.35$; (b) each burst has one threshold, the median over its blackbody-augmented episodes; (c) the change of band lowers it by a further factor of about 0.7 to 1, so the thresholds lie below the $r_0$ of `fig:photospheric` by both factors.
3. Stage 2 method paragraph (~line 461): "$L_\mathrm{w}=L_\gamma$" is now followed by "(that is, $f_\gamma=1$ and $Y=1$)"; the caveat (~line 478) and `section-6-discussion.tex` (third limitation, ~line 91) now state the two conventions as $f_\gamma=0.5$ ($Y=2$) for the inversion against $L_\mathrm{w}=L_\gamma$ ($f_\gamma=1$, $Y=1$) for the bound.

**What to check** (rendered PDF):

1. Section 5.7, first paragraphs: the definition of $f_\gamma$ and the new sentence "...$f_\gamma=1/Y$ ... so $f_\gamma=0.5$ corresponds to $Y=2$" read correctly, and the cross-reference to the photospheric subsection resolves (no "??").
2. Section 5.7, threshold paragraph: the new sentences ($f_\gamma^{3/2}\approx0.35$; median over episodes; "further factor of about 0.7 to 1") read in a sensible order before and after the band sentence, and `\cref{fig:photospheric}` resolves to the base-radius figure. Compare against that figure: its $r_0$ for GRB080916C is about $10^{7}$ cm, the threshold quoted in 5.7 about $3\times10^{6}$ cm (ratio about 0.26, from 0.35 times 0.73).
3. Stage 2 paragraph and the Caveats paragraph of 5.7, and the third limitation in section 6: the $Y=2$ / $Y=1$ parentheses render and read naturally.

**Why:** the threshold is a number a reader can compare with the $r_0$ printed a few paragraphs earlier, and without these sentences the 3-4 times difference between them is unexplained. A failed check means the explanation is missing or a reference is broken.

**Source-checked 2026-11-25** (not visual): $1+\sigma_0\propto r_0^{2/3}f_\gamma^{-1}$ in all three of Gao & Zhang's eqs. (38)-(40) (re-read from the PDF), hence $r_0(\sigma_0=0)\propto f_\gamma^{3/2}$; the threshold against Pe'er's $r_0$ times $f_\gamma^{3/2}$ is 0.73 (GRB080916C), 0.97 (GRB131014A), 0.80 (GRB140206B) and 1.01 (GRB231129C), so "about 0.7 to 1" holds (`outflow_composition.md` section 3, "Anchor definition"). A bare `pdflatex` pass compiles with 0 errors (scratchpad build; not a content check).

Status: **CONFIRMED** (items 1-2 and the stage 2 and caveat sentences of item 3, ticked in `PDF_CHECKLIST.md` (2026-11-26 pass), recorded here 2026-12-10; the section 6 third-limitation sentence of item 3 moved to V-034)


---

### V-024 — 2026-11-26 — Equations added to the outflow composition subsection (section 5.7)

**What changed:** `GRBResearchPaper/tex_files/section-5-data-analysis.tex`, `subsec:outflow-composition` only; no number changed. New numbered equations: `eq:eta_sigma0`, `eq:fth`, `eq:fgamma`, `eq:gz_sigma0`, `eq:sigma0_scaling`, `eq:r0_threshold` (inversion) and `eq:zp_lgamma`, `eq:zp_r0`, `eq:zp_eta_star`, `eq:zp_ktmax`, `eq:zp_suppression`, `eq:zp_bb`, `eq:zp_criterion` (bound), with the surrounding sentences rewritten around them. "at which the inversion returns $\sigma_0=0$" now reads "$\sigma_0\approx0$".

**What to check** (rendered PDF):

1. The 13 equations render, `eq:gz_sigma0` breaks over two lines inside the column, and no equation or number collides with the column edge.
2. The sentence after `eq:gz_sigma0` points to `tab:gz_exponents` for $C$, $kT_\mathrm{ref}$ and $F_\mathrm{ref}$; each of the table's three regime headers shows all three, and the caption's references to the two equations resolve.
3. No "??" in section 5.7.
4. Added later the same day: `eq:gz_general` (the shared form of $\eta$, $r_\mathrm{ph}$, $\Gamma_\mathrm{ph}$) and the hand-written table `tab:gz_exponents` (three regime blocks, nine rows; scaled to the column width). The table is legible at that size, floats near the equation, and later table numbers shift by one.

5. Added later the same day: the $Y=1$ to $Y=2$ adjustment is now spelled out before `eq:r0_threshold` (new `eq:sigma0_anchor`; at $f_\gamma=1$ the inversion at the $Y=1$ radius returns $1+\sigma_0=0.97$-$0.98$ for the thirteen episodes, at $f_\gamma=0.5$ and the same radius $1.94$-$1.96$). The paragraph reads in order and its references to `tab:photospheric`, `eq:peer_r0` and `subsec:photospheric` resolve.

6. Added later the same day: the method paragraph now introduces the six Gao & Zhang regimes ($\eta$ against $(1+\sigma_0)^{1/2}$; $r_\mathrm{ph}$ against $r_\mathrm{ra}$ and $r_\mathrm{c}$) before saying that I and IV cannot be inverted. The "--" footnote of `tab:outflow_stage1` now reads "below the radius at which rapid acceleration ends" (changed in `stage1_to_latex.py`, tables regenerated and synced; only that line differs). The old wording named the radius where all acceleration ends, which would also have excluded regimes II and V.

**Why:** a failed check means a layout fault or a broken equation reference.

**Regime source check 2026-11-26:** the six definitions and the degeneracy of I and IV were read from the extracted text of Gao & Zhang (2015) (Sections 3.1 and 4).

**Adjustment source check 2026-11-26:** the two ranges were recomputed from `pe_er_photosphere.csv` with `regime_masks` and `invert` of `gao_zhang_inversion.py` (13 episodes, regime III in every case, $z=4.35$ for GRB080916C and $z=2$ otherwise, 1 keV-10 MeV inputs): $f_\gamma=1$ gives 0.971-0.980, $f_\gamma=0.5$ at the same radius 1.942-1.959, and at the radius times $0.5^{3/2}$ 0.971-0.980.

**Table source check 2026-11-26:** the nine rows of `tab:gz_exponents` and its regime headers (including the $1+\sigma_0$ constant $C$) were parsed from the `.tex` and compared with `INVERSIONS` in `gao_zhang_inversion.py` (16 regime-quantity entries, 0 mismatches); that dictionary was compared line by line with the paper's eqs. (38)-(40) on 2026-11-24. The table is not generated, so a later change to the script's constants would not update it.

**Source-checked 2026-11-26** (not visual): equations compared with `gao_zhang_inversion.py` and `zhang_peer_suppression.py`; eqs. (1)-(2) and the $1+\sigma_0$ prefactors checked against the extracted text of Gao & Zhang (2015) (regime II, III and V); $\sigma\equiv L_P/L_b$ and $L_w=(1+\sigma)L_b$ against Zhang & Pe'er (2009). Scratchpad build (`pdflatex`, `bibtex`, `pdflatex` x3): no errors, no overfull box in section 5.7, no unresolved `eq:` reference (the unresolved references left point to parts commented out in the current `main.tex`).

Status: **CONFIRMED** (all items, ticked in `PDF_CHECKLIST.md` (2026-11-26 pass), recorded here 2026-12-10)


---

### V-025 — 2026-11-26 — Equations added to the photospheric radius subsection (section 5.6)

**What changed:** `GRBResearchPaper/tex_files/section-5-data-analysis.tex`, `subsec:photospheric` only; no number changed. New numbered equations: `eq:peer_radii` ($r_\mathrm{ph}$ and $r_s$), `eq:y_ratio`, `eq:y_scaling`, `eq:z_scaling` (redshift dependence of $\Gamma$, $r_0$, $r_\mathrm{ph}$), `eq:gamma_ratios` and `eq:gamma_ratios_unknown_z` (the ratio ranges, moved from running text into displays). The sentences around them were reworded to fit.

**What to check** (rendered PDF):

1. The six equations render inside the column (`eq:y_scaling` in two rows of two, `eq:z_scaling` over two lines) and the text around each reads in order.
2. No "??" in the subsection; later equation numbers (section 5.7) shift by seven and their references still resolve.
3. Added later the same day: the sentence "we verify this holds for every Monte Carlo realization" is replaced by the assumption $r_\mathrm{ph}>r_s$ with `eq:rph_rs` ($\approx1.56\,(Y/f_\mathrm{BB})^{3/2}$) and a pure-fireball motivation citing Zhang & Pe'er (2009).
4. Last paragraph: new generated table `tab:photospheric_radius_range` (ten rows, three burst-header blocks after GRB080916C's, scaled to the column width) is legible and floats near the paragraph; the paragraph no longer repeats the ranges, says the offset **grows** towards $z=7$ (the literature comparison in this paragraph is superseded by item 6). Later table numbers shift by one.
5. The opacity comparison now gives GRB140206B's Limit A factor as $3.0$-$3.6$ (was $3.1$-$3.6$).

6. Added later the same day: the literature comparison in the last paragraph of 5.6 and in section 6 (first GRB080916C paragraph) now quotes $(1.1\pm0.3)\times10^{12}$ cm for GRB090902B and $5.6\times10^{11}$-$1.4\times10^{12}$ cm for GRB100724B instead of a "$10^{11}$-$10^{12}$ cm range"; "squarely within" is gone; 5.6 gives GRB131014A and GRB231129C as higher than the other two bursts by $\approx2.4$-$14$. Both citations resolve.
7. Section 1 (introduction), the Guiriec et al. (2011) sentence: reads "time-averaged $kT = 38\pm4$ keV" and "$4\pm2\%$ of the total flux" (was about 45 keV and 10%), and ends "found that the thermal and non-thermal components appear to vary independently". Needs section 1 included in `main.tex`.

**Why:** a failed check means a layout fault, a broken reference or an out-of-date statement.

**Second source check 2026-11-26:** every number in section 5.6 was recomputed from `pe_er_photosphere.csv` and the four Lorentz-factor result CSVs ($\Gamma$ and $r_0$ for GRB080916C; ratio ranges at $z=4.35$ and at $z=1,2,3,5,7$, overall, per burst and split by $t_\mathrm{v}$ source; the four duration-based episodes; the radius span and the $z=1$ factors); all agree after item 5. `eq:rph_rs` was derived from `eq:peer_r0` and `eq:peer_radii` and compared with the CSV (0.999-1.012). The table generator gives byte-identical output on two runs.

**Literature check 2026-11-26:** Ryde et al. (2010) values read from the arXiv v3 PDF (`Literature Review/Ryde2009.pdf`), Guiriec et al. (2011) from `Literature Review/Guiriec2011.pdf`; the factors $\approx2.4$-$14$ recomputed from `pe_er_photosphere.csv` (2.45-13.7).

**Source-checked 2026-11-26** (not visual): `eq:z_scaling` against `pe_er_photosphere.csv` for every swept episode and redshift (spread below $10^{-15}$); on the same cosmology $\Gamma$ rises monotonically, $r_0$ peaks at $z=1.62$ and $r_\mathrm{ph}(7)/r_\mathrm{ph}(1)=2.37$. The ratio ranges are the numbers already in the text and were not recomputed. Scratchpad build: no errors, no overfull box in the subsection, no unresolved `eq:` reference.

Status: **CONFIRMED** (items 1-5 and 7, ticked in `PDF_CHECKLIST.md` (2026-11-26 pass), recorded here 2026-12-10; the section 6 literature-radius sentences of item 6 moved to V-034)


---

### V-026 — 2026-11-26 — Blackbody fraction subsection reworked (section 5.5)

**What changed:** `section-5-data-analysis.tex`, `subsec:bb-fraction` (method text, two figure captions, results text); `tex_files/generated/seed_table.tex` (one new row, seed 873328032).

**What to check** (rendered PDF):

1. New equations `eq:phi_bb`, `eq:component_flux`, `eq:fbb`, `eq:fbb_rest`, `eq:bb_bolometric`, `eq:bb_captured`, `eq:fbb_draws`, `eq:fbb_percentiles`, `eq:fbb_range`, `eq:fbb_ratio` render inside the column; later equation numbers shift by nine and section 5.6 still refers to `eq:fbb`.
2. Text reads: only the thermal flux is called bolometric; a 10 GeV upper limit lowers $f_\mathrm{BB}$ by 17-33%, 13-14% and about 3% or less; $3.0\leq\rho\leq4.9$ and $2.1\leq\rho_\mathrm{rest}\leq3.3$; the GRB231129C T90 alternative-model value is $0.142^{+0.015}_{-0.014}$.
3. The two figure captions describe the T90 dashed line and band, and the GRB080916C points at $z=4.35$; compare each with its figure.
4. Seed table (when the appendix is included) has the row "$f_\mathrm{BB}$ with the alternative continuum model".

**Why:** a failed check means a layout fault, a broken reference or a caption that does not match its figure.

**Source-checked 2026-11-26** (not visual): all ranges, ratios and rest-frame values recomputed from `bb_flux_fraction.csv`; captured blackbody fraction at least 0.9999975 (observer) and 0.9999991 (rest); band dependence and `BAND_BB` values from `bb_fraction_sensitivity.py`; $\Delta C$ and the base-model C-stats from `results.json`; both figure images viewed.

Status: **CONFIRMED** (items 1-4 and 7-9 and the abstract part of item 5, ticked in `PDF_CHECKLIST.md` (2026-11-26 pass), recorded here 2026-12-10)

**Added later the same day** (same entry's checks, one more pass):

5. Abstract and section 7: "$3.0$-$4.9$ times" (observer frame) and "$2.1$-$3.3$ times" (rest frame); no "three to four" or "two to three" left.
6. Section 6, first subsection: the three sentences after "The contrast among bright LAT-detected bursts..." now say GRB231129C stays strongest in the rest frame and that the other three overlap there.
7. Section 5.5: new table `tab:bbfraction_range` (14 data rows, one line each; single column, scaled to its width, factor about 0.58) is legible and floats near the comparison text; later table numbers shift by one more.
8. Section 5.6: new sentences and `eq:flux_scaling` after the $r_\mathrm{ph}>r_s$ paragraph ($5$-$11\%$, $25$-$45\%$, at most $4\%$ and $21\%$).
9. Figure `fig:bbfraction`: the shaded T90 band is slightly taller above the line than below for GRB080916C (it was the other way round). (Figure regenerated and synced 2026-11-26.)

Status: **CONFIRMED** (as above; item 6, section 6, and the section 7 part of item 5 moved to V-034)


---

### V-027 — 2026-11-26 — Opacity-limit subsection reworked (section 5.4)

**What changed:** `section-5-data-analysis.tex`, `sec:lorentz` (text, equations, five subsubsections); caption of `tab:lorentz_combined` (from `generate_lorentz_table_combined.py`).

**What to check** (rendered PDF):

1. New equations (`eq:lorentz_inputs`, `eq:tau_gg`, `eq:e_annihilate`, `eq:opacity_validity`, `eq:tv`, `eq:pulse_active`, `eq:gamma_tv`, `eq:gamma_min_max`, `eq:gamma_redshift`, `eq:tau_full`) render inside the column; later equation numbers shift and section 5.6 references still resolve.
2. Headings: Limit A, Variability timescale, Limit B, Limits for the sample, Validity of the assumptions; the last follows the two redshift-sweep tables in the source, so check where the floats land relative to it.
3. `tab:lorentz_combined` caption names the 1 GeV selection plus EX0 and TR1.
4. Validity text: lower by $19\%$ and $7\%$ (GRB080916C T90, TR3), $1$-$2\%$ (GRB140206B T90), higher by $19\%$ and $15\%$ (EX0, TR1), $4\%$ for GRB080916C EX0 and TR1, within $1\%$ elsewhere.

**Why:** a failed check means a layout fault, a broken reference or an out-of-date statement.

**Source-checked 2026-11-26** (not visual): `eq:gamma_min`, `eq:tau_hat` (constant $2.1\times10^{11}$ recomputed from CGS values) and `eq:gamma_min_limitB` against Lithwick & Sari (2001) page images/text and `lorentz_factor.py`; the sweep ranges and factors recomputed from the CSVs; validity numbers from `opacity_validity.csv`.

Status: **SUPERSEDED** (items 1-4 are replaced by the update below)

**Updated later on 2026-11-26 (full-spectrum limits; items 1-4 above are superseded where they differ):**

5. Section 5.4: Limit A is introduced by $E_\mathrm{an}$, `eq:tau_gg`, `eq:flux_above`, `eq:gamma_condition`, with the closed form after it; Limit B by `eq:e_self`; the last subsubsection is "Comparison with the closed forms". Equations stay inside the column.
6. `tab:lorentz_combined`: Limit A 412, 377, 390, 741, 546; both redshift-sweep tables show new values and a method sentence in the caption; GRB140206B T90 at $z=1$ reads 76.8 (A) and 27.4 (B).
7. Figures `fig:gamma_comparison` and `fig:gamma_comparison_unknown_z` match those tables.
8. Ratios: abstract, sections 5.6 and 7 give 1.8-2.3 and 3.9-6.6; section 5.6 gives 1.1-3.0 and 2.7-9.4 for the other bursts; section 7 gives 377-741.
9. Section 6, GRB080916C paragraph: 377-412; $t_\mathrm{v}\approx1.2$ s and 8.9 s against Abdo et al.'s 2 s and 20 s; no "same photon" statement in sections 6 or 7.

**Source-checked:** values from the regenerated CSVs; two independent solvers agree to $2.4\times10^{-6}$; both figures viewed; scratchpad builds (as configured, and with every text section on) have no errors, undefined citations or overfull boxes.

Status: **CONFIRMED** (items 5-8 except the section 7 value, ticked in `PDF_CHECKLIST.md` (2026-11-26 pass), recorded here 2026-12-10; the section 7 value of item 8 and item 9, section 6, moved to V-034)

### V-028 — 2026-11-26 — Section 5, second review pass: corrections, SBPL peak energy, Norris citation, axis labels

**What changed:** `section-5-data-analysis.tex` (5.1-5.4, 5.6, 5.7), `ref.bib` (`Norris2005`), figures `low_index_best__all`, `high_index_best__all`, `amati_relationship`. Details in `BUGS.md` OBS-15.

**What to check** (rendered PDF):
1. Section 5.1: `eq:sbpl_epeak` fits the column and cites Kaneko et al. (2006); the two spectral-index figures are referenced and their y-axes read "Lower spectral index" and "Higher spectral index" (draft mode must be off).
2. Section 5.2: the integral is described as numerical (Simpson, $10^3$ energies); no "computed analytically".
3. Section 5.3: TR6 outside $2\sigma$ at every redshift, EX0 at $z=1$, TR1 at $z=1$ and marginally 2; Amati x-axis reads $E_{i,\mathrm{peak}}$ [MeV].
4. Section 5.4: the Norris pulses cite Norris et al. (2005), and the entry appears in the bibliography.
5. Section 5.6: caption of `fig:gamma_comparison` says five episodes and "two lower bounds".
6. Section 5.7: no regime at $10^9$ cm for GRB080916C T90 and the GRB140206B leading excess; the band factor reads "multiply the values by factors of 0.35 to 1.8".
7. Section 5 introduction: names all seven subsections' topics with working references.
8. Section 5.2: new paragraph on the $E_\text{iso}$ values ($3.61\times10^{54}$ erg for GRB080916C T90) and the TR5 sentence.
9. Section 5.3: `eq:amati_sigma` fits the column; half-width 0.60 dex stated; caption unchanged on the $\sigma$ lines.
10. Section 5.7: $f_\gamma=0.5$ cites Gao & Zhang; $\delta t_\mathrm{ob}$ is introduced as the observed variability timescale.
11. Section 5.4: `fig:norris_fits` appears near the variability-timescale text, readable at 0.85 of the text width (graphicx without draft); legends do not cover the pulses.
12. Section 5.1: peak-energy and lower-index paragraphs read as rewritten; the Amati caption's "Each point is" sentence; the 5.7 caveat gives 0.97-1.00 for the other two bursts.
13. Section 5.4: after `eq:pulse_active`, one sentence gives the reason for using the onset; after the `fig:norris_fits` reference, one says the pulse choice matters where pulses overlap.

**Why:** a failed check means a layout fault, a broken reference or an out-of-date statement.

**Source-checked 2026-11-26** (not visual): numbers recomputed from the CSVs; the three figures viewed; a scratch build with every text section on has no errors, undefined citations or overfull boxes (undefined references only to the commented-out appendices).

Status: **CONFIRMED** (all items, ticked in `PDF_CHECKLIST.md` (2026-11-26 pass), recorded here 2026-12-10)

### V-029 — 2026-11-29 — Review findings, section 1: factual and numerical corrections

**What changed:** abstract, sections 2, 4, 5, 6, 7, `main.tex`, `ref.bib` (`PeerMR2006` replaced, `GRB231129C_GCNCircular_PROMPTCorbett` added), eight tables in `tex_files/generated/`. Details in `BUGS.md` OBS-16 and BUG-27.

**What to check** (rendered PDF, full build):
1. Introduction: `PeerMR2006` renders as Pe'er et al. (2006), ApJ 642, 995.
2. Section 2: "A photometric redshift of $z = 4.35 \pm 0.15$ was determined ..."; the PROMPT sentence reads "about $T+31$ h" and cites Corbett et al. (GCN 35249).
3. Section 4: the $\Delta k=4$ threshold is 34.56; the GRB080916C peak is "near 1 MeV".
4. Section 5 opening: two sentences giving the photometric redshift with its citation and saying its uncertainty is not propagated.
5. Section 5.5: "both below, and not overlapping, the corresponding SBPL+BB-based ranges".
6. All captions and footnotes call the GRB080916C redshift "photometric" or "measured (photometric)"; no table calls it spectroscopic. The three other bursts keep the dagger in the blackbody-fraction and photospheric tables.
7. Discussion: the Guiriec et al. (2015) paragraph reads correctly; the sentence on thermal detections in GRB131014A and GRB231129C; the $10^{8}$ cm sentence ends "required only for the first pair".
8. Conclusions: ratios "1.1 to 3.0" and "2.7 to 9.4"; the rewritten thermal-component sentence.
9. Appendix, "GRB parameters" introduction: GRB231129C is described as detected in $T_{90}$, TR1 and EX0, not in TR2 or EX1.

**Where** (source line, PDF page; build of 2026-12-14 00:11):
- 1: `s1:22` p.2, `s1:62` p.3
- 2: `s2:11` p.3, `s2:43` p.4
- 3: `s4:30` p.8, `s4:84` p.9
- 4: `s5:13` p.10
- 5: `s5:524` p.21
- 6: `photospheric_table.tex:7` p.23, `bb_fraction_table.tex:8` p.20, `abs:11` p.1, `s2:11` p.3, `s5:12` p.10, `s5:202` p.14, `s5:493` p.21, `s5:838` p.28, `s6:12` p.31, `bb_fraction_range_table.tex:7` p.21, `outflow_stage1_table.tex:6` p.29, `photospheric_radius_range_table.tex:6` p.26
- 7: `s6:18` p.31, `s6:22` p.31, `s6:80` p.34, `s6:94` p.34
- 8: `s7:25` p.36
- 9: `main:73` p.42

**Why:** a failed check means a statement still disagrees with the data or the cited source, or a layout fault from the longer text.

**Source-checked 2026-11-29** (not visual): a build of an isolated copy has no errors and no undefined citations or references (one older duplicate-label warning); table differences are caption wording only.

Status: **PENDING**

---

### V-030 — 2026-11-29 — Review findings, section 2: stage 2 timescales (BUG-28)

**What changed:** abstract, sections 5-7, stage 2 table, `fig:norris_fits`.

**What to check:**

1. Abstract, section 6 and conclusions read $16$--$63$ for GRB080916C; no "19--63", "seventeen" or "five episodes that use" remains (the sentence on GRB080916C's five episodes without a blackbody stays).
2. Stage 2 table: TR4 $16.3_{-5.2}^{+5.6}$ and EX1 $18.7_{-3.2}^{+3.6}$ with no dagger or double dagger; TR5 $24.8_{-5.2}^{+6.7}$ with dagger.
3. Section 5 (outflow): TR4/EX1 timescales $1.19_{-0.47}^{+0.24}$ and $1.60_{-0.22}^{+0.21}$ s; sixteen of forty-five; $1$--$6$ keV; "three episodes"; factors $0.34$--$0.56$ and $1.6$--$8.9$.
4. Section 5 (opacity): the "peaks within the episode" sentence, and the duration list including GRB080916C TR5.
5. `fig:norris_fits`, GRB080916C panel: five coloured pulses (2-6), legend clear of the data.

**Superseded in part (2026-12-13, V-048):** do not check items 1-3. The bound now uses fixed base radii, so the range ($16$--$63$), the stage 2 table values and the timescale paragraph are gone from the sources; check them through V-048. Items 4 and 5 still apply.

**Where** (source line, PDF page; build of 2026-12-14 00:11):
- 1-3: superseded
- 4: `s5:297` p.15
- 5: `s5:308` p.17

**Why:** a miss means text, table and figure disagree.

Status: **PENDING**

---

### V-031 — 2026-12-07 — Review findings, section 5 items 1-3: fitted energy range, SED range, median pure-fireball threshold

**What changed:** abstract, section 3 (opening), section 4 (`fig:butterfly` paragraph), section 5 (outflow composition), section 6, conclusions. No number from the pipeline changed.

**What to check:**

1. Abstract: "spectral fitting from 10 keV upward, using the LAT data of each interval up to its highest-energy photon (at most 27.4 GeV)"; no "10 keV--100 GeV" remains in the abstract.
2. Section 3, second sentence: the fitted LAT range, from 100 MeV to an upper channel edge set by the highest-energy photon, "between 126 MeV and 31.6 GeV, so no fit extends to 100 GeV"; units render.
3. Section 4: the SEDs of `fig:butterfly` are described over 10 keV to 10 GeV (the figure's x-axis also ends at $10^7$ keV).
4. Section 5 (outflow): "$\sigma_0\approx0$ for the median episode of the burst"; "pure-fireball radius of that episode"; the new sentence "individual episodes evaluated at it give $1+\sigma_0=0.33$--$1.37$" after the list of thresholds.
5. Section 6 and conclusions: the median episode needs no magnetisation at the pure-fireball $r_0$; section 6 gives $0.33$--$1.37$ and "an $r_0$ well above it".

**Superseded in part (2026-12-13, V-047):** in item 4, "$\sigma_0\approx0$ for the median episode of the burst" is no longer in section 5; "pure-fireball radius of that episode" and $0.33$--$1.37$ still apply. In item 5, section 6 now reads "the median episode is consistent with $\sigma_0=0$", and the conclusions say the median episode has no physical solution below the burst's pure-fireball radius. Items 1-3 still apply.

**Where** (source line, PDF page; build of 2026-12-14 00:11):
- 1: `abs:3` p.1
- 2: `s3:5` p.4
- 3: `s4:72` p.9
- 4: `s5:443` p.19, `s5:832` p.27
- 5: `s6:92` p.34, `s7:28` p.36

**Why:** a miss means the text still claims a 100 GeV fit or SED range, or a threshold that holds for every episode.

Status: **PENDING**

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

**Superseded in part (2026-12-13, V-048):** do not check items 5 and 6 (the stage 2 values, "sixteen of the forty-five" and the range "1.1--23"); the table now has three fixed base radii and the GRB140206B range is $3.1$--$16$. Items 1-4 still apply.

**Where** (source line, PDF page; build of 2026-12-14 00:11):
- 1: `s5:294` p.15
- 2: `s5:308` p.17
- 3: `s3:73` p.7
- 4: `lorentz_table_unknown_z.tex:24` p.18, `lorentz_table_limit_b_unknown_z.tex:24` p.18
- 5-6: superseded

**Why:** a miss means the text, tables and figures disagree after the refit.

Status: **PENDING**

### V-033 — 2026-12-10 — Review findings, sections 5-7: wording, number and spelling corrections

**What changed:** abstract and sections 1-7 (`tex_files/`), text only; no pipeline number changed.

**What to check** (rendered PDF):
1. Abstract and conclusions: the rest-frame $f_\mathrm{BB}$ of GRB 080916C reads $0.08$--$0.10$ (was $0.07$--$0.10$; the smallest value is 0.0751); the observer-frame $0.05$--$0.07$ is unchanged.
2. Section 6, rest-frame paragraph: GRB 140206B lies within GRB 131014A's range "from $z\gtrsim1.9$ onward" (was $z\gtrsim3$; both episodes inside from $z=1.91$).
3. Section 6, GBM-only paragraph: "a factor of $\approx2300$--$3700$ below the LAT band" (was "four orders of magnitude"); the `gbmonly` figure caption calls the joint-fit markers "(red)".
4. Section 5.6: after the $z=1$ sentence, two new sentences: the offset grows towards $z=7$ because GRB 080916C's radii are fixed at its measured redshift while the others scale with the assumed one, and relative to GRB 140206B it does not depend on $z$.
5. Conclusions: the $\Gamma_{\min}$ sentence now describes the pulse assigned to the highest-energy photon, with "single dominant pulse" gone.
6. Spacing: "The quoted $E_\mathrm{iso}$ values", "the derived $E_\mathrm{iso}$ values", "GRB 080916C ($z=4.35$)" in section 5.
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
