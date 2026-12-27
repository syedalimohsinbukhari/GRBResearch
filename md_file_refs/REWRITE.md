# Rewrite after the 2SBPL test: draft sentences

Written 2026-12-26 by Claude. **Status: APPLIED to the paper on 2026-12-27, after the user reported that the co-author agrees with the 2SBPL version. Kept as a record; the `.tex` files are now the reference.** **Section H (removing the outflow section) was applied on 2026-12-27. Section G (short abstract) was applied the same day, in `abstract_short.tex`.**
Updated the same day with the 2SBPL+BB fits of GRB080916C and GRB140206B, so this extension is now tested in all five episodes.

Numbers: `codes-for-paper/two_sbpl/two_sbpl_results.csv` and `two_sbpl.md`.
Line numbers are those of `GRBResearchPaper` `027a533`: `abs` is `abstract.tex`, `s1` to `s7` are the section files.

## Message to agree on first

> All four bursts have low-energy curvature that a one-break continuum does not describe.
> A blackbody is one explanation and a second spectral break is another.
> A blackbody on top of two breaks was tested in all five time-resolved episodes concerned, and meets the paper's criteria only in GRB131014A TR2.

| Episode | 2SBPL, synchrotron slopes [4] | 2SBPL, free slopes [6] | Best of Band+BB, SBPL+BB [6] | Gain from adding a BB to the free 2SBPL | Reading |
|---|---|---|---|---|---|
| GRB080916C TR1 | 414.04 | 411.29 | 405.10 | 7.44, not SAFE | undecided: a BB or a second break, not both |
| GRB140206B TR1 | 419.23 | 407.09 | 414.78 | 2.14 | undecided, BB not required |
| GRB131014A TR1 | 2512.86 | 579.87 | 587.36 | 16.02 | BB not required; slopes not synchrotron |
| GRB131014A TR2 | 1068.33 | 704.29 | 678.46 | 73.26 | BB required |
| GRB231129C TR1 | 1960.87 | 728.13 | 679.30 | 67.58, not SAFE | BB favoured, not counted |

C-stat, with the number of free parameters in brackets.

## Decisions

The co-author agreed to the 2SBPL version as a whole (reported by the user, 2026-12-27). Items 1, 2, 3 and 5 were applied as drafted; they were not discussed one by one with Claude.

- [x] **1. The message above.** Every draft below assumes it.
- [x] **2. GRB231129C.** The drafts say "favoured, but not counted as a detection", following the decision of 2026-12-26 to keep the SAFE criterion without exception.
- [x] **3. What "detected" means.** The drafts keep the 13 BEST blackbody episodes and call them detections *relative to a one-break continuum*. This leaves all tables, $f_\mathrm{BB}$, $\Gamma$, $r_\mathrm{ph}$ and $\sigma_0$ values unchanged and makes them conditional on the blackbody interpretation.
- [x] **4. 2SBPL+BB for GRB080916C TR1 and GRB140206B TR1.** Fitted by the user on 2026-12-26. Neither passes the threshold.
- [x] **5. The $\Gamma$ range in the abstract** (draft A3). This is a correction and does not depend on the message.

## A. Abstract

**A1. `abs:8`.** Replace "A blackbody component is required in at least one episode of every burst ..." with

```latex
Relative to these continua, a blackbody component with temperature $kT \sim \qtyrange{27}{59}{\kilo\electronvolt}$ significantly improves the fit in at least one episode of every burst in the sample.
We test the main alternative, a synchrotron-like continuum with an additional low-energy break, in the five time-resolved episodes with such a component.
With the slopes expected for marginally fast-cooling synchrotron emission, it fails in \grbthirteentenfourteenA\ and \grbtwentythreeeleventwentynineC, is disfavoured in \grbfourteenzerotwozerosixB\ and is acceptable in \grbzeroeightzeroninesixteenC.
With free slopes it fits as well as a blackbody model, or nearly so, in three of the five episodes.
A blackbody added to it meets all our detection criteria only in the second time-resolved episode of \grbthirteentenfourteenA.
```

