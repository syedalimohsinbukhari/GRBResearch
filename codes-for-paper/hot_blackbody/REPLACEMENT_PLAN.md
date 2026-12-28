# Plan: replacing the cool fits with the hot ones

Written 2026-12-27 by Claude at the user's request. **State on 2026-12-28:** all RMFIT fits are done and the wrong T90 fits of GRB131014A are replaced. The user decided on 2026-12-28 to adopt the hot fits and to keep the two-stage selection. **The 18 cool fits were replaced on 2026-12-28** (steps 1 to 5; backups in `cool_fits_backup/`). In `results.json` exactly these 18 entries changed, no selected model did, and GRB231129C TR2 SBPL+BB went from UNSAFE to SAFE, as expected. The index rule (step 6) is coded. The pipeline (step 8) is still to do. Numbers and rules: `hot_blackbody.md`.

## Principle

- The burst folders keep one fit per model, under the present file names. `working.py` reads fixed names (`SBPL_BB.fit`, ...) from them, so no code has to change for the replacement.
- The cool fits are copied to `codes-for-paper/hot_blackbody/cool_fits_backup/`, which no script reads. All of them are also tracked in git.
- The hot fits are copied, not moved, so this folder stays complete.

## Files to replace (13)

A stored fit is replaced when the hot fit of the same model has a lower C-stat, is SAFE and has $\alpha<0$. The checksums are the first 12 characters of the SHA-256.

| # | Episode | File to replace | Hot fit (this folder) | Backup name | C-stat | $kT$ (keV) | Selected model | Checksum, cool | Checksum, hot |
|---|---|---|---|---|---|---|---|---|---|
| 1 | GRB231129C T90 | `GRB231129779/Ep0__0.384_7.296/SBPL_BB.fit` | `GRB231129C_SBPL_BB90keV.fit` | `GRB231129C_T90_SBPL_BB_cool.fit` | 837.19 → 777.49 | 29.9 → 79.8 | yes | `53d005511ec8` | `2f4aeb56dddb` |
| 2 | GRB231129C EX0 | `GRB231129779/Ep1A__m0.192_3.136/SBPL_BB.fit` | `GRB231129C_SBPL_BB110_EX0.fit` | `GRB231129C_EX0_SBPL_BB_cool.fit` | 666.15 → 653.28 | 31.2 → 106.9 | yes | `c5d354fc10fb` | `54ff4d523cfe` |
| 3 | GRB231129C TR1 | `GRB231129779/Ep1__0.384_3.136/SBPL_BB.fit` | `GRB231129C_SBPL_BB83_TR1.fit` | `GRB231129C_TR1_SBPL_BB_cool.fit` | 688.35 → 679.43 | 31.0 → 92.1 | yes | `8fab25bae7cc` | `9ae0557ca6ed` |
| 4 | GRB131014A TR2 | `GRB131014215/Ep2__2.432_4.160/SBPL_BB.fit` | `GRB131014A_SBPL_BB105_TR2.fit` | `GRB131014A_TR2_SBPL_BB_cool.fit` | 704.63 → 664.87 | 27.2 → 104.5 | yes | `5406815f7e76` | `d35c0f6dbb85` |
| 5 | GRB131014A EX1 | `GRB131014215/Ep2A__2.432_6.976/BAND_BB.fit` | `GRB131014A_BAND_BB92_EX1.fit` | `GRB131014A_EX1_BAND_BB_cool.fit` | 738.43 → 696.34 | 28.0 → 91.7 | yes | `a9c8c7de4921` | `fae8ae3f9a25` |
| 6 | GRB231129C TR2 | `GRB231129779/Ep2__3.136_7.296/SBPL_BB.fit` | `GRB231129C_SBPL_BB61_TR2.fit` | `GRB231129C_TR2_SBPL_BB_cool.fit` | 647.29 → 625.34 | 8.6 → 63.6 | no | `d0e7e9c1ec03` | `2171757148e2` |
| 7 | GRB231129C TR2 | `GRB231129779/Ep2__3.136_7.296/BAND_BB.fit` | `GRB231129C_BAND_BB62_TR2.fit` | `GRB231129C_TR2_BAND_BB_cool.fit` | 645.32 → 615.52 | 29.3 → 61.6 | no | `fa2b611e3893` | `0cb5a3fd5812` |
| 8 | GRB231129C EX1 | `GRB231129779/Ep2A__3.136_10.048/BAND_BB.fit` | `GRB231129C_BAND_BB55_EX1.fit` | `GRB231129C_EX1_BAND_BB_cool.fit` | 659.33 → 632.59 | 30.6 → 55.4 | no | `db96786f214d` | `cb2188a343ab` |
| 9 | GRB131014A T90 | `GRB131014215/Ep0__0.960_4.160/SBPL_BB.fit` | `GRB131014A_SBPL_BB142_T90.fit` | `GRB131014A_T90_SBPL_BB_cool.fit` | 745.04 → 715.27 | 33.2 → 142.3 | no | `90a4031f7b3d` | `5d2685061976` |
| 10 | GRB131014A EX0 | `GRB131014215/Ep1A__m0.192_2.432/SBPL_BB.fit` | `GRB131014A_SBPL_BB160_EX0.fit` | `GRB131014A_EX0_SBPL_BB_cool.fit` | 619.88 → 606.51 | 39.9 → 159.7 | no | `5f42159059d7` | `14be31f084eb` |
| 11 | GRB131014A TR1 | `GRB131014215/Ep1__0.960_2.432/SBPL_BB.fit` | `GRB131014A_SBPL_BB163_TR1.fit` | `GRB131014A_TR1_SBPL_BB_cool.fit` | 592.02 → 580.37 | 41.0 → 162.6 | no | `8ab99fe001ab` | `b65b61dcecbf` |
| 12 | GRB131014A TR2 | `GRB131014215/Ep2__2.432_4.160/CPL_BB.fit` | `GRB131014A_CPL_BB144_TR2.fit` | `GRB131014A_TR2_CPL_BB_cool.fit` | 714.01 → 709.31 | 30.8 → 143.5 | no | `8d676998b67a` | `d8c94ddf6494` |
| 13 | GRB131014A EX1 | `GRB131014215/Ep2A__2.432_6.976/CPL_BB.fit` | `GRB131014A_CPL_BB150_EX1.fit` | `GRB131014A_EX1_CPL_BB_cool.fit` | 777.15 → 752.19 | 29.1 → 150.0 | no | `c4e03657888b` | `569db8effb8c` |

