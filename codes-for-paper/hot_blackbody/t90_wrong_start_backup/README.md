# Old joint T90 fits of GRB131014A (wrong start of NaI 11)

Written 2026-12-28 by Claude. **Do not use these fits.** They are the 11 files that were in `GRB131014215/Ep0__0.960_4.160/` until 2026-12-28. NaI 11 starts at 0.896 s in them, the other detectors at 0.960 s. They were replaced by the user's RMFIT refits, in which all four GBM detectors cover 0.960 to 4.160 s. No script reads this folder.

| File | Old C-stat | New C-stat | Old $kT$ (keV) | New $kT$ (keV) | Checksum, old | Checksum, new |
|---|---|---|---|---|---|---|
| `BAND.fit` | 1124.28 | 1072.18 | – | – | `316089c38dc9` | `5f996fdee21c` |
| `BAND_BB.fit` | 764.54 | 719.07 | 34.92 | 35.07 | `ca2c9c36b127` | `f924562cd833` |
| `BAND_PL_BB.fit` | 727.89 | 682.54 | 35.21 | 35.36 | `45a720301ead` | `df4568db1909` |
| `CPL.fit` | 2009.17 | 1965.86 | – | – | `674c647fdc3a` | `d8b5e23762e6` |
| `CPL_BB.fit` | 959.11 | 914.25 | 37.26 | 37.43 | `fafd6e949e0f` | `d2b6d756f63e` |
| `CPL_PL_BB.fit` | 859.68 | 809.46 | 209.69 | 37.30 | `a523a3dc048c` | `8215a0fe79b4` |
| `PL.fit` | 89143.94 | 89248.13 | – | – | `4c0862869c2c` | `31c65ad2cf51` |
| `PL_BB.fit` | 12743.90 | 12669.73 | 67.32 | 67.29 | `61e6598c36e7` | `27bf03722dc5` |
| `SBPL.fit` | 1254.32 | 1198.30 | – | – | `1bfe37b3c3a2` | `b5107301ed9f` |
| `SBPL_BB.fit` | 790.39 | 745.04 | 33.17 | 33.23 | `7b99467da4da` | `90a4031f7b3d` |
| `SBPL_PL_BB.fit` | 745.71 | 700.67 | 33.85 | 33.92 | `6798d4fbb18b` | `de4cc46857f5` |

Checksums are the first 12 characters of SHA-256. The degrees of freedom are the same. `CPL_PL_BB.fit` moved from the hot to the cool solution; its power-law amplitude is unconstrained (171%), so it is UNSAFE.
