# Wider TTE background intervals in RMFIT, GRB080916C T90 and TR1

2026-12-28, at the user's request. `T90/` is copied from `~/fermidata/018__GRB080916009/Ep0__1.280_64.256/` and `TR1/` from `Ep1__1.28_4.864/` next to it (originals unchanged); `original_lu/` in each holds the lookup files as copied.

The background limits are the same in both folders. Only the background line of the three `.lu` files was changed (order: start 1, start 2, end 1, end 2):

| | Before the burst [s] | After the burst [s] |
|---|---|---|
| original | -24.442 to -6.366 | 109.686 to 219.231 |
| here | -25.900 to -6.366 | 109.686 to 300.000 |

The inner edges are kept (Claude): n3 has 9 sigma of burst emission at 80 to 90 s, and n4 a 3 sigma excess at -6 to -3 s. The outer edges are close to the ends of the TTE data (-25.92 and 300.66 s). The polynomial order is not in the `.lu` file: choose 1 in RMFIT.

Expected for T90 from Claude's own code (GBM only, order 1, not RMFIT): C-stat/dof 2.49 to 2.24, gain of the blackbody 26.3 to 25.4, kT 42.8 to 43.0 keV.

## T90: RMFIT result (fits by the user, 2026-12-28; GBM + LAT, C-stat)

Read from `T90/glg_scat_all_bn080916009_v00` to `v05`. Detectors, channels, source interval, statistic and fixed SBPL parameters are the same as in the original fits. The polynomial order is not stored in these files.

| File | Model | Original C-stat/dof | New C-stat/dof | kT original, new [keV] |
|---|---|---|---|---|
| v00 | SBPL | 931.30/365 | 816.40/365 | - |
| v01 | SBPL+BB | 893.00/363 | 783.99/363 | 44.5, 44.1 |
| v02 | Band | 947.14/365 | 831.28/365 | - |
| v03 | Band+BB | 897.56/363 | 788.45/363 | 46.8, 46.9 |
| v04 | Band+PL+BB | 886.93/361 | 777.16/361 | 37.7, 36.7 |
| v05 | SBPL+PL+BB | 884.60/361 | 775.48/361 | not compared, 37.0 |

Gain of the blackbody: SBPL 38.3 to 32.4, Band 49.6 to 42.8; both stay above 28.74. Gain of a power law on top of the blackbody: SBPL 8.4 to 8.5, Band 10.6 to 11.3; both stay below it.
SBPL+PL and Band+PL were not fitted (user: not necessary; the paper takes a power law only together with a blackbody).

## TR1 (1.28 to 4.864 s): RMFIT result (fits by the user, 2026-12-28; GBM + LAT, C-stat)

Read from `TR1/glg_scat_all_bn080916009_v00` to `v05`. LAT channels 0 to 4, otherwise the setup of T90; it is the same as in the original fits.

| File | Model | Original C-stat/dof | New C-stat/dof | kT original, new [keV] |
|---|---|---|---|---|
| v03 | SBPL | 443.62/345 | 439.08/345 | - |
| v04 | SBPL+BB | 405.10/343 | 401.56/343 | 38.9, 38.8 |
| v00 | Band | 435.56/345 | 431.04/345 | - |
| v01 | Band+BB | 406.63/343 | 402.90/343 | 39.8, 39.7 |
| v02 | Band+PL+BB | not compared | 398.04/341 | not compared, 35.5 |
| v05 | SBPL+PL+BB | not compared | 396.36/341 | not compared, 34.8 |

Gain of the blackbody: SBPL 38.5 to 37.5 (above 28.74), Band 28.9 to 28.1 (now below it). SBPL+BB against the best fit without a blackbody (Band): 30.5 to 29.5. The rule of the paper tests only the BB extension of the preferred BASE model, which is Band here, so with this background TR1 would select Band. A power law on top of the blackbody gains 5.2 (SBPL) and 4.9 (Band).