**A2. `abs:9`.** Replace the first sentence with

```latex
Under the blackbody interpretation, we quantify its contribution through the fractional thermal flux $f_\mathrm{BB} = F_\mathrm{BB}/F_\mathrm{total}$, and find it subdominant throughout, spanning $0.050$ to $0.246$.
```

**A3. `abs:13`.** Change `\qtyrange{750}{880}{}` to `\qtyrange{750}{860}{}`.
`pe_er_photosphere.csv` gives 753, 851 and 861; `s5:620`, `s6:17,28` and `s7:22` already say 860.

**A4. `abs:18`.** Replace "Our results demonstrate that photospheric emission is an intermittent but physically significant component ..." with

```latex
Our results are consistent with intermittent, subdominant photospheric emission in this sample, but show that its identification depends on the continuum model: a second spectral break can account for much of the same low-energy curvature.
```

`abs:19` ("Locating it within a burst ...") can stay.

## B. Introduction

**B1. `s1:62`.** Replace "Our results show that while non-thermal models dominate ..." with

```latex
We also test whether a non-thermal continuum with an additional low-energy break can replace the blackbody (\cref{subsec:two-sbpl}).
Our results show that while non-thermal models dominate the best-fit classifications, a subdominant blackbody component improves the fit in several time-resolved episodes, as expected in sub-photospheric dissipation scenarios~\citep{Rees2005, PeerMR2006}, although in most of them a second spectral break is a viable alternative.
```

## C. Section 4.3: results text (new)

The subsection describes the fits but does not say what they show.

**C0. `s4:101`, `s4:104` and `s4:105`.** Needed with the regenerated table, which has two more rows and a second fit that is not SAFE.
Replace `s4:101` ("This variant was fitted for ...") with

```latex
All three variants were fitted in all five episodes.
```

and `s4:104-105` ("The \twosbplbb\ fit of ... is not SAFE only because ...", "We apply the criterion without exception, ...") with

```latex
Two \twosbplbb\ fits are not SAFE: that of \grbzeroeightzeroninesixteenC, whose $E_\mathrm{p}$ is unconstrained, and that of \grbtwentythreeeleventwentynineC, only because its $\alpha_1$ is consistent with zero, which makes the relative error of that parameter large.
We apply the criterion without exception, so these fits are listed but not counted as \bb\ detections.
```

**C1. Insert after `s4:105`**, before the table:

