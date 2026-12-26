# Outflow section — the $\eta\geq\eta_*$ assumption: draft sentences

Written 2026-12-13. Belongs to the **Stage 2 branch assumption** item of `REVIEW_FINDINGS.md` §4.
**Status: approved by the user and applied to the paper on 2026-12-13 (V-049, confirmed in the PDF 2026-12-26).** One change from the draft: in D, "at the fiducial $z=2$" was added to the sentence with "two at $10^{9}$ cm and six at $10^{10}$ cm", because at $z=7$ the counts are five and seven. The paper sources are the current wording; the blocks below are the record of the drafts.
Numbers: `codes-for-paper/outflow_composition/eta_branch_check.csv` (adopted redshifts, 10 keV test band, median $\Gamma_\mathrm{min}$); method note `outflow_composition.md` §6.8.

## To do

- [x] User reviews drafts A–H.
- [x] Applied; `eta_branch_check.py` added to the runner registry. No seed entry: it reuses the stage 2 script's seed.
- [x] Add a `VERIFY.md` entry; mark V-048 item 8 (the old "does not depend on the choice of $R_0$" sentence) superseded.
- [x] Done 2026-12-14, not quoted in the paper (user's decision). Optional: compute $\Gamma_\mathrm{min}$ for GRB080916C TR4, EX1, TR5 (left out of the opacity table by the 1 GeV floor) and test them too.
- [ ] Then decide on shortening the section. *2026-12-27:* Claude proposes removing it (sections 5.7 and 6.3, appendix C) and keeping one paragraph in section 6.2; draft and full list of edits in `REWRITE.md` section H. Decision open: user and co-author. If it is accepted, the sentences below leave the paper.

## Draft sentences (LaTeX, one sentence per line)

**A. `abstract.tex`, the sentence on the thirteen episodes without a blackbody.** Replace it with

```latex
For the thirteen episodes without a blackbody, the bound of \citet{ZhangPeer2009}, which takes the dimensionless entropy of the outflow to be at least its critical value, evaluated at assumed base radii of $10^{8}$--$10^{10}$ cm, gives $1+\sigma_\mathrm{min} \approx 4.5$--$40$ for GRB 080916C, $3.1$--$16$ for GRB 140206B and $2.2$--$6.4$ for GRB 231129C over $1 \leq z \leq 7$.
For two episodes of GRB 080916C, the Lorentz-factor limits show that a magnetised outflow is required without that assumption.
```

**B. `section-5`, after `eq:zp_eta_star`.** Insert, and change the start of the next sentence from "On this branch" to "With $\eta\geq\eta_*$,"

```latex
For a pure fireball $\eta$ is at least the Lorentz factor, so the opacity limits of \cref{sec:lorentz} guarantee this branch only where $\Gamma_{\min}\geq\eta_*$, which holds for no episode at $R_0=10^{8}$ or $10^{9}$~cm.
We adopt it for the bound and examine the other branch below.
```

**C. `section-5`, two openings.**

```latex
With $\eta\geq\eta_*$, all thirteen episodes require $\sigma>0$ at all three radii.
```

```latex
With $\eta\geq\eta_*$, the values are also conditional on $R_0$, but the need for magnetisation is not.
```

**D. `section-5`, new paragraph after "With $L_\gamma$ integrated over the rest-frame band instead, ... still above unity."**

```latex
On the other branch, $\eta<\eta_*$, adiabatic expansion lowers both the luminosity and the temperature of the blackbody of a pure fireball by the factor $(\eta/\eta_*)^{8/3}$~\citep{ZhangPeer2009}.
For each episode with an opacity limit we therefore searched for a value $\Gamma_{\min}\leq\eta<\eta_*$ at which this blackbody stays at or below the best-fit spectrum across the test band.
For TR2 and TR3 of \grbzeroeightzeroninesixteenC\ there is no such value at any of the three radii, so these two episodes require $\sigma>0$ on either branch.
For the seven episodes of \grbfourteenzerotwozerosixB\ and \grbtwentythreeeleventwentynineC\ with a limit such a value exists at $R_0=10^{8}$~cm, so their need for magnetisation rests on $\eta\geq\eta_*$.
At larger radii some of these seven are excluded as well, two at $10^{9}$~cm and six at $10^{10}$~cm.
The remaining four episodes have no tabulated limit and are not tested.
These statements use the single-zone limits, which are likely to be high; if they are lower by a factor of $3$, TR2 of \grbzeroeightzeroninesixteenC\ remains excluded at $10^{9}$ and $10^{10}$~cm and TR3 only at $10^{10}$~cm.
```

**E. `section-5`, Caveats, second sentence.** Replace with

```latex
The base radius is assumed in both methods, $f_\gamma$ and $\delta$ in the inversion, and $\eta\geq\eta_*$ in the bound, and three bursts rely on assumed redshifts throughout.
```

**F. `section-6`, the GRB140206B sentence.** Replace with

```latex
For \grbfourteenzerotwozerosixB\ the bound ($3.1$--$16$ over the three radii and $1\leq z\leq7$) requires, for the adopted $L_\gamma$ band and $\eta\geq\eta_*$, $\sigma\gtrsim2$ in every episode without a blackbody, which is in line with the high magnetisation invoked above to explain the non-detection of its thermal component after the earliest episodes.
This does not exclude a thermal peak broadened by sub-photospheric dissipation, or, at $R_0=10^{8}$~cm, a pure fireball with $\eta<\eta_*$.
```

**G. `section-6`, first limitation, second sentence.** Replace "The requirement $\sigma>0$ does not depend on that choice: ..." with

```latex
For $\eta\geq\eta_*$ the requirement $\sigma>0$ does not depend on that choice, but without that assumption it holds at all three radii only for TR2 and TR3 of \grbzeroeightzeroninesixteenC\ (\cref{subsec:outflow-composition}).
```

**H. `section-7`, the sentence on the thirteen episodes without a blackbody.** Replace with

```latex
For the thirteen episodes without a blackbody, the bound of \citet{ZhangPeer2009}, evaluated at assumed base radii of $10^{8}$--$10^{10}$\,cm, gives $1+\sigma_\mathrm{min}\approx4.5$--$40$ in \grbzeroeightzeroninesixteenC, $3.1$--$16$ in \grbfourteenzerotwozerosixB\ and $2.2$--$6.4$ in \grbtwentythreeeleventwentynineC\ over $1\leq z\leq7$ when the dimensionless entropy is at least its critical value; these are floors on the magnetisation at the assumed radius.
Without that assumption, the opacity limits still require a magnetised outflow at all three radii for TR2 and TR3 of \grbzeroeightzeroninesixteenC.
```

The stage 2 table caption already states the branch and needs no change.
