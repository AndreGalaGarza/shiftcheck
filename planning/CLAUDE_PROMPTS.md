# SHIFTCheck — Claude Code Implementation Prompt Collection

**Stage:** Post-checkpoint prompt revision v1.1; no SHIFTCheck application code is implemented by this document.  
**Source priority:** approved revised `SPEC.md` (requirements and D1–D41), approved `PLAN.md` (T001–T041 IDs and revised order, dependencies, gates), then `PROJECT_DESCRIPTION.md`, `INTERVIEW_DECISIONS.md`, `SPEC_AUDIT.md`.  
**Authoritative SPEC SHA-256:** `d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53` — hash of the November 27 v1.1 `SPEC.md` including §14.  
**Planning state:** Actual repository checkout/branch/implemented features not provided to the prompt author. **Checkpoint submitted per owner; all runtime and implementation statuses remain unverified** until Claude Code inspects the real repository.  
**Key dates (America/Detroit):** checkpoint **Monday November 23, 2026, 11:59 PM**, final **Thursday December 17, 2026, 3:30 PM**. All internal dates in PLAN are flexible, not substitute hard course deadlines.

## 1. Introduction and execution instructions

This document is a **sequential prompt library**, not an instruction to run an entire software project autonomously. In the *real* SHIFTCheck repository, copy the supplied prefixed filenames to the corresponding unprefixed repository names (or explicitly map them). Place the approved complete `SPEC.md`, `PLAN.md`, `PROJECT_DESCRIPTION.md`, `INTERVIEW_DECISIONS.md` (or point Claude Code to their verified paths); historical `SPEC_AUDIT.md` is optional because PLAN §6 reproduces aliases. Confirm the revised `SPEC.md` includes §§13–14 and all 41 §12 decisions. If a source is absent, the agent must report the missing operational prerequisite and stop the affected task rather than work from a guessed summary.

**Operating loop — use separately for each prompt:** Inspect repository and sources → check prerequisite evidence → state a short local plan → make the smallest permitted implementation diff → write independent/negative-path tests → actually run them → report exact commands/results, remaining limitations and commit/diff → obtain owner approval where marked → **stop**. Submit only **one** primary task prompt at a time. For tasks already complete, verify the acceptance evidence and report a no-change result rather than overwriting correct work. Use the recovery prompt in §7 for a focused failure, then return to the same task. Do not automatically launch the next task.

**Authority and guardrails:** SPEC §§1–14 (including COURSE-01–05 and U-N/U-C/U-S/U-F) override generic conventions; PLAN task dependencies guide order. Preserve G0–G6 gate meanings, D1–D41 and all 14 required MVP items. Never amend `SPEC.md` or `PLAN.md` merely to legitimize a code change. Do not add bootstrap CIs, calibration regression, new drift methods/p-values/alerts, clinical grades, new models, remote APIs or databases. Pure statistical code must not depend on Streamlit. Uploaded records stay session-scoped: no app-managed disk persistence, global user-data caches, row logging or record-level auto-export. Never train the demo model inside the app. UCI data are historical; constructed age shift is artificial and overlaps original comparison. Do not imply clinical validation, fairness certification or real-world temporal drift.

**Execution safety:** Never assume access to GitHub, Canvas, Google Docs, UCI, a recording device or a deployment account. External pushes, shares, submissions, license redistribution and publish/record actions require authorized human action; report what genuinely occurred. Never invent a checksum, release link, commit, passing test, submission receipt or completed run. If a requirement is technically impossible/unsafe, isolate the issue, document precise SPEC/PLAN conflict and stop that task for explicit owner decision. If the checkpoint date has passed at execution, do not backdate or claim on-time submission.

**Priority:** T001 → T002 → T003 → T004 (record only) → T026 → T005–T016 → T022–T023 → T027–T032 → T041 → T017–T021 → T024–T025 → T033–T040. T004 is historical record-only; T026–T031 may advance early where ready and T036 captures evidence continuously. No external participants. T041 owner utility evaluation precedes supporting methods; all 14 required items retained.

**Status convention:** `Not started`, `In progress`, `Blocked`, `Done`. PLAN's initial `Not started` entries are **not an assertion that the repo is empty**. A task becomes `Done` only after tested acceptance, and human-reviewed tasks await actual owner signoff. Preserve uncommitted user work; suggest small reviewable commits after verified milestones, but do not commit without user authorization. Avoid unrelated refactors and changes to failing test expectations that merely hide defects.

## 2. Master prompt index mapped to approved PLAN.md

| Primary prompt | Approved PLAN task | Required predecessors | Gate/review | Workstream |
|---|---|---|---|---|
| **T001** | Inspect and reconcile existing repository | — | V0 | Reconcile / G0 |
| **T002** | Establish Python environment and typed analysis contracts | T001 | V0 | Foundation / G0 |
| **T003** | Start deterministic test harness and push/PR CI | T002 | — | Foundation / G0 |
| **T004** | Reconcile submitted November 23 checkpoint (historical record only) | T001 | V0 | Historical checkpoint (Nov 23 hard cutoff; submitted per owner) |
| **T026** | Verify UCI canonical source, rights, and variable timing | T002 | V7 | Early UCI source branch / G1 |
| **T005** | Create independent tiny binary and two-cohort fixtures | T002 | — | Foundation / G1–G2 |
| **T006** | Read CSV safely and enforce hard resource limits | T005 | V1 | Foundation / G1–G2 |
| **T007** | Implement explicit label/probability mapping and cohort validity | T006 | V1 | Foundation / G1–G2 |
| **T008** | Compute core labeled-cohort metrics with independent checks | T007 | V2 | Foundation / G1–G2 |
| **T009** | Wire first standalone labeled Streamlit evaluation | T007,T008 | V2 | Foundation / G1–G2 |
| **T010** | Add correct ROC chart to the first end-to-end path | T008,T009 | V2 | Foundation / G1–G2 |
| **T011** | Add independently mapped two-cohort and fully unlabeled modes | T007,T009 | V1 | Foundation / G1–G2 |
| **T012** | Validate shift feature compatibility and ID overlap warnings | T011 | V1 | Foundation / G1–G2 |
| **T013** | Guarantee session scope, privacy defaults, and stale-result invalidation | T009,T011 | V1,V8 | Foundation / G1–G2 |
| **T014** | Compute reference-consistent quantile calibration edges | T008 | V3 | Flagship calibration / G3 |
| **T015** | Compute calibration tables with count invariants | T014,T008 | V3 | Flagship calibration / G3 |
| **T016** | Render calibration tables and paired reliability diagram | T011,T013,T015 | V3 | Flagship calibration / G3 |
| **T022** | Implement stable monotone log-odds distortion | T008 | V6 | Flagship stress / G5 |
| **T023** | Show original vs distorted evaluation comparisons | T013,T015,T016,T022 | V6 | Flagship stress / G5 |
| **T027** | Normalize UCI data, labels, and one-encounter-per-patient selection | T026 | V7 | UCI demo branch / G1 |
| **T028** | Make disjoint outcome-stratified 60/20/20 partitions | T027 | V7 | UCI demo branch / G1 |
| **T029** | Fit fixed development-only logistic pipeline and emit held-out predictions | T028 | V7 | UCI demo branch / G1 |
| **T030** | Generate artificial 50% age-enriched comparison subset | T029 | V7 | UCI demo branch / G1 |
| **T031** | Freeze reproducible demo artifacts and integrity manifest | T026,T027,T028,T029,T030 | V7 | UCI demo branch / G1 |
| **T032** | Load and label bundled demo scenarios without runtime training | T013,T016,T023,T029,T030,T031 | V7,V9 | Working core / G1, G3, G5 |
| **T041** | Independently validate flagship core and analytical utility | T032,T016,T023 | V11 | Core utility validation / §14 |
| **T017** | Compute complete one-variable subgroup performance | T008,T011,T041 | V4 | Supporting features / G4 after T041 |
| **T018** | Connect selectable subgroup table/chart to UI | T013,T017 | V4 | Supporting features / G4 after T041 |
| **T019** | Implement numeric and prediction KS shift with missingness | T012,T041 | V5 | Supporting features / G4 after T041 |
| **T020** | Implement categorical TVD on union support | T012,T041 | V5 | Supporting features / G4 after T041 |
| **T021** | Show complete distribution comparison with descriptive plots | T013,T019,T020 | V5 | Supporting features / G4 after T041 |
| **T024** | Generate rule-based findings and unavailable reasons | T008,T015,T017,T019,T020,T023 | V8 | Supporting findings / G6 |
| **T025** | Export safe aggregate rectangular CSV tables | T015,T017,T019,T020,T023,T024 | V8 | Supporting exports / G6 |
| **T033** | Integrate all six tabs and mode-dependent end-to-end journeys | T010,T011,T013,T016,T018,T021,T023,T024,T025,T032 | V9 | Full integration / G6 |
| **T034** | Run cross-cutting numerical, negative-path and state regression audit | T033,T041 | V9 | Regression / G6 |
| **T035** | Complete method, data, privacy, and licensing documentation | T026,T031,T033 | V9 | Documentation / G6 |
| **T036** | Preserve verifiable agentic-development and human-review evidence | T001,T002 (ongoing through implementation) | V10 | Ongoing agentic evidence / G6 |
| **T037** | Reproduce in clean Python 3.11 checkout and verify full UCI regeneration | T003,T031,T034,T035 | V9 | Reproducibility / G6 |
| **T038** | Validate optional public deployment or documented local fallback | T033,T035,T037 | V10 | Deployment or exception / G6 |
| **T039** | Record, caption, and independently verify 5–10 minute demonstration | T034,T035,T036,T037,T038 | V10 | Video / G6 |
| **T040** | Freeze release and verify final Canvas submission | T034,T035,T037,T038,T039 | V10 | Final / Dec 17 3:30 PM ET HARD |

Default order is as listed. T004 is submitted per owner; historical verification only. T026–T031 may start earlier when ready; if blocked continue fixture core without claiming UCI completion. T036 evidence collection starts now, T041 precedes G4, full release follows T033–T040. PLAN §4–5 dependencies control.

## 3. Initial repository and Claude Code setup prompt (SETUP-00)

Optional only if orientation/CLAUDE.md guardrails are missing; T001 alone is sufficient to begin in the actual designated repository. It is an **orientation/guardrail prompt**, not an extra implementation task and not a license to perform T002–T040. If used, follow with the separate T001 prompt.

```text
SETUP-00 — SHIFTCheck repository orientation and CLAUDE.md guardrails. Do not implement application features.

1) In the actual user-designated working directory, inspect pwd, Git status/branch/HEAD/remotes, tree, README, Python version, dependency manifests, tests, data, workflows, license and existing CLAUDE.md. Do not create a duplicate repository or overwrite uncommitted changes if location/access is uncertain. If you cannot identify the correct repo, report the blockage and stop.

2) Read the COMPLETE authoritative SPEC.md (v1.1 includes §§13–14, decisions 1–41 and G0–G6), COMPLETE PLAN.md (tasks T001–T041 in revised order) and, if available, PROJECT_DESCRIPTION.md, INTERVIEW_DECISIONS.md and SPEC_AUDIT.md. The SPEC governs requirements; PLAN governs task order. If the expected latest documents are missing or clearly divergent, identify exact paths/content differences and stop rather than assume older snapshots are sufficient. Do not change SPEC or PLAN.

3) Inspect existing implementation and tests without resetting or rewriting; map observed functions/files to PLAN tasks as Completed-evidence / Partial / Missing / Blocked / Unverified. A preexisting module stub alone is not evidence that acceptance passed. Run safe existing import/tests only if the actual environment permits. Report actual commands and failures.

4) Read existing CLAUDE.md if present; preserve useful project-specific instructions. Create or minimally update it only if this repository is confirmed and writing is safe. Keep it concise, and include these persistent rules:
   - Runtime: Python 3.11, exact-pinned approved Streamlit/NumPy/pandas/SciPy/scikit-learn/Plotly/pytest stack; GitHub Actions push/PR tests; no extras without approval.
   - Source of truth: SPEC.md requirements, D1–D41, G0–G6 and course §13 and utility §14; PLAN.md task IDs and dependencies. Never edit these to make a task easier.
   - One task at a time: inspect, plan, implement, targeted tests, broader tests, evidence report, human review when marked, stop. Never auto-advance.
   - Pure, deterministic and independently tested numerical/statistical modules separate from Streamlit UI; preserve explicit positive event semantics and unavailable reasons rather than numeric 0 defaults.
   - Test edge cases: one-class, missingness, 0/1 endpoints, ties, shared calibration edges, KS/TVD, log-odds rank, patient leakage, repeatable seed 42; validate using independent hand/library/invariant oracles.
   - Privacy: only public/synthetic uploads; no persistent or globally cached uploaded records/derived results, no record logging or row-level exports, no secrets/PHI/raw UCI IDs committed; session-scoped state and stale invalidation.
   - UCI: verified canonical SHA and rights; discharge-available predictors; one encounter/patient; patient-disjoint dev/reference/eval; only dev fitted preprocessing; fixed logistic baseline; no training in app; known-hash manifests.
   - Communication: report exact commands/results, independent checks and limits; never claim tests, CI, data regen, deployment, recording or submission passed without evidence. Do not expand scope or rewrite unrelated modules.
   - Required deliverables include original-code LICENSE, README, methods/provenance/dictionary/limitations, aggregate-safe CSV, real agentic workflow evidence and an actual video; respect Nov 23 and Dec 17 course requirements.

5) Only verify (do not independently broaden) any Python 3.11 env already present; create a fresh env ONLY if it is a minimal safe setup step authorized by the owner and does not start full T002; document the commands and whether tests can run. Do not install unrelated dependencies or contact external accounts.

6) Identify the earliest unfinished task after reconciling real acceptance evidence, but DO NOT implement that task. Recommend T001 as the next formal prompt and list any ready independent lanes. Give a concise report: repo/branch/HEAD/tree status; sources read and discrepancies; CLAUDE.md created or changed with diff; existing tests run/exact output; apparent task completion with evidence; secrets/data concerns without exposing secrets; blockers; next single prompt. Stop now and request review.
```

## 4. One primary implementation prompt per PLAN task (41 stable IDs in revised order)

Every fenced block below is independently copyable. The agent must re-read relevant docs and **inspect current files before acting**, even if a previous task was run in another Claude Code session. **Human review** refers to Section 5 below; Claude Code cannot self-approve.

### Prompt T001 — Inspect and reconcile existing repository

