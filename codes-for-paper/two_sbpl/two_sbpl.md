# 2SBPL in RMFIT: method note

Written 2026-12-26 by Claude, last updated 2026-12-28.

**Status: done.** The model is built and passes its numerical checks, and in RMFIT it reproduces the stored SBPL fit. The free 2SBPL, the 2SBPL with synchrotron slopes and the free 2SBPL plus a blackbody are fitted in all five time-resolved episodes whose BEST model has a blackbody: TR1 of GRB080916C, GRB131014A, GRB140206B and GRB231129C, and TR2 of GRB131014A.
The results are in the paper since 2026-12-27 (updated on 2026-12-28 for the hot 2SBPL+BB fits: no episode requires a blackbody on top of two breaks by our criteria): section 4.3 with the C-stat table `tab:two_sbpl_cstat`, appendix B with the parameter table `tab:two_sbpl`, and the abstract and sections 1, 5, 6 and 7. The check of the rendered PDF is `VERIFY.md` V-054. What was left out is under "Not needed" and "Not done".

## Why

The low-energy shoulder attributed to a blackbody is also expected from synchrotron emission with an additional low-energy break. Until 2026-12-27 section 6 and the conclusions of the paper said that this had not been tested. The 2SBPL is that alternative, and this folder is the test. RMFIT 4.3.2 has no 2SBPL; its term 3 ("Power Law w. 2 Breaks") has the same three slopes but sharp breaks.

## What it computes

Ravasio et al. (2018, A&A 613, A16; arXiv:1711.03106), section 2.4:

$$N(E) \propto \left\{\left[\left(\tfrac{E}{E_b}\right)^{-\alpha_1 n_1}+\left(\tfrac{E}{E_b}\right)^{-\alpha_2 n_1}\right]^{n_2/n_1}+\left(\tfrac{E}{E_j}\right)^{-\beta n_2}\left[\left(\tfrac{E_j}{E_b}\right)^{-\alpha_1 n_1}+\left(\tfrac{E_j}{E_b}\right)^{-\alpha_2 n_1}\right]^{n_2/n_1}\right\}^{-1/n_2},\quad E_j=E_\mathrm{p}\left(-\tfrac{\alpha_2+2}{\beta+2}\right)^{1/[(\beta-\alpha_2)n_2]}$$

Slow or marginally fast-cooling synchrotron predicts $\alpha_1=-2/3$ and $\alpha_2=-3/2$.

## Files

- `two_sbpl.c`: the model. `rmfit_2sbpl.sh`: starts RMFIT with it (`--check` runs the checks only; `RMFIT_DIR` overrides the location). `check_two_sbpl.py`: the checks.
- `mfit_func_term32.txt`: the block that replaces term 32 in RMFIT's `idl81/lib/rmfit/mfit/mfit_func.info` (CRLF line endings, fixed columns).
- `two_sbpl_results.py`: collects all fits and the stored reference fits into `two_sbpl_results.csv`. It raises if a fit's data files, responses, intervals or channels differ from the stored fit, if the degrees of freedom do not add up, or if the file name disagrees with which slopes were fixed. No randomness.
- `csv_to_latex_cstat.py`: makes `two_sbpl_cstat_table.tex` (`tab:two_sbpl_cstat`, section 4.3): the lowest C-stat of every model, one row per episode, and the gain from adding a blackbody to the free 2SBPL.
- `csv_to_latex.py`: makes `two_sbpl_table.tex` (`tab:two_sbpl`, appendix B): the fitted 2SBPL parameters of the same solutions.
- `plot_spectra.py`, `plot_components.py` (episodes set by `EPISODES`) and `plot_blackbody_gain.py`, with shared code in `plot_utils_2sbpl.py`: example figures in `example_plots/` (Claude, 2026-12-26), for inspection only, not registered and not in the paper. Points are RMFIT's unfolded points, which depend on the model, combined in logarithmic bins over all detectors (GBM only, LAT not drawn). Each model curve is checked against the values stored in its `.fit` file.
- `libtwosbpl.so` is built on first use and is git-ignored.

**Outside the repo, on the `syedalimohsinbukhari` machine only:** term 32 of that `mfit_func.info` was edited on 2026-12-26 with the user's approval. The previous file is beside it as `mfit_func.info.bak_2026-12-26`. Another machine needs the same edit.

## How it reaches RMFIT

RMFIT's fitting library `mfit.so` calls its user function through the dynamic symbol `mfit_user_func_a_`, so a library loaded with `LD_PRELOAD` replaces it. The interface (energy and ten parameters by reference, single precision, single-precision result) was read from the machine code at the call. The source of `mfit.so` is not distributed with RMFIT.

