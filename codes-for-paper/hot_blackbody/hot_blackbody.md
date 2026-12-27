# Hot blackbody solutions of GRB231129C and GRB131014A

Written 2026-12-27 by Claude at the user's request. The RMFIT fits were made by the user on the same day. **Nothing here is in `results.json` or in the paper yet.**

## What was done

The BASE+BB fits have two separate C-stat minima in these two bursts: a cool one ($kT\approx27$ to 44 keV, the fits stored in the burst folders) and a hot one ($kT\approx60$ to 180 keV), in which the blackbody lies above the continuum peak. The hot one was looked for because Chen et al. (2024, ApJ 972, 132) report $kT\approx90$ keV for GRB231129C.

1. `LAT_analysis/hot_blackbody_search.py` looked for the hot minimum with approximate responses (`LAT_analysis/fit_file_counts.md`) in every episode with a selected blackbody, and gave the starting values.
2. The user refitted in RMFIT 4.3.2 from those values, with some changes for the first GRB231129C TR2 fit. Pivot 100 keV, SBPL break scale fixed at 0.3, C-stat. Data files, response files, fit intervals and channels are the same as in the stored fits (checked for all files).

## C-stat and temperature

"Stored" is the fit of the same model in the burst folder. "Gain over BASE" is the C-stat of the continuum alone minus the new C-stat; the threshold is 28.74.

| Episode | Model | BASE | Stored | New | New − stored | Gain over BASE | Stored $kT$ (keV) | New $kT$ (keV) | Stored $f_\mathrm{BB}$ | New $f_\mathrm{BB}$ | Selected solution |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GRB231129C T90 | SBPL+BB | SBPL 895.36 | 837.19 | 777.49 | -59.70 | 117.87 | $29.9\pm0.7$ | $79.8\pm2.8$ | 0.228 | 0.198 | **hot** |
| GRB231129C EX0 | SBPL+BB | SBPL 773.02 | 666.15 | 653.28 | -12.87 | 119.74 | $31.2\pm0.9$ | $106.9\pm4.6$ | 0.206 | 0.208 | **hot** |
| GRB231129C TR1 | SBPL+BB | SBPL 798.53 | 688.35 | 679.43 | -8.92 | 119.10 | $31.0\pm0.9$ | $92.1\pm3.9$ | 0.247 | 0.243 | **hot** |
| GRB231129C TR2 | SBPL+BB | SBPL 652.48 | 647.29 | 625.34 | -21.95 | 27.14 | $8.6\pm1.0$ | $63.6\pm3.5$ | 0.018 | 0.169 | no blackbody (27.14 < 28.74) |
| GRB231129C TR2 | BAND+BB | SBPL 652.48 | 645.32 | 615.52 | -29.80 | 36.96 | $29.3\pm1.4$ | $61.6\pm2.6$ | 0.127 | 0.227 | not eligible (continuum is SBPL) |
| GRB231129C EX1 | SBPL+BB | SBPL 665.67 | 644.51 | 644.51 | +0.00 | 21.16 | $53.1\pm2.3$ | $53.1\pm2.3$ | 0.173 | 0.173 | no blackbody (21.16 < 28.74) |
| GRB131014A T90 | BAND+BB | BAND 1124.28 | 764.54 | 777.36 | +12.83 | 346.92 | $34.9\pm0.8$ | $146.8\pm3.2$ | 0.079 | 0.262 | stored |
| GRB131014A EX0 | BAND+BB | BAND 794.49 | 614.87 | 618.22 | +3.35 | 176.27 | $42.6\pm1.5$ | $172.5\pm5.4$ | 0.072 | 0.276 | stored |
| GRB131014A TR1 | BAND+BB | BAND 751.59 | 587.36 | 591.82 | +4.45 | 159.77 | $44.0\pm1.6$ | $176.3\pm5.6$ | 0.072 | 0.266 | stored |
| GRB131014A TR2 | SBPL+BB | SBPL 778.97 | 704.63 | 664.87 | -39.75 | 114.10 | $27.2\pm0.9$ | $104.5\pm4.6$ | 0.127 | 0.184 | **hot** |
| GRB131014A EX1 | BAND+BB | BAND 768.78 | 738.43 | 696.34 | -42.10 | 72.45 | $28.0\pm1.2$ | $91.7\pm4.7$ | 0.073 | 0.175 | **hot** |

- The GRB231129C EX1 fit is the stored one again: the stored minimum was already at 53 keV.
- The stored SBPL+BB fit of GRB231129C TR2 is a third kind of solution ($kT=8.6$ keV) and is UNSAFE.
- $f_\mathrm{BB}$ is the ratio of energy fluxes in 1 keV to 10 MeV (observer frame), from the best-fit values only. It has no uncertainty here and must not be quoted; the paper's values come from the Monte Carlo in `bb_fraction/`.

## Parameters of the new fits

Errors are RMFIT's symmetric errors. The BB amplitude is in units of $10^{-6}$. The peak column is $E_\mathrm{peak}$ for Band and the break energy for SBPL.

