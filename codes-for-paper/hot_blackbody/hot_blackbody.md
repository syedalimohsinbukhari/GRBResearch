# Hot blackbody solutions of GRB231129C and GRB131014A

Written 2026-12-27 by Claude at the user's request. The RMFIT fits were made by the user on the same day. **The accepted hot fits are in the burst folders and in `results.json` since 2026-12-28; the paper still uses the cool ones.**

All 30 combinations (two bursts, five episodes, SBPL+BB, Band+BB and CPL+BB) are fitted. This note holds the method, the full numbers and the decisions; `SUMMARY.md` the outcome per fit and the file origins; `APPROX.md` the values for starting RMFIT; `APPROX_PLBB.md` the check of hot +PL+BB models; `repeats/` 11 fits that repeat others here.

## What was done

The BASE+BB fits have two separate C-stat minima in these two bursts: a cool one ($kT\approx27$ to 44 keV, the fits stored in the burst folders) and a hot one ($kT\approx50$ to 180 keV with SBPL+BB and Band+BB, up to 265 keV with CPL+BB), in which the blackbody lies above the continuum peak. The hot one was looked for because Chen et al. (2024, ApJ 972, 132) report $kT\approx90$ keV for GRB231129C.

1. `LAT_analysis/hot_blackbody_search.py` looked for the hot minimum with approximate responses (`LAT_analysis/fit_file_counts.md`) in every episode with a selected blackbody. `LAT_analysis/hot_starting_points.py` extended it to all 30 combinations and gives the starting values (`APPROX.md`).
2. The user refitted in RMFIT 4.3.2 from those values, with some changes for the first GRB231129C TR2 fit. Pivot 100 keV, SBPL break scale fixed at 0.3, C-stat. Data files, response files, fit intervals and channels are the same as in the stored fits (checked for all files); only the T90 refits of GRB131014A differ, in the start of NaI 11 (see "Validation and limits").

## C-stat and temperature

"Stored" is the cool fit of the same model that was in the burst folder before the replacement; for GRB131014A T90, "BASE" and "Stored" are the refits of 2026-12-28. "BASE" is the same continuum without the blackbody, and "Gain over BASE" is its C-stat minus the hot one; the threshold is 28.74. "(decides)" marks the blackbody model built on the selected continuum; only that one can be selected. "Accepted" is the solution to use within that model.

