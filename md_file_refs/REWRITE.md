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

**ON HOLD (2026-12-27).** Written for the cool blackbody fits of GRB231129C and GRB131014A. A4 found lower C-stats with a hotter blackbody, so the numbers below will change if those fits are adopted (`codes-for-paper/hot_blackbody/hot_blackbody.md`).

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

## J. Section 4.2: the threshold (DRAFT 2026-12-27, not applied)

Replaces the sentence at `s4:28`; the sentences after it stay. Applying it reverses the decision of 2026-12-11 to keep the Protassov caveat out of the paper, so it needs the user's and the co-author's agreement.

```latex
For models incorporating an additional \bb\ component, we require a minimum C-stat improvement corresponding to a nominal $5\sigma$ threshold, taking \dcstat\ $\approx\chi^2(\Delta k)$ under the null hypothesis.
This approximation is not guaranteed for an added component~\citep{Protassov2002}.
We checked it for TR1 of \grbzeroeightzeroninesixteenC, the detection closest to the threshold, with 20,000 spectra simulated from its best \band\ fit, using an approximate detector response reconstructed from the fit results.
Chance improvements are \qtyrange{1.3}{1.6}{} times as frequent as $\chi^2(2)$ predicts for \dcstat\ up to about $14$, and none of the simulated spectra reaches the threshold (the largest improvement is $24.9$).
```

- **Numbers:** `LAT_analysis/threshold_simulation.csv`; method and limits in `LAT_analysis/fit_file_counts.md`.
- **Do not write "confirmed $5\sigma$".** Zero of 20,000 alone shows better than about $3.8\sigma$ (95%); the rest is extrapolation.

## K. $\Gamma$ and $r_\mathrm{ph}$ in the abstract (DRAFT 2026-12-27, not applied)

User, 2026-12-27: keep $\Gamma$ with a qualification and take $r_\mathrm{ph}$ out of the abstract. For the co-author to read. $r_\mathrm{ph}$ stays in sections 5, 6 and 7.

**K1. Abstract.** Replaces `abstract_short.tex:9`:

```latex
If the blackbody in \grbzeroeightzeroninesixteenC\ is photospheric, it implies a bulk Lorentz factor $\Gamma \approx \qtyrange{750}{860}{}$, above our $\gamma\gamma$-opacity lower limits, but in this burst synchrotron emission with a second break is an acceptable alternative.
```

**K2. Section 6.** Insert after `s6:18`:

```latex
These values are conditional on the blackbody interpretation, and in TR1 of this burst a synchrotron spectrum with a second break is an acceptable alternative (\cref{subsec:two-sbpl}).
```

- **Why.** All of $\Gamma$ rests on GRB080916C, and in effect on TR1, which T90 and EX0 contain. In TR1 the data do not choose between a blackbody and a second break (C-stat from `tab:two_sbpl_cstat`; AIC $=C+2k$, BIC $=C+k\ln349$):

| Model | $k$ | C-stat | AIC | BIC |
|---|---|---|---|---|
| Band | 4 | 435.56 | 443.6 | 459.0 |
| 2SBPL, synchrotron slopes | 4 | 414.04 | 422.0 | 437.5 |
| Band+BB (selected) | 6 | 406.63 | 418.6 | 441.8 |

- **$r_\mathrm{ph}$** has no independent check, while $\Gamma$ can be compared with the opacity limits.
- **Section 7** already says that the derived values are conditional on the blackbody interpretation; no change.
- The range 750 to 860 comes from three overlapping intervals, so it should not be described as a variation within the burst.

## L. Section 5.5: the thermal fraction of GRB131014A TR2 (DRAFT 2026-12-27, not applied)

**ON HOLD (2026-12-27).** Written for the cool blackbody fits of GRB231129C and GRB131014A. A4 found lower C-stats with a hotter blackbody, so the numbers below will change if those fits are adopted (`codes-for-paper/hot_blackbody/hot_blackbody.md`).

`s5:534` calls TR2 "the only pronounced intra-burst variation", about 70% above the other episodes. That compares SBPL+BB (TR2) with Band+BB (the others). GRB131014A is also the only burst with a blackbody in two intervals that do not overlap, so no other burst could show a variation.

**L1.** Replaces `s5:534` (selected models only; user, 2026-12-27):

```latex
\grbthirteentenfourteenA\ is the only burst with a blackbody detected in two intervals that do not overlap, TR1 and TR2.
The selected models give $f_\mathrm{BB} = 0.127 \pm 0.013$ in TR2, against $0.072 \pm 0.007$ in TR1.
The two intervals have different continua, \sbplbb\ in TR2 and \bandbb\ in TR1, so part of this difference may come from the choice of continuum.
```

**L2.** Replaces `s5:526`, which compares GRB231129C under Band+BB with TR2 under SBPL+BB:

```latex
\grbtwentythreeeleventwentynineC\ remains the most thermally dominated burst of the sample under either model choice, but the separation is smaller under \bandbb: its lowest value (T90, $f_\mathrm{BB} = 0.142^{+0.015}_{-0.014}$) is then only $1.5\sigma$ above that of TR2 in \grbthirteentenfourteenA\ with the same model ($0.116 \pm 0.011$).
```

