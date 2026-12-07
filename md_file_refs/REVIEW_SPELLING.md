# Spelling and proofreading review of the manuscript (2026-11-26)

Scope: `main.tex`, `tex_files/*.tex`, the `\input` tables in `tex_files/generated/`, the four sample-burst appendix tables, the 19 PNGs the build uses, `main.bbl` and the cited entries of `ref.bib` (79 keys).
`lorentz_table.tex` and `lorentz_table_limit_b.tex` are not `\input` and were not reviewed.
No existing file was edited and no LaTeX build was run.
Rendered effects described below are inferred from the source and still need a look in the PDF.
Paper paths are relative to `GRBResearchPaper/`; generator paths are relative to `GRBResearchWork/`.
`aspell` was run as a supplement and found no additional misspellings.
No doubled words were found.

## A. Definite spelling mistakes and typos

### Section files (visible rendering faults first)

- **A1** `tex_files/section-2-grb-observations.tex:11` -- `determined to be \qty{4.35} through` -> `determined to be $z=4.35$ through`.
  `\qty` takes two arguments, so the "t" of "through" is read as the unit (expected output "4.35 t hrough").
- **A2** `tex_files/section-5-data-analysis.tex:123` -- `The quoted \eiso values` -> `The quoted \eiso\ values` (space is swallowed: "E_iso values" runs together).
- **A3** `tex_files/section-5-data-analysis.tex:124` -- `the derived \eiso values` -> `the derived \eiso\ values`.
- **A4** `tex_files/section-5-data-analysis.tex:605` -- `\grbzeroeightzeroninesixteenC ($z=4.35$)` -> `\grbzeroeightzeroninesixteenC\ ($z=4.35$)` (prints "GRB080916C(z = 4.35)").
- **A5** `tex_files/section-5-data-analysis.tex:153` -- `($E_\text{ iso}$)` -> `($E_\text{iso}$)`.
- **A6** `tex_files/section-3-data-preparation-and-analysis.tex:14` -- `a polynomial of \SIrange{1}{4}{\degree}` -> `a polynomial of degree 1--4` (as written it prints angle degrees).

### Missing, extra, wrong or misordered words

- **A7** `tex_files/section-1-introduction.tex:36` -- `This low-energy break is well described by a triple power law they term 2SBPL, and interpreted it as` -> `They described this low-energy break with a triple power law, which they term 2SBPL, and interpreted it as`.
- **A8** `tex_files/section-2-grb-observations.tex:17` -- `The on ground analysis for \ac{LAT} put it at \radec{100.5}{-19.1} respectively, with` -> `The on-ground analysis for \ac{LAT} put it at \radec{100.5}{-19.1}, with`.
- **A9** `tex_files/section-3-data-preparation-and-analysis.tex:4` -- `For the analysis, we used the data from the Fermi-\ac{GBM} and \ac{LAT} for our spectral analysis, covering` -> `For our spectral analysis, we used data from the Fermi-\ac{GBM} and \ac{LAT}, covering`.
- **A10** `tex_files/section-3-data-preparation-and-analysis.tex:15` -- `provided by the~\cite{GRB231129C_GCNCircular_LATDetectionArimoto}` -> `provided by~\citet{GRB231129C_GCNCircular_LATDetectionArimoto}`.
- **A11** `tex_files/section-3-data-preparation-and-analysis.tex:33` -- `given in the section~\ref{subsec:lat-data}` -> `given in Section~\ref{subsec:lat-data}`.
- **A12** `tex_files/section-3-data-preparation-and-analysis.tex:75` -- `we used the Pass 8 with \verb|P8R3_TRANSIENT020E_V3| event class.` -> `we used Pass 8 data with the \verb|P8R3_TRANSIENT020E_V3| event class.`
- **A13** `tex_files/section-3-data-preparation-and-analysis.tex:82` -- `The galactic and isotropic templates were modeled using \verb|iso_P8R3_TRANSIENT020E_V3| and \verb|gll_iem_v7.fits|, respectively.` -> `The Galactic and isotropic templates were modeled using \verb|gll_iem_v07.fits| and \verb|iso_P8R3_TRANSIENT020E_V3|, respectively.`
  The file order is reversed relative to "respectively".
  Doubtful: `v7` against `v07` (the public Fermi file is `gll_iem_v07.fits`; no XML model file was found in the analysis repo to confirm which was used).