**Not replaced (17):** 9 with a worse hot fit, 5 with $\alpha\geq0$ (GRB231129C Band+BB in T90, EX0, TR1; CPL+BB in EX0, TR1), 2 UNSAFE (GRB131014A CPL+BB in TR1, Band+BB in TR2), and GRB231129C EX1 SBPL+BB, which is the same fit.

## Required before any replacement

### A. Refit the joint T90 of GRB131014A

**Wrong time selection in the joint T90 fits of GRB131014A (found 2026-12-27).** NaI 11 starts at 0.896 s in all 11 stored fits and in the 3 hot ones; the other detectors start at 0.960 s. NaI 11 therefore has one 64 ms bin (295 counts, 0.5%) too many. All other episodes of the four bursts, and the GBM-only T90, are consistent.

Approximate C-stat with the correct selection (GBM channels from the GBM-only fits, LAT channels from the joint fits):

| Model | Stored | Corrected, cool ($kT$) | Corrected, hot ($kT$) |
|---|---|---|---|
| Band | 1124.3 | ≈1049 | – |
| SBPL | 1254.3 | ≈1164 | – |
| CPL | 2009.2 | ≈1960 | – |
| SBPL+BB | 790.4 | ≈742 (33 keV) | **≈705** (144 keV) |
| Band+BB (decides) | 764.5 | ≈716 (35 keV) | ≈715 (147 keV) |
| CPL+BB | 959.1 | **≈911** (37 keV) | ≈942 (197 keV) |

