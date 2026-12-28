# Passages of the paper affected by the hot blackbody fits

Written 2026-12-28, after the pipeline run `2888f27` (step 9 of `REPLACEMENT_PLAN.md`). **All passages were applied to the paper on 2026-12-28 (`REWRITE.md` I, L, N2, N4, O4, P and Q); this file is kept as a record.** `s4:34` means line 34 of `tex_files/section-4-*.tex` in `GRBResearchPaper` at `5c72d5b`. New values come from the CSVs of that run and from `results.json`. Draft text for some passages is in `md_file_refs/REWRITE.md`, section P.

## A. Statements that are no longer true

| Where | Now says | With the new fits |
|---|---|---|
| s4:155-157, s4:175-176, s4:182, s5:506, s6:40-43, s7:11 | The blackbody is a shoulder on the low-energy side of the main peak, in GRB131014A a factor 2.5 to 3.2 below it | Only for GRB131014A T90, EX0 and TR1 (factor 3.1 to 3.2). In GRB131014A TR2 and EX1 and in GRB231129C T90, EX0 and TR1 the blackbody peaks **above** the continuum peak, by a factor 2.1 to 2.5 (e.g. TR2: 410 against 162 keV) |
| s5:57 | In all thirteen blackbody episodes the low-energy index is softer than without the blackbody, by 0.13 to 0.37 | Softer by 0.13 to 0.25 in the eight cool episodes; **harder** by 0.05 to 0.11 in the five hot ones |
| s4:177, s4:182, s6:44 | GRB231129C T90 lies just below the synchrotron limit; seven of eight intervals at or beyond it | All eight are harder than -2/3, by more than 16 sigma. GRB231129C: -0.31, -0.08, -0.09 (T90, EX0, TR1) |
| s4:179 | SBPL+BB could not be constrained in GRB231129C TR2 | It is SAFE now, but its gain is 27.1, below 28.74 |
| s4:34 | Five +PL+BB fits exceed the threshold, by 28.8 to 81.4 | Three do, by 36.5 to 62.9: GRB131014A T90, GRB231129C TR2 and EX1. (GRB131014A EX1 and GRB231129C T90 drop out, because the hot +BB fit is better) |
| s4:116 | In GRB131014A TR2 the 2SBPL equals SBPL+BB | It is worse by 39.4. In GRB231129C TR1 it is worse by 48.7 (was 39.8) |
| s4:126 | The 176 keV blackbody of 2SBPL+BB in GRB131014A TR1 is not the same component as in the other models | It is close to the hot SBPL+BB (162.6 +/- 3.9 keV), which is not the selected model there |
| s5:523-526 | Band+BB has a lower C-stat than SBPL+BB in GRB231129C, by 19, 9 and 8 | SBPL+BB is lower by 40.8 (T90) and 5.3 (EX0); equal in TR1 (0.1). The ranking as most thermal burst does **not** hold with Band+BB: its T90 value, 0.142, is below GRB131014A TR2 (0.181) |
| s5:534 | Only TR2 of GRB131014A stands out (0.127), the other four are at 0.072 to 0.078 | TR2 (0.181) and EX1 (0.172) stand out, the other three are at 0.072 to 0.079. Both use the hot solution, so this is not evidence of a change within the burst |
| s5:686-693 | The radii of GRB131014A and GRB231129C are 2.4 to 14 times those of the other two bursts | No longer so: GRB231129C 7.0e11 to 9.4e11 cm, GRB131014A 8.1e11 to 5.9e12 cm, against 6.1e11 to 1.4e12 (GRB080916C) and 5.6e11 to 7.5e11 cm (GRB140206B). The large radii are those of the three cool episodes. Rewrite the paragraph |
| s5:670 | Closest to Limit A in GRB131014A (1.1 to 1.6), weakest in GRB140206B (2.6 to 3.0) | GRB131014A 1.4 to 2.0; the largest factors are now in GRB231129C (3.1 to 4.0) |

## B. Numbers to replace

| Where | Quantity | Old | New |
|---|---|---|---|
| abstract:9, abstract_short:3, s7:8 | kT over the sample | 27 to 59 keV | 35 to 107 keV |
| abstract:14, s5:503, s7:8 | f_BB over the sample | 0.050 to 0.246 | 0.050 to 0.240 |
| abstract_short:4 | share of the energy flux | 5 to 25% | 5 to 24% |
| abstract:15, s5:509, s6:9, s7:9 | f_BB of GRB231129C | 0.21 to 0.25 | 0.20 to 0.24 |
| abstract:15, s5:512, s7:9 | ratio to GRB080916C, observer frame | 3.0 to 4.9 | 2.9 to 4.8 |
| abstract:15, s5:514, s7:9 | ratio to GRB080916C, rest frame | 2.1 to 3.3 | 2.0 to 3.2 |
| s6:10, s6:48 | f_BB of GRB131014A | 0.07 to 0.13 | 0.07 to 0.18 |
| s6:14 | f_BB of GRB131014A, rest frame | 0.075 to 0.130 | 0.076 to 0.188 |
| s4:153 | gain of the blackbody in GRB131014A TR2 | 74 | 114 |
| s6:54 | kT of GRB131014A and factor below the LAT band | 27 to 44 keV, 2300 to 3700 | 35 to 105 keV, 950 to 2850 |
| s6:78-79 | GBM-only comparison | | draft P4 in `REWRITE.md` |
| s5:65 | EX1 and TR2 index of GRB131014A | differ by 1.1 combined errors | by 2.9 |
| s5:150 | E_iso of GRB231129C T90, z = 2 | 7.9e53 erg | 8.2e53 erg |
| s5:153 | TR1 + TR2 against T90 for GRB131014A and GRB231129C | within 5% | within about 1% |
| s5:663, s7:31 | thermal Gamma over Limit A, ten episodes | 1.1 to 3.0 | 1.4 to 4.0 |
| s5:665, s7:31 | thermal Gamma over Limit B, ten episodes | 2.7 to 9.4 | 3.3 to 8.5 |
| s5:671 | the four with a duration as t_v | 1.6 to 3.0 and 4.2 to 9.4 | 1.6 to 3.1 and 4.2 to 8.5 |
| s5:671, s7:33 | the six with a measured t_v | 1.1 to 2.9 and 2.7 to 6.1 | 1.4 to 4.0 and 3.3 to 6.6 |