```latex

With the slopes fixed at the synchrotron values, the \twosbpl\ does not describe \grbthirteentenfourteenA\ or \grbtwentythreeeleventwentynineC: freeing the two slopes lowers the C-stat by $1933$ and $364$ in TR1 and TR2 of the former and by $1233$ in TR1 of the latter.
The free $\alpha_1$ lies between $-0.49$ and $-0.21$ in these three episodes, harder than $-2/3$ by at least $14\sigma$.
In \grbfourteenzerotwozerosixB\ the fixed slopes are disfavoured, with a C-stat higher by $12.1$ for two fewer parameters ($p\approx0.002$), and in \grbzeroeightzeroninesixteenC\ they are acceptable, with a difference of $2.8$ ($p\approx0.25$).

With free slopes, the comparison with the \bb\ models of equal parameter number differs between episodes.
In TR1 of \grbthirteentenfourteenA\ and TR1 of \grbfourteenzerotwozerosixB\ the \twosbpl\ has the lower C-stat, by $7.5$ and $7.7$ relative to \bandbb, and in TR1 of \grbzeroeightzeroninesixteenC\ it is higher than \sbplbb\ by $6.2$.
We do not regard differences of this size between non-nested models as decisive without simulations.
In TR2 of \grbthirteentenfourteenA\ and TR1 of \grbtwentythreeeleventwentynineC\ the \twosbpl\ is worse than \bandbb\ by $25.8$ and $48.8$.

Adding a \bb\ to the \twosbpl\ improves the C-stat by $73.3$ in TR2 of \grbthirteentenfourteenA, above the threshold of $28.74$, but only by $16.0$ in TR1.
In TR1 of \grbzeroeightzeroninesixteenC\ and TR1 of \grbfourteenzerotwozerosixB\ the improvement is $7.4$ and $2.1$, far below the threshold.
In the former the two breaks of the \twosbplbb\ fit coincide, so the data support a \bb\ or a second break, but not both.
For \grbtwentythreeeleventwentynineC\ the improvement is $67.6$, in the fit that is not SAFE.
TR2 of \grbthirteentenfourteenA\ is therefore the only one of the five episodes in which a \bb\ is required by our criteria even when the continuum has two breaks.

The \bb\ parameters also depend on the continuum.
In TR2 of \grbthirteentenfourteenA\ the temperature is $12.3\pm0.6$~keV with the \twosbpl, against $27.2\pm0.9$~keV with the \sbpl\ and $29.7\pm0.9$~keV with \band, and in TR1 of \grbtwentythreeeleventwentynineC\ it is $17.1\pm1.1$~keV against $31.0\pm0.9$ and $31.8\pm0.8$~keV.
The \bb\ detections in the rest of this paper are relative to the one-break continua of \cref{subsec:best-models}, and the quantities derived from them are conditional on the \bb\ interpretation.
```

## D. Section 5

**D1. After the first sentence of 5.5** (`s5:410`, "The model-selection analysis of ..."). Insert

```latex
The fractions given here apply to the \bb\ components of the BEST models, whose continua have one break; \cref{subsec:two-sbpl} shows that a second break can replace or change this component in some episodes.
```

**D2. After the first sentence of 5.6** (`s5:542`, "The temperature and flux of the thermal component ..."). Insert

```latex
The results of this section assume that the \bb\ component is photospheric emission, and use its temperature and flux as fitted with a one-break continuum (\cref{subsec:two-sbpl}).
```

## E. Section 6

**E1. `s6:6`.** Replace with

```latex
Relative to a one-break continuum, a blackbody component is required in at least one episode of all four bursts, but the sample nonetheless spans a wide range of thermal behaviour.
How far this requirement survives a continuum with two breaks is discussed at the end of this subsection.
```

**E2. `s6:20`.** Replace "This clear BB detection for \grbzeroeightzeroninesixteenC\ differs from ..." with

```latex
This BB detection for \grbzeroeightzeroninesixteenC\ differs from earlier characterizations of the same burst.
```

**E3. `s6:42`.** Replace the sentence ("... a competing explanation we have not tested against our fits") with

```latex
A low-energy shoulder is also the expected signature of a synchrotron spectrum with an additional low-energy break~\citep{Oganesyan2018, Ravasio2018, Burgess2020}, an explanation we examine below.
```

**E4. After `s6:78`, at the end of 6.1.** Insert

```latex

The \twosbpl\ fits of \cref{subsec:two-sbpl} show how much of this picture depends on the assumed continuum.
Synchrotron emission from marginally fast-cooling electrons, with its standard slopes, cannot replace the blackbody in \grbthirteentenfourteenA\ or \grbtwentythreeeleventwentynineC, because their spectra below the break are harder than $\alpha=-2/3$.
Adding a blackbody does not remove this difficulty in every case: in TR1 of \grbthirteentenfourteenA\ the \band\ index of the \bandbb\ fit is $-0.24\pm0.02$, so the remaining non-thermal component is itself too hard for this mechanism.
In \grbzeroeightzeroninesixteenC\ the data do not decide between a blackbody and a synchrotron break, and do not require both.
In \grbfourteenzerotwozerosixB\ a two-break continuum with slopes somewhat softer than the synchrotron values fits at least as well as the blackbody models, and adding a blackbody to it brings no significant improvement.
The thermal interpretation of these two bursts is therefore possible but not required.
The strongest case for a blackbody is TR2 of \grbthirteentenfourteenA, where it is required with either type of continuum, although its temperature falls from \qtyrange{27}{30}{\kilo\electronvolt} to about \kev{12}, close to the lower edge of the NaI range.
In \grbtwentythreeeleventwentynineC\ the blackbody models are also clearly better than two breaks alone, but the fit that combines both does not pass our SAFE criterion, so we treat it as supporting evidence.
We did not repeat this test for the \tnty\ and excess episodes.
```