| Episode | Model | BASE | Stored | Hot | Hot − stored | Gain over BASE | Stored $kT$ (keV) | Hot $kT$ (keV) | Stored $f_\mathrm{BB}$ | Hot $f_\mathrm{BB}$ | Accepted |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GRB231129C T90 | SBPL+BB **(decides)** | 895.36 | 837.19 | 777.49 | -59.70 | 117.87 | $29.9\pm0.7$ | $79.8\pm2.8$ | 0.228 | 0.198 | **hot** |
| GRB231129C T90 | BAND+BB | 905.96 | 818.24 | 769.32 | -48.92 | 136.65 | $30.5\pm0.9$ | $76.6\pm2.3$ | 0.143 | 0.246 | stored (hot: $\alpha\geq0$) |
| GRB231129C T90 | CPL+BB | 1208.21 | 823.72 | 841.85 | +18.14 | 366.35 | $31.1\pm0.7$ | $115.2\pm4.1$ | 0.179 | 0.330 | stored |
| GRB231129C EX0 | SBPL+BB **(decides)** | 773.02 | 666.15 | 653.28 | -12.87 | 119.74 | $31.2\pm0.9$ | $106.9\pm4.6$ | 0.206 | 0.208 | **hot** |
| GRB231129C EX0 | BAND+BB | 799.09 | 658.54 | 645.61 | -12.93 | 153.48 | $32.3\pm0.8$ | $104.0\pm4.1$ | 0.176 | 0.244 | stored (hot: $\alpha\geq0$) |
| GRB231129C EX0 | CPL+BB | 1334.38 | 675.32 | 672.41 | -2.91 | 661.97 | $33.5\pm0.6$ | $136.6\pm3.9$ | 0.215 | 0.416 | stored (hot: $\alpha\geq0$) |
| GRB231129C TR1 | SBPL+BB **(decides)** | 798.53 | 688.35 | 679.43 | -8.92 | 119.10 | $31.0\pm0.9$ | $92.1\pm3.9$ | 0.247 | 0.243 | **hot** |
| GRB231129C TR1 | BAND+BB | 802.02 | 679.30 | 668.25 | -11.05 | 133.77 | $31.8\pm0.8$ | $88.8\pm3.6$ | 0.196 | 0.273 | stored (hot: $\alpha\geq0$) |
| GRB231129C TR1 | CPL+BB | 1120.08 | 683.34 | 681.37 | -1.97 | 438.71 | $32.4\pm0.7$ | $116.7\pm3.8$ | 0.216 | 0.387 | stored (hot: $\alpha\geq0$) |
| GRB231129C TR2 | SBPL+BB **(decides)** | 652.48 | 647.29 | 625.34 | -21.95 | 27.14 | $8.6\pm1.0$ | $63.6\pm3.5$ | 0.018 | 0.169 | **hot**; no detection |
| GRB231129C TR2 | BAND+BB | 660.51 | 645.32 | 615.52 | -29.80 | 44.99 | $29.3\pm1.4$ | $61.6\pm2.6$ | 0.127 | 0.227 | **hot** |
| GRB231129C TR2 | CPL+BB | 718.98 | 647.00 | 659.43 | +12.43 | 59.55 | $28.4\pm1.2$ | $103.3\pm8.4$ | 0.148 | 0.276 | stored |
| GRB231129C EX1 | SBPL+BB **(decides)** | 665.67 | 644.51 | 644.51 | +0.00 | 21.16 | $53.1\pm2.3$ | $53.1\pm2.3$ | 0.173 | 0.173 | same fit; no detection |
| GRB231129C EX1 | BAND+BB | 670.66 | 659.33 | 632.59 | -26.74 | 38.08 | $30.6\pm1.3$ | $55.4\pm2.1$ | 0.121 | 0.213 | **hot** |
| GRB231129C EX1 | CPL+BB | 724.08 | 678.88 | 690.87 | +11.99 | 33.21 | $28.6\pm1.3$ | $111.9\pm13.9$ | 0.136 | 0.207 | stored |
| GRB131014A T90 | SBPL+BB | 1198.30 | 745.04 | 715.27 | -29.77 | 483.03 | $33.2\pm0.7$ | $142.3\pm2.9$ | 0.099 | 0.250 | **hot** |
| GRB131014A T90 | BAND+BB **(decides)** | 1072.18 | 719.07 | 730.41 | +11.34 | 341.77 | $35.1\pm0.8$ | $147.3\pm3.3$ | 0.079 | 0.258 | stored |
| GRB131014A T90 | CPL+BB | 1965.86 | 914.25 | 916.56 | +2.31 | 1049.29 | $37.4\pm0.6$ | $214.1\pm4.9$ | 0.115 | 0.394 | stored |
| GRB131014A EX0 | SBPL+BB | 900.82 | 619.88 | 606.51 | -13.37 | 294.32 | $39.9\pm1.2$ | $159.7\pm3.8$ | 0.093 | 0.293 | **hot** |
| GRB131014A EX0 | BAND+BB **(decides)** | 794.49 | 614.87 | 618.22 | +3.35 | 176.27 | $42.6\pm1.5$ | $172.5\pm5.4$ | 0.072 | 0.276 | stored |
| GRB131014A EX0 | CPL+BB | 1200.22 | 731.76 | 733.00 | +1.23 | 467.22 | $45.8\pm1.1$ | $240.9\pm7.9$ | 0.108 | 0.407 | stored |
| GRB131014A TR1 | SBPL+BB | 860.20 | 592.02 | 580.37 | -11.65 | 279.83 | $41.0\pm1.3$ | $162.6\pm3.9$ | 0.092 | 0.287 | **hot** |
| GRB131014A TR1 | BAND+BB **(decides)** | 751.59 | 587.36 | 591.82 | +4.45 | 159.77 | $44.0\pm1.6$ | $176.3\pm5.6$ | 0.072 | 0.266 | stored |
| GRB131014A TR1 | CPL+BB | 1227.61 | 748.79 | 741.71 | -7.08 | 485.90 | $48.4\pm1.2$ | $264.7\pm8.7$ | 0.116 | 0.374 | stored (hot: UNSAFE) |
| GRB131014A TR2 | SBPL+BB **(decides)** | 778.97 | 704.63 | 664.87 | -39.75 | 114.10 | $27.2\pm0.9$ | $104.5\pm4.6$ | 0.127 | 0.184 | **hot** |
| GRB131014A TR2 | BAND+BB | 786.98 | 678.46 | 653.16 | -25.30 | 133.82 | $29.7\pm0.9$ | $101.3\pm4.1$ | 0.117 | 0.214 | stored (hot: UNSAFE) |
| GRB131014A TR2 | CPL+BB | 1198.94 | 714.01 | 709.31 | -4.71 | 489.63 | $30.8\pm0.6$ | $143.5\pm4.6$ | 0.156 | 0.371 | **hot** |
| GRB131014A EX1 | SBPL+BB | 778.01 | 715.82 | 719.21 | +3.39 | 58.80 | $9.7\pm0.5$ | $96.1\pm5.7$ | 0.025 | 0.142 | stored |
| GRB131014A EX1 | BAND+BB **(decides)** | 768.78 | 738.43 | 696.34 | -42.10 | 72.45 | $28.0\pm1.2$ | $91.7\pm4.7$ | 0.073 | 0.175 | **hot** |
| GRB131014A EX1 | CPL+BB | 1009.77 | 777.15 | 752.19 | -24.96 | 257.58 | $29.1\pm0.8$ | $150.0\pm7.2$ | 0.115 | 0.310 | **hot** |