```text
SHIFTCheck / Claude Code — implement **ONLY T001: Inspect and reconcile existing repository**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Establish the actual starting point before any agent writes or replaces files.
Schedule/gate context: Reconcile / G0. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§7,9,13; REQ-16/17; D41. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: None. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
No additional planning interview. Record checkpoint as submitted per owner and inspect actual code/test state; do not resubmit or claim task completion without evidence.
Locate the user-designated repository (local and GitHub); inspect branch, git status/log/remotes, tracked files, Python setup, tests, data files, workflows, licenses, secrets, and documentation. Record owner-reported checkpoint submission and instructor feedback; inspect receipt/access if available without blocking current code. Inventory working/partial/missing features against T002–T041. Preserve working code; run existing tests rather than assume they pass; record exact commit ID. Ask for repo access only as an operational prerequisite if access cannot be obtained.
Implementation emphasis for T001: Inventory by PLAN ID, not filename guesses. If the repository is unavailable, stop without initializing a replacement repository in an unknown location. Do not discard uncommitted user edits, force-push, or mark a feature Done from a stub.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`README.md` status note or task checklist in PLAN; no destructive change; inventory with commit SHA and observed commands/results.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Run existing tests/imports if present; record pass/fail/not runnable; check git diff and tracked sensitive files.
Recommended task-specific command(s), subject to actual file structure: git status --short --branch; git log -5 --oneline; git remote -v; git ls-files; python --version; python -m pytest -q (only if a test environment is available).
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Not a statistical calculation; compare existing outputs, if any, to SPEC before reuse.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Concrete repository inventory, evidence-backed task-status reconciliation, and no overwritten prior implementation.
PLAN definition of done: Owner sees inventory and authorizes reuse/next task; any unexpectedly completed task is marked Done only after its acceptance evidence exists.
Human checkpoint: V0. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Repository URL or permissions may be unavailable; never infer absence from missing local checkout.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T002, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T002 — Establish Python environment and typed analysis contracts

```text
SHIFTCheck / Claude Code — implement **ONLY T002: Establish Python environment and typed analysis contracts**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Obtain a minimal, importable, reproducible architecture without building a new framework.
Schedule/gate context: Foundation / G0. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§2,4,7,9 G0; D21,D39,D41; REQ-16. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T001. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Use Python 3.11 venv and exact-pinned `requirements.txt`; retain discovered code organization. Create essential `shiftcheck/` pure-function modules, `app.py`, Streamlit upload configuration, and typed serializable results (`value,status,reason,n,warnings`, cohort/scenario metadata). Define valid/unavailable/error status shape and separate parsing, calculation, UI, and export responsibilities. Add `.gitignore` for venv, caches, local raw UCI and secrets. Prominently put privacy/nonclinical warning in initial page.
Implementation emphasis for T002: Keep result states semantically distinct (defined / unavailable / error) and serializable. Pin actual compatible versions in Python 3.11; document exact versions chosen after installation, not from assumptions. Avoid dependency upgrades unrelated to setup.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`requirements.txt`, `.gitignore`, `.streamlit/config.toml`, `app.py`, `shiftcheck/__init__.py` and small module stubs/contracts; `README.md` startup commands.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Fresh `venv`, installation, import checks, `streamlit run app.py` smoke; contract-serialization tests for defined/unavailable outcomes.
Recommended task-specific command(s), subject to actual file structure: python --version; python -m pip install -r requirements.txt; python -m pytest -q; python -m streamlit run app.py (manual startup smoke).
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Verify an undefined statistic cannot serialize as a numeric zero; no calculation yet.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Pinned environment imports; app boots; contract tested; privacy banner visible; current code on a branch with incremental commits.
PLAN definition of done: Document environment commands and diff; tests executed rather than asserted.
Human checkpoint: V0. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Version incompatibility, dependency pin churn, existing-repo conflicts; avoid architecture migration.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T003, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T003 — Start deterministic test harness and push/PR CI

```text
SHIFTCheck / Claude Code — implement **ONLY T003: Start deterministic test harness and push/PR CI**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Establish continuous, cheap feedback from the first implementation slice.
Schedule/gate context: Foundation / G0. **Effort:** Small. **Human review:** No. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§7,8.1–8.2,9 G0; D38,D39; REQ-16. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T002. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Configure `pytest` synthetic fixtures, no-network routine tests, GitHub Actions on push and PR using Python 3.11 and exact requirements, plus import/Streamlit startup smoke. Ensure CI never downloads UCI. Add commands and minimal expected result shape to README.
Implementation emphasis for T003: Keep workflow trigger coverage for both push and pull_request. A locally green test does not establish remote CI success; report unavailable GitHub permissions separately. No UCI or secrets in routine CI.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`tests/conftest.py`, first contract/smoke test, `.github/workflows/tests.yml`, README test instructions.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Execute `python -m pytest -q` locally and inspect an actual GitHub Actions job when GitHub access exists; deliberately verify action triggers.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q; inspect .github/workflows/tests.yml; inspect the actual push/PR Actions run after an authorized push.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Fixture output is deterministic; no statistical claims are needed for the smoke test.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Test discovery, no network-dependent UCI fixture, push/PR workflow configured, observed local/CI results recorded honestly.
PLAN definition of done: Commit concise test baseline; keep failing CI visible if unresolved.
Human checkpoint: none; gate-wide review still applies. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: GitHub access, CI permissions, dependency resolution. CI passing is not prerequisite for checkpoint submission if not yet working.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T004, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T004 — Reconcile submitted November 23 checkpoint (historical record only)

```text
SHIFTCheck / Claude Code — T004 historical record only, no implementation or resubmission.
Read SPEC.md v1.1 §§13–14 and PLAN T004, and verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. After T001, record the owner-reported submission and instructor feedback. If readily available, inspect existing GitHub/Google Doc access, checkpoint statuses, Commenter permissions and actual Canvas Website URL receipt/timestamp; preserve the original COURSE-01 requirements. Do not contact or solicit feedback from anyone, re-submit, backdate, push or invent receipts. If evidence is unavailable, mark receipt/access unverified and continue with substantive tasks after owner review; historical evidence does not block code. Report observed evidence, gaps, and no-change status. STOP; next default task T026 (or first unblocked foundation task).
```

### Prompt T026 — Verify UCI canonical source, rights, and variable timing

```text
SHIFTCheck / Claude Code — implement **ONLY T026: Verify UCI canonical source, rights, and variable timing**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Gate offline demo generation on a real, reviewable data/source integrity decision.
Schedule/gate context: Early UCI source branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§3.1,3.3,3.5,11; D1,D5–D7,D37; REQ-04/06. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T002. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Inspect official UCI source/dictionary/terms; select exact canonical archive or CSV URL/filename; verify license and redistribution/attribution requirements; manually download and compute verified SHA-256, commit a fixed expected digest in source metadata (not merely print runtime digest); specify exact original codes, missing symbols, age intervals and evidence that each of nine predictors is observable by discharge. Do not commit raw source or identifiers. Document source version, uncertainty and allowed redistribution.
Implementation emphasis for T026: Retrieve the exact official artifact, verify its known hash *against a separately committed expected digest*, and inspect actual dictionary/license/discharge availability evidence. If rights or predictor timing cannot be resolved, stop and seek owner approval; do not fabricate a hash.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`docs/reproduction.md`, `docs/data_dictionary.md`, `scripts/build_demo.py` source metadata/config only, tests for checksum match/mismatch on tiny fixtures.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Known-hash accepts identical bytes, rejects altered bytes and refuses to update expected digest automatically; local-file fallback matches same hash.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_demo_pipeline.py -k checksum; run actual approved canonical-source hash comparison separately.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Human reviews official source citation/field timing/license and checks independently recorded checksum; no guessed canonical checksum.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Canonical source identity/digest committed and defensible; redistribution cleared before data committed; no feature timing violation knowingly included.
PLAN definition of done: Explicit human signoff before T027–T031 release-sensitive work.
Human checkpoint: V7. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Upstream change/offline failure, unclear feature timing or redistribution scope; if genuine incompatibility, flag proposed deviation for owner approval.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T005, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T005 — Create independent tiny binary and two-cohort fixtures