**E5. `s6:81`.** Change the opening "The detection of subdominant BB components --- ... --- across all four of our bursts is consistent with" to

```latex
If the BB components are photospheric, their subdominance --- $f_\mathrm{BB} < 0.25$ in every episode of every burst --- is consistent with
```

## F. Section 7

**F1. `s7:8`.** Replace with

```latex
Relative to one-break continua, subdominant blackbody components ($kT \sim \qtyrange{27}{59}{\kilo\electronvolt}$) are detected in time-resolved episodes of all four bursts, and in every case carry only a minor share of the emitted energy: the fractional thermal flux is $f_\mathrm{BB} < 0.25$ throughout, ranging from \qtyrange[range-phrase={ to }]{0.050}{0.246}{}.
```

**F2. After `s7:14`, as a new paragraph.** Insert

```latex

We tested whether a continuum with an additional low-energy break can replace the blackbody in the five time-resolved episodes concerned (\cref{subsec:two-sbpl}).
With the slopes of marginally fast-cooling synchrotron emission it cannot in \grbthirteentenfourteenA\ and \grbtwentythreeeleventwentynineC, is disfavoured in \grbfourteenzerotwozerosixB\ and is acceptable in \grbzeroeightzeroninesixteenC.
With free slopes it is a viable alternative in TR1 of \grbzeroeightzeroninesixteenC, \grbthirteentenfourteenA\ and \grbfourteenzerotwozerosixB.
When a blackbody is added to the two breaks, only TR2 of \grbthirteentenfourteenA\ requires it by our criteria; in TR1 of \grbtwentythreeeleventwentynineC\ it is favoured, but the combined fit is not SAFE.
The thermal fractions, Lorentz factors, radii and magnetisations given here are therefore conditional on the blackbody interpretation.
```

**F3. `s7:47-48`** (fourth item of the list, "We have not fit this 2SBPL alternative ..."). Replace the item with

```latex
    \item The choice between a blackbody and an additional low-energy break remains open in \grbzeroeightzeroninesixteenC\ and \grbfourteenzerotwozerosixB.
    Simulated spectra are needed to calibrate the C-stat differences between these non-nested models, and fits of physical synchrotron models would test the non-thermal interpretation more directly than fixed power-law slopes~\citep{Burgess2020}.
```

**F4. `s7:54`.** Replace with

```latex
Taken together, our results are consistent with photospheric emission as an episodic, subdominant component of GRB prompt spectra, but a blackbody that improves a one-break fit is not by itself proof of such emission.
```

## G. Abstract of at most 250 words (APPLIED 2026-12-27)

In the paper as `tex_files/abstract_short.tex`, which `main.tex` now inputs. The long abstract is kept unused in `tex_files/abstract.tex`.

For the 250-word limit of the AAS journals. About 210 words as rendered, after the magnetisation sentence was removed (H-b). Left out, all still in sections 5 to 7: the C-stat threshold, the per-burst $f_\mathrm{BB}$ ranges and rest-frame comparison, the Amati result, the factors above the opacity limits, and the $1+\sigma_0$ and $1+\sigma_\mathrm{min}$ ranges.

