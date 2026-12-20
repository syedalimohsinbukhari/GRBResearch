# PDF checklist (2026-11-26)

**Status 2026-12-10:** every ticked item is recorded in V-023 to V-028 (now in `HISTORIC_VERIFY_2026-12-10.md`); the unticked items of "Discussion and conclusions" moved to V-034, and this file is no longer the working list.

Consolidates the six PENDING entries of `VERIFY.md` into one pass, with expectations overtaken by later changes removed.
Written against `GRBResearchPaper` `9f32dd3`. `VERIFY.md` remains the record; this file is the working list.

## Setup (`GRBResearchPaper/main.tex`)

1. Comment out `\usepackage[draft]{graphicx}` and enable `\usepackage{graphicx}`.
2. Uncomment the abstract, sections 1–4, 6 and 7, and the whole appendix block.
3. Run `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`.

A test build of this setup (with draft graphics) had no undefined references and no overfull horizontal boxes; its one label warning is a duplicate "GRB" acronym label that predates these changes.
Numbers and pages below come from that build, so pages may shift slightly.

**Section 5 appears as section 6** in that build, because `abstract.tex` uses `\section{Abstract}`.

## Throughout

- [x] No "??"; equations and tables stay inside their columns

## Abstract and introduction (p.1–3)

- [x] Abstract: $f_\text{BB}$ ratios 3.0–4.9 and 2.1–3.3; thermal $\Gamma$ over the limits 1.8–2.3 and 3.9–6.6
- [x] Introduction, Guiriec et al. (2011) sentence: $kT = 38\pm4$ keV, $4\pm2\%$ of the total flux, "appear to vary independently"

## Section opening to 6.3 (p.9–13)

- [x] Opening paragraph covers all the subsections, references resolve
- [x] Eq. 1 (SBPL peak energy) fits the column and cites Kaneko et al. (2006)
- [x] Rewritten peak-energy and lower-index text reads well
- [x] Figs. 6 and 7: y-axes read "Lower spectral index" and "Higher spectral index"
- [x] 6.2: the integration is described as numerical (Simpson, $10^3$ energies), nothing "computed analytically"
- [x] 6.2: new $E_\text{iso}$ paragraph ($3.61\times10^{54}$ erg for GRB080916C T90) and the TR5 sentence
- [x] Eq. 6 fits the column; half-width 0.60 dex stated
- [x] 6.3: TR6 outside $2\sigma$ at every redshift, EX0 at $z=1$, TR1 at $z=1$ and marginally at $z=2$
- [x] Fig. 8: x-axis reads $E_{i,\mathrm{peak}}$ [MeV]; the caption has the sentence beginning "Each point is"

## 6.4 Opacity (p.13–17)

- [x] Eqs. 8–22 render; Limit A gives the general condition first and the closed form after it
- [x] Norris et al. (2005) is cited and appears in the bibliography
- [x] After Eq. 17, in order: reason for using the onset, figure reference, sentence on overlapping pulses
- [x] Fig. 9 (pulse fits): readable, near its text, legends clear of the pulses
- [x] Table 5: Limit A 412, 377, 390, 741, 546; caption gives the episode selection and the method
- [x] Tables 6 and 7: method sentence in the caption; GRB140206B T90 at $z=1$ reads 76.8 (A) and 27.4 (B)
- [x] 6.4.5: Limit A lower than the closed form by 19%, 7% and up to 2%, higher by 4%, 19% and 15%
- [x] 6.4.5: Limit B higher than the closed form by 26%, 21%, about 6% and 2%; otherwise within 1%
- [x] The two sweep tables do not land awkwardly around 6.4.5

## 6.5 Blackbody fraction (p.17–20)

- [x] Eqs. 23–32 render
- [x] Only the thermal flux is called bolometric; a 10 GeV upper limit lowers $f_\text{BB}$ by 17–33%, 13–14% and about 3% or less
- [x] Ratios 3.0–4.9 and 2.1–3.3; the BAND+BB T90 value is $0.142^{+0.015}_{-0.014}$
- [x] Figs. 10 and 11 match their captions
- [x] Fig. 10: the GRB080916C T90 band is slightly taller above the line than below
- [x] Table 9 is legible and near the comparison text

## 6.6 Photosphere (p.20–25)

- [x] Eqs. 33–43 render; Eq. 38 in two rows, Eq. 41 over two lines
- [x] $r_\text{ph} > r_s$ is stated as an assumption (Eq. 39)
- [x] Eq. 40 and its text: 5–11%, 25–45%, at most 4% and 21%
- [x] Ratios 1.8–2.3 and 3.9–6.6; other bursts 1.1–3.0 and 2.7–9.4 (GRB140206B 2.6–3.0 over Limit A)
- [x] Fig. 13: caption says five episodes and "two lower bounds"; figure matches Table 5
- [x] Fig. 14 matches Tables 6 and 7
- [x] Table 11 is legible and near its paragraph
- [x] Radii compared with $(1.1\pm0.3)\times10^{12}$ cm and $5.6\times10^{11}$–$1.4\times10^{12}$ cm; higher bursts by 2.4–14, offset growing towards $z=7$

## 6.7 Outflow composition (p.24–30)

- [x] Eqs. 44–58 render; Eq. 47 over two lines
- [x] The six regimes are introduced before the two that cannot be inverted
- [x] Table 12 is legible, near its equation, and each regime header shows $C$, $kT_\text{ref}$ and $F_\text{ref}$
- [x] $f_\gamma=0.5$ cites Gao & Zhang and corresponds to $Y=2$; around Eq. 50: 0.97–0.98 and 1.94–1.96
- [x] Threshold text after Eq. 51 (factor 0.35, median, further 0.7–1) is consistent with Fig. 12: the GRB080916C $r_0\approx10^{7}$ cm (Fig. 12, top-left panel), lowered by these two factors, gives the $\approx3\times10^{6}$ cm quoted in the text and drawn as the dotted line in Fig. 15
- [x] Table 13 footnote says "rapid acceleration ends"
- [x] No regime at $10^9$ cm for GRB080916C T90 and for the leading excess of GRB140206B
- [x] Bound method: "$f_\gamma=1$ and $Y=1$"; $\delta t_\text{ob}$ is defined
- [x] Band factor reads "multiply the values by factors of 0.35 to 1.8"
- [x] Caveats: both luminosity conventions stated; flux fraction 0.97–1.00 for the other two bursts

## Discussion and conclusions (p.28–34)

- [ ] Discussion: GRB231129C strongest in the rest frame, the other three overlap there
- [ ] Discussion: same literature radii as 6.6, no "squarely within"
- [ ] Discussion: $\Gamma_{\min}$ 377–412; $t_\text{v}\approx1.2$ s and 8.9 s against Abdo et al.'s 2 s and 20 s; no "same photon"
- [ ] Discussion, third limitation: states both luminosity conventions
- [ ] Conclusions: 3.0–4.9, 2.1–3.3, $\Gamma_{\min}$ 377–741, ratios 1.8–2.3 and 3.9–6.6

## Appendix (p.44)

- [x] Seed table has the row "$f_\text{BB}$ with the alternative continuum model"

## Failed items and remarks

