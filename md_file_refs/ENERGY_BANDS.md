# Energy bands used in this project

*Updated 2026-11-26: section 3 (band sensitivity check) and section 5 (full-spectrum opacity limits).*

Reference list of every energy range the analysis and the paper use: where it is set, what it is used for, why it was chosen, and who decided. Compiled 2026-11-25 from the per-folder method notes, `VERIFY.md`, `HANDOFF.md`, the code constants and the paper source. Where a note does not record a reason, this file says so rather than guessing. Energies are **observer frame** unless marked "rest".

There are three different "bolometric" bands in play, and they are easy to mix up:

| Band | Used for |
|---|---|
| 1 keV – 10 MeV | $f_\text{BB}$, Pe'er radius and Γ (Phases 1–2), $E_\text{iso}$ / Amati (rest frame) |
| 10 keV – 10 GeV | Phase 6: stage 1 fluxes, stage 2 $L_\gamma$ |
| 8 keV – 40 MeV | the fluence table only |

---

## 1. Data ranges (given by the instruments, not chosen)

| Range | Where | Source / note |
|---|---|---|
| NaI 10 – 900 keV | the RMFIT spectral fits | paper section 3, first paragraph of data selection. 10 keV is the NaI fit floor |
| BGO 250 keV – 40 MeV | the RMFIT spectral fits | paper section 3 |
| LAT 100 MeV – 100 GeV | `LAT_analysis` (selection `e_min: 100`, `e_max: 100000` MeV in each episode's `LAT_config.yaml`); fluxes quoted over 0.1 – 100 GeV | `LAT_analysis.md`. Photon energies are in **MeV**, not keV (BUG-18) |
| GBM nominal 8 keV – 40 MeV | introduction; the paper's own "bright" selection criterion | paper section 1. This is the instrument range, not the fit range |

## 2. Light-curve band

| Band | Where | Rationale | Decided by |
|---|---|---|---|
| **10 – 400 keV**, NaI detectors summed, background-subtracted | the light curves used for episode boundaries (Bayesian blocks) and for the Norris pulse fits for $t_v$ (`variability_analysis/`) | the paper states the episode boundaries come from the light-curve structure in 10–400 keV. Bukhari et al. (2022) also fit their pulse in 10–400 keV (`HANDOFF.md` §6b). The notes do not give a separate reason for using it for the Norris fits | project convention, not a recorded single decision |

## 3. Bolometric bands for the Phase 1–2 and Amati quantities

| Band | Where set | Used for | Rationale | Decided by |
|---|---|---|---|---|
| **1 keV – 10 MeV**, observer frame | `E_MIN_KEV, E_MAX_KEV = 1.0, 1.0e4` in `bb_flux_fraction.py` and `pe_er_photosphere.py` | $f_\text{BB}$ and the Pe'er $r_0$, Γ, $r_\text{ph}$ | Pe'er's $F_\text{BB}$ is bolometric, and a band-limited flux would silently break his $\mathcal{R}$ (it needs the all-frequency blackbody flux). Matches the bolometric band used for fluence and $E_\text{iso}$. The band holds at least 99.9997% of the blackbody (`bb_fraction_captured_in_band`, checked at run time). **Rejected:** the GBM band 8 keV – 40 MeV (instrument-defined, no physical meaning, not what Pe'er assumes); integrating 0 to ∞ (a pure power law diverges) | Claude, from Pe'er's definition (`bb_fraction.md` §2.1) |
| **1 keV – 10 MeV**, rest frame | `E_MIN_KEV_REST, E_MAX_KEV_REST = 1.0, 1.0e4` in `bb_flux_fraction.py`; `bol_min=0.0, bol_max=4.0` (log10 keV) in `mc_e_iso_sampler` | $f_\text{BB}^\text{rest}$; $S_\text{bol}$ and $E_\text{iso}$ for the Amati relation | for $f_\text{BB}^\text{rest}$: a fixed observer-frame band is a different rest-frame band for each burst, so cross-burst comparison needs a rest-frame band as well (`bb_fraction.md` §2.2b). For $E_\text{iso}$: the usual bolometric rest-frame convention (Bloom 2001), and it is the band of Fana Dirirsa (2019) for the Amati relation. The shift to observed energies is the factor $(1+z)$ | $f_\text{BB}^\text{rest}$: user, 2026-08-31. $E_\text{iso}$: attribution not recorded in the code (`amati_relationship.md`) |
| 1 keV – 10 GeV, observer frame (sensitivity only) | `E_MAX_WIDE_KEV = 1.0e7` in `bb_fraction_sensitivity.py` | the band check on $f_\text{BB}$ quoted in paper sections 5.5 and 5.6 | shows how much $f_\text{BB}$ depends on the band of the total flux: at best fit it is lower by 17–33% (GRB080916C), 13–14% (GRB140206B), 1.0–3.1% (GRB131014A) and at most 0.3% (GRB231129C). The 1 keV – 10 MeV method band is unchanged (user) | upper limit chosen by Claude, to match Phase 6 (`bb_fraction.md`, 2026-11-26) |