- The continuum stays Band. **For Band+BB the two solutions are tied**, so RMFIT has to decide which one is selected; with the wrong selection the cool one led by 12.8. The hot one has $\alpha\approx-0.08$.
- The parameters barely move; mainly the C-stat does.

**Check of all fits (2026-12-27).** In every `.fit` file of the four bursts and of the two GBM-only sets, the time selection of each detector, the interval in the LAT file name and the folder name were compared, and the set-up of the models within each folder. The joint T90 of GRB131014A is the only mismatch. (RMFIT prints 100.03 for the start of GRB140206B TR6; the stored value is 100.032.) No 2SBPL fit exists for this T90, so section 4.3 is not affected.

Starting values (the stored fits; hot values from the hot fits). Pivot 100 keV, SBPL break scale 0.3, blackbody and power-law amplitudes as RMFIT gives them.

| Run | Model | Continuum: amplitude, $\alpha$, $E_\mathrm{peak}$ or break, $\beta$ | BB: amplitude, $kT$ | PL: amplitude, index |
|---|---|---|---|---|
| **1** | Band | 1.246, -0.242, 324, -2.60 | – | – |
| **2** | SBPL | 0.742, -0.442, 198, -2.52 | – | – |
| **3** | CPL | 1.062, -0.362, 384 | – | – |
| **4** | Band+BB, cool | 0.764, -0.415, 444, -2.90 | 3.71e-4, 34.9 | – |
| **5** | Band+BB, hot | 1.668, -0.069, 225, -2.53 | 3.88e-6, 147 | – |
| 6 | SBPL+BB, cool | 0.467, -0.623, 370, -2.99 | 5.73e-4, 33.2 | – |
| 7 | SBPL+BB, hot | 0.721, -0.355, 146, -2.54 | 4.28e-6, 142 | – |
| 8 | CPL+BB, cool | 0.661, -0.495, 505 | 3.72e-4, 37.3 | – |
| 9 | CPL+BB, hot | 1.534, -0.118, 249 | 1.22e-6, 213 | – |
| 10 | Band+PL+BB | 0.746, -0.427, 453, -3.03 | 3.74e-4, 35.2 | 2.37e-5, -1.10 |
| 11 | SBPL+PL+BB | 0.452, -0.643, 400, -3.13 | 5.67e-4, 33.9 | 4.61e-5, -1.17 |
| 12 | CPL+PL+BB | 1.555, -0.100, 246 | 1.32e-6, 210 | 2.06e-3, -1.59 |
| 13 | PL | – | – | 0.432, -1.47 |
| 14 | PL+BB | – | 1.87e-4, 67.3 | 0.131, -1.60 |

Runs 1 to 5 decide the selection. The others are needed so that all T90 entries of `results.json` use the same data.

- [x] **Refitted by the user, 2026-12-27/28 (14 files, checked: all GBM detectors 0.960 to 4.160 s, same files and channels).** The 11 models of the burst folder are in `GRB131014215/Ep0__0.960_4.160/` since 2026-12-28; the 3 hot ones are only in this folder.

  | Model | Old C-stat | New C-stat | New $kT$ (keV) | New hot C-stat | Hot $kT$ (keV) |
  |---|---|---|---|---|---|
  | Band | 1124.28 | 1072.18 | – | – | – |
  | SBPL | 1254.32 | 1198.30 | – | – | – |
  | CPL | 2009.17 | 1965.86 | – | – | – |
  | Band+BB (decides) | 764.54 | **719.07** | $35.1\pm0.8$ | 730.41 | $147.3\pm3.3$ |
  | SBPL+BB | 790.39 | 745.04 | $33.2\pm0.7$ | **715.27** | $142.3\pm2.9$ |
  | CPL+BB | 959.11 | **914.25** | $37.4\pm0.6$ | 916.56 | $214.1\pm4.9$ |
  | Band+PL+BB | 727.89 | 682.54, PL amplitude unconstrained | $35.4\pm0.8$ | – | – |
  | SBPL+PL+BB | 745.71 | 700.67, PL amplitude unconstrained | $33.9\pm0.7$ | – | – |
  | CPL+PL+BB | 859.68 | 809.46, PL amplitude unconstrained | $37.3\pm0.7$ | – | – |
  | PL, PL+BB | 89143.94, 12743.90 | 89248.13, 12669.73 | –, $67.3\pm0.2$ | – | – |

  The continuum stays Band, and **cool Band+BB stays selected, by 11.3** (the approximation above gave a tie). Hot SBPL+BB is 3.8 lower than the selected fit.