```latex
We present joint \textit{Fermi} GBM and LAT spectral fits, time-integrated and time-resolved, of four bright gamma-ray bursts: \grbzeroeightzeroninesixteenC, \grbthirteentenfourteenA, \grbfourteenzerotwozerosixB\ and \grbtwentythreeeleventwentynineC.
Relative to power-law, cutoff power-law, Band and smoothly broken power-law continua, a blackbody with $kT \sim \qtyrange{27}{59}{\kilo\electronvolt}$ significantly improves the fit in at least one episode of every burst.
It is subdominant, carrying \qtyrange{5}{25}{\percent} of the energy flux, and is strongest in \grbtwentythreeeleventwentynineC.
We test an alternative continuum with an additional low-energy break in the five time-resolved episodes with a blackbody.
With the slopes of marginally fast-cooling synchrotron emission, it fails in \grbthirteentenfourteenA\ and \grbtwentythreeeleventwentynineC, is disfavoured in \grbfourteenzerotwozerosixB\ and is acceptable in \grbzeroeightzeroninesixteenC.
With free slopes, it is comparable to the best blackbody model in three of the five episodes.
Only the second time-resolved episode of \grbthirteentenfourteenA\ requires a blackbody in addition to two breaks by our criteria.
If the blackbody is photospheric, \grbzeroeightzeroninesixteenC\ has a bulk Lorentz factor $\Gamma \approx \qtyrange{750}{860}{}$, above our $\gamma\gamma$-opacity lower limits, and a photospheric radius of \qtyrange{6e11}{1.4e12}{\centi\meter}.
Our results are consistent with intermittent, subdominant photospheric emission, but its identification depends on the continuum model: a second spectral break can account for much of the same low-energy curvature.
```

## H. Removing the outflow composition section (APPLIED 2026-12-27)

**Applied on the user's request; kept as a record.** Line numbers are those of `GRBResearchPaper` `b4e32b6`; `main` is `main.tex`.

**Why.**

- *Episodes with a blackbody:* by \cref{eq:sigma0_anchor} of the paper, $1+\sigma_0$ is the fireball base radius of section 5.6 combined with an assumed $r_0$ and an assumed $f_\gamma$. It adds almost no new information.
- *Episodes without one:* the bound assumes $\eta\geq\eta_*$, which the opacity limits guarantee for no episode at $10^8$ or $10^9$ cm. Section 5.6 assumes the opposite ($r_\mathrm{ph}>r_s$, that is $\eta<\eta_*$ for a pure fireball).
- *Without that assumption* only TR2 and TR3 of GRB080916C remain, and $\Gamma_\mathrm{min}$ can be too high by a factor of only 2.6 and 2.0 at $10^8$ cm.
- *After the 2SBPL test* the blackbody itself is required on top of two breaks in only one of the five episodes tested.

### Decisions

- [x] **H-a.** Remove the section and keep one paragraph (H1). Alternatives: remove everything, or shorten to one or two pages.
- [x] **H-b.** Drop the TR2/TR3 magnetisation result from the paper, including the abstract. It cannot be defended in one paragraph; it stays in `outflow_composition.md`.

### H1. The replacement paragraph

At the end of section 6.2 (`s6:100-108` in the edited file); section 6.3 is gone. This is the applied wording: the draft did not say that Zhang & Pe'er also tested $\eta=470$ and $200$, which the check against their paper showed.

```latex
The photospheric quantities of \cref{subsec:photospheric} assume a pure fireball, an assumption that our data cannot test.
If the outflow also carries a Poynting flux, the same blackbody corresponds to a larger base radius: in the hybrid model of \citet{GaoZhang2015}, the magnetisation at the central engine follows $1+\sigma_0\propto r_0^{2/3}$ for a given temperature, thermal flux and thermal fraction.
The base radii derived here are therefore those for which no magnetisation is needed, and a larger true radius would imply a magnetised outflow.
Because $r_0$ is not measured independently, the two cases cannot be separated.
The episodes without a detected blackbody do not settle the question.
\citet{ZhangPeer2009} argued from the lack of a bright thermal component in \grbzeroeightzeroninesixteenC, for Lorentz factors down to $200$, that its outflow is magnetically dominated.
A pure fireball with a higher baryon load is slower, and its photospheric component is weaker and cooler because the photons lose energy adiabatically before they escape, so the argument depends on how low the Lorentz factor can be.
Single-zone opacity limits are likely to be too high to settle this (\cref{subsubsec:limit-a}).
Separating these cases requires statistical upper limits on the blackbody, independent constraints on the Lorentz factor, and measured redshifts.
```

