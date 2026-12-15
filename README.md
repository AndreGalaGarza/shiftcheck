# SHIFTCheck

**Interactive reliability evaluation of existing binary-classifier probabilities.**
Final project (Track A) for
[BIOSTAT 615](https://sph.umich.edu/research-education/courses/course.php?courseID=BIOSTAT615),
University of Michigan.

## ▶ Live application: [shiftcheck.streamlit.app](https://shiftcheck.streamlit.app/)

> **For public or synthetic data only.** Do not upload identifiable, sensitive,
> or confidential clinical records. This is a research/education tool, not a
> clinical decision support system.

## Who it is for
Healthcare data scientists and hospital analytics researchers checking whether
an existing risk model's **probabilities** hold up across patient populations,
especially when AUROC alone would hide calibration differences.

Two flagship uses:
1. **Comparative calibration monitoring:** compare cohorts in shared
   reference-derived bins, with counts, event rates, Brier score and AUROC.
2. **Probability stress testing:** apply an artificial monotone log-odds
   distortion and watch calibration and Brier change while ranking is preserved.

## Install, test, run (Python 3.11)
```bash
git clone https://github.com/AndreGalaGarza/shiftcheck.git
cd shiftcheck
python3.11 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pytest -q
streamlit run app.py               # http://localhost:8501
```

## Using the app
| Mode | Input | Available |
|---|---|---|
| Built-in demonstration | Bundled UCI-derived cohorts | Everything |
| Standalone labeled upload | One CSV: probabilities + binary outcome | Performance, calibration, subgroups, stress, downloads |
| Two-dataset comparison | Labeled reference + labeled or fully unlabeled evaluation | Plus distribution shift; outcome analyses only for labeled cohorts |

Choose columns (and the positive label if outcomes are not 0/1), settings, then
**Run Evaluation / Run Comparison**. Any change to inputs or settings clears old
results. Tabs: Performance, Calibration, Subgroups, Distribution Shift, Stress
Testing, Downloads (aggregate CSVs only).

**Demo walkthrough:** choose *Built-in demonstration* → run the original
comparison → switch to the *artificial age-enriched* cohort and rerun →
compare the Calibration tab → in setup set (a, b) to (−1, 1) or (0, 2), rerun,
and open Stress Testing.

## Demo data
UCI *Diabetes 130-US Hospitals 1999–2008*
([doi:10.24432/C5230J](https://doi.org/10.24432/C5230J), CC BY 4.0; changes and
credit in [`docs/data_dictionary.md`](docs/data_dictionary.md)). A fixed L2
logistic model was fitted offline on development patients only; the app never
trains. Cohorts: reference n = 14,304; original comparison n = 14,304
(patient-disjoint internal holdouts); artificial age-enriched n = 7,152 (a
subset of the original comparison; age 60+ 81.9% vs 66.8%). The age-enriched
cohort is **not** temporal drift or external validation.

## Uncertainty-aware statistics (added 2026-12-15)
Beyond AUROC and Brier, labeled cohorts now show 95% bootstrap intervals (AUROC, Brier),
Wilson intervals (prevalence, per-bin event rates), calibration-in-the-large, calibration
intercept and slope, average precision with a precision–recall curve, and log-loss.
Reference-versus-evaluation differences are shown only when the cohorts can be treated as
independent; the nested age-enriched subset is never contrasted with its parent. Definitions
and limits: [`docs/methodology.md`](docs/methodology.md). A pre-specified simulation study
(coverage, bias, response to distortions and population shifts) is in
[`docs/simulation/`](docs/simulation/RESULTS.md); reproduce with
`python scripts/simulation_study.py`. AI-tool attribution: [`AI_USAGE.md`](AI_USAGE.md).

## Methods, limits, verification
- [`docs/methodology.md`](docs/methodology.md): definitions and references
- [`docs/limitations.md`](docs/limitations.md)
- [`docs/reproduction.md`](docs/reproduction.md): fresh clone and demo regeneration
- [`docs/core-verification.md`](docs/core-verification.md): automated
  independent check of the bundled core (729 checks, tolerance 1e-12)
- [`docs/utility-evaluation.md`](docs/utility-evaluation.md): the owner's
  personal evaluation (completed 2026-12-15; see the checklist for details)
- [`docs/acceptance-evidence.md`](docs/acceptance-evidence.md): automated
  checkpoint evidence; [`docs/FINAL_STUDENT_CHECKLIST.md`](docs/FINAL_STUDENT_CHECKLIST.md):
  owner steps and recorded observations
- [`docs/spec-deviations.md`](docs/spec-deviations.md): `number_diagnoses`
  omitted and retained as eight predictors per owner approval and the reported instructor reply (2026-12-05); feature sequencing changed with owner authorization
- [`docs/agentic-evidence.md`](docs/agentic-evidence.md): agentic development record

Tests use small synthetic fixtures and the committed demo files, make no network
calls, and run in GitHub Actions on pushes and pull requests.

## Deployment
Deployed publicly on Streamlit Community Cloud:
<https://shiftcheck.streamlit.app/> (owner confirmed on 2026-12-15 that the public app shows the interval
statistics and the stress-tab Wilson intervals; Python 3.11 confirmed in the
hosting settings). Community Cloud is a third-party environment:
uploaded files are processed there, and session storage is not guaranteed to be
secret or deleted immediately. Upload only public or synthetic data. For offline
use, run it locally with the fresh-clone instructions above (verified from a
clean clone on 2026-12-03, Linux/WSL, Python 3.11).

## Layout
```text
app.py, ui_tabs.py   Streamlit UI
shiftcheck/          validation, metrics, calibration, subgroup, shift,
                     simulation/stress, interpretation, exports, analysis
scripts/             offline demo build and independent verification
data/                bundled demo CSVs + manifest (CC BY 4.0 derived)
tests/               pytest suite and synthetic fixtures
planning/            specification, plan and decision records
```

## Credits and license
Original code: [MIT](LICENSE). Data: UCI, CC BY 4.0 (above). Built with
Streamlit, NumPy, pandas, SciPy, scikit-learn, Plotly and pytest under their own
licenses (versions in `requirements.txt`). Developed with agentic coding tools
(Claude Code and Codex).
