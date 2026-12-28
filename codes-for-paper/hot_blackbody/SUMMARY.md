# Summary of the hot blackbody fits

Written 2026-12-27 by Claude from the RMFIT files (fits by the user). Method, decisions and limits: `hot_blackbody.md`. The hot fits marked "hot replaces stored" are in the burst folders and in `results.json` since 2026-12-28; the paper still uses the cool ones.

"Stored" is the cool fit that was in the burst folder before the replacement (now in `cool_fits_backup/` where it was replaced). "(decides)" marks the blackbody model built on the selected continuum; only that one can be selected. All new fits use the same data files, responses, intervals and channels as the stored fits. The status is the SAFE/MARGINAL/UNSAFE rule of the paper applied here (40% and 50%), with the largest relative error in brackets; it is not the output of `safe_good_best.py`.

## GRB231129C

| Episode | Model | Stored C-stat | Hot C-stat | Hot − stored | Stored $kT$ (keV) | Hot $kT$ (keV) | Hot $\alpha$ | Hot $\beta$ | Hot status | Outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| T90 | SBPL+BB **(decides)** | 837.19 | 777.48 | -59.70 | $29.9\pm0.7$ | $79.8\pm2.8$ | $-0.313\pm0.017$ | $-2.89\pm0.04$ | SAFE (19%) | **hot replaces stored** |
| T90 | BAND+BB | 818.24 | 769.32 | -48.92 | $30.5\pm0.9$ | $76.6\pm2.3$ | $+0.128\pm0.025$ | $-2.71\pm0.04$ | SAFE (20%) | ambiguous ($\alpha\geq0$) |
| T90 | CPL+BB | 823.72 | 841.85 | +18.14 | $31.1\pm0.7$ | $115.2\pm4.1$ | $+0.101\pm0.024$ | – | SAFE (24%) | stored stays (hot is worse) |
| EX0 | SBPL+BB **(decides)** | 666.15 | 653.28 | -12.87 | $31.2\pm0.9$ | $106.9\pm4.6$ | $-0.081\pm0.023$ | $-2.82\pm0.06$ | SAFE (28%) | **hot replaces stored** |
| EX0 | BAND+BB | 658.54 | 645.61 | -12.93 | $32.3\pm0.8$ | $104.0\pm4.1$ | $+0.378\pm0.030$ | $-2.70\pm0.06$ | SAFE (18%) | ambiguous ($\alpha\geq0$) |
| EX0 | CPL+BB | 675.32 | 672.41 | -2.91 | $33.5\pm0.6$ | $136.6\pm3.9$ | $+0.350\pm0.028$ | – | SAFE (14%) | ambiguous ($\alpha\geq0$) |
| TR1 | SBPL+BB **(decides)** | 688.35 | 679.43 | -8.92 | $31.0\pm0.9$ | $92.1\pm3.9$ | $-0.088\pm0.023$ | $-3.06\pm0.09$ | SAFE (26%) | **hot replaces stored** |
| TR1 | BAND+BB | 679.30 | 668.25 | -11.05 | $31.8\pm0.8$ | $88.8\pm3.6$ | $+0.408\pm0.033$ | $-2.87\pm0.08$ | SAFE (19%) | ambiguous ($\alpha\geq0$) |
| TR1 | CPL+BB | 683.34 | 681.37 | -1.97 | $32.4\pm0.7$ | $116.7\pm3.8$ | $+0.386\pm0.031$ | – | SAFE (17%) | ambiguous ($\alpha\geq0$) |
| TR2 | SBPL+BB **(decides)** | 647.29 | 625.34 | -21.95 | $8.6\pm1.0$ | $63.6\pm3.5$ | $-0.558\pm0.028$ | $-2.76\pm0.05$ | SAFE (34%) | **hot replaces stored** |
| TR2 | BAND+BB | 645.32 | 615.52 | -29.80 | $29.3\pm1.4$ | $61.6\pm2.6$ | $-0.166\pm0.044$ | $-2.58\pm0.05$ | SAFE (27%) | **hot replaces stored** |
| TR2 | CPL+BB | 647.00 | 659.43 | +12.43 | $28.4\pm1.2$ | $103.3\pm8.4$ | $-0.180\pm0.042$ | – | MARGINAL (46%) | stored stays (hot is worse) |
| EX1 | SBPL+BB **(decides)** | 644.51 | 644.51 | +0.00 | $53.1\pm2.3$ | $53.1\pm2.3$ | $-0.703\pm0.031$ | $-2.57\pm0.05$ | SAFE (26%) | same fit |
| EX1 | BAND+BB | 659.33 | 632.59 | -26.74 | $30.6\pm1.3$ | $55.4\pm2.1$ | $-0.352\pm0.045$ | $-2.48\pm0.05$ | SAFE (26%) | **hot replaces stored** |
| EX1 | CPL+BB | 678.88 | 690.87 | +11.99 | $28.6\pm1.3$ | $111.9\pm13.9$ | $-0.359\pm0.040$ | – | UNSAFE (69%) | stored stays (hot is worse) |

