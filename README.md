# shiftcheck
SHIFTCheck: Interactive Clinical Machine Learning Reliability Monitor

**Note:** This is a GitHub repository for my final project in the course [BIOSTAT 615 (AI-Assisted Statistical Programming)](https://sph.umich.edu/research-education/courses/course.php?courseID=BIOSTAT615) at the University of Michigan - Ann Arbor. This repository is currently under construction, as the project is still ongoing. For details about the planned project implementation, please see [`planning/SPEC.md`](planning/SPEC.md) (requirements) and [`planning/PLAN.md`](planning/PLAN.md) (task plan) in this repository.

> **For public or synthetic data only.** Do not upload identifiable, sensitive, or confidential clinical records. This is a research/education tool, not a clinical decision support system.

## Implementation status

*As of November 23, 2026:* the project skeleton is in place: pinned Python 3.11 environment, a minimal Streamlit page showing the privacy/nonclinical-use warning, the `shiftcheck/` package layout, and tested result contracts (`shiftcheck/results.py`). **No analysis features are implemented yet.** CSV upload/validation, metrics, calibration, subgroups, distribution shift, stress testing, exports, the bundled UCI demo and CI are planned in later PLAN tasks (T003–T040). This section will be updated as each task is completed.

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
