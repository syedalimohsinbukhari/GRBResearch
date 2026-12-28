# GRBResearchWork

Python analysis code and data for a paper on photospheric (blackbody) emission in four *Fermi* GRBs: GRB080916C, GRB131014A, GRB140206B and GRB231129C. The LaTeX manuscript lives in the sibling repo `../GRBResearchPaper`; this repo produces the numbers, tables and figures it includes.

Four more burst directories are present (`GRB110721200`, `GRB110731465`, `GRB150210935`, `GRB190114873`). They are **not** part of this paper's sample; see `md_file_refs/CLAUDE.md` before using them.

## Setup

Needs [uv](https://docs.astral.sh/uv/) and Python 3.10 (pinned in `.python-version`). From the repo root:

```bash
uv sync --frozen --no-install-project   # creates .venv from uv.lock
```

The scripts below work from the stored fits. Repeating the spectral fits also needs RMFIT 4.3.2, which is a separate program, and raw data that are only partly in this repo. The two-break model (2SBPL) is a user-defined RMFIT function: `codes-for-paper/two_sbpl/two_sbpl.md`.

## Running scripts

Run everything from the repo root. The `grb_research` package under `src/` is not installed into `.venv`, so put it on the path with `PYTHONPATH=src`:

```bash
PYTHONPATH=src .venv/bin/python -c "import grb_research"      # sanity check
PYTHONPATH=src .venv/bin/python codes-for-paper/runner_all.py --dry-run   # list the pipeline, run nothing
PYTHONPATH=src .venv/bin/python codes-for-paper/runner_all.py             # rebuild every registered script
PYTHONPATH=src .venv/bin/python codes-for-paper/sync_paper_assets.py      # copy registered figures/tables into ../GRBResearchPaper
```

`runner_all.py` sets `PYTHONPATH` itself and runs each script with its own folder as the working directory; do the same when running a single script by hand (`cd codes-for-paper/<topic>` and use `PYTHONPATH=../../src ../../.venv/bin/python <script>.py`), because several scripts write outputs relative to the current directory. Scripts overwrite their CSVs, figures and tables. To check a rebuild without touching the originals, copy both repos side by side and run the copies.

## Folder map

| Path | Contents |
|---|---|
| `src/grb_research/` | the `grb_research` package: fit-result parsing, time intervals, flux/fluence Monte Carlo, styling and constants (`SEEDING.md` and `CRITERIA.md` document the RNG-seeding and model-selection conventions) |
| `codes-for-paper/` | one folder per analysis topic (`fluence/`, `bb_fraction/`, `hot_blackbody/`, `two_sbpl/`, `photospheric_radius/`, `lorentz_factor/`, `amati_relationship/`, `variability_analysis/`, ...), each with its scripts, CSVs, figures, generated `.tex` tables and a method note (`<topic>.md`) |
| `codes-for-paper/*_registry.yaml` | `runner_registry.yaml` (scripts `runner_all.py` runs), `figure_registry.yaml` / `table_registry.yaml` (what `sync_paper_assets.py` copies into the paper repo), `seed_registry.yaml` (scripts in the paper's RNG-seed table) |
| `codes-for-paper/outflow_composition/` | outflow composition ($\eta$ and $\sigma_0$), **removed from the paper on 2026-12-27**: `gao_zhang_inversion.py` (stage 1), `zhang_peer_suppression.py` (stage 2), their plot scripts and CSVs, and `tables/` (generated markdown and LaTeX tables); method note `outflow_composition.md`, plan `PHASE6_PLAN.md` |
| `results.json` | fitted-model database (all bursts, all intervals and models) that most scripts read |
| `GRB080916009/`, `GRB131014215/`, `GRB140206275/`, `GRB231129779/` (and the other four) | raw per-interval fit directories; `GRB131014215GBM/` and `GRB131014215GBM40keV/` are GBM-only refits of GRB131014A |
| `LAT_analysis/` | LAT photon extraction (`lat_photons.csv`, the LAT-info table; `LAT_analysis.md`), and checks made from the RMFIT `.fit` files, including the simulation of the blackbody threshold (`fit_file_counts.md`) |
| `light_curves/` | light-curve scripts and plots per burst |
| `080916C.tex`, `131014A.tex`, `140206B.tex`, `231129C.tex` | per-burst appendix tables generated from the fit logs by `generate_table_from_log.py` (the other four `.tex` files at the root are for bursts outside the sample) |
| `working.py`, `generate_table_from_log.py` | the fitting driver (writes `results.json` and a `cstat_run_*.log`) and the log-to-LaTeX table generator; both use `src.grb_research` imports and are meant to be run from the repo root |
| `md_file_refs/` | project working documents (see below) |
| `ToDo.md`, `PHASE5_TV_PLAN.md`, `NORRIS_TV_LORENTZ_INTEGRATION_PLAN.md` | science checklist and two Norris-`t_v` working plans (historical; each carries a dated status header); the Phase 6 plan and method note are in `codes-for-paper/outflow_composition/` |

## Where to read next

- `md_file_refs/CLAUDE.md`: project rules (sample, episode naming, plotting and CSV conventions, per-folder method notes). Read before changing anything.
- `md_file_refs/HANDOFF.md`: the current state of the project and what is pending. Read first when resuming work.
- Also in `md_file_refs/`: `PLAN.md` (phased plan), `BUGS.md` (bug and observation log), `VERIFY.md` (pending PDF-build checks).
