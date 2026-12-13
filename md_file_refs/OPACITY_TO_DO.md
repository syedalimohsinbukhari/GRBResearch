# Opacity referee point — to-do

Written 2026-12-13. Belongs to the **Opacity** item of `REVIEW_FINDINGS.md` §4. **Done 2026-12-13** (user approval): drafts A–D are in the paper, draft C without "by about
10% each" (user). Rendered check: `VERIFY.md` V-046. The drafts below are kept as the record.

The review item: "the pulse supplying $t_\mathrm{v}$ often carries only 7–17% (up to 30%) of the flux; a largest-flux rule
moves GRB080916C TR2 from 741 to 447; the Abdo et al. comparison does not follow; 'non-trivial check' is too strong."

## To do

- [x] Drafts A–D approved and applied; `VERIFY.md` V-046 added.
- [x] Scripts moved into `codes-for-paper/lorentz_factor/` and described in `lorentz_factor.md` §25.
- [x] Opacity item closed in `REVIEW_FINDINGS.md`.
- [x] Abdo et al. 2009 supporting material obtained (user) and checked: §2.
- [x] Limit A stays on the Lithwick & Sari coefficient.
- [ ] Optional, not needed for the paper: origin of the factor of 2 in the GRB090510 limits (§2).

## 1. The pulse that sets $t_\mathrm{v}$ (claim true)

In 8 of the 15 limits that rest on a pulse fit, the assigned pulse is not the one with the most fluence in the episode.
Alternative tested: the pulse with the largest fluence inside the episode (duration if that pulse peaks outside it).