- [x] Band+PL+BB and SBPL+PL+BB refitted from the values in rows 10 and 11: positive amplitudes, C-stat 24.4 and 14.3 lower than the first attempts, which had a negative one. Both stay UNSAFE.
- [x] Hot T90 fits moved into this folder (removed from the data folder); the 3 old ones, with the wrong start, were deleted on 2026-12-28 at the user's request.
- [x] The 11 T90 files of `GRB131014215/Ep0__0.960_4.160/` replaced with the refits, 2026-12-28; the old ones are in `t90_wrong_start_backup/`. SBPL+BB is the cool refit for now, so row 9 of the table above still applies.
- [x] **`results.json` regenerated, 2026-12-28.** Baseline: `working.py` on a temporary copy of `aa1dfd7` gave the same values and selections as the stored file, all 31 episodes. On the present files only the 11 models of GRB131014A T90 change; no status and no selected model does. The previous random order of the models was restored for this step, to keep the git difference readable. `working.py` now writes the models in a fixed order, whatever their status (user, 2026-12-28): PL, PL+BB, SBPL, SBPL+BB, SBPL+PL+BB, Band, Band+BB, Band+PL+BB, CPL, CPL+BB, CPL+PL+BB. This also completes step 2 below.
- [ ] Rerun the pipeline (once, after the hot fits are in) and list the affected T90 numbers of the paper.

### B. GBM-only fits of GRB131014A

The paper (section 6, two figures) says that $kT$ of the joint and the GBM-only fits agrees within $1\sigma$ in all five episodes. Replacing only the joint fits breaks this in TR2 and EX1.

- [x] RMFIT, GBM only: all 15 combinations fitted by the user and checked, 2026-12-28 (`SUMMARY.md`, files in `gbm_only/`).
- [x] Backed up and replaced these five files together with the 13 joint ones, 2026-12-28 (same rule: lower C-stat, SAFE, $\alpha<0$):

| # | Episode | File to replace | Hot fit (this folder) | Backup name | C-stat | $kT$ (keV) | Selected model | Checksum, cool | Checksum, hot |
|---|---|---|---|---|---|---|---|---|---|
| G1 | TR2 | `GRB131014215GBM/Ep2__2.432_4.160/SBPL_BB.fit` | `gbm_only/GRB131014A_SBPL_BB108_TR2.fit` | `GRB131014A_GBMONLY_TR2_SBPL_BB_cool.fit` | 674.16 → 645.76 | 28.1 → 108.0 | yes | `e0f46eef60a9` | `0af8eab23913` |
| G2 | EX1 | `GRB131014215GBM/Ep2A__2.432_6.976/BAND_BB.fit` | `gbm_only/GRB131014A_BAND_BB97_EX1.fit` | `GRB131014A_GBMONLY_EX1_BAND_BB_cool.fit` | 701.58 → 674.73 | 28.3 → 96.8 | yes | `54a6fb20f910` | `7a3705f2839d` |
| G3 | TR2 | `GRB131014215GBM/Ep2__2.432_4.160/CPL_BB.fit` | `gbm_only/GRB131014A_CPL_BB143_TR2.fit` | `GRB131014A_GBMONLY_TR2_CPL_BB_cool.fit` | 678.86 → 674.15 | 30.8 → 143.5 | no | `3fb5de9e09d1` | `2c2f2e6025ab` |
| G4 | EX1 | `GRB131014215GBM/Ep2A__2.432_6.976/SBPL_BB.fit` | `gbm_only/GRB131014A_SBPL_BB104_EX1.fit` | `GRB131014A_GBMONLY_EX1_SBPL_BB_cool.fit` | 694.91 → 691.92 | 9.9 → 103.5 | no | `a1d1c2bb2129` | `e4a827605d87` |
| G5 | EX1 | `GRB131014215GBM/Ep2A__2.432_6.976/CPL_BB.fit` | `gbm_only/GRB131014A_CPL_BB150_EX1.fit` | `GRB131014A_GBMONLY_EX1_CPL_BB_cool.fit` | 725.62 → 700.66 | 29.1 → 150.0 | no | `5f16c8993e55` | `6cfd7b2d5690` |

