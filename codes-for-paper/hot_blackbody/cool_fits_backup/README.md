# Cool blackbody fits replaced by the hot ones

Written 2026-12-28 by Claude. These 18 RMFIT fits were in the burst folders until 2026-12-28 and were replaced by the hot solutions of the same models (lower C-stat, SAFE, $\alpha<0$; `../hot_blackbody.md`). No script reads this folder. To undo, copy each file to its original path and run `working.py`. Checksums are the first 12 characters of SHA-256.

| File | Original path | Replaced by | C-stat, cool → hot | $kT$ (keV), cool → hot | Checksum |
|---|---|---|---|---|---|
| `GRB231129C_T90_SBPL_BB_cool.fit` | `GRB231129779/Ep0__0.384_7.296/SBPL_BB.fit` | `GRB231129C_SBPL_BB90keV.fit` | 837.19 → 777.49 | 29.9 → 79.8 | `53d005511ec8` |
| `GRB231129C_EX0_SBPL_BB_cool.fit` | `GRB231129779/Ep1A__m0.192_3.136/SBPL_BB.fit` | `GRB231129C_SBPL_BB110_EX0.fit` | 666.15 → 653.28 | 31.2 → 106.9 | `c5d354fc10fb` |
| `GRB231129C_TR1_SBPL_BB_cool.fit` | `GRB231129779/Ep1__0.384_3.136/SBPL_BB.fit` | `GRB231129C_SBPL_BB83_TR1.fit` | 688.35 → 679.43 | 31.0 → 92.1 | `8fab25bae7cc` |
| `GRB131014A_TR2_SBPL_BB_cool.fit` | `GRB131014215/Ep2__2.432_4.160/SBPL_BB.fit` | `GRB131014A_SBPL_BB105_TR2.fit` | 704.63 → 664.87 | 27.2 → 104.5 | `5406815f7e76` |
| `GRB131014A_EX1_BAND_BB_cool.fit` | `GRB131014215/Ep2A__2.432_6.976/BAND_BB.fit` | `GRB131014A_BAND_BB92_EX1.fit` | 738.43 → 696.34 | 28.0 → 91.7 | `a9c8c7de4921` |
| `GRB231129C_TR2_SBPL_BB_cool.fit` | `GRB231129779/Ep2__3.136_7.296/SBPL_BB.fit` | `GRB231129C_SBPL_BB61_TR2.fit` | 647.29 → 625.34 | 8.6 → 63.6 | `d0e7e9c1ec03` |
| `GRB231129C_TR2_BAND_BB_cool.fit` | `GRB231129779/Ep2__3.136_7.296/BAND_BB.fit` | `GRB231129C_BAND_BB62_TR2.fit` | 645.32 → 615.52 | 29.3 → 61.6 | `fa2b611e3893` |
| `GRB231129C_EX1_BAND_BB_cool.fit` | `GRB231129779/Ep2A__3.136_10.048/BAND_BB.fit` | `GRB231129C_BAND_BB55_EX1.fit` | 659.33 → 632.59 | 30.6 → 55.4 | `db96786f214d` |
| `GRB131014A_T90_SBPL_BB_cool.fit` | `GRB131014215/Ep0__0.960_4.160/SBPL_BB.fit` | `GRB131014A_SBPL_BB142_T90.fit` | 745.04 → 715.27 | 33.2 → 142.3 | `90a4031f7b3d` |
| `GRB131014A_EX0_SBPL_BB_cool.fit` | `GRB131014215/Ep1A__m0.192_2.432/SBPL_BB.fit` | `GRB131014A_SBPL_BB160_EX0.fit` | 619.88 → 606.51 | 39.9 → 159.7 | `5f42159059d7` |
| `GRB131014A_TR1_SBPL_BB_cool.fit` | `GRB131014215/Ep1__0.960_2.432/SBPL_BB.fit` | `GRB131014A_SBPL_BB163_TR1.fit` | 592.02 → 580.37 | 41.0 → 162.6 | `8ab99fe001ab` |
| `GRB131014A_TR2_CPL_BB_cool.fit` | `GRB131014215/Ep2__2.432_4.160/CPL_BB.fit` | `GRB131014A_CPL_BB144_TR2.fit` | 714.01 → 709.31 | 30.8 → 143.5 | `8d676998b67a` |
| `GRB131014A_EX1_CPL_BB_cool.fit` | `GRB131014215/Ep2A__2.432_6.976/CPL_BB.fit` | `GRB131014A_CPL_BB150_EX1.fit` | 777.15 → 752.19 | 29.1 → 150.0 | `c4e03657888b` |
| `GRB131014A_GBMONLY_TR2_SBPL_BB_cool.fit` | `GRB131014215GBM/Ep2__2.432_4.160/SBPL_BB.fit` | `gbm_only/GRB131014A_SBPL_BB108_TR2.fit` | 674.16 → 645.76 | 28.1 → 108.0 | `e0f46eef60a9` |
| `GRB131014A_GBMONLY_EX1_BAND_BB_cool.fit` | `GRB131014215GBM/Ep2A__2.432_6.976/BAND_BB.fit` | `gbm_only/GRB131014A_BAND_BB97_EX1.fit` | 701.58 → 674.73 | 28.3 → 96.8 | `54a6fb20f910` |
| `GRB131014A_GBMONLY_TR2_CPL_BB_cool.fit` | `GRB131014215GBM/Ep2__2.432_4.160/CPL_BB.fit` | `gbm_only/GRB131014A_CPL_BB143_TR2.fit` | 678.86 → 674.15 | 30.8 → 143.5 | `3fb5de9e09d1` |
| `GRB131014A_GBMONLY_EX1_SBPL_BB_cool.fit` | `GRB131014215GBM/Ep2A__2.432_6.976/SBPL_BB.fit` | `gbm_only/GRB131014A_SBPL_BB104_EX1.fit` | 694.91 → 691.92 | 9.9 → 103.5 | `a1d1c2bb2129` |
| `GRB131014A_GBMONLY_EX1_CPL_BB_cool.fit` | `GRB131014215GBM/Ep2A__2.432_6.976/CPL_BB.fit` | `gbm_only/GRB131014A_CPL_BB150_EX1.fit` | 725.62 → 700.66 | 29.1 → 150.0 | `5f16c8993e55` |
