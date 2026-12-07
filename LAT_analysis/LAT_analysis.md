# LAT analysis — method notes

Companion to `txt_to_csv.py` and `csv_to_latex.py`. Written 2026-08-21 while closing `BUGS.md` OBS-08.

Unlike the `codes-for-paper/<topic>/` folders, this one holds no physics. It is a **data-plumbing layer**: it turns the per-episode gtburst/gtlike output into one machine-readable table that both the paper's LAT appendix and the $\gamma\gamma$-opacity calculation read from.

## 1. What the code computes

Nothing derived — it *transcribes*. For each episode directory it reads two files gtburst/gtlike leave behind:

| File                      | Fields taken                                                                     |
|---------------------------|----------------------------------------------------------------------------------|
| `*_analysis_result_*.txt` | `# of Events`, `# of P > 0.9`, `P > 0.9 Max (E) MeV`, `Arrival Time (s)`, `TS`   |
| `*_fit_results_*.txt`     | `Index`, `Index Error`, `Flux (0.1 - 100.0) GeV`, `Flux Error (0.1 - 100.0) GeV` |

and writes `lat_photons.csv`, one row per (GRB, episode). `csv_to_latex.py` renders that CSV as the appendix table `tab:burst_table`.

## 2. The problem this solves

`lorentz_factor.py` previously carried a hand-transcribed `LAT_PHOTONS` dictionary, copied from `appendices/appendix_LAT_info.tex`, because the LaTeX table was the only place the photon energies existed. That is the exact failure mode of BUG-10, where the hand-typed $E_\text{iso}$ table drifted until it matched no code state at all — and here the risk ran in reverse: edit the appendix and the code would silently keep the stale numbers.

Both consumers now read `lat_photons.csv`, so the table and the code cannot disagree.

**Verified before switching over.** All 26 episodes were cross-checked, twice: once by matching each hardcoded `(E_max, t_arr)` pair back to a source directory, and once by mapping every directory to its episode label and comparing against the code. Zero mismatches — the transcription had been faithful. Switching to the CSV changed $\Gamma_\text{min}$ by at most $2.9\times10^{-6}$ relative, and no rounded value moved, because the CSV carries full source precision (`301.204`) where the hand copy carried the appendix's rounded value (`301.20`).

## 3. Judgement calls

- **Units are MeV, not keV** *(settled jointly; user confirmed the LAT threshold)*. The source field is named `P > 0.9 Max (E) MeV`, the smallest values in the sample (117.7, 122.9, 194.5) sit just above the 100 MeV LAT selection floor, and the user confirmed their LAT analysis starts at >100 MeV. Read as keV they would fall three orders of magnitude below the LAT band. This overturned BUG-16, which had "corrected" the appendix header from MeV to keV on the strength of an arithmetic slip. See BUG-18 — the consequence was a factor 3.4–4.5 error in $\Gamma_\text{min}$.
- **Episode labels come from `results.json`, never from directory names** *(proposed by Claude)*. `txt_to_csv.py` matches each directory's interval bounds against the interval strings in `results.json` and takes the label from `grb_research`'s own parser. Deriving labels from directory names is wrong: `Ep5A` is `EX1` for GRB080916C, not `EX4`. Bounds are compared with a $10^{-6}$ s tolerance because directory names strip trailing zeros (`1.28` vs `1.280`). See `CLAUDE.md`, "Episode naming".
- **The `TS < 25` footnote rule is derived, not listed** *(proposed by Claude)*. Both scripts apply the same `TS_SECURE_DETECTION = 25.0` threshold rather than carrying a hardcoded list of weak episodes. `lorentz_factor.py`'s former hardcoded `LOW_SIGNIFICANCE` set is gone; it matched the derived set exactly.
- **Flux upper limits stay hand-supplied** *(settled reluctantly; see §5)*.
- **Uniform decimal places** *(proposed by Claude)*. The hand-maintained table mixed 2 and 3 decimals on photon energy (`753.113` in the time-integrated block, `753.11` in the time-resolved one — the same photon) and mixed `1.28` with `1.280` on interval bounds. The generator uses 2 dp for energy and 3 dp for times and TS throughout. Note this is *not* the `decimals_for()` rule from the other `csv_to_latex.py` scripts, which sizes decimals to the smallest error in the column — these columns have no error bars, so there is nothing to size against.

## 4. Conventions that could have gone another way

