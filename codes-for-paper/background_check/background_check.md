# Background intervals and fit quality (to-do A6)

Written 2026-12-28 by Claude, at the user's request. **Not in the paper (user, 2026-12-28); kept for a referee reply.** `background_check.py` feeds no paper number and is not in the runner registry.

## Question

C-stat/dof of the selected model is 0.95 to 1.68 in the 20 episodes of about 10 s or shorter, and 1.76 to 4.16 in the six of 33 s or longer: GRB140206B T90 4.16 (Band), TR5 2.45, TR6 2.12, TR4 1.76; GRB080916C T90 2.46 (SBPL+BB), TR3 1.91. The paper does not mention it.

For GRB080916C, Guiriec et al. (2015, Table A1, $-0.1$ to 71 s, Band+BB) have 592/471 = 1.26 with GBM only and 650/539 = 1.21 with LLE and LAT, so the choice of models cannot be the main reason. Nava et al. (2011) have 972/597 = 1.63 with Band.

## Answer for GRB080916C T90

The background intervals (from the RMFIT `.lu` file of b0; order 1, user) are $-24.4$ to $-6.4$ s and 109.7 to 219.2 s. Only 18 s lie before the burst, because the TTE file starts at $-25.9$ s. The interpolated background is then more uncertain than its counting noise, and the C-stat takes the background as exact.

GBM only, SBPL+BB, background as exact:

| Background | Order | Background variance / counts | C-stat/dof | Gain over SBPL | $kT$ [keV] | $\beta$ |
|---|---|---|---|---|---|---|
| as in the paper | 1 | 1.8 | 880.1/345 = 2.55 | 24.4 | 43.7 | $-2.19$ |
| $-150$ to $-10$, 100 to 300 s | 1 | 0.21 | 445.6/345 = 1.29 | 21.2 | 45.8 | $-2.39$ |
| $-300$ to $-10$, 100 to 400 s | 1 | 0.11 | 418.0/345 = 1.21 | 22.5 | 46.1 | $-2.41$ |
| the same | 2 | 0.31 | 474.1/345 = 1.37 | 21.4 | 45.4 | $-2.32$ |

All cases, also with the background variance in the statistic, are in `background_check.csv`. With that variance the background of the paper gives 1.07 as well, but a gain of only 12.0; the longest intervals with order 1 give 21.0.

## Method and choices (Claude)

- Source counts from TTE (1.28 to 64.256 s), background from CSPEC with one polynomial per channel, responses `rsp2` weighted by their overlap with the interval. NaI 8.5 to 925 keV without 30 to 38 keV, BGO 245 keV to 40.5 MeV. These channels are close to those of the paper, not identical.
- Data: `raw_data.7z` of the user's NCGSA folder for this burst, not in the repo.

## Validation

- The saved script reproduces the first run of the test in all 14 fits (2026-12-28).
- With the background of the paper the script gives 2.55; RMFIT with LAT gives 2.46.
- An independent estimate from the RMFIT `.fit` files (method of `LAT_analysis/fit_file_counts.md`) gives a background variance of 1.1 to 1.3 times the counts, against 1.8 here. Not explained.

## Limits and open points

- **Without LAT.** No gain here reaches 28.74, not even with the background of the paper, while RMFIT with LAT gives 38.3 in T90. Whether T90 still passes with a longer background is therefore open.
- **TR1 passes by only 0.2** (28.93 against 28.74), so a slightly different background level could move it below the threshold. Not tested.
- GRB140206B T90 probably has the same cause. Its background intervals were not looked at.
- Dividing a gain by C-stat/dof is not a usable correction: it gives 16 for T90, while the refits give 21 to 22.

## If a referee asks

In RMFIT, with LAT: CSPEC of b0, n3 and n4, background $-300$ to $-10$ s and 100 to 400 s, order 1, for T90 and TR1; fit SBPL, Band, SBPL+BB and Band+BB. CSPEC bins may be too coarse for the edges of TR1. If one of them falls below 28.74, the whole burst needs the same background, not one interval.

**TTE and CSPEC (user, 2026-12-28):** no fit of the paper uses CSPEC, and its time resolution differs, so a comparison of the two does not belong in the paper. In `background_check.py` the source counts are TTE in every case and CSPEC gives only the background, where the resolution hardly matters. In RMFIT, loading CSPEC would also change the source interval, which matters for TR1 (3.6 s). A TTE-only alternative keeps the source interval: background after the burst widened to 80 to 300 s (the file ends at 300.7 s). It lowers the expected background variance only from 1.65 to 1.06 times the counts (order 1, constant rate), so it reduces the excess but does not remove it.

Supporting statements: Goldstein et al. (2012) find reduced $\chi^2$ above 1, more so for time-integrated spectra, because the models are empirical; Gruber et al. (2014) note that the C-stat has no standard distribution and gives no goodness of fit.