- **A14** `tex_files/section-3-data-preparation-and-analysis.tex:119` -- `at \SI{10}{\second} mark.` -> `at the \SI{10}{\second} mark.`
- **A15** `tex_files/section-4-joint-analysis-results.tex:27` -- `the criteria requires a $\Delta\text{C-stat} \geq 28.74$ unit.` -> `the criterion requires $\Delta\text{C-stat} \geq 28.74$ units.`
- **A16** `tex_files/section-4-joint-analysis-results.tex:28` -- `For BASE model and a two-component extension` -> `For a BASE model and its two-component extension`; `the criteria increases to a` -> `the criterion increases to`.
- **A17** `tex_files/section-4-joint-analysis-results.tex:52` -- `most of its BEST model leaning` -> `most of its BEST models leaning`.
- **A18** `tex_files/section-4-joint-analysis-results.tex:53` -- `black body augmentation` -> `blackbody augmentation`.
- **A19** `tex_files/section-4-joint-analysis-results.tex:81` -- `show presence of a thermal component` -> `show the presence of a thermal component`.
- **A20** `tex_files/section-4-joint-analysis-results.tex:88` -- `Across all the time-resolved and excess emission episodes.` is a sentence fragment (its ending is commented out on line 89) -> e.g. `Across all the time-resolved and excess emission episodes, the \ac{GRB} shows a preference toward BB-augmented models.`
- **A21** `tex_files/section-4-joint-analysis-results.tex:104` -- `is statistically better fit in all but two remaining intervals.` -> `is a statistically better fit in all but the two remaining intervals.`
- **A22** `tex_files/section-4-joint-analysis-results.tex:121` -- `the burst having statistically significant BB components` -> `both bursts have statistically significant BB components`.
- **A23** `tex_files/section-5-data-analysis.tex:76` -- `do not exhibit a distinct shoulder like pattern visible in` -> `do not exhibit the distinct shoulder-like pattern visible in`.

### Captions that contradict their figure

- **A24** `tex_files/section-5-data-analysis.tex:594` -- `Base radius $r_0$ (left), bulk Lorentz factor $\Gamma$ (middle), and photospheric radius $r_\mathrm{ph}$ (right)` -> `... (top left), ... (top right), and ... (bottom left)`.
  The figure `pe_er_photosphere.png` is a 2x2 grid with the legend in the fourth cell.
- **A25** `tex_files/section-6-discussion.tex:54` -- `the joint \ac{GBM}+\ac{LAT} fit (gold)` -> `(red)`.
  The markers in `gbm_only_refit_delta_cstat.png` are red.

### Generated tables

- **A26** `appendices/table_{080916C,131014A,140206B,231129C}_large.tex:7` -- `The values in parenthesis are the uncertainty in the measured parameter.` -> `The values in parentheses are the uncertainties in the measured parameters.`
  Fix in `src/grb_research/log_to_latex_parser.py:524` (run through `generate_table_from_log.py`).

### Figures

- **A27** `images/light_curves/*_lightcurve.png` (all four), x label -- `Time since trigger [T0]` -> `Time since $T_0$ [s]` (T0 is shown as the unit).
  Fix in `light_curves/make_lightcurve.py:110`.
- **A28** `images/section6/gbm_only_refit_delta_cstat.png`, y label -- renders `ΔC−stat` with a minus sign -> `ΔC-stat` with a hyphen.
  Fix in `codes-for-paper/gbm_only_refit/gbm_only_refit.py:513`: `r"$\Delta C$-stat (BASE $\to$ BASE+BB)"`.

### Bibliography, printed in the reference list

- **A29** `ref.bib:685` -- `Meszaros, P.` (Rees2005) -> `M{\'e}sz{\'a}ros, P.`
- **A30** `ref.bib:1209` -- `{Gecam Team}` -> `{GECAM Team}`.

### Bibliography, source only (not printed with the current `aa.bst` output)

