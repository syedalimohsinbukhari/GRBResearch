# Historic archive — VERIFY.md entries V-001 to V-063

Archived 2026-12-10 (UTC) from `VERIFY.md`: every entry from 2026-08-31 to 2026-10-25, all CONFIRMED, preserved **verbatim** below
(only the `V-XXX` IDs added the same day, and the ordering: by ID, which is date order, not the old file order).
Archival reference only; the live queue, the status key and the full index (including these rows) are in `VERIFY.md`.
V-023 to V-031 (2026-11-25 to 2026-12-07, all CONFIRMED) were appended verbatim on 2026-12-18 (UTC), at the user's request.
V-029 to V-031 end with a closing note on the differences found against the source when they were closed (2026-12-15).
V-032 to V-044 (2026-12-08 to 2026-12-13, all CONFIRMED) were appended on 2026-12-24 (UTC), at the user's request.
V-045 and V-046 (2026-12-13, both CONFIRMED) were appended on 2026-12-26 (UTC), at the user's request.
V-050 and V-051 (2026-12-13 and 2026-12-14, both CONFIRMED) were appended on 2026-12-26 (UTC), at the user's request; V-047 to V-049 (2026-12-13, all CONFIRMED) followed later the same day and were placed before them, in ID order.
V-052 (2026-12-26, CONFIRMED) was appended on 2026-12-26 (UTC), at the user's request.
V-053 (2026-12-26) and V-054 (2026-12-27), both CONFIRMED, were appended on 2026-12-27, at the user's request.
V-055 (2026-12-27, CONFIRMED) was appended the same day, at the user's request.
V-056 (2026-12-27) to V-063 (2026-12-28), all CONFIRMED, were appended on 2026-12-28, at the user's request.
New entries are never written here; closed ones are appended.

---

### V-001 — 2026-08-31 — Protassov caveat for ΔC-stat threshold (weakness #4)

**What changed:** `GRBResearchPaper/tex_files/section-4-joint-analysis-results.tex`, end of §4.2
(`subsec:best-models`) — two new sentences after the existing ΔC-stat threshold paragraph. New bib entry `Protassov2002`
added to `GRBResearchPaper/ref.bib`.

**What to check:** §4.2 "BEST models", after the paragraph ending "...requiring ΔC-stat ≥ 28.74." — confirm two new
sentences citing Protassov et al. (2002) and Guiriec (2011)/Fana Dirirsa (2019) as precedent. Confirm
`\citet{Protassov2002}` resolves.

**CONFIRMED (2026-09-03, source + build-artifact check):** `section-4-joint-analysis-results.tex` lines 30–31 have
exactly these two sentences, immediately after the Δk=2/Δk=4 threshold paragraph (line 28) — "...requiring ΔC-stat ≥
28.74" appears at line 28, matching the described anchor point closely (one paragraph break earlier than described, same
location in practice). `Protassov2002` appears as a proper `\bibitem[{{Protassov} {et~al.}(2002)...}]{Protassov2002}`
entry in the rebuilt `out/main.bbl`, and `out/main.log` shows 0 undefined citations after the final pass — resolves
correctly. No visual-only component to this entry (no figure/table).

Status: **CONFIRMED** (2026-09-03)

---

### V-002 — 2026-08-31 — Rest-frame f_BB, revised "3-4x" claim, new table/figure (weakness #2)

**What changed:**

- `GRBResearchPaper/tex_files/section-5-data-analysis.tex`, §5.2 (`subsec:bb-fraction`): rewrote the $f_\mathrm{BB}$
  definition paragraph to add the rest-frame definition and z-sweep description; added a new figure block
  (`fig:bbfraction-rest-vs-z`, `images/section5/bb_flux_fraction_rest_vs_z.png`); rewrote the "most thermally dominated"
  paragraph (previously one sentence, now three) to report both observer- and rest-frame multipliers and the robustness
  statement.
- `GRBResearchPaper/tex_files/generated/bb_fraction_table.tex`: regenerated — now `table*` (was `table`), with new $z$
  and $f_\mathrm{BB}^\mathrm{rest}$ columns and a dagger footnote for fiducial-redshift rows.
- `GRBResearchPaper/images/section5/bb_flux_fraction.png/.pdf`: regenerated (same figure, now deduplicated to one point
  per episode rather than one per swept z internally — visually should be unchanged from before).
- `GRBResearchPaper/images/section5/bb_flux_fraction_rest_vs_z.png/.pdf`: new figure.
- `GRBResearchPaper/tex_files/abstract.tex`, `section-6-discussion.tex`, `section-7-conclusion.tex`: revised sentences
  reporting both bands' numbers (abstract/conclusion) or a robustness-confirmation sentence (discussion).

**What to check:**

1. §5.2 renders two figures now (`fig:bbfraction`, unchanged in appearance, and the new `fig:bbfraction-rest-vs-z` — a
   redshift-swept curve plot with three burst panels/color groups, dotted vertical line at z=2). **CONFIRMED by user (
   2026-09-04)**.
2. Table 4 (`tab:bbfraction`) now has eight columns (Model, Episode, z, kT, F_BB, F_total, f_BB^obs, f_BB^rest) spanning
   the full-text width (`table*`), with a `†` marking fiducial-z rows and a footnote explaining it. **CONFIRMED** by
   reading `tex_files/generated/bb_fraction_table.tex` directly — exactly 8 columns, `table*`, `\dagger` footnote
   present on every fiducial-z row.
3. §5.2's "most thermally dominated" paragraph: confirm it reads as three sentences ending "...raising its rest-frame
   thermal fraction more than GRB231129C's." **CONFIRMED** — `section-5-data-analysis.tex` lines 269–272, exactly three
   sentences, correct ending.
4. Abstract: confirm it now says "...three to four times... in a fixed observer-frame band... and roughly two to three
   times in a fixed rest-frame band..." **CONFIRMED** — `abstract.tex` line 9, exact wording present.
5. Conclusion (§7): same check as the abstract. **CONFIRMED** — `section-7-conclusion.tex` line 9, same wording.
6. Discussion (§6, end of the "strong/persistent" paragraph): confirm one new sentence about the ranking being unchanged
   under a rest-frame band. **CONFIRMED** — `section-6-discussion.tex` line 12.
7. No leftover reference to the old single-sentence "3-4x" wording anywhere. **CONFIRMED** by grep across `tex_files/` —
   every occurrence of "three to four times the thermal fraction of" is immediately followed by "in a fixed
   observer-frame band".

**Also found while checking this pass (2026-09-03):** the `f_BB` range quoted in three places (`abstract.tex` line 8,
`section-5-data-analysis.tex` line 266, `section-7-conclusion.tex` line 8) said "$0.050$ to $0.247$", but the
regenerated `bb_fraction_table.tex` (after the deterministic-seed rerun) actually tops out at $0.2462$, i.e., $0.246$ — a
0.001 staleness from the reseeding not being back-propagated into the hardcoded prose range. **Fixed**: all three now
read "$0.050$ to $0.246$".

**Why:** This revises the paper's headline cross-burst thermal-dominance claim across four files based on a new Monte
Carlo computation — exactly the kind of content change a clean compile doesn't verify, but one that source-reading plus
checking the generated table against the prose numbers *can* verify without opening the PDF, backed by the user's direct
visual confirmation for the one item that couldn't be.

Status: **CONFIRMED** (2026-09-04, source and user visual confirmation — one stale number found and fixed along the way)

---

### V-003 — 2026-08-31 — Synchrotron/multi-break alternative caveat (weakness #3)

**What changed:** `GRBResearchPaper/tex_files/section-1-introduction.tex` (new paragraph after the photospheric-evidence
literature review, before the Amati-relation paragraph); `GRBResearchPaper/tex_files/section-6-discussion.tex` (one new
sentence after the "line of death" sentence in the GRB131014A/GRB231129C discussion). New bib entries `Oganesyan2018`,
`Ravasio2018`, `Burgess2020` in `ref.bib`.

**What to check:**

1. Introduction: confirm the new 5-sentence paragraph appears, citing all three new references, and that it explicitly
   states the synchrotron-break model was *not* fit against this paper's data. **CONFIRMED** —
   `section-1-introduction.tex` lines 35–39, exactly 5 sentences, cites all three, and line 39 explicitly disclaims
   fitting a 2SBPL/synchrotron-break model against this paper's own data.
2. Discussion §6: confirm the one-sentence caveat appears immediately after "...line of death, which further reduces the
   spectral leverage available to separate the two components." **CONFIRMED** — `section-6-discussion.tex` line 27,
   immediately follows.
3. All three new citations resolve correctly (author/year, not "?"). **CONFIRMED** — all three (`Oganesyan2018`,
   `Ravasio2018`, `Burgess2020`) appear as proper `\bibitem` entries in the rebuilt `out/main.bbl`, and `out/main.log`
   shows zero undefined citations after the final pass.

**Why:** Source read plus the rebuilt `.bbl`/`.log` (from your non-draft rebuild, 2026-09-03) confirm both the text and
the citation resolution without needing a PDF read. Nothing purely visual to check in this entry — no new figure or
table.

Status: **CONFIRMED** (2026-09-03, source + build-artifact check)

---

### V-004 — 2026-08-31 — Supplementary-PL clarification (weakness #5)

**What changed:** `GRBResearchPaper/tex_files/section-4-joint-analysis-results.tex`, §4 opening paragraph — one
ambiguous sentence expanded into two: the Fermitools origin of the supplementary power-law term, and the statistical
reason BASE+PL is not tested as an independent branch (it's not nested with BASE+BB, so a direct likelihood-ratio
comparison between them isn't well-defined; a PL component is instead only added as a nested extension on top of an
accepted BASE+BB). Kept deliberately brief per the user's instruction — no project history (an earlier, pre-repo
symmetric-grid exploration) in the paper text; that stays in `HISTORIC_PAPER_REVIEW.md` (§review-resolution.md)/`HANDOFF.md` only.

**What to check:** §4 "Joint Analysis" opening paragraph — confirm the two-sentence version reads clearly and matches
the already-existing stepwise-procedure text a few lines below it (§4.2 "BEST models": BASE→BASE+BB at Δk=2,
BASE→BASE+BB+PL at Δk=4, then the stepwise BASE+BB→BASE+BB+PL at Δk=2) without contradicting or duplicating it.

**Discrepancy found (2026-09-03, source-checked), then resolved same day:** the actual sentence at
`section-4-joint-analysis-results.tex` line 10 is one sentence, not the two-sentence Fermitools-origin expansion this
entry originally described. Checking `HISTORIC_PAPER_REVIEW.md` (§review-resolution.md) item #5 (missed on first pass) shows this was already fully
investigated and decided on **2026-09-01**: the two-sentence version was found not to have survived into the file (cause
undetermined — possibly a manual edit), and the user explicitly chose to close it as-is rather than restore the fuller
wording, because the complete explanation made the paragraph "quite complex." The reasoning itself is preserved in
`HISTORIC_PAPER_REVIEW.md` (§review-resolution.md) #5, items 1–4, and reconfirmed directly by the user on 2026-09-04: (1) the supplementary PL
term's origin is `fermitools`' own LAT-band power-law characterization, used to make LAT data RMFIT-compatible; (2)
BASE+PL was deliberately never tested as an independent branch — BASE+PL and BASE+BB both add 2 dof to BASE along
different, non-hierarchical branches, so they aren't directly comparable via a likelihood-ratio test the way
BASE→BASE+BB or BASE+BB→BASE+BB+PL are; only the latter nested chain (same root/stem throughout) is statistically
well-defined, so that's the one kept. The user will handle any reviewer pushback on this point directly rather than have
the paper text carry the full reasoning.

**Why:** Content and scope both resolved — this was never a live gap, just a VERIFY.md entry written without checking
the prior decision already on record.

Status: **CONFIRMED** (2026-09-04 — decision already final as of 2026-09-01, per `HISTORIC_PAPER_REVIEW.md` (§review-resolution.md) #5; no
paper-text change needed)

---

### V-005 — 2026-09-01 — Priority 3 editorial/consistency pass (all 8 items)

**What changed:**

- `section-1-introduction.tex`: "three criteria" → "two criteria"; "25 units" → "28.74 units"; new sentence +
  `\input{tex_files/generated/fluence_table}` (new `tab:fluence`) right after the two selection criteria.
- `section-3-data-preparation-and-analysis.tex`: four "10°" ROI mentions (lines 88, 96, 106, 115) → "12°", matching the
  12° already stated at line 72 and every `LAT_analysis/*/fit_results_*.txt`.
- `section-4-joint-analysis-results.tex`: `\sbpl` citation now `\citep[\sbpl]{Ryde1999, Kaneko2006}` (was `Ryde1999`
  alone); "credible interval"/"posterior samples" language (lines 56, 65, 66) replaced with "Monte Carlo-propagated
  interval"/"Monte Carlo parameter samples".
- `section-5-data-analysis.tex`: the Γ_min "systematically weaker" sentence rewritten to note the bound isn't strictly
  monotonic (spectral-index dependence can offset the $t_v$ effect), citing GRB080916C's T90-vs-TR3 near-tie
  in `tab:lorentz`.
- `tex_files/generated/amati_relationship_table.tex`, `bb_fraction_table.tex`, `photospheric_table.tex`: regenerated —
  caption-text-only changes (MCMC→Monte Carlo wording; kT-provenance cross-reference between the latter two), no data
  values changed.
- `tex_files/generated/fluence_table.tex`: **new** — 4-row table (one per burst, T90 only), from a corrected
  `grb_fluence.py` run (8 keV–40 MeV band, was silently 10 keV–1 MeV).

**What to check:**

1. Introduction: "selected to satisfy two criteria simultaneously" (not "three"); "$\Delta C$-stat criterion of 28.74
   units" (not "25"); new `tab:fluence` right after the selection-criteria list. **CONFIRMED** —
   `section-1-introduction.tex` lines 47, 60, 53–57. Fluence values now read 1.6643/1.7374/2.3808/0.7852 (were
   1.6644/1.7382/2.3810/0.7854) — a ~0.01% shift from the deterministic-seed rerun reviewed and committed this session,
   not a content change.
2. §3 (data preparation): all four per-burst "ROI" mentions now read 12°. **CONFIRMED** —
   `section-3-data-preparation-and-analysis.tex` lines 88, 96, 106, 115, all 12°, matching the definition at line 72.
3. §4 (Joint Analysis): SBPL citation now shows two references; no "credible interval"/"posterior samples" anywhere.
   **CONFIRMED** — line 8 has `\citep[\sbpl]{Ryde1999, Kaneko2006}`; project-wide grep across `tex_files/` finds zero
   remaining "credible interval", "posterior samples", or "MCMC".
4. §5 (data analysis), Γ_min paragraph: confirm it doesn't contradict `tab:lorentz`'s printed values. **CONFIRMED** —
   `tex_files/generated/lorentz_table.tex` shows T90 = 507 (highest) and TR3 = 504 (its closest time-resolved
   competitor, within error bars) — the text's "comparable to, rather than weaker than" claim is accurate.
5. `tab:eiso` caption says "Monte Carlo samples", not "MCMC". `tab:bbfraction`/`tab:photospheric` kT-provenance
   cross-reference. **CONFIRMED** by direct read of all three generated `.tex` files — correct wording, cross-reference
   present.
6. `\citet{Kaneko2006}` resolves alongside `Ryde1999`. **CONFIRMED** — proper
   `\bibitem[{{Kaneko}...(2006)...}]{Kaneko2006}` entry present in the rebuilt `out/main.bbl`.

