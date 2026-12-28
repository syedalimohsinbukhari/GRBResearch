# Reference-continuum exercise: what we learned, and reviewer preparation

**Caution (2026-12-27).** All numbers for GRB231129C and GRB131014A below use the cool blackbody fits. Five of them have a hotter solution with a lower C-stat (`codes-for-paper/hot_blackbody/hot_blackbody.md`), so recompute these answers before using them.

Written 2026-12-11. Companion to `reference_continuum.md` (the method note). Nothing here is in the paper. It is a record of what the exercise showed and a prepared answer in case a referee raises the point.

## 1. What the exercise was

The paper selects the base continuum (Band, CPL or SBPL) first, then tests a blackbody extension of that base only (two-stage convention, kept by user decision 2026-12-11). An agent suggested checking whether the verdicts survive if the blackbody is tested on every base. We ran that as a sensitivity table over all 26 episodes. It changes no published number.

## 2. What we learned

1. **The published work stands.** Every number is correct for the selected base. The detection rules reproduce the pipeline's BEST classification in 26 of 26 episodes.
2. **Four Band/SBPL verdict differences, at threshold 28.74:**

   | Episode | Selected | Other base would | Why the pipeline's choice is defensible |
   |---|---|---|---|
   | GRB080916C TR3 | SBPL, no BB | detect (36.5 vs 24.1) | Band fits 14.8 C-stat worse |
   | GRB140206B T90 | Band, no BB | detect (64.5 vs 24.9) | SBPL fits 55.7 worse |
   | GRB140206B TR2 | Band, no BB | detect (32.8 vs 22.0) | SBPL fits 15.6 worse |
   | GRB131014A EX1 | Band, BB | reject (kT = 9.7 keV) | depends on a kT rule that is not in the code |

   The count is 4 with or without the kT rule; only its composition changes (without it, EX1 drops out and GRB140206B TR4 enters).
3. **A joint comparison would not promote those flips.** Comparing the other base's BB model directly against the selected base without BB (Δk = 2, same ΔC-stat rule, not a true likelihood-ratio test because the models are non-nested): GRB080916C TR3 improves by 21.6, GRB140206B T90 by 8.8 and TR2 by 17.3. All are below 28.74, and the last two are below even the generic 18 (9 per parameter). So the flips come from testing the blackbody on a worse continuum, not from a better overall model. EX1 is not a case of this kind, because its selected model already contains the blackbody.
4. **f_BB depends on the base, and the multiplier too.** GRB080916C moves by at most 0.6σ. GRB131014A is 2.0 to 2.9σ higher under SBPL (0.092–0.098 against 0.072–0.078). GRB231129C is 4.1σ lower at T90 under Band (0.142 against 0.227). The quoted multiplier 3.0 ≤ ρ ≤ 4.9 (2.1–3.3 rest frame) becomes 2.0–3.9 (1.4–2.6) with Band for both bursts, and 3.0–4.35 (2.1–3.0) with SBPL for both. The ranking GRB231129C > GRB080916C survives every matched base. The one exception is ρ_rest = 0.97, which comes only from the hypothetical GRB080916C TR3 detection under Band.
5. **The mixed-base effect.** The V-011 overlap between GRB231129C Band+BB T90 (0.142) and GRB131014A TR2 (0.127) compares different bases. With Band for both, GRB131014A TR2 is about 0.116 and there is no overlap.
6. **The 28.74 threshold is uncalibrated, and GRB080916C is the exposed burst.** The set of 13 detections is identical for every threshold from 25 to 28.9; 28.74 sits 0.16 below the lowest accepted episode (GRB080916C TR1, 28.9). GRB080916C has three detections up to 28.74 (TR1 28.9, EX0 30.5, T90 38.3), two at 30, one from 32 to 36.86 and none at 40. The three episodes within 1.8 units of the threshold are GRB080916C TR1, GRB131014A EX1 (30.4) and GRB080916C EX0. The other three bursts keep at least one detection up to 40.
7. **Process lessons.**
   - Check where a rule lives before attributing it to the paper. The kT rule was commented out of the paper source and is not in `safe_good_best.py`; I had presented it as a rule of §4.2 and corrected that. Resolved 2026-12-11: the sentence is back in the paper with 10 keV (the NaI lower edge) instead of 15 keV.
   - Do not report a count without saying what it depends on (the flip count of 4 looked like a fact about the data, but its composition depends on the kT rule).
   - Compare like with like: the paper's multiplier mixes bases, which a matched-base table shows at once.