- **A31** `ref.bib:765` -- `NEW LiNT–Epeak,irest,NTRELATION` (garbled title) -> restore from ADS (an `L^{Non-Thermal}-E_{peak}^{rest,Non-Thermal}` relation; confirm the exact form there).
- **A32** `ref.bib:1064` and `ref.bib:1126` -- `Konus-wind observation` -> `Konus-Wind observation`.
- **A33** `ref.bib:1233` -- `Bepicolombo`, `Mgns`, `Grb`, `Swift-Bat`, `Ipn` -> `BepiColombo`, `MGNS`, `GRB`, `Swift-BAT`, `IPN`.
- **A34** `ref.bib:1422` -- `{Meszaros}, P.` (Guiriec2013) -> `M{\'e}sz{\'a}ros`.
- **A35** (doubtful) `ref.bib:413` -- the Abdollahi2019 author list has mangled or truncated surnames (`Kovac'evic'`, and particles dropped from names such as `Di Lalla`, `Di Mauro`, `Saz Parkinson`).

### Doubtful, in text

- **A36** (doubtful) `main.tex:69` and the four appendix captions at line 8 -- `light gray strip` -> `light gray stripe` or `light gray shading`.
- **A37** (doubtful) `ref.bib:663` `Paczynski` -> `Paczy{\'n}ski`; `ref.bib:1257` Czech and Hungarian names lack diacritics (this may match the GCN circular as issued).

## B. Consistency

### B1. British and American spelling

American is the dominant variant by number of distinct words (about 24 against 15) and is used throughout Sections 1--4 and most of Section 6.
Raw counts are close (39 British, about 32 American excluding official names and the repeated appendix caption), only because `magnetisation` occurs 20 times.
To standardise on American, change the following.

| Current | Use | Locations (file:line) |
|---|---|---|
| magnetisation / magnetised | magnetization / magnetized | `abstract.tex:13`; `section-5:9,682,715,780,791,812,819,835,836,860,887`; `section-6:78,80,82,87,88`; `section-7:28,29`; `generated/outflow_stage1_table.tex:5`; `generated/outflow_stage2_table.tex:5` (generators `codes-for-paper/outflow_composition/tables/stage1_to_latex.py`, `stage2_to_latex.py`) |
| normalisation / normalised | normalization / normalized | `section-5:123,259,391,408` (`normalization` at 167, `normalized` at 300) |
| parameterised | parameterized | `section-5:25` |
| realisations | realizations | `section-5:449` |
| catalogue (twice) | catalog | `section-5:112` |
| uncatalogued | uncataloged | `section-2:20,40` |
| coloured, colour | colored, color | `section-5:295` |
| behaviour | behavior | `section-6:6` |
| analysed | analyzed | `section-6:21` |
| modelling | modeling | `section-7:35` (`modeling` at 39) |
| towards | toward | `section-4:52`; `section-5:671` (`toward` at `section-5:208`) |
| onwards | onward | `section-5:54` (`onward` at `section-6:14`) |

If British is preferred instead, the main American forms are `analyzed` (1:16), `characterized` (1:17, 5:168), `thermalizing` (1:10), `Comptonized/Comptonizes` (1:19, 6:70), `multicolor` (1:24), `localization/localized` (2:9,30,38,46), `behavior` (2:43), `modeled` (3:14,78,81,82; 4:9), `catalog` (3:15,78), `colored` (3:53), `linearized` (5:154), `artifact` (6:12), `characterizations` (6:20), `favors` (6:37), `magnetization` (6:67), `gray`, and `summarize` (`photospheric_table.tex:9`).

### B2. Hyphenation and compounds

- **B2.1** `isotropic equivalent` -> `isotropic-equivalent`: `section-1:39`; `section-5:153,176,197`; `generated/amati_relationship_table.tex:5` (`amati_relationship/csv_to_latex.py:112`); `generated/amati_relationship_unknown_z_table.tex:5` (`csv_to_latex_unknown_z.py:55`).
- **B2.2** `power-law` used as a noun against `power law`: `section-4:8` `the power-law (\pl)` -> `the power law (\pl)`; `abstract.tex:4` should read `power-law ... continuum models`.
- **B2.3** `cut-off power law` (`section-4:8`) against `cutoff power law` (`abstract.tex:4`, `section-1:43`).
- **B2.4** `The highest energy \ac{LAT} photons` (`section-5:7`) -> `highest-energy`.
- **B2.5** `field of view boundary` (`section-3:101`) -> `field-of-view boundary`.
- **B2.6** `Time integrated:` (appendix tables, line 39) -> `Time-integrated:`; generator `src/grb_research/log_to_latex_parser.py:205`.
- **B2.7** `re-fit`, `re-fitting` (`section-6:22,39`) against `refit`, `refitting` (`section-5:301,362`; `section-6:45,54,60`).
- **B2.8** (doubtful) `fireball optical depth evolution` (`section-6:74`, `section-7:17`) -> `optical-depth evolution`.