## GRB131014A

**T90:** the cool and hot fits in the three T90 rows are the refits of 2026-12-28 with NaI 11 at 0.960 to 4.160 s. The cool ones are in the burst folder and in `results.json` since then; the old fits started at 0.896 s (`REPLACEMENT_PLAN.md`).

| Episode | Model | Stored C-stat | Hot C-stat | Hot − stored | Stored $kT$ (keV) | Hot $kT$ (keV) | Hot $\alpha$ | Hot $\beta$ | Hot status | Outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| T90 | SBPL+BB | 745.04 | 715.27 | -29.77 | $33.2\pm0.7$ | $142.3\pm2.9$ | $-0.356\pm0.010$ | $-2.54\pm0.02$ | SAFE (9%) | **hot replaces stored** |
| T90 | BAND+BB **(decides)** | 719.07 | 730.41 | +11.34 | $35.1\pm0.8$ | $147.3\pm3.3$ | $-0.071\pm0.013$ | $-2.54\pm0.03$ | SAFE (19%) | stored stays (hot is worse) |
| T90 | CPL+BB | 914.25 | 916.56 | +2.31 | $37.4\pm0.6$ | $214.1\pm4.9$ | $-0.117\pm0.012$ | – | SAFE (11%) | stored stays (hot is worse) |
| EX0 | SBPL+BB | 619.88 | 606.51 | -13.37 | $39.9\pm1.2$ | $159.7\pm3.8$ | $-0.236\pm0.014$ | $-2.54\pm0.03$ | SAFE (11%) | **hot replaces stored** |
| EX0 | BAND+BB **(decides)** | 614.87 | 618.22 | +3.35 | $42.6\pm1.5$ | $172.5\pm5.4$ | $+0.033\pm0.017$ | $-2.58\pm0.04$ | UNSAFE (53%) | stored stays (hot is worse) |
| EX0 | CPL+BB | 731.76 | 733.00 | +1.23 | $45.8\pm1.1$ | $240.9\pm7.9$ | $+0.008\pm0.016$ | – | UNSAFE (203%) | stored stays (hot is worse) |
| TR1 | SBPL+BB | 592.02 | 580.37 | -11.65 | $41.0\pm1.3$ | $162.6\pm3.9$ | $-0.232\pm0.014$ | $-2.54\pm0.03$ | SAFE (12%) | **hot replaces stored** |
| TR1 | BAND+BB **(decides)** | 587.36 | 591.82 | +4.45 | $44.0\pm1.6$ | $176.3\pm5.6$ | $+0.033\pm0.017$ | $-2.58\pm0.04$ | UNSAFE (52%) | stored stays (hot is worse) |
| TR1 | CPL+BB | 748.79 | 741.71 | -7.08 | $48.4\pm1.2$ | $264.7\pm8.7$ | $-0.004\pm0.015$ | – | UNSAFE (370%) | not accepted (UNSAFE) |
| TR2 | SBPL+BB **(decides)** | 704.63 | 664.87 | -39.75 | $27.2\pm0.9$ | $104.5\pm4.6$ | $-0.403\pm0.015$ | $-2.71\pm0.05$ | SAFE (20%) | **hot replaces stored** |
| TR2 | BAND+BB | 678.46 | 653.16 | -25.30 | $29.7\pm0.9$ | $101.3\pm4.1$ | $-0.038\pm0.022$ | $-2.61\pm0.05$ | UNSAFE (59%) | not accepted (UNSAFE) |
| TR2 | CPL+BB | 714.01 | 709.31 | -4.71 | $30.8\pm0.6$ | $143.5\pm4.6$ | $-0.067\pm0.021$ | – | SAFE (31%) | **hot replaces stored** |
| EX1 | SBPL+BB | 715.82 | 719.21 | +3.39 | $9.7\pm0.5$ | $96.1\pm5.7$ | $-0.640\pm0.013$ | $-2.62\pm0.04$ | SAFE (28%) | stored stays (hot is worse) |
| EX1 | BAND+BB **(decides)** | 738.43 | 696.34 | -42.10 | $28.0\pm1.2$ | $91.7\pm4.7$ | $-0.329\pm0.021$ | $-2.52\pm0.04$ | SAFE (26%) | **hot replaces stored** |
| EX1 | CPL+BB | 777.15 | 752.19 | -24.96 | $29.1\pm0.8$ | $150.0\pm7.2$ | $-0.360\pm0.019$ | – | SAFE (23%) | **hot replaces stored** |