| Episode | Assigned pulse's share of model flux at photon arrival | $\Gamma_\mathrm{min,A}$, assigned → largest pulse |
|---|---|---|
| GRB080916C TR2 | 8% (5% of the episode's fluence) | 741 → 447 |
| GRB140206B TR2, TR3, TR4 | 21%, 33%, 27% | 211 → 172, 229 → 195, 183 → 125 |
| GRB131014A EX1, TR2 | 14%, 7% | 408 → 374, 408 → 377 |
| GRB231129C EX0, TR1 | 10%, 10% | 174 → 169, 143 → 139 |

Limits of the three bursts without a redshift are at $z=2$. The user reviewed the latest-onset rule and kept it on 2026-11-26
(`lorentz_factor.md` §21), and `s5` already says the alternatives would change some values; the rule is not reopened here.
The problem is that `s6` uses 741 as evidence and `s7` quotes it as the upper end of the range.

## 2. The Abdo et al. comparison (claim true; cause derived from their supplement)

`s6` puts the gap down to $t_\mathrm{v}$ alone. That is incomplete: with Abdo's own Band fits, $t_\mathrm{v}$ and photon energies,
our equation gives 716 (published 887, bin b) and 484 (published 608, bin d).

**Formulae.** All three are $\tau_{\gamma\gamma} = K\,\sigma_\mathrm{T} d_L^2\,E_\mathrm{an}\,\phi(E_\mathrm{an}) / (c^2 \Gamma^4 t_\mathrm{v})$, with
$E_\mathrm{an} = (\Gamma m_e c^2)^2 / [(1+z)^2 E_\mathrm{max}]$, and differ only in $K(\beta)$ and in the spectrum used at $E_\mathrm{an}$.

- Lithwick & Sari 2001 (ours): $K = (11/180)/(-1-\beta)$.
- Abdo et al. as restated by Tang et al. 2015 (eqs. 3–4): $K = F(\beta) \simeq 0.597\,(-\beta)^{-2.30}$, equal to Svensson's exact isotropic
  value $7/[6(-\beta)^{5/3}(1-\beta)]$ (Hascoët et al. 2012, eqs. 30–31: they differ by < 0.5%).
- Collaboration delta-function form (Ackermann et al. 2010, ApJ 716, 1178, eq. 6): coefficient 1/4 at $\beta=-2$.

**Their derivation** (supporting online material, "Derivation of $\Gamma_\mathrm{min}$", eqs. 3–9; read 2026-12-13):

- "We use the *fluence* for each time-bin": $f(E)$ is in photons cm$^{-2}$ keV$^{-1}$, integrated over the whole bin.
- Emission radius $R = c\,\Delta t\,\Gamma^2/(1+z)$, with $\Delta t = 2$ and 20 s (bins b, d).
- Exact angle-averaged cross-section, $F(\beta)$ (eqs. 5 and 7; 0.097 for bin b).
- Eq. 9 as printed has $(1+z)^{(\beta+1)/(1-\beta)}$; solving eq. 8 gives $(1+z)^{(\beta+1)/(\beta-1)}$. The printed sign gives 250 and 171,
  so it is a typo. With the sign from eq. 8 the equation gives **886 and 610** against the published **887 and 608**.

So the two differences from Lithwick & Sari are the cross-section and the number of target photons: they count all the photons of
the bin ($T_\mathrm{bin}/\Delta t = 2.05$ and 1.95), we count flux $\times\ t_\mathrm{v}$.

| Step, on Abdo's inputs | Bin b | Bin d |
|---|---|---|
| Our equation (LS01, full continuum) | 716 | 484 |
| High-energy power law extrapolated below the break | 716 | 497 |
| $F(\beta)$ instead of the LS01 coefficient | 792 | 550 |
| Photons from the whole bin's fluence | 886 | 610 |
| Published | 887 | 608 |

**Correction.** Earlier on 2026-12-13 Claude rejected the bin-fluence reading, because the GRB090510 limits (Ackermann et al.
2010, ApJ 716, 1178; $T_\mathrm{bin}/t_\mathrm{v}$ = 8 and 14) do not follow it, and reported an unexplained factor of 2 in $\tau$
instead. That was wrong for GRB080916C: the supplement states the fluence is used.

**GRB090510, not needed for the paper.** Its seven-interval values are reproduced by $2F(\beta)$ with flux $\times\ t_\mathrm{v}$ (within 1%
except one row at 2.8%), so that paper counts target photons differently from the GRB080916C one. The origin of its 2 is not
established. Its Table 3 prints the 0.8–0.9 s Band amplitudes under a $10^{-2}$ header; only 100 times those values reproduces
the published limit.

**What it means for Limit A.** At fixed inputs it is about 20% below what the collaboration's method would give. It is still likely
high rather than low, because the time- and space-dependent calculations lower it by 2–3 and Hascoët states that factor against
Lithwick & Sari too. Nothing in the paper's numbers is wrong; Lithwick & Sari is the cited method, and counting only the
photons within $t_\mathrm{v}$ is part of it.

**Like for like.** Our TR3 (15.04–55.30 s, against their bin d, 15.87–54.78 s) evaluated at their $t_\mathrm{v}=20$ s and 13.2 GeV gives
472, against 484 from our equation on their spectrum (2.5%). Our TR2 is not their bin b.

## 3. "Non-trivial check" (claim true)

Any large enough thermal $\Gamma$ satisfies a lower limit, and these limits are probably high to begin with.

## Draft sentences (LaTeX, one sentence per line)

**A. `section-5`, end of the thermal comparison.** Replace
`--- and their consistency is a non-trivial check, since they draw on different physics and different regions of the spectrum.`
with

```latex
--- and that the thermal values satisfy these bounds is a necessary condition for consistency, since the two methods draw on different physics and different regions of the spectrum.
```

**B. `section-5`, variability timescale.** Add after "Where pulses overlap, ... for some episodes."

```latex
The largest change is in TR2 of \grbzeroeightzeroninesixteenC: the pulse that dominates its flux peaks before the episode, so that the duration would be used, and $\Gamma_{\min}$ would be $447$ rather than $741$.
```

**C. `section-6`, Abdo comparison.** Replace the three sentences beginning "The likely explanation is methodological",
"In TR2, where the Norris-measured" and "As a further check" with the block below, placed where the first of them stands, so that
"Our own opacity limit ..." follows it. (Revised 2026-12-13 after reading the supplement.)

```latex
The difference is methodological rather than physical, and has two parts.
First, \citet{Abdo2009FermiObservations080916C} adopt $t_\text{v}=2$ and $20$~s for these bins, shorter than the $62.976$~s duration we use for \tnty\ (\cref{sec:lorentz}), and a shorter $t_\text{v}$ raises the opacity bound.
Second, their opacity expression raises $\Gamma_{\min}$ relative to \cref{eq:tau_gg} in two ways, by about $10\%$ each: it uses the exact angle-averaged pair-production cross-section, and it counts the target photons from the fluence of the whole time bin, about twice $t_\text{v}$, rather than from the flux over $t_\text{v}$.
With their spectral fits, photon energies and timescales, \cref{eq:gamma_condition} gives values about $20\%$ lower than theirs in both bins.
Allowing for both, the two analyses agree: TR3, which covers nearly the same interval as their later bin, evaluated at their $t_\text{v}$ and photon energy, gives a $\Gamma_{\min}$ within $3\%$ of the value that \cref{eq:gamma_condition} returns for their spectrum.
```

**D. `section-7`.** Extend "... to a value comparable to Abdo et al.'s own bounds." with

```latex
, although this value depends on which pulse is assigned to its highest-energy photon (\cref{subsubsec:variability-timescale}).
```

## Scripts

In `codes-for-paper/lorentz_factor/`: `opacity_pulse_sensitivity.py` (§1), `opacity_abdo_comparison.py` (§2),
`opacity_090510_check.py` (the GRB090510 check). Method note: `lorentz_factor.md` §25.