### B3. Capitalisation

- **B3.1** `C-Stat` (`section-4:92,93,119`; appendix headers line 26, generator `log_to_latex_parser.py:551`) -> `C-stat`.
- **B3.2** `$\Delta$C-stat` (`main.tex:69`), `\dcstat` (italic C), `$\Delta C\text{-stat}$` (Sections 6, 7, abstract) and `$\Delta\text{C-stat}$` (Section 4) give three different typefaces; use `\dcstat` everywhere.
  `$\Delta C$` alone appears at `section-6:92` and in `outflow_partner_table.tex`.
- **B3.3** `$K$-correction` (`section-5:138`) against `$k$-correction` (`section-5:102,118`).
- **B3.4** Headings mix title case and sentence case.
  Title case: `Joint Analysis`, `Spectral Energy Distributions`, `Physics Calculations`, `Isotropic Energy`, `Blackbody Fractional Flux Contribution`, `Photospheric Radius and Bulk Lorentz Factor`, and the first two headings of Section 6.
  Sentence case: the rest (e.g. `Data preparation`, `Peak energy`, `Outflow composition`).
- **B3.5** `\cref` prints lower-case "table/section/figure" mid-sentence, while manual references print `Table~`, `Section~`, `Figure~` (and `table~`, `figures~`, `section~` at `section-3:31,32,53,83`, `section-5:4`).
  Choose one form (`cleveref` option `capitalise`, and fix the manual ones).
- **B3.6** `safe` (`section-4:54`) -> `SAFE`; `base model` (`section-4:92`) -> `BASE model`.
- **B3.7** `\textsc{RMFIT}`, `\textsc{SAFE}`, `\textsc{BEST}` in `abstract.tex:3,6`; plain capitals elsewhere.
- **B3.8** `tex_files/glossary.tex:2` -- `Burst And Transient Source Experiment` -> `Burst and Transient Source Experiment`.
- **B3.9** `glossary.tex:7` defines `Gamma-ray Burst`, so a capitalised common noun appears mid-sentence -> `Gamma-ray burst` or `gamma-ray burst` (the title then needs its own capitals).
- **B3.10** (doubtful) `glossary.tex:4` -- `Compton Gamma-ray Observatory`; the mission name is usually written `Compton Gamma Ray Observatory`.
- **B3.11** Figure axis `assumed redshift z` (`gamma_comparison_unknown_z.png`; `lorentz_factor/gamma_comparison_unknown_z_plot.py:170`) against `Redshift z` elsewhere.

### B4. Instrument, model, burst and symbol names

- **B4.1** `GRB 080916C` with a space (`abstract.tex:2,9,10,11,12,15`) against `GRB080916C` everywhere else.
- **B4.2** `\textit{Fermi}` (`abstract.tex:2`, `section-5:167`) against roman `Fermi` elsewhere.
- **B4.3** `Swift/XRT` (`section-2:20`) against `Swift-XRT` (`section-2:44`).
- **B4.4** `UTC` (`section-2:16`) against `UT` (`section-2:5,29,36`).
- **B4.5** `T90` as plain text (`section-5:509,511,655,896`; `section-6:92`) against `\tnty` / `$T_{90}$`; also literal `$T_{90}$` instead of `\tnty` at `section-6:73`, `section-7:16`.
  Tables and figures use `T90` as an episode label, which is fine if stated.