## GRB131014A, GBM data only

Fits of 2026-12-28 without the LAT, with the same files, intervals and channels as the stored fits in `GRB131014215GBM/` (checked). They show whether the hot solution depends on the LAT, and are needed for the comparison in section 6 of the paper.

| Episode | Model | Stored C-stat | Hot C-stat | Hot − stored | Stored $kT$ (keV) | Hot $kT$ (keV) | Hot $\alpha$ | Hot status | Outcome |
|---|---|---|---|---|---|---|---|---|---|
| T90 | SBPL+BB | 690.20 | 695.86 | +5.67 | $33.9\pm0.7$ | $143.9\pm3.0$ | $-0.358\pm0.010$ | SAFE (9%) | stored stays (hot is worse) |
| T90 | BAND+BB **(decides)** | 672.02 | 710.65 | +38.63 | $35.4\pm0.8$ | $150.5\pm3.7$ | $-0.076\pm0.013$ | SAFE (17%) | stored stays (hot is worse) |
| T90 | CPL+BB | 805.22 | 807.52 | +2.30 | $37.4\pm0.6$ | $214.1\pm4.9$ | $-0.117\pm0.012$ | SAFE (11%) | stored stays (hot is worse) |
| EX0 | SBPL+BB | 583.32 | 594.83 | +11.51 | $40.8\pm1.1$ | $161.1\pm4.0$ | $-0.238\pm0.014$ | SAFE (12%) | stored stays (hot is worse) |
| EX0 | BAND+BB **(decides)** | 583.59 | 604.33 | +20.73 | $43.0\pm1.4$ | $178.0\pm6.4$ | $+0.026\pm0.017$ | UNSAFE (66%) | stored stays (hot is worse) |
| EX0 | CPL+BB | 660.80 | 662.03 | +1.23 | $45.8\pm1.1$ | $240.9\pm7.8$ | $+0.008\pm0.016$ | UNSAFE (201%) | stored stays (hot is worse) |
| TR1 | SBPL+BB | 554.23 | 568.42 | +14.19 | $41.9\pm1.2$ | $164.2\pm4.1$ | $-0.234\pm0.014$ | SAFE (12%) | stored stays (hot is worse) |
| TR1 | BAND+BB **(decides)** | 555.45 | 577.64 | +22.19 | $44.5\pm1.5$ | $181.8\pm6.6$ | $+0.026\pm0.017$ | UNSAFE (64%) | stored stays (hot is worse) |
| TR1 | CPL+BB | 669.92 | 662.84 | -7.08 | $48.4\pm1.2$ | $264.7\pm8.7$ | $-0.004\pm0.015$ | UNSAFE (364%) | not accepted (UNSAFE) |
| TR2 | SBPL+BB **(decides)** | 674.16 | 645.76 | -28.40 | $28.1\pm0.8$ | $108.0\pm5.0$ | $-0.407\pm0.015$ | SAFE (19%) | **hot replaces stored** |
| TR2 | BAND+BB | 649.58 | 637.30 | -12.28 | $29.9\pm0.8$ | $104.0\pm4.7$ | $-0.040\pm0.022$ | UNSAFE (55%) | not accepted (UNSAFE) |
| TR2 | CPL+BB | 678.86 | 674.15 | -4.71 | $30.8\pm0.6$ | $143.5\pm4.6$ | $-0.067\pm0.021$ | SAFE (31%) | **hot replaces stored** |
| EX1 | SBPL+BB | 694.91 | 691.92 | -2.99 | $9.9\pm0.5$ | $103.5\pm6.6$ | $-0.646\pm0.013$ | SAFE (26%) | **hot replaces stored** |
| EX1 | BAND+BB **(decides)** | 701.58 | 674.73 | -26.85 | $28.3\pm1.0$ | $96.8\pm6.3$ | $-0.332\pm0.020$ | SAFE (29%) | **hot replaces stored** |
| EX1 | CPL+BB | 725.62 | 700.66 | -24.96 | $29.1\pm0.8$ | $150.0\pm7.2$ | $-0.360\pm0.019$ | SAFE (23%) | **hot replaces stored** |