In the steps below, "13" then means these 18 files; in step 5 the five GBM-only entries change as well. `GRB131014215GBM40keV/` was not checked for hot solutions; it feeds only the internal three-way comparison (`gbm_only_refit_3way.py`).

## Steps

1. **Safe point.** Commit the present state, with the user's agreement.
2. **Test the generator (done 2026-12-28).** `working.py` reproduces the stored values. The script overwrites `results.json` and writes a `cstat_run_*.log` in the root.
3. **Back up.** Copy the 13 cool fits to `cool_fits_backup/` under the names above, with a `README.md` (original path, C-stat, $kT$, checksum). Compare the checksums with the table.
4. **Replace.** Copy the 13 hot fits over the files in the burst folders. Compare the checksums again.
5. **Regenerate** `results.json` and compare it with the old one. Expected:
   - only the 13 entries change;
   - the same model is BEST in all episodes; the five marked "yes" are BEST with the hot values;
   - GRB231129C TR2 SBPL+BB goes from UNSAFE to SAFE and is still not selected (gain 27.14, threshold 28.74).

   Any other change stops the work.
6. **Index rule (done 2026-12-28).** A +BB or +PL+BB fit with $\alpha\geq0$ is never BEST (`has_ambiguous_blackbody` in `safe_good_best.py`, described in `CRITERIA.md`). `results.json` did not change; a test copy with $\alpha$ set to 0.33 fell back to the continuum, as intended.
7. **Stop for the user's check.** Then commit steps 3 to 6 if the user asks.
8. **Rerun the pipeline (run and compared 2026-12-28, `2888f27`; the copy into the paper is not done)** with `codes-for-paper/runner_all.py`, compare the CSVs, and update the generated tables and figures with `sync_paper_assets.py`.
9. **List the affected passages (done 2026-12-28, `PAPER_CHANGES.md`)** of the paper before editing any.

**To undo steps 4 and 5:** copy the 13 backups to their original paths and regenerate, or restore the files from git.

## Points to watch

- **Do not rerun the approximate scripts without a change (step 4 is done).** `LAT_analysis/hot_blackbody_search.py` and `hot_starting_points.py` take "stored" from the burst folders and `results.json`, so they would then compare hot with hot, and `hot_starting_points.py` would overwrite `APPROX.md`. The numbers in `LAT_analysis/fit_file_counts.md` also belong to the cool fits.
- **Mixed tables.** Five Band+BB and CPL+BB fits of GRB231129C and two of GRB131014A keep the cool solution because the hot one is not accepted, so a table of all models mixes both. It needs a note.
- **Scripts that read a non-selected blackbody model** also change, among them `two_sbpl/` (stored Band+BB and SBPL+BB fits) and the Band+BB comparison for GRB231129C in the runner registry.
- **+PL+BB fits:** checked for a hot solution on 2026-12-28, approximately (`APPROX_PLBB.md`). None can change a selected model; all are UNSAFE on the selected continuum.
- **`hot_starting_points.py` before `results.json` is regenerated:** it reads parameters from `results.json` and counts from the `.fit` files, so for GRB131014A T90 it would mix old and new fits. Regenerate first. (`hot_pl_bb_check.py` reads both from the `.fit` files.)

## Decisions (user, 2026-12-28: yes to both)

- [x] Adopt the 13 hot fits (user and co-author).
- [x] Keep the two-stage selection for GRB131014A T90, EX0 and TR1, where hot SBPL+BB is lower than the selected Band+BB, and state this in the paper.