### H2. Deletions

| Where | What |
|---|---|
| `s5:696-947` | Section 5.7 with its caveats: all equations, `tab:gz_exponents`, `fig:outflow_stage1` and four generated tables |
| `s6:100-129` | Section 6.3 |
| `main:89-96` | Appendix C, "Blackbody partner models", with `tab:outflow_partner` |
| `s5:9` | "Finally, we constrain the magnetisation of the outflow ..." |
| `abs:18-21` | The four sentences on the outflow composition |
| `s7:35-38` | "We also estimated the outflow composition ..." and the three sentences after it |
| `s7:56-57` | The fifth item of the list of open issues |

### H3. Small edits that follow from it

- **`s5:10`.** "the energetics, dynamics and composition of the relativistic outflow" becomes "the energetics and dynamics of the relativistic outflow".
- **`s5:459`.** This sentence points to the removed section for a caveat that is stated only there, so the caveat moves here. Replace the end, "where the data constrain it poorly (\cref{subsec:outflow-composition}).", with

```latex
where the data constrain it poorly, in particular between $\approx40$ and \qty{100}{\mega\electronvolt}, where neither instrument does.
```

- **`s7:20`.** "The thermal fractions, Lorentz factors, radii and magnetisations given here" becomes "The thermal fractions, Lorentz factors and radii given here".
- **`s4:161`, new sentence after it.** That the $T_{90}$ spectrum of GRB140206B only just misses the threshold is stated only in section 6.3 (`s6:128`), so it moves here. The same fact for TR3 of GRB080916C is already at `s4:142`.

```latex
Adding a \bb\ to it improves the C-stat by $24.9$, below the threshold of $28.74$.
```

- **Section G (new abstract).** The sentence on the magnetised outflow in two later episodes is deleted there (done).

### H4. What stays

- `s5:586-595`, the assumption $r_\mathrm{ph}>r_s$ and its reason. It no longer conflicts with another section.
- `s6:79`, magnetisation as one possible reason for the missing blackbody in GRB140206B. It is stated only as a possibility.
- All results outside sections 5.7 and 6.3: no $f_\mathrm{BB}$, $\Gamma$, $r_\mathrm{ph}$, opacity, Amati or 2SBPL value depends on them.
- The code, CSV files and method note in `codes-for-paper/outflow_composition/`.

### H5. Files (done; the registry entries are now under `unused`)

- [x] Take the outflow figure and five tables out of the active entries of `figure_registry.yaml` and `table_registry.yaml`, so that `sync_paper_assets.py` does not copy them back, and delete the copies in the paper repo.
- [x] Remove the two outflow rows from the seed table (`seed_registry.yaml`), and regenerate and sync it.
- [x] Say in `outflow_composition.md` that the section was removed and why. Update `PLAN.md` (Phase 6) and `HANDOFF.md`, and add `VERIFY.md` V-055.
- [x] Compile, and check for undefined references.

### Checks

- [x] The sentence on \citet{ZhangPeer2009} in H1 was checked against their section 3 and Fig. 2, and reworded: they also rule out $\eta=470$ and $200$ (10 and 1 keV).
- [x] The $24.9$ of `s6:128` matches the stored fits (`results.json`: Band 1465.79, Band+BB 1440.92, difference 24.87). Checked 2026-12-27.

## I. Section 4.2: the +PL+BB models and the LAT counts (DRAFT 2026-12-27, not applied)