**Why:** All six checks above are text/reference-resolution checks, verifiable from source plus the rebuilt `.bbl`
/generated `.tex` files without reading the PDF — done 2026-09-03. Nothing purely visual in this entry (no new figure,
only a small 4-row table whose content is already source-confirmed).

**Also observed, resolved 2026-09-03:** the appendix-block discrepancy flagged here has been investigated and closed —
see `HISTORIC_PAPER_REVIEW.md` (§review-resolution.md) item #1, now updated to CLOSED. The appendix was intentionally re-activated by you directly
in commit `464a747` (2026-09-01), not left commented out; it has since grown (the seeding-table section was added on top
of it 2026-09-03).

Status: **CONFIRMED** (2026-09-03, source + build-artifact check — no visual-only items remain in this entry)

---

### V-006 — 2026-09-01 — GRB080916C-vs-literature paragraph, Amati softening, N=4 overclaiming pass, one citation fix (weaknesses #8, #9, #10)

**What changed:**

- `section-6-discussion.tex`: new paragraph after the GRB080916C photospheric-radius sentence, comparing this paper's BB
  detections and $\Gamma$ values to `Abdo2009FermiObservations080916C` and `Guiriec2015`; also softened "This confirms
  that population-level studies... will systematically underestimate..." → "This illustrates how population-level
  studies... can underestimate...".