- **Numbers:** `codes-for-paper/bb_fraction/reference_continuum/reference_continuum_fbb.csv`, observer band 1 keV to 10 MeV, statistical errors only.
- **Rule (user):** results come from the selected models. L2 is the one exception, because `s5:523-526` already uses Band+BB as a stated sensitivity check. The TR1 and TR2 comparison with the same continuum is held for the referee: `codes-for-paper/bb_fraction/reference_continuum/LESSONS_AND_REVIEWER_PREP.md` section 3.
- **EX1** contains TR2 and gives $0.072\pm0.012$ with Band+BB, so the higher fraction is not seen when the later emission is included. Its SBPL+BB fit has $kT=9.7$ keV, below the 10 keV limit. T90 and EX0 overlap TR1.
- **Section 6** (`s6:10`, "intermediate and persistent ... across all five of its episodes"): only two of the five are independent. Suggested: "in all five of its episodes, two of which, TR1 and TR2, do not overlap".

## M. Sections 6 and 7: interpretation of the thermal component (DRAFT 2026-12-27, not applied)

**M1. Fading photosphere.** No upper limits on $f_\mathrm{BB}$ exist for the episodes without a detection, so the paper cannot say that the component faded. Replaces `s6:17`:

```latex
In \grbzeroeightzeroninesixteenC, the blackbody is detected in the early, highest-flux episodes and not above threshold in the later ones.
Without upper limits on $f_\mathrm{BB}$ in the later episodes, we cannot tell whether the thermal component weakened or was only too faint to detect.
The detected temperatures ($kT\approx\qtyrange{40}{44}{\kilo\electronvolt}$ in \tnty, EX0 and TR1) come from nested intervals and do not allow a cooling trend to be tested.
```

Replaces `s7:10`:

```latex
In \grbzeroeightzeroninesixteenC, BB detections are concentrated in the early, high-flux episodes and are not made above threshold in the later decay phases, but without upper limits on $f_\mathrm{BB}$ this does not show that the thermal component weakened.
```

In `s7:14` (GRB140206B), delete "a photosphere that becomes optically thin early," for the same reason, so that the end of the sentence reads:

```latex
possibly reflecting a photosphere heavily broadened by sub-photospheric dissipation~\citep{Rees2005}, or a thermal fraction below our detection threshold in the later episodes, including TR2 and TR3, which are at least as bright as TR1\@.
```

In `s6:78` (GRB140206B), the same clause: "this may reflect a photosphere that becomes optically thin early, sub-photospheric dissipation that broadens ..." becomes "this may reflect sub-photospheric dissipation that broadens ...". The rest of the sentence stays.

**M2. Dissipation against the method of Pe'er et al. (2007).** Insert after `s6:92`:

```latex
The photospheric quantities of \cref{subsec:photospheric} do not include this effect.
In the method of \citet{Peer2007}, $r_0$ follows from the adiabatic cooling of the thermal photons between the saturation radius and the photosphere, and $\Gamma$ and $r_\mathrm{ph}$ from the flux and temperature of an unmodified blackbody.
Energy released below the photosphere would affect both, by an amount that we do not estimate.
```

**M3. Dissipation efficiency.** The paper does not measure it. Replaces `s7:53`:

```latex
Its detection also depends on the temporal resolution of the spectral analysis: in \grbfourteenzerotwozerosixB\ a blackbody is detected in TR1 and EX0 but not in \tnty.
```

- **Unchanged:** `s6:93` and `s7:54` say that varying dissipation "may" explain the intermittent detections and name lower signal-to-noise as the alternative.
- **Citations:** Rees2005 and PeerMR2006 are no longer cited at `s6:17` and `s7:10`; both are still cited in sections 1 and 6.
- **M2 checked against the Pe'er et al. (2007) PDF, 2026-12-27:** the cooling law $T\propto(r_\mathrm{ph}/r_s)^{-2/3}$ is their eq. (3) and enters $r_0$ (eq. 5); $\Gamma$ (eq. 4) depends on $\mathcal{R}$ and the total flux only. They also argue that a smooth $\mathcal{R}(t)$ implies no significant dissipation below the photosphere, a test that our few episodes do not allow.

## N. Wording fixes (DRAFT 2026-12-27, not applied)