```text
SHIFTCheck / Claude Code — implement **ONLY T005: Create independent tiny binary and two-cohort fixtures**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Provide small truth-known datasets that permit test-driven slices without waiting for UCI acquisition.
Schedule/gate context: Foundation / G1–G2. **Effort:** Small. **Human review:** No. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4,5,7,8.1; D14,D21; REQ-02/03/07. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T002. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Add synthetic 4–8-row labeled sets, one-class set, ties/endpoints, mixed/missing categorical and numeric features, fully unlabeled evaluation, and invalid variants. Identify expectations by hand in comments or test cases; label synthetic fixtures as synthetic. No sensitive records.
Implementation emphasis for T005: Expected oracle must be derived on paper or direct arithmetic first, not copied from the implementation output. Keep fixtures synthetic with tiny exact data and do not add a second external data dependency.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`tests/conftest.py`, `tests/fixtures/*.csv` (small), fixture expectation notes.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Fixture self-consistency assertions, deterministic reads, no ambiguous event coding.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_metrics.py tests/test_validation.py (or dedicated fixture self-tests; do not fabricate absent files).
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Hand-compute Brier for y=[0,1,1,0], p=[.1,.8,.4,.7] -> 0.225; AUROC tie/one-class examples reserved for T008.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Fixtures cover three mode-shaped inputs, missing/invalid variants, no external download, fixed expected outputs.
PLAN definition of done: Tests exist and sample values are traceable by human inspection.
Human checkpoint: none; gate-wide review still applies. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Fixture errors can contaminate later reference checks; review expected numbers independently.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T006, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T006 — Read CSV safely and enforce hard resource limits

```text
SHIFTCheck / Claude Code — implement **ONLY T006: Read CSV safely and enforce hard resource limits**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Reject malformed/oversized input before heavy computation or partial analysis.
Schedule/gate context: Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.3–4.4,8.1; D14,D34,D40; REQ-02. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T005. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
CSV-only uploaded files; enforce per-file byte limit <=25 MB prior to parse and per-dataset row limit <=100,000 prior to expensive functions. Reject malformed or unsupported encoding, duplicate headers (including pandas-mangled names), empty files, missing columns, and unusable types with short non-sensitive messages. No truncation, global cache, disk writes, or record logging.
Implementation emphasis for T006: Inspect raw CSV header before pandas can mangle duplicate column names. Reject at the byte and row boundaries without truncating or echoing row contents; align Streamlit upload maximum with app-level 25 MB policy.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/validation.py`, `tests/test_validation.py`, `.streamlit/config.toml` upload-limit alignment.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Exact boundary and just-over limits (mock size if convenient); malformed/duplicate headers; wrong extension; oversized rows; valid CSV accepted.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_validation.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
No statistics until complete validation; rejects never lead to partial metric denominators.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Oversized/invalid files fail cleanly; valid fixture returns full expected row count; no record values echoed in errors.
PLAN definition of done: Run targeted tests and inspect error text in UI harness.
Human checkpoint: V1. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Streamlit upload-size setting units, CSV parser header-mangling, denial-of-service on pathological CSV.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T007, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T007 — Implement explicit label/probability mapping and cohort validity

```text
SHIFTCheck / Claude Code — implement **ONLY T007: Implement explicit label/probability mapping and cohort validity**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Make event semantics and mathematically legal input states explicit.
Schedule/gate context: Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.1–4.3,5.6; D14,D23,D29; REQ-02/03. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T006. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Validate required probabilities as finite numeric values in [0,1] without silent omissions; map numeric 0/1 directly, otherwise require selected positive label. Require declared positive event even when only one class observed. Reject partial labels in labeled mode, permit explicitly fully unlabeled evaluation; missing prediction column only when no prediction analysis requested. Keep per-cohort independent mappings and require cross-cohort event-semantics declaration.
Implementation emphasis for T007: The event mapping represents clinical event meaning, not sorting order. Recognize explicitly declared one-class labeled data; reject partially labeled input, and let a fully unlabeled comparison omit predictions when only feature-shift is selected.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/validation.py`, result-mapping contract, `tests/test_validation.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
NaN/Inf/strings/-eps/>1; two labels needing explicit positive; one-class mapped; blank partially labeled rejected; unlabeled without probability accepted for features-only shift.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_validation.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Verify no guessed label sign, no observed row loss, one-class retained for Brier/prevalence; semantic equivalence is user-declared, not algorithm-inferred.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Each valid cohort has correct normalized labels/possibly absent predictions; invalid states explain why; row totals preserved.
PLAN definition of done: Human checks mapping examples, error behavior, and declarations.
Human checkpoint: V1. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: String/numeric collision, CSV empty strings, wrongly treating missing labels as negative, user semantic mismatch.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T008, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T008 — Compute core labeled-cohort metrics with independent checks

```text
SHIFTCheck / Claude Code — implement **ONLY T008: Compute core labeled-cohort metrics with independent checks**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Compute correct numeric aggregates and distinguish undefined AUROC from valid zero scores.
Schedule/gate context: Foundation / G1–G2. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§5.1,5.6,8.1; D13,D21; REQ-07. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T007. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Implement observation/event/nonevent counts, prevalence, mean predicted risk, NumPy Brier, sklearn AUROC, `roc_curve` data and structured reasons for unavailable AUROC/ROC (one class, unlabeled, no p). No Brier clipping; all valid eligible observations included.
Implementation emphasis for T008: Use NumPy mean squared probability error and sklearn roc_auc_score / roc_curve as approved. Do not write a quadratic AUROC implementation for production or coerce missing AUROC to 0. Keep denominators all valid labeled rows.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/metrics.py`, `tests/test_metrics.py`, typed result schema as needed.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Perfect Brier=0; confidently wrong Brier; one-class retains Brier/prevalence while AUROC N/A; ties; empty/unlabeled paths disabled.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_metrics.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Hand-check Brier 0.225 for sample in T005; hand-check AUROC 0.75 for y=[0,0,1,1], p=[.1,.4,.35,.8], ties give 0.5; compare to sklearn.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Values and class counts exactly match references; unavailable reason not numeric sentinel.
PLAN definition of done: Targeted pytest green and hand example documented; owner reviews calculations.
Human checkpoint: V2. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Misinterpreted positive class, inverted ROC semantics, one-class exception, accidental rounding.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T009, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T009 — Wire first standalone labeled Streamlit evaluation

```text
SHIFTCheck / Claude Code — implement **ONLY T009: Wire first standalone labeled Streamlit evaluation**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Deliver the first usable upload → validation → metrics path.
Schedule/gate context: Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.1,6.1,6.3,9 G2; D22,D34; REQ-01/07/14. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T007,T008. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Add standalone labeled mode, CSV upload/mapping, privacy notice, Run Evaluation, counts/Brier/AUROC/mean risk/prevalence, and N/A reasons. Do not show results until run; errors near inputs. Support synthetic fixture immediately. No distribution-shift features in this slice.
Implementation emphasis for T009: Use Run Evaluation as a real deliberate computation trigger; invalid changes immediately remove potentially stale results even before the full invalidation task T013. Keep the first complete flow synthetic, not UCI-dependent.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py` and minimal UI helper if truly needed; `tests/test_app_smoke.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Smoke test valid file and invalid file; snapshot non-sensitive status messages; Run Evaluation controls computation.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_app_smoke.py tests/test_metrics.py; python -m streamlit run app.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Manually reconcile visible values against T008 raw function outputs and hand calculations.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: App evaluates a fixture end to end with exact expected metrics; invalid upload has no misleading output.
PLAN definition of done: Launch locally and capture human-approved screenshot/values; tests green.
Human checkpoint: V2. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Rerun state may show stale results until T013; mitigate by clearing metrics on file change immediately.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T010, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T010 — Add correct ROC chart to the first end-to-end path

```text
SHIFTCheck / Claude Code — implement **ONLY T010: Add correct ROC chart to the first end-to-end path**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Make discrimination visual and ensure conditional availability.
Schedule/gate context: Foundation / G1–G2. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§2,5.1,6.1,8.1; D21,D22; REQ-07. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T008,T009. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Plot Plotly ROC using sklearn FPR/TPR/threshold-derived data, diagonal baseline, named axes and hover; show one-class/unlabeled N/A with reason; no fake flat ROC. Keep values in same cohort result structure.
Implementation emphasis for T010: The axes are false-positive rate versus true-positive rate; ROC data must be based on the same p/y as displayed AUROC. Never display a baseline-shaped ROC as though a one-class ROC were defined.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py`, `shiftcheck/metrics.py` if needed, `tests/test_metrics.py`, `tests/test_app_smoke.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Verify expected ROC starts/ends for both-class sample, one-class suppression, and no mislabeled axes.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_metrics.py tests/test_app_smoke.py; python -m streamlit run app.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Compare AUC of plotted ROC steps using trusted sklearn/`numpy.trapezoid` tolerance; tied scores match sklearn semantics.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: A valid labeled fixture displays numerical metrics plus ROC; no chart for undefined case; manual visual inspection recorded.
PLAN definition of done: Owner signs off first complete tiny end-to-end evaluation.
Human checkpoint: V2. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Plotly trace ordering and threshold labeling can mislead if values sorted incorrectly.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T011, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T011 — Add independently mapped two-cohort and fully unlabeled modes

```text
SHIFTCheck / Claude Code — implement **ONLY T011: Add independently mapped two-cohort and fully unlabeled modes**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Support the full reference-versus-evaluation input contract without implying performance where no labels exist.
Schedule/gate context: Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.1–4.3,6.1; D14,D23,D29; REQ-01/03. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T007,T009. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Add reference labeled and evaluation labeled or explicitly fully unlabeled; separate outcome/probability mappings per file; positive-event meaning declaration across cohorts; conditional metrics (reference always labeled, comparison only when labeled with p); allow feature-only unlabeled comparison lacking p. Distinguish mode/cohort in every result.
Implementation emphasis for T011: Independent column names are allowed; event semantics must be declared comparable. A fully unlabeled comparison can offer feature-shift analysis but has no outcome metrics; do not infer hidden outcomes from absent values.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py`, `shiftcheck/validation.py`, `tests/test_app_smoke.py`, `tests/test_validation.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
End-to-end labeled/labeled and labeled/unlabeled, including no-p comparison; partial labels rejected; wrong event mapping requires correction.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_validation.py tests/test_app_smoke.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Confirm no AUROC/Brier/calibration computed from unlabeled outcomes; reference metrics still correct.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Two-cohort rows retained and correct mode-specific N/A shown; no label guessing.
PLAN definition of done: Human checks mode transitions, mapping, and unlabeled explanation.
Human checkpoint: V1. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Implicit cross-cohort label equivalence or presenting missing probability as zero.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T012, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T012 — Validate shift feature compatibility and ID overlap warnings

```text
SHIFTCheck / Claude Code — implement **ONLY T012: Validate shift feature compatibility and ID overlap warnings**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Prevent invalid feature comparison and harmful hidden deduplication.
Schedule/gate context: Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.2–4.4,8.1; D23,D24; REQ-02/10/11. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T011. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
From each cohort identify eligible same-named, type-compatible numeric/categorical fields; exclude mapped IDs, target, prediction and aliases; require upstream rename for disparate headers. Optional per-file IDs: count duplicates/overlap of nonmissing IDs, warn that overlap only interpretable for a shared scheme, never join/delete rows or expose full ID values.
Implementation emphasis for T012: Do not join or deduplicate record rows using optional IDs. Overlap warnings must disclose counts, not the identifiers; same-named and compatible is a required predicate before feature-shift.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/validation.py`, `tests/test_validation.py`, feature-selection UI.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Same/different names, numeric vs string conflict, ID exclusion, repeated/overlapping/missing IDs; metric n unchanged.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_validation.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Independent counts show ID warnings never alter denominators; category 0/1 treated according to declared feature type, not silently recast.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Compatible selectable columns only; incompatible inputs explain remediation; no record identifiers in warning messages.
PLAN definition of done: Owner reviews selected features and overlap warning semantics.
Human checkpoint: V1. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: pandas inference differing across files; accidentally comparing target/prediction as generic features.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T013, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T013 — Guarantee session scope, privacy defaults, and stale-result invalidation

```text
SHIFTCheck / Claude Code — implement **ONLY T013: Guarantee session scope, privacy defaults, and stale-result invalidation**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Make every displayed result unambiguously tied to the current inputs and settings.
Schedule/gate context: Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.4,6.1,6.3,8.1; D34,D35,D40; REQ-02/14. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T009,T011. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Keep uploads/results in `st.session_state` only; do not cache uploaded data or derived results globally or persist records/log them. Create per-run state fingerprint from file contents + mapping + mode/scenario + selected features/group + bin count + stress controls. Clear or mark stale immediately after any relevant change; require new Run Evaluation before showing old values/downloads. Only demo artifacts may use Streamlit cache.
Implementation emphasis for T013: Use content-sensitive file fingerprints rather than filenames alone; include mappings, positive class, bins, grouping and scenario/stress selections. Avoid st.cache_data on user uploads and derivatives. Removing UI output does not imply secure erasure.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py`, optional small `shiftcheck/demo.py` cache-only helper, `tests/test_app_smoke.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Change each input dimension and assert stale data/exports vanish; two independent sessions do not share uploads; code check for cache/write/log misuse.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_app_smoke.py; python -m streamlit run app.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Verify no stale/calibration/shift statistic survives changed cohort; full-file digest guards same-name changed-content case.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Privacy warnings visible; no automatic persistence or cross-session leakage; run fingerprint matches displayed analysis.
PLAN definition of done: Human reviews session behavior and privacy statements; do not call session processing secure deletion.
Human checkpoint: V1,V8. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Streamlit rerun/widget state hazards, inadvertent use of cache_data and path/log exposure.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T014, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T014 — Compute reference-consistent quantile calibration edges

```text
SHIFTCheck / Claude Code — implement **ONLY T014: Compute reference-consistent quantile calibration edges**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Define deterministic partitions shared across reference and comparison.
Schedule/gate context: Flagship calibration / G3. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§5.2,8.1; D11; REQ-08. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T008. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Default requested 10 quantile bins and bounded selectable 2–20 as implementation convention. Derive unique interior quantile cuts solely from reference p. Use explicit left/right boundary convention covering all p in [0,1], including reference min/max, 0/1 and comparison outside reference observed range. Recommendation: `searchsorted(interior_cuts,p,side="right")` and display extended [0,1] outer bounds; a constant reference yields one effective bin.
Implementation emphasis for T014: Quantiles come only from the reference probability vector. Deduplicate coincident interior cuts, define equality on a cut explicitly, cover the entire closed [0,1] range; do not create arbitrary bins by splitting ties.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/calibration.py`, `tests/test_calibration.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
All-equal reference, ties at cuts, duplicated quantiles, endpoints and out-of-reference comparison p; bin IDs in permitted range.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_calibration.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Hand trace p=0,.2,.5,1 for reference interior cuts and assert monotone bin assignment; verify no reference/eval edge recomputation.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Edges identical for reference/eval, effective bin count <= requested, all eligible p assigned exactly once.
PLAN definition of done: Owner reviews boundary table and tie behavior.
Human checkpoint: V3. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Empty-quantile array, floating comparison at cuts, double-counting outer endpoints.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T015, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T015 — Compute calibration tables with count invariants

```text
SHIFTCheck / Claude Code — implement **ONLY T015: Compute calibration tables with count invariants**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Produce auditable per-bin statistics without plotting invalid points.
Schedule/gate context: Flagship calibration / G3. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§5.2,5.6,8.1; D11; REQ-08. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T014,T008. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
For each occupied bin compute interval bounds, n, events, mean predicted probability, event rate and cohort/scenario; track empty/effective bins separately. Accept two-cohort shared edge object, or standalone cohort reference edges; unavailable when labels or required p absent. Do not silently discard empty bins or data; include per-bin method metadata.
Implementation emphasis for T015: Use a single edge object for both cohorts, and distinguish empty-bin descriptors from occupied-bin point metrics. Weighted predicted means and event counts must reconcile exactly with full-cohort totals.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/calibration.py`, `tests/test_calibration.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Occupied/empty bins; all-equal case; one-class data; same edges with comparison outside reference extrema; counts sum to cohort n.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_calibration.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Hand-calculate 2–3-bin means/event rates; verify `sum(bin_n)==n` and overall weighted means equal input means.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Both cohorts reconcile to their n and use same edges; invalid rates never plotted as 0.
PLAN definition of done: Owner checks small explicit calibration table.
Human checkpoint: V3. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: NaN means from empty bins, inconsistent interval display, changed bin indexing across cohorts.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T016, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T016 — Render calibration tables and paired reliability diagram

```text
SHIFTCheck / Claude Code — implement **ONLY T016: Render calibration tables and paired reliability diagram**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Make the shared-bin method visibly interpretable in the app.
Schedule/gate context: Flagship calibration / G3. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§5.2,6.1,8.1; D11,D17,D22; REQ-08. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T011,T013,T015. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Draw interactive mean risk (x) vs observed event frequency (y), identity diagonal, reference/evaluation legends, bin n hover and tabular intervals; expose requested/effective bins, empties, and overall mean p vs prevalence. Unlabeled comparison shows reference calibration and explicit unavailable evaluation reason. Include binning/sample-size caution.
Implementation emphasis for T016: Check chart axes against tables; show requested and effective counts and n per point. In unlabeled comparison mode omit comparison calibration with a reason, not a zero-frequency line.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py`, `tests/test_app_smoke.py`; no extra regression-calibration feature.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Smoke labeled/labeled, labeled/unlabeled, constant-score, boundary cases; assert visible count and absence of empty-point markers.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_calibration.py tests/test_app_smoke.py; python -m streamlit run app.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Manual chart/table reconciliation with T015 and known hand example; inspect axis orientation.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: An interactive coherent chart/table uses shared boundaries and explains limits; owner can reproduce chart points by hand.
PLAN definition of done: Manual screenshot and independent numerical spot check approved.
Human checkpoint: V3. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Accidentally per-cohort binning or interpreting mean-risk gap as proof of full calibration.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T022, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T022 — Implement stable monotone log-odds distortion

```text
SHIFTCheck / Claude Code — implement **ONLY T022: Implement stable monotone log-odds distortion**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Compute the approved artificial stress transform safely at probabilities 0 and 1.
Schedule/gate context: Flagship stress / G5. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§5.5,8.1; D18,D21; REQ-12. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T008. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Pure `distort_probabilities(p, a, b)` with finite intercept, b>0; handle exact p=0 -> 0 and p=1 -> 1, interior `expit(a+b*(log(p)-log1p(-p)))` using SciPy special. Default a=0,b=1; no default clipping for Brier or AUROC. Choose documented finite slider bounds (engineering assumption: a in [-3,3], b in [0.2,3] with 0.1 increments; core function may accept any finite a,b>0).
Implementation emphasis for T022: Preserve p=0 and p=1 exactly for the extended-logit transform; handle p in (0,1) using log(p)-log1p(-p) and expit. b>0 is required; do not clip away endpoint identity to avoid infinities.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/simulation.py`, `tests/test_simulation.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Identity with 0/1; monotonic distinct interior pairs; invalid b<=0, NaN/Inf parameters; no input array mutation.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_simulation.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Hand-check p=.5 -> expit(a) for any b; for a=0,b=2, p=.2 becomes 1/17; AUROC order invariant unless float ties collapse.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Finite in-[0,1] results; identity within tolerance; endpoints exact; rank generally preserved; undefined inputs rejected.
PLAN definition of done: Owner reviews formula and edge cases.
Human checkpoint: V6. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Overflow/infinite logits, inadvertent input clipping, floating ties altering finite-precision AUROC.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T023, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T023 — Show original vs distorted evaluation comparisons

```text
SHIFTCheck / Claude Code — implement **ONLY T023: Show original vs distorted evaluation comparisons**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Demonstrate calibration changes while prediction ordering usually remains the same.
Schedule/gate context: Flagship stress / G5. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§5.5–5.6,6.1; D18,D33; REQ-12. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T013,T015,T016,T022. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Preserve original/reference edges; no guaranteed deterioration. Prepare SPEC §14 fixed settings and tie-aware validation.
Add sliders, default identity, label **ARTIFICIAL PROBABILITY TRANSFORMATION**, recompute AUROC, Brier and calibration using the same approved calibration reference edges; never modify reference cohort or observed labels. Standalone uses its original baseline edges, not transformed quantiles. Disable for unlabeled selected comparison; flag representation-induced ties if AUROC differs numerically.
Implementation emphasis for T023: Reference comparison and y arrays are immutable inputs to the stress display. Reuse original/reference calibration edges rather than recalculating bins from distorted p; original versus transformed outputs must be shown side by side.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py`, `tests/test_simulation.py`, `tests/test_app_smoke.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Original vs identity same metrics; nontrivial transform on a chosen hand fixture changes mean risk and independently calculated Brier (no general worsening/change requirement); reference metrics/edges/y unchanged; unlabeled disabled.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_simulation.py tests/test_calibration.py tests/test_app_smoke.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Check a hand-computed two-point transform and `np.array_equal` of original y/reference arrays before/after run; compare AUC within tolerance.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Visible original/transformed table/plot and prominent artificial label; no real-drift claim.
PLAN definition of done: Owner approves distortion behavior and displayed caveat.
Human checkpoint: V6. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Accidental mutation/recomputation of reference boundaries, ignoring exact endpoints.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T027, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T027 — Normalize UCI data, labels, and one-encounter-per-patient selection

```text
SHIFTCheck / Claude Code — implement **ONLY T027: Normalize UCI data, labels, and one-encounter-per-patient selection**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Create a deterministic patient-unique modeling cohort without outcome-informed selection.
Schedule/gate context: UCI demo branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§3.1–3.3,8.1; D2,D3,D5,D8; REQ-04. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T026. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Read exact validated source with explicit types and normalized `?`/missing markers; verify unique expected readmitted codes; construct y=1 only for `<30`, y=0 for `>30`/`NO`. Sort by stable source keys, seed 42, uniformly select exactly one encounter per patient independent of source row order and outcome; retain patient identifiers only transiently offline; output data-quality/row-count logs without private IDs.
Implementation emphasis for T027: Sort stable keys before selection and use uniform seeded random selection within each patient independent of readmitted, row order, and later outcomes. Keep raw patient IDs only transiently offline and test uniqueness before splitting.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`scripts/build_demo.py` or small internal helper, `tests/test_demo_pipeline.py`, quality notes in reproduction docs.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Tiny patients with repeated encounters, unexpected target code, shuffled source order invariant, per-patient selection distribution logic, patient uniqueness.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_demo_pipeline.py -k "selection or encounter or label".
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Verify seed repeat equivalence, sorted-row independence and no readmission outcome enters encounter choice; no ID predictor.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: All selected rows have unique patients, correct target mapping and documented missingness.
PLAN definition of done: Owner reviews sample source-code mapping and selection invariants.
Human checkpoint: V7. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Source-order sensitivity, `readmitted` special symbols misparsed as comparator signs, sampling bias.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T028, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T028 — Make disjoint outcome-stratified 60/20/20 partitions

```text
SHIFTCheck / Claude Code — implement **ONLY T028: Make disjoint outcome-stratified 60/20/20 partitions**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Reserve disjoint development/reference/original comparison rows with stable composition.
Schedule/gate context: UCI demo branch / G1. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §3.2,8.1; D4; REQ-04. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T027. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Apply seeded, reproducible outcome-stratified 60%/20%/20% split to patient-unique records; document integer rounding and class counts. Assert mutually exclusive patients/encounters, expected aggregate n and both classes in each required cohort; fail informatively if infeasible. No temporal-validation claims.
Implementation emphasis for T028: Use outcome stratification on already patient-unique selected rows, and verify the two-stage proportions genuinely produce 60/20/20 (not 60/20/16). Record class counts and integer rounding.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`scripts/build_demo.py` partition logic, `tests/test_demo_pipeline.py`, manifest partition fields.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Deterministic split on shuffled input, disjoint sets, proportions within integer rounding, stratification checks, too-few-positives failure.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_demo_pipeline.py -k "split or stratified or partition".
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Verify unique patient partition membership and y distribution; ensure no preprocessing fit occurs yet.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: No patient overlap and correct counts; explicit 60/20/20 reproducibility.
PLAN definition of done: Human checks patient-disjointness and stratification evidence.
Human checkpoint: V7. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Incorrect two-stage split fraction, leakage through row-order indexing.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T029, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T029 — Fit fixed development-only logistic pipeline and emit held-out predictions

```text
SHIFTCheck / Claude Code — implement **ONLY T029: Fit fixed development-only logistic pipeline and emit held-out predictions**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Generate reference/comparison probabilities without held-out fitting or model selection.
Schedule/gate context: UCI demo branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§3.2–3.3,8.1; D6–D10,D21; REQ-04. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T028. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Use exactly age one-hot with Unknown/unseen handling and eight numeric predictors with development-fitted median imputation and standard scaling via ColumnTransformer/Pipeline; no race/gender, IDs, target or postdischarge predictors. Fit LogisticRegression L2 C=1 class_weight=None max_iter=1000 random_state=42 using compatible documented solver. Never tune/recalibrate on reference/comparison. Treat convergence warnings as failure to investigate, not silently suppress. Predict both held-out cohorts.
Implementation emphasis for T029: Exactly age plus eight approved numeric columns; age one-hot Unknown/unseen, development-fitted numeric imputer/scaler only; fixed L2 logistic settings. Audit fit/fit_transform invocation destinations and model convergence.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`scripts/build_demo.py`, `tests/test_demo_pipeline.py`, `data/demo_reference.csv`, `data/demo_comparison_original.csv` (after provenance clearance).
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Mock split fit-instrumentation asserting fit only on development; exact feature allowlist/forbidden list, numerical finite p, unseen age, missing numeric, convergence check.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_demo_pipeline.py -k "pipeline or fit or feature or convergence".
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Check held-out preprocessing transformation equals frozen development parameters; reference/comparison never passed to fit/fit_transform.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Two valid patient-disjoint held-out exports with synthetic IDs, correct feature set and fixed model; no retraining at app launch.
PLAN definition of done: Owner reviews leakage audit and model configuration.
Human checkpoint: V7. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Predictor availability/timing, sklearn solver/version behavior, unexpected nonconvergence.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T030, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T030 — Generate artificial 50% age-enriched comparison subset

```text
SHIFTCheck / Claude Code — implement **ONLY T030: Generate artificial 50% age-enriched comparison subset**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Provide reproducible explicitly artificial selection shift without fabricating patients.
Schedule/gate context: UCI demo branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §3.4,8.1; D25–D28; REQ-05. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T029. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Starting only from original comparison, stable-order age-interval parsing; select `floor(n_original/2)` encounters without replacement with seed 42 (the deterministic integer rounding of the approved 50% for odd n), weight 3 if lower age interval >=60 else 1, unknown/unrecognized weight 1. Never condition on y. Preserve selected rows y, p, features; record actual age distribution, missing age, prevalence and explicit overlap with original cohort.
Implementation emphasis for T030: Construct only a subset of original comparison rows. Floor n/2 is PLAN’s deterministic rounding convention for odd n. Age 60+ is based on parsed interval lower bound; use weight 1 for unknown. Never condition on observed y.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`scripts/build_demo.py`, `data/demo_comparison_age_shift.csv`, `tests/test_demo_pipeline.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Tiny weighted no-replacement sampling logic, 50% count within integer rounding, subset proof by synthetic ID, unchanged p/y, seed equivalence, unknown age behavior.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_demo_pipeline.py -k "age or shift or subset".
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Check selection probability logic and no outcome read; do not assert exact achieved 60+ fraction or independence.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Constructed cohort is a deterministic original-comparison subset; overlap and non-temporal nature documented.
PLAN definition of done: Human signs off constructed-shift provenance and actual group frequencies.
Human checkpoint: V7. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Misreading age bins, accidentally sampling with replacement, false guarantee of enriched realization.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T031, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T031 — Freeze reproducible demo artifacts and integrity manifest

```text
SHIFTCheck / Claude Code — implement **ONLY T031: Freeze reproducible demo artifacts and integrity manifest**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Make the bundled demonstration verifiably reproducible with canonical source and pinned environment.
Schedule/gate context: UCI demo branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§3.5,8.1–8.2; D1,D36,D37; REQ-04/05/06. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T026,T027,T028,T029,T030. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Generate only three analysis-ready CSVs, each containing synthetic deterministic row ID, y_true,y_prob,age,race,gender,eight numeric predictors; no raw/source IDs; preserve existing nine-predictor approved selection with age counted once. Write JSON manifest source URL/DOI, committed known SHA, source schema/license, code version, pinned package versions, seed, preprocessing/model, cohort counts/prevalence, synthetic overlap note and output SHA256s. Support automatic source download by default and `--source` offline fallback, both checksum-verified. Regenerate independently and compare canonical output bytes/hashes in pinned environment.
Implementation emphasis for T031: A repeated hash computation is not integrity validation unless compared to a pinned expected source/output hash. Confirm three minimal CSV schemas with synthetic IDs only and no UCI raw identifiers. CI stays cheap and offline.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`data/demo_*.csv`, `data/demo_manifest.json`, `scripts/build_demo.py`, `docs/reproduction.md`, `tests/test_demo_pipeline.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Tampered source hard fail; local fallback hash equality; expected output schemas/counts; repeat pipeline same pinned environment byte/hashes; ensure no raw UCI/IDs in git.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_demo_pipeline.py; python scripts/build_demo.py --source PATH (only with verified authorized local artifact; separate full run).
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Re-run in fresh pinned environment, inspect hashes and leakage assertions; routine pytest uses tiny fixtures, not UCI download.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Three CSVs and manifest replay exactly; source rights recorded; app runtime offline.
PLAN definition of done: Human approves provenance, source redistributability and full regeneration evidence.
Human checkpoint: V7. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Nonreproducible CSV serialization/float/version, large source retrieval, license uncertainty.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T032, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T032 — Load and label bundled demo scenarios without runtime training

```text
SHIFTCheck / Claude Code — implement **ONLY T032: Load and label bundled demo scenarios without runtime training**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Expose the approved UCI example with truthful scenario semantics.
Schedule/gate context: Working core / G1, G3, G5. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§3.4–3.5,4.1,6.1; D1,D28,D36; REQ-01/04/05/06. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T013,T016,T023,T029,T030,T031. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Integrate both flagship use cases into the bundled demo; mark incomplete supporting tabs honestly; T041 follows.
Use local bundled reference and original comparison as default; switch comparison to age-shift subset; label constructed shift and explicit overlap. App loads bundled CSVs offline and does not import/execute training on rerun. Reuse generic validated input and result paths; show Performance, Calibration, Stress Testing as a working core; clearly mark incomplete supporting functionality until implemented; invalidate all affected tabs/downloads upon scenario switch.
Implementation emphasis for T032: Demo loading uses bundled files only; no source fetch or model training from app.py. Default to original comparison and visibly disclose that the artificial cohort overlaps original comparison by design.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/demo.py`, `app.py`, `tests/test_app_smoke.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
No-network demo launch; default original, age scenario switch invalidates old, both pass validation; verify app never calls build_demo.py.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_app_smoke.py tests/test_demo_pipeline.py; python -m streamlit run app.py with network access disabled for demo check.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Manually spot check bundled cohort n, expected prevalence, selected scenario and reference unchanged.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Both flagship use cases work on bundled data locally/offline with validated core metrics, shared bins, stress controls and scenario invalidation; users cannot confuse selected subset with temporal drift.
PLAN definition of done: Human checks demo wording, scenario switch, and provenance.
Human checkpoint: V7,V9. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Runtime path assumptions, hidden training calls, stale UI or misreported overlap.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T041, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T041 — Independently validate flagship core and analytical utility

```text
SHIFTCheck / Claude Code — ONLY T041, core utility and technical validation.
Read SPEC.md v1.1 in full (SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53), especially §§5,8,14, and PLAN T041. Inspect existing code, tests, manifest and actual Git status. Prerequisites: T032,T016,T023 with their required dependencies accepted. Do not call a fixture-only run a UCI demo. No new research study, participant, recruitment, feedback, external reviewer, feature or dependency.
Reuse V2/V3/V6/V7 tests; run existing relevant metrics/calibration/simulation/demo/state tests and current pytest suite; record real commands/pass/fail/skip. Independently calculate U-N expected metrics using arithmetic/sklearn and reference bins using NumPy/direct assignment, not app functions. Prepare short aggregate expected/observed comparison for U-C and U-S using bundled reference/original/age-enriched files, default 10 requested bins, identity (0,1) and fixed (-1,1), (0,2) transforms of original probabilities, with unchanged y/features/reference. Verify rank/ties, exact endpoints, 1e-12 tolerance and actual Brier/AUROC/calibration changes per SPEC §14.2; no guaranteed worsening. Do not fabricate any results or tune transforms to force a desired finding.
Provide concise owner instructions for actual local app U-C/U-S/U-F walkthrough: run original, switch age scenario and verify stale invalidation, inspect shared bins/calibration/metrics and actual age composition, run the fixed transformations separately, reset identity, check disabled stress with unlabeled fixture. Owner personally executes these tasks and records PASS/FAIL/LIMITED/NOT RUN with observed values, limitations and screenshots as useful. Agent may provide technical checks but may not assert owner completion. Keep one small evidence table in existing README/docs/test notes: task, commit and manifest hash, settings, expected/observed aggregate or evidence pointer, status, limitation/fix/retest. No row-level exports or private data. Fix only material core defects, add focused regressions and rerun affected checks.
Acceptance: §14.1 working core and U-N/U-C/U-S/U-F completed with independently checked evidence, no material unresolved defects. A null or improved calibration/Brier finding is valid. Record remaining limitations; no clinical validation, external usability or adoption claim. If UCI/critical correctness blocked, document honestly and stop; no supporting features before accepted core evaluation absent explicit instructor/owner-approved deviation.
Report changed files, exact commands/results, evidence locations, each acceptance criterion, unresolved limitations and owner review needed. STOP. Do not begin T017 until owner independently verifies; T034 reruns affected checks, T035/T039 reuse evidence.
```

### Prompt T017 — Compute complete one-variable subgroup performance

```text
SHIFTCheck / Claude Code — implement **ONLY T017: Compute complete one-variable subgroup performance**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Reuse trusted metrics for every categorical level, including missing.
Schedule/gate context: Supporting features / G4 after T041. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.2–4.3,5.3,8.1; D13,D30–D32; REQ-09. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T008,T011,T041. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Do not start before the owner has completed T041 core utility acceptance (SPEC §14).
Accept exactly one selected categorical feature excluding IDs/targets/prediction. Canonicalize actual missing values as explicit Unknown/Missing internal category while preventing collision with legitimate literal labels. For each cohort/group return n/events/nonevents/prevalence/mean p/Brier/AUROC when defined. Warn if n<30 OR events<5 OR nonevents<5; retain >20 categories and warn without collapsing.
Implementation emphasis for T017: Normalize true missing values without conflating them with a legitimate literal category named Missing. The warning heuristic is OR across n<30, events<5, nonevents<5, and valid Brier remains for one-class groups.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/subgroup.py`, `tests/test_subgroup.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Group-count reconciliation including null/Unknown, one-class groups, exact threshold equality, >20 categories, two labeled cohorts.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_subgroup.py tests/test_metrics.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Compare each subgroup result to compute_performance_metrics on its hand-selected rows; group n sums to original n.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Every eligible labeled row in exactly one group and valid metrics retained even with warning; AUROC N/A for one class.
PLAN definition of done: Owner reviews subgroup table and warning thresholds.
Human checkpoint: V4. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Silent `dropna`, category/label collision, incorrectly suppressing valid Brier due to small groups.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T018, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T018 — Connect selectable subgroup table/chart to UI

```text
SHIFTCheck / Claude Code — implement **ONLY T018: Connect selectable subgroup table/chart to UI**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Let users compare any one declared categorical group without hiding rare levels.
Schedule/gate context: Supporting features / G4 after T041. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§5.3,6.1; D31,D32; REQ-09. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T013,T017. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Show complete sortable table and optional user-selected chart levels; explicit cohort labels and n/event prevalence; warn high-cardinality (>20) while preserving full table; disable outcome-dependent subgroup analysis on fully unlabeled cohort. Keep plotted filters separate from computed group set.
Implementation emphasis for T018: The full sortable table retains all categories even if chart traces are filtered. A feature chosen for subgrouping must be categorical; do not auto-collapse rare groups to satisfy a prettier plot.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py`, `tests/test_app_smoke.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Missing group visible, 21 categories all in table, only chosen plot categories, one-class warnings rendered, unlabeled message.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_subgroup.py tests/test_app_smoke.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Reconcile visible table group totals to T017; no chart filtering may change export or group counts.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: One group variable at a time; complete table, selective chart, accurate N/A and warning labels.
PLAN definition of done: Manual visual inspection and subgroup spot checks.
Human checkpoint: V4. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: UI may accidentally collapse groups or treat numeric columns as categorical.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T019, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T019 — Implement numeric and prediction KS shift with missingness

```text
SHIFTCheck / Claude Code — implement **ONLY T019: Implement numeric and prediction KS shift with missingness**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Calculate descriptive two-cohort numeric differences with transparent denominators.
Schedule/gate context: Supporting features / G4 after T041. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.1–4.3,5.4,8.1; D15,D16,D23; REQ-10. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T012,T041. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Do not start before the owner has completed T041 core utility acceptance (SPEC §14).
Use SciPy `ks_2samp(...).statistic` on finite, nonmissing numeric values; include original n, n missing/nonfinite, n valid, missing fraction, means/medians/selected quantiles, KS statistic and undefined reason if zero valid in either. Support explicit predicted-probability shift only when both p columns valid and present; do not compute p KS from generic feature list; no significance tests.
Implementation emphasis for T019: Use only finite, nonmissing numeric values in KS and disclose their valid n plus original denominators. The returned KS statistic is descriptive; do not return p-values, causal claims or clinical conclusions.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/shift.py`, `tests/test_shift.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Identical arrays KS 0; hand-known separated arrays KS 1; partial missing, all missing, nonfinite values, absent comparison p, incompatible feature types.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_shift.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Compare to SciPy on explicit small samples; denominators sum to original n and KS sample sizes equal recorded finite counts.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Numeric/prediction KS and summary fields exact; no silent exclusions or p-values.
PLAN definition of done: Owner reviews hand KS and missingness example.
Human checkpoint: V5. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Implicit coercion of string categories to numeric; using row count after dropna as original denominator.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T020, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T020 — Implement categorical TVD on union support

```text
SHIFTCheck / Claude Code — implement **ONLY T020: Implement categorical TVD on union support**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Compare categorical compositions including missing values.
Schedule/gate context: Supporting features / G4 after T041. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.3,5.4,8.1; D15,D16; REQ-11. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T012,T041. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Do not start before the owner has completed T041 core utility acceptance (SPEC §14).
Compute TVD `0.5*sum(abs(p_ref-p_eval))` across union of all categories, treating true missing as an explicit separate level. Return per-cohort counts/proportions, denominators and missing rates; TVD unavailable where no comparable category data/compatible types. Never apply significance or pass/fail thresholds.
Implementation emphasis for T020: Build the union of categorical levels including actual missing as a distinct internal level; normalize against all rows in each cohort. Ensure output is 0..1 and symmetric when cohort order is swapped.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/shift.py`, `tests/test_shift.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Identical distributions TVD=0; disjoint levels TVD=1; hand example ref A:3 B:1 vs eval A:1 B:3 -> 0.5; missing in only one cohort.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_shift.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Hand-check union support and normalization sums to one for nonempty cohorts; compare symmetry/invariance to row order.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Exact TVD in [0,1], no lost missing or unseen categories, full denominators.
PLAN definition of done: Owner checks table and hand example.
Human checkpoint: V5. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Pandas dropna and string "Missing" collision, inconsistent type inference.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T021, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T021 — Show complete distribution comparison with descriptive plots

```text
SHIFTCheck / Claude Code — implement **ONLY T021: Show complete distribution comparison with descriptive plots**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Make same-named compatible feature shift interpretable in labeled and unlabeled modes.
Schedule/gate context: Supporting features / G4 after T041. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.4,5.4,6.1; D16,D23; REQ-10/11. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T013,T019,T020. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Add feature selector and ECDF/histograms for numeric variables/prediction scores; side-by-side categorical frequencies/proportions; show missingness fractions and valid denominators adjacent to every KS, TVD. Downsample or aggregate charts only, label display sampling; calculate stats from all eligible rows. Handle empty/unlabeled situations without invented inference.
Implementation emphasis for T021: Display plotting sampling/aggregation labels explicitly and leave calculations on all valid eligible observations. Explain unavailable KS when either cohort lacks finite observed values and missing prediction KS when p absent.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py`, `tests/test_app_smoke.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Labeled/labeled, labeled/unlabeled no-p, numeric empty/nonfinite, categorical unmatched levels, >100k plot data bounded not statistics.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_shift.py tests/test_app_smoke.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Manually reconcile plotted summary values to T019/T020 and raw n; no chart point sampled into metric calculation.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: One correct full two-cohort KS and TVD demonstration; no p-values, alerts, causal or deployment claims.
PLAN definition of done: Owner reviews distributions/denominators and provenance.
Human checkpoint: V5. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Large plot memory; plotting sampled data without disclosure; confusion between KS size and consequence.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T024, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T024 — Generate rule-based findings and unavailable reasons

```text
SHIFTCheck / Claude Code — implement **ONLY T024: Generate rule-based findings and unavailable reasons**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Produce accurate plain-language descriptions without clinical verdicts.
Schedule/gate context: Supporting findings / G6. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§1,5.6,6.3; D33; REQ-13. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T008,T015,T017,T019,T020,T023. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Write deterministic rules for event rate vs mean risk direction, between-cohort prevalence direction when labels exist, unavailable AUROC/ROC reason, observed KS/TVD descriptions, simulation caveat, small-subgroup caution, artificial overlap. No AI runtime text, arbitrary drift thresholds or safe/fail/grading labels.
Implementation emphasis for T024: Rules describe direction/availability only; do not threshold observed KS into a drift alert or infer clinical safety/fairness. Every sentence must be traceable to an identified result field or scenario flag.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/interpretation.py`, `tests/test_interpretation.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Every rule positive/negative/equal/tie/missing/unlabeled; forbidden-phrase regression checks.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_interpretation.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Verify statements agree with input numbers; equal cases use documented numerical comparison tolerance rather than invented clinical cutpoint.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: All findings trace to structured values/status and avoid unsupported implication.
PLAN definition of done: Human reads representative text for scientific appropriateness.
Human checkpoint: V8. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Confusing descriptive shift with harm; accidental claim of fairness/clinical readiness.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T025, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T025 — Export safe aggregate rectangular CSV tables

```text
SHIFTCheck / Claude Code — implement **ONLY T025: Export safe aggregate rectangular CSV tables**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Make results auditable without automatic record-level disclosure.
Schedule/gate context: Supporting exports / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§4.4,6.2,8.1; D19,D33,D34; REQ-15. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T015,T017,T019,T020,T023,T024. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Export overall metrics, calibration bins, subgroup rows, shift summaries and settings/warnings/provenance as logical rectangular CSV bytes. Include mode, named cohort/scenario, run ID/time, sample sizes, mappings/positive event, bin requested/effective, methods, simulation flags, unavailable reasons. Exclude row-level y/p/features and raw IDs. Neutralize dangerous spreadsheet formula prefixes `=,+,-,@` (including leading whitespace/control chars) in ALL untrusted string cells, preserve readable display provenance.
Implementation emphasis for T025: Formula neutralization must handle leading whitespace/control characters before =,+,-,@ for every untrusted text cell (including settings and subgroup names), not just a filename. Never put row-level predictions or ID columns in exports.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`shiftcheck/exports.py`, `tests/test_exports.py`, download tab integration later.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Open CSV in Python parser; formula-label examples, nested/warning fields, absence of row IDs/raw records, cohort/scenario and N/A reasons.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_exports.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Manual examine exported sample row and spreadsheet-style unsafe label; aggregate counts reconcile with analysis objects.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: All required tables downloadable; safe CSV; complete provenance; no automatic observation export.
PLAN definition of done: Owner inspects exported files for privacy and CSV injection.
Human checkpoint: V8. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Filename/content mismatch, metadata leakage, spreadsheet execution through whitespace-prefixed formulas.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T033, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T033 — Integrate all six tabs and mode-dependent end-to-end journeys

```text
SHIFTCheck / Claude Code — implement **ONLY T033: Integrate all six tabs and mode-dependent end-to-end journeys**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Deliver the complete functional Track A workflow with mode-safe results and exports.
Schedule/gate context: Full integration / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§2,6,8.3,9 G6; D22,D28,D35,D41; REQ-01/13/14/15. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T010,T011,T013,T016,T018,T021,T023,T024,T025,T032. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Guided setup -> validation -> Run Evaluation -> Performance, Calibration, Subgroups, Distribution Shift, Stress Testing, Downloads. For each of bundled/standalone/two-cohort labeled/two-cohort unlabeled cases, show correct tabs/N/A; integrate deterministic findings, CSV downloads, warnings, and correct scenario metadata; maintain bounded chart display while metrics use all rows.
Implementation emphasis for T033: Integrate six named tabs and all three modes without introducing a second statistics implementation in the UI. Preserve correct disabled states, invalidation, warnings, provenance and safe aggregate-only downloads.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`app.py`, minimal shared presentation helpers if needed, `tests/test_app_smoke.py`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Four user-journey smoke tests, invalid upload, changing settings/scenario or file, repeated Run, no stale downloads, clean no-data start.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q tests/test_app_smoke.py tests/test_integration.py; python -m streamlit run app.py.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Cross-check displayed values and exports with same structured calculation objects; no second independent UI formula.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: All mandatory advertised UI features navigable, with no crashing/unqualified outputs; no optional feature added.
PLAN definition of done: Owner walks through each mode and verifies tab availability and warnings.
Human checkpoint: V9. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: UI integration regressions, time pressure before release; reduce polish first.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T034, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T034 — Run cross-cutting numerical, negative-path and state regression audit

```text
SHIFTCheck / Claude Code — implement **ONLY T034: Run cross-cutting numerical, negative-path and state regression audit**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Verify interactions and interpretation rather than infer validity from isolated passing tests.
Schedule/gate context: Regression / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§8.1–8.3,10–11,14; D13–D18,D33–D35,D38; REQ-02–16. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T033,T041. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Recheck T041 §14 evidence on the final integrated version; rerun affected tasks after any change. Audit independent hand values for Brier/AUROC/calibration/TVD/KS/distortion; all one-class/unlabeled, endpoint/tie, missing, category/ID, privacy, formula-export, 25MB/100k, stale-state cases. Add integrated tests on small deterministic fixtures and manual demo checklist; inspect numeric tolerance and warning consistency. Confirm no analytical statistics computed from chart-sampled rows.
Implementation emphasis for T034: Add independent regression checks rather than changing expected values to match code. Specifically inspect invalid input, ties, one-class, unlabeled, source-derived scenarios, CSV injection, stale results and cross-session behavior.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`tests/test_integration.py`, refined existing targeted tests, audited output notes in docs or README.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Full `pytest -q`, scenario tests, cross-session smoke where feasible; intentionally break fixtures to ensure tests detect errors.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q; use exact regression commands and manual four-journey scripts recorded in report.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Independent library/hand/invariant checks recorded with input and expected outputs; check warnings scientifically, not only string equality.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Test matrix satisfies all REQ-02–16 criteria, no critical numerical discrepancies, recorded manual signoff.
PLAN definition of done: Owner performs independent spot checks before stabilization.
Human checkpoint: V9. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Test self-reference (same wrong implementation as expected), stale hidden state, overlooked edge cases.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T035, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T035 — Complete method, data, privacy, and licensing documentation

```text
SHIFTCheck / Claude Code — implement **ONLY T035: Complete method, data, privacy, and licensing documentation**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Document statistical and scientific meaning in a fresh-clone usable repository.
Schedule/gate context: Documentation / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§1–3,6.3,8.3,11,13.2,14 COURSE-03/04; REQ-06/13/16/18. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T026,T031,T033. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Summarize actual T041 scenario-based utility results and limitations in existing README/docs; do not imply external usability or adoption.  README: audience, method definitions/references, workflows, supported labels, install/test/launch/rebuild commands, demo walkthrough, verification evidence, no PHI, deployment status/local fallback. Docs: methodology (Brier/AUROC/calibration/KS/TVD/transform), data dictionary, cohort and artificial overlap, limitations, source attribution/license and reproducer manifest. Add `LICENSE` for original code, third-party credits separately. Do not imply clinical validation, fairness certification or chronological shift.
Implementation emphasis for T035: Cross-check each formula and documented example against the actual implementation and recorded test output. Include original-code LICENSE, UCI and third-party attribution, nonclinical and non-temporal disclaimers, and working local steps.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
`README.md`, `LICENSE`, `docs/methodology.md`, `docs/data_dictionary.md`, `docs/limitations.md`, `docs/reproduction.md`.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Check markdown links and run every documented command; grep forbidden claims/unsupported features; source license compliance checklist.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q; execute README install/test/launch commands in suitable environment; inspect README/LICENSE/docs.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Verify equations match implemented functions and example numbers/denominators; reproduce claims against test results.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: All required docs accurate, license present, use instructions and source provenance complete, no invented tests or credentials.
PLAN definition of done: Owner reads the methodology and README with fresh eyes.
Human checkpoint: V9. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Documentation drift, missing source attribution or deployment exception, sensitive data committed in history.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T036, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T036 — Preserve verifiable agentic-development and human-review evidence

```text
SHIFTCheck / Claude Code — implement **ONLY T036: Preserve verifiable agentic-development and human-review evidence**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Ensure instructor-required repo-aware agentic coding and meaningful verification can be shown truthfully.
Schedule/gate context: Ongoing agentic evidence / G6. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§10,13.2 COURSE-02/05; REQ-18. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T001,T002 (ongoing through implementation). Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Develop with Claude Code or equivalent repo-aware agent reading/editing/running code; log concrete task, commit, command/test result, failure caught and correction as work progresses. Keep a minimal private or repository-safe evidence notebook, screenshots/terminal excerpts and authentic commit history; optional `AI_USAGE.md` only if useful. Separate agent output from human independent statistical validation. Prepare an actual example for the required video.
Implementation emphasis for T036: Capture real repository-aware agent interactions, diffs and tests as they happen, with no retrospective invented prompts, failures, screenshots or commits. Keep private records and secrets out of evidence files.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
Real git commits, reviewed diffs, concise safe evidence notes (optional `AI_USAGE.md`); no mandatory extra artifact.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Check logged commands and commit hashes correspond to real runs; inspect no personal records/keys included.
Recommended task-specific command(s), subject to actual file structure: git log --oneline --decorate; git show --stat COMMIT_SHA; verify actual terminal/test logs referenced by the evidence notes.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Human can explain one failure, numerical check, and resulting correction without relying on agent assurance.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Credible evidence of agentic editing/testing and direct user review exists before recording.
PLAN definition of done: Owner verifies narrative is true and understands the implementation.
Human checkpoint: V10. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Chat-only copy/paste would not satisfy course requirement; retrospective invented evidence unacceptable.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T037, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T037 — Reproduce in clean Python 3.11 checkout and verify full UCI regeneration

```text
SHIFTCheck / Claude Code — implement **ONLY T037: Reproduce in clean Python 3.11 checkout and verify full UCI regeneration**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Prove the submission artifact is reproducible outside the development session.
Schedule/gate context: Reproducibility / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§3.5,8.2–8.3,13.2 COURSE-03/04; REQ-04/06/16/18. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T003,T031,T034,T035. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
From fresh clone/clean venv, install pinned requirements, run full pytest and Streamlit app locally without network to UCI, confirm demo works; inspect push/PR CI green. In a separate documented manual job, download known canonical UCI or use verified --source fallback and regenerate three files; verify SHA-256 manifest and row/partition assertions. Audit git for raw IDs, secrets, private data and unwanted generated caches.
Implementation emphasis for T037: Perform a genuinely fresh clone/venv run; distinguish routine no-network bundled demo from separate full source-download/regeneration. Verify both canonical source and generated output hashes using the approved manifest.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
Recorded clean-clone command/output and manifest comparison; updates to `docs/reproduction.md` and README if necessary.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Fresh install, test run, app smoke, separate full checksum/regen; CI no UCI download.
Recommended task-specific command(s), subject to actual file structure: python3.11 -m venv .venv; .venv/bin/python -m pip install -r requirements.txt; .venv/bin/python -m pytest -q; .venv/bin/python -m streamlit run app.py; separate authorized UCI regeneration/checksum.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Inspect source/derived hashes, class counts/partition proof, tests and warnings; no claim of full regeneration until observed.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Fresh clone works as documented and UCI artifacts reproduce in pinned environment, CI green, privacy scan clear.
PLAN definition of done: Owner performs or watches independent clean-clone run.
Human checkpoint: V9. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Dependency environment drift, upstream archive changes, time for full regeneration, platform-specific serialization.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T038, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T038 — Validate optional public deployment or documented local fallback

```text
SHIFTCheck / Claude Code — implement **ONLY T038: Validate optional public deployment or documented local fallback**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Meet official Track A submission handling without expanding statistical product scope.
Schedule/gate context: Deployment or exception / G6. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §2,D20; §13.2 COURSE-04; REQ-18. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T033,T035,T037. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Prefer short bounded attempt at Streamlit deployment only after required local app/tests/docs; verify public demo is public/synthetic and 25MB/100k rules persist. If deployment is blocked, document concrete reason and working fresh-clone local alternative prominently in README; determine correct Canvas third-link handling rather than making up URL. No promise of PHI safety.
Implementation emphasis for T038: The sole owner must open the hosted URL in a signed-out/private browser session and actually evaluate it; verify sharing settings without recruiting another person. If hosting fails, retain the verified local fallback and clearly disclose it; check Canvas instructions rather than inserting a fake third URL.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
Verified deployment URL OR explicit README exception, launch evidence, final URL-handling note.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Incognito/alternate-browser app run and one full demo scenario if deployed; fallback fresh-clone test documented.
Recommended task-specific command(s), subject to actual file structure: python -m streamlit run app.py (local fallback) and actual public-URL incognito smoke if deployed.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Check output matches known demo summary and privacy notice even when hosted; no invented link.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Working URL or legitimate documented fallback consistent with instructor policy; unresolved Canvas link behavior escalated.
PLAN definition of done: Human verifies external access and fallback reason.
Human checkpoint: V10. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Hosting/build quotas, missing dependency, linked-video issues; do not drop testing/docs for hosting polish.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T039, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T039 — Record, caption, and independently verify 5–10 minute demonstration

```text
SHIFTCheck / Claude Code — implement **ONLY T039: Record, caption, and independently verify 5–10 minute demonstration**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
Provide a truthful practical demonstration of completed app and development/verification workflow.
Schedule/gate context: Video / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §2,§13.2,§14 COURSE-02/05; REQ-18. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T034,T035,T036,T037,T038. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Center screen demonstration on both §14 flagship cases, use T041 verified evidence and discuss utility boundaries, then briefly show remaining required functionality.  Rehearse working app screen (not slides-only), record 5–10 minutes: purpose/user, real labeled and reference/shift/constructed scenario, metrics/calibration/subgroup/KS-TVD/stress, limitations, actual agentic coding episode and at least one failure caught by independent test. Record 30-second audio test; captions reviewed. Upload public/unlisted YouTube or U-M-link-accessible MP4 and test rights.
Implementation emphasis for T039: The user, not the agent, must genuinely record or authorize the recording. No screenshots of fictitious UI or spoken metrics that differ from tested numbers. Verify audio, captions, accessibility and duration.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
Video URL, tested captions/audio, concise shot list internal only.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Play whole recording, time duration, audible narration, captions and sharing settings and signed-out/private-window access as appropriate; run app path seen in video.
Recommended task-specific command(s), subject to actual file structure: python -m pytest -q; manually play and inspect 5–10 minute recording with captions/access checks.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
Check every spoken statistic against actual app output and avoid clinical/temporal drift assertions.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: Accessible video is 5–10 min, shows actual running software and agentic workflow plus verification limitation, not fictional features.
PLAN definition of done: Owner personally watches final cut and opens link incognito or U-M account.
Human checkpoint: V10. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Recording failures, permission restrictions, app UI regression after recording.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin T040, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

### Prompt T040 — Freeze release and verify final Canvas submission

```text
SHIFTCheck / Claude Code — implement **ONLY T040: Freeze release and verify final Canvas submission**.

Preflight (mandatory for this standalone prompt): In the actual repository, read complete approved SPEC.md v1.1 and PLAN.md (including SPEC §§13–14 and the revised T001–T041 order), and relevant portions of PROJECT_DESCRIPTION.md and INTERVIEW_DECISIONS.md. SPEC_AUDIT.md is historical/optional; PLAN §6 contains its aliases. Verify SPEC SHA-256 d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53. If the supplied files are named SHIFTCheck_SPEC.md etc., use those exact equivalents or map them to the unprefixed repository names before proceeding. Read any existing CLAUDE.md. Inspect git status and actual related code/tests before editing. Check whether this task already satisfies acceptance; if so, run verification, make no needless rewrite, and report. If sources/permissions or a prerequisite are missing, isolate blocker and STOP. Keep uncommitted user changes intact. State a short local change/test plan first. Do not initiate the next task or broaden scope.

1. OBJECTIVE
End with actually submitted reproducible project, not merely a working local app.
Schedule/gate context: Final / Dec 17 3:30 PM ET HARD. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified). Current implementation status is unverified until inspected.

2. AUTHORITATIVE REQUIREMENTS
SPEC §§8.3,9 G6,13.2–13.3,14 COURSE-03–05; REQ-18. Bind to SPEC's exact formulas, safeguards, acceptance behavior and approved decision IDs; where a REQ alias appears it is a historical traceability alias reproduced in PLAN §6, not permission to rewrite substantive requirements. If the relevant SPEC text conflicts with this prompt, report the precise conflict and follow SPEC; do not silently choose another method.

3. DEPENDENCIES / REQUIRED START STATE
PLAN prerequisites: T034,T035,T037,T038,T039. Check prerequisite files, tests, commit/review evidence and API shapes in the actual repository. If a prerequisite is only a stub or failed tests, mark Blocked and stop this task rather than reimplement its predecessor. Preserve the repo's legitimate naming where SPEC §7 calls filenames suggested; document deviations, do not create a parallel tree.

4. EXACT IMPLEMENTATION SCOPE
Verify tested commit SHA is pushed; CI green; all files, README/LICENSE/data and docs included; no credentials/PHI in repo/history. Check repo/video/deployment URLs (or documented deployment exception and instructor-compatible Canvas handling), public/private permissions, video length/access/captions, demo data provenance and final registration. Submit exactly course-required URLs through Canvas before Dec 17 3:30 PM ET, capture receipt; do not do enhancements after freeze.
Implementation emphasis for T040: Confirm the pushed SHA is the same tested SHA, all three final URL slots/exception rules are handled truthfully, and the Canvas submission receipt is real before the cutoff. Do not add features after final freeze.
Before editing, identify the smallest coherent vertical slice and its public inputs/outputs; prefer a single calculation path for tests, Streamlit and exports. Do not modify unrelated components.

5. EXPECTED FILES / DELIVERABLES
Final repository commit and CI URL, accessible video, deployed URL or documented exception, Canvas receipt.
File paths are PLAN guidance, not evidence those files already exist. Reconcile against the inspected repository; show actual touched paths and ensure any new file belongs to the approved minimal architecture. No unrelated framework, remote service, database or novel statistical feature.

6. AUTOMATED TESTS TO ADD AND EXECUTE
Fresh clone spot check, end-to-end demo and URL access in alternate session; compare submitted commit SHA to tested SHA.
Recommended task-specific command(s), subject to actual file structure: git rev-parse HEAD; git status --short; python -m pytest -q; compare tested/pushed SHA and visible GitHub Actions run; inspect Canvas receipt.
Run newly added targeted tests and the relevant broader currently-runnable suite (normally `python -m pytest -q` when the environment supports it). Record literal commands and results; do not assert CI ran unless a real job was inspected. Any test that cannot run must be listed as NOT RUN with its reason and follow-up. Do not delete, skip or weaken a failing test just to turn a run green.

7. INDEPENDENT STATISTICAL / METHOD VALIDATION
No numerical or scientific claim in README/video contradicts verified app; all scenario/export labels consistent.
The expected result must be derived independently of the function under test (hand arithmetic, a separately validated library oracle, or invariant). For tasks without statistics, inspect actual data/provenance/privacy/permissions instead. Keep exact counts and identifiers out of public logs when they expose records.

8. OBJECTIVE ACCEPTANCE CRITERIA / DONE
Acceptance: G0–G6 and §14 evidence accepted; links and Canvas receipt verified; no unverified test/deployment claims.
PLAN definition of done: Mandatory human final signoff and Canvas submission.
Human checkpoint: V10. Present inspectable evidence before recording Done for human-review tasks. For submissions or external actions, only a real owner-observed receipt/link suffices.

9. CONSTRAINTS AND OUT OF SCOPE
Task-specific risks/blockers: Missed cutoff, link permissions, last-minute edits after verification; target Dec 16 completion.
Never change approved D1–D41, G0–G6, course §13 or utility §14, silently drop invalid rows, replace undefined stats with zeros, use real clinical claims/grades, introduce deferred features, persist private uploads, mutate protected inputs, or modify SPEC/PLAN to justify the implementation. If a confirmed blocker requires deviation, present minimal proposal and stop for owner approval.

10. REQUIRED COMPLETION REPORT
For THIS task only, report: (a) files created/modified and relevant diff/commit SHA if any; (b) exact behavior delivered, preserving existing code where correct; (c) tests added/modified; (d) exact commands actually executed and concise pass/fail/skip results, including any CI status actually inspected; (e) independent numerical/semantic reference and observed comparison, or why not applicable; (f) each measurable acceptance criterion pass/fail/unverified; (g) assumptions/limitations and statistical/privacy implications; (h) regression risks; (i) proposed documentation updates (do not silently edit SPEC/PLAN); (j) remaining blockers, status recommendation and the NEXT task ID *only as a suggestion*. Do not say a human approved anything unless the owner did so explicitly.

11. STOPPING CONDITION
STOP immediately after this task's focused implementation, tests and evidence report. Do not begin another task, do not auto-merge/push/share/submit without authorization, and do not declare owner signoff yourself. Await user review.
```

## 5. Manual verification checkpoints (owner, not Claude Code)

**Rule:** Owner approval is a real human decision, separate from green `pytest`. Use the cases below on non-sensitive synthetic/demo data. Commands are suggestions conditioned on the actual repo paths and installed environment; report the exact commands actually run. For each task, accept only with **input/expected result, observed output, independent oracle/invariant, executed positive and negative tests, exact SHA/diff, and residual limitations**. If any critical discrepancy exists, request revision or mark Blocked. The full review set covers **every PLAN task marked Human review: Yes (38 tasks)**, including checkpoint and release actions.

### V0 — Repo/contract/checkpoint truth

**T001 — Inspect and reconcile existing repository**

- **Inspect/run:** Compare git status, HEAD, remotes and tracked files with the inventory. No working changes lost; verify each claimed Done task with a test or real feature, not a README assertion. Suggested commands: `git status --short --branch; git log -5 --oneline; git remote -v; git ls-files; python --version; python -m pytest -q (only if a test environment is available)`.
- **Independent acceptance evidence:** Not a statistical calculation; compare existing outputs, if any, to SPEC before reuse. Concrete repository inventory, evidence-backed task-status reconciliation, and no overwritten prior implementation. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Repository URL or permissions may be unavailable; never infer absence from missing local checkout. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T002 — Establish Python environment and typed analysis contracts**

- **Inspect/run:** Run Python 3.11 import/install/startup; view privacy banner; inspect a serialized unavailable result and confirm it is not 0. Suggested commands: `python --version; python -m pip install -r requirements.txt; python -m pytest -q; python -m streamlit run app.py (manual startup smoke)`.
- **Independent acceptance evidence:** Verify an undefined statistic cannot serialize as a numeric zero; no calculation yet. Pinned environment imports; app boots; contract tested; privacy banner visible; current code on a branch with incremental commits. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Version incompatibility, dependency pin churn, existing-repo conflicts; avoid architecture migration. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T004 — Reconcile submitted November 23 checkpoint (historical record only)**

- Inspect existing links, sharing settings and Canvas receipt if available; record submitted per owner and instructor feedback. Do not request new feedback, re-submit or backdate. If evidence is missing, record it as unverified, without blocking current coding. COURSE-01 remains the historical acceptance standard.

### V1 — Input semantics, privacy and state

**T006 — Read CSV safely and enforce hard resource limits**

- **Inspect/run:** Try a correct CSV, malformed CSV, duplicated header and oversized input; inspect `n` and confirm no input row or secret appears in errors. Suggested commands: `python -m pytest -q tests/test_validation.py`.
- **Independent acceptance evidence:** No statistics until complete validation; rejects never lead to partial metric denominators. Oversized/invalid files fail cleanly; valid fixture returns full expected row count; no record values echoed in errors. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Streamlit upload-size setting units, CSV parser header-mangling, denial-of-service on pathological CSV. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T007 — Implement explicit label/probability mapping and cohort validity**

- **Inspect/run:** Exercise encoded outcomes `{No,Yes}`, 0/1, one-class and partly blank labels; confirm explicit selected event and that no missing y is assigned 0. Suggested commands: `python -m pytest -q tests/test_validation.py`.
- **Independent acceptance evidence:** Verify no guessed label sign, no observed row loss, one-class retained for Brier/prevalence; semantic equivalence is user-declared, not algorithm-inferred. Each valid cohort has correct normalized labels/possibly absent predictions; invalid states explain why; row totals preserved. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** String/numeric collision, CSV empty strings, wrongly treating missing labels as negative, user semantic mismatch. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T011 — Add independently mapped two-cohort and fully unlabeled modes**

- **Inspect/run:** Compare separate column mappings on reference and evaluation; run labeled+labeled, labeled+fully-unlabeled and unlabeled-without-p; confirm no fabricated evaluation metrics. Suggested commands: `python -m pytest -q tests/test_validation.py tests/test_app_smoke.py`.
- **Independent acceptance evidence:** Confirm no AUROC/Brier/calibration computed from unlabeled outcomes; reference metrics still correct. Two-cohort rows retained and correct mode-specific N/A shown; no label guessing. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Implicit cross-cohort label equivalence or presenting missing probability as zero. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T012 — Validate shift feature compatibility and ID overlap warnings**

- **Inspect/run:** Confirm only same-named compatible comparison fields listed; duplicate/overlap IDs warn by counts, without row removal or leaking identifiers. Suggested commands: `python -m pytest -q tests/test_validation.py`.
- **Independent acceptance evidence:** Independent counts show ID warnings never alter denominators; category 0/1 treated according to declared feature type, not silently recast. Compatible selectable columns only; incompatible inputs explain remediation; no record identifiers in warning messages. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** pandas inference differing across files; accidentally comparing target/prediction as generic features. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T013 — Guarantee session scope, privacy defaults, and stale-result invalidation**

- **Inspect/run:** Change file bytes with same filename, mappings, subgroup, bins, scenario and stress controls; verify old charts, tables and downloads disappear pending rerun. Suggested commands: `python -m pytest -q tests/test_app_smoke.py; python -m streamlit run app.py`.
- **Independent acceptance evidence:** Verify no stale/calibration/shift statistic survives changed cohort; full-file digest guards same-name changed-content case. Privacy warnings visible; no automatic persistence or cross-session leakage; run fingerprint matches displayed analysis. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Streamlit rerun/widget state hazards, inadvertent use of cache_data and path/log exposure. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V2 — Brier, AUROC and ROC

**T008 — Compute core labeled-cohort metrics with independent checks**

- **Inspect/run:** Independently calculate Brier .225 and AUROC .75 on stated tiny cases; inspect one-class Brier available and ROC/AUROC N/A. Suggested commands: `python -m pytest -q tests/test_metrics.py`.
- **Independent acceptance evidence:** Hand-check Brier 0.225 for sample in T005; hand-check AUROC 0.75 for y=[0,0,1,1], p=[.1,.4,.35,.8], ties give 0.5; compare to sklearn. Values and class counts exactly match references; unavailable reason not numeric sentinel. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Misinterpreted positive class, inverted ROC semantics, one-class exception, accidental rounding. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T009 — Wire first standalone labeled Streamlit evaluation**

- **Inspect/run:** Upload synthetic labeled fixture, map columns, click Run Evaluation and match all numbers; change file and ensure prior values are not shown. Suggested commands: `python -m pytest -q tests/test_app_smoke.py tests/test_metrics.py; python -m streamlit run app.py`.
- **Independent acceptance evidence:** Manually reconcile visible values against T008 raw function outputs and hand calculations. App evaluates a fixture end to end with exact expected metrics; invalid upload has no misleading output. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Rerun state may show stale results until T013; mitigate by clearing metrics on file change immediately. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T010 — Add correct ROC chart to the first end-to-end path**

- **Inspect/run:** Inspect ROC axes/diagonal and compare traced AUC with sklearn; suppress trace entirely for a one-class fixture. Suggested commands: `python -m pytest -q tests/test_metrics.py tests/test_app_smoke.py; python -m streamlit run app.py`.
- **Independent acceptance evidence:** Compare AUC of plotted ROC steps using trusted sklearn/`numpy.trapezoid` tolerance; tied scores match sklearn semantics. A valid labeled fixture displays numerical metrics plus ROC; no chart for undefined case; manual visual inspection recorded. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Plotly trace ordering and threshold labeling can mislead if values sorted incorrectly. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V3 — Reference-bin calibration

**T014 — Compute reference-consistent quantile calibration edges**

- **Inspect/run:** Inspect unique reference cut points and side="right" tie behavior, all-equal case, endpoints 0/1 and evaluation scores beyond reference extrema. Suggested commands: `python -m pytest -q tests/test_calibration.py`.
- **Independent acceptance evidence:** Hand trace p=0,.2,.5,1 for reference interior cuts and assert monotone bin assignment; verify no reference/eval edge recomputation. Edges identical for reference/eval, effective bin count <= requested, all eligible p assigned exactly once. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Empty-quantile array, floating comparison at cuts, double-counting outer endpoints. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T015 — Compute calibration tables with count invariants**

- **Inspect/run:** Print per-bin interval/count/event/risk, confirm sums and weighted means exactly match cohorts; no NaN plotted as a zero. Suggested commands: `python -m pytest -q tests/test_calibration.py`.
- **Independent acceptance evidence:** Hand-calculate 2–3-bin means/event rates; verify `sum(bin_n)==n` and overall weighted means equal input means. Both cohorts reconcile to their n and use same edges; invalid rates never plotted as 0. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** NaN means from empty bins, inconsistent interval display, changed bin indexing across cohorts. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T016 — Render calibration tables and paired reliability diagram**

- **Inspect/run:** Match every point against the generated table, verify x and y axes, cohort legend and n hover; check labeled/unlabeled mode warning. Suggested commands: `python -m pytest -q tests/test_calibration.py tests/test_app_smoke.py; python -m streamlit run app.py`.
- **Independent acceptance evidence:** Manual chart/table reconciliation with T015 and known hand example; inspect axis orientation. An interactive coherent chart/table uses shared boundaries and explains limits; owner can reproduce chart points by hand. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Accidentally per-cohort binning or interpreting mean-risk gap as proof of full calibration. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V11 — Independent flagship utility (T041; before G4)

Owner alone executes SPEC §14 U-N/U-C/U-S/U-F. Reuse V2/V3/V6/V7 checks. Verify actual bundled data and commit/manifest, shared ten requested reference bins, scenario switch/stale state, identity and fixed nonidentity `(-1,1)` and `(0,2)` transforms, numerical tolerance and rank/ties. Record aggregate evidence and PASS/FAIL/LIMITED/NOT RUN for each task; fix material defects and rerun. No recruitment or feedback from others, no claims of clinical validation or user adoption. T034 repeats affected checks after integration; T035/T039 reuse evidence. No fabricated outcomes.

### V4 — Subgroup counts/warnings

**T017 — Compute complete one-variable subgroup performance**

- **Inspect/run:** Confirm group counts sum to n, retain true-missing group and one-class Brier, warn on OR threshold and 21-category table. Suggested commands: `python -m pytest -q tests/test_subgroup.py tests/test_metrics.py`.
- **Independent acceptance evidence:** Compare each subgroup result to compute_performance_metrics on its hand-selected rows; group n sums to original n. Every eligible labeled row in exactly one group and valid metrics retained even with warning; AUROC N/A for one class. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Silent `dropna`, category/label collision, incorrectly suppressing valid Brier due to small groups. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T018 — Connect selectable subgroup table/chart to UI**

- **Inspect/run:** Open sortable table with 21 categories; select chart subset; ensure all category rows and totals remain unchanged. Suggested commands: `python -m pytest -q tests/test_subgroup.py tests/test_app_smoke.py`.
- **Independent acceptance evidence:** Reconcile visible table group totals to T017; no chart filtering may change export or group counts. One group variable at a time; complete table, selective chart, accurate N/A and warning labels. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** UI may accidentally collapse groups or treat numeric columns as categorical. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V5 — Numeric KS/categorical TVD

**T019 — Implement numeric and prediction KS shift with missingness**

- **Inspect/run:** Check hand-separated KS=1 and identical KS=0; compare to SciPy and match finite/missing counts to full original n. Suggested commands: `python -m pytest -q tests/test_shift.py`.
- **Independent acceptance evidence:** Compare to SciPy on explicit small samples; denominators sum to original n and KS sample sizes equal recorded finite counts. Numeric/prediction KS and summary fields exact; no silent exclusions or p-values. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Implicit coercion of string categories to numeric; using row count after dropna as original denominator. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T020 — Implement categorical TVD on union support**

- **Inspect/run:** Compute hand TVD=.5 for 3:1 vs 1:3; check disjoint=1, identical=0 and Missing-only-on-one-side case. Suggested commands: `python -m pytest -q tests/test_shift.py`.
- **Independent acceptance evidence:** Hand-check union support and normalization sums to one for nonempty cohorts; compare symmetry/invariance to row order. Exact TVD in [0,1], no lost missing or unseen categories, full denominators. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Pandas dropna and string "Missing" collision, inconsistent type inference. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T021 — Show complete distribution comparison with descriptive plots**

- **Inspect/run:** Run numeric and categorical shift display, labeled/unlabeled and all-missing; verify chart sampling labels and denominator reporting. Suggested commands: `python -m pytest -q tests/test_shift.py tests/test_app_smoke.py`.
- **Independent acceptance evidence:** Manually reconcile plotted summary values to T019/T020 and raw n; no chart point sampled into metric calculation. One correct full two-cohort KS and TVD demonstration; no p-values, alerts, causal or deployment claims. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Large plot memory; plotting sampled data without disclosure; confusion between KS size and consequence. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V6 — Log-odds stress test

**T022 — Implement stable monotone log-odds distortion**

- **Inspect/run:** Hand-check p=.5 transformed to expit(a), p=.2 to 1/17 when a=0,b=2, endpoints exact, b<=0 rejected and input unmodified. Suggested commands: `python -m pytest -q tests/test_simulation.py`.
- **Independent acceptance evidence:** Hand-check p=.5 -> expit(a) for any b; for a=0,b=2, p=.2 becomes 1/17; AUROC order invariant unless float ties collapse. Finite in-[0,1] results; identity within tolerance; endpoints exact; rank generally preserved; undefined inputs rejected. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Overflow/infinite logits, inadvertent input clipping, floating ties altering finite-precision AUROC. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T023 — Show original vs distorted evaluation comparisons**

- **Inspect/run:** Compare identity mode, an altered setting and disabled unlabeled stress; confirm unchanged reference/y and original calibration boundaries. Suggested commands: `python -m pytest -q tests/test_simulation.py tests/test_calibration.py tests/test_app_smoke.py`.
- **Independent acceptance evidence:** Check a hand-computed two-point transform and `np.array_equal` of original y/reference arrays before/after run; compare AUC within tolerance. Visible original/transformed table/plot and prominent artificial label; no real-drift claim. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Accidental mutation/recomputation of reference boundaries, ignoring exact endpoints. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V7 — UCI source, partitions and leakage

**T026 — Verify UCI canonical source, rights, and variable timing**

- **Inspect/run:** Read official source/license/dictionary evidence; confirm fixed SHA from real artifact, negative altered-source test and predictor timing at discharge. Suggested commands: `python -m pytest -q tests/test_demo_pipeline.py -k checksum; run actual approved canonical-source hash comparison separately`.
- **Independent acceptance evidence:** Human reviews official source citation/field timing/license and checks independently recorded checksum; no guessed canonical checksum. Canonical source identity/digest committed and defensible; redistribution cleared before data committed; no feature timing violation knowingly included. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Upstream change/offline failure, unclear feature timing or redistribution scope; if genuine incompatibility, flag proposed deviation for owner approval. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T027 — Normalize UCI data, labels, and one-encounter-per-patient selection**

- **Inspect/run:** Inspect target code mapping and shuffled-source selection invariant; audit selection for outcome independence and patient ID uniqueness. Suggested commands: `python -m pytest -q tests/test_demo_pipeline.py -k "selection or encounter or label"`.
- **Independent acceptance evidence:** Verify seed repeat equivalence, sorted-row independence and no readmission outcome enters encounter choice; no ID predictor. All selected rows have unique patients, correct target mapping and documented missingness. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Source-order sensitivity, `readmitted` special symbols misparsed as comparator signs, sampling bias. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T028 — Make disjoint outcome-stratified 60/20/20 partitions**

- **Inspect/run:** Review 60/20/20 count arithmetic, class representation and patient-disjoint sets; verify all patients assigned to exactly one partition. Suggested commands: `python -m pytest -q tests/test_demo_pipeline.py -k "split or stratified or partition"`.
- **Independent acceptance evidence:** Verify unique patient partition membership and y distribution; ensure no preprocessing fit occurs yet. No patient overlap and correct counts; explicit 60/20/20 reproducibility. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Incorrect two-stage split fraction, leakage through row-order indexing. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T029 — Fit fixed development-only logistic pipeline and emit held-out predictions**

- **Inspect/run:** Inspect fitted ColumnTransformer/Pipeline and feature list; test that scaler/median/encoder learned only from development and solver converged. Suggested commands: `python -m pytest -q tests/test_demo_pipeline.py -k "pipeline or fit or feature or convergence"`.
- **Independent acceptance evidence:** Check held-out preprocessing transformation equals frozen development parameters; reference/comparison never passed to fit/fit_transform. Two valid patient-disjoint held-out exports with synthetic IDs, correct feature set and fixed model; no retraining at app launch. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Predictor availability/timing, sklearn solver/version behavior, unexpected nonconvergence. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T030 — Generate artificial 50% age-enriched comparison subset**

- **Inspect/run:** Inspect selection row IDs and 50% count, 3:1 weights from age intervals, unknown weight=1 and exact preserved y/p; document overlap. Suggested commands: `python -m pytest -q tests/test_demo_pipeline.py -k "age or shift or subset"`.
- **Independent acceptance evidence:** Check selection probability logic and no outcome read; do not assert exact achieved 60+ fraction or independence. Constructed cohort is a deterministic original-comparison subset; overlap and non-temporal nature documented. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Misreading age bins, accidentally sampling with replacement, false guarantee of enriched realization. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T031 — Freeze reproducible demo artifacts and integrity manifest**

- **Inspect/run:** Check manifest expected hashes against independent rerun bytes; inspect three CSV headers and git tracked files for raw UCI or patient/encounter IDs. Suggested commands: `python -m pytest -q tests/test_demo_pipeline.py; python scripts/build_demo.py --source PATH (only with verified authorized local artifact; separate full run)`.
- **Independent acceptance evidence:** Re-run in fresh pinned environment, inspect hashes and leakage assertions; routine pytest uses tiny fixtures, not UCI download. Three CSVs and manifest replay exactly; source rights recorded; app runtime offline. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Nonreproducible CSV serialization/float/version, large source retrieval, license uncertainty. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T032 — Load and label bundled demo scenarios without runtime training**

- **Inspect/run:** Launch with networking disabled and switch original to artificial mode; inspect reference invariance, correct scenario text and invalidation. Suggested commands: `python -m pytest -q tests/test_app_smoke.py tests/test_demo_pipeline.py; python -m streamlit run app.py with network access disabled for demo check`.
- **Independent acceptance evidence:** Manually spot check bundled cohort n, expected prevalence, selected scenario and reference unchanged. Two demo scenarios work locally/offline; users cannot confuse selected subset with temporal drift. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Runtime path assumptions, hidden training calls, stale UI or misreported overlap. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V8 — Interpretation/aggregate-export safety

**T013 — Guarantee session scope, privacy defaults, and stale-result invalidation**

- **Inspect/run:** Change file bytes with same filename, mappings, subgroup, bins, scenario and stress controls; verify old charts, tables and downloads disappear pending rerun. Suggested commands: `python -m pytest -q tests/test_app_smoke.py; python -m streamlit run app.py`.
- **Independent acceptance evidence:** Verify no stale/calibration/shift statistic survives changed cohort; full-file digest guards same-name changed-content case. Privacy warnings visible; no automatic persistence or cross-session leakage; run fingerprint matches displayed analysis. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Streamlit rerun/widget state hazards, inadvertent use of cache_data and path/log exposure. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T024 — Generate rule-based findings and unavailable reasons**

- **Inspect/run:** Read representative findings for higher/lower/equal rates, undefined AUROC, missing KS and artificial scenarios; reject causal or clinical inference. Suggested commands: `python -m pytest -q tests/test_interpretation.py`.
- **Independent acceptance evidence:** Verify statements agree with input numbers; equal cases use documented numerical comparison tolerance rather than invented clinical cutpoint. All findings trace to structured values/status and avoid unsupported implication. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Confusing descriptive shift with harm; accidental claim of fairness/clinical readiness. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T025 — Export safe aggregate rectangular CSV tables**

- **Inspect/run:** Open downloaded overall/calibration/subgroup/shift/settings CSVs; test whitespace-prefixed =,+,-,@ values and confirm no raw ID/y/p rows. Suggested commands: `python -m pytest -q tests/test_exports.py`.
- **Independent acceptance evidence:** Manual examine exported sample row and spreadsheet-style unsafe label; aggregate counts reconcile with analysis objects. All required tables downloadable; safe CSV; complete provenance; no automatic observation export. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Filename/content mismatch, metadata leakage, spreadsheet execution through whitespace-prefixed formulas. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V9 — Full app, docs and independent reproduction

**T032 — Load and label bundled demo scenarios without runtime training**

- **Inspect/run:** Launch with networking disabled and switch original to artificial mode; inspect reference invariance, correct scenario text and invalidation. Suggested commands: `python -m pytest -q tests/test_app_smoke.py tests/test_demo_pipeline.py; python -m streamlit run app.py with network access disabled for demo check`.
- **Independent acceptance evidence:** Manually spot check bundled cohort n, expected prevalence, selected scenario and reference unchanged. Two demo scenarios work locally/offline; users cannot confuse selected subset with temporal drift. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Runtime path assumptions, hidden training calls, stale UI or misreported overlap. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T033 — Integrate all six tabs and mode-dependent end-to-end journeys**

- **Inspect/run:** Walk through bundled, standalone, two-cohort labeled and fully unlabeled; check all six tabs, N/A, downloads and changed-input reruns. Suggested commands: `python -m pytest -q tests/test_app_smoke.py tests/test_integration.py; python -m streamlit run app.py`.
- **Independent acceptance evidence:** Cross-check displayed values and exports with same structured calculation objects; no second independent UI formula. All mandatory advertised UI features navigable, with no crashing/unqualified outputs; no optional feature added. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** UI integration regressions, time pressure before release; reduce polish first. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T034 — Run cross-cutting numerical, negative-path and state regression audit**

- **Inspect/run:** Read independent oracles for Brier/AUROC/KS/TVD/calibration/simulation; deliberately inject a known wrong fixture and verify a test fails. Suggested commands: `python -m pytest -q; use exact regression commands and manual four-journey scripts recorded in report`.
- **Independent acceptance evidence:** Independent library/hand/invariant checks recorded with input and expected outputs; check warnings scientifically, not only string equality. Test matrix satisfies all REQ-02–16 criteria, no critical numerical discrepancies, recorded manual signoff. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Test self-reference (same wrong implementation as expected), stale hidden state, overlooked edge cases. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T035 — Complete method, data, privacy, and licensing documentation**

- **Inspect/run:** Freshly follow README setup/run/test directions; inspect LICENSE, data dictionary, source rights and method equations against actual results. Suggested commands: `python -m pytest -q; execute README install/test/launch commands in suitable environment; inspect README/LICENSE/docs`.
- **Independent acceptance evidence:** Verify equations match implemented functions and example numbers/denominators; reproduce claims against test results. All required docs accurate, license present, use instructions and source provenance complete, no invented tests or credentials. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Documentation drift, missing source attribution or deployment exception, sensitive data committed in history. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T037 — Reproduce in clean Python 3.11 checkout and verify full UCI regeneration**

- **Inspect/run:** Watch or perform a fresh-clone Python 3.11 install/test/launch; separately compare UCI source checksum and generated file hashes. Suggested commands: `python3.11 -m venv .venv; .venv/bin/python -m pip install -r requirements.txt; .venv/bin/python -m pytest -q; .venv/bin/python -m streamlit run app.py; separate authorized UCI regeneration/checksum`.
- **Independent acceptance evidence:** Inspect source/derived hashes, class counts/partition proof, tests and warnings; no claim of full regeneration until observed. Fresh clone works as documented and UCI artifacts reproduce in pinned environment, CI green, privacy scan clear. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Dependency environment drift, upstream archive changes, time for full regeneration, platform-specific serialization. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

### V10 — Agentic coding evidence and final delivery

**T036 — Preserve verifiable agentic-development and human-review evidence**

- **Inspect/run:** Open authentic git diff and tests corresponding to one repo-aware agent episode; explain the bug caught and correction from evidence. Suggested commands: `git log --oneline --decorate; git show --stat COMMIT_SHA; verify actual terminal/test logs referenced by the evidence notes`.
- **Independent acceptance evidence:** Human can explain one failure, numerical check, and resulting correction without relying on agent assurance. Credible evidence of agentic editing/testing and direct user review exists before recording. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Chat-only copy/paste would not satisfy course requirement; retrospective invented evidence unacceptable. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T038 — Validate optional public deployment or documented local fallback**

- **Inspect/run:** Test public app incognito (if present) or local fallback from fresh clone; review factual README reason for no hosting. Suggested commands: `python -m streamlit run app.py (local fallback) and actual public-URL incognito smoke if deployed`.
- **Independent acceptance evidence:** Check output matches known demo summary and privacy notice even when hosted; no invented link. Working URL or legitimate documented fallback consistent with instructor policy; unresolved Canvas link behavior escalated. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Hosting/build quotas, missing dependency, linked-video issues; do not drop testing/docs for hosting polish. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T039 — Record, caption, and independently verify 5–10 minute demonstration**

- **Inspect/run:** Watch entire video, confirm 5–10 minute length, working app, real agentic/test lesson, captions, audio and link access. Suggested commands: `python -m pytest -q; manually play and inspect 5–10 minute recording with captions/access checks`.
- **Independent acceptance evidence:** Check every spoken statistic against actual app output and avoid clinical/temporal drift assertions. Accessible video is 5–10 min, shows actual running software and agentic workflow plus verification limitation, not fictional features. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Recording failures, permission restrictions, app UI regression after recording. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

**T040 — Freeze release and verify final Canvas submission**

- **Inspect/run:** Compare tested SHA with pushed SHA, CI, README/LICENSE, accessible URLs or documented exception, Canvas screenshot/receipt and cutoff. Suggested commands: `git rev-parse HEAD; git status --short; python -m pytest -q; compare tested/pushed SHA and visible GitHub Actions run; inspect Canvas receipt`.
- **Independent acceptance evidence:** No numerical or scientific claim in README/video contradicts verified app; all scenario/export labels consistent. G0–G6 accepted; links and Canvas receipt verified; no unverified test/deployment claims. Include relevant output tables/charts, literal test summary and SHA or inspected file state; for external actions, real links/receipt.
- **Misleading failure modes:** Missed cutoff, link permissions, last-minute edits after verification; target Dec 16 completion. Require correction if required tests fail, outputs misrepresent event semantics, counts or provenance, privacy is weakened, or any acceptance claim lacks observed evidence. Never let task/CI green replace personal statistical inspection.
- **Owner decision to record:** `Approved` / `Needs revision` / `Blocked` / `Not reviewed`, date, reviewed commit/hash, one-line rationale. Only the owner can change this field; progress tracker remains unapproved until then.

## 6. Integration, reproducibility and final completion sequence

**This is an independent *release verification checklist*, not permission to duplicate implementation or auto-run the task library.** Execute the corresponding primary prompts T033–T040 in their approved dependency order. If a verification fails, use the recovery prompt and rerun affected tests before continuing. The final report must label each check `Verified`, `Failed`, `Not run`, or `Blocked`, with actual evidence.

### D1. End-to-end application testing — T033/T034

- [ ] Start from no uploaded data: privacy warning, correct guidance, no fabricated metrics or stale results.
- [ ] **Bundled UCI**: default reference + original comparison; change to constructed age-shift scenario, verify overlap disclosure and fresh rerun; assess Performance, Calibration, Subgroups, Distribution Shift, Stress Testing and Downloads.
- [ ] **Standalone labeled CSV**: explicit mapping, Run Evaluation, n/events/prevalence/mean p/Brier/AUROC/ROC, calibration table/plot and valid stress test. Test one-class labeled input separately.
- [ ] **Uploaded reference + labeled evaluation**: independent mappings and shared event meaning, shared quantile boundaries, both-cohort metrics, categorical subgroup, KS/TVD, scenario and settings exports.
- [ ] **Uploaded reference + *fully unlabeled* evaluation**, including no prediction column for feature-only shift: reference metrics remain, evaluation outcome metrics/calibration/stress explain unavailable, compatible feature-shift remains usable.
- [ ] Invalid CSV/label/probability/out-of-range/resource boundary, duplicate/overlap IDs, empty/missing features and failed upload show actionable non-sensitive messages; nothing is silently dropped from mandatory denominators.
- [ ] Changing file **bytes** under same filename, positive class, cohort mapping, bins, group, plotted feature, stress values or demo scenario removes stale charts and downloadable reports until rerun; a second session does not show the first session's inputs.

### D2. Numerical regression testing — T034

- [ ] Run `python -m pytest -q` on the current tested SHA, then inspect actual GitHub Actions results on push/PR where accessible; record command, version, number of tests and failures honestly.
- [ ] Independently check Brier **0.225** for y=[0,1,1,0], p=[0.1,0.8,0.4,0.7]; AUROC **0.75** for y=[0,0,1,1], p=[0.1,0.4,0.35,0.8]; exact ties and one-class N/A.
- [ ] Verify reference-only, shared calibration edges; constant-score collapse; endpoints 0/1; every eligible observation assigned once and bin n totals match.
- [ ] Check subgroup n sum, missing/unknown retained, one-class Brier, n<30/events<5/nonevents<5 warning OR condition and 21-category retention.
- [ ] Verify KS=0 identical and KS=1 separated numeric samples, compare to SciPy; TVD **0.5** for 3:1 versus 1:3, Missing union support, symmetry, no p-values or clinical alerts.
- [ ] Verify stress identity `(a,b)=(0,1)`, transformed p=0.2 -> 1/17 with a=0,b=2, finite p=0/1, unchanged labels/reference and stable rank up to floating ties.
- [ ] Open aggregate CSVs and test formula-injection labels beginning with whitespace/control then =,+,-,@; no record-level y/p/ID fields. Recheck UI interpretation for unsupported clinical/fairness/temporal conclusions.

### D3. Clean-environment and source reproducibility — T031/T037

- [ ] On a **new clone**, verify `python3.11` version, create venv, install exact `requirements.txt`, run `python -m pytest -q` and `python -m streamlit run app.py` using README instructions. Record actual OS/Python/dependency versions and failures; do not claim clean run based on a developer's existing environment.
- [ ] Disconnect external network after installation and verify bundled demo CSVs still load with no model fit or UCI download.
- [ ] **Separately** execute approved `scripts/build_demo.py` with checksum-verifiable canonical UCI source or `--source PATH` fallback after source rights/field timing signoff. Verify expected canonical SHA, patient uniqueness, 60/20/20 splits, development-only fit, fixed model, 50% 3:1 weighted no-replacement age subset, synthetic IDs, all three CSV hashes and committed manifest. If full rerun is not actually performed, mark **Not run** and G1/G6 incomplete. Routine CI must not download UCI.

### D4. Documentation and policy verification — T035/T036

- [ ] README gives purpose/users, three flows, methods, assumptions, pinned installation/launch/testing/rebuilding, privacy precautions, reproducibility evidence, deployment status/fallback and nonclinical limits.
- [ ] `LICENSE` covers original code; UCI license/source credit and third-party package/data attribution are separate and accurate; docs include methodology equations, data dictionary, provenance/manifest and constructed-cohort overlap.
- [ ] Mathematical formulas and reported example results are checked against actual tested implementation. No unsupported source checksum, test run, current hosting claim or real temporal-drift/clinical deployment claim appears.
- [ ] Preserve at least one authentic repo-aware Claude Code workflow (task, diff, executed test, independently caught failure/repair) for discussion in the final video; no fabricated agent transcript, screenshots or history. AI usage acknowledgments as required by current course sources.

### D5. Demonstration readiness — T038/T039

- [ ] Outline a **real 5–10 minute** screen recording: motivation (0–1 min); interface/demo (1–2); metrics/ROC/calibration (2–4); subgroups/distribution shift (4–6); artificial stress (6–7); agentic coding + independent numerical failure lesson (7–9); limitations/reproduction/final takeaway (9–10). Adjust within 5–10 minutes to match genuine recorded features; do not invent results.
- [ ] Perform a ~30-second audio trial; record working application, not just slides. Check actual plots, warnings, export, simulation and labels as spoken. Add/review captions and video hosting permissions, and play the final entire video in a signed-out/private browser session as appropriate.
- [ ] Validate accessible deployment if present, or honest README exception and tested fresh-clone local workflow if not. Confirm Canvas handling of third link rather than inventing a public URL.

### D6. Final grading and submission — T040

- [ ] Compare completed SPEC §2 items 1–14, G0–G6, SPEC §13 COURSE-01–05 and §14 utility evidence and PLAN REQ-01–18 against executed evidence; record exceptions rather than altering criteria.
- [ ] Confirm GitHub commit is pushed and matches the SHA tested in `pytest`, source data and safe output artifacts, docs and `LICENSE` committed, real CI green, no secrets/identifiable records/raw UCI IDs in repository/history.
- [ ] Open repository URL, video URL and deployed app URL **or instructor-permitted documented fallback** in a private/signed-out browser session as appropriate; verify link access, real captions, video 5–10 minute duration and README instructions.
- [ ] Submit exactly as current Canvas instructions require before **December 17, 2026, 3:30 PM America/Detroit**; verify actual receipt and timestamp. External submission may require owner action. No claim of success without receipt.

## 7. Reusable RECOVERY PROMPT (one affected task only)

```text
RECOVERY — SHIFTCheck / one failing task or regression only

Context supplied by the user: [TASK ID], [observed error, failing test or UI case], [recent commit/diff if known]. Work only in the actual repo; do not assume previous chat state is current.

1. Re-read approved SPEC.md exact relevant sections/decisions, PLAN.md task acceptance/dependencies, existing CLAUDE.md, and relevant supporting limitations. Inspect git status/HEAD/diff before editing; preserve uncommitted user work. Do not modify SPEC/PLAN.
2. Find and read the failing test, exact error output, implicated code call path, known input fixture, recent changes and dependency versions. Reproduce with the narrowest actual command or UI steps; report commands and exact error. If environment prevents reproduction, say so instead of guessing it passed.
3. Distinguish (a) code bug, (b) incorrect test expectation, (c) fixture/data/source corruption, (d) environment/dependency issue, (e) approved specification ambiguity/conflict. Derive independent expected statistic from hand arithmetic, a separate trusted library or invariant before changing numerical tests. Check whether the positive label, input n, missingness, calibration boundaries, patient split or simulator endpoints explain the result.
4. Write a short root-cause hypothesis with file/line and evidence. Propose the smallest correction compatible with SPEC/D1–D41. Never replace undefined statistics by zero, silently exclude rows, relax privacy, suppress warnings, fudge source checksum, tune the UCI model, or change methods to make tests pass.
5. Make only the narrowly necessary change and add a regression test that failed before and passes after, with an independently justified expected result. Do not delete/skip/weaken existing tests or rewrite unrelated modules. If an approved requirement is impossible, flag exact conflict and STOP for owner approval.
6. Run targeted tests, relevant broader tests and task-specific manual smoke/independent numerical checks; record EXACT commands, stdout summary, failures and not-run cases. Inspect new regression risks. For UI issues, recheck state invalidation, disabled-mode semantics and privacy; for UCI, recheck source integrity/leakage; for export, recheck formula safety and no row data.
7. Report: task ID and real repo SHA; reproduced failure and root cause; minimal patch/files changed; regression test and independent oracle; exact executed test commands/results; limits and remaining blockers; whether original task acceptance is now satisfied. Do not claim CI/deployment/source regeneration succeeded if not observed.
8. Stop after addressing/documenting THIS failure. Do not start the next task, reset the branch, force-push, alter approved docs or declare human approval. Return the task to the owner for review.
```

## 8. Reusable task completion and progress tracking checklist

**Progress record example (copy once per task after real execution; do not invent values):**

```text
Task: T___ — [PLAN exact title]
Status: Not started | In progress | Blocked | Done  (actual repo evidence only)
Dependencies verified: [IDs + SHA/test evidence, or NOT VERIFIED]
Repo branch / tested commit SHA: [actual SHA or not available]
Files changed / diff reviewed: [actual paths]
Tests added/updated: [actual test names]
Exact targeted command and result: [command | PASS/FAIL/NOT RUN + reason]
Exact broader pytest command and result: [command | PASS/FAIL/NOT RUN + reason]
Actual CI run link/status: [URL | NOT OBSERVED]
Independent statistical/method verification: [input + hand/library/invariant expected + actual; NOT RUN if absent]
Acceptance criteria evidence: [each criterion + satisfied/failed/unverified]
Privacy/provenance regression check: [pass/fail/not relevant]
Human checkpoint: [V#, or none]
Owner signoff: NOT REVIEWED | APPROVED | NEEDS REVISION | BLOCKED  (owner enters)
Known limitations / risks: [facts]
Commit created (if owner authorized): [SHA / NONE]
Next recommended task: [earliest dependency-ready unfinished ID; suggestion only]
```

**Before changing PLAN's working progress board:** Confirm all predecessor tasks and their acceptance evidence, task-specific targeted tests, relevant broader test suite, independent numerical/method check, and user approval for `Human review: Yes`. Only then record the status and a small verified Git commit when authorized. Never auto-mark user approval or treat initial `Not started` as proof of absent implementation. The project may maintain a lightweight `docs/progress.md` (routine bookkeeping, not a new product feature) if desired; keep raw patient data, identifiers, secrets and prompt logs with private content out of it. Do not edit the authoritative PLAN merely to force its checklist green.

**Milestone use:** G0 environment/contract; G1 source/demo plus validation (may close later even if synthetic G2 slices work); G2 metrics/ROC; G3 calibration; G4 subgroup/shift; G5 simulation; G6 integration/release. Checkpoint is submitted per owner; historical evidence review only. G5 before G4, T041 core utility between them. `T036` evidence is continuous, but review completion requires authentic records. All 41 tasks ultimately feed the final G0–G6 and course compliance review.

## 9. Final requirement and prompt coverage audit

**Coverage mapping:** `P-Txxx` is simply the primary prompt labeled **Prompt Txxx** in §4; there is exactly one for each PLAN T001–T041. The manual owner checkpoints are in §5. Every historical REQ alias below is reproduced in PLAN §6 (originally SPEC_AUDIT §5); utility is defined in SPEC §14; this table identifies which prompt(s) implement and verify it.

| Mandatory requirement | Primary prompt(s) responsible | Independent verification / human gate |
|---|---|---|
| REQ-01 | Prompt T009, Prompt T011, Prompt T032, Prompt T033 | T033/T034 four journeys; V9 |
| REQ-02 | Prompt T002, Prompt T006, Prompt T007, Prompt T012, Prompt T013, Prompt T034 | T006/007 negative input, T013 state; V1,V8 |
| REQ-03 | Prompt T007, Prompt T011, Prompt T034 | One-class, explicit positive class, partial/full-unlabeled; V1 |
| REQ-04 | Prompt T026, Prompt T027, Prompt T028, Prompt T029, Prompt T031 | Source/target, patient-disjoint, dev-only fit; V7 |
| REQ-05 | Prompt T030, Prompt T031, Prompt T032 | 50%, 3:1, subset/nonreplacement, overlap; V7 |
| REQ-06 | Prompt T026, Prompt T031, Prompt T035, Prompt T037 | Source/derived SHA, license, full regen; V7,V9 |
| REQ-07 | Prompt T008, Prompt T009, Prompt T010, Prompt T034 | Hand Brier/AUROC, sklearn, ROC one-class; V2 |
| REQ-08 | Prompt T014, Prompt T015, Prompt T016, Prompt T023, Prompt T034 | Reference-only edges and bin sums; V3,V6 |
| REQ-09 | Prompt T017, Prompt T018, Prompt T034 | Group conservation, thresholds, >20 levels; V4 |
| REQ-10 | Prompt T012, Prompt T019, Prompt T021, Prompt T034 | SciPy KS + missing denominators; V5 |
| REQ-11 | Prompt T012, Prompt T020, Prompt T021, Prompt T034 | Hand TVD, union Missing, symmetry; V5 |
| REQ-12 | Prompt T022, Prompt T023, Prompt T034 | Identity/endpoint/rank and fixed y/reference; V6 |
| REQ-13 | Prompt T024, Prompt T033, Prompt T034, Prompt T035 | Deterministic qualified descriptions only; V8,V9 |
| REQ-14 | Prompt T009, Prompt T011, Prompt T013, Prompt T032, Prompt T033, Prompt T034 | Invalidation on settings/content; V1,V8,V9 |
| REQ-15 | Prompt T025, Prompt T033, Prompt T034 | Safe aggregate CSV and injection tests; V8,V9 |
| REQ-16 | Prompt T002, Prompt T003, Prompt T005, Prompt T034, Prompt T035, Prompt T037 | Pinned Python 3.11, pytest, CI, clean run; V0,V9 |
| REQ-17 | Prompt T001, Prompt T002, Prompt T004 | GitHub + Google Doc + Canvas receipt Nov23; V0 |
| UTILITY-01 | Prompt T041, Prompt T034, Prompt T035, Prompt T039 | SPEC §14 U-N/U-C/U-S/U-F; V11, owner-only evidence |
| REQ-18 | Prompt T033, Prompt T035, Prompt T036, Prompt T037, Prompt T038, Prompt T039, Prompt T040 | LICENSE, agentic workflow, video, links/receipt; V9,V10 |

**SPEC §2 MVP 1–14:** (1) T002/T009/T011/T013/T033; (2) T009/T011/T032/T033; (3) T006/T007/T012/T013; (4) T008–T010; (5) T014–T016; (6) T017–T018; (7) T019–T021; (8) T022–T023; (9) T024; (10) T025/T033; (11) T026–T032; (12) T003/T005–T034/T037; (13) T035/T036/T039; (14) T002/T003/T037. Each named Txxx has a full primary prompt and test acceptance criteria.

**SPEC §13 COURSE-01–05:** COURSE-01 → T001,T004 (V0; historical T001,T002,T004); COURSE-02 → T036,T039 (V10); COURSE-03 → T035,T037,T040 (V9/V10); COURSE-04 → T035,T037,T038,T040 (V10); COURSE-05 → T036,T038,T039,T040 (V10). The checkpoint Google Doc/Canvas flow and final `LICENSE`, video, deployment-or-documented-exception and verified submission remain explicit. These are not self-approvable Claude Code actions.

**Decision register preservation:** D1–D10/D25–D28/D36–D37 in T026–T032; D11/D13–D16/D21 in T008/T014–T021; D18 T022–T023; D19–D24/D29–D35 T006–T013/T017–T025; D38–D41 T001–T004/T034–T040. D12 bootstrap and D17 calibration regression remain **deferred**, not silently implemented. The original D1–D41 meanings are preserved as written in SPEC §12.

### Mechanical and methodological completion checks

- [x] Exactly **41** primary task prompts labeled Prompt T001 through Prompt T041, each in its own fenced, copyable block, in approved order.
- [x] Separate SETUP-00 orientation prompt, **not** counted as an extra PLAN implementation task.
- [x] Dependency labels and task objectives are lifted from PLAN §4; independent UCI lane preserved; historical checkpoint requirements remain recorded; T004 is not resubmission.
- [x] Original implementation prompts retain their 11-section structure; T004 is a concise historical check and T041 is a focused evaluation work order. Each has explicit acceptance and stopping/report instructions.
- [x] Owner inspection checklist covers human-reviewed tasks, including T041/V11; green tests do not grant approval.
- [x] Every REQ-01–18 and COURSE-01–05 mapped to prompts and verification gates, including privacy, documents, UCI, agentic coding, demo and final Canvas.
- [x] At least one independently derived test oracle per numerical family; reference-only calibration, UCI leakage, invalid inputs and confidentiality remain gated.
- [x] No optional features or new statistical/architectural design decisions introduced; no application code produced by this prompt collection.
- [ ] **Execution evidence is not claimed:** Repo state, CI/tests, canonical source hash, demo regeneration, recording, deployment and Canvas receipt all require actual implementation/verification.

**Required final discipline:** Send only one prompt to Claude Code at a time, inspect its actual diff/tests and independent results, record owner approval where appropriate, then deliberately choose the next dependency-ready prompt. Begin with T001 when ready; no implementation begins automatically.
