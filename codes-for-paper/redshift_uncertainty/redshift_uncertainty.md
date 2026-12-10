# Redshift uncertainty of GRB080916C — `redshift_uncertainty_080916c.py`

Written 2026-12-10. Closes the one open item of `md_file_refs/REVIEW_FINDINGS.md` section 1 (the redshift uncertainty was not propagated and the paper gave no size for it).

## What it computes

GRB080916C's redshift is photometric, $z=4.35\pm0.15$ (Greiner et al. 2009, GROND). Every pipeline script evaluates its quantities at $z=4.35$. The script gives, for each quantity and episode, the fractional change when $z$ moves to $4.20$ and $4.50$, beside the statistical $1\sigma$ error already in the committed CSV:

$$\Delta_\pm=\frac{Q(z\pm\sigma_z)}{Q(z)}-1,\qquad \sigma_z=0.15,\ z=4.35 .$$

| Quantity | Computed with | Episodes |
|---|---|---|
| $E_\text{iso}$ | `mc_e_iso_sampler(method=2)` with the best-fit parameters as the one "sample", the same call as `amati_helpers.py` | all 8 |
| $f_\text{BB}$, rest frame | `split_energy_flux` on the rest-frame band shifted to observed energies, as in `bb_flux_fraction.py` | T90, EX0, TR1 |
| $\Gamma$, $r_0$, $r_\text{ph}$ (thermal) | `evaluate_at_redshift` of `pe_er_photosphere.py` (Pe'er et al. 2007, $Y=1$) | T90, EX0, TR1 |
| $\Gamma_\text{min}$, Limits A and B | `compute_gamma_min_full` of `lorentz_factor.py`, with $E_\text{max}$, $t_v$ and $\alpha$ read from the committed `lorentz_results*.csv` | the five episodes of those tables |
| thermal $\Gamma$ over each limit | ratio of the two rows above | T90, EX0, TR1 |

Output: `redshift_uncertainty_080916c.csv` (36 rows; shifts, the three values, the committed median and the statistical error as a percentage). One column, `nominal_vs_committed_pct`, gives the script's value at $z=4.35$ against the committed median.

## Judgement calls

- **Best-fit parameters, no Monte Carlo** (Claude's proposal, user chose the option to quote the size with a script, 2026-12-10). The redshift enters each quantity only through $d_L$ and $(1+z)$ factors and nothing is refit, so the shift at the best-fit point is what the question asks for. It needs no draws, hence no seed and no seed-registry row; the script passes `mc_e_iso_sampler` a generator built the usual way because the argument is required, and the draw count is zero (checked: two different generators give an identical $E_\text{iso}$).
- **Symmetric $\pm0.15$**, as quoted by Greiner et al.; the shifts of the two sides agree to within 0.1 percentage points, so nothing is lost by taking the larger.
- **Episode selection and $t_v$ are read from the committed `lorentz_results*.csv`**, not re-derived, so this script cannot disagree with the tables about which episodes or timescales are used. $t_v$ and $E_\text{max}$ are observer-frame and do not change with $z$.
- **Cross-folder imports by `sys.path`**, following `reconcile_tv.py` and `norris_fit_plot.py`, rather than copying the functions: the point of the script is to use the pipeline's own code, and a copy could drift from it.
- **Not included:** the intrinsic peak energy $E_{i,p}=E_p(1+z)$ of the Amati relation shifts by $\pm2.8\%$ exactly (the factor $(1+z)$), so it is quoted from this formula, not computed; the outflow-composition stages (stage 1 inversion and stage 2 bound) were not run, because they are not in the list the review asked for.

## Result

Largest shift over the episodes, against the range of the statistical errors of the same quantity (percent):

| Quantity | Shift | Statistical error |
|---|---|---|
| $E_\text{iso}$ | 4.2–4.8 | 2.0–7.5 |
| thermal $\Gamma$ | 2.4 | 1.7–3.6 |
| $\Gamma_\text{min}$, Limit A | 2.2–2.4 | 0.4–4.6 |
| $\Gamma_\text{min}$, Limit B | 2.2–2.3 | 1.1–5.7 |
| $r_0$ | 1.5 | 21–28 |
| $f_\text{BB}$, rest frame | 0.9–1.2 | 14–20 |
| $r_\text{ph}$ | 0.9 | 5.8–10 |
| thermal $\Gamma$ over Limit A / B | 0.05–0.23 / 0.17–0.20 | not available |

The shifts are well below the statistical errors for $f_\text{BB}$, $r_0$ and $r_\text{ph}$. They are comparable to or larger than the statistical errors for $E_\text{iso}$ (larger in 5 of 8 episodes), the thermal $\Gamma$ (T90) and the opacity limits (Limit A in 4 of 5 episodes, Limit B in 2 of 5), where the statistical error is small because $t_v$ is the episode duration (T90) or tightly measured (TR3). The comparison the paper draws, thermal $\Gamma$ over a limit, is almost unaffected because both scale with $z$ in nearly the same way.

An earlier estimate (REVIEW_FINDINGS section 1, from scaling relations) gave the same shifts; the statement made with it, that the redshift error is below the statistical error for everything except possibly $E_\text{iso}$, does not hold for the opacity limits and the thermal $\Gamma$, and the paper text follows the table above.

## Validation

- At $z=4.35$ the opacity limits reproduce the committed values exactly (difference 0.000%), so the call and its inputs match the pipeline.
- The Monte Carlo quantities differ from the committed medians by at most 4.9% (a best-fit value against a median of draws; largest for $r_0$, whose statistical error is 21–28%).
- Two runs give a byte-identical CSV.

## Limitations

- The redshift error is not propagated into any printed error; this script only sizes it. A full propagation would draw $z$ in every Monte Carlo and regenerate every table and figure (rejected, REVIEW_FINDINGS section 1, option 3).
- The shifts are first-order and from best-fit points; for the quantities here they are nearly linear over $\pm0.15$ (the two sides agree to 0.1 percentage points).
- The photometric redshift is itself model dependent (Greiner et al. 2009); no systematic error on it is assumed beyond the quoted $\pm0.15$.