- **B4.6** Time-resolved episode labels take four forms: `TR1` (text), `TR 1` (`lat_info_table.tex`, `LAT_analysis/csv_to_latex.py:91`), bare `1` (`time_integrated_table.tex:30-59`, `time_integrated_table/time_integrated_table.py:90`), and `Episode I` (appendix tables, `log_to_latex_parser.py:224-228`).
- **B4.7** Model names: `Band` and `Band+BB` (text) against `BAND`, `BAND+BB` (figures) and `BAND_BB`, `SBPL_BB` with underscores in `gao_zhang_inversion.png` (`outflow_composition/gao_zhang_inversion_plot.py:84`).
- **B4.8** `Amati relationship` (`section-5:150,195`) against `Amati relation` (`section-1:39`, `section-5:153,154`, seed table).
- **B4.9** `$E_p$` (`section-1:19`; `section-5:6,24,28,34`) against `$E_\text{p}$` elsewhere.
- **B4.10** `$E_{i,\mathrm{peak}}$` (Amati table and figure) against `$E_\text{i,p}$` (text and captions); generators `amati_relationship/csv_to_latex.py` and `amati_relationship.py:247`.
- **B4.11** `$E^{52}_{\mathrm{iso}}$ [erg]` -> `$E_\mathrm{iso}$ [$10^{52}$ erg]`; both Amati tables and `amati_relationship.py:250`.
- **B4.12** `\nufnu` (upright F) against `$\nu F_\nu$` (`section-1:18`).
- **B4.13** `$\gamma$-$\gamma$` (`section-5:7,204`), `$\gamma\gamma$` (elsewhere), `gamma-gamma` (`lorentz_table_unknown_z.tex:5`; `generate_lorentz_table_unknown_z.py:122`).
- **B4.14** `gtburst` plain (`section-3:79`) although `\gtburst` is defined.
- **B4.15** Appendix table header `kT` is upright -> `$kT$` (`log_to_latex_parser.py:561`).
- **B4.16** `data was` (`section-3:5`), `\ac{LAT} data enters` (`section-6:37`) against `data are` (`section-5:57`).

### B5. Acronyms

- **B5.1** `SEDs` (`section-4:75`) is never defined (`spectral energy distribution (SED)` at first use).
- **B5.2** `ROI` (`section-3:92`) is never defined; add `(ROI)` after `region of interest` at `section-3:76`.
- **B5.3** `TS` (`section-4:113`, `section-5:372`) is defined only later, in the appendix caption `lat_info_table.tex:7`.
- **B5.4** Never expanded: `BIC` (`section-7:45`), `DOF` (appendix headers), `NaI`, `BGO`, `XRT`, `DRM`.
- **B5.5** `GRB` is first expanded by `\acp{GRB}` at `section-1:15`, after `Gamma-ray Bursts` has already been written out at `section-1:4`; use `\acp{GRB}` at line 4.

### B6. Typography