- `section-7-conclusion.tex`: same softening as above, same sentence.
- `section-5-data-analysis.tex` (§5.2 Amati subsection): softened "confirming...physically self-consistent" →
  "consistent with...physically self-consistent"; added two sentences on time-resolved-Amati validity (Basak & Rao
  2012's r=0.80→0.37→0.89 statistic; Ghirlanda et al. 2010 on the Yonetoku relation) and why this paper's Bayesian-block
  TR/EX episodes sit at the pulse scale where the relation is expected to hold.
- `abstract.tex`: same Amati softening (one sentence); "...component of prompt GRB spectra" → "...component of prompt
  emission in this sample".
- `section-1-introduction.tex`: "we test whether photospheric emission is a universal or selective feature..." →
  case-study framing without "universal"; separately, the GRB120323A sentence's citation fixed from
  `\citet{Guiriec2015}` (wrong paper — that key is GRB080916C) to `\citet{Guiriec2013}` (the real GRB120323A paper,
  newly added to `ref.bib`).
- `ref.bib`: three new entries — `Guiriec2013`, `BasakRao2012`, `Ghirlanda2010`.

**What to check:**

1. §6 Discussion, right after "...placing this burst squarely within the range reported for other Fermi GRBs with
   confirmed photospheric components": confirm a new paragraph discussing Abdo (2009) and Guiriec (2015), ending with
   the $\Gamma_{\min}=507$-vs-thermal-$\Gamma$ comparison and a resolving table cross-reference. **CONFIRMED** —
   `section-6-discussion.tex` lines 17–22, immediately follows that sentence, cites both, ends on the Γ_min=507
   comparison with `\cref{tab:lorentz}` (resolves per `out/main.log`, 0 undefined refs).
2. §5.2 Amati subsection: softened sentence plus two new sentences citing Basak & Rao (2012) and Ghirlanda et al.
   (2010). **CONFIRMED** — `section-5-data-analysis.tex` lines 154–155; both citations present as proper `\bibitem`
   entries in `out/main.bbl`.
3. Abstract: "consistent with the physical self-consistency"; "...in this sample". **CONFIRMED** — `abstract.tex` lines
   11, 13.
4. Introduction: case-study framing without "universal"; GRB120323A cites Guiriec (2013). **CONFIRMED** —
   `section-1-introduction.tex` lines 32, 63.
5. §6/§7: both copies read "illustrates how... can underestimate". **CONFIRMED** — `section-6-discussion.tex` line 70,
   `section-7-conclusion.tex` line 18.
6. Reference list: `BasakRao2012`, `Ghirlanda2010`, `Guiriec2013` correctly formatted. **CONFIRMED** — all three present
   as proper `\bibitem` entries in the rebuilt `out/main.bbl` (checked directly, not via `pdftotext`).

**Why:** All six items above are text/citation checks, fully verifiable from source plus the rebuilt `.bbl`/`.log`
without a PDF read — redone 2026-09-03 against the fresh non-draft build (the original `pdftotext` spot-check mentioned
above predates that rebuild, so this source check supersedes it). Nothing purely visual in this entry — no new figure or
table.

Status: **CONFIRMED** (2026-09-03, source + build-artifact check)

---

### V-007 — 2026-09-01 — GRB131014A off-axis-angle robustness write-up (weakness #6)

**What changed:**

- `section-6-discussion.tex`: five new paragraphs inserted after the existing GRB131014A/GRB231129C
  shallow-shoulder/synchrotron-alternative paragraph, before the GRB140206B paragraph. States the off-axis coincidence
  (70° off-axis for the entire T90, same burst where every episode is BB-augmented) plainly; rules out the direct
  LAT-effective-area mechanism (LAT sensitive only above 100 MeV vs. this burst's kT_BB ≈ 27–44 keV); introduces the
  GBM-only refit as the test for the remaining indirect joint-likelihood pathway; reports the result (same model wins,
  kT_BB consistent within 1σ, Δ-C-stat clears threshold by a wide margin and is actually *higher* without LAT in every
  episode).
- Two new figures embedded: `fig:gbmonly-kt` (kT_BB, joint vs. GBM-only) and `fig:gbmonly-cstat` (Δ-C-stat vs. the 28.74
  threshold, log scale), both `\citep{Atwood2009}`-adjacent text but no new bib entries — `Atwood2009` was already cited
  elsewhere in the paper for the LAT's 100 MeV threshold, reused here.
- New folder `images/section6/` (first Discussion-section figures in this paper) holding
  `gbm_only_refit_kt_comparison.pdf/.png` and `gbm_only_refit_delta_cstat.pdf/.png`, copied from
  `GRBResearchWork/codes-for-paper/gbm_only_refit/`.

**What to check:**

1. §6 Discussion, right after "...a competing explanation we have not tested against our fits": confirm five new
   paragraphs, covering the off-axis coincidence, the energy-band rebuttal, the indirect-pathway caveat, the GBM-only
   test description, and the result — before the GRB140206B paragraph starts. **CONFIRMED** — `section-6-discussion.tex`
   lines 29–30, 31, 32, 34–35, 55–57 are exactly these five paragraphs in this order, immediately after line 27's caveat
   sentence and before line 59's GRB140206B paragraph.
2. Both new figures render legibly at column width, and whether the "Fit type"/"Episode" legends are actually illegible
   or just tight. **CONFIRMED by user (2026-09-04)** — both figures render, legends fine.
3. `\Cref{fig:gbmonly-kt}` and `\cref{fig:gbmonly-cstat}` resolve to actual figure numbers. **CONFIRMED** via
   `out/main.log` (0 undefined references after the final pass).
4. The `\qty{100}{\mega\electronvolt}` and `\SI{70}{\degree}` values render correctly. **CONFIRMED by user (
   2026-09-04)**, plus macro usage confirmed present in source (lines 29, 31).
5. Numbers in text match the figures. **CONFIRMED** — text values verified from source (line 55–56); user confirmed
   2026-09-04 that §7.2's LAT-photon-correction writing is proper against the rendered figures.

**Why:** All items now confirmed — text/reference checks from source plus `out/main.log`, and the remaining visual items
(legend legibility, figure rendering) confirmed directly by the user against their completed rebuild.

Status: **CONFIRMED** (2026-09-04, source + user visual confirmation)

---

### V-008 — 2026-09-03 — RNG-seeding paper integration: paragraph, caption seeds, appendix table

**What changed:**

- `tex_files/section-5-data-analysis.tex`: two new sentences after the existing cosmology sentence (right before the $k$
  -correction equation), introducing the per-script deterministic seeding scheme and pointing to the new appendix table.
- Seven figure captions gained a trailing "Monte Carlo seed: N (\cref{tab:seed_table})" sentence:
  `fig:peakenergybestall` (2933599809), `fig:amati_relationship` (3271127181), `fig:bbfraction` and
  `fig:bbfraction-rest-vs-z` (668559939, same script), `fig:photospheric` (3315768413), `fig:butterfly` in
  `section-4-joint-analysis-results.tex` (2000318690). `fig:gamma_comparison` instead got a sentence noting its three
  constituent scripts each have an independent seed, listed in the table (it plots pre-computed CSVs from three other
  scripts, so no single seed applies to it).
- Both `gbm_only_refit` figures (`fig:gbmonly-kt`, `fig:gbmonly-cstat` in §6) were deliberately **not** given a seed
  citation — checked the actual plotting code, not just the caption: `kt_bb_err_keV` is a raw RMFIT fit-covariance error
  and $\Delta$C-stat is a deterministic fit-statistic difference, so neither figure actually plots an MC-derived
  quantity, even though the producing script does MC elsewhere (for content not shown as a figure in this paper).
- New generator `GRBResearchWork/codes-for-paper/seed_table_to_latex.py` (root-level, not inside a topic folder, at the
  user's direction — the table spans every topic folder's scripts) computes every seed live via `seed_from_name` rather
  than hardcoding, and writes `seed_table.csv` + `seed_table.tex`.
- New appendix: `main.tex` gained a third appendix section, "Monte Carlo seeds" (`\label{sec:seed-table}`), `\input`-ing
  a new thin wrapper `appendices/appendix_seeding_table.tex`, which in turn `\input`s the generated
  `tex_files/generated/seed_table.tex`.

**Correction (2026-09-03, source-checked):** the table is **9 rows**, not 11 as originally logged here.
`codes-for-paper/seed_registry.yaml` has 11 total script entries, but 2 sit under separate `unused:`/`dormant:`
top-level keys (`kt_epeak_correlation` — "not referenced by any figure or table in the current draft";
`norris_pulse_fit_tv` — the in-progress Phase 5 variability-timescale work, "no caller anywhere in codes-for-paper/"),
not the main mapping the generator iterates. Since neither has a real `cref` to print, the generator correctly excludes
them rather than emitting rows with blank Fig./Table cells. The "11-row, for completeness" framing in the original
bullet above was never actually implemented this way — this is the current, correct behavior, not a bug.

**What to check:**

1. The new appendix section ("Monte Carlo seeds") renders as a third appendix, after "GRB parameters", with a visible
   9-row table spanning the full page width. **CONFIRMED by user (2026-09-04)**.
2. Every `\cref{tab:seed_table}` in the body/captions resolves to the correct appendix table number, not "??" or a wrong
   section. **CONFIRMED** via `out/main.log` (0 undefined references/citations after the final pass) and
   `out/main.aux` — source-checkable, no PDF read needed.
3. The seven caption additions read naturally as a trailing sentence, not awkwardly tacked on. **CONFIRMED** by reading
   the source directly (`section-5-data-analysis.tex` lines 30, 147, 249, 259, 310;
   `section-4-joint-analysis-results.tex` line 58) — all seven read as clean trailing sentences.
4. `fig:gamma_comparison`'s new sentence reads clearly against the existing caption text above it. **CONFIRMED** by
   source read (`section-5-data-analysis.tex` line 221).
5. The two `\ac{GBM}` and multi-label `\cref{fig:bbfraction,fig:bbfraction-rest-vs-z}`-style entries render as expected.
   **CONFIRMED by user (2026-09-04)**, on top of the source-level reasoning above (GBM already expanded earlier in the
   body; multi-figure cref is standard, already-used syntax).

**Why:** All items are now confirmed — text/reference checks from source plus `out/main.log`/`out/main.aux`, and the
remaining layout items are confirmed directly by the user against their completed rebuild.

Status: **CONFIRMED** (2026-09-04, source + user visual confirmation)

---

### V-009 — 2026-09-04 — Third panel ($r_\mathrm{ph}$ vs $z$) added to Figure 10 (`fig:photospheric`)

**What changed:**

- `GRBResearchWork/codes-for-paper/photospheric_radius/pe_er_photosphere.py`: `make_plot()` now
  plots $r_0 (z)$, $\Gamma (z)$, **and $r_\mathrm{ph} (z)$** (was 2 panels, now 3) — same per-episode
  curve/marker/error-band treatment as the existing two panels, `r_ph` was already computed and in the CSV, just not
  plotted. `figsize` widened `(12.5,5.0)`→`(18.0,5.0)`; legend-column layout fraction rescaled proportionally so its
  absolute width is unchanged.
- Regenerated `pe_er_photosphere.png/.pdf` — **CSV is byte-identical to before** (`git diff --stat` on the `.csv` shows
  no changes), confirming this is a plot-only change, no new/different computation.
- Synced into `GRBResearchPaper/images/section5/pe_er_photosphere.png` via `codes-for-paper/sync_paper_assets.py` (the
  project's registered-asset sync tool, not a hand-copy).
- `section-5-data-analysis.tex`, `fig:photospheric` caption: "Base radius $r_0$ (left) and bulk Lorentz factor $\Gamma$
  (right)" → names all three panels, left/middle/right.
- **Also synced in the same pass** (pre-existing, already-made changes in `GRBResearchWork` from a prior session, just
  not yet copied over — not something this session authored): seed-citation additions to `tab:eiso`, `tab:lorentz`,
  `tab:lorentz_limit_b` captions and matching `tab:seed_table` cross-reference updates. Confirmed benign by diff before
  accepting (each is a 1-line addition of "(seed N)" to an existing sentence, or a `\cref` list extension) — flagged
  here for transparency since `sync_paper_assets.py` syncs everything registered, not just what this session touched.

**What to check:**

1. Figure 10 (`fig:photospheric`) now shows three panels side by side (r_0, Γ, r_ph), same visual style/legend as the
   existing two, at readable size/resolution across the full page width.
2. Caption reads "Base radius $r_0$ (left), bulk Lorentz factor $\Gamma$ (middle), and photospheric
   radius $r_\mathrm{ph}$ (right)" — grammatically clean, no leftover "left/right" pairing.
3. The new $r_\mathrm{ph}$ panel visually matches the numbers already stated in prose (the item-4 rewrite immediately
   following this figure): GRB080916C's points should sit near the bottom of the swept bursts' curves at low $z$ and
   clearly below them at $z=2$, visually demonstrating the "offset shrinks toward overlap at low $z$" claim.
4. The three unrelated 1-line seed-citation additions (`tab:eiso`, `tab:lorentz`, `tab:lorentz_limit_b`) render as clean
   trailing additions, not awkward insertions.

**Why:** This closes a real gap the user identified directly — the paper argues extensively about $r_\mathrm{ph} (z)$
behavior (item 4 above) without ever showing $r_\mathrm{ph} (z)$ itself, only $r_0 (z)$ and $\Gamma (z)$. A bare
`pdflatex` pass compiled clean (0 errors, 29 pages, unchanged from the item-4 edit) — confirms LaTeX/image-path validity
only; the figure's visual legibility at 3-panel width needs the user's own look, hence PENDING.

Status: **CONFIRMED** (2026-09-06, user checked rendered PDF)

---

### V-010 — 2026-09-04 — r_ph "mild" z-dependence contradiction fixed with explicit z=0.5/z=5 numbers (quick-fixes item 4)

**What changed:** `section-5-data-analysis.tex`, §5.2 (`subsec:photospheric`):

- Line ~320: dropped "mild" (which contradicted the very next paragraph's order-of-magnitude offset claim); added a
  sentence quantifying the actual swing — $r_\mathrm{ph}$ varies by a uniform factor of $\approx4.2$ across the full
  swept range ($z=0.5$–$5.0$) for every episode, verified directly from `pe_er_photosphere.csv` (identical ratio,
  4.2032, for all 8 swept episodes across GRB131014A/GRB140206B/GRB231129C — not an estimate).
- The offset paragraph (previously 3 sentences, now 4): added explicit combined $r_\mathrm{ph}$ ranges for
  GRB131014A+GRB231129C at $z=0.5$ ($1.1$–$2.6\times10^{12}$~cm) and $z=5$ ($4.8$–$10.7\times10^{12}$~cm), computed from
  the same CSV (min/max across all thermally-detected episodes of both bursts at each z, not just T90). At $z=0.5$ this
  range **overlaps** GRB080916C's ($6.1$–$14\times10^{11}$~cm) rather than sitting an order of magnitude above it —
  turning the previous unsupported assertion ("should not be over-interpreted... scales with the assumed redshift") into
  a demonstrated result.
  (Superseded, source-checked 2026-10-20: the 2026-10-02 grid unification replaced these numbers; the current text, `section-5-data-analysis.tex` lines 366 and 402, quotes a factor $\approx2.4$ over $z=1$-$7$ and offset ranges $2.2$-$4.8\times10^{12}$~cm at $z=1$ and $5.1$-$11.4\times10^{12}$~cm at $z=7$. The Status below records the 2026-09-06 check of the old text.)
- Clarified that GRB140206B ($\approx7\times10^{11}$~cm) is *also* at an assumed fiducial $z=2$, same as
  GRB131014A/GRB231129C — it's grouped with GRB080916C by where its r_ph *lands* (in the
  literature's $10^{11}$–$10^{12}$~cm range), not because its redshift is measured. This was a point the user
  specifically asked to have clarified before applying the fix.

**What to check:**

1. §5.2, redshift-dependence paragraph: confirm it no longer says "mild," and instead states the $\approx4.2\times$
   swing factor.
2. §5.2, offset paragraph: confirm it now reads as 4 sentences with the two new numeric ranges
   ($1.1$–$2.6\times10^{12}$~cm at $z=0.5$; $4.8$–$10.7\times10^{12}$~cm at $z=5$), and that the conclusion ("should not
   be read as evidence of an intrinsically larger photosphere... a genuine comparison awaits a measured redshift") reads
   as a demonstrated finding rather than a bare assertion.
3. No other passage in the paper still calls this z-dependence "mild" (grep confirmed zero remaining occurrences of
   "mild" project-wide as of this edit).

**Why:** This resolves a direct self-contradiction the reviewer flagged (§6.6 — actually §5.2 — calls the dependence
"mild" one sentence before attributing an order-of-magnitude offset to that same dependence). A bare `pdflatex` pass
compiled clean (0 errors, 29 pages, unchanged from the item-1 edit) — confirms LaTeX validity only, not that the numbers
read correctly in context, hence this entry.

Status: **CONFIRMED** (2026-09-06, user checked rendered PDF)

---

### V-011 — 2026-09-04 — GRB231129C stepwise-selection sensitivity check (quick-fixes item 1)

**What changed:**

- `section-4-joint-analysis-results.tex`, §4.2 (`subsec:best-models`), after the stepwise sentence: three new sentences
  stating that the BASE-model choice is never revisited after \bb\ is added — only the preferred BASE's own \bb\
  extension is tested — framed as a deliberate two-stage working-group convention (fix the continuum family first, then
  ask only whether \bb\ improves that continuum), not an oversight. Cross-references the sensitivity check in §5.2.
- `section-5-data-analysis.tex`, §5.2 (`subsec:bb-fraction`), after the existing band-robustness sentence and before the
  GRB131014A paragraph: new paragraph reporting the diagnostic recomputation of $f_\mathrm{BB}$ using `\bandbb` instead
  of the selected `\sbplbb` for GRB231129C's T90/TR1/EX0 (the only three episodes behind this burst's headline range).
  `\bandbb` has a *lower* C-stat than the selected `\sbplbb` in all three (by 19/9/8 units — visible in
  `tab:GRB231129C-large`, unchanged), even though `\band` wasn't the preferred BASE model in any of them. Reports the
  resulting alternative range ($f_\mathrm{BB}\approx0.14$–$0.19$ obs, $\approx0.14$–$0.20$ rest) and states plainly that
  it overlaps GRB131014A's TR2 outlier ($f_\mathrm{BB}=0.127\pm0.013$) within $1\sigma$ at its lowest point
  (T90, $0.142^{+0.016}_{-0.014}$) — the ranking holds at the median, not sharply.
- **No data, CSV, table, or figure changes.** `\sbplbb` remains the officially reported BEST model and every number
  elsewhere in the paper (abstract, headline "3–4×" claim, `tab:bbfraction`, `fig:bbfraction`) is unchanged — this is a
  caveat/sensitivity-check addition only, not a numbers swap. The BAND_BB alternative numbers quoted above were computed
  directly from `results.json`'s existing `BAND_BB` fit for these three episodes via `bb_flux_fraction.py`'s own
  `compute_fraction()` (same MC machinery, same seed) in a one-off diagnostic run — not written to any script or CSV in
  the repo.

**What to check:**

1. §4.2: confirm the three new sentences read as a deliberate methodological choice, not a hedge, and that the
   cross-reference to §5.2 resolves to the correct section/subsection number.
2. §5.2: confirm the new paragraph sits between the "ranking is robust to comparison band" sentence and the GRB131014A
   paragraph, reads clearly, and the two numeric ranges (0.14–0.19 obs, 0.14–0.20 rest) don't visually clash with the
   primary 0.21–0.25 range stated one paragraph earlier — i.e., it should read as an explicit caveat, not a
   contradiction.
3. `\cref{tab:GRB231129C-large}` and `\grbthirteentenfourteenA's TR2` cross-reference resolve correctly (no "??").

**Why:** This directly addresses a referee-facing weakness in the paper's headline claim — the appendix table already
shows Band+BB beating the selected SBPL+BB by up to 19 C-stat units for the exact three episodes the "most thermally
dominated burst" claim rests on. A bare `pdflatex` pass compiled clean (0 errors, 29 pages, was 28) — that confirms
LaTeX validity, not that the new paragraphs read well or land in the intended spot, hence this entry.

Status: **CONFIRMED** (2026-09-06, user checked rendered PDF)

---

### V-012 — 2026-09-04 — kT rejection criterion (§4.2) + 2SBPL added to Conclusions future work (quick-fixes items 2, 5)

**What changed:**

- `section-4-joint-analysis-results.tex`, end of §4.2 (`subsec:best-models`), after the Protassov caveat paragraph: new
  sentence stating the physical rejection criterion for unphysically low blackbody temperatures ($kT \lesssim 15$\,keV,
  within a factor of a few of the \SI{10}{\kilo\electronvolt} NaI lower bound), cross-referencing
  `sec:data-preparation`. Motivated by two examples already in the appendix tables that satisfy $\Delta C\text{-stat}$
  /SAFE but were correctly excluded with no stated basis: GRB140206B Episode IV (`\sbplbb` $kT=5.11$\,keV,
  `\bandbb` $kT=4.97$\,keV) and GRB131014A EX1 (`\sbplbb` $kT=9.67$\,keV).
- `section-7-conclusion.tex`, future-work `enumerate` list: new 4th item citing the 2SBPL/synchrotron-break alternative
  (`Oganesyan2018`, `Ravasio2018`, `Burgess2020` — already cited elsewhere in the paper, no new bib entries needed) as
  unresolved, matching the Intro/§6 acknowledgment that it's a genuine untested competing explanation.

**What to check:**

1. §4.2, after "...following their use for the same BB-detection problem in Guiriec (2011) and Fana Dirirsa (2019)": one
   new sentence about the $kT \lesssim 15$\,keV rejection floor. Confirm it reads clearly as an additional, independent
   criterion (not folded into the ΔC-stat/SAFE discussion).
2. Conclusions (§7), future-work list: now 4 items, not 3. Confirm the new 4th item (2SBPL/synchrotron alternative)
   reads consistently with the existing Intro §1 and Discussion §6 mentions of the same citations, and doesn't duplicate
   their wording verbatim.

**Why:** Both are prose-only additions with no data/figure/table change. A bare `pdflatex` pass compiled clean (0
errors, 28 pages, only a pre-existing "multiply-defined labels" warning unrelated to these edits) — that confirms LaTeX
validity, not that the sentences read well or land in the right place, hence this entry.

**Source-checked 2026-09-06 (not a PDF read):** both additions confirmed present verbatim.
`section-4-joint-analysis-results.tex:37` has the $kT \lesssim 15$\,keV rejection sentence, reading clearly as an
independent criterion after the Protassov caveat paragraph, not folded into the ΔC-stat/SAFE discussion.
`section-7-conclusion.tex:39-40` has the new 4th future-work item citing `Oganesyan2018`/`Ravasio2018`/`Burgess2020`,
consistent with (not duplicating) the Intro/§6 mentions of the same citations.

Status: **CONFIRMED** (2026-09-06, source read; visual PDF layout not separately checked but content matches exactly)

---

### V-013 — 2026-09-06 — Time-integrated/time-resolved duration table (`table:time-integrated-duration`) automated; one numeric error fixed

**What changed:**

- New generator `GRBResearchWork/codes-for-paper/time_integrated_table/time_integrated_table.py`: reads `results.json`
  interval strings directly (no CSV needed — every cell is a raw interval boundary, nothing fit or MC'd) and emits the
  table, replacing a table that had been hand-typed with no generator anywhere in the repo.
- `GRBResearchPaper/appendices/time-integrated-table.tex` is now a two-line
  `\input{tex_files/generated/time_integrated_table}` wrapper, same pattern as `appendix_LAT_info.tex`/
  `appendix_seeding_table.tex`. `codes-for-paper/table_registry.yaml` moved this entry from `no_known_source` to
  `active`; `sync_paper_assets.py` now copies it automatically.
- Diffing the generator's output against the previously-published table caught a genuine transcription error:
  **GRB231129C's `EX0` and `TR1` rows both showed end time `1.792`; correct value is `3.136`** (per
  `results.json["GRB231129779"]`: `"EX0 -0.192_3.136"`, `"TR1 0.384_3.136"` — and by CLAUDE.md's own definition, `EX0`
  shares `TR1`'s end time, so the two must agree). Fixed automatically by the regenerated table; no other cell changed.
- Header row now uses the paper's `\grbxxxxxxx` macros (`tex_files/preamble.tex:128-131`) instead of literal
  `GRB080916C` text — those macros expand to exactly that text, so this is a zero-visual-diff consistency change, not a
  content change.
- Dropped the dead, already-commented-out "TR breakdown episodes" (`BR--A/B/C`) rows for GRB131014A — their values don't
  appear in `results.json` under either `GRB131014215` or `GRB131014215GBM`, and were never rendered (commented out) in
  the old table either.
- Full method notes in `GRBResearchWork/codes-for-paper/time_integrated_table/time_integrated_table.md`.
- Bare `pdflatex` compile check: 0 errors, 29 pages, unchanged page count from before this table's change — confirms
  LaTeX validity only, not the content below.

**What to check:**

1. Table `table:time-integrated-duration` (§3, "Time-integrated and time-resolved duration for the selected GRBs"):
   GRB231129C's `EX0` row and its `1` (TR1) row should now both show `-0.192` to `3.136` and `0.384` to `3.136`
   respectively (previously both ended at `1.792`).
2. No other cell in this table changed — every other GRB/episode combination should render identically to before.
3. GRB name header row renders as `GRB080916C`, `GRB131014A`, `GRB140206B`, `GRB231129C` (unchanged in appearance, now
   macro-driven).

**Why:** The old table's `1.792` value for GRB231129C was self-inconsistent with the paper's own stated `EX0`/`TR1`
relationship and with `results.json`; if the fix didn't actually render, that specific duration would still be wrong in
a published table.

**CONFIRMED by user (2026-09-06)** — checked against the rendered PDF. This also closes Issue 1 in
`HISTORIC_PAPER_REVIEW.md` (§GRBResearch_Issues_List.md) (the reviewer-flagged phantom "bin 2" for GRB231129C was exactly this transcription error).

Status: **CONFIRMED**

---

### V-014 — 2026-09-06 — Amati relation constants (Eq. 4/§5.2) corrected to match Fig. 8 and cited source

**What changed:** `GRBResearchPaper/tex_files/section-5-data-analysis.tex`, the paragraph right after Equation~\ref{eq:
amati_linear} (§"Amati relationship").

- Old text: $E_\text{0,p} = 300$ keV, $m = 0.5$, $k = 0$, cited to `\citep{Amati2006, Nava2012}` — self-inconsistent
  with the immediately preceding sentence ("Following Fana Dirirsa (2019)...") and matching no real source. This was
  Issue 2 in `HISTORIC_PAPER_REVIEW.md` (§GRBResearch_Issues_List.md).
- New text: $E_\text{0,p} = 950$ keV, $m = 1.16 \pm 0.37$, $k = 1.67 \pm 0.16$, cited to `\citep{FanaDirirsa2019}` —
  verified directly against Fana Dirirsa et al. (2019), Table 3 "F10" row (their own 25-GRB *Fermi*-LAT
  sample, $E_\text{iso}$ computed over 1 keV–$10^4$ keV, matching this paper's own $S_\text{bol}$ integration band), and
  against `codes-for-paper/amati_relationship/amati_helpers.py:167-172`'s `amati_relationship_dirirsa2019()`, which
  hardcodes these exact values (`e_i_peak_norm=950.0, k=1.67, m=1.16`) to draw Figure 8's best-fit line. So the fix
  makes the text match both the literature source it already claims to follow and the actual plotted figure — no change
  to Figure 8, Table 3 ($E_\text{iso}$/$E_\text{i,p}$ values, computed independently via direct flux integration, never
  touch these constants), or any other section (no other passage restates the old wrong numbers).
- Added one more sentence stating $\sigma_\text{ext} = 0.47 \pm 0.12$ (also from Fana Dirirsa 2019, Table 3 F10 row) —
  this is the third parameter (alongside the $m$/$k$ errors) that the same code function uses to set the width of the
  1σ/2σ/3σ confidence bands in Figure 8's caption, which the text previously never explained.

**What to check:** §5.2 "Amati relationship", the sentence (s) right after Eq. 4: should now read $E_\text{0,p}=950$
keV, $m=1.16\pm0.37$, $k=1.67\pm0.16$ (citing Fana Dirirsa 2019), plus the new $\sigma_\text{ext}=0.47\pm0.12$
sentence — not the old $300$ keV/$0.5$/$0$ values.

**Why:** The old numbers didn't match Figure 8's actual best-fit line, didn't match the source the paragraph claims to
follow, and matched no real Amati relation fit in the literature — a reader checking the equation against the figure
would find them inconsistent.

Status: **CONFIRMED** (2026-09-06, user checked rendered PDF)

---

### V-015 — 2026-09-06 — Removed per-table wrapper files; main.tex/section-3 now `\input` generated tables directly

**What changed:** Pure plumbing, no table content touched.

- `appendices/appendix_LAT_info.tex`, `appendices/appendix_seeding_table.tex`, `appendices/time-integrated-table.tex`
  deleted — each was only a comment plus one `\input{tex_files/generated/...}` line.
- `main.tex`: `\input{appendices/appendix_LAT_info}` → `\input{tex_files/generated/lat_info_table}`;
  `\input{appendices/appendix_seeding_table}` → `\input{tex_files/generated/seed_table}`.
  `section-3-data-preparation-and-analysis.tex` already pointed at `tex_files/generated/time_integrated_table` directly
  (user's own edit, prompting this cleanup).
- `codes-for-paper/table_registry.yaml` and `CLAUDE.md`'s "Generated LaTeX tables" convention updated to describe the
  direct-`\input` pattern instead of citing the now-deleted wrapper files.

**What to check:** Nothing content-wise — this only changes which file does the `\input`, not what renders. A bare
`pdflatex` (no `bibtex`, so citation/reference warnings are expected and not meaningful here) compiled with 0 errors and
all three `\input` targets resolved. Worth a glance during your next normal full build that `tab:burst_table` (LAT
appendix), `tab:seed_table`, and `table:time-integrated-duration` all still render exactly as before — they should,
since none of their generated `.tex` content changed.

**Why:** Confirms the file-path change didn't silently orphan a table (e.g., a stale `\input` pointing at a deleted file
would be a hard LaTeX error, not a silent gap — so this is lower-risk than a typical content check, logged mainly for
completeness).

Status: **CONFIRMED** (2026-09-06, user checked rendered PDF)

---

### V-016 — 2026-10-01 — Amati caption/prose edit, and Lorentz-factor redshift-sweep tables (`tab:lorentz_unknown_z`, `tab:lorentz_limit_b_unknown_z`)

**What changed** (all in `GRBResearchPaper/tex_files/section-5-data-analysis.tex` unless noted):

- `fig:amati_relationship` caption rewritten (four panels; GRB080916C at $z=4.35$, the other three at $z=1,3,5,7$ with a
  dashed locus; TR/EX named; typo "internals" fixed; `\cite` -> `\citet`). The GRB140206B EX0/TR1/TR6 statement was
  moved out of the caption into the prose right after "...with the exception of GRB140206B".
- New paragraph after `fig:gamma_comparison` describing the Lorentz-factor $z$ sweep, followed by `\input` of two new
  generated tables: `tex_files/generated/lorentz_table_unknown_z.tex` and `lorentz_table_limit_b_unknown_z.tex`
  (synced from `codes-for-paper/lorentz_factor/`). `tex_files/generated/seed_table.tex` regenerated (two new rows for
  the sweep scripts, three Norris fitters now `active`).

**What to check:**

1. Both new tables compile and fit the column width (`resizebox` now wraps the whole `threeparttable`, tablenotes included, as of 2026-10-02); Table A has 8 columns, B has 7. The $\dagger$/$\ddagger$ markers are now on the episode names (e.g. `TR5$^{\dagger,\ddagger}$`), not on the values.
2. `\ddagger` and `\dagger` footnotes appear in Table A (TS < 25 rows: GRB140206B TR5, GRB231129C EX0/TR1) and only
   `\dagger` and the "$-$" note in Table B; the "-" cells are only GRB140206B TR6.
3. `\cref{tab:seed_table}` and `\citep{Lithwick2001}` in the new captions/prose resolve; no undefined references.
4. Numbers in the new paragraph match the tables: Limit A rises ~3.5-3.7x from $z=1$ to $z=7$ ($\Gamma_{\min}\approx46$-341
   to 162-1225); Limit B ~3.4-3.6x (25-143 to 84-496). Re-checked against the final CSVs after the seed split: these
   are best-fit point values, so they did not change (only the error bars depend on the seed).
5. Line ~221 ("For the rest, we evaluate the limit separately...") sits above `tab:lorentz`, which still only lists
   GRB080916C; decide whether it should point at the new tables.
6. The Amati caption reads well at column width and the new prose sentence about GRB140206B (TR6 "most discrepant") is
   what you want.

**Why:** the LaTeX build was deliberately left to the user (not run), so nothing above has been checked against a build.

Status: **CONFIRMED** (2026-10-02, user reports the paper compiles properly; item 5 resolved by the follow-up edit to line ~221 -- see the entry below; items 1-4 and 6 rest on the user's build check, not on a separate item-by-item read)

**Superseded in part (source-checked 2026-10-20, status above unchanged):** the redshift grid and column counts quoted here describe the 2026-10-01 state. The current `tex_files/section-5-data-analysis.tex` uses $z=1,2,3,5,7$ (lines 12, 170, 384, 394), the generated sweep tables now have a $z=2$ column (Table A 9 columns, Table B 8 per `tex_files/generated/lorentz_table*_unknown_z.tex`), and `tab:lorentz` no longer exists (replaced by `tab:lorentz_combined`, lines 220-244). The ranges in item 4 (Limit A 46-341 to 162-1225, x3.5-3.7; Limit B 25-143 to 84-496, x3.4-3.6) were re-derived from `lorentz_results_unknown_z.csv` / `lorentz_results_limit_b_unknown_z.csv` and still hold; they match `section-5-data-analysis.tex` line 254.

---

### V-017 — 2026-10-02 — Line ~221 rewording, and the thermal-vs-limits redshift figure (`fig:gamma_comparison_unknown_z`)

**What changed:**

- `section-5-data-analysis.tex` line ~221: "For the rest, we evaluate the limit separately..." now says the limit is evaluated for every
  LAT episode, with an assumed-redshift sweep for the three no-redshift bursts described at the end of the subsection;
  the next sentence now says `tab:lorentz` lists the episodes of GRB080916C.
- New `figure*` `fig:gamma_comparison_unknown_z` (`images/section5/gamma_comparison_unknown_z.png`, from
  `codes-for-paper/lorentz_factor/gamma_comparison_unknown_z_plot.py`) after the two sweep tables, with a paragraph comparing
  Limit A / Limit B with the thermal Gamma.

**What to check:**

1. The limit curves (new `lorentz_curves_*_unknown_z.csv`) pass through the table values at z = 1, 3, 5, 7 (lines only -- the markers are disabled, commented out in the script), and the 2x2 figure renders at `0.75\textwidth` (a `figure*`) at a legible size, and its per-panel "BEST model" legends are legible; `fig:gamma_comparison_unknown_z`
   resolves.
2. The paragraph's numbers match the figure/tables: thermal Gamma exceeds Limit A by 1.1-3.6x and Limit B by 2.7-9.4x in all
   ten BB episodes at z = 1, 3, 5 (z = 1, 3, 5, 7 are exact points on the thermal grid since the extension, so no interpolation);
   GRB131014A closest (1.1-1.6x over Limit A), GRB140206B weakest (3.1-3.6x).
3. "the ratios are nearly independent of the assumed redshift" -- true to ~0.01 in the ratio range across z = 1, 3, 5 in the
   computation, but worth a glance that the figure shows the curves and markers rising in step.
4. The thermal curve now runs to z = 7 (the photospheric sweep was extended from 5 to 7 on 2026-10-02): check that `fig:photospheric` is still legible with the longer log axis (ticks 0.5-7), and that the three edited statements in the photospheric subsection read correctly ("$0.5\le z\le7$", "factor $\approx4.5$ ... $z=0.5$ to $z=7$", "upper end ($z=7$) ... $5.1$--$11.4\times10^{12}$ cm"). The comparison paragraph now quotes ratios at z = 1, 3, 5, 7 (1.1-3.6x over Limit A, 2.7-9.5x over Limit B), taken at exact grid points rather than interpolated.

**Why:** the LaTeX build was left to the user, so none of this has been checked against a build.

**Source-checked 2026-10-20, visual PDF check still pending** (checked against the generated CSVs and the current `.tex`; nothing visual is marked confirmed):

- Item 1, numerics: `lorentz_curves_unknown_z.csv` / `lorentz_curves_limit_b_unknown_z.csv` pass exactly through the tabulated values (85 points each, max relative difference 0) at every tabulated z; the grid is now z = 1, 2, 3, 5, 7, not 1, 3, 5, 7. `\label{fig:gamma_comparison_unknown_z}` exists (line 397) and is cited (line 383); `figure*` with `width=0.75\textwidth` (lines 390-392). Legibility and legends are still a visual check.
- Item 2: ratios recomputed from `pe_er_photosphere.csv` against the two sweep CSVs over the ten BB episodes at z = 1, 2, 3, 5, 7: Limit A 1.12-3.57 (text: 1.1-3.6), Limit B 2.72-9.48 (text: 2.7-9.5). **This entry's own item 2 says "9.4x" for Limit B; that is stale, the correct and current figure is 9.5** (as in item 4 and `section-5-data-analysis.tex` line 385). GRB131014A 1.12-1.63 (text 1.1-1.6), GRB140206B 3.05-3.57 (text 3.1-3.6): match line 387.
- Item 4, superseded: the three photospheric statements quoted ("$0.5\le z\le7$", "factor $\approx4.5$ ... $z=0.5$ to $z=7$", ticks 0.5-7) were replaced by the grid unification; current text says $1\le z\le7$ and factor $\approx2.4$ (line 366), recomputed 2.37 from `pe_er_photosphere.csv`. The "$5.1$-$11.4\times10^{12}$ cm at $z=7$" figure still holds (recomputed 5.12-11.37). Figure tick legibility remains a visual check.
- Layout drift: after commit 8ec6343 the figure sits in the photospheric subsection rather than after the sweep tables, and the "next sentence" now cites `tab:lorentz_combined` (line 224), not `tab:lorentz`.

Status: **CONFIRMED** (2026-10-24, user visual check of the rendered PDF; stale items noted in the source-check bullets above)

---

### V-018 — 2026-10-02 — Sweep-table values changed for five episodes (pulse-selection rule now the fitters')

**What changed:** `lorentz_factor.py::load_norris_tv()` now selects the pulse with the fitters' photon-to-pulse rule (`lorentz_factor.md` §15). The Limit A / Limit B sweep tables
(`tab:lorentz_unknown_z`, `tab:lorentz_limit_b_unknown_z`) were regenerated and synced to `tex_files/generated/`; five rows changed (GRB140206B TR4; GRB231129C EX0, TR1, TR2, EX1). GRB080916C's tables are identical.

**What to check:**

1. The five rows' $t_v$ and $\Gamma_{\min}$ in the rendered tables match `lorentz_results_unknown_z.csv` / `lorentz_results_limit_b_unknown_z.csv` (e.g. GRB231129C TR2: $t_v=0.824$, Limit A at $z=1$ is 175, Limit B 72; GRB140206B TR4: $t_v=3.230^{+0.090}_{-0.093}$ (was $14.499$), Limit A 115 and Limit B 53 at $z=1$).
2. `fig:gamma_comparison_unknown_z` redrawn: GRB231129C's EX0/TR1/TR2/EX1 limit curves moved by a few percent, and GRB140206B's TR4 is not in the figure (no blackbody).
3. No prose number needs changing (all quoted ranges and ratios were re-verified against the new CSVs).

**Source-checked 2026-10-20, visual PDF check still pending:**

- Item 1: the quoted values match the CSVs and the generated tables, which are byte-identical (`cmp`) between `GRBResearchWork/codes-for-paper/lorentz_factor/` and `GRBResearchPaper/tex_files/generated/`. GRB231129C TR2: $t_v=0.824$ (CSV 0.8239), Limit A at $z=1$ 175 (174.9), Limit B 72 (72.3). GRB140206B TR4: $t_v=3.230^{+0.090}_{-0.093}$ (CSV 3.230, err 0.0928 / 0.0902; the generated table prints exactly this), Limit A 115 (114.9), Limit B 53 (52.7). The "was 14.499" is a pre-change value and was not re-derived here. Whether the rendered tables show these is not checked.
- Item 2: the redrawn figure and its TR4 exclusion are visual.
- Item 3: the quoted sweep ranges and ratios re-derived from the CSVs (see the entry above); they hold.

Status: **CONFIRMED** (2026-10-24, user visual check of the rendered PDF; stale items noted in the source-check bullets above)

---

### V-019 — 2026-10-02 — redshift-grid unification (z = 1, 2, 3, 5, 7; curves over 1-7)

**What changed:** every no-redshift sweep (Amati, Limit A/B, f_BB, photospheric) now tabulates z = 1, 2, 3, 5, 7 and draws curves over 1 <= z <= 7; section 5 has one consolidated redshift paragraph, other mentions point to `\cref{sec:physics}`. The Lorentz and Amati sweep tables gained a z = 2 column; f_BB, the photospheric and the comparison figures were redrawn.

**What to check:**

1. `tab:lorentz_unknown_z`, `tab:lorentz_limit_b_unknown_z` and `tab:eiso-unknown-z` still fit their `resizebox` with five z columns and the header `multicolumn` spans line up.
2. `fig:amati_relationship`, `fig:gamma_comparison_unknown_z`, `fig:bbfraction-rest-vs-z` and `fig:photospheric`: x ticks are 1, 2, 3, 5, 7 and the figures are legible.
3. Prose edits: r_ph factor now ~2.4; r_0 peak ~1.6; the 131014A/231129C offset paragraph; 140206B f_BB 0.058-0.064; the new redshift-sensitivity sentence in section 6 (rest-frame ordering).
4. The three `% TODO(rerun)` comments are gone from section 5.

**Source-checked 2026-10-20, visual PDF check still pending:**

- Item 1, source only: in the generated `.tex` the `multicolumn{5}` spans are consistent with the column counts (Limit A table 4 + 5 = 9, Limit B 3 + 5 = 8, Amati unknown-z 3 + 5 = 8) and all three are wrapped in `\resizebox{\columnwidth}`. Whether they fit and line up when rendered is not checked.
- Item 2: ticks and legibility are visual. In the text, every no-redshift sweep reads $z=1,2,3,5,7$ and curves over $1\le z\le7$ (`section-5-data-analysis.tex` lines 12, 170, 364, 384, 394); the only leftover old grid is inside a commented-out line (161), which does not render.
- Item 3, numbers: r_ph factor 2.37 ($\approx2.4$, line 366) and r_0 peak at $z=1.63$ ($\sim1.6$, line 365) recomputed from `pe_er_photosphere.csv`; GRB131014A+GRB231129C r_ph ranges 2.2-4.8 ($z=1$) and 5.1-11.4 ($z=7$) $\times10^{12}$ cm match line 402; GRB140206B observer-frame $f_\text{BB}$ 0.0578-0.0638 from `bb_flux_fraction.csv` matches "0.058-0.064" (line 319). The new section 6 sentence is present (`section-6-discussion.tex` line 13); its claims check out against the rest-frame column of the CSV (GRB231129C highest at every z; GRB140206B's mean $f_\text{BB,rest}$ rises 0.069 to 0.134 and equals GRB131014A's, 0.090, at $z=3$). Whether the prose reads correctly in context is not checked.
- Item 4: confirmed from source, `grep -rn 'TODO(rerun)'` over `GRBResearchPaper` `.tex` files finds none.
- Not covered by any VERIFY entry (gap, for the user to decide): the combined Limit A + Limit B table `tab:lorentz_combined` (commit e97873e / paper commit 8ec6343, now the only table `\input` for GRB080916C's Gamma_min) and the section 5 reshuffle (gamma-comparison figures moved to the photospheric subsection).

Status: **CONFIRMED** (2026-10-24, user visual check of the rendered PDF; stale items noted in the source-check bullets above)

---

### V-020 — 2026-10-24 — Phase 4 narrative re-read of the abstract and sections 5-7: seven rewordings

**What changed** (`GRBResearchPaper`; no numbers changed, all quoted values re-derived from the CSVs first):

1. `section-5-data-analysis.tex`, k-correction paragraph (~line 88): "a deterministic, random seed reported in the table caption" is now "deterministic random seeds, reported in the captions of the affected figures", and the sentence pointing at `tab:seed_table` gained its missing full stop.
2. Same file, `eq:eiso` paragraph (~line 157): "over the observed rest-frame energy band" is now "over the observer-frame energies that correspond to the rest-frame band".
3. Same file, Amati paragraph (~line 162): "All GRBs lie within the 2 sigma band..." now says "at the assumed redshifts 1 <= z <= 7 for the three bursts without a measured redshift", and GRB140206B's EX0/TR1/TR6 are "below the relation at every assumed redshift".
4. Same file, $t_v$ paragraph (~lines 216-220): the claim that the quality criterion holds "except for T90" was wrong. The duration fallback also applies to GRB140206B EX0, TR1 and TR5 (`t_v_source = duration` in `lorentz_results_unknown_z.csv`). Now lists them and says they carry the dagger in the tables.
5. `section-6-discussion.tex`, Abdo et al. comparison (~lines 21-24): still described the old duration-based $t_v$ and said Limit A "tops out at 507". Rewritten for the Norris $t_v$: Limit A is 361-507 in the three BB episodes (T90, EX0, TR1), TR2 reaches 741 at $t_v=0.43$ s for the same ~2 GeV photon, and the 1.7 s scaling check is restated for T90.
6. `section-7-conclusion.tex`: "precluding Amati-plane placement" replaced by the assumed-redshift treatment; one new sentence quotes the thermal-to-limit ratios for the ten no-redshift BB episodes (1.1-3.6 over Limit A, 2.7-9.5 over Limit B); future-work item 3 reworded to "replace the assumed-redshift sweeps".
7. `abstract.tex`: the sentence "Placement on the Amati plane is consistent with the physical self-consistency of the spectral fits..." replaced by a plain statement that all GRB080916C episodes lie within the 2 sigma band and that the other three bursts are evaluated over assumed redshifts 1-7.

**What to check** (in the rendered PDF; *updated 2026-11-24:* `main.tex` now `\input`s the abstract and sections 1-7, so nothing needs re-enabling, but it still loads `graphicx` with `[draft]`, which stubs out figures, so item 2's figure panel check needs the full-figure line enabled):

1. Section 5, near eq. for $S_\text{bol}$/seed sentence: reads "...reported in the captions of the affected figures. A complete list of adopted random seeds is given in Table N." with the full stop.
2. Section 5, Amati subsection: the sentence now reads "...within the 2 sigma confidence band of the relation, at the assumed redshifts 1 <= z <= 7 for the three bursts without a measured redshift, with the exception of GRB140206B"; check against the GRB140206B panel of `fig:amati_relationship` that EX0, TR1 and TR6 sit below the band (they should, my own approximation puts them at -2.1 to -4.6 sigma_ext at every z on the grid, ignoring m, k errors and the points' error bars) and that no other episode of any panel leaves the band.
3. Section 5, $t_v$ paragraph: last three sentences read "For the remaining episodes we take the episode duration... These are every T90 interval... and EX0, TR1 and TR5 of GRB140206B. They are marked dagger in the tables." Check that `tab:lorentz_unknown_z` shows a dagger on exactly T90 (x3 bursts) plus GRB140206B EX0, TR1, TR5, and `tab:lorentz_combined` on T90 only.
4. Section 6 (Abdo paragraph): "361--507", "$t_v=0.43$ s", "10.18 s", "741", "~2 GeV" and "1.7 s" all appear, and the paragraph no longer says "tops out at 507" or "adopted here".
5. Section 7: the new ratio sentence and the reworded list item 3 render; abstract: the new Amati sentence reads naturally and the abstract still fits on its page. *(Updated 2026-11-24: the ratio sentence, `section-7-conclusion.tex` line 25, was later extended on 2026-10-25. It still gives 1.1-3.6 and 2.7-9.5 for all ten episodes, then adds that four of the ten rest on a duration-based $t_v$ and that the six with a measured $t_v$ give 1.1-2.9 and 2.7-6.1. Check for that longer sentence, not the one described in change 6.)*

**Why:** changes 4 and 5 corrected statements that contradicted the tables (stale $t_v$ convention); change 3 and the conclusion rewording (6) remove a contradiction with Fig. 1 and the sweeps. A failed check means the prose and the table or figure it cites disagree.

**Source-checked 2026-10-24** (against the CSVs; nothing visual): the no-redshift Limit A range 46-341 at z=1 to 162-1225 at z=7 (growth 3.50-3.70) and Limit B 25-143 to 84-496 (growth 3.40-3.57) match section 5; 080916C thermal-to-limit ratios 1.48-2.36 (A) and 4.12-6.71 (B) match "1.5 to 2.4" and "4.1 to 6.7"; $kT$ spans 27.3-58.5 keV across the four bursts, matching "27-59 keV" in the abstract and conclusion; 080916C Amati offsets are within 1.9 sigma_ext for all eight episodes. Not changed, for the user to decide: section 6 line 12 says the strong/intermediate/weak ordering is unchanged in the rest frame "using each burst's spectroscopic or fiducial redshift", and line 13 then says GRB140206B and GRB131014A are not separable from z >~ 3; both are true but the first sentence is easy to read as stronger than the second allows.

**Source-checked 2026-11-24** (grep of the `.tex` files; nothing visual): all seven changes are present and none of the replaced wording remains. Locations: (1) `section-5-data-analysis.tex` lines 88-89; (2) line 157; (3) lines 162-163; (4) lines 219-220; (5) `section-6-discussion.tex` lines 21-25, with 361-507, 0.43 s, 10.18 s, 741, ~2 GeV and 1.7 s all present; (6) `section-7-conclusion.tex` lines 25 and 42; (7) `abstract.tex` line 11. These edits have no commit of their own: they went in with `GRBResearchPaper` `c8fd50b` (2026-11-01), the `.tex` files being last modified 2026-10-25. The root `main.pdf` was rebuilt 2026-11-24, after the sources; `out/main.pdf` is the stale 2026-10-02 build and should not be used for this check. The dagger placement in the tables (item 3) and the Fig. 1 panel (item 2) are not source-checkable and remain open.

**Closed by the user 2026-11-24:** the user asked for this entry to be closed as confirmed, then reported back that they had double-checked the two items that could not be source-checked, the Fig. 1 (`fig:amati_relationship`) GRB140206B panel and the dagger placement in `tab:lorentz_unknown_z` and `tab:lorentz_combined`, against the rendered PDF, and that both check out.

Status: **CONFIRMED** (2026-11-24, user checked rendered PDF; source-checked the same day)

---

### V-021 — 2026-10-24 — Phase 6 (outflow composition) stages 1-2: open decisions, nothing in the paper yet

**What changed:** nothing in `GRBResearchPaper`. This entry logs the open decisions from `GRBResearchWork/codes-for-paper/
outflow_composition/outflow_composition.md` §8, so they are not lost. Stage 1 (`gao_zhang_inversion.py`, main and partner
tables and figures) and stage 2 (`zhang_peer_suppression.py`, 180 rows) are built, registered as `unused`, and not yet
`\input` or cited anywhere. The decisions are the user's; the defaults below are what the CSVs currently use.

**Open decisions** (defaults in use; each changes numbers if reversed):

1. **Decided 2026-10-25: 10 keV (no change to the CSVs).** Stage 2 test-band lower edge: 10 keV in use ("fit" band 10 keV-10 MeV; "extrapolated" 1 keV-10 MeV is carried as a
   sensitivity column). The alternative is 8 keV, the GBM edge. It only affects the 17 lower-edge-limited fit-band rows
   (GRB080916C TR3 and EX1; GRB140206B T90, TR5, TR6 at all five z; TR4 of GRB080916C partly, 26% of draws), none of which
   has a detected blackbody. For those rows the extrapolated band can differ by up to 39x.
2. **Primary decided 2026-10-25: observer-frame 10 keV-10 GeV (no change to the CSVs); whether to keep the rest-frame
   sensitivity rows was not addressed.** Stage 2 L_gamma band: observer-frame 10 keV-10 GeV is the primary (reproduces Zhang & Pe'er's epoch-b numbers: kT_max 53
   vs 50 keV, eta* 866 vs 850, sigma 22 vs ~20); rest-frame 1-10^4 keV is kept as a sensitivity row (2.5x low on epoch b).
   Because 1+sigma_min is exactly proportional to L_gamma, a one-sentence factor could replace the extra rows. Observer
   8 keV-40 MeV (the GBM fluence band) is a third option; it also reproduces kT_max and eta* but gives sigma = 15.9.
3. **Decided 2026-10-25: stage 1 only moves to observer-frame 10 keV-10 GeV; Phase 1/2 stay at 1 keV-10 MeV; the
   r_0 anchor is recomputed in the new band. Code changed and stage 1 rerun at 10 000 samples on 2026-10-25 (CSVs and
   figures regenerated; outflow_composition.md sections 5 and 5a refreshed).** Stage 1 F_ob band: was observer-frame 1 keV-10 MeV for consistency with Phase 1/2 (documented caveat). Widening to
   10 GeV raises GRB080916C's 1+sigma_0 by 20-50% at r_0 = 1e8 cm (T90 9.6 -> 14.3, EX0 7.3 -> 8.9, TR1 8.2 -> 10.3) and
   would mean revisiting Phase 1/2. The 1 keV-10 MeV band already holds 97-100% of the 1 keV-10 GeV flux for GRB131014A
   and GRB231129C and 78-92% for GRB140206B (54-83% for GRB080916C), so those bursts move far less.

**Decided, recorded for the paper wording:**

- delta = 1/3 only, citing the Gao et al. section on delta; no numerical delta check. Option (b), general-delta top-down
  formulae, is a possible later experimental setup. f_gamma = 0.5.
- Model-set rules: the main table holds only episodes whose BEST model contains a blackbody; non-BEST blackbody models
  (partners, SAFE/MARGINAL, flagged like the red MARGINAL rows of the appendix tables) are reported separately; no UNSAFE
  blackbody model is ever used; the partner of BEST continuum X is X_BB only. 7 of the 13 non-BB episodes have a usable
  partner; 6 do not (GRB080916C TR4, EX1, TR5; GRB140206B TR5, TR6; GRB231129C TR2). GRB131014A has no non-BB episode, so
  it appears in the main stage 1 table and figure only.
- Stage 2 sigma_min is a floor (suppressed blackbody must stay below the best-fit spectrum). A statistical-exclusion
  version (frozen-blackbody RMFIT refits) is a possible future experiment.

**Not built / stale:** LaTeX tables and paper text for Phase 6; `seed_table.csv` is stale (`seed_table_to_latex.py` not
rerun; the new scripts are `unused`, so the paper's seed table is unchanged); the exact Abdo epoch-b interval (3.58-7.68 s)
has not been refit with the project's pipeline.

**What to check:** nothing in the rendered PDF yet. When Phase 6 enters the paper, check that the text states the chosen
bands (items 1-3 above), the delta = 1/3 and f_gamma = 0.5 assumptions, and that the main table lists only BEST-BB episodes
with the partner rows reported separately.

**Why:** these are judgement calls that move published numbers; logging them here keeps the chosen defaults and the
alternatives visible until the user settles them.

**Closed as superseded 2026-11-24** (decisions log, not a rendered-PDF check). Items 1-3 were all decided 2026-10-25; the one loose end, whether to keep the stage 2 rest-frame L_gamma rows, was settled the same day by replacing them with one sentence (`section-5-data-analysis.tex`, section 5.7, the sentence giving the 0.56-2.8 factor). The "Not built / stale" paragraph above no longer holds: the tables and paper text are built, the seed table was regenerated, and the Phase 6 scripts are `active` in the registries. The only item still open from it is the Abdo epoch-b interval (3.58-7.68 s), which was not refit with the project's pipeline; section 5.7 says the comparison uses Abdo et al.'s spectrum for that epoch. The "What to check" above was source-checked 2026-11-24 against section 5.7: the stage 1 band (observer-frame 10 keV-10 GeV, with the note that kT and fluxes differ from `tab:photospheric`), the stage 2 test band (10 keV-10 MeV), delta = 1/3, f_gamma = 0.5, and the main-table/appendix-partner split are all stated. The rendered-PDF check of these now sits in item 9 of the 2026-10-25 entry below.

Status: **CONFIRMED** (2026-11-24, superseded by the 2026-10-25 entry; source-checked, no PDF check of its own)

---

### V-022 — 2026-10-25 — Phase 6 outflow composition drafted into section 5 (subsection 5.7), appendix and registries

**What changed** (`GRBResearchPaper`, `GRBResearchWork`; main.tex now `\input`s every section):

1. `section-5-data-analysis.tex`: new `\subsection{Outflow composition}` (`subsec:outflow-composition`) after the photospheric subsection, with the Gao & Zhang inversion method and results, `tab:outflow_stage1`, `fig:outflow_stage1` (figure*), `tab:outflow_stage1_unknown_z`, the Zhang & Pe'er bound method and results, `tab:outflow_stage2`, and a short caveats paragraph.
2. `main.tex`: new appendix section `sec:outflow-partners` (placed before the Monte Carlo seeds) with `tab:outflow_partner`.
3. `ref.bib`: `GaoZhang2015` and `ZhangPeer2009`.
4. `seed_table.tex` regenerated: two new rows (Gao & Zhang inversion, Zhang & Pe'er bound). `figure_registry.yaml`, `table_registry.yaml` and `seed_registry.yaml` moved the Phase 6 entries to `active`; `sync_paper_assets.py` copied the four tables and `images/section5/gao_zhang_inversion.png` into the paper.

**What to check** (rendered PDF):

1. The four tables and the figure render, and nothing overflows: `tab:outflow_stage1` and `tab:outflow_stage1_unknown_z` are single-column with `\resizebox{\columnwidth}`, `tab:outflow_stage2` and `tab:outflow_partner` are `table*`; the `table*` in the appendix sits in a `\onecolumn` block.
2. Prose against tables, section 5.7: at r_0 = 1e8 cm the 1+sigma_0 ranges are 8.8-14 (GRB080916C), 9.1-12 (GRB140206B), 0.70-2.5 (GRB131014A), 0.45-0.58 (GRB231129C); the pure-fireball r_0 thresholds ~3e6, 3e6, 3e7, 2e8 cm match the dotted lines of `fig:outflow_stage1`; z-sweep claims (1+sigma_0 changes 32-35% and eta rises 2.8-3.9x between z = 1 and 7; GRB140206B EX0 degenerate at every z, TR1 at z = 5 and 7); stage 2: GRB080916C 19-63, GRB140206B 1.1-25, GRB231129C 2.1-5.2, and "17 of 45" entries carry the double dagger.
3. The bibliography lists Gao & Zhang (2015) and Zhang & Pe'er (2009), and the seed table in the appendix has the two new rows.
4. **Checked against the source PDF 2026-11-24:** the citations of Table 2 and eqs. (38)-(40) of Gao & Zhang (2015) in the method paragraph (see the 2026-11-24 paragraph at the end of this entry; this item was open until then).
5. Abstract, section 6 and section 7 (drafted later the same day): the abstract gained three sentences before "Our results demonstrate..."; section 6 gained `\subsection{Outflow composition}` (`subsec:discussion-outflow-composition`) after "Implications for Photospheric Emission Models"; section 7 gained one paragraph before "Several issues remain unresolved" and a fifth future-work item. Check that each renders, that the quoted numbers match the section-5 tables (0.45-14 at r_0 = 1e8 cm; 19-63, 1.1-25 and 2.1-5.2 for 1+sigma_min; thresholds ~3e6, 3e7, 2e8 cm; 17 of 45 band-limited; Delta C = 24.1 for GRB080916C TR3 and 24.9 for GRB140206B T90 against the 28.74 threshold), that the abstract still fits its page, and that the wording does not over-claim (the section 6 text is interpretive: "compatible with a baryon-dominated fireball", "consistent with the initially magnetically dominated outflow they propose").
6. Redshift moved from a column to the burst header row (later 2026-10-25): `tab:outflow_stage1`, `tab:outflow_partner`, `tab:bbfraction`, `tab:photospheric` lost their `$z$` column, and each burst header now reads e.g. `GRB080916C ($z=4.35$)` or `GRB131014A ($z=2.00^{\dagger}$)`; `tab:lorentz_combined`'s header gained `($z=4.35$)`. The `tab:outflow_stage1` and `tab:outflow_partner` headers are now two rows (multirow for the leading columns, `$1+\sigma_0$` spanning the three `$r_0$` columns). Check that each table still fits (they are one column narrower, so `\resizebox` scales them up and the page count rose from 33 to 34 in a scratch build), that the dagger footnote still reads correctly, and that the `tab:bbfraction` caption ("at the redshift given in the burst header row") is accurate.
7. Duration-based t_v presented as a bound (later 2026-10-25, user decision to treat it as an upper bound and not as evidence of the same weight): in `tab:lorentz_combined`, `tab:lorentz_unknown_z` and `tab:lorentz_limit_b_unknown_z` the t_v cell of every duration-based episode now reads `$\leq$ duration` and the footnote says Gamma_min is then a conservative lower bound, not a measurement-based value. Section 5 (t_v paragraph) now says the duration is an upper bound on t_v, not an estimate, and quotes the effect (a duration 10x or 100x the true timescale lowers Gamma_min by about 1.4 or 2.0 for alpha = 2.25); the thermal-vs-limit comparison is split by t_v source: GRB080916C measured-t_v episodes (EX0, TR1) give 2.3-2.4 (Limit A) and 4.1-4.3 (Limit B), the T90 gives 1.5 and 6.7; the ten no-redshift blackbody episodes give 1.1-2.9 and 2.7-6.1 for the six measured and 1.6-3.6 and 4.2-9.5 for the four duration-based (131014A T90, 140206B EX0 and TR1, 231129C T90); section 7 repeats the split in one clause. Check the rendering of the `$\leq$` in the t_v columns, the footnote, and that these ratio ranges are consistent with `fig:gamma_comparison_unknown_z`.
8. Stage 2 duration-based entries (later 2026-10-25, after a t_v sensitivity test, `outflow_composition/tv_sensitivity_stage2.py`): the `tab:outflow_stage2` dagger footnote now says the duration stands in for t_v and that 1+sigma_min is not monotonic in t_v; section 5 says the duration is not a conservative substitute there, and that lowering t_v by factors of about 3 and 10 changes 1+sigma_min by 0.19-0.60 for the three GRB080916C episodes (TR4, EX1, TR5) and raises it by 1.6-8.9 for GRB140206B T90 and TR5; section 6's first limitation says these five are not floors. Check the footnote and both sentences render, and the numbers against `tv_sensitivity_stage2.csv` (1000 samples, so approximate).
9. Stated assumptions in section 5.7 (added 2026-11-24, carried over from the closed 2026-10-24 Phase 6 entry; source-checked present, rendering not checked): the stage 1 band is stated as observer-frame 10 keV-10 GeV with the note that the temperature and fluxes are not those of `tab:photospheric`; the stage 2 test band reads 10 keV-10 MeV and L_gamma 10 keV-10 GeV; delta = 1/3 and f_gamma = 0.5 are stated, with f_gamma = L_gamma/L_w = 0.5 for the inversion against L_w = L_gamma for the bound; and the main table holds only the 13 blackbody-augmented episodes, with the partners kept apart in the appendix (`sec:outflow-partners`). Check that each of these reads clearly in the rendered text and that none contradicts a table caption.

**Why:** the section quotes numbers and cites equations; a mismatch means a table, the prose and the CSV disagree, or a transcribed equation number is wrong.

**Source-checked 2026-10-25** (not visual): every number in the new prose was recomputed from `outflow_composition/tables/*.generated.md` and the CSVs. A scratch build (`pdflatex`, `bibtex`, two `pdflatex` passes into the scratchpad, not the paper root) gives 0 errors, 0 undefined references or citations, 0 overfull boxes and 33 pages; both new entries appear in the generated bibliography. The paper root's `main.bbl` is the old one until the user rebuilds in TeXstudio.

**Source-checked again 2026-11-24** (sources, CSVs and generated markdown; nothing visual). Everything below was recomputed or grepped, not taken from the 2026-10-25 note.
- *Item 1 (structure):* `tab:outflow_stage1` and `tab:outflow_stage1_unknown_z` are `table` with `\resizebox{\columnwidth}`; `tab:outflow_stage2` and `tab:outflow_partner` are `table*` with `\resizebox{\textwidth}`; `fig:outflow_stage1` is a `figure*`; the appendix block starts with `\onecolumn` (`main.tex` line 55). The four generated `.tex` files and `gao_zhang_inversion.png` in `GRBResearchPaper` are byte-identical to the `GRBResearchWork` copies. Overflow itself is not source-checkable.
- *Item 2 (prose against tables):* every quoted number matches. At r_0 = 1e8 cm: 8.84-14.2, 9.05-11.9, 0.701-2.49, 0.454-0.584. Thresholds from the `project_anchor` rows: 3.0e6 (GRB080916C), 2.9e7 (GRB131014A), 2.7e6 (GRB140206B), 2.1e8 cm (GRB231129C). z-sweep: 1+sigma_0 changes 32-35% and eta rises 2.8-3.9x between z = 1 and 7; GRB140206B EX0 has no regime at any z and TR1 none at z = 5 and 7. Stage 2: 19.4-63.4, 1.09-25.2 and 2.14-5.23; 17 of 45 edge-limited (GRB080916C TR3 and EX1; GRB140206B T90, TR5, TR6 at five z each); their kT_max is 1.1-6.7 keV; L_gamma-band factors 0.563-2.83; the five duration-based episodes carry the dagger. The sensitivity factors 0.19-0.60 (GRB080916C) and 1.6-8.9 (GRB140206B) match `tv_sensitivity_stage2.csv`.
- *Item 3:* `GaoZhang2015` and `ZhangPeer2009` are in `ref.bib`, in the current `main.bbl`, and cited in the abstract and sections 5-7; `seed_table.tex` has both rows (1346606387, 1962439590), matching the CSV seeds. Today's build (`main.log`, 2026-11-24 14:39) is 34 pages with 0 undefined references or citations and 0 overfull boxes (the "yet undefined" lines are `acronym` package info, not references).
- *Item 5:* abstract, section 6 and section 7 numbers match (0.45-14 at r_0 = 1e8 cm; 19-63, 1.1-25, 2.1-5.2; thresholds; 17 of 45; Delta C = 24.1 and 24.9 against 28.74, which agree with the partner table). The section 6 wording is as described ("compatible with a baryon-dominated fireball", "consistent with the initially magnetically dominated outflow they propose").
- *Item 6:* no `$z$` column remains in `tab:bbfraction`, `tab:photospheric`, `tab:outflow_stage1` or `tab:outflow_partner`; every burst header carries `($z=4.35$)` or `($z=2.00^{\dagger}$)`, `tab:lorentz_combined` has `($z=4.35$)`, the dagger footnote is present, and the `tab:bbfraction` caption says "at the redshift given in the burst header row". Table fit after the column removal is not source-checkable.
- *Item 7:* `$\leq$` is in the t_v column of `tab:lorentz_combined`, `tab:lorentz_unknown_z` and `tab:lorentz_limit_b_unknown_z`, with the "conservative lower bound" dagger footnote in each. The 1.4 and 2.0 factors equal 10^(1/6.5) and 100^(1/6.5). Ratios recomputed from the CSVs: GRB080916C T90 1.48 and 6.71, EX0/TR1 2.30-2.36 and 4.12-4.32; ten no-redshift episodes 1.12-3.57 and 2.72-9.48; six measured 1.12-2.93 and 2.72-6.12; four duration-based (GRB131014A T90, GRB140206B EX0 and TR1, GRB231129C T90) 1.62-3.57 and 4.23-9.48; GRB131014A 1.1-1.6 and GRB140206B 3.1-3.6 over Limit A. All match sections 5 and 7.
- *Item 8:* the stage 2 footnote and the section 5 and 6 sentences are present as described. **One wording point, resolved the same day:** `tv_sensitivity_stage2.csv` uses t_v scales of 0.3 and 0.1, but the text said "lowering t_v by factors of 3 and 10"; the quoted ranges are the 0.3 and 0.1 results, so "3" is really about 3.3. At the user's choice `section-5-data-analysis.tex` line 470 now reads "factors of about $3$ and $10$" (section 6 does not quote the factors).
- *Item 4, read from the source PDF 2026-11-24* (`Literature Review/GaoHeZhang2015.pdf`, text extraction plus a look at the rendered Table 2 page): (a) the paper's statements match the source: Table 2 gives the observational criteria for exactly the four regimes II, III, V and VI; eqs. (38), (39) and (40) are the regime II, III-and-VI and V inversions, and the source notes that regime VI has the same scalings as III; Section 4 says regimes I and IV (r_ph < r_ra) are degenerate and cannot be inverted; in all three equations 1+sigma_0 scales as r_0^(2/3) and f_gamma^(-1). (b) The claim that delta = 1/3 is "the only value for which the top-down formulae are available" is supported: the source says "For the top-down approach, we only derived the formulae for the delta = 1/3 case" (its Appendix gives general-delta results for the bottom-up approach only). (c) Every coefficient and exponent of eqs. (38)-(40) (1+sigma_0, eta, r_ph, Gamma_ph for regimes II, III/VI and V) and of all ten Table 2 criteria (regime II three, III two, V three, VI two, including the VI second row, 5.63e-3) was compared with `INVERSIONS` and `CRITERIA` in `gao_zhang_inversion.py`: no mismatch. The d_L exponent of the regime VI first row was first hard to read in a low-resolution render; a 500 dpi crop of the same page (PDF page 35, Table 2, last block) shows d_L,28^(5/4), identical to the regime III first row and to the PDF text layer, which is what the code uses. Not re-read: Table 1 (theory criteria, the 7.22e5 / 5.81e12 thresholds used in the bottom-up part of the code) and the printed Section 3 formulae.
- *Item 9:* present in the source as listed (bands, delta, f_gamma, partner split); rendering not checked.
What still needs your eyes in the rendered PDF: table and figure fit (items 1 and 6), the `$\leq$` and footnote rendering (item 7), the dagger and footnote rendering (item 8), and the wording reads of items 5 and 9.

**Closed by the user 2026-11-24:** the user asked for this entry to be closed as confirmed, and then went through the rendered PDF against a 16-point checklist and reported that everything is correct and up to date. The checklist covered: the fit of `tab:outflow_stage1`, `tab:outflow_stage1_unknown_z`, `tab:outflow_stage2` and `tab:outflow_partner`; `fig:outflow_stage1`; the redshift in the burst header rows and the two-row headers; the `$\leq$` and footnote in the t_v column of the three Lorentz tables; the dagger and double-dagger marks and footnotes of `tab:outflow_stage2`; the "about 3 and 10" sentence; and the wording of the abstract, section 6, section 7 and the section 5.7 assumptions. No exceptions were reported, so there are no per-item notes. Everything source-checkable was also verified the same day (see above), including item 4 against the Gao & Zhang PDF.

**Addendum 2026-11-25 (item 8):** the t_v sensitivity numbers quoted above were first checked against a 1000-sample run ("approximate"). The script was then rerun at the shared `N_SAMPLES` = 10 000 (`tv_sensitivity_stage2.csv`, `[main-minor-120-1]`): the quoted factors (0.19-0.60 for GRB080916C, 1.6-8.9 for GRB140206B) are reproduced, so no paper text changed, and the scale-1 rows match `zhang_peer_suppression.csv` to 9e-11. Decision (user): the five duration-based entries stay in `tab:outflow_stage2` as single values, with no bracket column (`outflow_composition.md` section 6.7).

Status: **CONFIRMED** (2026-11-24, user checked rendered PDF; source-checked the same day)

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

Closed at the user's request on 2026-12-15, after comparing the items with the paper source (uncommitted edits). Items 1-4, 6, 8 and 9 match. Differences: item 5, the sentence with the BAND+BB f_BB ranges is commented out (`s5:525`) and a shorter one replaces it (`s5:524`); item 7, "So, at this radius ... required only for the first pair" was commented out (`s6:97`). User's decisions: item 5 stays as written (fewer numbers in the text); item 7 uncommented on 2026-12-15, not yet seen in a build.

Status: **CONFIRMED** (2026-12-15)

---

### V-030 — 2026-11-29 — Review findings, section 2: stage 2 timescales (BUG-28)

**What changed:** abstract, sections 5-7, stage 2 table, `fig:norris_fits`.

**What to check:**

1. Abstract, section 6 and conclusions read $16-63$ for GRB080916C; no "19--63", "seventeen" or "five episodes that use" remains (the sentence on GRB080916C's five episodes without a blackbody stays).
2. Stage 2 table: TR4 $16.3_{-5.2}^{+5.6}$ and EX1 $18.7_{-3.2}^{+3.6}$ with no dagger or double dagger; TR5 $24.8_{-5.2}^{+6.7}$ with dagger.
3. Section 5 (outflow): TR4/EX1 timescales $1.19_{-0.47}^{+0.24}$ and $1.60_{-0.22}^{+0.21}$ s; sixteen of forty-five; $1$--$6$ keV; "three episodes"; factors $0.34$--$0.56$ and $1.6$--$8.9$.
4. Section 5 (opacity): the "peaks within the episode" sentence, and the duration list including GRB080916C TR5.
5. `fig:norris_fits`, GRB080916C panel: five coloured pulses (2-6), legend clear of the data.

**Superseded in part (2026-12-13, V-048):** do not check items 1-3. The bound now uses fixed base radii, so the range $(16-63)$, the stage 2 table values and the timescale paragraph are gone from the sources; check them through V-048. Items 4 and 5 still apply.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1-3: superseded
- 4: `s5:297` p.15
- 5: `s5:308` p.17

**Why:** a miss means text, table and figure disagree.

Closed at the user's request on 2026-12-15, after comparing the items with the paper source (uncommitted edits). Item 4 matches the source; item 5 is visual and closed on the user's word. Items 1-3 were already superseded by V-048.

Status: **CONFIRMED** (2026-12-15)

---

### V-031 — 2026-12-07 — Review findings, section 5 items 1-3: fitted energy range, SED range, median pure-fireball threshold

**What changed:** abstract, section 3 (opening), section 4 (`fig:butterfly` paragraph), section 5 (outflow composition), section 6, conclusions. No number from the pipeline changed.

**What to check:**

1. Abstract: "spectral fitting from 10 keV upward, using the LAT data of each interval up to its highest-energy photon (at most 27.4 GeV)"; no "10 keV--100 GeV" remains in the abstract.
2. Section 3, second sentence: the fitted LAT range, from 100 MeV to an upper channel edge set by the highest-energy photon, "between 126 MeV and 31.6 GeV, so no fit extends to 100 GeV"; units render.
3. Section 4: the SEDs of `fig:butterfly` are described over 10 keV to 10 GeV: the figure's x-axis also ends at $10^7\,\text{keV}$.
4. Section 5 (outflow): " $\sigma_0\approx0$ for the median episode of the burst"; "pure-fireball radius of that episode"; the new sentence "individual episodes evaluated at it give $1+\sigma_0=0.33-1.37$ " after the list of thresholds.
5. Section 6 and conclusions: the median episode needs no magnetisation at the pure-fireball $r_0$; section 6 gives $0.33-1.37$ and "an $r_0$ well above it".

**Superseded in part (2026-12-13, V-047):** in item 4, " $\sigma_0\approx0$ for the median episode of the burst" is no longer in section 5; "pure-fireball radius of that episode" and $0.33-1.37$ still apply. In item 5, section 6 now reads "the median episode is consistent with $\sigma_0=0$", and the conclusions say the median episode has no physical solution below the burst's pure-fireball radius. Items 1-3 still apply.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `abs:3` p.1
- 2: `s3:5` p.4
- 3: `s4:72` p.9
- 4: `s5:443` p.19, `s5:832` p.27
- 5: `s6:92` p.34, `s7:28` p.36

**Why:** a miss means the text still claims a 100 GeV fit or SED range, or a threshold that holds for every episode.

Closed at the user's request on 2026-12-15, after comparing the items with the paper source (uncommitted edits). Items 3 and 5 match. Differences: item 1, the abstract's fitted-range line is commented out (`abs:4`); item 2, the section 3 fitted LAT range sentence is commented out (`s3:6-7`); item 4, the clause on the pure-fireball radius of that episode is commented out (`s5:832`), and 0.33-1.37 is now set with `\SIrangeMod`. User's decisions: all stay as written (the abstract is kept readable, the 100 GeV in section 3 is the downloaded range, and the sentences on 1+sigma_0 < 1 are kept short).

Status: **CONFIRMED** (2026-12-15)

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

---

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

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

---

### V-034 — 2026-12-10 — Carried over from V-023, V-025, V-026 and V-027: sections 6 and 7 (current wording)

**What changed:** nothing new. These are the checks of V-023, V-025, V-026 and V-027 that were not ticked in `PDF_CHECKLIST.md` (all in section 6, the discussion, or section 7, the conclusions), restated against the text as it stands after V-029 to V-033.

**What to check** (rendered PDF):

1. Section 6, first subsection: GRB 231129C stays the strongest thermal burst in the rest frame and the other three overlap there (after "The contrast among bright LAT-detected bursts...") (V-026).
2. Section 6, GRB 080916C paragraph: the radii are compared with $(1.1\pm0.3)\times10^{12}$ cm for GRB 090902B and $5.6\times10^{11}$--$1.4\times10^{12}$ cm for GRB 100724B, and "squarely within" is gone (V-025).
3. Section 6, same paragraph: $\Gamma_{\min}$ of $377$--$412$; $t_\mathrm{v}\approx1.2$ s and $8.9$ s against Abdo et al.'s 2 s and 20 s; no statement that the same photon is used, in sections 6 or 7 (V-027).
4. Section 6, third limitation: both luminosity conventions are stated, $f_\gamma=0.5$ ($Y=2$) for the inversion and $L_\mathrm{w}=L_\gamma\ (f_\gamma=1, Y=1)$ for the bound (V-023).
5. Section 7: the ratios $3.0-4.9$ and $2.1-3.3$, $\Gamma_{\min}$ of $377-741$, and the thermal-over-limit ratios $1.8-2.3$ and $3.9-6.6$ (V-026, V-027). V-029 and V-033 check other sentences of the same section.

**Superseded in part (2026-12-13, V-046):** in item 3, the " $t_\mathrm{v}\approx1.2\,\text{s}$ and $8.9\,\text{s}$ " comparison was replaced by the rewritten Abdo et al. paragraph; check that through V-046. $377-412$ and the absence of "same photon" still apply, as do the other items.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s6:11` p.31
- 2: `s6:18` p.31
- 3: `s6:33` p.32
- 4: `s6:110` p.35
- 5: `s7:9` p.35, `s7:20` p.35

**Why:** a miss means the discussion or conclusions still carry a pre-rework statement.

**Source-checked 2026-12-10** (not visual): every string above is present in `section-6-discussion.tex` and `section-7-conclusion.tex` as written (radii, $377$--$412$, $1.2$ s and $8.9$ s, the third limitation, $3.0$--$4.9$, $2.1$--$3.3$, $377$--$741$, "$1.8$ to $2.3$", "$3.9$ to $6.6$"), and "same photon" occurs in neither file.

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

---

### V-035 — 2026-12-10 — Size of GRB080916C's redshift uncertainty quoted in section 5

**What changed:** `tex_files/section-5-data-analysis.tex`, the opening paragraph of section 5: four sentences added after "...the redshift uncertainty is not propagated into their errors." The numbers come from the new `codes-for-paper/redshift_uncertainty/redshift_uncertainty_080916c.py` (`redshift_uncertainty_080916c.csv`, method note `redshift_uncertainty.md`).

**What to check** (rendered PDF):

1. The four sentences follow the redshift sentence and read in order; `\text` subscripts and the macros render.
2. The shifts read: at most $4.8\%$ for $E_\text{iso}$, $2.4\%$ for the thermal $\Gamma$ and for both opacity limits, $1.5\%$ for $r_0$, $1.2\%$ for $r_\text{ph}$ and the rest-frame $f_\text{BB}$.
3. The comparison with the statistical errors: well below those of $r_0$, $r_\text{ph}$ and $f_\text{BB}$; comparable to or larger than those of $E_\text{iso}$ $(2-8\%)$, the thermal $\Gamma$ $(2-4\%)$ and the opacity limits $(0.4-6\%)$.
4. The last sentence gives at most $0.23\%$ for the thermal $\Gamma$ over either limit.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1-3: `s5:15` p.10
- 4: `s5:17` p.11

**Why:** a miss means the sentences are missing or an expression is broken.

**Source-checked 2026-12-10** (not visual): every number was recomputed from `redshift_uncertainty_080916c.csv`; at $z=4.35$ the script reproduces the committed Limit A and B values exactly and the other quantities to within 4.9% of the committed medians (best-fit value against a median); two runs give a byte-identical CSV; a scratch build of the sources has no errors.

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

---

### V-036 — 2026-12-11 — Appendix header and episode labels, E_iso axis, light-curve, peak-energy and ΔC-stat labels

**What changed** (generators in `GRBResearchWork`; outputs synced to `GRBResearchPaper`): `REVIEW_FINDINGS.md` section 5 items on labels and units.

**What to check** (rendered PDF):

1. Appendix B tables (`appendices/table_{080916C,131014A,140206B,231129C}_large.tex`; `main.tex` has them commented out, so enable them to see this): the caption says "values in parentheses are the uncertainties in the measured parameters" (no sentence about $\lambda_1$, $\lambda_2$; section 5 defines them); the group heading reads "BAND/CPL/SBPL" (was SBPL/BAND/CPL), and the fourth column heading "Peak/Break Energy" (was Break/Peak); the shared index columns read " $\alpha / \lambda_1$ " and " $\beta / \lambda_2$ "; the blackbody amplitude column reads $\times10^{-6}$ with unit $\text{ph cm}^{-2}\text{ s}^{-1}\text{ keV}^{-3}$; the episode rows read "Episode TR1" to "TR6" (and EX0, EX1, "Time integrated" as before), with the same time ranges as before.
2. `tab:eiso` and the Amati figure (and the three-redshift Amati table): the $E_\text{iso}$ label reads " $E_\text{iso} [10^{52}\ \text{erg}]$ ".
3. Peak-energy figure, GRB140206B inset: the TR6 horizontal bar spans the whole interval, 100 to 154 s.
4. Light-curve figures (all four): the x label reads "Time since $T_0 [s]$ ".
5. $\Delta C$-stat figure: the y label reads "$\Delta C$-stat (BASE $\to$ BASE+BB)" with a hyphen, not a minus sign.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `table_080916C_large.tex:5` p.42, `table_131014A_large.tex:5` p.44, `table_140206B_large.tex:5` p.45, `table_231129C_large.tex:5` p.46
- 2: `amati_relationship_table.tex:5` p.13, `amati_relationship_table.tex:7` p.13, `amati_relationship_table.tex:12` p.13, `amati_relationship_unknown_z_table.tex:5` p.13, `amati_relationship_unknown_z_table.tex:7` p.13, `amati_relationship_unknown_z_table.tex:12` p.13, `s5:206` p.14
- 3: `s5:50` p.11
- 4: `s3:58` p.6, `s3:73` p.7
- 5: `s6:66` p.33

**Why:** misses mean the figure or table copy in the paper repo is stale.

**Source-checked 2026-12-11** (not visual of the PDF): the four appendix tables, regenerated from `cstat_run_20260906_042217.log`, differ from the committed ones only in the lines listed in item 1 (the unmodified generator reproduced the committed tables byte for byte first); Roman numeral $n$ equals TR$n$ by interval for all four bursts; the Amati and peak-energy CSVs reproduce the committed ones to within 2e-9 (restored, not committed); the regenerated PNGs of items 2 to 5 were opened and show the new labels; a scratch build with the appendix tables enabled gives no errors.

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

---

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

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

---

### V-038 — 2026-12-11 — kT ≲ 10 keV sentence restored in section 4.2

**What changed:** `section-4-joint-analysis-results.tex`: the sentence that had been commented out (at 15 keV) is uncommented and now reads "We impose an additional lower bound on the blackbody temperature: fits returning $kT \lesssim 10$\,keV, the lower edge of the NaI energy range, are not accepted as blackbody detections, regardless of their \dcstat\ or SAFE status." The same commit corrects the still-commented Protassov paragraph (three near-threshold detections), which does not show in the PDF.

**What to check** (rendered PDF): the sentence appears as a short paragraph of its own in section 4.2, directly after the paragraph that ends "... to the blackbody or to the power law alone", with `\dcstat` rendered and no stray `%`. If a standalone one-sentence paragraph reads badly, say so and I will move it into that paragraph.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1: `s4:43` p.8

**Why:** user decision (RMFIT also takes about 10 keV as the NaI lower boundary). No fit in the sample has kT between 10 and 15 keV, so the value changes no result; the 13 selected detections have kT of 27 keV or more. The rule is not coded in `safe_good_best.py`.

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

---

### V-039 — 2026-12-11 — GRB140206B TR4 partner row dropped from the appendix partner table

**What changed:** `tex_files/generated/outflow_partner_table.tex` (regenerated, synced) lists 6 partners instead of 7: GRB140206B TR4 is gone. `main.tex` (appendix "Blackbody partner models") has one new sentence naming it.

**What to check** (rendered PDF, appendix "Blackbody partner models" and `tab:outflow_partner`): (1) the table has GRB080916C TR2 and TR3, GRB140206B T90, TR2 and TR3 (red, MARGINAL), and GRB231129C EX1, and no TR4; (2) the caption has the new sentence "A partner whose blackbody has $kT<10$\,keV, the lower edge of the NaI range, is not listed."; (3) the new sentence in the appendix text reads "... is not listed either (GRB140206B TR4, $kT=5.0$\,keV)"; (4) numbers in the remaining rows are unchanged, except that three values print one decimal fewer (GRB140206B T90 and TR2 at $r_0=10^9$ cm: 107.3, 38.7; GRB231129C EX1: 11.7), because the number format follows the listed rows.

**Where** (source line, PDF page; build of 2026-12-14 00:11):

- 1, 2, 4: `outflow_partner_table.tex:5` p.47
- 3: `main:88` p.47

**Why:** user decision; the fit's kT is below the 10 keV rule of section 4.2 and a referee already raised it. The partner CSV and figure still hold the row.

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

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

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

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

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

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

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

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

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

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

Closed on 2026-12-24: confirmed by the user.

Status: **CONFIRMED** (2026-12-24)

---

### V-045 — 2026-12-13 — EX episode rule and the GRB140206B first pulse

**What changed:** `section-3-data-preparation-and-analysis.tex`, `section-6-discussion.tex`, `ref.bib` (new `Li2019`).

**What to check** (rendered PDF):

1. Section 3, episode list: the EX entry names the onset leading into T05 and the tail following T95; "without gaps" and "returns to background" are gone.
2. Section 3, GRB140206B subsection: two new sentences on the faint pulse at T0 (less than 2% of the net counts, not in EX0); T05 and the 10-400 keV range render with no stray spacing.
3. Section 6, GRB140206B paragraph: "so within our episodes a detectable photospheric contribution is confined to the rise of the main emission, before its brightest peak".
4. Section 3 reads "A distinct, faint pulse"; section 6 then says the preceding pulse is well described by a blackbody alone, citing Li 2019, which appears in the reference list with no undefined citation.

**Where** (source line, PDF page, L/R = column; build of 2026-12-24 21:49):

- 1: `s3:26-31` p.5 L
- 2: `s3:114-115` p.6 L-R
- 3: `s6:74` p.33 R
- 4: `s3:114` p.6 L, `s6:75` p.33 R

Closed on 2026-12-26: confirmed by the user.

Status: **CONFIRMED** (2026-12-26)

---

### V-046 — 2026-12-13 — Opacity referee point

**What changed:** `section-5-data-analysis.tex`, `section-6-discussion.tex`, `section-7-conclusion.tex`.

**What to check** (rendered PDF):

1. Section 5, variability timescale: after "Where pulses overlap ...", a sentence giving 447 rather than 741 for TR2 of GRB080916C.
2. Section 5, end of the thermal comparison: "a necessary condition for consistency"; "non-trivial check" is gone.
3. Section 6, Abdo paragraph: "has two parts", then First / Second / "With their spectral fits" / "Allowing for both"; the equation references and the section reference render with no "??"; no "likely explanation" or "As a further check" left.
4. Section 7: the TR2 sentence ends with "which pulse is assigned to its highest-energy photon" and a section number.

**Where** (source line, PDF page, L/R = column; build of 2026-12-24 21:49):

- 1: `s5:300` p.15 R
- 2: `s5:644` p.24 L
- 3: `s6:29-33` p.32 L
- 4: `s7:21` p.35 R

Closed on 2026-12-26: confirmed by the user.

Status: **CONFIRMED** (2026-12-26)

---

### V-047 — 2026-12-13 — $1+\sigma_0$ below unity

**What changed:** `abstract.tex`, `section-5-data-analysis.tex`, `section-6-discussion.tex`, `section-7-conclusion.tex`.

**What to check** (rendered PDF):

1. Abstract: "1.6--14", then the sentence about four episodes with no physical solution at $10^8$ cm.
2. Section 5, after the stage 1 numbers: "cannot be smaller than unity" and the sentence giving the radii needed by TR2 of GRB131014A and by GRB231129C; the figure caption says "below which there is no physical solution".
3. Section 6: "consistent with $\sigma_0=0$" at the thresholds; no "compatible with a baryon-dominated fireball" left.
4. Section 7: same range and exception, burst names render.
5. After running `stage1_to_latex.py` and the sync: the stage 1 table marks 0.70, 0.57, 0.58 and 0.45 with a section sign and a note.

**Where** (source line, PDF page, L/R = column; build of 2026-12-24 21:49):

- 1: `abs:15` p.1 R
- 2: `s5:830-834` p.27 R to p.28 L, figure caption `s5:844` p.29
- 3: `s6:92-93` p.34 L
- 4: `s7:30` p.35 R to p.36 L
- 5: `outflow_stage1_table.tex:30,37-39,46` p.27

Closed on 2026-12-26: confirmed by the user.

Status: **CONFIRMED** (2026-12-26)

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

**Where** (source line, PDF page, L/R = column; build of 2026-12-24 21:49):

- 1: `abs:16` p.1 R, `s7:31` p.36 L
- 2: `s5:867-869` p.28 R (three radii), `s5:910` p.29 L (Abdo check), `s5:919-924` p.29 R (after the tables)
- 3: `outflow_stage2_table.tex:5` p.30, `outflow_stage2_unknown_z_table.tex:5` p.30
- 4: `s6:102-109` p.34 R, `s6:115` p.34 R
- 5: `outflow_stage1_table.tex:30,37-39,46` p.27
- 6: `seed_table.tex:33` p.47
- 7: `s5:928-932` p.30 L
- 8: superseded

Closed on 2026-12-26: confirmed by the user.

Status: **CONFIRMED** (2026-12-26)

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

**Where** (source line, PDF page, L/R = column; build of 2026-12-24 21:49):

- 1: `abs:16-17` p.1 R
- 2: `s5:870-876` p.28 R
- 3: `s5:920` p.29 R, `s5:928` p.30 L
- 4: `s5:934-940` p.30 L-R
- 5: `s5:944` p.30 R
- 6: `s6:108`, `s6:111`, `s6:116` p.34 R
- 7: `s7:31-32` p.36 L

Closed on 2026-12-26: confirmed by the user.

Status: **CONFIRMED** (2026-12-26)

---

### V-050 — 2026-12-13 — Four text fixes in sections 3 and 5

**What changed:** `section-3-data-preparation-and-analysis.tex` (three sentences), `section-5-data-analysis.tex` (one).

**What to check** (rendered PDF):

1. Section 3, before the duration table: "The GBM detectors selected for each GRB, and their angular separations from the source, are given in Section ..." with no "??".
2. Section 3, LAT data: "gll_iem_v07.fits". Also confirm that this is the file your LAT run used; no file in the repos records it.
3. Section 3, GRB080916C: the region's outer boundary reaches "$\sim96^\circ$ at most" (source zenith $83.4$--$83.7^\circ$ from the spacecraft position, plus $12^\circ$).
4. Section 5, the unknown-redshift limits: "Limit B does not use the photon energy, although where $t_\mathrm{v}$ comes from a pulse fit the flagged photon's arrival time still selects the pulse."

**Where** (source line, PDF page, L/R = column; build of 2026-12-24 21:49):

- 1: `s3:37` p.5 L
- 2: `s3:88` p.5 R
- 3: `s3:98` p.5 R
- 4: `s5:384` p.17 R

Closed on 2026-12-26: confirmed by the user.

Status: **CONFIRMED** (2026-12-26)

### V-051 — 2026-12-14 — LAT zenith and off-axis angles from the pointing files

**What changed:** `section-3-data-preparation-and-analysis.tex` (five values), `section-6-discussion.tex` (one).

**What to check** (rendered PDF):

1. Section 3, GRB131014A: zenith angle "$\sim76^\circ$" and off-axis angle "$\sim73^\circ$".
2. Section 6, the off-axis discussion: "$\sim73^\circ$"; no "$70^\circ$" left for this burst.
3. Section 3, off-axis angles of the other bursts: GRB080916C "$\sim49^\circ$", GRB140206B "$46^\circ$, decreasing to $34^\circ$", GRB231129C "$49^\circ$".

Computed from `gll_ft2_tr_bn131014215_v00.fit` (zenith 75.5 to 76.3, off-axis 72.5 to 73.6 over T0 to T95, for the analysis and file positions). The other bursts, from their `gll_ft2` files: GRB080916C off-axis 48.8 to 48.9 at trigger, GRB140206B 46.2 at trigger and 33.8 to 33.9 at T95, GRB231129C 49.0 to 49.1 at trigger.

**Where** (source line, PDF page, L/R = column; build of 2026-12-24 21:49):

- 1: `s3:106-107` p.5 R
- 2: `s6:44` p.32 R
- 3: `s3:97` p.5 R, `s3:117` p.6 R, `s3:126` p.7 L

Closed on 2026-12-26: confirmed by the user.

Status: **CONFIRMED** (2026-12-26)

---

### V-052 — 2026-12-26 — Ranges and percentages through siunitx

**What changed:** `preamble.tex` (one `\sisetup` line), `main.tex`, sections 1 and 3 to 7, and the captions of `bb_fraction_table.tex` and `lat_info_table.tex` with their generators. No values change; `0.050` and `0.10` are restored in section 7.

**What to check** (rendered PDF):

1. Ranges print with an en dash and one unit, e.g. "40–44 keV" and "0.07–0.13"; none prints as a subtraction.
2. Section 5, unknown-redshift limits: "from ... 46–341 to 162–1226" and "from 25–143 to 84–497" read clearly.
3. Powers of ten: "(0.95–1.4) × 10^53 erg" and the 1–10^4 keV band in section 5; the base radii 10^8–10^10 cm in section 7.
4. Words kept: "from 10 to 900 keV" and "between 30 and 40 keV" in section 3; "ranging from 0.050 to 0.246" in section 7.
5. Percentages have a small space before the sign; the Guiriec et al. sentence in section 1 reads "(4 ± 2) %".
6. Section 7: "0.08–0.10", matching the abstract.

**Where** (source line):

- 1: `main:72`, `s1:19`, `s6:8-10,16`
- 2: `s5:385`
- 3: `s5:149`, `s5:911`, `s7:31`
- 4: `s3:10-11`, `s7:8`
- 5: `s1:30`, `s5:15-17`, `s5:401-404`
- 6: `s7:9`

Closed on 2026-12-26: confirmed by the user, who also changed `\sirangeDuration` in `preamble.tex` to the same unspaced en dash, so the episode intervals in the tables print as "1.280–64.256 s".

Status: **CONFIRMED** (2026-12-26)

---

### V-053 — 2026-12-26 — 2SBPL subsection, equation and results table

**What changed:** new subsection "Synchrotron alternative to the blackbody" in section 4 (before "Spectral Energy Distributions"), the generated table `two_sbpl_table.tex`, and the macros `\twosbpl` and `\twosbplbb` in `preamble.tex`.

**What to check** (rendered PDF):

1. The 2SBPL equation fits the column and is readable; if it is too wide, it needs `figure*`-style full width or more line breaks.
2. The table has 13 rows in five episode blocks, and each block header reads like "GRB080916C, TR1 (Band 435.56/345, SBPL 443.62/345, Band+BB 406.63/343, SBPL+BB 405.10/343)" with a space after each model name.
3. Fixed slopes print as −2/3 and −3/2. Footnote a is on the 2SBPL+BB row of GRB231129C, footnote b on the fixed row of GRB231129C.
4. The text reads correctly to someone who has not seen the fits, and ends with "so this fit is listed but not counted as a BB detection".

**Where** (source line, PDF page, L/R = column; test build of 2026-12-26 22:09, 49 pages):

- 1: `s4:79-87` p.9 L (equation 1)
- 2, 3: `s4:107` p.11, full width (table 3; source `tex_files/generated/two_sbpl_table.tex`)
- 4: `s4:76-105` p.8 R to p.10 L (section 4.3); the last sentence is `s4:105`, p.9 R to p.10 L

**Why:** the table is new and wide, and the equation has not been seen rendered. Sections 6 and 7 still say the 2SBPL was not tested (`s6:42`, `s7:47-48`), so the paper contradicts itself until those are rewritten.

Status: **CONFIRMED** (2026-12-26)

### V-054 — 2026-12-27 — 2SBPL result carried through the paper

**What changed:** the drafts of `REWRITE.md` are applied to the abstract and sections 1, 4.3, 5.5, 5.6, 6.1, 6.2 and 7, the 2SBPL table is split into a C-stat table in section 4.3 (`two_sbpl_cstat_table.tex`, new) and a parameter table in appendix B.5 (`two_sbpl_table.tex`), and five sentences outside the drafts are reworded in the same sense (`main.tex:72`, `s6:12,95,98`, `s7:22,24`).

**What to check** (rendered PDF):

1. Abstract: "Γ ≈ 750–860" (not 880), and the sentence "A blackbody added to it meets all our detection criteria only in the second time-resolved episode of GRB 131014A".
2. Section 4.3: "All three variants were fitted in all five episodes", then the results: gains of 73.3 and 16.0 (GRB131014A TR2, TR1), 7.4 (GRB080916C), 2.1 (GRB140206B) and 67.6 (GRB231129C, not SAFE). Also the 2SBPL against SBPL+BB (lower by 0.3 in GRB131014A TR2, worse by 39.8 in GRB231129C TR1), the free slopes of GRB140206B (−0.80 ± 0.03 and −1.66 ± 0.06) and kT = 175.7 ± 9.0 keV for GRB131014A TR1.
3. Tables. Table 3 (C-stat) has 5 episodes, each with the burst name above the episode label in the first column and the numbers centred across both lines, under the headings k = 4, 6 and 8; the last column reads 7.44, 16.02, **73.26**, 2.14, 67.58, with only 73.26 in bold, and footnote a is on 403.85 and 660.55. Table 23 (parameters, appendix B.5) has 15 rows and no C-stat column; its 2SBPL+BB row of GRB080916C has footnotes a and b. The text of section 4.3 refers to both.
4. End of section 6.1: new paragraph starting "The 2SBPL fits of Sect. 4.3 show how much of this picture depends on the assumed continuum".
5. Section 7: new paragraph starting "We tested whether a continuum with an additional low-energy break"; the fourth item of the list no longer says that the 2SBPL has not been fitted.
6. The other reworded sentences read correctly, and none says that a blackbody is required in every burst without "relative to a one-break continuum" or equivalent.

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-27 with draft graphics, 51 pages; positions from its SyncTeX file):

- 1: Γ range `abs:17` p.1 R; blackbody sentence `abs:12` p.1 L (the reworded part is `abs:8-13` p.1 L, and `abs:22` p.1 R)
- 2: `s4:101-116` p.9 R (GRB140206B slopes `s4:110`); comparison with SBPL+BB `s4:116` p.9 R; gains `s4:118-122` p.9 R, bottom, to p.10 L; `s4:124-127` p.10 L (GRB131014A TR1 temperature `s4:126`)
- 3: table 3 p.11, full width (`s4:129`, `tex_files/generated/two_sbpl_cstat_table.tex`); table 23 p.49 (`main.tex:83-85`, `tex_files/generated/two_sbpl_table.tex`); the reference to both is `s4:103` p.9 R
- 4: `s6:81-89` p.35 R to p.36 L
- 5: new paragraph `s7:16-20` p.37 R; list item `s7:53-54` p.38 R, bottom, to p.39 L
- 6: `s1:62-63` p.3 L to R; `s5:411` p.20 R, top; `s5:544` p.23 R; `s6:6-7` and `s6:12` p.33 L; `s6:21` p.33 R; `s6:43` p.34 R; `s6:92`, `s6:95` and `s6:98` p.36 L; `s7:8` p.37 L; `s7:22` and `s7:24` p.37 R; `s7:60` p.39 L; `main.tex:72` p.44, full width (appendix B)

**Why:** a failed check on 2, 3 or 5 means that the text and the table disagree, or that the paper still says the 2SBPL was not tested.

Status: **CONFIRMED** (2026-12-27)

### V-055 — 2026-12-27 — Outflow composition section removed, short abstract

**What changed:** sections 5.7 and 6.3 and appendix C ("Blackbody partner models") are removed with their tables and figure; sections 4, 5, 6.2 and 7 and the seed table are adjusted. The abstract is replaced by the short one (`abstract_short.tex`).

**What to check** (rendered PDF):

1. Section 5 ends with 5.6 (photospheric radius), section 6 with 6.2, and appendix C is "Monte Carlo seeds".
2. End of section 6.2: one paragraph starting "The photospheric quantities of Sect. 5.6 assume a pure fireball" and ending "and measured redshifts". It reads correctly, and says that Zhang & Pe'er argued "for Lorentz factors down to 200".
3. Abstract: the short version, starting "We present joint Fermi GBM and LAT spectral fits" and ending "much of the same low-energy curvature"; it has nine sentences, with "5–25 %", "Γ ≈ 750–860" and a radius of 6×10¹¹ to 1.4×10¹² cm, and none on magnetisation.
4. Section 7: no paragraph on the outflow composition, and four items in the list of open issues.
5. Moved facts: "improves the C-stat by 24.9, below the threshold of 28.74" (section 4, GRB140206B) and "between ≈40 and 100 MeV, where neither instrument does" (section 5.5).
6. No "??" anywhere, and the seed table has 16 rows with no outflow entry.

**Where** (source line, PDF page, L/R = column; Claude's test build of 2026-12-27 with draft graphics; positions from its SyncTeX file, and pages can shift with the real figures):

- 1: section 6 starts on p.26, section 7 on p.31, appendix C on p.43
- 2: `s6:100-108` p.30 R
- 3: `abstract_short.tex:2-10` p.1 L
- 4: `s7:33-49` p.32
- 5: `s4:162` p.10 R; `s5:458` p.20 R
- 6: table 19 p.43

**Why:** a failed check means that the text still refers to results that are no longer in the paper.

Status: **CONFIRMED** (2026-12-27)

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
- **Section 5:** $f_\mathrm{BB}$ from 0.050 to 0.240; GRB231129C 0.20-0.24; ratios 2.9-4.8 and 2.0-3.2; $\Gamma$ ratios 1.4-4.0 and 3.3-8.5 for all ten episodes (in the displayed equation; the text below it splits the second range into 4.2-8.5 for four episodes and 3.3-6.6 for the other six); "Four of the ten episodes use a duration-based upper bound". The numbers must agree with the tables next to them.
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

**Status:** CONFIRMED (user, 2026-12-28)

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

**Status:** CONFIRMED (user, 2026-12-28)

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

**Status:** CONFIRMED (user, 2026-12-28)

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

**Status:** CONFIRMED (user, 2026-12-28)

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

**Status:** CONFIRMED (user, 2026-12-28)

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

**Status:** CONFIRMED (user, 2026-12-28)

---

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

**Confirmed by the user (2026-12-28):** upright pages, bold selected rows without gray, full-width tables. The other checks followed later the same day.

**Status:** CONFIRMED (user, 2026-12-28)

### V-064 — 2026-12-29 — Changes after the independent audit

**What changed:** wording in the abstract and sections 4, 5 and 7; one sentence in section 3; the lower and upper errors of the fluence table, which were swapped; one row and the caption of the seed table. No fit, C-stat, central value or figure of the paper changed. The findings and decisions are in `audit_scratch/AUDIT_ANSWERED.md`, outside both repos.

**What to check:**
1. Abstract: the blackbody "improves the fit above our detection threshold in at least one episode of every burst".
2. Section 4, after the simulation of the threshold: two new sentences, with "less than 3×10⁻⁵ (95% confidence), about 4.2σ for a single test" and the definition of "significant".
3. Section 4, after the 2SBPL equation: a new sentence on E_p, ending "by up to 16% in the fits with constrained parameters".
4. Section 4: the 2SBPL is worse than SBPL+BB "by 39.4 and 48.7", with no comparison to Band+BB after it.
5. Section 5, blackbody fraction: the passage on GRB231129C with Band+BB instead of SBPL+BB is gone, and the text around the gap reads well.
6. Section 5, end of the opacity discussion: "using only the non-thermal continuum of the fit" and "from the blackbody component".
7. Section 7: "a ranking robust to this choice of comparison band, for the selected models", and "derived from the thermal component" without "independently".
8. Fluence table (table 1): errors −0.0810 +0.0568 (GRB080916C), −0.0208 +0.0228 (GRB131014A), −0.0354 +0.0333 (GRB140206B), −0.0092 +0.0096 (GRB231129C).
9. Seed table: 16 rows, none for "the alternative continuum model"; the caption ends "while keeping every random draw reproducible".
10. Section 3, after the sentence on `gtbin` and `gtrspgen`: "The relative normalisations of the detectors were not left free, and no effective-area correction was applied."

**Where** (source lines as of 2026-12-29; the PDF was not built, so no page numbers):

- 1: `abs:3`
- 2: `s4:33-34`
- 3: `s4:97`
- 4: `s4:125`
- 5: `s5:512-524`
- 6: `s5:640`
- 7: `s7:9`, `s7:28`
- 8: `generated/fluence_table.tex:15-18`
- 9: `generated/seed_table.tex:8` and the rows below it
- 10: `s3:86`

**Status:** CONFIRMED (2026-12-29, user).
