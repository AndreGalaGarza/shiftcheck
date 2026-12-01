# shiftcheck
SHIFTCheck: Interactive Clinical Machine Learning Reliability Monitor

**Note:** This is a GitHub repository for my final project in the course [BIOSTAT 615 (AI-Assisted Statistical Programming)](https://sph.umich.edu/research-education/courses/course.php?courseID=BIOSTAT615) at the University of Michigan - Ann Arbor. This repository is currently under construction, as the project is still ongoing. For details about the planned project implementation, please see [`planning/SPEC.md`](planning/SPEC.md) (requirements) and [`planning/PLAN.md`](planning/PLAN.md) (task plan) in this repository.

> **For public or synthetic data only.** Do not upload identifiable, sensitive, or confidential clinical records. This is a research/education tool, not a clinical decision support system.

## Implementation status

*Repository inventory (PLAN T001), November 27, 2026, at commit `9f0fa03413a6f344fbc8486208648c8a75a6214b` (`main`).* A project skeleton is present: exact-pinned `requirements.txt`, a minimal Streamlit page with the privacy/nonclinical-use warning, the `shiftcheck/` package, and result contracts (`shiftcheck/results.py`) with tests in `tests/test_results.py`. **No analysis features are implemented yet.** Task states below await owner review (checkpoint V0); no task is marked Done.

| PLAN tasks (in execution order) | Observed state (by file inspection) |
|---|---|
| T001 inventory | This section; awaiting owner review |
| T002 environment and contracts | Partial: files above plus `.streamlit/config.toml` and `.gitignore`; fresh install, imports, tests and app start not verified |
| T003 test harness and CI | Added: `tests/conftest.py` (no-network guard), `tests/test_smoke.py` (import and app startup smoke), `.github/workflows/tests.yml` (push and PR). Local pass recorded below; remote CI run not yet inspected |
| T004 checkpoint record | Submitted per owner, instructor feedback received; receipt, Google Doc and instructor access not verified |
| T026 UCI source, rights, timing | Missing |
| T005 fixtures | Missing |
| T006–T008 validation and metrics | Missing: `validation.py` holds only two limit constants (upload size is also set in the Streamlit config; row limit not enforced); `metrics.py` is a docstring stub |
| T009–T016 UI, modes, state, calibration | Missing: `app.py` shows warnings and a development notice only |
| T022–T023 stress testing | Missing |
| T027–T032 UCI demo | Missing: no `scripts/` or `data/` |
| T041 core utility validation | Not run |
| T017–T021, T024–T025 supporting features | Missing: `exports.py` is a docstring stub |
| T033–T034 integration and audit | Missing |
| T035 documentation | Partial: this README only; no `LICENSE` or `docs/` |
| T036 agentic-development evidence | Ongoing: commit history and this inventory; owner review pending |
| T037–T040 reproduction and release | Missing |

Checks observed during T001:

- `git status --short --branch` (before this edit): `main...origin/main`; only untracked `TASK_STATUS.md`. `git diff` was empty. The remote was not contacted.
- `python --version` and `python -m pytest -q`: both exit 127 (`python: command not found`) in the inspection shell, so **no tests ran**. A `.venv` configured for Python 3.11.18 exists but was not activated or executed; its installed package versions match the pins by directory name.
- No data files are tracked; a pattern search of working-tree text files found no credentials (Git history was not scanned).
- GitHub access settings and CI runs were not inspected.

**Independent owner verification:** Python 3.11.18 was confirmed
using `.venv/bin/python`. All 27 existing pytest tests passed
in 0.17 seconds. The frozen SPEC SHA256 was independently
verified and matched the approved v1.1 baseline.

## Requirements

- Python **3.11** (other versions are not supported)
- Dependencies are exact-pinned in [`requirements.txt`](requirements.txt)

## Install

```bash
python3.11 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Test

```bash
python -m pytest -q
```

Expected shape: all tests pass with a final line like `N passed in X.XXs` and no failures or errors. The suite uses small synthetic fixtures only, makes no network calls, and never downloads the UCI source. It covers the result contracts (`tests/test_results.py`) and import and Streamlit startup smoke tests (`tests/test_smoke.py`), including the startup privacy warning. GitHub Actions runs the same command on pushes and pull requests (`.github/workflows/tests.yml`, Python 3.11, pinned requirements).

## Run the app

```bash
streamlit run app.py
```

Then open the local URL Streamlit prints (default <http://localhost:8501>).

## Repository layout

```text
app.py                 Streamlit UI (no calculations)
shiftcheck/            Pure Python package
  results.py           Typed, JSON-serializable result contracts
  validation.py        CSV parsing and validation (planned: T006–T007)
  metrics.py           Statistical calculations (planned: T008 onward)
  exports.py           Aggregate-only CSV exports (planned: T025)
tests/                 pytest suite
.streamlit/config.toml Streamlit settings (25 MB upload limit)
planning/              Approved SPEC, PLAN and supporting documents
```