**N1. Abstract, the comparison with a second break.** Replaces `abstract_short.tex:7`. Compared with the selected model, as everywhere else (user's rule, section L), the count is four and not three:

```latex
With free slopes, its fit is comparable to that of the selected blackbody model in four of the five episodes.
```

C-stat of the free 2SBPL minus the selected model: GRB080916C TR1 $+4.7$, GRB131014A TR1 $-7.5$ and TR2 $-0.3$, GRB140206B TR1 $-7.7$, GRB231129C TR1 $+39.8$. "Three" holds only if TR2 is compared with Band+BB, which is not selected there ($+25.8$).

**N2. Section 4, wrong comparison model.** Replaces `s4:113`. The selected model of GRB080916C TR1 is Band+BB, not SBPL+BB:

```latex
Relative to \bandbb, the BEST model in all three cases, the \twosbpl\ has the lower C-stat in TR1 of \grbthirteentenfourteenA\ and TR1 of \grbfourteenzerotwozerosixB, by $7.5$ and $7.7$, and the higher one in TR1 of \grbzeroeightzeroninesixteenC, by $4.7$.
```

**N3. Section 5, shoulder in GRB131014A.** Replaces `s5:81`, which contradicts `s4:157` and `s7:11`:

```latex
This can partially be attributed to the fact that the \bb\ component of \grbthirteentenfourteenA\ appears only as a shallow shoulder, less distinct than in \grbzeroeightzeroninesixteenC\ and \grbfourteenzerotwozerosixB.
```

**N4. Section 6, "persistent" (`s6:10`).** Replaces the sentence:

```latex
\grbthirteentenfourteenA\ is intermediate and persistent, at $f_\mathrm{BB} \approx \qtyrange{0.07}{0.13}{}$ in all five of its episodes, two of which, TR1 and TR2, do not overlap.
```

**N5. Section 6, magnetisation (`s6:79`).** Replaces the sentence:

```latex
A weak photospheric component is also expected if the outflow is strongly magnetised, because less of its energy is then carried by the thermal fireball~\citep{ZhangPeer2009, GaoZhang2015}.
```

- **The present citation does not support the claim.** Rees & Mészáros (2005) mention Poynting flux only in passing (as a possible constituent of the outflow, and as an effect that could change the reference temperature). Their subject is dissipation that *increases* the photospheric luminosity, not magnetisation that suppresses a peak.
- **The two papers that do** (PDFs in `Literature Review/`, searched for the relevant passages, not read in full): Zhang & Pe'er (2009) say that the thermal component "can be much dimmer if the outflow is Poynting flux dominated", and Gao & Zhang (2015) that for smaller $\eta$ and larger $\sigma_0$ "the thermal emission is suppressed". Both keys are in `ref.bib` and cited in section 6.4.
- "The latter" in the old sentence had no clear antecedent; the new one does not need it.

**N6. Introduction, sample selection (DRAFT, needs the co-author).** Insert after `\end{enumerate}` (`s1:50`). Source: the user, with the selection files of 2019 (outside the repos, thesis folder `task_012__data_categorization_TS`):

```latex
The sample was chosen to study bursts with a blackbody component.
Of the 186 bursts in the second \ac{LAT} \ac{GRB} catalog~\citep{Ajello2019+10yearLATcatalog}, 81 are significantly detected by both the \ac{GBM} and the \ac{LAT} during the \ac{GBM} $T_{90}$ interval~\citep{Bukhari2022}.
Unpublished fits of these 81 bursts by our group consistently favour an additional blackbody in 15 of them, including \grbzeroeightzeroninesixteenC, \grbthirteentenfourteenA\ and \grbfourteenzerotwozerosixB.
\grbtwentythreeeleventwentynineC, which was detected after the period covered by the catalog, was added because it is bright and detected by the \ac{LAT}.
Because the first three bursts were known to favour a blackbody, its detection in every burst of the sample says nothing about how common such components are.
```

- **Checked:** `code__exclusion.py` drops `LIKE_GBM_TS_GRB < 20`, which reproduces the 82 bursts of `FLUENCE_sort.csv` from `gll_2flgc.fits`. `BB_all_methods56.ods` lists 81 of them (GRB120911B, with no GBM fluence, is absent); 15 have TRUE in all five "Additional BB presence" columns.
- **Problem: "only these four showed a blackbody" does not hold.** Two of the four bursts fitted and left out pass our own criteria (`results.json` at commit `62c8173`):

| Burst | Intervals with a blackbody as BEST | Example |
|---|---|---|
| GRB110721A | T90, BR1, TR2 | T90 Band+BB, $\Delta C=106.7$, $kT=34.2$ keV, SAFE; also TRUE in all five columns of the group's table |
| GRB190114C | T90, EX0, TR2, TR4, TR5 | TR2 SBPL+BB, $\Delta C=71.6$, $kT=215$ keV; T90 and TR4 need an extra power law as well |
| GRB110731A | none | TRUE in all five columns of the group's table, but not BEST in our fits |
| GRB150210A | none | FALSE in the group's table |

- **The user's recollection of the reasons (2026-12-27), and what was found:**
  - *GRB110721A, contamination.* The old text (`GRBResearchPaper` commit `75af246`, section 2) calls it AGN contamination. In the circulars this concerns the *afterglow candidate*: the XRT source lies 9 arcsec from the AGN PKS 2211-388 and is probably that AGN (GCN 12245), and the galaxy at $z=0.382$ is unlikely to be related to the burst. This makes the redshift unreliable. No evidence was found that it affects the GBM and LAT prompt spectra.
  - *GRB110721A, no blackbody in our fits.* True for its first pulse only: in TR1 and EX0 the Band+BB fit is not SAFE and Band is BEST. T90, BR1 and TR2 have a blackbody.
  - *GRB190114C, too bright.* No discussion of it was found in the two repos or their history. Three published analyses (arXiv:1909.10605, 1902.01861, 2302.06116) were searched for saturation, pile-up and dead time: none gives such a limit for its GBM data, and the first and third report a blackbody. Two documented differences: it needs an additional power law (GCN 23707 and our T90 and TR4), and it was 68 degrees from the LAT boresight at the trigger.
- **Suggested sentence, only if the user and the co-author agree that it is the reason:**

```latex
We also fitted \ac{GRB}~110721A and \ac{GRB}~190114C, which show a blackbody by our criteria in some intervals.
We do not include them here, because the thermal emission of both has already been studied in detail~\citep{Axelsson2012, Iyyani2013, Ajello2020}, and \ac{GRB}~190114C also requires an additional power-law component, which we do not model.
```

- **Why GRB080916C stays (user, 2026-12-27):** it is the best-studied burst of the sample and serves as a benchmark for our fits. Suggested sentence, after the one above:

```latex
We keep \grbzeroeightzeroninesixteenC, which is equally well studied, as a benchmark for our analysis (\cref{subsec:thermal-vs.-non-thermal-emission-across-the-sample}).
```

  Band fit of TR3 (15.0 to 55.3 s) against bin d of Abdo et al. 2009 (15.9 to 54.8 s), the closest pair of intervals:

  | | Abdo et al. | Ours |
  |---|---|---|
  | $\alpha$ | $-0.92\pm0.03$ | $-1.03\pm0.02$ |
  | $\beta$ | $-2.22\pm0.02$ | $-2.22\pm0.02$ |
  | $E_\mathrm{peak}$ [keV] | $400\pm26$ | $466\pm34$ |
  | $A$ [$10^{-3}$] | $19.4\pm0.7$ | $15.6\pm0.5$ |

  $\beta$ agrees, $E_\mathrm{peak}$ is 16% higher (1.5σ) and $\alpha$ softer by 0.11 (about 3σ). Our photon flux is about 15% lower near 100 to 300 keV. Not explained; possible causes are the newer responses and LAT data and the slightly different interval. Same data, so the σ values are only indicative. The paper has no such table; it compares the opacity limits (within 3%, `s6:34`) and the blackbody results of Guiriec et al. 2015.
- **GRB231129C (user, 2026-12-27):** picked because it was bright and LAT-detected.
- **References for the earlier work (checked 2026-12-27):**
  - `Bukhari2022` (GRB 120709A, already in `ref.bib`), section 2, supports the first step: of the 186 bursts, "81 had significant detection in both the GBM and LAT in the T90 interval". It does not contain the blackbody survey.
  - `Siddique2022` (GRB 130518A) does *not* describe the selection or the survey: the journal PDF was searched for the sample, the catalog and the three bursts. Do not cite it for this. It does support the fitting method.
  - The survey itself (`BB_all_methods56.ods`) was done by a colleague of the user and is not in the user's MS thesis, which has only the split by fluence (user, 2026-12-27). It is therefore given as unpublished, with no thesis citation. "Consistently" means TRUE in all five columns of the table; how the five methods differ is known only from its headers. The colleague should agree to the use of the result and be credited (acknowledgements or authorship).
  - 81 and not 82: the TS cut alone leaves 82, and the paper and the table leave out GRB120911B, which has no GBM fluence.
- **Entries for `ref.bib`** (not added yet; none of the three papers is in it). Details from Crossref and INSPIRE, 2026-12-27. Long author lists are shortened with "and others". The abstracts of Axelsson et al. and Iyyani et al. support "thermal emission studied in detail"; Ajello et al. fit Band+BB to the first pulse of GRB190114C.

```bibtex
@ARTICLE{Axelsson2012,
    author = {{Axelsson}, M. and {Baldini}, L. and {Barbiellini}, G. and {Baring}, M.~G. and others},
    title = "{GRB110721A: An Extreme Peak Energy and Signatures of the Photosphere}",
    journal = {\apjl},
    year = 2012,
    month = sep,
    volume = {757},
    number = {2},
    eid = {L31},
    pages = {L31},
    doi = {10.1088/2041-8205/757/2/L31},
    archivePrefix = {arXiv},
    eprint = {1207.6109},
    primaryClass = {astro-ph.HE}
}

@ARTICLE{Iyyani2013,
    author = {{Iyyani}, S. and {Ryde}, F. and {Axelsson}, M. and {Burgess}, J.~M. and {Guiriec}, S. and {Larsson}, J. and {Lundman}, C. and {Moretti}, E. and {McGlynn}, S. and {Nymark}, T. and {Rosquist}, K.},
    title = "{Variable jet properties in GRB 110721A: time resolved observations of the jet photosphere}",
    journal = {\mnras},
    year = 2013,
    volume = {433},
    number = {4},
    pages = {2739-2748},
    doi = {10.1093/mnras/stt863},
    archivePrefix = {arXiv},
    eprint = {1305.3611},
    primaryClass = {astro-ph.HE}
}

@ARTICLE{Ajello2020,
    author = {{Ajello}, M. and {Arimoto}, M. and {Axelsson}, M. and {Baldini}, L. and others},
    title = "{Fermi and Swift Observations of GRB 190114C: Tracing the Evolution of High-energy Emission from Prompt to Afterglow}",
    journal = {\apj},
    year = 2020,
    month = feb,
    volume = {890},
    number = {1},
    eid = {9},
    pages = {9},
    doi = {10.3847/1538-4357/ab5b05},
    archivePrefix = {arXiv},
    eprint = {1909.10605},
    primaryClass = {astro-ph.HE}
}
```

- **GBM fluence rank** (10 to 1000 keV) among the 82: GRB131014A 7th, GRB140206B 14th, GRB080916C 23rd; 6.0e-5 is not a cut. GRB231129C is about 7.6e-5 erg cm$^{-2}$ in the same band (own estimate, scratch run, good to about 25%).
- **Column names:** `FLUENCE` is the GBM catalog fluence; `gbmFluence` in the CSV is the *LAT* fluence in the GBM time window.
- **If applied:** check the sentences that count bursts, `abstract_short.tex:3` ("in at least one episode of every burst") and `s7:8` ("in all four bursts").

## O. Missing papers (to-do B5) (O1, O2, O3, O5, O6 APPLIED 2026-12-27; O4 to be rewritten after A4)

**Line numbers after this edit.** The numbers in this file are those from before it. In `s1`, add 1 after line 35. In `s6`, add 2 after line 28, 7 after line 43, 8 after line 86 and 10 after line 105. The unapplied drafts L to N are affected; O4 now goes after `s6:50`. `Chen2024` is not in `ref.bib` yet.

PDFs and extracted text: `GRBResearchPaper/Literature Review/B5_2026-12-27/` (git-ignored). Read for the passages that bear on this paper, not cover to cover. All are arXiv versions except Chen et al. (published version), so check quoted numbers of Vereshchagin et al. (arXiv v1) against the journal version.

**O1. Introduction, the low-energy break.** Two errors in the present text:

- `s1:35` cites Ravasio et al. (2018) for "many" spectra; that paper covers one burst, GRB160625B. The sample paper is Ravasio et al. (2019).
- `s1:37` says Burgess et al. (2020) found synchrotron "statistically competitive with phenomenological fits augmented by a blackbody" in "a large Fermi sample". They fitted 19 single-pulse bursts (162 spectra), no blackbody, and state "we do not attempt model comparison".

Replaces `s1:35`; `s1:36` stays:

```latex
\citet{Oganesyan2018} showed that many \ac{GRB} spectra require an additional low-energy break below the spectral peak, and \citet{Ravasio2018} found such a break in the bright Fermi burst GRB160625B.
Among the brightest Fermi bursts, \citet{Ravasio2019} found it in the time-integrated spectra of eight of ten long bursts and in none of ten short ones.
```

Replaces `s1:37`:

```latex
\citet{Burgess2020} fitted a synchrotron model with time-dependent electron cooling to the time-resolved spectra of 19 single-pulse Fermi bursts, and found that it describes about \qty{95}{\percent} of them without a photospheric component, including spectra whose \band\ index exceeds $-2/3$.
```

In `s6:43`, replace `Burgess2020` by `Ravasio2019`: Burgess et al. do not discuss a low-energy shoulder. The citation at `s7:49` is correct.

**O2. GRB080916C, blackbody and $\Gamma$.** Insert after `s6:28` ("The two analyses differ in their time binning ..."):

```latex
\citet{Vereshchagin2022}, also with \ac{GBM} data alone, detect a \bb\ only in the first of their three intervals, from $0$ to \qty{6.98}{\second}, with $kT=41^{+4}_{-3}$~keV and about \qty{5}{\percent} of the flux, in agreement with our EX0 and TR1.
With the method of \citet{Peer2007} they obtain $\Gamma=1080\pm28$ and $r_\mathrm{ph}=(1.34\pm0.27)\times10^{12}$~cm, against our $\Gamma\approx\qtyrange{850}{860}{}$ and $r_\mathrm{ph}=\qtyrange{1.2e12}{1.4e12}{\centi\meter}$ in these episodes at $Y=1$.
```

- Their C-stat gain is about 38 for two parameters (from $-\ln L$ = 2163 and 2144), against 28.93 in our TR1.
- **Why their $\Gamma$ is higher (inference, not stated by them):** their fluxes with $Y=2$ in the equations of Pe'er et al. give $\Gamma=1044$ and $r_0=2.8\times10^6$ cm, close to their 1080 and $2.63\times10^6$ cm; $Y=1$ gives 878 and $8.0\times10^6$ cm. Our EX0 and TR1 at $Y=2$ give 1013 and 1024. Their printed eq. (3) also lacks the factor 2 of Pe'er et al. eq. (4), but that alone does not explain their $r_0$. Kept out of the paper text.

**O3. GRB080916C, magnetisation.** Insert after `s6:105`, so that both sides are cited:

```latex
\citet{Vereshchagin2022} reach the opposite conclusion: they attribute the predicted bright photosphere to the assumption that $r_0$ is set by the variability time, and show that a baryonic fireball with $r_0\approx\qty{2.6e6}{\centi\meter}$ accounts for the weak blackbody.
That radius is itself derived from the blackbody under the fireball assumption, so it shows that a magnetised outflow is not required, not that it is excluded.
```

- They go further and call the blackbody "evidence against the magnetic dominance", because reconnection models predict temperatures above 8 MeV (B\'egu\'e & Pe'er 2015, not read).

**O4. GRB231129C.** Insert after `s6:43`:

```latex
\citet{Chen2024}, with \ac{GBM} data alone, also find a significant \bb\ in \grbtwentythreeeleventwentynineC, but with the two components in the opposite order.
Their \bandbb\ fit from $0.1$ to \qty{8}{\second} has $kT\approx\kev{90}$ and a \band\ peak at \kev{137}, so that the \bb\ forms the upper of the two peaks, whereas in our \tnty\ fit with the same model, $kT\approx\kev{30}$ and the \band\ peak lies at \kev{260}.
```

- The two solutions have nearly the same pair of $\nu F_\nu$ peaks with the roles exchanged:

| T90, Band+BB | Lower peak | Upper peak |
|---|---|---|
| This work (0.384 to 7.296 s) | BB, 119 keV ($3.92\,kT$, $kT=30.5$) | Band, 260 keV |
| Chen et al. (0.1 to 8.0 s) | Band, 137 keV | BB, 352 keV ($kT=89.7$) |

- The Band-only fits agree ($E_\mathrm{p}=195.7$ and 194.7 keV), so the data are not the cause. The cause is a second minimum, confirmed in RMFIT on 2026-12-27 (next point).
- **The refit (A4) is done, and O4 must be rewritten.** SBPL+BB for T90 has a second solution with $kT=79.8\pm2.8$ keV and a C-stat lower by 59.70, so $kT$, $f_\mathrm{BB}$, $\Gamma$ and $r_\mathrm{ph}$ of this burst are in question. The O4 text above describes the old fit. Numbers: `codes-for-paper/hot_blackbody/hot_blackbody.md`.
- Their blackbody carries 31% of the 10 to 1000 keV flux; ours 23% (SBPL+BB) or 14% (Band+BB) in 1 keV to 10 MeV.
- Their $z\approx0.5$ comes from the Amati relation, so it is not a measurement and must not be used here. It lies below our grid ($z\geq1$).
- arXiv:2610.01061 (October 2026) repeats the result ($kT=87.9\pm2.5$ keV, 31%). It shares authors with Chen et al., so it is not an independent confirmation. Optional.

**O5. GRB131014A.** Insert after O4:

```latex
Two earlier studies of \grbthirteentenfourteenA\ also find a thermal component, with properties that depend on the continuum.
\citet{Guiriec2015b} describe it with a cutoff power law of index $+0.6$, broader than a \bb, next to a non-thermal component whose index is fixed at $-0.7$.
In their finely binned \ac{GBM} spectra it carries about half of the total energy, against the $f_\mathrm{BB}\approx\qtyrange{0.07}{0.13}{}$ of our \bb.
\citet{Bordoloi2025} fit \ac{GBM} and \ac{LAT} data with two \band\ functions and a \bb, and interpret the spectrum as inverse Compton scattering of photospheric photons above the photosphere.
Between $1.49$ and \qty{4.65}{\second} their \bb\ has $kT\approx\qtyrange{11}{15}{\kilo\electronvolt}$, close to the \kev{12} that we find in TR2 when the continuum has two breaks.
```

- This supports the paper's main point and the TR2 result: 2SBPL+BB gives $kT=12.3\pm0.6$ keV there.
- Guiriec et al. estimate $z=1.55$ from their own luminosity-hardness relation, assumed universal. Not a measurement; it lies inside our grid.
- Bordoloi & Iyyani assume $z=2.12$ and get $\Gamma\approx400$, $r_\mathrm{ph}\approx1.8\times10^{13}$ cm; ours at $z=2$ are 460 to 710 and $(3.4$ to $7.6)\times10^{12}$ cm.

**O6. Synchrotron fits of two sample bursts.** Macera et al. (2025, arXiv:2501.10507) fit GBM+LAT spectra of GRB080916C (time-resolved) and GRB140206B (0 to 24.8 s) with a synchrotron model and count both among the bursts that need no extra power law. They do not report a test with a blackbody. Insert after `s6:86` ("The thermal interpretation of these two bursts is therefore possible but not required."):

```latex
Consistently, \citet{Macera2025} describe the joint \ac{GBM} and \ac{LAT} spectra of both bursts with a physical synchrotron model, without a thermal component.
```

**Entries for `ref.bib`** (from the DOI records; journal reference of Macera et al. not found, so check ADS):

```bibtex
@article{Guiriec2015b,
    author = {{Guiriec}, S. and {Mochkovitch}, R. and {Piran}, T. and {Daigne}, F. and {Kouveliotou}, C. and {Racusin}, J. and {Gehrels}, N. and {McEnery}, J.},
    title = "{GRB 131014A: A Laboratory for Studying the Thermal-like and Non-thermal Emissions in Gamma-Ray Bursts, and the New $L_i^\mathrm{nTh}$--$E_{\mathrm{peak},i}^\mathrm{nTh,rest}$ Relation}",
    journal = {\apj}, year = 2015, volume = {814}, number = {1}, pages = {10},
    doi = {10.1088/0004-637X/814/1/10}, archivePrefix = {arXiv}, eprint = {1507.06976}
}
@article{Chen2024,
    author = {{Chen}, Jia-Ming and {Zhu}, Ke-Rui and {Peng}, Zhao-Yang and {Zhang}, Li},
    title = "{GRB 231129C: Another Thermal Emission Dominated Gamma-Ray Burst}",
    journal = {\apj}, year = 2024, volume = {972}, number = {2}, pages = {132},
    doi = {10.3847/1538-4357/ad5f93}
}
@article{Vereshchagin2022,
    author = {{Vereshchagin}, Gregory and {Li}, Liang and {B{\'e}gu{\'e}}, Damien},
    title = "{Is magnetically dominated outflow required to explain GRBs?}",
    journal = {\mnras}, year = 2022, volume = {512}, number = {4}, pages = {4846-4851},
    doi = {10.1093/mnras/stac757}, archivePrefix = {arXiv}, eprint = {2201.05062}
}
@article{Ravasio2019,
    author = {{Ravasio}, M.~E. and {Ghirlanda}, G. and {Nava}, L. and {Ghisellini}, G.},
    title = "{Evidence of two spectral breaks in the prompt emission of gamma-ray bursts}",
    journal = {\aap}, year = 2019, volume = {625}, pages = {A60},
    doi = {10.1051/0004-6361/201834987}, archivePrefix = {arXiv}, eprint = {1903.02555}
}
@article{Bordoloi2025,
    author = {{Bordoloi}, Pragyan Pratim and {Iyyani}, Shabnam},
    title = "{Identification and Modeling of Optically Thin Inverse Compton Scattering in the Prompt Emission of GRB 131014A}",
    journal = {\apj}, year = 2025, volume = {994}, number = {1}, pages = {10},
    doi = {10.3847/1538-4357/ae073a}, archivePrefix = {arXiv}, eprint = {2410.11753}
}
@article{Macera2025,
    author = {{Macera}, Samanta and {Banerjee}, Biswajit and {Mei}, Alessio and {Tiwari}, Pawan and {Oganesyan}, Gor and {Branchesi}, Marica},
    title = "{Gamma-ray burst prompt emission spectra at high energies}",
    journal = {arXiv e-prints}, year = 2025, pages = {arXiv:2501.10507},
    archivePrefix = {arXiv}, eprint = {2501.10507}
}
```

## P. Two blackbody solutions: why the hot one is selected (to-do A4) (DRAFT 2026-12-27, not applied)

**The user adopted the hot fits on 2026-12-28.** Apply only after `results.json` and everything derived from it have been regenerated. The T90 numbers of GRB131014A here come from the refits of 2026-12-28 (corrected start of NaI 11). Numbers and files: `codes-for-paper/hot_blackbody/hot_blackbody.md`.

**P1.** Section 4.2, new paragraph after `s4:31` (method):

```latex
A blackbody can lie below or above the peak of the continuum, and the BASE+\bb\ fits of \grbthirteentenfourteenA\ and \grbtwentythreeeleventwentynineC\ have a C-stat minimum for each case.
The two solutions belong to the same model and have the same number of free parameters, so we take the one with the lower C-stat, provided that it is SAFE.
We do not select a BASE+\bb\ fit whose continuum has $\alpha\geq0$: such a continuum may itself be thermal, and the fit does not separate a thermal from a non-thermal component.
```

**P2.** Section 4, results of the two bursts (place to be chosen with the rewritten text):

```latex
In \grbtwentythreeeleventwentynineC\ the solution with the hotter blackbody has the lower C-stat in \tnty, EX0 and TR1, by 59.7, 12.9 and 8.9.
In \grbthirteentenfourteenA\ it has the lower C-stat in TR2 and EX1, by 39.8 and 42.1, while the cooler solution is preferred in \tnty, EX0 and TR1, by 11.3, 3.3 and 4.5.
EX1 contains TR2, so these two episodes are not independent.
The differences in EX0 and TR1 are small in both bursts, so the temperature there is less certain than its statistical error suggests.
The other solution is therefore a secondary minimum of the same model, which is disfavoured but not excluded, and we list both in \cref{tab:two_solutions}.
All results in this paper use the selected solution.
The thermal fraction of \grbtwentythreeeleventwentynineC\ hardly depends on this choice: the median $f_\mathrm{BB}$ is 0.20 to 0.24 with the hotter blackbody and 0.21 to 0.25 with the cooler one.
In \grbthirteentenfourteenA\ it does: the hotter blackbody gives a fraction 1.4 to 3.8 times that of the cooler one in the same episode.
The temperature step in \grbthirteentenfourteenA\ from TR1 ($44.0\pm1.6$~keV) to TR2 ($104.5\pm4.6$~keV) coincides with a change of the preferred solution, and we do not interpret it as heating.
For \grbtwentythreeeleventwentynineC\ the temperature in \tnty, $79.8\pm2.8$~keV, is close to the $\approx90$~keV that \citet{Chen2024} found from the \ac{GBM} data alone for a similar interval.
The high-energy index also changes: with the cooler blackbody it is $-4.44\pm0.27$ in \tnty, steeper than in the selected fits of the other bursts ($-3.1$ to $-2.1$), and with the hotter one it is $-2.89\pm0.04$, as in the fit without a blackbody ($-2.88\pm0.03$).
The preference in \tnty\ comes mainly from the LAT data, which contribute 56 of the 59.7 units; the GBM data alone hardly distinguish the two solutions.
```

**P4** (added 2026-12-28). Section 6, the GBM-only test of GRB131014A (`s6:54` to `s6:80`). The two figures must be regenerated. The temperature range in the first paragraph becomes $\approx$35 to 105 keV, a factor of about 950 to 2850 below the LAT band. The sentence on the agreement becomes:

```latex
The same best-fit model is recovered in the \ac{GBM}-only refit as in the joint fit for every episode (\bandbb\ for \tnty, EX0, TR1, and EX1; \sbplbb\ for TR2), and the fitted $kT_\text{BB}$ agrees within the combined $1\sigma$ uncertainty in every case, e.g. $104.5\pm4.6$\,keV (joint) versus $108.0\pm5.0$\,keV (\ac{GBM}-only) for TR2 and $91.7\pm4.7$\,keV versus $96.8\pm6.3$\,keV for EX1.
The hotter solution is preferred in TR2 and EX1, and the cooler one in \tnty, EX0 and TR1, with or without the \ac{LAT} data.
```

The $\Delta C$ values become 73 to 382 (GBM only), still slightly larger than in the joint fit in all five episodes; the EX1 example becomes 72.5 (joint) against 73.2. "Within $1\sigma$" must read "combined": in EX1 the difference is 1.1 times the joint error alone.

**P3** (table written 2026-12-28). Appendix, new subsection before "\twosbpl\ fits" (`main.tex:83`):

```latex
\subsection{Two blackbody solutions}
\label{subsec:two-solutions}
\Cref{tab:two_solutions} lists both solutions of the BEST model in the eight episodes of \grbthirteentenfourteenA\ and \grbtwentythreeeleventwentynineC\ with a selected \bb\ component.
The solution that is not selected has the same model, data and number of free parameters, and it is not used for any other result in this paper.
In EX0 and TR1 of \grbthirteentenfourteenA\ the hotter solution is not SAFE and has $\alpha\geq0$, so it could not be selected even with a lower C-stat.
\input{tex_files/generated/two_solutions_table}
\newpage
```

- Table: `codes-for-paper/hot_blackbody/two_solutions_table.tex`, made by `two_solutions.py` (full precision in `two_solutions.csv`). It gives $kT$, $\alpha$, $\beta$, C-stat/DOF, $\Delta C$ and $f_\mathrm{BB}$. No radii or Lorentz factors are derived for the solution that is not selected.
- The script stops if the two fits of an episode differ in detectors, channels or intervals; all eight pairs agree.
- $f_\mathrm{BB}$ of the selected solution is read from `bb_flux_fraction.csv`. For the other one it comes from the same kind of Monte Carlo, except that $\alpha>0$ draws are kept.
- The cool 2SBPL+BB fits are not in the table: no 2SBPL+BB fit is accepted.
- When applied: in `table_registry.yaml` and `seed_registry.yaml` move the entry from `unused` to `active`, then regenerate the seed table and sync.

**Why the hot solution, in order of weight:**

1. **Lower C-stat within one model.** It is the best fit of the model already selected, not a choice between models, so the 28.74 threshold does not apply. The same rule keeps the cool solution in GRB131014A T90, EX0 and TR1.
2. **The high-energy index (point raised by the user).** Of the 21 other selected fits with such an index, none is steeper than $-3.11$. The cool fits of GRB231129C are ($-4.44$, $-3.48$ and $-4.20$ in T90, EX0 and TR1); the hot ones are not ($-2.89$, $-2.82$, $-3.06$).
3. **Chen et al. (2024)**, for GRB231129C only. They fitted the GBM data alone, over a similar interval, so they reach the hot solution without the LAT; but the GBM data are the same burst and instrument as ours, so this is support and not an independent measurement.

**What a referee can object to:**

- Points 1 and 2 are not independent in GRB231129C T90. The steep index is what makes the cool fit underpredict the LAT counts (0.10 against 11), and the LAT part gives most of the C-stat gain. Do not present them as two separate proofs. The hot fit still predicts only 1.5.
- A steep index is unusual, not excluded, so it is no ground for rejecting a fit. With a power law added to both solutions (approximate, `hot_blackbody/APPROX_PLBB.md`, not to be quoted) the hot one stays preferred in GRB231129C T90 with SBPL, by about 21, but not with Band or CPL.
- In GRB231129C T90 the CPL+BB fit prefers the cool solution by 18.1.
- In the joint fits of GRB131014A T90, EX0 and TR1, hot SBPL+BB is 3.8, 8.4 and 7.0 lower than the selected cool Band+BB. Answer: Band is the better continuum, and without the LAT hot SBPL+BB is 23.8, 11.2 and 13.0 higher.
- The hot continuum is harder than the synchrotron limit ($\alpha=-0.31$ in T90, against $-0.73$).
- For GRB131014A the hot solution in TR2 and EX1 does not depend on the LAT (GBM only: lower by 28.4 and 26.9). There is no published support for it in the papers read for section O, and the index argument is weak: TR2 goes from $-3.11$ to $-2.71$ and EX1 from $-2.80$ to $-2.52$.

**Wording to keep:** the blackbody is required and its best-fit temperature is the hot one. Do not write that the cool one is ruled out. The rise of the selected $kT$ in GRB131014A from TR1 (44 keV) to TR2 (105 keV) comes from the change of solution and must not be described as heating.

`Chen2024` is not in `ref.bib` yet (see section O). O4 must be rewritten to agree with P2.

## Checks on the drafts

- C-stat values and temperatures were read from `two_sbpl_results.csv` on 2026-12-26; the differences are computed from them.
- The $p$ values are $\chi^2$ with two degrees of freedom: 12.14 gives 0.0023, 2.75 gives 0.25.
- "At least $14\sigma$": $\alpha_1$ is $-0.247\pm0.013$, $-0.486\pm0.013$ and $-0.212\pm0.018$, which is 31, 14 and 25$\sigma$ from $-2/3$. The smallest is 13.996, so the paper says "about $14\sigma$ or more".
- Compiled on 2026-12-27 without errors or undefined references.

## After approval

- [x] Apply the drafts to the paper, and sync the regenerated table (`sync_paper_assets.py`) in the same step as C0.
- [x] (Reworded where needed: `main.tex:72`, `s6:12,95,98`, `s7:22,24`, new line numbers.) Read `s6:7-16`, `s6:37`, `s6:84-87`, `s7:10-18` and `s4:119-152` once more: they use "required", "detected" and "present" for blackbody components, now in the sense of decision 3.
- [x] Add a `VERIFY.md` entry (next number: V-054) and update `HANDOFF.md`.