| Episode | Model | Amplitude | $\alpha$ | $E_\mathrm{peak}$ or break (keV) | $\beta$ | BB amplitude | $kT$ (keV) | dof | Largest relative error | File |
|---|---|---|---|---|---|---|---|---|---|---|
| GRB231129C T90 | SBPL+BB | $0.2107\pm0.0038$ | $-0.313\pm0.017$ | $119.0\pm3.3$ | $-2.894\pm0.041$ | 5.69 ± 1.08 | $79.8\pm2.8$ | 463 | 19% | `GRB231129C_SBPL_BB90keV.fit` |
| GRB231129C EX0 | SBPL+BB | $0.3049\pm0.0036$ | $-0.081\pm0.023$ | $123.4\pm3.5$ | $-2.823\pm0.060$ | 3.00 ± 0.56 | $106.9\pm4.6$ | 457 | 28% | `GRB231129C_SBPL_BB110_EX0.fit` |
| GRB231129C TR1 | SBPL+BB | $0.3450\pm0.0055$ | $-0.088\pm0.023$ | $124.0\pm4.1$ | $-3.062\pm0.088$ | 6.40 ± 1.19 | $92.1\pm3.9$ | 457 | 26% | `GRB231129C_SBPL_BB83_TR1.fit` |
| GRB231129C TR2 | SBPL+BB | $0.1221\pm0.0054$ | $-0.558\pm0.028$ | $106.3\pm6.2$ | $-2.759\pm0.053$ | 6.93 ± 2.37 | $63.6\pm3.5$ | 463 | 34% | `GRB231129C_SBPL_BB61_TR2.fit` |
| GRB231129C TR2 | BAND+BB | $0.4806\pm0.0387$ | $-0.166\pm0.044$ | $126.3\pm7.2$ | $-2.577\pm0.052$ | 10.65 ± 2.88 | $61.6\pm2.6$ | 463 | 27% | `GRB231129C_BAND_BB62_TR2.fit` |
| GRB231129C EX1 | SBPL+BB | $0.0710\pm0.0038$ | $-0.703\pm0.031$ | $97.0\pm6.9$ | $-2.575\pm0.049$ | 9.55 ± 2.47 | $53.1\pm2.3$ | 463 | 26% | `GRB231129C_SBPL120_BB80_EX1.fit` |
| GRB131014A T90 | BAND+BB | $1.6683\pm0.0343$ | $-0.069\pm0.013$ | $224.6\pm4.2$ | $-2.529\pm0.027$ | 3.88 ± 0.41 | $146.8\pm3.2$ | 459 | 19% | `GRB131014A_BAND_BB148_T90.fit` |
| GRB131014A EX0 | BAND+BB | $0.9379\pm0.0218$ | $0.033\pm0.017$ | $284.3\pm7.5$ | $-2.576\pm0.038$ | 1.85 ± 0.30 | $172.5\pm5.4$ | 459 | 53% | `GRB131014A_BAND_BB172_EX0.fit` |
| GRB131014A TR1 | BAND+BB | $1.4998\pm0.0340$ | $0.033\pm0.017$ | $296.2\pm7.9$ | $-2.583\pm0.036$ | 2.78 ± 0.46 | $176.3\pm5.6$ | 459 | 52% | `GRB131014A_BAND_BB174_TR1.fit` |
| GRB131014A TR2 | SBPL+BB | $0.6850\pm0.0082$ | $-0.403\pm0.015$ | $122.6\pm3.6$ | $-2.714\pm0.047$ | 6.66 ± 1.32 | $104.5\pm4.6$ | 459 | 20% | `GRB131014A_SBPL_BB105_TR2.fit` |
| GRB131014A EX1 | BAND+BB | $0.7781\pm0.0292$ | $-0.329\pm0.021$ | $158.7\pm5.5$ | $-2.515\pm0.045$ | 4.49 ± 1.15 | $91.7\pm4.7$ | 459 | 26% | `GRB131014A_BAND_BB92_EX1.fit` |

Some file names carry the starting temperature, not the fitted one. `GRB231129C_BAND_BB62_TR2.fit` was renamed from `GRB231129C_SBPL_BB94_TR2.fit`, `GRB131014A_SBPL_BB105_TR2.fit` from `GRB131014A_SBL_BB106_TR2.fit`, and `GRB131014A_BAND_BB92_EX1.fit` from `GRB131014A_BAND_BB94_EX1.fit`; the headers keep the old names.

## Result

- The selected temperature changes in five episodes: GRB231129C T90, EX0, TR1 and GRB131014A TR2, EX1. No selected model changes.
- GRB131014A T90, EX0 and TR1 keep the stored solution, by 3.4 to 12.8 units.
- In GRB131014A the selected $kT$ goes from 44 keV (TR1) to 105 keV (TR2) because the solution changes. Within one solution it falls: 44 to 27 keV (cool) or 176 to 105 keV (hot), a factor of about 0.6 in both.
- In GRB231129C T90 the gain is mostly in the LAT part (84.0 to 28.4, against 742.9 to 739.0 in the GBM part). 1.5 LAT counts are predicted and 11 observed.

## Judgement calls

- **Low-energy index rule (user):** BASE fits with $\alpha>0$ are kept; BASE+BB fits with $\alpha\geq0$ are reported as ambiguous, because the continuum may itself be thermal. Proposed by Claude and agreed by the user: such fits are never BEST, and the cut is exactly 0 on the best-fit value. The hot fits of GRB131014A EX0 and TR1 fall under it. Not coded yet.
- **Threshold kept at 28.74 for GRB231129C TR2**, which misses it by 1.60 (Claude's recommendation).
- **Within one model the lower C-stat is taken** when the fit passes SAFE and the index rule. Keeping the cool solution on physical grounds was considered and not recommended, because the difference reaches 60 units.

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

- In the five changed episodes the approximate gain was 0.5 to 11 units smaller than the RMFIT gain; in GRB131014A T90, EX0 and TR1 the two agree within 2.5 units.
- GRB080916C and GRB140206B: the approximate search found no better hot solution (worse by 4 to 27 units). Not checked in RMFIT.
- $\Gamma$, $r_0$ and $r_\mathrm{ph}$ have not been recomputed with the pipeline.

## Open

Replacing the five stored fits, regenerating `results.json`, coding the index rule and listing the affected passages of the paper: `md_file_refs/SUBMISSION_TO_DO.md`, A4.