Without the launcher, term 32 keeps the 2SBPL labels but runs RMFIT's original user function. The term is named "2SBPL (needs launcher)" for that reason.
That original function cannot take these parameters. Called directly on 2026-12-26, it returned 0 or about 5e21 at most energies for the test values below, and did not return at all for the default values. In RMFIT this is expected to appear as `bad covar in M_LFIT` with `PRELIMINARY LINEAR FIT FAILED: 3003`, or as a fit that never finishes, which is what the user's first attempt showed.
**The model prints `2SBPL: model active (term 32)` in the terminal at its first evaluation. If that line is missing, the launcher was not used.**

## Parameters

| Term 32 | Default | Note |
|---|---|---|
| 2SBPL Ampl | 1.0, free | flux at the pivot; start near the SBPL amplitude (0.03 to 0.04 for the first two fits) |
| alpha1 | -0.6667, free | slope below the break |
| E_break [keV] | 80, free | |
| alpha2 | -1.5, free | slope between break and peak |
| E_peak [keV] | 800, free | peak of $\nu F_\nu$ |
| beta | -2.5, free | slope above the peak |
| n1, n2 | 5.38, 2.69, fixed | |
| Pivot E [keV] | 100, fixed | |

Six free parameters, as for BAND+BB and SBPL+BB.

## Judgement calls