- **In the models that decide, the same solution is preferred with and without the LAT:** hot in TR2 and EX1, cool in T90, EX0 and TR1.
- **Hot SBPL+BB is not better than the selected Band+BB without the LAT** in T90, EX0 and TR1: it is 23.8, 11.2 and 13.0 higher (3.8, 8.4 and 7.0 lower in the joint fits). That advantage therefore comes from the LAT.
- **$kT$ of the selected solutions, joint against GBM only:** TR2 $104.5\pm4.6$ and $108.0\pm5.0$ keV, EX1 $91.7\pm4.7$ and $96.8\pm6.3$ keV. They agree within the combined $1\sigma$ (0.5 and 0.7); in EX1 the difference is 1.1 times the joint error alone. T90, EX0 and TR1 agree within 0.3 combined $\sigma$.
- **Gain over the continuum, joint / GBM only:** T90 353.1 / 381.7, EX0 179.6 / 197.6, TR1 164.2 / 180.7, TR2 114.1 / 119.4, EX1 72.5 / 73.2 (TR2 and EX1 with the hot fits).

## Findings

1. **13 of the 30 stored fits are replaced** (2026-12-28), because the lowest accepted C-stat within a model is taken. Five of them are selected models: GRB231129C T90, EX0, TR1 and GRB131014A TR2, EX1. No selected model changed (confirmed with `working.py`).
2. **SBPL+BB gives one consistent picture in both bursts.** All ten hot SBPL+BB fits are SAFE and have $\alpha<0$, and the temperature falls with time:

   | Burst | EX0 | TR1 | TR2 | EX1 | T90 |
   |---|---|---|---|---|---|
   | GRB131014A, $kT$ (keV) | 159.7 | 162.6 | 104.5 | 96.1 | 142.3 |
   | GRB231129C, $kT$ (keV) | 106.9 | 92.1 | 63.6 | 53.1 | 79.8 |

   EX0 overlaps TR1, EX1 contains TR2, and T90 contains TR1 and TR2, so these are two independent times per burst. In GRB131014A EX1 a fit with $kT=9.7$ keV is 3.4 lower than the hot one. In GRB231129C TR2 and EX1 the gain over SBPL stays below 28.74.
3. **In GRB131014A T90, EX0 and TR1 the hot SBPL+BB fit is lower than the selected Band+BB fit**, by 3.8, 8.4 and 7.0 (715.27, 606.51 and 580.37 against 719.07, 614.87 and 587.36), with the same number of parameters. It is not selected because Band is the better continuum without a blackbody. The selected temperatures (35 to 44 keV) therefore depend on the order of the selection; the lower C-stat corresponds to 142 to 163 keV.
4. **The Band+BB and CPL+BB fits of GRB231129C are ambiguous when hot**: $\alpha$ is $+0.13$ to $+0.41$ in T90, EX0 and TR1.
5. **CPL+BB does not favour the hot solution in GRB231129C**: the hot fit is worse by 18 in T90 and by 12 in TR2 and EX1, and better by only 2 to 3 in EX0 and TR1.

## Files

