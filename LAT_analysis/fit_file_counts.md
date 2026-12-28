# Counts recovered from the RMFIT `.fit` files

Written 2026-12-27 by Claude, at the user's request. Diagnostic work for `md_file_refs/SUBMISSION_TO_DO.md` A1 to A3. It is not in the runner registry and feeds no paper number.

| File | What it does |
|---|---|
| `fit_file_counts.py` | Recovers counts, builds the approximate response, fits models |
| `lat_counts_check.py` | Observed against predicted LAT counts, all 26 episodes |
| `approx_refit.py` | Blind test, then SBPL+PL and Band+PL for GRB231129C T90 |
| `threshold_simulation.py` | Null distribution of the blackbody gain, GRB080916C TR1 |
| `hot_blackbody_search.py` | Second, hotter blackbody minimum: search in all episodes with a selected blackbody (to-do A4). Results: `codes-for-paper/hot_blackbody/hot_blackbody.md` |
| `hot_starting_points.py` | RMFIT starting values for the hot fits of GRB231129C and GRB131014A (SBPL+BB, BAND+BB, CPL+BB). Writes `codes-for-paper/hot_blackbody/APPROX.md`, or `APPROX_GBMONLY.md` for GRB131014A with the argument `gbm` |
| `hot_pl_bb_check.py` | Whether a hot +PL+BB fit could change a selected model of GRB231129C or GRB131014A. Writes `codes-for-paper/hot_blackbody/APPROX_PLBB.md` |
| `rmfit_checks/` | RMFIT fits made by the user to confirm these results; not part of `results.json` |

## Method

**Counts.** With $n$ observed, $b$ background and $s$ predicted source counts in a channel, the stored columns satisfy `PHTCNTS/PHTMODL` $=(n-b)/s$ and `PHTERRS/PHTMODL` $=\sqrt{s+b}/s$. This was inferred from the files, not read from RMFIT documentation. $n$ and $b$ are common to all models of an interval, so three or more models determine them.

**Response.** The files hold no response matrix. Folding is approximated as diagonal (scaled to a reference model) plus the smallest smooth correction that reproduces the predicted counts of every fitted model. It is reliable only for spectra close to those models.

**Fits.** Castor C-stat with a known background, minimised by damped Fisher scoring.

## Validation

- The recovered LAT counts equal the LAT event numbers to within 0.1 in 23 of 26 episodes. The others: GRB080916C T90 258.7 against 254 and TR3 121.1 against 118, GRB140206B TR5 5.4 against 5. In GRB140206B TR5 a solution with whole counts gives 3, so that episode is poorly determined. Not explained.
- $n-b$ agrees between models to about 1 part in $10^{7}$ (GRB231129C T90, GRB080916C TR1).
- The number of channels matches RMFIT: 469 (463 + 6 parameters) and 349.
- Blind test, each model left out of the response and refitted: within 2.5 units of the C-stat from the recovered counts for GRB231129C T90 and 1.5 for GRB080916C TR1.
- **RMFIT confirmation:** SBPL+PL for GRB231129C T90. Predicted C-stat 875 to 877, RMFIT 876.12. Predicted blackbody gain 118.9, RMFIT 120.34.

## Limits

- Absolute C-stats are below RMFIT by 10 to 12 (GRB231129C T90) and 29 to 31 (GRB080916C TR1), CPL+BB and SBPL+PL+BB included. Likely cause, not proven: the stored GBM errors include the background variance, so $b$ and $n$ come out slightly high. Differences between models are affected by 1 to 2 units.
- Only two intervals have been tested for refitting. Repeat the blind test before using another.

## Results

- **A1.** The selected models of GRB131014A and GRB231129C underpredict the LAT counts (GRB231129C T90: 0.10 against 11 with the cool fit, 1.5 with the hot fit selected since 2026-12-28). Models with an extra power law match them.
- **A2.** In GRB231129C T90 a power law does not replace the blackbody (gain 120.34, RMFIT).
- **A3.** GRB080916C TR1, 20,000 spectra simulated from the best Band fit, without a blackbody (run by the user on another computer, 2026-12-27; `threshold_simulation.csv`). None reaches 28.74; the largest gain is 24.9.

| $\Delta C$ at least | Found | Expected, $\chi^2(2)$ | Ratio (95% range) |
|---|---|---|---|
| 6 | 1531 | 996 | 1.5 (1.5–1.6) |
| 9.21 | 324 | 200 | 1.6 (1.4–1.8) |
| 11.83 | 72 | 54 | 1.3 (1.0–1.7) |
| 13.82 | 26 | 20 | 1.3 (0.8–1.9) |
| 20 | 4 | 0.9 | 4.4 (1.2–11) |
| 28.74 | 0 | 0.01 | – |

  $\chi^2(2)$ is slightly optimistic. If the factor of about 1.6 holds out to $\Delta C=28.93$, TR1 is at $4.9\sigma$; with a factor of 5, $4.7\sigma$. Both are extrapolations: zero of 20,000 alone gives better than about $3.8\sigma$ (95%). The four spectra above 20 may be chance or a heavier tail. One interval only; it says nothing about a blackbody against a second break.

## Repeating the simulation

Needs `LAT_analysis/fit_file_counts.py`, `LAT_analysis/threshold_simulation.py`, `results.json`, `src/` and `GRB080916009/`. From the repo root:

```bash
PYTHONPATH=src .venv/bin/python LAT_analysis/threshold_simulation.py 500   # trial, writes nothing
PYTHONPATH=src .venv/bin/python LAT_analysis/threshold_simulation.py       # 100,000 spectra, writes both CSVs
```

It uses all but two of the CPUs. The first line printed should be a gain of 27.46 at 39.8 keV for the real data.

- `threshold_simulation.csv` is the summary; `threshold_simulation_gains.csv` holds the gain and $kT$ of every spectrum, so that the tail can be studied without a new run.
- **100,000 spectra, run by the user on 2026-12-28 (`bee4cf5`); this replaces the numbers of A3 above, which are those of 20,000.** None reaches 28.74; the largest gain is still 24.9. Frequency relative to $\chi^2(2)$, with 95% intervals: 1.57 (1.50 to 1.65) at 9.21, 1.46 (1.24 to 1.72) at 13.82, 1.31 (0.95 to 1.76) at 16, 2.1 (1.3 to 3.2; 21 spectra) at 18.42, 2.2 (1.1 to 4.1; 10 spectra) at 20.
- Exponential fits to the tail above 8, 10, 12, 14 and 16 give 4.9, 5.0, 5.0, 4.9 and $4.6\sigma$ at 28.93 (extrapolated). The real data have a gain of 27.46 with this response; at that value a factor of 1.6 to 2.2 gives about 4.7 to $4.8\sigma$.
- The first 20,000 rows reproduce the old summary at all 13 thresholds. One spectrum has no $kT$, because the blackbody gives no gain there.
- The seeds are assigned in order, so the first 20,000 spectra are the same: the longer run replaces the old one and must not be added to it. The summary of 20,000 can be checked against the first 20,000 rows.
- If none of 100,000 reaches the threshold, that alone gives better than about $4.2\sigma$ (95%). A direct test of $5\sigma$ needs about 5 million spectra.

## Decisions

- *User, 2026-12-27:* no BASE+PL comparison across the sample, and no refit with another pivot; the paper is not about the high-energy component.
- *User, 2026-12-27:* one SBPL+PL fit of GRB231129C T90, for confirmation.
- *Claude, simulation settings:* null model Band (the selected base), blackbody amplitude at least zero, $kT$ from 10 keV (the paper's rule) to 300 keV, SAFE not required.