- The GRB231129C EX1 SBPL+BB fit is the stored one again: the stored minimum was already at 53 keV.
- Two stored SBPL+BB fits are a third kind of solution, with $kT$ below 10 keV: GRB231129C TR2 (8.6 keV, UNSAFE) and GRB131014A EX1 (9.7 keV).
- $f_\mathrm{BB}$ is the ratio of energy fluxes in 1 keV to 10 MeV (observer frame), from the best-fit values only. It has no uncertainty here and must not be quoted; the paper's values come from the Monte Carlo in `bb_fraction/`.

## Parameters of the new fits

Errors are RMFIT's symmetric errors. The BB amplitude is in units of $10^{-6}$. The peak column is $E_\mathrm{peak}$ for Band and CPL and the break energy for SBPL. The status applies the 40% and 50% limits of the paper; it is not the output of `safe_good_best.py`.

| Episode | Model | Amplitude | $\alpha$ | $E_\mathrm{peak}$ or break (keV) | $\beta$ | BB amplitude | $kT$ (keV) | dof | Largest relative error | File |
|---|---|---|---|---|---|---|---|---|---|---|
| GRB231129C T90 | SBPL+BB | $0.2107\pm0.0038$ | $-0.313\pm0.017$ | $119.0\pm3.3$ | $-2.894\pm0.041$ | 5.69 ± 1.08 | $79.8\pm2.8$ | 463 | 19% (SAFE) | `GRB231129C_SBPL_BB90keV.fit` |
| GRB231129C T90 | BAND+BB | $0.8515\pm0.0357$ | $0.128\pm0.025$ | $146.0\pm3.9$ | $-2.708\pm0.040$ | 8.38 ± 1.42 | $76.6\pm2.3$ | 463 | 20% (SAFE) | `GRB231129C_BAND_BB77_T90.fit` |
| GRB231129C T90 | CPL+BB | $0.8071\pm0.0315$ | $0.101\pm0.024$ | $158.6\pm3.8$ | – | 2.02 ± 0.39 | $115.2\pm4.1$ | 464 | 24% (SAFE) | `GRB231129C_CPL_BB115_T90.fit` |
| GRB231129C EX0 | SBPL+BB | $0.3049\pm0.0036$ | $-0.081\pm0.023$ | $123.4\pm3.5$ | $-2.823\pm0.060$ | 3.00 ± 0.56 | $106.9\pm4.6$ | 457 | 28% (SAFE) | `GRB231129C_SBPL_BB110_EX0.fit` |
| GRB231129C EX0 | BAND+BB | $1.2452\pm0.0560$ | $0.378\pm0.030$ | $164.7\pm3.7$ | $-2.702\pm0.059$ | 3.95 ± 0.70 | $104.0\pm4.1$ | 457 | 18% (SAFE) | `GRB231129C_BAND_BB104_EX0.fit` |
| GRB231129C EX0 | CPL+BB | $1.1940\pm0.0490$ | $0.350\pm0.028$ | $169.2\pm3.4$ | – | 2.09 ± 0.29 | $136.6\pm3.9$ | 458 | 14% (SAFE) | `GRB231129C_CPL_BB137_EX0.fit` |
| GRB231129C TR1 | SBPL+BB | $0.3450\pm0.0055$ | $-0.088\pm0.023$ | $124.0\pm4.1$ | $-3.062\pm0.088$ | 6.40 ± 1.19 | $92.1\pm3.9$ | 457 | 26% (SAFE) | `GRB231129C_SBPL_BB83_TR1.fit` |
| GRB231129C TR1 | BAND+BB | $1.5713\pm0.0781$ | $0.408\pm0.033$ | $154.2\pm3.9$ | $-2.866\pm0.077$ | 8.41 ± 1.63 | $88.8\pm3.6$ | 457 | 19% (SAFE) | `GRB231129C_BAND_BB89_TR1.fit` |
| GRB231129C TR1 | CPL+BB | $1.5186\pm0.0719$ | $0.386\pm0.031$ | $159.9\pm3.8$ | – | 3.77 ± 0.64 | $116.7\pm3.8$ | 458 | 17% (SAFE) | `GRB231129C_CPL_BB117_TR1.fit` |
| GRB231129C TR2 | SBPL+BB | $0.1221\pm0.0054$ | $-0.558\pm0.028$ | $106.3\pm6.2$ | $-2.759\pm0.053$ | 6.93 ± 2.37 | $63.6\pm3.5$ | 463 | 34% (SAFE) | `GRB231129C_SBPL_BB61_TR2.fit` |
| GRB231129C TR2 | BAND+BB | $0.4806\pm0.0387$ | $-0.166\pm0.044$ | $126.3\pm7.2$ | $-2.577\pm0.052$ | 10.65 ± 2.88 | $61.6\pm2.6$ | 463 | 27% (SAFE) | `GRB231129C_BAND_BB62_TR2.fit` |
| GRB231129C TR2 | CPL+BB | $0.4600\pm0.0347$ | $-0.180\pm0.042$ | $143.8\pm7.8$ | – | 1.45 ± 0.67 | $103.3\pm8.4$ | 464 | 46% (MARGINAL) | `GRB231129C_CPL_BB103_TR2.fit` |
| GRB231129C EX1 | SBPL+BB | $0.0710\pm0.0038$ | $-0.703\pm0.031$ | $97.0\pm6.9$ | $-2.575\pm0.049$ | 9.55 ± 2.47 | $53.1\pm2.3$ | 463 | 26% (SAFE) | `GRB231129C_SBPL120_BB80_EX1.fit` |
| GRB231129C EX1 | BAND+BB | $0.2617\pm0.0223$ | $-0.352\pm0.045$ | $122.4\pm8.4$ | $-2.480\pm0.049$ | 9.95 ± 2.54 | $55.4\pm2.1$ | 463 | 26% (SAFE) | `GRB231129C_BAND_BB55_EX1.fit` |
| GRB231129C EX1 | CPL+BB | $0.2512\pm0.0182$ | $-0.359\pm0.040$ | $149.8\pm9.0$ | – | 0.50 ± 0.34 | $111.9\pm13.9$ | 464 | 69% (UNSAFE) | `GRB231129C_CPL_BB112_EX1.fit` |
| GRB131014A T90 | SBPL+BB | $0.7257\pm0.0043$ | $-0.356\pm0.010$ | $147.1\pm2.9$ | $-2.544\pm0.024$ | 4.24 ± 0.39 | $142.3\pm2.9$ | 459 | 9% (SAFE) | `GRB131014A_SBPL_BB142_T90.fit` |
| GRB131014A T90 | BAND+BB | $1.6709\pm0.0341$ | $-0.071\pm0.013$ | $225.8\pm4.2$ | $-2.535\pm0.027$ | 3.80 ± 0.41 | $147.3\pm3.3$ | 459 | 19% (SAFE) | `GRB131014A_BAND_BB147_T90.fit` |
| GRB131014A T90 | CPL+BB | $1.5414\pm0.0260$ | $-0.117\pm0.012$ | $249.8\pm4.0$ | – | 1.20 ± 0.13 | $214.1\pm4.9$ | 460 | 11% (SAFE) | `GRB131014A_CPL_BB214_T90.fit` |
| GRB131014A EX0 | SBPL+BB | $0.4614\pm0.0037$ | $-0.236\pm0.014$ | $172.4\pm4.6$ | $-2.536\pm0.032$ | 2.67 ± 0.30 | $159.7\pm3.8$ | 459 | 11% (SAFE) | `GRB131014A_SBPL_BB160_EX0.fit` |
| GRB131014A EX0 | BAND+BB | $0.9379\pm0.0218$ | $0.033\pm0.017$ | $284.3\pm7.5$ | $-2.576\pm0.038$ | 1.85 ± 0.30 | $172.5\pm5.4$ | 459 | 53% (UNSAFE) | `GRB131014A_BAND_BB172_EX0.fit` |
| GRB131014A EX0 | CPL+BB | $0.9011\pm0.0188$ | $0.008\pm0.016$ | $306.1\pm7.1$ | – | 0.66 ± 0.10 | $240.9\pm7.9$ | 460 | 203% (UNSAFE) | `GRB131014A_CPL_BB241_EX0.fit` |
| GRB131014A TR1 | SBPL+BB | $0.7573\pm0.0061$ | $-0.232\pm0.014$ | $178.7\pm4.9$ | $-2.541\pm0.030$ | 4.15 ± 0.48 | $162.6\pm3.9$ | 459 | 12% (SAFE) | `GRB131014A_SBPL_BB163_TR1.fit` |
| GRB131014A TR1 | BAND+BB | $1.4998\pm0.0340$ | $0.033\pm0.017$ | $296.2\pm7.9$ | $-2.583\pm0.036$ | 2.78 ± 0.46 | $176.3\pm5.6$ | 459 | 52% (UNSAFE) | `GRB131014A_BAND_BB174_TR1.fit` |
| GRB131014A TR1 | CPL+BB | $1.4135\pm0.0267$ | $-0.004\pm0.015$ | $328.8\pm7.0$ | – | 0.72 ± 0.11 | $264.7\pm8.7$ | 460 | 370% (UNSAFE) | `GRB131014A_CPL_BB265_TR1.fit` |
| GRB131014A TR2 | SBPL+BB | $0.6850\pm0.0082$ | $-0.403\pm0.015$ | $122.6\pm3.6$ | $-2.714\pm0.047$ | 6.66 ± 1.32 | $104.5\pm4.6$ | 459 | 20% (SAFE) | `GRB131014A_SBPL_BB105_TR2.fit` |
| GRB131014A TR2 | BAND+BB | $2.2095\pm0.0833$ | $-0.038\pm0.022$ | $162.5\pm4.2$ | $-2.607\pm0.047$ | 8.81 ± 1.68 | $101.3\pm4.1$ | 459 | 59% (UNSAFE) | `GRB131014A_BAND_BB101_TR2.fit` |
| GRB131014A TR2 | CPL+BB | $2.0952\pm0.0722$ | $-0.067\pm0.021$ | $171.1\pm3.9$ | – | 3.45 ± 0.55 | $143.5\pm4.6$ | 460 | 31% (SAFE) | `GRB131014A_CPL_BB144_TR2.fit` |
| GRB131014A EX1 | SBPL+BB | $0.2833\pm0.0042$ | $-0.640\pm0.013$ | $122.3\pm4.3$ | $-2.625\pm0.045$ | 2.99 ± 0.84 | $96.1\pm5.7$ | 459 | 28% (SAFE) | `GRB131014A_SBPL_BB96_EX1.fit` |
| GRB131014A EX1 | BAND+BB | $0.7781\pm0.0292$ | $-0.329\pm0.021$ | $158.7\pm5.5$ | $-2.515\pm0.045$ | 4.49 ± 1.15 | $91.7\pm4.7$ | 459 | 26% (SAFE) | `GRB131014A_BAND_BB92_EX1.fit` |
| GRB131014A EX1 | CPL+BB | $0.7298\pm0.0244$ | $-0.360\pm0.019$ | $173.5\pm5.0$ | – | 0.98 ± 0.23 | $150.0\pm7.2$ | 460 | 23% (SAFE) | `GRB131014A_CPL_BB150_EX1.fit` |