Moved and renamed on 2026-12-27; contents unchanged (the RMFIT headers keep the original names). The other fits are listed in `hot_blackbody.md`; the T90 fits of GRB131014A are at the end.

| File | Original RMFIT name | Burst | Episode | Model | $kT$ (keV) |
|---|---|---|---|---|---|
| `GRB131014A_CPL_BB241_EX0.fit` | `glg_scat_all_bn131014215_v04.fit` | GRB131014A | EX0 | CPL+BB | 240.9 |
| `GRB131014A_SBPL_BB160_EX0.fit` | `glg_scat_all_bn131014215_v02.fit` | GRB131014A | EX0 | SBPL+BB | 159.7 |
| `GRB131014A_CPL_BB150_EX1.fit` | `glg_scat_all_bn131014215_v11.fit` | GRB131014A | EX1 | CPL+BB | 150.0 |
| `GRB131014A_SBPL_BB96_EX1.fit` | `glg_scat_all_bn131014215_v13.fit` | GRB131014A | EX1 | SBPL+BB | 96.1 |
| `GRB131014A_CPL_BB265_TR1.fit` | `glg_scat_all_bn131014215_v05.fit` | GRB131014A | TR1 | CPL+BB | 264.7 |
| `GRB131014A_SBPL_BB163_TR1.fit` | `glg_scat_all_bn131014215_v07.fit` | GRB131014A | TR1 | SBPL+BB | 162.6 |
| `GRB131014A_BAND_BB101_TR2.fit` | `glg_scat_all_bn131014215_v09.fit` | GRB131014A | TR2 | BAND+BB | 101.3 |
| `GRB131014A_CPL_BB144_TR2.fit` | `glg_scat_all_bn131014215_v10.fit` | GRB131014A | TR2 | CPL+BB | 143.5 |
| `GRB231129C_BAND_BB104_EX0.fit` | `glg_scat_all_bn231129799_v04.fit` | GRB231129C | EX0 | BAND+BB | 104.0 |
| `GRB231129C_CPL_BB137_EX0.fit` | `glg_scat_all_bn231129799_v05.fit` | GRB231129C | EX0 | CPL+BB | 136.6 |
| `GRB231129C_BAND_BB55_EX1.fit` | `glg_scat_all_bn231129799_v13.fit` | GRB231129C | EX1 | BAND+BB | 55.4 |
| `GRB231129C_CPL_BB112_EX1.fit` | `glg_scat_all_bn231129799_v12.fit` | GRB231129C | EX1 | CPL+BB | 111.9 |
| `GRB231129C_BAND_BB77_T90.fit` | `glg_scat_all_bn231129799_v01.fit` | GRB231129C | T90 | BAND+BB | 76.6 |
| `GRB231129C_CPL_BB115_T90.fit` | `glg_scat_all_bn231129799_v15.fit` | GRB231129C | T90 | CPL+BB | 115.2 |
| `GRB231129C_BAND_BB89_TR1.fit` | `glg_scat_all_bn231129799_v07.fit` | GRB231129C | TR1 | BAND+BB | 88.8 |
| `GRB231129C_CPL_BB117_TR1.fit` | `glg_scat_all_bn231129799_v06.fit` | GRB231129C | TR1 | CPL+BB | 116.7 |
| `GRB231129C_CPL_BB103_TR2.fit` | `glg_scat_all_bn231129799_v11.fit` | GRB231129C | TR2 | CPL+BB | 103.3 |

Repeats, with the same C-stat as the fit they repeat (within 0.01):

