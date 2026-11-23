# CLAUDE.md — SHIFTCheck guardrails

BIOSTAT 615 Track A final project: offline binary-classifier reliability evaluation app (Streamlit).

## Sources of truth (read before every task; never edit to make a task easier)
- `planning/SPEC.md` — requirements, decisions D1–D41, gates G0–G6, course addendum §13. Expected SHA-256 `59d2356532bf06b9f54ca82cc6bfb3b4faaea5a188c75e1de8b39b1d5a3ae9dc`.
- `planning/PLAN.md` — task IDs T001–T040, dependencies, human-review points V0–V10.
- Supporting: `planning/PROJECT_DESCRIPTION.md`, `planning/INTERVIEW_DECISIONS.md`, `planning/CLAUDE_PROMPTS.md`. `SPEC_AUDIT.md` (REQ-01–18 aliases) is not in the repo.
- SPEC governs requirements; PLAN governs order. Flag conflicts or scope changes to the owner; do not resolve them silently.

## Runtime
- Python 3.11, standard venv at `.venv/` (gitignored), exact-pinned `requirements.txt`.
- Approved stack only: Streamlit, NumPy, pandas, SciPy, scikit-learn, Plotly, pytest. No extra packages without owner approval.
- CI: GitHub Actions runs `python -m pytest -q` on push and PR with small synthetic fixtures; no UCI download in CI.

## Workflow: one task at a time
Inspect → plan → implement smallest diff → targeted tests → broader suite → evidence report → human review where PLAN marks it → **stop**. Never auto-advance to the next task. Don't rewrite unrelated modules or expand scope. Deferred SPEC §2 features stay deferred.

## Code rules
- Numerical/statistical modules (`shiftcheck/*.py`) are pure, deterministic, Streamlit-free, and independently tested. `app.py` only orchestrates and displays.
- Results carry `value`, `status`, `reason`, `n`, `warnings`. Undefined metrics are `unavailable` with a reason and are never a numeric 0 or 0.5. Display them as `N/A — reason`.
- Positive-event semantics are explicit: 0/1 maps directly, otherwise the user chooses. Never guess. Never silently drop rows.
- Test edge cases: one-class, missingness, 0/1 endpoints, ties, shared reference calibration edges, KS/TVD, log-odds rank preservation, patient leakage, seed-42 repeatability. Expected values come from hand calculations, library oracles, or invariants, never from the function under test.

## Privacy
- Public/synthetic uploads only. Uploaded data and derived results live in session state only. No disk persistence, global cache, record logging, or row-level exports. Only bundled demo files may be cached. Invalidate stale results whenever inputs or settings change.
- Never commit secrets, PHI, raw UCI files, or source patient/encounter IDs.

## UCI demo pipeline (offline, `scripts/build_demo.py`)
Verified canonical source SHA committed and rights checked; discharge-available predictors only; one encounter per patient; patient-disjoint 60/20/20 dev/reference/comparison split; preprocessing fitted on dev only; fixed L2 logistic baseline; known-hash manifest. The app never trains a model.

## Communication
Report exact commands and outputs, the independent checks used, and their limits. Never claim tests, CI, data regeneration, deployment, recording, or submission succeeded without evidence.

## Required deliverables / deadlines
Original-code `LICENSE`, README, methodology/provenance/data dictionary/limitations docs, aggregate-safe CSV export, real agentic-workflow evidence, and an actual 5–10 min video. Checkpoint: Nov 23, 2026, 11:59 PM ET. Final: Dec 17, 2026, 3:30 PM ET (America/Detroit).