## 3. Prepared answers if a referee raises the point

**"Why is the blackbody tested only on the preferred base? Detections could depend on the continuum."**
The base is chosen first, by the working-group convention, and the blackbody step asks whether a thermal component improves that already-preferred continuum. We tested the dependence. Across 26 episodes 6 verdicts differ between the selected base and the other one of Band and SBPL. In every one the other base fits the continuum worse: by 15 to 56 C-stat units in GRB080916C TR3 and GRB140206B T90 and TR2, by 9.2 in GRB131014A EX1 (rejected only by the kT cut, 9.7 keV; the hot SBPL+BB fit of that episode, 96 keV, gains 58.8 and would pass), and by 5.0 and 8.0 in GRB231129C EX1 and TR2. In the first three, testing the blackbody on that base measures a thermal excess over a poorer continuum. In the two of GRB231129C the continua are nearly equal, so say plainly that their non-detection depends on the rule; the paper says this in section 6. Every burst keeps a detection with either base.
*Updated 2026-12-29 for the hot solutions; it said 3 verdicts (4 with the kT cut), and 15 to 56 for all.*

**"Why not select among all BASE+BB models jointly?"**
Band+BB and SBPL are non-nested, so ΔC-stat between them has no likelihood-ratio interpretation (the same reason BASE+PL is not its own branch). Taken at face value, Band+BB or SBPL+BB of the other base improves on the selected base by 21.6 (GRB080916C TR3), 8.8 (GRB140206B T90) and 17.3 (TR2), all below 28.74, but by 33.1 and 37.0 in GRB231129C EX1 and TR2 (Band+BB against SBPL), above it. A joint choice would therefore give 15 detections instead of 13: it adds these two and removes none, so the rule of the paper is the more conservative one.
*Updated 2026-12-29 for the hot solutions; it said that all joint improvements are below the threshold. Check: `audit_scratch/check_alternatives.py`, outside the repo.*

**"Are the f_BB values and their ratios robust?"**
For GRB080916C and GRB140206B, yes, within about 0.8σ. For GRB131014A and GRB231129C the values move by 2 to 4σ with the base. The multiplier between GRB231129C and GRB080916C is 3.0–4.9 with each burst's selected base and 2.0–3.9 with Band for both, so it is base-dependent in size but not in ordering. The quoted errors are statistical only. Offer the matched-base ratios in the response.

**"Is the 5σ threshold valid? The blackbody normalisation sits at a boundary and kT is unidentified under the null."**
The χ²(Δk) approximation is not guaranteed (Protassov et al. 2002) and we did not calibrate it by Monte Carlo (it needs RMFIT with the count spectra and responses; user decision 2026-08-31). We scanned the threshold instead: the detection set is stable from 25 to 28.9, GRB131014A, GRB140206B and GRB231129C keep detections up to 40, and GRB080916C is the burst most exposed (its EX0 and TR1 need thresholds of at most 30.5 and 28.9). If the referee presses, say plainly that the GRB080916C thermal episodes rest on the nominal threshold, and that a calibration by simulation from the fitted null model is the way to settle it.
*Update, 2026-12-27:* an approximate simulation of GRB080916C TR1 now exists (20,000 spectra, none above 24.9), so "we did not calibrate it" no longer holds for that episode. See `LAT_analysis/fit_file_counts.md`.

**"Does the kT cut matter?"**
Section 4.2 says a blackbody fit returning kT ≲ 10 keV, the lower edge of the NaI range, is not accepted as a detection. It affects no selected model: the 13 accepted detections all have kT of 27 keV or more, and no fit in the sample has kT between 10 and 15 keV (so 10 and 15 give identical results). In the sensitivity table it rejects two non-selected SBPL tests only (GRB131014A EX1, 9.7 keV; GRB140206B TR4, 5.1 keV). The rule is not coded in `safe_good_best.py`, which is harmless here for that reason. The appendix partner table no longer lists the non-selected GRB140206B TR4 Band+BB partner (kT = 4.97 keV, below the 10 keV edge; it was a referee point, `REVIEW_REFEREE.md` Appendix C). It was dropped from the table only, on 2026-12-11; the CSV still holds it.