File names of the first 11 fits can carry the starting temperature; the others carry the fitted one. `GRB231129C_BAND_BB62_TR2.fit` was renamed from `GRB231129C_SBPL_BB94_TR2.fit`, `GRB131014A_SBPL_BB105_TR2.fit` from `GRB131014A_SBL_BB106_TR2.fit`, and `GRB131014A_BAND_BB92_EX1.fit` from `GRB131014A_BAND_BB94_EX1.fit`; the headers keep the old names. The RMFIT names of the later fits, including the T90 refits of GRB131014A, are in `SUMMARY.md`.

## Result

- The selected temperature changes in five episodes: GRB231129C T90, EX0, TR1 and GRB131014A TR2, EX1. No selected model changes.
- Over all 30 fits, the hot solution is accepted in 13, the stored one stays in 16 (9 hot fits are worse, 5 have $\alpha\geq0$, 2 are UNSAFE) and one is the same fit.
- GRB131014A T90, EX0 and TR1 keep the stored Band+BB solution, by 3.3 to 11.3 units.
- **In the same three episodes hot SBPL+BB is lower than the selected Band+BB fit**, by 3.8, 8.4 and 7.0, with the same number of parameters. It is not selected because Band is the better continuum without a blackbody, so the selected 35 to 44 keV depend on the order of the selection.
- Hot SBPL+BB is SAFE with $\alpha<0$ in all ten episodes, and $kT$ falls from TR1 to TR2 in both bursts: 163 to 105 keV (GRB131014A) and 92 to 64 keV (GRB231129C, where TR2 is not a detection).
- In GRB131014A the selected $kT$ goes from 44 keV (TR1) to 105 keV (TR2) because the solution changes. Within one solution it falls: 44 to 27 keV (cool) or 176 to 105 keV (hot), a factor of about 0.6 in both. These pairs compare Band+BB (TR1) with SBPL+BB (TR2); with SBPL+BB in both it is 41 to 27 keV (cool) and 163 to 105 keV (hot).
- In GRB231129C T90 the gain is mostly in the LAT part (84.0 to 28.4, against 742.9 to 739.0 in the GBM part). 1.5 LAT counts are predicted and 11 observed.

