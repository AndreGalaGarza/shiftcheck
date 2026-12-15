# AI usage statement

Course context: BIOSTAT 615 requires and does not restrict agentic coding; honest disclosure of the real workflow, including failures, is requested. This file records what actually happened. **The owner must confirm the attribution below before submission** (items marked *owner to confirm*).

## Tools used
- **Claude Code** (repository-aware CLI agent; reads, edits and runs the repository). Most implementation, tests, documentation and verification scripts were produced in Claude Code sessions. Model versions varied between sessions and were not individually recorded here. *Owner to confirm.*
- **Codex** (repository-aware agent) was used for some candidate implementations and independent checks, as recorded in `docs/agentic-evidence.md` (for example T007 corrections, T015/T022 candidates, T014 hand checks). *Owner to confirm the extent.*
- A runner ("do-all") and a ledger (`TASK_STATUS.md`) were used for part of the early work; the ledger stopped being updated on 2026-12-02 and is **not** authoritative.

## What the agents did
Planning documents were prepared before implementation (`planning/`). The agents implemented the Streamlit app, validation, metrics, calibration, subgroup, shift, stress, export and demo-build code, the pytest suite, CI, the independent verification scripts (`scripts/verify_core.py`, `scripts/acceptance_evidence.py`), and the documentation. After 2026-12-15 they added bootstrap/Wilson intervals, calibration-in-the-large/intercept/slope, average precision and precision–recall, log-loss, and a simulation study (`scripts/simulation_study.py`, `docs/simulation/`).

## What the owner did and decides
The owner set the project question and scope, approved decisions D1–D41 and the later scope amendments (`planning/INTERVIEW_DECISIONS.md`, `planning/FINAL_COMPLETION_PLAN.md` §14), approved the eight-predictor deviation (`docs/spec-deviations.md`), and is responsible for the independent checks that cannot be delegated: the V0–V11 inspections, the §14 utility evaluation (U-N/U-C/U-S/U-F), the video and the Canvas submission. Status of those items is recorded in `docs/FINAL_STUDENT_CHECKLIST.md` and `docs/utility-evaluation.md`; nothing there is completed by an agent.

## How agent output was verified
- Independent numerical checks that do not call the app's functions: hand-computed oracles (Brier 0.225; AUROC 0.75), scikit-learn/SciPy cross-checks, a separate arithmetic script with 729 checks at tolerance 1e-12, and for the new methods a root-finder for calibration-in-the-large, `LogisticRegression(C=inf)` for intercept/slope, and SciPy's Wilson interval.
- CI (GitHub Actions) on every push; a clean-clone reproduction of the demo data.
- Real failures found along the way are listed in `docs/agentic-evidence.md` (red CI that passed locally, an unreadable reliability axis, an export privacy gap, a duplicate-chart crash) and, from 2026-12-15, a test that wrongly demanded a 95% interval cover the truth in one seeded run (a ~5% false-alarm design flaw in the *test*, not the code; corrected to a 4-standard-error check).

## Limits of agent-generated work
Agent summaries are not evidence; passing tests do not establish scientific validity. The demo model is a fixed baseline; predictor availability at discharge for one variable is unverified; simulation results describe only the simulated scenarios; no clinical validation or external feedback exists. Data: UCI Diabetes 130-US Hospitals (CC BY 4.0).