**"How do Γ, r_ph and r_0 of GRB231129C change with Band+BB, which fits better than the selected SBPL+BB?"**
*Held for the referee response only (user, 2026-12-27): the paper derives these quantities from the selected models, and Band+BB is not selected under our criteria.*
The continuum is chosen before the blackbody is added, and SBPL is preferred to Band at that step in all three episodes. With Band+BB instead, Γ rises by 4 to 8%, r_ph falls by 10 to 16% and r_0 falls by factors of 1.5 to 2.6. The changes exceed the statistical errors, so r_0 should be read as an order of magnitude. Values at z = 2, Y = 1, SBPL+BB → Band+BB:

| Episode | C-stat | Γ | r_ph [10^12 cm] | r_0 [10^8 cm] |
|---|---|---|---|---|
| T90 | 837.2 → 818.2 | 385 → 415 | 3.5 → 2.9 | 6.4 → 2.4 |
| EX0 | 666.1 → 658.5 | 426 → 442 | 4.4 → 4.0 | 6.2 → 4.2 |
| TR1 | 688.3 → 679.3 | 415 → 432 | 4.8 → 4.2 | 9.0 → 5.3 |

Provenance: scratch run with the functions of `photospheric_radius/pe_er_photosphere.py` (`interval_samples`, `evaluate_at_redshift`) on the `SBPL_BB` and `BAND_BB` entries of `results.json`, 10,000 samples, seed 1. The SBPL+BB medians agree with `pe_er_photosphere.csv` to within 1%. No script or CSV was saved; repeat it with one before quoting the numbers to a referee.

**"Is the higher thermal fraction in GRB131014A TR2 real, or does it come from the different continuum?"**
*Held for the referee response only (user, 2026-12-27).*
It is higher with either continuum, but the size depends on the choice. TR1 and TR2 are the only two intervals of this burst with a blackbody that do not overlap. Statistical errors only, from `reference_continuum_fbb.csv`:

| Continuum in both | TR1 | TR2 | Increase |
|---|---|---|---|
| Band+BB | 0.072 ± 0.007 | 0.116 ± 0.011 | 63% (3.7σ) |
| SBPL+BB | 0.092 ± 0.007 | 0.127 ± 0.013 | 39% (2.5σ) |

In TR2, Band+BB has a lower C-stat than the selected SBPL+BB (678.5 against 704.6), because the continuum is fixed before the blackbody is added. EX1 contains TR2 and gives 0.072 ± 0.012 with Band+BB, so the higher fraction is not seen over the longer interval.

## 4. What does and does not go in the paper

- **Does not go in:** the sensitivity table, the matched-base ratios, the threshold scan, and any new f_BB sentence. The user's decision is to keep the paper's stance and hold this as an experiment.
- **Goes in (sentence corrections tied to the original methodology):** the commented-out Protassov paragraph in `section-4-joint-analysis-results.tex` says the concern is "material only for the single episode near threshold (EX1, 30.4)". That is wrong. It now reads that three detections lie within 1.8 units of 28.74 (GRB080916C TR1, GRB131014A EX1, GRB080916C EX0) and every other exceeds it by more than 9. The sentence stays commented out; only its content was corrected, so the paper's visible text does not change.

## 5. Where the numbers are

| Item | File |
|---|---|
| Per-episode, per-base ΔC-stat and verdict | `reference_continuum_cstat.csv` |
| Verdict flips | `reference_continuum_flips.csv` |
| f_BB per base, with shifts in σ | `reference_continuum_fbb.csv`, figure `reference_continuum_fbb.pdf` |
| Matched-base ratios | `matched_base_ratios.csv`, `matched_base_ratios_paired.csv`, figure `matched_base_ratios.pdf` |
| Threshold scan | `threshold_scan.csv`, `threshold_scan_episodes.csv` |
| Method and limitations | `reference_continuum.md` |

Not tested: a pipeline rerun under another base (the Γ, r_ph and r_0 shifts were computed for GRB231129C in a scratch run only, section 3), opacity limits under other bases, and a Monte Carlo calibration of the threshold beyond GRB080916C TR1.