- **B6.1** `\S\ref{subsec:bb-fraction}` (`abstract.tex:9`, `section-7:9`) against `\cref` elsewhere.
- **B6.2** Angles: `\numN{19}$^\circ$` (`section-3:87,88`) against `\SI{29}{\degree}`; `$\sim6''$` (`section-2:23`) against `\SI{9.5}{arcsec}` and `\SI{322}{sq.arcmin}`.
- **B6.3** `thirteen` against `The $13$` (`section-5:833`).
- **B6.4** `$10000$` samples in some captions against `$10^4$` in others.
- **B6.5** `lat_info_table.tex` index column prints negative numbers with a text hyphen (`-2.23(0.07)`) -> math minus (`LAT_analysis/csv_to_latex.py`).
- **B6.6** Figure legends use a hyphen for ranges (`10 keV - 400 keV`, `10-400 keV NaI`) and `40.0 MeV` against `40 MeV`; `make_lightcurve.py:54-56,79`, `variability_analysis/norris_fit_plot.py:140`.
- **B6.7** (doubtful) Axis `Redshift [z]` reads as a unit -> `Redshift z`; `bb_fraction/bb_flux_fraction.py:533`.
- **B6.8** Journal names in the reference list mix `The Astrophysical Journal` (Abdollahi, Bloom, Guiriec 2011 and 2015, Meegan, Pe'er and Ryde, Rees, Ryde 2010) with the `ApJ` macro; page ranges `847--852` and `L172--L177` (Rees, Ryde 2010) differ from the first-page-only style.

## C. Grammar and punctuation

### Section files

- **C1** `abstract.tex:12` -- `and $3.9$ to $6.6$ respectively.` -> `and $3.9$ to $6.6$, respectively.`
- **C2** The same missing comma before `respectively`: `section-3:54` (`above 90\% respectively`), `section-3:87,96,105,114`, `section-4:105`, `section-5:509`.
- **C3** `section-1:4` -- `The Gamma-ray Bursts are among` -> `Gamma-ray bursts are among`.
- **C4** `section-1:5` -- `keV-MeV` -> `keV--MeV`.
- **C5** `section-1:45` -- `namely: ` -> `namely `.
- **C6** (doubtful) `section-2:5` -- `by \ac{FGST}.` -> `by the \ac{FGST}.`
- **C7** `section-2:16` -- `by both \ac{GBM} and \ac{LAT} instruments simultaneously~\citep{...}, Suzaku Wide-band All-sky Monitor~\citep{...} and Konus-Wind` -> `by both the \ac{GBM} and \ac{LAT} instruments simultaneously~\citep{...}, as well as by the Suzaku Wide-band All-sky Monitor~\citep{...} and Konus-Wind`.
- **C8** (doubtful) `section-3:9` -- `The detectors were selected with the brightest signal and the smallest angular separation` -> `The detectors with the brightest signal and the smallest angular separation from the source were selected.`
- **C9** `section-3:11` -- `three out of four selected` -> `three out of the four selected`.
- **C10** `section-3:15` -- `, that was not part of the catalog,` -> `, which was not part of the catalog,`.
- **C11** (doubtful) `section-3:19` -- `thus follows the following scheme` -> `is thus as follows`.
- **C12** `section-3:52` -- `into less-than \SI{1}{\giga\electronvolt} and greater-than \SI{1}{\giga\electronvolt} panels.` -> `into panels below and above \SI{1}{\giga\electronvolt}.`
- **C13** `section-3:87` -- `\numN{19}$^\circ$, and \numN{41}$^\circ$` -> remove the comma before `and`.
- **C14** `section-4:22` -- `we require nine C-stat differences per additional parameter` -> `we require a C-stat difference of nine per additional parameter`.
- **C15** `section-4:24` -- `the model with a lower C-stat value` -> `the model with the lower C-stat value`.
- **C16** `section-4:27,28` -- `$(\Delta k = 2$ e.g., ` and `$(\Delta k = 4$ e.g., ` -> add `;` before `e.g.,`.
- **C17** `section-4:54` -- `showed safe fitting of additional \pl\ and \bb\ model simultaneously` -> `showed a SAFE fit with additional \pl\ and \bb\ components simultaneously`.
- **C18** `section-4:80` -- `(EX0, and TR1)` -> `(EX0 and TR1)`.
- **C19** `section-4:92` -- `over \band\ model` -> `over the \band\ model`.
- **C20** `section-4:103` -- `with continuum-to-thermal peak energy ratio` -> `with a continuum-to-thermal peak energy ratio`.
- **C21** `section-5:73` -- `the opposite trend from the lower indices, going from soft to hard as the time increases for the burst.` -> `the opposite trend to the lower indices, going from soft to hard as time increases in the burst.`
- **C22** `section-5:75` -- `doesn't` -> `does not`.
- **C23** `section-5:161,165` -- the two display equations have no punctuation -> comma after the first, period after the second.
- **C24** `section-5:263` -- `in which the emission is spherically symmetric within the beaming angle, takes place at a radius of order $\Gamma^2 c\,t_\text{v}$, and the high-energy photon` -> `in which the emission is spherically symmetric within the beaming angle and takes place at a radius of order $\Gamma^2 c\,t_\text{v}$, and the high-energy photon`.
- **C25** `section-5:469` -- `Hollow markers denote BB-augmented models, all of which are BB-augmented here by construction.` -> `Hollow markers denote BB-augmented models; all models shown here are BB-augmented by construction.`
- **C26** `section-5:605` -- `thermally-detected` -> `thermally detected`.
- **C27** `section-5:629` -- `complementary rather than redundant to the thermal one` -> `complementary to, rather than redundant with, the thermal one`.
- **C28** (doubtful) `section-5:803` -- `the more the larger the fraction` -> `more so the larger the fraction`.
- **C29** `section-5:886` -- `not a conservative substitute here, see below` -> `not a conservative substitute here; see below`.
- **C30** `section-5:888` -- `At fixed $R_0$ and spectrum $1+\sigma_\mathrm{min}$` -> `At fixed $R_0$ and spectrum, $1+\sigma_\mathrm{min}$`.
- **C31** (doubtful) `section-5:901` -- `three bursts rely` -> `three of the bursts rely`.
- **C32** `section-6:27` (dangling participle) -- `solving \cref{eq:gamma_condition} with the \tnty\ spectrum, our value` -> `when \cref{eq:gamma_condition} is solved with the \tnty\ spectrum, our value`.
- **C33** `section-6:35` -- `At large off-axis angles \ac{LAT} effective area drops` -> `At large off-axis angles, the \ac{LAT} effective area drops`.
- **C34** `section-6:92` -- `\grbfourteenzerotwozerosixB\ T90 a SAFE` -> `\grbfourteenzerotwozerosixB\ T90, a SAFE`.
- **C35** `section-7:44` -- `The shallow low-energy shoulder and hard low-energy index ..., is also the expected signature` -> `..., are also the expected signature`.
- **C36** `section-7:45` -- `We have not fit this 2SBPL alternative against our data` -> `We have not fitted this 2SBPL alternative to our data`.

### Generated tables

- **C37** `generated/amati_relationship_table.tex:5` -- `episodes for \grbzeroeightzeroninesixteenC` -> `episodes of ...`; `amati_relationship/csv_to_latex.py:113`.
- **C38** `generated/amati_relationship_unknown_z_table.tex:6` -- `asymmetric $1\sigma$ error` -> `errors`; `csv_to_latex_unknown_z.py:57`.
- **C39** `generated/bb_fraction_table.tex:9` -- `$kT$ is the fitted blackbody temperature and its $1\sigma$ error taken directly` -> `$kT$ is the fitted blackbody temperature, quoted with its $1\sigma$ error, taken directly`; `bb_fraction/csv_to_latex.py:130`.
- **C40** `outflow_partner_table.tex:7`, `outflow_stage1_table.tex:7`, `outflow_stage1_unknown_z_table.tex:6` -- `The blackbody temperature and the thermal and total fluxes are integrated over the observer-frame ... \SI{10}{\giga\electronvolt}.` -> `The thermal and total fluxes are integrated over the observer-frame ... band.` (a temperature is not integrated); `outflow_composition/tables/stage1_to_latex.py:135`.
- **C41** `generated/outflow_partner_table.tex:5` -- `the blackbody-bearing partner of the episodes` -> `the blackbody-bearing partners of the episodes`; `stage1_to_latex.py`.
- **C42** `generated/outflow_stage2_table.tex:6` -- both ranges end without a noun (`observer-frame ...MeV}`, `...GeV}`) -> add `band`; `outflow_composition/tables/stage2_to_latex.py:120`.
- **C43** `generated/time_integrated_table.tex:5` -- `Time-integrated and time-resolved duration for` -> `durations for`; `time_integrated_table/time_integrated_table.py:109`.
- **C44** (doubtful) `generated/time_integrated_table.tex:6` -- `taken to accommodate excess onset or fading tail release of GRBs` -> `defined to include excess emission at the onset or in the fading tail of the GRBs`; same script, line 110.
- **C45** `generated/lat_info_table.tex:8` -- `(TR, and EX)` -> `(TR and EX)`; `LAT_analysis/csv_to_latex.py:66`.
- **C46** `generated/seed_table.tex:26` -- `Monte Carlo derived` (from `\acl{MC} derived`) -> `\acl{MC}--derived`; `codes-for-paper/seed_registry.yaml:62`.
- **C47** Appendix captions, lines 9--11 -- `The marked parameters in red indicate the values that are` -> `Parameters marked in red have values that are`; `above threshold` -> `above the threshold`; `either did not converge, or produced` -> remove the comma; `log_to_latex_parser.py:527-532`.

## Noticed in passing (outside the proofreading scope, worth checking)

1. `section-7:25` gives the thermal-to-limit ratios as `1.1 to 3.6` and `2.7 to 9.5`, whereas `section-5:647-649` gives `1.1`--`3.0` and `2.7`--`9.4` for what reads as the same quantity.
2. `section-1:22` `\citet{PeerMR2006}` prints as Giannios (2006); the key suggests a different paper was intended.
3. `section-2:43` cites the ASIM circular for the PROMPT non-detection.
4. `section-3:33` promises "time durations for each GBM detector", but Section 3.2 onward lists detector angles and the T90 durations.
5. `section-5:198` calls the Amati best-fit line `solid black`; it renders grey in the figure (doubtful, it may be black with transparency).