## 4. Fluence band

| Band | Where set | Used for | Rationale | Decided by |
|---|---|---|---|---|
| **8 keV – 40 MeV** | `E_MIN_KEV = 8.0`, `E_MAX_KEV = 40_000.0` in `fluence/grb_fluence.py` | `tab:fluence`, the "bright" criterion of the sample | it matches the paper's own stated selection criterion ("high GBM fluence, ensuring well-constrained spectral fits across the full 8 keV – 40 MeV range"). The calculator's default band (10 keV – 1 MeV) was wrong for this purpose | Claude, fixing a bug found 2026-09-01; the user confirmed the full-scope fix |

## 5. Γ_min (Lithwick & Sari) inputs

| Quantity | Where set | Rationale | Decided by |
|---|---|---|---|
| **Photon flux above the target energy $E_\star$**, up to $10^9$ keV plus a power-law tail | `FLUX_GRID_KEV = np.logspace(0, 9, 4000)` (keV) in `lorentz_factor.py` | since 2026-11-26 the tabulated limits integrate the fitted continuum, blackbody excluded, above $E_\text{an}$ (Limit A) or $E_\text{self}$ (Limit B) (`lorentz_factor.md` §20) | switch: user; grid, Limit B and blackbody exclusion: Claude |
| **1 MeV** (a point, not a band), closed forms only | `f_1` in `lorentz_factor.py` | the closed forms of Lithwick & Sari use the continuum photon flux at 1 MeV, blackbody excluded; they are now kept for comparison only | the source paper's formula |
| **E $\!_\text{max}$ = highest-energy LAT photon with association probability $P>0.9$**, in MeV | `LAT_analysis/lat_photons.csv` | an insecure association would inflate the bound | the project |
| **$>1$ GeV floor** on GRB080916C's episode set | `PHOTON_E_MIN_MEV = 1000.0` in `lorentz_factor.py` | the burst has only 14 photons above 1 GeV, in two clusters, so episodes without one are dropped from the Limit A/B tables; EX0 and TR1 are exempted so the thermal-vs-limit comparison survives. Full reasoning in `lorentz_factor.md` §12 | added 2026-09-27 (`lorentz_factor.md` §12) |

## 6. Phase 6, stage 1 (Gao & Zhang inversion)

| Band | Where set | Rationale | Decided by |
|---|---|---|---|
| **10 keV – 10 GeV**, observer frame | `E_MIN_KEV, E_MAX_KEV = 10.0, 1.0e7` in `gao_zhang_inversion.py` (for $F_\text{BB}$ and $F^\text{ob}$); the pure-fireball $r_0$ threshold is recomputed in this band (`compute_pure_fireball_anchors`) | the same band as the stage 2 $L_\gamma$. The 1 keV – 10 MeV band holds 97–100% of the 1 keV – 10 GeV flux for GRB131014A and GRB231129C, but only 78–92% for GRB140206B and 54–83% for GRB080916C, so the choice mostly affects the LAT-covered bursts: GRB080916C's $1+\sigma_0$ at $r_0=10^8$ cm rose by about 20–50%, the others by 16% or less. **Rejected:** keeping 1 keV – 10 MeV inherited from Phase 2 (stage 1 would then use Pe'er's inputs but not stage 2's band); widening Phases 1–2 as well (it would change the published $f_\text{BB}$, $r_\text{ph}$ and Γ) | user, 2026-10-25 ("stage 1 only, anchor recomputed") |

Consequence recorded in the paper (section 5.7): the temperature and fluxes entering the inversion are not those of `tab:photospheric`, and the thresholds lie below the Phase 2 $r_0$ by $f_\gamma^{3/2}\approx0.35$ and by a further factor of about 0.7–1 from this band change (0.73, 0.97, 0.80, 1.01 for GRB080916C, GRB131014A, GRB140206B, GRB231129C).