Replaces `s4:34-35`. For the user and the co-author. No refit is planned: a separate high-energy component is outside the aim of the paper (user, 2026-12-27).

```latex
Five \pl-augmented models, \band+\pl+\bb\ in \grbthirteentenfourteenA\ (\tnty\ and EX1) and \sbpl+\pl+\bb\ in \grbtwentythreeeleventwentynineC\ (\tnty, EX1 and TR2), exceed the threshold (\qtyrange{28.8}{81.4}{}) but are not SAFE.
We keep the pivot of every component at \kev{100} for consistency, and at this energy the amplitude of the additional power law, which is constrained mainly by the \ac{LAT} data, has a large uncertainty.
The selected models of these two bursts underpredict the \ac{LAT} counts, for example $0.1$ predicted against $11$ observed in \tnty\ of \grbtwentythreeeleventwentynineC, which suggests an additional high-energy component.
In that interval, including a power law accounts for the \ac{LAT} counts and leaves the blackbody temperature unchanged within its error.
The power law does not replace the blackbody there: adding a blackbody to \sbpl+\pl\ still improves the C-stat by $120.3$.
We do not model the high-energy component further, and we did not make this comparison in the other intervals of these two bursts.
```

- **Numbers.** LAT counts recovered from the `.fit` files (`PHTCNTS`, `PHTMODL`, `PHTERRS`): GRB231129C T90 has 11 events; SBPL+BB predicts 0.098 including background, SBPL+PL+BB 10.99. $kT$ is $29.89\pm0.65$ keV without and $29.93\pm0.65$ keV with the power law. Script: `LAT_analysis/lat_counts_check.py`; method: `LAT_analysis/fit_file_counts.md`.
- **Pivot.** With the stored covariance, moving the pivot of the power law in GRB231129C T90 to about 230 MeV lowers its amplitude error from 411% to 30%, which would make that model SAFE. The fit itself does not change. Ackermann et al. (2010, GRB 090510; 2011, GRB 090926A) use 1 GeV for the extra component.
- **Power law without a blackbody: confirmed in RMFIT, 2026-12-27.** The user fitted SBPL+PL to GRB231129C T90 (`LAT_analysis/rmfit_checks/GRB231129C_T90_SBPL_PL.fit`; same data files, responses and channels as SBPL+PL+BB): C-stat 876.12 against 755.77 with the blackbody, a gain of 120.34 for two parameters. This replaces the earlier last sentence ("we did not test whether a power law without a blackbody would fit these bursts equally well"). The SBPL+PL fit is itself not SAFE (amplitude error 522%, index error 46%), and improves on SBPL alone by 19.2. The approximate fit from the `.fit` files had given a gain of 118.9.

## Checks on the drafts

- C-stat values and temperatures were read from `two_sbpl_results.csv` on 2026-12-26; the differences are computed from them.
- The $p$ values are $\chi^2$ with two degrees of freedom: 12.14 gives 0.0023, 2.75 gives 0.25.
- "At least $14\sigma$": $\alpha_1$ is $-0.247\pm0.013$, $-0.486\pm0.013$ and $-0.212\pm0.018$, which is 31, 14 and 25$\sigma$ from $-2/3$. The smallest is 13.996, so the paper says "about $14\sigma$ or more".
- Compiled on 2026-12-27 without errors or undefined references.

## After approval

- [x] Apply the drafts to the paper, and sync the regenerated table (`sync_paper_assets.py`) in the same step as C0.
- [x] (Reworded where needed: `main.tex:72`, `s6:12,95,98`, `s7:22,24`, new line numbers.) Read `s6:7-16`, `s6:37`, `s6:84-87`, `s7:10-18` and `s4:119-152` once more: they use "required", "detected" and "present" for blackbody components, now in the sense of decision 3.
- [x] Add a `VERIFY.md` entry (next number: V-054) and update `HANDOFF.md`.
