# Rewrite after the 2SBPL test: draft sentences

Written 2026-12-26 by Claude. **Status: APPLIED to the paper on 2026-12-27, after the user reported that the co-author agrees with the 2SBPL version. Kept as a record; the `.tex` files are now the reference.**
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

## Checks on the drafts

- C-stat values and temperatures were read from `two_sbpl_results.csv` on 2026-12-26; the differences are computed from them.
- The $p$ values are $\chi^2$ with two degrees of freedom: 12.14 gives 0.0023, 2.75 gives 0.25.
- "At least $14\sigma$": $\alpha_1$ is $-0.247\pm0.013$, $-0.486\pm0.013$ and $-0.212\pm0.018$, which is 31, 14 and 25$\sigma$ from $-2/3$. The smallest is 13.996, so the paper says "about $14\sigma$ or more".
- Compiled on 2026-12-27 without errors or undefined references.

## After approval

- [x] Apply the drafts to the paper, and sync the regenerated table (`sync_paper_assets.py`) in the same step as C0.
- [x] (Reworded where needed: `main.tex:72`, `s6:12,95,98`, `s7:22,24`, new line numbers.) Read `s6:7-16`, `s6:37`, `s6:84-87`, `s7:10-18` and `s4:119-152` once more: they use "required", "detected" and "present" for blackbody components, now in the sense of decision 3.
- [x] Add a `VERIFY.md` entry (next number: V-054) and update `HANDOFF.md`.