## 7. Phase 6, stage 2 (Zhang & Pe'er suppression bound)

| Band | Where set | Rationale | Decided by |
|---|---|---|---|
| **$L_\gamma$: 10 keV – 10 GeV**, observer frame (primary) | `L_BANDS["zp09"] = ("observer", 10.0, 1.0e7)` in `zhang_peer_suppression.py` | reproduces Zhang & Pe'er's epoch-b numbers with the project's pipeline: $kT_\text{max}$ 53 against 50 keV, $\eta_*$ 866 against 850, σ 22 against about 20. The joint GBM+LAT fits constrain the 10 MeV – 10 GeV part only partly, and between about 40 and 100 MeV neither instrument constrains the spectrum | Claude, from the epoch-b evidence; primary band confirmed by the user, 2026-10-25 |
| $L_\gamma$: rest frame 1 – 10⁴ keV (sensitivity) | `L_BANDS["rest_1_1e4"]` | the Amati $E_\text{iso}$ band. Rejected as primary: it comes out about 2–2.5 times low on the epoch-b reproduction. Since $1+\sigma_\text{min}\propto L_\gamma$ exactly, the paper gives it as one sentence (the rest-frame values are 0.35–1.8 times the primary ones, per episode and $z$; corrected 2026-11-26, `BUGS.md` OBS-15) instead of extra table rows | the rows are kept in the CSV |
| $L_\gamma$: observer 8 keV – 40 MeV (not used) | — | also reproduces $kT_\text{max}$ and $\eta_*$ but gives σ = 15.9; it is the data-bounded alternative | not chosen |
| **Test band: 10 keV – 10 MeV** (`"fit"`, primary) | `COMPARISON_BANDS["fit"] = (10.0, 1.0e4)` | the band over which the suppressed blackbody must stay at or below the best-fit spectrum. The code comment calls it "the GBM fit band", which fits the NaI fit floor of 10 keV. The upper edge does not matter (a blackbody is exponentially suppressed there); the lower edge does. Zhang & Pe'er give no band | Claude; the 10 keV lower edge confirmed by the user, 2026-10-25 (8 keV rejected) |
| Test band: 1 keV – 10 MeV (`"extrapolated"`, sensitivity) | `COMPARISON_BANDS["extrapolated"] = (1.0, 1.0e4)` | the Band extrapolation down to 1 keV; up to 39 times different from the fit band for the band-limited rows | sensitivity column |

## 8. Robustness check (not in the paper)

| Range | Where | What |
|---|---|---|
| NaI lower threshold raised from 10 keV to **40 keV** (fit band 40 – 900 keV) | `gbm_only_refit/gbm_only_refit_3way.py` (`results.json` key `GRB131014215GBM40keV`) | tests whether the BB detections are an artefact of the low-energy NaI band (iodine K-edge near 33 keV). BB is still required in every episode ($\Delta C=49$–241 against 28.74), but $kT_\text{BB}$ shifts up by 2–18%. The user kept this out of the paper (2026-09-06) |

## 9. Defaults and numerical grids

| Setting | Where | Note |
|---|---|---|
| **10 keV – 10 GeV** default model band, `e_range=(1, 7)` in log10 keV | `mc_spectra_sampler` / `SpectralModels` in `src/grb_research/`; used by the butterfly plots | **no rationale recorded** |
| `det_min=1.0, det_max=7.0` (the same 10 keV – 10 GeV) as the "detector band" in the k-correction | `mc_e_iso_sampler` | not GBM's detection band (`BUGS.md` OBS-05). Harmless while $S_\text{obs}$ is model-anchored, because the detector term cancels exactly; wrong the moment a measured catalogue fluence is substituted |
| `N_GRID = 1_000` integration points | `grb_constants.py` | convergence-tested over **both** the 1 keV – 10 MeV and the 10 keV – 10 GeV bands against a 50 000-point ground truth: worst relative error 3.7e-8 |

---

## Open or inconsistent points

1. Stage 1 uses 10 keV – 10 GeV while Phases 1–2 use 1 keV – 10 MeV. The paper says so in section 5.7.
2. The stage 2 test-band edge (10 keV) differs from the fluence band edge (8 keV). The method note flags it and the user chose 10 keV.
3. The default plotting band and the k-correction detector band have no recorded rationale.
4. The Amati band's attribution in code is not recorded. The convention is Bloom (2001) / Fana Dirirsa (2019), 1 keV – $10^4$ keV rest frame.