- **Energy band** is the LAT selection band of the analysis itself, 100 MeV – 100 GeV (`e_min: 100`, `e_max: 100000` in the per-episode `LAT_config.yaml`), and fluxes are quoted over 0.1–100 GeV. Observer frame throughout; no redshift correction is applied anywhere in this layer.
- **"Photon energy" is the highest-energy event with association probability $P > 0.9$**, not the highest-energy event outright. This is what `\Gamma_{\min}$ needs — an insecure association would inflate the bound.
- **No Monte Carlo, no cosmology, hence no `n_samples`/`seed`/`H0`/`Om0` columns.** `CLAUDE.md`'s CSV standard requires those for MC-derived quantities; every number here is read straight from a file, so there is nothing to seed and no cosmology assumed. Units are still baked into the column names as the standard requires.

## 5. Known limitations

- **The `\pFlux` upper limits in the appendix footnotes are not derivable from this directory.** They are 95% profile-likelihood limits from gtlike's `UpperLimits`, whose output is not among the files here. They sit 1–8% above (`Flux` + 2$\sigma$), so they cannot be reconstructed from the fit results either. They live in `FLUX_UPPER_LIMITS` in `csv_to_latex.py`, keyed on `(GRB, episode)`, and the generator **raises** if that dict and the derived `TS < 25` set ever disagree — so the failure mode is a crash, not a wrong number. This is the one remaining hand-maintained input; adding the `UpperLimits` output to each episode directory would close it.
- **`GRB_DIRECTORIES` is an explicit map** rather than a pattern, because three directories are named for the Fermi trigger id (`018__GRB080916009`) and one for the paper burst (`GRB231129C`). Renaming that directory would let the map be derived.
- **The copy into `GRBResearchPaper/tex_files/generated/` is manual**, as for the Amati and photospheric tables — the two repos are independent (BUG-10).
- **The four `lat_analysis_<start>_<stop>.tex` files** this directory used to emit are superseded by `lat_info_table.tex`. They were also stale: each was missing its `Ep0` (time-integrated) row, because those directories were added after the last run.

## 6. Status check, 2026-10-20 (documentation sweep)

Re-verified against the files on disk; nothing above needed changing, but three facts have moved since this note was written.

- **`lat_photons.csv` has 26 rows** (GRB080916C 8, GRB131014A 5, GRB140206B 8, GRB231129C 5), unchanged since 2026-08-27. The derived `TS < 25` set is exactly the five episodes keyed in `FLUX_UPPER_LIMITS` (GRB080916C TR5; GRB140206B TR5, TR6; GRB231129C EX0, TR1), so the generator's consistency assertion still passes by construction.
- **`lat_photons.csv` now has more consumers than the two named in §2.** Besides `lorentz_factor.py` (and, through it, the Limit A / B sweeps) and the appendix table, it is read by `codes-for-paper/variability_analysis/shared_utilities.py` and the per-burst `GRB*/_common.py` helpers there, and by `codes-for-paper/beta_lat_consistency/beta_lat_consistency.py`. A change to this CSV therefore propagates into the Norris photon-to-pulse assignment as well as into $\Gamma_\text{min}$.
- **The legacy `lat_analysis_<start>_<stop>.tex` files are still physically present** in the three trigger-id directories (one each, e.g. `018__GRB080916009/lat_analysis_1.280_64.256.tex`); §5 says they are superseded by `lat_info_table.tex`, which remains true, but they were not deleted. `lat_info_table.tex` carries the `% AUTO-GENERATED by LAT_analysis/csv_to_latex.py` header the project requires.

## 7. Joint-fit LAT residual check, `lat_residual_check.py` (2026-12-07)

A diagnostic script, not part of the pipeline: it feeds no table, figure or paper number and is not in `runner_registry.yaml`. Written by Claude at the user's request while closing section 3 of `md_file_refs/REVIEW_FINDINGS.md`.

**What it computes.** For each episode's selected model (`codes-for-paper/best_names.txt`) it opens the joint GBM+LAT RMFIT `.fit` file and reads the LAT detector row: the fitted channel range (`FITCHAN`), the channel edges (`E_EDGES`, keV), the deconvolved photon spectrum (`PHTCNTS`) and the model (`PHTMODL`), both in photon cm$^{-2}$ s$^{-1}$ keV$^{-1}$. The main output is `data_over_model_fitband` $=\sum \mathrm{PHTCNTS}\,\Delta E / \sum \mathrm{PHTMODL}\,\Delta E$ over the fitted LAT channels only, i.e. a residual of the joint fit in its own LAT channels. Two further columns compare the `gtlike` flux from `lat_photons.csv` with the joint model. They are kept for the record only, because the two come from different models.

**Facts it established.**
- Every joint fit uses LAT channels from 100 MeV up to an episode-specific edge (the bin edge above the highest photon), never 100 GeV: GRB080916C 316 MeV–31.6 GeV, GRB131014A 1.26 GeV, GRB140206B 126–794 MeV, GRB231129C 200–794 MeV. All models of one episode share the edge. The user chose this when fitting.
- The `gtlike` flux in this folder is a LAT-only PowerLaw2 fit. All 26 `*_fit_results_*.txt` files have `E_min` 100 MeV and `E_max` 100 GeV, and the quoted `Flux (0.1 - 100.0) GeV` equals the fitted `Integral` ($\times10^{-3}$) within 1%.
- Data/model in the fitted LAT channels is about 0.3–1.6 for GRB080916C and GRB140206B, 4–12 for GRB131014A, about 8 for GRB231129C EX1/TR2 and about $2\times10^{4}$ for GRB231129C T90. The selected models of the last two bursts have soft high-energy slopes (−2.8 to −4.4).

**Decisions.** *User, 2026-12-07:* a LAT-only fit used to prepare the LAT data is not compared with a joint GBM+LAT fit made with other models; the referee-review finding built on that comparison is withdrawn and there is no refit. The residual check itself is logged as deferred in `REVIEW_FINDINGS.md` section 3.

**Limitations.** Deconvolved points depend on the model. The clean version needs observed against predicted LAT counts and the LAT share of the C-stat, from the original count spectra and responses, which are not in this folder. The extrapolation above the fitted edge uses the model's own log-log slope over the LAT channels; it is skipped for single-channel LAT fits (GRB140206B TR2, 100–126 MeV). Above the edge the model holds under 1% of its 0.1–100 GeV flux for GRB131014A and GRB231129C, so the extrapolation hardly matters there.

Run from the repo root: `PYTHONPATH=src .venv/bin/python LAT_analysis/lat_residual_check.py` (prints a table, writes nothing).