- **Smoothness fixed** at the values of Ravasio et al. (2018). They state that $n_2=2.69$ corresponds to the break scale $\Lambda=0.3$ that RMFIT's SBPL uses. That holds only for one slope difference: equating the two functions gives $n=2/(\Lambda\ln10\,\Delta)$ with $\Delta$ the difference of the two slopes, so 2.69 needs $\Delta=1.08$, the value of their GRB160625B fit. For $\alpha_2=-1.5$ and $\beta=-2.5$ the equivalent is 2.90, close to 2.69. If a comparison is close, repeat it with $n_2$ set from this formula.
- **Amplitude at a 100 keV pivot** (Claude), not their $A E_b^{\alpha_1}$, to follow RMFIT's other terms and lower the correlation with $\alpha_1$. It changes no C-stat.
- **Slopes left free** (Claude's proposal, user approved the block): whether they reach -2/3 and -3/2 is the test. Fits with both slopes held at the synchrotron values were added afterwards, for all five episodes.
- **Limits in the function** (Claude): $\beta$ is held at -2.01 above that value and $\alpha_2$ at -1.99 below it, because $E_\mathrm{p}$ is undefined otherwise. The likelihood is flat beyond a limit. **Reject any fit with $\beta>-2.01$ or $\alpha_2<-1.99$.** RMFIT's model file has no ranges, only change limits and a sign.
- **The paper's SAFE cut is applied to these fits too** (Claude). Two fits in the paper tables are not SAFE. In 2SBPL+BB for GRB080916C TR1, E_peak is unconstrained; its C-stat gain is below the threshold anyway. The other is 2SBPL+BB for GRB231129C TR1, whose alpha1 = 0.07 +/- 0.13 has a large relative error only because it is close to zero. By the letter of the criterion this fit cannot be selected, although its C-stat gain is 67.58. The table marks it and the text says so. Decided by the user on 2026-12-26: the criterion stays as it is, with no exception for one fit, so this fit is supporting evidence only and not a detection. Rejected: an exception for an index consistent with zero.
- **Left out of the paper tables** (Claude): BIC and AIC (in the CSV), the `SBPLsync_BB` and `SBPLsyncL03_BB` fits, and 2SBPL+BB with fixed slopes for GRB231129C.
- **Two tables instead of one** (2026-12-27): the user asked whether the parameter table is needed next to a C-stat table; settled jointly as the C-stat table in section 4.3 and the parameters in appendix B. Rejected: dropping the parameters altogether, because the argument against synchrotron rests on the slopes. The first version was one table with the C-stat of the other models in the header row of each episode.
- Rejected: editing `mfit.so`, and fitting only with the sharp-break term 3.

## Checks run (2026-12-26, `rmfit_2sbpl.sh --check`)

- Slopes -0.67, -1.5 and -2.5 recovered to 0.002; $\nu F_\nu$ peak at 999.8 keV for an input of 1000 keV.
- With $\alpha_1=\alpha_2$ the function equals their single-break SBPL to $5\times10^{-7}$, at any $E_b$.
- With $n_2$ from the formula above and $\alpha_1=\alpha_2$, the function equals RMFIT's SBPL (term 4, from the formula in its `photon_model.ps`) at the stored TR1 parameters of GRB080916C and GRB140206B to better than $10^{-5}$.
- With the dynamic linker's debug output, `mfit.so` binds `mfit_user_func_a_` to this library.
- **In RMFIT (run by the user, 2026-12-26), GRB080916C TR1, test 1 below:** C-stat 443.62 for 348 degrees of freedom, amplitude 0.03717, photon flux 13.753 and energy flux 3.6840e-6, all equal to the stored SBPL fit (443.62, 0.03717, 13.753, 3.6843e-6). A first run without the LAT file gave 437.78 for 343: the stored fits include LAT channels (5 for GRB080916C TR1, 4 for GRB140206B TR1), so the LAT file must be loaded.

## First steps in RMFIT (done 2026-12-26)

Kept as the procedure for a new machine or a new episode. The test was passed for GRB080916C TR1 (see the checks above), and the fits of step 2 are under Results.

1. **Test.** Same data selection as the stored fits. Enter the values below with alpha2 = alpha1 and E_break = 50 (it has no effect then), and fix everything except the amplitude. These values make the function identical to the stored RMFIT SBPL fit (to 0.2% or better from 8 keV to 40 MeV after rounding), so the C-stat must reproduce the stored one to within a few tenths. A larger difference means the model is not reaching RMFIT correctly.

| TR1 of | Ampl | alpha1 = alpha2 | E_peak | beta | n2 | stored SBPL C-stat |
|---|---|---|---|---|---|---|
| GRB080916C | 0.03717 | -0.8349 | 493.8 | -2.3072 | 1.967 | 443.62 |
| GRB140206B | 0.03365 | -0.8742 | 636.1 | -2.3561 | 1.954 | 462.64 |

   Set n2 back to 2.69 afterwards.
2. **Fits.** Free all six parameters for GRB080916C TR1 and GRB140206B TR1, then GRB131014A TR1 as a contrast. Try several starting values of E_break (20, 50, 100, 200 keV): the fit can stop in a local minimum.

| Episode (TR1) | SBPL | BAND | BAND+BB | SBPL+BB |
|---|---|---|---|---|
| GRB080916C | 443.62 | 435.56 | 406.63 | 405.10 |
| GRB140206B | 462.64 | 453.20 | 414.78 | 419.56 |
| GRB131014A | 860.20 | 751.59 | 587.36 | 592.02 |

C-stat from `results.json`. The 2SBPL has as many free parameters as the blackbody models, so C-stat compares directly. The models are not nested: the 28.74 threshold does not apply, and a small difference needs simulations.

## Results

Fits run by the user in RMFIT on 2026-12-26 with `n_repeat = 100` (the user's usual setting; a first run with 1 stopped slightly early, at C-stat 411.34). Files: `<GRB>_<episode>_2SBPL_Eb<starting E_break>.fit`.

### Summary

C-stat, with the number of free parameters in brackets. "Sync" means alpha1 = -0.6667 and alpha2 = -1.5, fixed.

| Episode | 2SBPL, sync [4] | 2SBPL [6] | 2SBPL+BB [8] | BAND+BB [6] | SBPL+BB [6] | BAND [4] | SBPL [4] |
|---|---|---|---|---|---|---|---|
| GRB080916C TR1 | 414.04 | 411.29 | 403.85 | 406.63 | 405.10 | 435.56 | 443.62 |
| GRB131014A TR1 | 2512.86 | 579.87 | 563.85 | 587.36 | 580.37 | 751.59 | 860.20 |
| GRB131014A TR2 | 1068.33 | 704.29 | 621.65 | 678.46 | 664.87 | 786.98 | 778.97 |
| GRB140206B TR1 | 419.23 | 407.09 | 404.95 | 414.78 | 419.56 | 453.20 | 462.64 |
| GRB231129C TR1 | 1960.87 | 728.13 | 653.99 | 679.30 | 679.43 | 802.02 | 798.53 |

- Standard synchrotron slopes alone fail in GRB131014A and GRB231129C, are disfavoured in GRB140206B (p = 0.002) and are acceptable in GRB080916C.
- Adding a blackbody to the free 2SBPL passes the 28.74 threshold in GRB131014A TR2 (82.64) and GRB231129C TR1 (74.14), not in GRB131014A TR1 (16.02), GRB080916C TR1 (7.44) or GRB140206B TR1 (2.14). Neither counts as a detection: in GRB131014A TR2 alpha1 is unconstrained (0.03 +/- 0.10, UNSAFE) and not negative, and in GRB231129C TR1 it is positive (0.33 +/- 0.12). **No episode passes all criteria with two breaks.**
- The rule alpha >= 0 applies to 2SBPL+BB as to BASE+BB (user, 2026-12-28; `src/grb_research/CRITERIA.md`).
- With the hot solutions the temperature hardly depends on the number of breaks: 103.0 +/- 3.6 against 104.5 +/- 4.6 keV (SBPL+BB) in GRB131014A TR2, and 87.4 +/- 2.8 against 92.1 +/- 3.9 keV in GRB231129C TR1.

### Hot 2SBPL+BB fits (2026-12-28)

Fitted by the user from the starting values in `APPROX_2SBPL_BB.md` (`LAT_analysis/hot_two_sbpl_bb.py`). They replace the cool fits as the best 2SBPL+BB fits of these two episodes. Data selection identical to the stored fits; the two starts of each episode agree.

| Episode, files | C-stat | Cool fit | kT [keV] | alpha1 | E_break [keV] | alpha2 | E_peak [keV] | beta | Status |
|---|---|---|---|---|---|---|---|---|---|
| GRB131014A TR2, `_Eb024_BBhot`, `_Eb040_BBhot` | 621.65 | 631.03 | 103.0 +/- 3.6 | 0.030 +/- 0.104 | 24.6 +/- 3.2 | -0.716 +/- 0.040 | 146.4 +/- 3.7 | -2.631 +/- 0.042 | UNSAFE, alpha1 >= 0 |
| GRB231129C TR1, `_Eb032_BBhot`, `_Eb040_BBhot` | 653.99 | 660.55 | 87.4 +/- 2.8 | 0.334 +/- 0.119 | 31.2 +/- 3.3 | -0.581 +/- 0.047 | 138.4 +/- 3.2 | -2.833 +/- 0.060 | SAFE, alpha1 >= 0 |

The break lies near the lower end of the NaI range, and in GRB231129C near the iodine K-edge (33 keV), so it should not be given a physical meaning.

**The sections on single episodes below describe the cool fits** and the stored BASE+BB fits before the change of 2026-12-28, where they concern GRB131014A TR1 and TR2 or GRB231129C TR1.

### Approximate fits

*Superseded for the free 2SBPL plus a blackbody, which has since been fitted in RMFIT in all five episodes. Still the only fits with synchrotron slopes plus a blackbody for TR1 of GRB080916C, GRB131014A and GRB140206B.*

The first attempts at GRB131014A TR1 in RMFIT (user, 2026-12-26) gave either a negative blackbody amplitude or no convergence. Claude then fitted the unfolded points stored in the `.fit` files by least squares (script not kept in the repo). This is approximate: unfolded points depend on the model used, and the chi-square differences are not C-stat differences. It does reproduce the RMFIT parameters of the free 2SBPL and of BAND+BB.

The same method supplied the starting values of the 2SBPL+BB fits of GRB080916C and GRB140206B (Claude, 2026-12-26; script not kept). Against the RMFIT fits of GRB131014A it found the low-temperature solutions (kT 10.8 and 12.8 keV against 12.3 and 13.3), but it overestimated the largest gains and ranked a false solution first for TR2, so it is good for starting values only.

### GRB080916C

#### TR1, free slopes

Starts at E_break = 50, 80, 100 and 200 keV give the same solution (C-stat 411.289 to 411.291, 343 degrees of freedom). Detectors, responses, channels (349) and time intervals are those of the stored fits. Values from the start at 80 keV:

| alpha1 | E_break [keV] | alpha2 | E_peak [keV] | beta | C-stat |
|---|---|---|---|---|---|
| -0.735 +/- 0.044 | 130 +/- 20 | -1.545 +/- 0.084 | 1520 +/- 470 | -2.549 +/- 0.095 | 411.29 |

The errors are RMFIT's symmetric covariance errors. The slopes are 1.5 and 0.5 sigma from -2/3 and -3/2. C-stat is 4.66 above BAND+BB and 6.19 above SBPL+BB for the same number of parameters.

#### TR1, slopes fixed at -0.6667 and -1.5

Files `GRB080916C_TR1_2SBPLsync_Eb*.fit`; starts at 50, 80, 100 and 200 keV agree. E_break 112.2 +/- 5.8 keV, E_peak 1410 +/- 260 keV, beta -2.534 +/- 0.076, C-stat 414.04 for 345 degrees of freedom. Fixing both slopes costs 2.75 in C-stat for two parameters.

The fixed value is -0.6667 for all bursts (proposed by Claude, adopted by the user on 2026-12-26), and it is the default in term 32. With -0.67 instead, C-stat is 413.81: the rounding of -2/3 is worth 0.23 and changes no conclusion.

#### TR1, model comparison

| Model | C-stat | Free parameters | BIC | AIC |
|---|---|---|---|---|
| 2SBPL, slopes fixed | 414.04 | 4 | 437.5 | 422.0 |
| SBPL+BB | 405.10 | 6 | 440.2 | 417.1 |
| BAND+BB | 406.63 | 6 | 441.8 | 418.6 |
| 2SBPL | 411.29 | 6 | 446.4 | 423.3 |
| BAND | 435.56 | 4 | 459.0 | 443.6 |
| SBPL | 443.62 | 4 | 467.0 | 451.6 |

BIC = C-stat + k ln(349), AIC = C-stat + 2k. BIC prefers the fixed-slope 2SBPL by 2.8 over SBPL+BB, AIC prefers SBPL+BB by 4.9: this episode does not decide between a blackbody and a synchrotron break.

The files are the user's second set, saved with the detectors in the order of the stored fits (NaI, NaI, BGO, LAT). Load the LAT file last: RMFIT writes the interval of the first detector to `TIMEBIN` and `TSTART`.

#### TR1, free 2SBPL plus a blackbody

Run by the user on 2026-12-26; 8 free parameters, 341 degrees of freedom, data selection identical to the stored fits (349 channels).

| File | C-stat | Gain over free 2SBPL | kT [keV] | BB amplitude | alpha1 | E_break [keV] | alpha2 | E_peak [keV] | beta | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `_Eb480_BB` | 403.85 | 7.44 | 38.3 +/- 3.6 | (1.92 +/- 0.49)e-5 | -1.000 +/- 0.044 | 560 +/- 195 | -1.95 +/- 0.55 | 558 +/- 3723 | -2.56 +/- 0.18 | UNSAFE |
| `_Eb130_BBhot` | 408.95 | 2.34 | 266 +/- 49 | (3.1 +/- 2.3)e-8 | -0.753 +/- 0.041 | 137 +/- 15 | -1.85 +/- 0.19 | 2927 +/- 2998 | -2.58 +/- 0.22 | UNSAFE |

- Neither passes the 28.74 threshold: no blackbody is required on top of two breaks.
- In the better fit E_break and E_peak coincide, so only one break is left. It is effectively the stored SBPL+BB (405.10, kT 38.9 keV) with two more parameters and a C-stat lower by 1.25. A blackbody or a second break describes this episode; both together are not needed.
- BIC 450.7 and AIC 419.8, both above SBPL+BB (440.2 and 417.1).

With sync slopes there is only the approximate fit, where the best blackbody amplitude is negative (see "Approximate fits").

### GRB131014A

#### TR1, free and fixed slopes

Starts at 80 and 200 keV agree, for free and for fixed slopes. Data selection identical to the stored fits (465 channels).

| 2SBPL | alpha1 | E_break [keV] | alpha2 | E_peak [keV] | beta | C-stat / dof |
|---|---|---|---|---|---|---|
| slopes free | -0.247 +/- 0.013 | 124.3 +/- 3.7 | -1.322 +/- 0.030 | 491 +/- 10 | -2.978 +/- 0.040 | 579.87 / 459 |
| slopes fixed | -0.6667 | 290 +/- 11 | -1.5 | 398 +/- 13 | -2.876 +/- 0.036 | 2512.86 / 461 |

| Model | C-stat | Free parameters | BIC | AIC |
|---|---|---|---|---|
| 2SBPL | 579.87 | 6 | 616.7 | 591.9 |
| BAND+BB | 587.36 | 6 | 624.2 | 599.4 |
| SBPL+BB | 592.02 | 6 | 628.9 | 604.0 |
| one break at -0.6667, plus BB | 627.91 | 5 | 658.6 | 637.9 |
| BAND | 751.59 | 4 | 776.2 | 759.6 |
| SBPL | 860.20 | 4 | 884.8 | 868.2 |
| 2SBPL, slopes fixed | 2512.86 | 4 | 2537.4 | 2520.9 |

Fixing the slopes costs 1933 in C-stat, and the free alpha1 is 31 sigma harder than -2/3: standard synchrotron slopes do not describe this episode. The free 2SBPL is 7.5 below BAND+BB, so the data do not require the blackbody shape itself. The BAND index in BAND+BB (-0.24) is also harder than -2/3, so adding a blackbody does not make the other component consistent with synchrotron.

#### TR2, free and fixed slopes

Starts at 80 and 200 keV agree, for free and for fixed slopes. Data selection identical to the stored fits (465 channels).

| 2SBPL | alpha1 | E_break [keV] | alpha2 | E_peak [keV] | beta | C-stat / dof |
|---|---|---|---|---|---|---|
| slopes free | -0.486 +/- 0.013 | 96.5 +/- 2.5 | -1.715 +/- 0.042 | 273.4 +/- 8.9 | -3.198 +/- 0.085 | 704.29 / 459 |
| slopes fixed | -0.6667 | 128.8 +/- 4.4 | -1.5 | 203.5 +/- 6.6 | -2.740 +/- 0.037 | 1068.33 / 461 |

| Model | C-stat | Free parameters | BIC | AIC |
|---|---|---|---|---|
| BAND+BB | 678.46 | 6 | 715.3 | 690.5 |
| 2SBPL | 704.29 | 6 | 741.1 | 716.3 |
| SBPL+BB (selected by the paper's stepwise rule) | 704.63 | 6 | 741.5 | 716.6 |
| SBPL | 778.97 | 4 | 803.5 | 787.0 |
| BAND | 786.98 | 4 | 811.5 | 795.0 |
| 2SBPL, slopes fixed | 1068.33 | 4 | 1092.9 | 1076.3 |

BAND+BB is 25.8 below the free 2SBPL for the same number of parameters; the 2SBPL and SBPL+BB are equal. The free alpha1 is 14 sigma harder than -2/3.

#### TR1 and TR2, one synchrotron break plus a blackbody

**TR1** (`GRB131014A_TR1_SBPLsync_BB.fit`; fitted with the 2SBPL term, alpha1 = alpha2 = -0.6667 and E_break = 50 keV fixed, so only one break is active): amplitude 0.3745 +/- 0.0057, E_peak 546 +/- 6 keV, beta -2.959 +/- 0.035, BB amplitude (2.82 +/- 0.09)e-4, kT 49.6 +/- 0.5 keV, C-stat 627.91 for 460 degrees of freedom. The blackbody holds 22% of the 10 to 1000 keV energy flux. C-stat is 40.6 above BAND+BB, 35.9 above SBPL+BB and 48.0 above the free 2SBPL, each with one more free parameter (see the correction on smoothness below). The blackbody removes most of the misfit of synchrotron alone but not all of it. Not tested: whether temperature change within the 1.5 s interval, a broadened blackbody or the calibration uncertainty accounts for the rest.

**TR2** (`GRB131014A_TR2_SBPLsync_BB.fit`, same setup as TR1): BB amplitude (1.42 +/- 0.07)e-3, kT 24.5 +/- 0.3 keV, E_peak 244 +/- 3 keV, beta -2.690 +/- 0.031, C-stat 764.31 for 460 degrees of freedom.

**Correction: both `SBPLsync_BB` fits differ from the stored SBPL+BB in two ways, the slope and the smoothness.** They use n2 = 2.69, while the break scale 0.3 of the stored fits corresponds to n2 of about 1.2 for these slopes. The C-stat differences to SBPL+BB (35.9 for TR1, 59.7 for TR2) therefore do not measure the slope alone. From the stored SBPL+BB covariance, fixing only the slope at -0.6667 should give about 705.5 for TR2 (slope -0.695 +/- 0.031, 0.9 sigma away) and very roughly 700 for TR1 (-0.461 +/- 0.020, 10.5 sigma away; the quadratic estimate is unreliable that far out). The clean test is RMFIT's own SBPL (term 4, break scale 0.3) with Index1 fixed at -0.6667, plus a blackbody; it was run afterwards and is the next subsection.

#### TR1 and TR2, slope-only test

Files `GRB131014A_TR*_SBPLsyncL03_BB.fit`: RMFIT's SBPL with Index1 = -0.6667 fixed and break scale 0.3, plus a blackbody; 5 free parameters, 460 degrees of freedom, data selection identical to the stored fits. These are nested in the stored SBPL+BB.

| Episode | C-stat | SBPL+BB (slope free) | Cost of fixing the slope | BAND+BB | kT [keV] | BB share of 10-1000 keV energy flux |
|---|---|---|---|---|---|---|
| TR1 | 719.75 | 592.02 | 127.73 | 587.36 | 52.6 +/- 0.5 | 23% |
| TR2 | 705.07 | 704.63 | 0.44 | 678.46 | 26.5 +/- 0.4 | 13% |

- TR1: synchrotron (-2/3) plus one blackbody is rejected against a free slope, for one parameter. This holds for the break scale 0.3; the sharper n2 = 2.69 gives 627.91, still above every free-slope model.
- TR2: the slope is consistent with -2/3, and BIC (735.8 against 741.5) and AIC (715.1 against 716.6) both prefer the fixed slope over SBPL+BB. This depends on the continuum: BAND+BB fits better by 26.6 and has a slope of -0.487 +/- 0.029, 6.2 sigma harder than -2/3.
- kT over all blackbody models with a BAND or SBPL-type continuum: 41.0 to 52.6 keV (TR1), 24.5 to 29.7 keV (TR2), much wider than the fit errors.

#### TR1 and TR2, free 2SBPL plus a blackbody

Files `GRB131014A_TR1_2SBPL_Eb125_BB.fit`, `GRB131014A_TR2_2SBPL_Eb106_BB.fit`; 8 free parameters, 457 degrees of freedom, data selection identical to the stored fits. These supersede the earlier attempts that did not converge.

| Episode | C-stat | Gain over free 2SBPL | kT [keV] | BB amplitude | alpha1 | BB share of 10-1000 keV energy flux | BIC |
|---|---|---|---|---|---|---|---|
| TR1 | 571.71 | 8.16 | 13.3 +/- 1.6 | (2.3 +/- 1.3)e-3 | -0.12 +/- 0.07 | 0.9% | 620.8 |
| TR2 | 631.03 | 73.26 | 12.3 +/- 0.6 | (7.4 +/- 1.7)e-3 | -0.25 +/- 0.06 | 4.4% | 680.2 |

- TR1: a second start at kT = 150 keV (`GRB131014A_TR1_2SBPL_Eb123_BBhot.fit`) gives a better solution: C-stat 563.85, kT 176 +/- 9 keV, BB amplitude (1.9 +/- 0.6)e-6, E_peak 371 +/- 31 keV, beta -2.74 +/- 0.06, BIC 613.0, AIC 579.9, BB share 20%. Its gain over the free 2SBPL is 16.02, below the 28.74 threshold, so by the paper's criterion TR1 needs no blackbody on top of two breaks. That component peaks near 690 keV and reshapes the main peak; it is not the 41-53 keV blackbody of the other models.
- TR2: above the threshold, and the lowest C-stat and BIC of all models fitted to this episode. The blackbody is cooler and weaker than in BAND+BB and SBPL+BB (27 to 30 keV): with the lower break in the model it describes a different part of the spectrum, close to the 10 keV edge of the NaI range.
- Between these two fits kT does not change, so the cooling seen with BAND or SBPL continua (41-53 keV to 24-30 keV) depends on the continuum model.

#### TR1, sync-slope 2SBPL plus a blackbody (approximate fit only)

GRB131014A TR1, sync slopes: positive blackbody, kT about 50 keV, but E_break runs away above E_peak, so only one break is left and E_break is unconstrained. Fits worse than the free 2SBPL and BAND+BB. Not confirmed in RMFIT and not used in the paper.

### GRB140206B

#### TR1, free and fixed slopes

Starts at 80 and 200 keV agree, for free and for fixed slopes. Data selection identical to the stored fits (351 channels).

| 2SBPL | alpha1 | E_break [keV] | alpha2 | E_peak [keV] | beta | C-stat / dof |
|---|---|---|---|---|---|---|
| slopes free | -0.800 +/- 0.034 | 189 +/- 22 | -1.656 +/- 0.059 | 3070 +/- 640 | -2.91 +/- 0.15 | 407.09 / 345 |
| slopes fixed | -0.6667 | 126.0 +/- 5.5 | -1.5 | 2190 +/- 270 | -2.78 +/- 0.12 | 419.23 / 347 |

| Model | C-stat | Free parameters | BIC | AIC |
|---|---|---|---|---|
| 2SBPL | 407.09 | 6 | 442.3 | 419.1 |
| 2SBPL, slopes fixed | 419.23 | 4 | 442.7 | 427.2 |
| BAND+BB | 414.78 | 6 | 449.9 | 426.8 |
| SBPL+BB | 419.56 | 6 | 454.7 | 431.6 |
| BAND | 453.20 | 4 | 476.6 | 461.2 |
| SBPL | 462.64 | 4 | 486.1 | 470.6 |

The free 2SBPL is 7.69 below BAND+BB in C-stat with the same number of parameters. Its slopes are softer than -2/3 and -3/2 by 4.0 and 2.7 sigma, and fixing them costs 12.14 for two parameters (p = 0.002 from chi-square), so the exact synchrotron slopes are disfavoured. Not tested: how the fixed smoothness n1, n2 affects the slopes, and spectral evolution within the interval.

#### TR1, free 2SBPL plus a blackbody

Run by the user on 2026-12-26; 8 free parameters, 343 degrees of freedom, data selection identical to the stored fits (351 channels).

| File | C-stat | Gain over free 2SBPL | kT [keV] | BB amplitude | alpha1 | E_break [keV] | alpha2 | E_peak [keV] | beta | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| `_Eb380_BB` | 404.95 | 2.14 | 45.3 +/- 6.5 | (8.2 +/- 2.7)e-6 | -0.971 +/- 0.061 | 434 +/- 139 | -1.83 +/- 0.12 | 4040 +/- 1340 | -3.06 +/- 0.21 | SAFE |
| `_Eb180_BBhot` | 405.71 | 1.38 | 202 +/- 87 | (2.8 +/- 4.7)e-8 | -0.798 +/- 0.036 | 171 +/- 28 | -1.69 +/- 0.08 | 4130 +/- 1280 | -3.01 +/- 0.18 | UNSAFE |

- Neither passes the 28.74 threshold: with two breaks the data give no sign of a blackbody.
- The two breaks stay separate in both fits. BIC (451.8 for the better fit) and AIC (420.9) are above those of the free 2SBPL (442.3 and 419.1).

With sync slopes there is only the approximate fit, where the best blackbody amplitude is negative (see "Approximate fits").

### GRB231129C

#### TR1, all models

463 channels, data selection identical to the stored fits.

| Model | C-stat | Free parameters | BIC | AIC | kT [keV] |
|---|---|---|---|---|---|
| 2SBPL+BB, slopes free | 660.55 | 8 | 709.7 | 676.5 | 17.1 +/- 1.1 |
| BAND+BB | 679.30 | 6 | 716.1 | 691.3 | 31.8 +/- 0.8 |
| SBPL+BB (selected by the paper's stepwise rule) | 688.35 | 6 | 725.2 | 700.3 | 31.0 +/- 0.9 |
| 2SBPL+BB, slopes fixed | 699.31 | 6 | 736.1 | 711.3 | 33.3 +/- 0.3 |
| SBPL+BB, Index1 = -0.6667 (`SBPLsyncL03_BB`) | 706.63 | 5 | 737.3 | 716.6 | 34.0 +/- 0.3 |
| 2SBPL, slopes free | 728.13 | 6 | 765.0 | 740.1 | - |
| SBPL | 798.53 | 4 | 823.1 | 806.5 | - |
| BAND | 802.02 | 4 | 826.6 | 810.0 | - |
| 2SBPL, slopes fixed | 1960.87 | 4 | 1985.4 | 1968.9 | - |

- Free 2SBPL (start at 80 keV): alpha1 -0.212 +/- 0.018, E_break 94.9 +/- 2.2 keV, alpha2 -1.673 +/- 0.046, E_peak 248 +/- 7 keV, beta -3.52 +/- 0.10. The start at 200 keV gives the same solution (C-stat 728.13) with E_peak started at 250 keV and beta at -3.5; a first attempt from the default values had stuck at C-stat 2868.44 and was overwritten.
- Adding a blackbody to the free 2SBPL lowers C-stat by 67.58 for two parameters, more than 28.74, and both starts agree. Its continuum has alpha1 = 0.07 +/- 0.13, so it is not a synchrotron spectrum, and the parameters are strongly correlated.
- With both slopes fixed, the fit without a blackbody has E_break (193 keV) above E_peak (174 keV), and the fit with one has them equal within the errors (275 +/- 35 and 307 +/- 17 keV): only one break is effectively present.
- Fixing only the slope of SBPL+BB costs 18.28 for one parameter (free value -0.502 +/- 0.043). Its Index2 is -5.3 +/- 0.4, close to an exponential cutoff.
- The blackbody share of the 10-1000 keV energy flux is 8% (2SBPL+BB, free) to 32% (slopes fixed), so it depends strongly on the continuum.

## Not needed

**2SBPL with synchrotron slopes plus a blackbody** (alpha1 = -0.6667 and alpha2 = -1.5 fixed). Only GRB231129C TR1 has this fit in RMFIT; it is not used in the paper. Decided by the user on 2026-12-27, on Claude's proposal, not to run it for the other four episodes:

- **GRB080916C TR1 and GRB140206B TR1:** the model is nested in the free 2SBPL plus a blackbody, so its C-stat cannot be below 403.85 and 404.95, provided those fits are at the global minimum. The blackbody could then improve the fixed-slope 2SBPL (414.04 and 419.23) by at most 10.2 and 14.3, below the threshold of 28.74.
- **GRB131014A TR1 and TR2:** with free slopes and a blackbody, alpha1 is still -0.258 +/- 0.015 and 0.030 +/- 0.104, about 27 and 7 sigma from -2/3, so a poor fit is expected. This is an inference, not a test.
- **GRB231129C TR1:** the fit is worse than the free 2SBPL plus a blackbody by 45.32 for two fewer parameters, and its two breaks are equal within the errors.

## Not done

None of these is needed for the statements now in the paper.

- **$T_{90}$ and excess episodes.** Left out because they overlap the fitted episodes; sections 4.3 and 6.1 say so.
- **Simulations** to calibrate the C-stat differences between the non-nested models. Section 7 lists this as future work.
- **Effect of the fixed smoothness** $n_1$, $n_2$ on the slopes (see "Judgement calls"). It matters most for GRB140206B TR1, where the synchrotron slopes are disfavoured at p = 0.002 only.
- **Log parsers.** Those in `src/grb_research` do not know this term, so its results must not go into `results.json`. The fits are read by `two_sbpl_results.py` instead.