## C. To add

- The rule on the two solutions and on alpha >= 0, and the dependence of the result on the choice of solution: `REWRITE.md` P1, P2 and P3. The appendix table is `two_solutions_table.tex`.
- $f_\mathrm{BB}$ of GRB131014A depends on the solution (hot/cool ratio 1.4 to 3.8 in the same episode); that of GRB231129C hardly does (0.86 to 1.00). Draft in P2.
- kT rises from 44 keV (TR1) to 105 keV (TR2) in GRB131014A because the selected solution changes. It must not be described as heating.
- The T90 fit of GRB131014A stays cool (35 keV) although it contains TR2 (105 keV). A referee will ask about this.
- A note in the appendix tables that some non-selected models keep the cool solution.

## D. Checked and still correct

- The selected model of every episode, and everything about GRB080916C and GRB140206B except the last digits listed in E.
- s4:107-110, 113-115, 119-120 (2SBPL): those fits did not change. "Three of the five episodes" in both abstracts stands.
- s5:191: every episode of GRB131014A and GRB231129C is still inside the 2 sigma band of the Amati relation (at most 1.6 sigma).
- s6:41: the +PL+BB gains of 62.9 and 51.5 in GRB231129C.

To be checked by eye on the new figures: s5:78-81 (trend of the high-energy index), and the text on `peak_energy`, `butterfly_all`.

## E. GRB140206B

Its fits did not change, but the pulse fit does not end at exactly the same place on the lab machine. This PC (same packages) reproduces the old values exactly. The largest change in a tabulated t_v is TR3, 2.30 to 2.38 s, with an error of 0.4 to 0.7 s; Gamma_min changes by 1 or 2 units. Any t_v quoted in the text must be taken from the new table.

The small shifts in its fluence and E_iso have another cause: this PC reproduces the lab values (to 1e-8), not the old ones. `grb_fluence.py` and `amati_relationship.py` use one sequence of random numbers for all bursts in turn. The new fits of GRB131014A, which comes before GRB140206B, most likely use a different number of draws (redrawn unphysical samples), so GRB140206B gets different random numbers; GRB080916C comes first and does not change. The shifts are Monte Carlo noise: T90 fluence 1.7378 to 1.7385, with an error of 0.035.

## F. The two-break test, after the hot 2SBPL+BB fits

Fitted by the user on 2026-12-28 (`two_sbpl/two_sbpl.md`). The rule on alpha >= 0 now applies to 2SBPL+BB too (user). **No episode passes all criteria for a blackbody on top of two breaks**, so these passages change:

| Where | Now says | With the new fits |
|---|---|---|
| abstract:13, abstract_short:8, s4:122, s7:19 | Only GRB131014A TR2 requires a blackbody in addition to two breaks | No episode does by our criteria. In GRB131014A TR2 and GRB231129C TR1 it improves the fit by 82.6 and 74.1, but alpha1 is 0.03 +/- 0.10 (unconstrained) and 0.33 +/- 0.12 (positive) |
| s4:104 | Two 2SBPL+BB fits are not SAFE: GRB080916C and GRB231129C | GRB080916C and GRB131014A TR2; GRB231129C TR1 is SAFE but has alpha1 >= 0 |
| s4:118 | Gain 73.3 in GRB131014A TR2 | 82.6 |
| s4:121 | Gain 67.6 in GRB231129C, fit not SAFE | 74.1, fit SAFE, alpha1 >= 0 |
| s4:124-125 | kT depends on the continuum: 12.3 keV (2SBPL) against 27.2 (SBPL) and 29.7 (Band); 17.1 against 31.0 and 31.8 | 103.0 +/- 3.6 against 104.5 +/- 4.6 keV (SBPL), and 87.4 +/- 2.8 against 92.1 +/- 3.9 keV (SBPL). The Band+BB values (29.7 and 31.8) are cool solutions, not selected |
| s6:50 | The 11 to 15 keV blackbody of Bordoloi et al. is close to our 12 keV in TR2 with two breaks | Our best fit there is 103 keV; the 12 keV fit is a second minimum, 9.4 higher |
| s6:95 | TR2 is the strongest case: a blackbody is required with either continuum, and kT falls to 12 keV | Not by our criteria. kT is the same with both continua |
| s6:96 | GRB231129C is supporting evidence, because the combined fit is not SAFE | Still supporting evidence, now because alpha1 >= 0 |

Still true: with equal numbers of parameters, SBPL+BB is better than the 2SBPL by 39.4 (GRB131014A TR2) and 48.7 (GRB231129C TR1), and all these fits pass every criterion.

## Tables and figures

Copied by `sync_paper_assets.py`, not run yet. Tables with new values: the appendix tables of GRB131014A and GRB231129C, `bb_fraction`, `bb_fraction_range`, `photospheric`, `photospheric_radius_range`, `fluence`, `amati_relationship_unknown_z`, `lorentz_unknown_z`, `lorentz_limit_b_unknown_z`, `two_sbpl_cstat`, `two_sbpl`.
