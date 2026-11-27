# SHIFTCheck — Project Instructions for Claude Code

BIOSTAT 615 | Descriptive model-evaluation and dataset-shift application.

## Local sources and execution convention

All planning documents live in `planning/` relative to the repository root:

- `ASSIGNMENT_INSTRUCTIONS.md` — original course instructions and any recorded newer instructor decisions.
- `SPEC.md` — binding technical/scientific acceptance contract.
- `PLAN.md` — dependencies, task order, acceptance and human gates.
- `CLAUDE_PROMPTS.md` — complete task-specific instructions.
- `INTERVIEW_DECISIONS.md` — approved decisions and unresolved questions.
- `PROJECT_DESCRIPTION.md` — historical background, not current implementation evidence.

Also consult `planning/SPEC_AUDIT.md` for traceability. Preserve revised SPEC with §13, decisions D1–D41, G0–G6 and COURSE-01–05. The approved baseline SHA-256 is `59d2356532bf06b9f54ca82cc6bfb3b4faaea5a188c75e1de8b39b1d5a3ae9dc`; verify with `sha256sum planning/SPEC.md` at setup, not by regenerating the hash or editing SPEC. Report deviations for owner review. PLAN T001–T040 and V0–V10 manual checks govern sequencing; do not confuse them with SPEC gates or D1–D6 completion prompts.

Unqualified references to these planning documents resolve to `planning/`; this also supersedes illustrative root-level placements and instructions to copy them into the repository. Do not duplicate them. Other paths (including code, data, tests and output paths) retain their specified meanings; update literal document-read commands accordingly. Do not edit the PEP to accommodate automation. Read full documents when a prompt requires it; otherwise consult the relevant sections. Apply verified newer course instructions and approved decisions; stop on material conflicts, missing required sources or unresolved decisions rather than guessing.

Use the global `/do` skill for one exact executable prompt (or its complete text); follow global operating instructions and skills. Manual checkpoints remain human actions. `TASK_STATUS.md` at the repository root, when present, records actual evidence, blockers and separately recorded human approvals; it is not a substitute for verification. A future `do-all` runner must preserve the same restrictions. Git commits/pushes require separate explicit authorization (e.g. `/git` after review), never implied by `/do`; authentication does not authorize publication or override protected-file rules.

## Technical and statistical invariants

- Python 3.11, pinned approved Streamlit/NumPy/pandas/SciPy/scikit-learn/Plotly/pytest stack, GitHub Actions push/PR tests. Separate pure deterministic statistical modules from UI. Preserve all required MVP features; no new model, calibration regression, bootstrap CIs, drift p-values/thresholds/alerts, clinical grades, remote API or database.
- Explicit positive-class mapping and labeled/unlabeled semantics; undefined statistics are `N/A — reason`, not numeric zero. Brier uses valid probabilities without clipping; AUROC/ROC require both outcome classes. Calibration uses reference-only quantile edges for two cohorts (standalone edges from own cohort), covers [0,1], collapses ties and reconciles counts. Keep all subgroup levels and missing categories; warn at specified sample/event thresholds.
- Numeric KS and categorical TVD (union including Missing) are descriptive, not clinical harm or significance. Stable log-odds distortion preserves 0/1 endpoints, outcomes, features and reference; positive scale, explicit artificial transformation, no outcome-free simulation. Deterministic findings, not fairness/clinical certification or real-world temporal drift.
- Offline UCI demo: verify canonical source, rights, hashes and discharge-available predictors; seed 42, one encounter/patient, disjoint stratified 60/20/20 development/reference/comparison. Fit preprocessing and fixed logistic model on DEV only. Preserve specified age-enriched artificial subset and disclose overlap with original comparison; never train in app or imply external validation.

## Privacy and release gates

- CSV only; reject above SPEC limits (25 MB/file or 100,000 rows/dataset). Only public/synthetic uploads; no sensitive records. Uploaded inputs/results are session-scoped, with no app disk persistence, global caching, record logs or row-level exports. Invalidate stale outputs on input/mapping/settings/scenario changes. Cache only bundled demo data if appropriate. Aggregate exports must prevent spreadsheet formula injection. Keep raw UCI IDs, restricted files and secrets out of Git.
- Begin SETUP-00; verify actual repo and baseline. Check November 23 checkpoint status honestly (no backdating); final requirements in SPEC §13 and current assignment. Preserve original-code LICENSE, README/provenance/methods/limitations, real agentic development evidence, reproducibility and verified 5–10 minute demo. Deployment only if separately authorized, otherwise documented local fallback. Human verifies Google Doc/Canvas and video/receipt; do not invent external actions.