| File | Repeat of | Burst | Episode | Model |
|---|---|---|---|---|
| `repeats/glg_scat_all_bn131014215_v03.fit` | `GRB131014A_BAND_BB172_EX0.fit` | GRB131014A | EX0 | BAND+BB |
| `repeats/glg_scat_all_bn131014215_v12.fit` | `GRB131014A_BAND_BB92_EX1.fit` | GRB131014A | EX1 | BAND+BB |
| `repeats/glg_scat_all_bn131014215_v06.fit` | `GRB131014A_BAND_BB174_TR1.fit` | GRB131014A | TR1 | BAND+BB |
| `repeats/glg_scat_all_bn131014215_v08.fit` | `GRB131014A_SBPL_BB105_TR2.fit` | GRB131014A | TR2 | SBPL+BB |
| `repeats/glg_scat_all_bn231129799_v03.fit` | `GRB231129C_SBPL_BB110_EX0.fit` | GRB231129C | EX0 | SBPL+BB |
| `repeats/glg_scat_all_bn231129799_v14.fit` | `GRB231129C_SBPL120_BB80_EX1.fit` | GRB231129C | EX1 | SBPL+BB |
| `repeats/glg_scat_all_bn231129799_v00.fit` | `GRB231129C_SBPL_BB90keV.fit` | GRB231129C | T90 | SBPL+BB |
| `repeats/glg_scat_all_bn231129799_v02.fit` | `GRB231129C_SBPL_BB90keV.fit` | GRB231129C | T90 | SBPL+BB |
| `repeats/glg_scat_all_bn231129799_v08.fit` | `GRB231129C_SBPL_BB83_TR1.fit` | GRB231129C | TR1 | SBPL+BB |
| `repeats/glg_scat_all_bn231129799_v10.fit` | `GRB231129C_BAND_BB62_TR2.fit` | GRB231129C | TR2 | BAND+BB |
| `repeats/glg_scat_all_bn231129799_v09.fit` | `GRB231129C_SBPL_BB61_TR2.fit` | GRB231129C | TR2 | SBPL+BB |

T90 refits of GRB131014A (2026-12-28), moved here from the user's data folder. The three earlier hot T90 fits, with the wrong start of NaI 11, were deleted on 2026-12-28 at the user's request:

| File | Original RMFIT name |
|---|---|
| `GRB131014A_BAND_BB147_T90.fit` | `glg_scat_all_bn131014215_v00.fit` |
| `GRB131014A_CPL_BB214_T90.fit` | `glg_scat_all_bn131014215_v01.fit` |
| `GRB131014A_SBPL_BB142_T90.fit` | `glg_scat_all_bn131014215_v02.fit` |

GBM-only fits (2026-12-28). `gbm_only/repeats/glg_scat_all_bn131014215_v08.fit` repeats the TR1 SBPL+BB fit (v07):

| File | Original RMFIT name |
|---|---|
| `gbm_only/GRB131014A_SBPL_BB144_T90.fit` | `glg_scat_all_bn131014215_v01.fit` |
| `gbm_only/GRB131014A_BAND_BB150_T90.fit` | `glg_scat_all_bn131014215_v02.fit` |
| `gbm_only/GRB131014A_CPL_BB214_T90.fit` | `glg_scat_all_bn131014215_v03.fit` |
| `gbm_only/GRB131014A_SBPL_BB161_EX0.fit` | `glg_scat_all_bn131014215_v06.fit` |
| `gbm_only/GRB131014A_BAND_BB178_EX0.fit` | `glg_scat_all_bn131014215_v05.fit` |
| `gbm_only/GRB131014A_CPL_BB241_EX0.fit` | `glg_scat_all_bn131014215_v04.fit` |
| `gbm_only/GRB131014A_SBPL_BB164_TR1.fit` | `glg_scat_all_bn131014215_v07.fit` |
| `gbm_only/GRB131014A_BAND_BB182_TR1.fit` | `glg_scat_all_bn131014215_v09.fit` |
| `gbm_only/GRB131014A_CPL_BB265_TR1.fit` | `glg_scat_all_bn131014215_v10.fit` |
| `gbm_only/GRB131014A_SBPL_BB108_TR2.fit` | `glg_scat_all_bn131014215_v13.fit` |
| `gbm_only/GRB131014A_BAND_BB104_TR2.fit` | `glg_scat_all_bn131014215_v12.fit` |
| `gbm_only/GRB131014A_CPL_BB143_TR2.fit` | `glg_scat_all_bn131014215_v11.fit` |
| `gbm_only/GRB131014A_SBPL_BB104_EX1.fit` | `glg_scat_all_bn131014215_v14.fit` |
| `gbm_only/GRB131014A_BAND_BB97_EX1.fit` | `glg_scat_all_bn131014215_v15.fit` |
| `gbm_only/GRB131014A_CPL_BB150_EX1.fit` | `glg_scat_all_bn131014215_v16.fit` |