## Judgement calls

- **Low-energy index rule (user):** BASE fits with $\alpha>0$ are kept; BASE+BB fits with $\alpha\geq0$ are reported as ambiguous, because the continuum may itself be thermal. Proposed by Claude and agreed by the user: such fits are never BEST, and the cut is exactly 0 on the best-fit value. The hot fits of GRB131014A EX0 and TR1 fall under it. Coded on 2026-12-28 (`CRITERIA.md`), also for +PL+BB (Claude's extension; no fit is affected).
- **Threshold kept at 28.74 for GRB231129C TR2**, which misses it by 1.60 (Claude's recommendation).
- **Within one model the lower C-stat is taken** when the fit passes SAFE and the index rule. Keeping the cool solution on physical grounds was considered and not recommended, because the difference reaches 60 units.
- **The hot fits are adopted and the two-stage selection is kept (Claude's recommendation, decided by the user on 2026-12-28)**, although hot SBPL+BB is lower in GRB131014A T90, EX0 and TR1. The dependence should be stated in the paper.

## Approximate search

Started from a blackbody above the continuum peak, as in Chen et al. (2024), the fits converge to a second solution with $kT\approx80$ to 175 keV. Approximate C-stat, stored solution → hot solution:

| Episode | SBPL+BB | Band+BB | Selected |
|---|---|---|---|
| GRB231129C T90 | 826.7 → 768.8 | 807.8 → 765.2 | SBPL+BB |
| GRB231129C EX0 | 662.0 → 649.6 | 654.4 → 643.4 | SBPL+BB |
| GRB231129C TR1 | 682.5 → 684.4 | 673.5 → 667.3 | SBPL+BB |
| GRB131014A T90 | 788.8 → 759.7 | 763.0 → 777.7 | Band+BB |
| GRB131014A EX0 | 617.9 → 605.4 | 613.1 → 614.0 | Band+BB |
| GRB131014A TR1 | 590.6 → 579.0 | 586.1 → 589.9 | Band+BB |
| GRB131014A TR2 | 702.5 → 666.8 | 676.4 → 656.6 | SBPL+BB |
| GRB131014A EX1 | 711.5 → 717.5 | 734.4 → 701.5 | Band+BB |

- Only the row value of the selected model decides. The hot Band+BB fits of GRB231129C have $\alpha>0$.
- Leaving the tested model out of the response changes these values by at most 7.

## Validation and limits

- **Wrong time selection in the joint T90 fits of GRB131014A (found 2026-12-27).** NaI 11 started at 0.896 s in all 11 stored fits and in the first 3 hot ones; the other detectors started at 0.960 s. NaI 11 therefore had one 64 ms bin (295 counts, 0.5%) too many. All other episodes of the four bursts, and the GBM-only T90, are consistent. The T90 numbers of GRB131014A in the tables and in "Result" come from the refits of 2026-12-28 with the correct start; the approximate search above used the wrong selection. The 11 stored files were replaced on 2026-12-28 (old ones in `t90_wrong_start_backup/`). The first 3 hot T90 fits were deleted at the user's request.
- In the five changed episodes the approximate gain was 0.5 to 11 units smaller than the RMFIT gain; in GRB131014A T90, EX0 and TR1 the two agree within 2.5 units (T90 compared with the first fits, wrong selection in both).
- In GRB231129C T90 the hot solution loses with CPL+BB (18.1 worse), which has no high-energy power law. The preference for it depends on the high-energy slope.
- **Hot +PL+BB (approximate, 2026-12-28; `APPROX_PLBB.md`).** A power law added to the hot fits changes no selected model: on the selected continuum the power-law amplitude is unconstrained in all ten episodes (relative error 49% to more than 1000%), so all are UNSAFE. The gain exceeds 28.74 in GRB231129C T90 (42), and the hot +PL+BB is about 76 and 67 below SBPL in TR2 and EX1, so there only the error limit rejects it, as for the cool +PL+BB fits already stored. With the power law, $kT$ changes by at most 16% in the five episodes whose selected temperature becomes hot (GRB231129C T90, 80 to 92 keV; the others by 2 to 5%).
- **The LAT and the preference for the hot solution.** With a power law in both, which can take up the LAT counts, hot SBPL+PL+BB is still lower than the cool one in GRB231129C T90 by about 21, but hot Band+PL+BB and CPL+PL+BB are higher, by about 6 and 14. In GRB131014A TR2 and EX1 the hot one is lower by about 27 and 26 on the selected continuum. Approximate values.
- **GBM-only fits of GRB131014A (RMFIT, 2026-12-28; table in `SUMMARY.md`, files in `gbm_only/`).** In the models that decide, the hot solution is preferred without the LAT in TR2 (by 28.4) and EX1 (by 26.9), and the cool one in T90, EX0 and TR1 (by 38.6, 20.7 and 22.2). Hot SBPL+BB is then 11 to 24 higher than the selected Band+BB in these three, so its small advantage in the joint fits comes from the LAT. This supports keeping the selected cool fits there.
- GRB080916C and GRB140206B: the approximate search found no better hot solution (worse by 4 to 27 units). Not checked in RMFIT.
- $\Gamma$, $r_0$ and $r_\mathrm{ph}$ have not been recomputed with the pipeline.

## Open

Running the pipeline and listing the affected passages of the paper: `md_file_refs/SUBMISSION_TO_DO.md`, A4.

## Table with both solutions (2026-12-28)

`two_solutions.py` writes `two_solutions.csv` and `two_solutions_table.tex`: both minima of the selected model in the eight episodes with a selected blackbody. It is a draft for the appendix (`md_file_refs/REWRITE.md` P2, P3) and is not in the paper yet.

- The selected solution comes from `results.json` and `bb_flux_fraction.csv`; the other one from the `.fit` files here and in `cool_fits_backup/`. The script stops if the two fits differ in detectors, channels or intervals.
- $f_\mathrm{BB}$ of the other solution is a seeded Monte Carlo (observer frame, 1 keV to 10 MeV). Unlike in `bb_flux_fraction.py`, draws with $\alpha>0$ are kept, because hot EX0 and TR1 of GRB131014A have $\alpha=+0.03$. Applied to the eight selected fits, the same function reproduces the stored medians within 0.0006.
- $f_\mathrm{BB}$ hardly depends on the solution in GRB231129C (hot/cool ratio 0.86 to 1.00), but it does in GRB131014A (1.4 to 3.8).
