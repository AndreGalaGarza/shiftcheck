# SHIFTCheck — Implementation Plan for Claude Code

**Stage:** Post-checkpoint execution revision v1.1 (no application code generated)  
**Prepared:** November 20, 2026; revised November 27, 2026, America/Detroit  
**Authoritative baseline:** `SPEC.md` v1.1, complete amended specification §§1–14, D1–D41, G0–G6, COURSE-01–05 and PC-01–06 in the decision record. SHA-256 `d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53`.  
**Other evidence:** `PROJECT_DESCRIPTION.md`, `INTERVIEW_DECISIONS.md`, `SPEC_AUDIT.md`, `STAGE2_HANDOFF.md`, course checkpoint and final guidelines, and the integrated **November 16** execution plan `Fall_2026_All_Final_Projects_Weeks_3-7_Plan(1).md`. No confirmed November 17-or-newer plan was found.  
**Implementation evidence:** No actual SHIFTCheck repository checkout, `.git` directory, repository URL, or demonstrated running application was available in the provided project files. **Checkpoint submitted and feedback received per owner; implementation status remains unverified pending T001**, not presumed absent or completed. T004 is a historical evidence check, not a resubmission. The statuses below are planning-board defaults; T001 must reconcile them against existing code before an agent edits anything.  
**Critical deadlines:** November 23, 2026, **11:59 PM America/Detroit** (checkpoint); December 17, 2026, **3:30 PM America/Detroit** (final).  
**Approved scope:** All 14 required SPEC §2 items, §13 course requirements and §14 solo utility evaluation. Deferred/optional features remain deferred.

## 1. Implementation strategy

**Default execution order (IDs are stable, not ordinal):** T001 → T002 → T003 → T004 (record only) → T026 → T005–T016 → T022–T023 → T027–T032 → T041 → T017–T021 → T024–T025 → T033–T040. Start source verification T026 as soon as T002 permits; T027–T031 may also move earlier when ready, or continue independently if source retrieval is blocked. Do not wait on UCI to implement fixture-based calibration/stress. T036 evidence collection begins at T001 and continues through release. One bounded coding task at a time with owner review, no new design interview.

Deliver the first useful core as quickly as possible: strict validation, explicit cohort mapping, core metrics/ROC, privacy/state, shared calibration, stress and bundled UCI. At T032 the owner should have the working two-use-case core (SPEC §14.1); T041 independently validates numerical results and user tasks and fixes material defects before supporting functions. Subgroup/shift methods, findings and safe exports are still required. The instructor's recommendation changes priority, not required final scope. No external participants or external usability review; owner performs all tests and retains minimal aggregate evidence.

**November 23 checkpoint:** owner reports submitted and feedback received. T001 reconciles actual repository; T004 records existing receipt/access status if available, without resubmitting, backdating or blocking substantive code for a missing historical receipt. Any unresolved course issue is tracked separately for final verification.

**Gate sequencing interpretation:** Formal G1 completion still needs both strict validation **and** all three UCI exports. However, G2/G3/G5 code and UI can progress from validated synthetic fixtures while the separate G1 UCI source branch continues; full G1 and all scientific checks must be accepted by G6; G1 demo evidence is required before T041 and G4 follows T041. This is concurrency, **not** relaxing the gate's content. Each vertical slice must include tests and human statistical verification before marking Done. The coding agent works one small task at a time, presents diffs and executed commands, and waits at the human-review tasks identified below. The owner decides whether to proceed when tests or source verification fail.

**Default execution contract for Claude Code:** Before a task, inspect the repo and this task's references/dependencies. Avoid replacing verified code; make the smallest diff with tests; run targeted `pytest`, then relevant full tests; report files changed, exact commands/results, numerical reference/invariants, limitations and remaining risks. Human review is required when marked Yes. A task may be Done only with independently checkable evidence; an agent's assertion alone is insufficient. Do not implement deferred features, run training in Streamlit, generate unsupported statistical claims, or write PHI/records to a repository, cache or log.

**Engineering conventions (assumptions, not historical interview decisions):** Use plain `dataclass`/`TypedDict`-style serializable result objects with `value`, `status`, `reason`, `n`, `warnings` and cohort/scenario metadata; no backend service or database. Default calibration selector 10 bins with 2–20 control. Assign calibration bins by searching **unique reference-derived interior cut points** with equality assigned to the right interval; displayed outer bounds cover [0,1], so a constant reference collapses to one effective bin and any valid evaluation probability is assigned. Prefer small deterministic UI plotting caps and label charts when downsampled (never sample statistical inputs). Prefer bounded stress sliders `a∈[-3,3]`, `b∈[0.2,3]` (positive) but keep pure function mathematical b>0 validity. Use a local session fingerprint of file **bytes** plus selected mappings/settings/scenario; no uploaded-data global cache. Exact pin choices, display precision and chart caps may be chosen at T002/T013 and documented. These conventions must be tested; they do not amend D1–D41.

## 2. Architecture and repository organization

Build from SPEC §7's suggested structure and keep existing good files discovered in T001. No rewrite just to match filenames. Recommended file responsibilities:

```text
shiftcheck/                 # repository root (not an installable package requirement)
  app.py                    # Streamlit modes, widgets, tabs, Run Evaluation, scoped state
  requirements.txt          # exact pins, Python 3.11
  .streamlit/config.toml    # upload cap / local app settings
  .gitignore
  LICENSE                   # original code license
  README.md
  SPEC.md                   # authoritative approved baseline copied into repository
  PLAN.md                   # this plan (if stored in repo)
  shiftcheck/
    __init__.py
    validation.py           # safe CSV, mapping, schema, feature/ID compatibility
    metrics.py              # counts, prevalence, mean risk, Brier, sklearn AUROC/ROC
    calibration.py          # reference quantile edges, calibration tables
    subgroup.py             # one categorical subgroup, repeat core metrics
    shift.py                # SciPy KS, custom TVD, missingness summaries
    simulation.py           # expit(a+b*logit(p)) with endpoint handling
    interpretation.py       # deterministic descriptive rules only
    exports.py              # safe aggregate CSV tables/provenance
    demo.py                 # load bundled demo only; no runtime training
  scripts/
    build_demo.py           # OFFLINE source check, selection, splits, fixed training, exports
  data/
    demo_reference.csv
    demo_comparison_original.csv
    demo_comparison_age_shift.csv
    demo_manifest.json
  tests/
    conftest.py
    fixtures/               # tiny synthetic cases (no UCI requirement in CI)
    test_validation.py
    test_metrics.py
    test_calibration.py
    test_subgroup.py
    test_shift.py
    test_simulation.py
    test_interpretation.py
    test_exports.py
    test_demo_pipeline.py
    test_app_smoke.py
    test_integration.py
  docs/
    methodology.md
    data_dictionary.md
    limitations.md
    reproduction.md
  .github/workflows/tests.yml
```

Pure functions in `metrics.py`, `calibration.py`, `subgroup.py`, `shift.py`, `simulation.py`, `interpretation.py`, and `exports.py` receive validated inputs and return typed objects/tables; **no Streamlit calls**. `validation.py` owns parsing, positive-class meaning, missingness semantics and compatible feature names. `app.py` only orchestrates, plots, displays reasons and handles session state. `scripts/build_demo.py` may use scikit-learn fitting **offline**; the shipped app **never trains**. `tests/` split hand-checkable numerical fixtures, invalid-input tests, UI smoke, and a tiny synthetic equivalent of demo pipeline tests. `docs/` carries methodology, attribution and reproduction. `LICENSE` and the optional development-log artifact are delivery/process items, not model functions. The source ZIP/CSV, actual patient IDs, and fitted training artifacts containing source IDs are never committed.

**Interface discipline:** Preserve the SPEC §7 concepts `validate_dataset`, `compute_performance_metrics`, `make_calibration_edges`, `compute_calibration_table`, `compute_subgroup_metrics`, `compute_numeric_shift`, `compute_categorical_shift`, `distort_probabilities`, `build_descriptive_findings` and `export_aggregate_tables`. Distinguish unavailable from failed computation and from 0; never serialize missing results as ordinary zeros. Cohort role, run ID, scenario name, event meaning and selected controls must travel through results to exports. Use a single calculation path for UI and downloads; no duplicated formula in Streamlit. App supports offline local launch from pinned dependencies.

## 3. Milestones and acceptance gates

The following **preserves** G0–G6 names/contents in SPEC §9; targets are flexible internal planning dates except the clearly marked course cutoffs. G1 may formally close later than initial G2/G3 prototype slices because synthetic fixtures allow safe parallel development.

| Milestone | Required demonstrable outputs | Automated and manual gate evidence | Dependencies | Target |
|---|---|---|---|---|
| **Checkpoint — course hard requirement** | Actual code in instructor-accessible GitHub, Google Doc header + 5–10 honest steps/status + feedback + video plan, submitted Canvas Website URL | Repo/Doc access verified, Canvas receipt if available; no resubmission or prototype requirement | T001,T004 historical record | Historical — submitted per owner; receipt unverified |
| **G0 — repository/contracts** | Python 3.11 pinned requirements, importable core and Streamlit stub, privacy warning, typed result schema, synthetic CI harness | Clean imports, pytest discovery, push/PR workflow present, manual contract/privacy review | T001–T003 | Foundation first |
| **G1 — demo preparation + validation** | Strict CSV/mapping/limits, verified UCI source, patient-unique model/data, 60/20/20, original/age-shift demo CSVs + manifest | Invalid-input unit tests; source checksum; disjointness/fit-only-on-development/full deterministic regeneration; owner source/rights review | T005–T007, T011–T013, T026–T032 | Early source + core validation |
| **G2 — core performance** | Counts, risk, prevalence, Brier/AUROC + ROC chart on actual validated inputs | Brier hand 0.225; AUROC hand 0.75/ties; sklearn checks, one-class N/A; owner visual review | T007–T010 | First fixture path |
| **G3 — calibration** | Reference-shared quantile edges/tables/reliability plots, effective bins, full [0,1] coverage | Count sum, tied/all-equal and endpoint tests, manual paired chart/table review | T014–T016; validated inputs | Flagship 1 |
| **G5 — simulation** | Positive-scale log-odds transformation and original/distorted comparisons on selected labeled cohort only | Identity, endpoints, monotone rank/invariance; labels/reference untouched; manual scientific caveat review | T015–T016,T022–T023 | Flagship 2 |
| **Working core / §14 utility** | Both flagship use cases on bundled UCI; independent solo task evaluation | T032 core walkthrough; T041 U-N/U-C/U-S/U-F, numerical checks, actual evidence, material defects resolved | T016,T023,T032,T041 | Before G4 |
| **G4 — subgroup + distribution** | One categorical subgroup with warnings and full table; labeled/unlabeled numeric KS and categorical TVD with plots and missingness | Hand KS/TVD, group-count invariants, unknown/21-category, no-p/unlabeled cases; manual inspection | T041,T012,T017–T021 | After T041 |
| **G6 — integration/release** | All modes/tabs, deterministic descriptions, safe aggregate CSV, docs/LICENSE, regression suite/CI, clean install/rebuild, agentic evidence, video, validated submission | Full fixture tests and manual walkthrough, clean clone, UCI hash replay, privacy/export audit, real video/repo/URL checks and Canvas receipt | All prior required tasks including T041; T024–T025,T033–T040 | Dec 16 readiness; Dec 17 3:30 PM ET HARD |

**Formal gate closing:** Do not declare G1 passed until the offline source and demo acceptance passes; do not declare G6 passed until every gate and final delivery check is satisfied. Short-lived synthetic vertical slices may be labeled *working preliminary paths*, not completed G1 or finished MVP.

## 4. Detailed implementation task list

**Task statuses:** All implementation tasks begin **Not started as a plan tracking entry, with repository implementation state unverified**. T004 is submitted per owner; evidence unverified. T001 is mandatory before changing these to In progress/Done/Blocked. Use only the statuses `Not started`, `In progress`, `Blocked`, `Done` after inspection, backed by observed evidence. **Effort** is relative Small/Medium/Large, not a promised elapsed duration; do not add estimates across other courses as uninterrupted work. **Human review** means do not mark Done or advance the affected verification gate without presenting inspectable evidence to the project owner.

### T001 — Inspect and reconcile existing repository

- **Milestone / target:** Reconcile / G0. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Establish the actual starting point before any agent writes or replaces files.
- **SPEC references:** SPEC §§7,9,13; REQ-16/17; D41. **Dependencies/prerequisites:** None.
- **Implementation scope:** Locate the user-designated repository (local and GitHub); inspect branch, git status/log/remotes, tracked files, Python setup, tests, data files, workflows, licenses, secrets, and documentation. Record owner-reported checkpoint submission and instructor feedback; inspect receipt/access if available without blocking current code. Inventory working/partial/missing features against T002–T041. Preserve working code; run existing tests rather than assume they pass; record exact commit ID. Ask for repo access only as an operational prerequisite if access cannot be obtained.
- **Expected files/outputs:** `README.md` status note or task checklist in PLAN; no destructive change; inventory with commit SHA and observed commands/results.
- **Required automated tests:** Run existing tests/imports if present; record pass/fail/not runnable; check git diff and tracked sensitive files.
- **Independent statistical/numerical validation:** Not a statistical calculation; compare existing outputs, if any, to SPEC before reuse.
- **Measurable acceptance:** Concrete repository inventory, evidence-backed task-status reconciliation, and no overwritten prior implementation.
- **Definition of done:** Owner sees inventory and authorizes reuse/next task; any unexpectedly completed task is marked Done only after its acceptance evidence exists.
- **Risks/blockers:** Repository URL or permissions may be unavailable; never infer absence from missing local checkout.

### T002 — Establish Python environment and typed analysis contracts

- **Milestone / target:** Foundation / G0. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Obtain a minimal, importable, reproducible architecture without building a new framework.
- **SPEC references:** SPEC §§2,4,7,9 G0; D21,D39,D41; REQ-16. **Dependencies/prerequisites:** T001.
- **Implementation scope:** Use Python 3.11 venv and exact-pinned `requirements.txt`; retain discovered code organization. Create essential `shiftcheck/` pure-function modules, `app.py`, Streamlit upload configuration, and typed serializable results (`value,status,reason,n,warnings`, cohort/scenario metadata). Define valid/unavailable/error status shape and separate parsing, calculation, UI, and export responsibilities. Add `.gitignore` for venv, caches, local raw UCI and secrets. Prominently put privacy/nonclinical warning in initial page.
- **Expected files/outputs:** `requirements.txt`, `.gitignore`, `.streamlit/config.toml`, `app.py`, `shiftcheck/__init__.py` and small module stubs/contracts; `README.md` startup commands.
- **Required automated tests:** Fresh `venv`, installation, import checks, `streamlit run app.py` smoke; contract-serialization tests for defined/unavailable outcomes.
- **Independent statistical/numerical validation:** Verify an undefined statistic cannot serialize as a numeric zero; no calculation yet.
- **Measurable acceptance:** Pinned environment imports; app boots; contract tested; privacy banner visible; current code on a branch with incremental commits.
- **Definition of done:** Document environment commands and diff; tests executed rather than asserted.
- **Risks/blockers:** Version incompatibility, dependency pin churn, existing-repo conflicts; avoid architecture migration.

### T003 — Start deterministic test harness and push/PR CI

- **Milestone / target:** Foundation / G0. **Effort:** Small. **Human review:** No. **Status:** Not started (repo progress unverified).
- **Objective:** Establish continuous, cheap feedback from the first implementation slice.
- **SPEC references:** SPEC §§7,8.1–8.2,9 G0; D38,D39; REQ-16. **Dependencies/prerequisites:** T002.
- **Implementation scope:** Configure `pytest` synthetic fixtures, no-network routine tests, GitHub Actions on push and PR using Python 3.11 and exact requirements, plus import/Streamlit startup smoke. Ensure CI never downloads UCI. Add commands and minimal expected result shape to README.
- **Expected files/outputs:** `tests/conftest.py`, first contract/smoke test, `.github/workflows/tests.yml`, README test instructions.
- **Required automated tests:** Execute `python -m pytest -q` locally and inspect an actual GitHub Actions job when GitHub access exists; deliberately verify action triggers.
- **Independent statistical/numerical validation:** Fixture output is deterministic; no statistical claims are needed for the smoke test.
- **Measurable acceptance:** Test discovery, no network-dependent UCI fixture, push/PR workflow configured, observed local/CI results recorded honestly.
- **Definition of done:** Commit concise test baseline; keep failing CI visible if unresolved.
- **Risks/blockers:** GitHub access, CI permissions, dependency resolution. CI passing is not prerequisite for checkpoint submission if not yet working.

### T004 — Reconcile submitted November 23 checkpoint (historical record only)

- **Milestone / target:** Historical checkpoint (Nov 23 hard cutoff; submitted per owner). **Effort:** Small. **Human review:** Yes. **Status:** Submitted per owner; receipt/access not independently verified.
- **Objective:** Record actual checkpoint evidence if available; do not repeat submission or delay substantive implementation.
- **SPEC references:** SPEC §13.1 COURSE-01; REQ-17; §14. **Dependencies/prerequisites:** T001.
- **Implementation scope:** Inspect existing repository access, Google Doc header/status/feedback/video plan, Commenter permissions and Canvas Website URL receipt/timestamp if available. Preserve historical requirements of §13.1; record gaps honestly, no re-push/resubmission/backdating or solicitation of feedback. Missing historical evidence is a course follow-up, not a code blocker.
- **Expected files/outputs:** Existing checkpoint receipt/access note if available and owner-reported instructor feedback; no new administrative deliverable.
- **Required automated tests:** None; review actual receipt and existing access settings where available.
- **Independent statistical/numerical validation:** Not applicable; checkpoint is administrative.
- **Measurable acceptance:** Submitted per owner is recorded distinctly from independently verified access/receipt; missing evidence identified.
- **Definition of done:** Owner reviews record; leave unverified evidence marked as such, move to next coding task regardless.
- **Risks/blockers:** Missing historic links/permissions; cannot infer on-time receipt.

### T026 — Verify UCI canonical source, rights, and variable timing

- **Milestone / target:** Early UCI source branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Gate offline demo generation on a real, reviewable data/source integrity decision.
- **SPEC references:** SPEC §§3.1,3.3,3.5,11; D1,D5–D7,D37; REQ-04/06. **Dependencies/prerequisites:** T002.
- **Implementation scope:** Inspect official UCI source/dictionary/terms; select exact canonical archive or CSV URL/filename; verify license and redistribution/attribution requirements; manually download and compute verified SHA-256, commit a fixed expected digest in source metadata (not merely print runtime digest); specify exact original codes, missing symbols, age intervals and evidence that each of nine predictors is observable by discharge. Do not commit raw source or identifiers. Document source version, uncertainty and allowed redistribution.
- **Expected files/outputs:** `docs/reproduction.md`, `docs/data_dictionary.md`, `scripts/build_demo.py` source metadata/config only, tests for checksum match/mismatch on tiny fixtures.
- **Required automated tests:** Known-hash accepts identical bytes, rejects altered bytes and refuses to update expected digest automatically; local-file fallback matches same hash.
- **Independent statistical/numerical validation:** Human reviews official source citation/field timing/license and checks independently recorded checksum; no guessed canonical checksum.
- **Measurable acceptance:** Canonical source identity/digest committed and defensible; redistribution cleared before data committed; no feature timing violation knowingly included.
- **Definition of done:** Explicit human signoff before T027–T031 release-sensitive work.
- **Risks/blockers:** Upstream change/offline failure, unclear feature timing or redistribution scope; if genuine incompatibility, flag proposed deviation for owner approval.

### T005 — Create independent tiny binary and two-cohort fixtures

- **Milestone / target:** Foundation / G1–G2. **Effort:** Small. **Human review:** No. **Status:** Not started (repo progress unverified).
- **Objective:** Provide small truth-known datasets that permit test-driven slices without waiting for UCI acquisition.
- **SPEC references:** SPEC §§4,5,7,8.1; D14,D21; REQ-02/03/07. **Dependencies/prerequisites:** T002.
- **Implementation scope:** Add synthetic 4–8-row labeled sets, one-class set, ties/endpoints, mixed/missing categorical and numeric features, fully unlabeled evaluation, and invalid variants. Identify expectations by hand in comments or test cases; label synthetic fixtures as synthetic. No sensitive records.
- **Expected files/outputs:** `tests/conftest.py`, `tests/fixtures/*.csv` (small), fixture expectation notes.
- **Required automated tests:** Fixture self-consistency assertions, deterministic reads, no ambiguous event coding.
- **Independent statistical/numerical validation:** Hand-compute Brier for y=[0,1,1,0], p=[.1,.8,.4,.7] -> 0.225; AUROC tie/one-class examples reserved for T008.
- **Measurable acceptance:** Fixtures cover three mode-shaped inputs, missing/invalid variants, no external download, fixed expected outputs.
- **Definition of done:** Tests exist and sample values are traceable by human inspection.
- **Risks/blockers:** Fixture errors can contaminate later reference checks; review expected numbers independently.

### T006 — Read CSV safely and enforce hard resource limits

- **Milestone / target:** Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Reject malformed/oversized input before heavy computation or partial analysis.
- **SPEC references:** SPEC §§4.3–4.4,8.1; D14,D34,D40; REQ-02. **Dependencies/prerequisites:** T005.
- **Implementation scope:** CSV-only uploaded files; enforce per-file byte limit <=25 MB prior to parse and per-dataset row limit <=100,000 prior to expensive functions. Reject malformed or unsupported encoding, duplicate headers (including pandas-mangled names), empty files, missing columns, and unusable types with short non-sensitive messages. No truncation, global cache, disk writes, or record logging.
- **Expected files/outputs:** `shiftcheck/validation.py`, `tests/test_validation.py`, `.streamlit/config.toml` upload-limit alignment.
- **Required automated tests:** Exact boundary and just-over limits (mock size if convenient); malformed/duplicate headers; wrong extension; oversized rows; valid CSV accepted.
- **Independent statistical/numerical validation:** No statistics until complete validation; rejects never lead to partial metric denominators.
- **Measurable acceptance:** Oversized/invalid files fail cleanly; valid fixture returns full expected row count; no record values echoed in errors.
- **Definition of done:** Run targeted tests and inspect error text in UI harness.
- **Risks/blockers:** Streamlit upload-size setting units, CSV parser header-mangling, denial-of-service on pathological CSV.

### T007 — Implement explicit label/probability mapping and cohort validity

- **Milestone / target:** Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Make event semantics and mathematically legal input states explicit.
- **SPEC references:** SPEC §§4.1–4.3,5.6; D14,D23,D29; REQ-02/03. **Dependencies/prerequisites:** T006.
- **Implementation scope:** Validate required probabilities as finite numeric values in [0,1] without silent omissions; map numeric 0/1 directly, otherwise require selected positive label. Require declared positive event even when only one class observed. Reject partial labels in labeled mode, permit explicitly fully unlabeled evaluation; missing prediction column only when no prediction analysis requested. Keep per-cohort independent mappings and require cross-cohort event-semantics declaration.
- **Expected files/outputs:** `shiftcheck/validation.py`, result-mapping contract, `tests/test_validation.py`.
- **Required automated tests:** NaN/Inf/strings/-eps/>1; two labels needing explicit positive; one-class mapped; blank partially labeled rejected; unlabeled without probability accepted for features-only shift.
- **Independent statistical/numerical validation:** Verify no guessed label sign, no observed row loss, one-class retained for Brier/prevalence; semantic equivalence is user-declared, not algorithm-inferred.
- **Measurable acceptance:** Each valid cohort has correct normalized labels/possibly absent predictions; invalid states explain why; row totals preserved.
- **Definition of done:** Human checks mapping examples, error behavior, and declarations.
- **Risks/blockers:** String/numeric collision, CSV empty strings, wrongly treating missing labels as negative, user semantic mismatch.

### T008 — Compute core labeled-cohort metrics with independent checks

- **Milestone / target:** Foundation / G1–G2. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Compute correct numeric aggregates and distinguish undefined AUROC from valid zero scores.
- **SPEC references:** SPEC §§5.1,5.6,8.1; D13,D21; REQ-07. **Dependencies/prerequisites:** T007.
- **Implementation scope:** Implement observation/event/nonevent counts, prevalence, mean predicted risk, NumPy Brier, sklearn AUROC, `roc_curve` data and structured reasons for unavailable AUROC/ROC (one class, unlabeled, no p). No Brier clipping; all valid eligible observations included.
- **Expected files/outputs:** `shiftcheck/metrics.py`, `tests/test_metrics.py`, typed result schema as needed.
- **Required automated tests:** Perfect Brier=0; confidently wrong Brier; one-class retains Brier/prevalence while AUROC N/A; ties; empty/unlabeled paths disabled.
- **Independent statistical/numerical validation:** Hand-check Brier 0.225 for sample in T005; hand-check AUROC 0.75 for y=[0,0,1,1], p=[.1,.4,.35,.8], ties give 0.5; compare to sklearn.
- **Measurable acceptance:** Values and class counts exactly match references; unavailable reason not numeric sentinel.
- **Definition of done:** Targeted pytest green and hand example documented; owner reviews calculations.
- **Risks/blockers:** Misinterpreted positive class, inverted ROC semantics, one-class exception, accidental rounding.

### T009 — Wire first standalone labeled Streamlit evaluation

- **Milestone / target:** Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Deliver the first usable upload → validation → metrics path.
- **SPEC references:** SPEC §§4.1,6.1,6.3,9 G2; D22,D34; REQ-01/07/14. **Dependencies/prerequisites:** T007,T008.
- **Implementation scope:** Add standalone labeled mode, CSV upload/mapping, privacy notice, Run Evaluation, counts/Brier/AUROC/mean risk/prevalence, and N/A reasons. Do not show results until run; errors near inputs. Support synthetic fixture immediately. No distribution-shift features in this slice.
- **Expected files/outputs:** `app.py` and minimal UI helper if truly needed; `tests/test_app_smoke.py`.
- **Required automated tests:** Smoke test valid file and invalid file; snapshot non-sensitive status messages; Run Evaluation controls computation.
- **Independent statistical/numerical validation:** Manually reconcile visible values against T008 raw function outputs and hand calculations.
- **Measurable acceptance:** App evaluates a fixture end to end with exact expected metrics; invalid upload has no misleading output.
- **Definition of done:** Launch locally and capture human-approved screenshot/values; tests green.
- **Risks/blockers:** Rerun state may show stale results until T013; mitigate by clearing metrics on file change immediately.

### T010 — Add correct ROC chart to the first end-to-end path

- **Milestone / target:** Foundation / G1–G2. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Make discrimination visual and ensure conditional availability.
- **SPEC references:** SPEC §§2,5.1,6.1,8.1; D21,D22; REQ-07. **Dependencies/prerequisites:** T008,T009.
- **Implementation scope:** Plot Plotly ROC using sklearn FPR/TPR/threshold-derived data, diagonal baseline, named axes and hover; show one-class/unlabeled N/A with reason; no fake flat ROC. Keep values in same cohort result structure.
- **Expected files/outputs:** `app.py`, `shiftcheck/metrics.py` if needed, `tests/test_metrics.py`, `tests/test_app_smoke.py`.
- **Required automated tests:** Verify expected ROC starts/ends for both-class sample, one-class suppression, and no mislabeled axes.
- **Independent statistical/numerical validation:** Compare AUC of plotted ROC steps using trusted sklearn/`numpy.trapezoid` tolerance; tied scores match sklearn semantics.
- **Measurable acceptance:** A valid labeled fixture displays numerical metrics plus ROC; no chart for undefined case; manual visual inspection recorded.
- **Definition of done:** Owner signs off first complete tiny end-to-end evaluation.
- **Risks/blockers:** Plotly trace ordering and threshold labeling can mislead if values sorted incorrectly.

### T011 — Add independently mapped two-cohort and fully unlabeled modes

- **Milestone / target:** Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Support the full reference-versus-evaluation input contract without implying performance where no labels exist.
- **SPEC references:** SPEC §§4.1–4.3,6.1; D14,D23,D29; REQ-01/03. **Dependencies/prerequisites:** T007,T009.
- **Implementation scope:** Add reference labeled and evaluation labeled or explicitly fully unlabeled; separate outcome/probability mappings per file; positive-event meaning declaration across cohorts; conditional metrics (reference always labeled, comparison only when labeled with p); allow feature-only unlabeled comparison lacking p. Distinguish mode/cohort in every result.
- **Expected files/outputs:** `app.py`, `shiftcheck/validation.py`, `tests/test_app_smoke.py`, `tests/test_validation.py`.
- **Required automated tests:** End-to-end labeled/labeled and labeled/unlabeled, including no-p comparison; partial labels rejected; wrong event mapping requires correction.
- **Independent statistical/numerical validation:** Confirm no AUROC/Brier/calibration computed from unlabeled outcomes; reference metrics still correct.
- **Measurable acceptance:** Two-cohort rows retained and correct mode-specific N/A shown; no label guessing.
- **Definition of done:** Human checks mode transitions, mapping, and unlabeled explanation.
- **Risks/blockers:** Implicit cross-cohort label equivalence or presenting missing probability as zero.

### T012 — Validate shift feature compatibility and ID overlap warnings

- **Milestone / target:** Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Prevent invalid feature comparison and harmful hidden deduplication.
- **SPEC references:** SPEC §§4.2–4.4,8.1; D23,D24; REQ-02/10/11. **Dependencies/prerequisites:** T011.
- **Implementation scope:** From each cohort identify eligible same-named, type-compatible numeric/categorical fields; exclude mapped IDs, target, prediction and aliases; require upstream rename for disparate headers. Optional per-file IDs: count duplicates/overlap of nonmissing IDs, warn that overlap only interpretable for a shared scheme, never join/delete rows or expose full ID values.
- **Expected files/outputs:** `shiftcheck/validation.py`, `tests/test_validation.py`, feature-selection UI.
- **Required automated tests:** Same/different names, numeric vs string conflict, ID exclusion, repeated/overlapping/missing IDs; metric n unchanged.
- **Independent statistical/numerical validation:** Independent counts show ID warnings never alter denominators; category 0/1 treated according to declared feature type, not silently recast.
- **Measurable acceptance:** Compatible selectable columns only; incompatible inputs explain remediation; no record identifiers in warning messages.
- **Definition of done:** Owner reviews selected features and overlap warning semantics.
- **Risks/blockers:** pandas inference differing across files; accidentally comparing target/prediction as generic features.

### T013 — Guarantee session scope, privacy defaults, and stale-result invalidation

- **Milestone / target:** Foundation / G1–G2. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Make every displayed result unambiguously tied to the current inputs and settings.
- **SPEC references:** SPEC §§4.4,6.1,6.3,8.1; D34,D35,D40; REQ-02/14. **Dependencies/prerequisites:** T009,T011.
- **Implementation scope:** Keep uploads/results in `st.session_state` only; do not cache uploaded data or derived results globally or persist records/log them. Create per-run state fingerprint from file contents + mapping + mode/scenario + selected features/group + bin count + stress controls. Clear or mark stale immediately after any relevant change; require new Run Evaluation before showing old values/downloads. Only demo artifacts may use Streamlit cache.
- **Expected files/outputs:** `app.py`, optional small `shiftcheck/demo.py` cache-only helper, `tests/test_app_smoke.py`.
- **Required automated tests:** Change each input dimension and assert stale data/exports vanish; two independent sessions do not share uploads; code check for cache/write/log misuse.
- **Independent statistical/numerical validation:** Verify no stale/calibration/shift statistic survives changed cohort; full-file digest guards same-name changed-content case.
- **Measurable acceptance:** Privacy warnings visible; no automatic persistence or cross-session leakage; run fingerprint matches displayed analysis.
- **Definition of done:** Human reviews session behavior and privacy statements; do not call session processing secure deletion.
- **Risks/blockers:** Streamlit rerun/widget state hazards, inadvertent use of cache_data and path/log exposure.

### T014 — Compute reference-consistent quantile calibration edges

- **Milestone / target:** Flagship calibration / G3. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Define deterministic partitions shared across reference and comparison.
- **SPEC references:** SPEC §§5.2,8.1; D11; REQ-08. **Dependencies/prerequisites:** T008.
- **Implementation scope:** Default requested 10 quantile bins and bounded selectable 2–20 as implementation convention. Derive unique interior quantile cuts solely from reference p. Use explicit left/right boundary convention covering all p in [0,1], including reference min/max, 0/1 and comparison outside reference observed range. Recommendation: `searchsorted(interior_cuts,p,side="right")` and display extended [0,1] outer bounds; a constant reference yields one effective bin.
- **Expected files/outputs:** `shiftcheck/calibration.py`, `tests/test_calibration.py`.
- **Required automated tests:** All-equal reference, ties at cuts, duplicated quantiles, endpoints and out-of-reference comparison p; bin IDs in permitted range.
- **Independent statistical/numerical validation:** Hand trace p=0,.2,.5,1 for reference interior cuts and assert monotone bin assignment; verify no reference/eval edge recomputation.
- **Measurable acceptance:** Edges identical for reference/eval, effective bin count <= requested, all eligible p assigned exactly once.
- **Definition of done:** Owner reviews boundary table and tie behavior.
- **Risks/blockers:** Empty-quantile array, floating comparison at cuts, double-counting outer endpoints.

### T015 — Compute calibration tables with count invariants

- **Milestone / target:** Flagship calibration / G3. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Produce auditable per-bin statistics without plotting invalid points.
- **SPEC references:** SPEC §§5.2,5.6,8.1; D11; REQ-08. **Dependencies/prerequisites:** T014,T008.
- **Implementation scope:** For each occupied bin compute interval bounds, n, events, mean predicted probability, event rate and cohort/scenario; track empty/effective bins separately. Accept two-cohort shared edge object, or standalone cohort reference edges; unavailable when labels or required p absent. Do not silently discard empty bins or data; include per-bin method metadata.
- **Expected files/outputs:** `shiftcheck/calibration.py`, `tests/test_calibration.py`.
- **Required automated tests:** Occupied/empty bins; all-equal case; one-class data; same edges with comparison outside reference extrema; counts sum to cohort n.
- **Independent statistical/numerical validation:** Hand-calculate 2–3-bin means/event rates; verify `sum(bin_n)==n` and overall weighted means equal input means.
- **Measurable acceptance:** Both cohorts reconcile to their n and use same edges; invalid rates never plotted as 0.
- **Definition of done:** Owner checks small explicit calibration table.
- **Risks/blockers:** NaN means from empty bins, inconsistent interval display, changed bin indexing across cohorts.

### T016 — Render calibration tables and paired reliability diagram

- **Milestone / target:** Flagship calibration / G3. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Make the shared-bin method visibly interpretable in the app.
- **SPEC references:** SPEC §§5.2,6.1,8.1; D11,D17,D22; REQ-08. **Dependencies/prerequisites:** T011,T013,T015.
- **Implementation scope:** Draw interactive mean risk (x) vs observed event frequency (y), identity diagonal, reference/evaluation legends, bin n hover and tabular intervals; expose requested/effective bins, empties, and overall mean p vs prevalence. Unlabeled comparison shows reference calibration and explicit unavailable evaluation reason. Include binning/sample-size caution.
- **Expected files/outputs:** `app.py`, `tests/test_app_smoke.py`; no extra regression-calibration feature.
- **Required automated tests:** Smoke labeled/labeled, labeled/unlabeled, constant-score, boundary cases; assert visible count and absence of empty-point markers.
- **Independent statistical/numerical validation:** Manual chart/table reconciliation with T015 and known hand example; inspect axis orientation.
- **Measurable acceptance:** An interactive coherent chart/table uses shared boundaries and explains limits; owner can reproduce chart points by hand.
- **Flagship acceptance:** Retain V3 checks for SPEC §14 U-C, without assuming any observed calibration direction.
- **Definition of done:** Manual screenshot and independent numerical spot check approved.
- **Risks/blockers:** Accidentally per-cohort binning or interpreting mean-risk gap as proof of full calibration.

### T022 — Implement stable monotone log-odds distortion

- **Milestone / target:** Flagship stress / G5. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Compute the approved artificial stress transform safely at probabilities 0 and 1.
- **SPEC references:** SPEC §§5.5,8.1; D18,D21; REQ-12. **Dependencies/prerequisites:** T008.
- **Implementation scope:** Pure `distort_probabilities(p, a, b)` with finite intercept, b>0; handle exact p=0 -> 0 and p=1 -> 1, interior `expit(a+b*(log(p)-log1p(-p)))` using SciPy special. Default a=0,b=1; no default clipping for Brier or AUROC. Choose documented finite slider bounds (engineering assumption: a in [-3,3], b in [0.2,3] with 0.1 increments; core function may accept any finite a,b>0).
- **Expected files/outputs:** `shiftcheck/simulation.py`, `tests/test_simulation.py`.
- **Required automated tests:** Identity with 0/1; monotonic distinct interior pairs; invalid b<=0, NaN/Inf parameters; no input array mutation.
- **Independent statistical/numerical validation:** Hand-check p=.5 -> expit(a) for any b; for a=0,b=2, p=.2 becomes 1/17; AUROC order invariant unless float ties collapse.
- **Measurable acceptance:** Finite in-[0,1] results; identity within tolerance; endpoints exact; rank generally preserved; undefined inputs rejected.
- **Definition of done:** Owner reviews formula and edge cases.
- **Risks/blockers:** Overflow/infinite logits, inadvertent input clipping, floating ties altering finite-precision AUROC.

### T023 — Show original vs distorted evaluation comparisons

- **Milestone / target:** Flagship stress / G5. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Demonstrate calibration changes while prediction ordering usually remains the same.
- **SPEC references:** SPEC §§5.5–5.6,6.1; D18,D33; REQ-12. **Dependencies/prerequisites:** T013,T015,T016,T022.
- **Implementation scope:** Add sliders, default identity, label **ARTIFICIAL PROBABILITY TRANSFORMATION**, recompute AUROC, Brier and calibration using the same approved calibration reference edges; never modify reference cohort or observed labels. Standalone uses its original baseline edges, not transformed quantiles. Disable for unlabeled selected comparison; flag representation-induced ties if AUROC differs numerically.
- **Expected files/outputs:** `app.py`, `tests/test_simulation.py`, `tests/test_app_smoke.py`.
- **Required automated tests:** Original vs identity same metrics; nontrivial transform on a chosen hand fixture changes mean risk and independently calculated Brier (no general worsening/change requirement); reference metrics/edges/y unchanged; unlabeled disabled.
- **Independent statistical/numerical validation:** Check a hand-computed two-point transform and `np.array_equal` of original y/reference arrays before/after run; compare AUC within tolerance.
- **Measurable acceptance:** Visible original/transformed table/plot and prominent artificial label; no real-drift claim.
- **Flagship acceptance:** Include identity and fixed `(-1,1)`, `(0,2)` in SPEC §14 U-S; retain unrounded values and tie checks.
- **Definition of done:** Owner approves distortion behavior and displayed caveat.
- **Risks/blockers:** Accidental mutation/recomputation of reference boundaries, ignoring exact endpoints.

### T027 — Normalize UCI data, labels, and one-encounter-per-patient selection

- **Milestone / target:** UCI demo branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Create a deterministic patient-unique modeling cohort without outcome-informed selection.
- **SPEC references:** SPEC §§3.1–3.3,8.1; D2,D3,D5,D8; REQ-04. **Dependencies/prerequisites:** T026.
- **Implementation scope:** Read exact validated source with explicit types and normalized `?`/missing markers; verify unique expected readmitted codes; construct y=1 only for `<30`, y=0 for `>30`/`NO`. Sort by stable source keys, seed 42, uniformly select exactly one encounter per patient independent of source row order and outcome; retain patient identifiers only transiently offline; output data-quality/row-count logs without private IDs.
- **Expected files/outputs:** `scripts/build_demo.py` or small internal helper, `tests/test_demo_pipeline.py`, quality notes in reproduction docs.
- **Required automated tests:** Tiny patients with repeated encounters, unexpected target code, shuffled source order invariant, per-patient selection distribution logic, patient uniqueness.
- **Independent statistical/numerical validation:** Verify seed repeat equivalence, sorted-row independence and no readmission outcome enters encounter choice; no ID predictor.
- **Measurable acceptance:** All selected rows have unique patients, correct target mapping and documented missingness.
- **Definition of done:** Owner reviews sample source-code mapping and selection invariants.
- **Risks/blockers:** Source-order sensitivity, `readmitted` special symbols misparsed as comparator signs, sampling bias.

### T028 — Make disjoint outcome-stratified 60/20/20 partitions

- **Milestone / target:** UCI demo branch / G1. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Reserve disjoint development/reference/original comparison rows with stable composition.
- **SPEC references:** SPEC §3.2,8.1; D4; REQ-04. **Dependencies/prerequisites:** T027.
- **Implementation scope:** Apply seeded, reproducible outcome-stratified 60%/20%/20% split to patient-unique records; document integer rounding and class counts. Assert mutually exclusive patients/encounters, expected aggregate n and both classes in each required cohort; fail informatively if infeasible. No temporal-validation claims.
- **Expected files/outputs:** `scripts/build_demo.py` partition logic, `tests/test_demo_pipeline.py`, manifest partition fields.
- **Required automated tests:** Deterministic split on shuffled input, disjoint sets, proportions within integer rounding, stratification checks, too-few-positives failure.
- **Independent statistical/numerical validation:** Verify unique patient partition membership and y distribution; ensure no preprocessing fit occurs yet.
- **Measurable acceptance:** No patient overlap and correct counts; explicit 60/20/20 reproducibility.
- **Definition of done:** Human checks patient-disjointness and stratification evidence.
- **Risks/blockers:** Incorrect two-stage split fraction, leakage through row-order indexing.

### T029 — Fit fixed development-only logistic pipeline and emit held-out predictions

- **Milestone / target:** UCI demo branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Generate reference/comparison probabilities without held-out fitting or model selection.
- **SPEC references:** SPEC §§3.2–3.3,8.1; D6–D10,D21; REQ-04. **Dependencies/prerequisites:** T028.
- **Implementation scope:** Use exactly age one-hot with Unknown/unseen handling and eight numeric predictors with development-fitted median imputation and standard scaling via ColumnTransformer/Pipeline; no race/gender, IDs, target or postdischarge predictors. Fit LogisticRegression L2 C=1 class_weight=None max_iter=1000 random_state=42 using compatible documented solver. Never tune/recalibrate on reference/comparison. Treat convergence warnings as failure to investigate, not silently suppress. Predict both held-out cohorts.
- **Expected files/outputs:** `scripts/build_demo.py`, `tests/test_demo_pipeline.py`, `data/demo_reference.csv`, `data/demo_comparison_original.csv` (after provenance clearance).
- **Required automated tests:** Mock split fit-instrumentation asserting fit only on development; exact feature allowlist/forbidden list, numerical finite p, unseen age, missing numeric, convergence check.
- **Independent statistical/numerical validation:** Check held-out preprocessing transformation equals frozen development parameters; reference/comparison never passed to fit/fit_transform.
- **Measurable acceptance:** Two valid patient-disjoint held-out exports with synthetic IDs, correct feature set and fixed model; no retraining at app launch.
- **Definition of done:** Owner reviews leakage audit and model configuration.
- **Risks/blockers:** Predictor availability/timing, sklearn solver/version behavior, unexpected nonconvergence.

### T030 — Generate artificial 50% age-enriched comparison subset

- **Milestone / target:** UCI demo branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Provide reproducible explicitly artificial selection shift without fabricating patients.
- **SPEC references:** SPEC §3.4,8.1; D25–D28; REQ-05. **Dependencies/prerequisites:** T029.
- **Implementation scope:** Starting only from original comparison, stable-order age-interval parsing; select `floor(n_original/2)` encounters without replacement with seed 42 (the deterministic integer rounding of the approved 50% for odd n), weight 3 if lower age interval >=60 else 1, unknown/unrecognized weight 1. Never condition on y. Preserve selected rows y, p, features; record actual age distribution, missing age, prevalence and explicit overlap with original cohort.
- **Expected files/outputs:** `scripts/build_demo.py`, `data/demo_comparison_age_shift.csv`, `tests/test_demo_pipeline.py`.
- **Required automated tests:** Tiny weighted no-replacement sampling logic, 50% count within integer rounding, subset proof by synthetic ID, unchanged p/y, seed equivalence, unknown age behavior.
- **Independent statistical/numerical validation:** Check selection probability logic and no outcome read; do not assert exact achieved 60+ fraction or independence.
- **Measurable acceptance:** Constructed cohort is a deterministic original-comparison subset; overlap and non-temporal nature documented.
- **Definition of done:** Human signs off constructed-shift provenance and actual group frequencies.
- **Risks/blockers:** Misreading age bins, accidentally sampling with replacement, false guarantee of enriched realization.

### T031 — Freeze reproducible demo artifacts and integrity manifest

- **Milestone / target:** UCI demo branch / G1. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Make the bundled demonstration verifiably reproducible with canonical source and pinned environment.
- **SPEC references:** SPEC §§3.5,8.1–8.2; D1,D36,D37; REQ-04/05/06. **Dependencies/prerequisites:** T026,T027,T028,T029,T030.
- **Implementation scope:** Generate only three analysis-ready CSVs, each containing synthetic deterministic row ID, y_true,y_prob,age,race,gender,eight numeric predictors; no raw/source IDs; preserve existing nine-predictor approved selection with age counted once. Write JSON manifest source URL/DOI, committed known SHA, source schema/license, code version, pinned package versions, seed, preprocessing/model, cohort counts/prevalence, synthetic overlap note and output SHA256s. Support automatic source download by default and `--source` offline fallback, both checksum-verified. Regenerate independently and compare canonical output bytes/hashes in pinned environment.
- **Expected files/outputs:** `data/demo_*.csv`, `data/demo_manifest.json`, `scripts/build_demo.py`, `docs/reproduction.md`, `tests/test_demo_pipeline.py`.
- **Required automated tests:** Tampered source hard fail; local fallback hash equality; expected output schemas/counts; repeat pipeline same pinned environment byte/hashes; ensure no raw UCI/IDs in git.
- **Independent statistical/numerical validation:** Re-run in fresh pinned environment, inspect hashes and leakage assertions; routine pytest uses tiny fixtures, not UCI download.
- **Measurable acceptance:** Three CSVs and manifest replay exactly; source rights recorded; app runtime offline.
- **Definition of done:** Human approves provenance, source redistributability and full regeneration evidence.
- **Risks/blockers:** Nonreproducible CSV serialization/float/version, large source retrieval, license uncertainty.

### T032 — Load and label bundled demo scenarios without runtime training

- **Milestone / target:** Working core / G1, G3, G5. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Expose the approved UCI example with truthful scenario semantics.
- **SPEC references:** SPEC §§3.4–3.5,4.1,6.1; D1,D28,D36; REQ-01/04/05/06. **Dependencies/prerequisites:** T013,T016,T023,T029,T030,T031.
- **Implementation scope:** Use local bundled reference and original comparison as default; switch comparison to age-shift subset; label constructed shift and explicit overlap. App loads bundled CSVs offline and does not import/execute training on rerun. Reuse generic validated input and result paths; show Performance, Calibration, Stress Testing as a working core; clearly mark incomplete supporting functionality until implemented; invalidate all affected tabs/downloads upon scenario switch.
- **Expected files/outputs:** `shiftcheck/demo.py`, `app.py`, `tests/test_app_smoke.py`.
- **Required automated tests:** No-network demo launch; default original, age scenario switch invalidates old, both pass validation; verify app never calls build_demo.py.
- **Independent statistical/numerical validation:** Manually spot check bundled cohort n, expected prevalence, selected scenario and reference unchanged.
- **Measurable acceptance:** Both flagship use cases work on bundled data locally/offline with validated core metrics, shared bins, stress controls and scenario invalidation; users cannot confuse selected subset with temporal drift.
- **Definition of done:** Human checks demo wording, scenario switch, and provenance.
- **Risks/blockers:** Runtime path assumptions, hidden training calls, stale UI or misreported overlap.

### T041 — Independently validate flagship core and analytical utility

- **Milestone / target:** Core utility validation / §14. **Effort:** Small. **Human review:** Yes (sole owner). **Status:** Not started (repo progress unverified).
- **Objective:** Verify whether the working core supports the two intended analytical tasks; correct material defects before supporting functionality.
- **SPEC references:** SPEC §§5.1–5.2,5.5,8,14.1–14.3; PC-01–06. **Dependencies/prerequisites:** T032,T016,T023.
- **Implementation scope:** Reuse V2/V3/V6/V7 tests and running bundled app. Owner executes SPEC §14 U-N/U-C/U-S/U-F; compare 10-bin reference/original/age-shift values to independent arithmetic/sklearn; verify scenario switch and reference invariants; use identity and fixed `(-1,1)`, `(0,2)` transformations and record rank/ties, actual calibration/Brier/AUROC and limitations. Check unlabeled stress disabled and stale outputs. Fix material defects with focused regression tests, rerun affected tasks. Do not implement supporting methods or a separate study framework.
- **Expected files/outputs:** One concise evidence table in existing README/docs/test notes, aggregate values, screenshots where useful, actual command/test outputs, settings, commit and data-manifest hash; no row exports or private records.
- **Required automated tests:** Run targeted metrics/calibration/simulation/demo/state tests and relevant current pytest suite; retain actual outcomes. Owner performs UI tasks independently, without participants.
- **Independent statistical/numerical validation:** Exact count/edge membership checks, numerical tolerance `1e-12` and tie-aware AUROC checks per SPEC §14.2. No directional Brier/calibration outcome required.
- **Measurable acceptance:** Working UCI core and all four §14 tasks documented with PASS/FAIL/LIMITED/NOT RUN and evidence; numerical correctness and both analytical tasks succeed, material defects corrected and retested; remaining limitations explicit. No claims of actual adoption, clinical validation or external usability.
- **Definition of done:** Owner independently verifies and signs off core utility evidence; T017/T019/T020 may proceed only after material defects resolved or an explicit instructor/owner-approved deviation. T034 repeats affected checks and T035/T039 reuse evidence.
- **Risks/blockers:** UCI/source verification, incorrect bins, misleading precision, unavailable core; fixture-only progress cannot satisfy the UCI evaluation. No other individuals recruited or consulted.

### T017 — Compute complete one-variable subgroup performance

- **Milestone / target:** Supporting features / G4 after T041. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Reuse trusted metrics for every categorical level, including missing.
- **SPEC references:** SPEC §§4.2–4.3,5.3,8.1; D13,D30–D32; REQ-09. **Dependencies/prerequisites:** T008,T011,T041.
- **Implementation scope:** Accept exactly one selected categorical feature excluding IDs/targets/prediction. Canonicalize actual missing values as explicit Unknown/Missing internal category while preventing collision with legitimate literal labels. For each cohort/group return n/events/nonevents/prevalence/mean p/Brier/AUROC when defined. Warn if n<30 OR events<5 OR nonevents<5; retain >20 categories and warn without collapsing.
- **Expected files/outputs:** `shiftcheck/subgroup.py`, `tests/test_subgroup.py`.
- **Required automated tests:** Group-count reconciliation including null/Unknown, one-class groups, exact threshold equality, >20 categories, two labeled cohorts.
- **Independent statistical/numerical validation:** Compare each subgroup result to compute_performance_metrics on its hand-selected rows; group n sums to original n.
- **Measurable acceptance:** Every eligible labeled row in exactly one group and valid metrics retained even with warning; AUROC N/A for one class.
- **Definition of done:** Owner reviews subgroup table and warning thresholds.
- **Risks/blockers:** Silent `dropna`, category/label collision, incorrectly suppressing valid Brier due to small groups.

### T018 — Connect selectable subgroup table/chart to UI

- **Milestone / target:** Supporting features / G4 after T041. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Let users compare any one declared categorical group without hiding rare levels.
- **SPEC references:** SPEC §§5.3,6.1; D31,D32; REQ-09. **Dependencies/prerequisites:** T013,T017.
- **Implementation scope:** Show complete sortable table and optional user-selected chart levels; explicit cohort labels and n/event prevalence; warn high-cardinality (>20) while preserving full table; disable outcome-dependent subgroup analysis on fully unlabeled cohort. Keep plotted filters separate from computed group set.
- **Expected files/outputs:** `app.py`, `tests/test_app_smoke.py`.
- **Required automated tests:** Missing group visible, 21 categories all in table, only chosen plot categories, one-class warnings rendered, unlabeled message.
- **Independent statistical/numerical validation:** Reconcile visible table group totals to T017; no chart filtering may change export or group counts.
- **Measurable acceptance:** One group variable at a time; complete table, selective chart, accurate N/A and warning labels.
- **Definition of done:** Manual visual inspection and subgroup spot checks.
- **Risks/blockers:** UI may accidentally collapse groups or treat numeric columns as categorical.

### T019 — Implement numeric and prediction KS shift with missingness

- **Milestone / target:** Supporting features / G4 after T041. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Calculate descriptive two-cohort numeric differences with transparent denominators.
- **SPEC references:** SPEC §§4.1–4.3,5.4,8.1; D15,D16,D23; REQ-10. **Dependencies/prerequisites:** T012,T041.
- **Implementation scope:** Use SciPy `ks_2samp(...).statistic` on finite, nonmissing numeric values; include original n, n missing/nonfinite, n valid, missing fraction, means/medians/selected quantiles, KS statistic and undefined reason if zero valid in either. Support explicit predicted-probability shift only when both p columns valid and present; do not compute p KS from generic feature list; no significance tests.
- **Expected files/outputs:** `shiftcheck/shift.py`, `tests/test_shift.py`.
- **Required automated tests:** Identical arrays KS 0; hand-known separated arrays KS 1; partial missing, all missing, nonfinite values, absent comparison p, incompatible feature types.
- **Independent statistical/numerical validation:** Compare to SciPy on explicit small samples; denominators sum to original n and KS sample sizes equal recorded finite counts.
- **Measurable acceptance:** Numeric/prediction KS and summary fields exact; no silent exclusions or p-values.
- **Definition of done:** Owner reviews hand KS and missingness example.
- **Risks/blockers:** Implicit coercion of string categories to numeric; using row count after dropna as original denominator.

### T020 — Implement categorical TVD on union support

- **Milestone / target:** Supporting features / G4 after T041. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Compare categorical compositions including missing values.
- **SPEC references:** SPEC §§4.3,5.4,8.1; D15,D16; REQ-11. **Dependencies/prerequisites:** T012,T041.
- **Implementation scope:** Compute TVD `0.5*sum(abs(p_ref-p_eval))` across union of all categories, treating true missing as an explicit separate level. Return per-cohort counts/proportions, denominators and missing rates; TVD unavailable where no comparable category data/compatible types. Never apply significance or pass/fail thresholds.
- **Expected files/outputs:** `shiftcheck/shift.py`, `tests/test_shift.py`.
- **Required automated tests:** Identical distributions TVD=0; disjoint levels TVD=1; hand example ref A:3 B:1 vs eval A:1 B:3 -> 0.5; missing in only one cohort.
- **Independent statistical/numerical validation:** Hand-check union support and normalization sums to one for nonempty cohorts; compare symmetry/invariance to row order.
- **Measurable acceptance:** Exact TVD in [0,1], no lost missing or unseen categories, full denominators.
- **Definition of done:** Owner checks table and hand example.
- **Risks/blockers:** Pandas dropna and string "Missing" collision, inconsistent type inference.

### T021 — Show complete distribution comparison with descriptive plots

- **Milestone / target:** Supporting features / G4 after T041. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Make same-named compatible feature shift interpretable in labeled and unlabeled modes.
- **SPEC references:** SPEC §§4.4,5.4,6.1; D16,D23; REQ-10/11. **Dependencies/prerequisites:** T013,T019,T020.
- **Implementation scope:** Add feature selector and ECDF/histograms for numeric variables/prediction scores; side-by-side categorical frequencies/proportions; show missingness fractions and valid denominators adjacent to every KS, TVD. Downsample or aggregate charts only, label display sampling; calculate stats from all eligible rows. Handle empty/unlabeled situations without invented inference.
- **Expected files/outputs:** `app.py`, `tests/test_app_smoke.py`.
- **Required automated tests:** Labeled/labeled, labeled/unlabeled no-p, numeric empty/nonfinite, categorical unmatched levels, >100k plot data bounded not statistics.
- **Independent statistical/numerical validation:** Manually reconcile plotted summary values to T019/T020 and raw n; no chart point sampled into metric calculation.
- **Measurable acceptance:** One correct full two-cohort KS and TVD demonstration; no p-values, alerts, causal or deployment claims.
- **Definition of done:** Owner reviews distributions/denominators and provenance.
- **Risks/blockers:** Large plot memory; plotting sampled data without disclosure; confusion between KS size and consequence.

### T024 — Generate rule-based findings and unavailable reasons

- **Milestone / target:** Supporting findings / G6. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Produce accurate plain-language descriptions without clinical verdicts.
- **SPEC references:** SPEC §§1,5.6,6.3; D33; REQ-13. **Dependencies/prerequisites:** T008,T015,T017,T019,T020,T023.
- **Implementation scope:** Write deterministic rules for event rate vs mean risk direction, between-cohort prevalence direction when labels exist, unavailable AUROC/ROC reason, observed KS/TVD descriptions, simulation caveat, small-subgroup caution, artificial overlap. No AI runtime text, arbitrary drift thresholds or safe/fail/grading labels.
- **Expected files/outputs:** `shiftcheck/interpretation.py`, `tests/test_interpretation.py`.
- **Required automated tests:** Every rule positive/negative/equal/tie/missing/unlabeled; forbidden-phrase regression checks.
- **Independent statistical/numerical validation:** Verify statements agree with input numbers; equal cases use documented numerical comparison tolerance rather than invented clinical cutpoint.
- **Measurable acceptance:** All findings trace to structured values/status and avoid unsupported implication.
- **Definition of done:** Human reads representative text for scientific appropriateness.
- **Risks/blockers:** Confusing descriptive shift with harm; accidental claim of fairness/clinical readiness.

### T025 — Export safe aggregate rectangular CSV tables

- **Milestone / target:** Supporting exports / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Make results auditable without automatic record-level disclosure.
- **SPEC references:** SPEC §§4.4,6.2,8.1; D19,D33,D34; REQ-15. **Dependencies/prerequisites:** T015,T017,T019,T020,T023,T024.
- **Implementation scope:** Export overall metrics, calibration bins, subgroup rows, shift summaries and settings/warnings/provenance as logical rectangular CSV bytes. Include mode, named cohort/scenario, run ID/time, sample sizes, mappings/positive event, bin requested/effective, methods, simulation flags, unavailable reasons. Exclude row-level y/p/features and raw IDs. Neutralize dangerous spreadsheet formula prefixes `=,+,-,@` (including leading whitespace/control chars) in ALL untrusted string cells, preserve readable display provenance.
- **Expected files/outputs:** `shiftcheck/exports.py`, `tests/test_exports.py`, download tab integration later.
- **Required automated tests:** Open CSV in Python parser; formula-label examples, nested/warning fields, absence of row IDs/raw records, cohort/scenario and N/A reasons.
- **Independent statistical/numerical validation:** Manual examine exported sample row and spreadsheet-style unsafe label; aggregate counts reconcile with analysis objects.
- **Measurable acceptance:** All required tables downloadable; safe CSV; complete provenance; no automatic observation export.
- **Definition of done:** Owner inspects exported files for privacy and CSV injection.
- **Risks/blockers:** Filename/content mismatch, metadata leakage, spreadsheet execution through whitespace-prefixed formulas.

### T033 — Integrate all six tabs and mode-dependent end-to-end journeys

- **Milestone / target:** Full integration / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Deliver the complete functional Track A workflow with mode-safe results and exports.
- **SPEC references:** SPEC §§2,6,8.3,9 G6; D22,D28,D35,D41; REQ-01/13/14/15. **Dependencies/prerequisites:** T010,T011,T013,T016,T018,T021,T023,T024,T025,T032.
- **Implementation scope:** Guided setup -> validation -> Run Evaluation -> Performance, Calibration, Subgroups, Distribution Shift, Stress Testing, Downloads. For each of bundled/standalone/two-cohort labeled/two-cohort unlabeled cases, show correct tabs/N/A; integrate deterministic findings, CSV downloads, warnings, and correct scenario metadata; maintain bounded chart display while metrics use all rows.
- **Expected files/outputs:** `app.py`, minimal shared presentation helpers if needed, `tests/test_app_smoke.py`.
- **Required automated tests:** Four user-journey smoke tests, invalid upload, changing settings/scenario or file, repeated Run, no stale downloads, clean no-data start.
- **Independent statistical/numerical validation:** Cross-check displayed values and exports with same structured calculation objects; no second independent UI formula.
- **Measurable acceptance:** All mandatory advertised UI features navigable, with no crashing/unqualified outputs; no optional feature added.
- **Definition of done:** Owner walks through each mode and verifies tab availability and warnings.
- **Risks/blockers:** UI integration regressions, time pressure before release; reduce polish first.

### T034 — Run cross-cutting numerical, negative-path and state regression audit

- **Milestone / target:** Regression / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Verify interactions and interpretation rather than infer validity from isolated passing tests.
- **SPEC references:** SPEC §§8.1–8.3,10–11,14; D13–D18,D33–D35,D38; REQ-02–16. **Dependencies/prerequisites:** T033,T041.
- **Implementation scope:** Recheck T041 §14 evidence on the final integrated version; rerun affected tasks after any change. Audit independent hand values for Brier/AUROC/calibration/TVD/KS/distortion; all one-class/unlabeled, endpoint/tie, missing, category/ID, privacy, formula-export, 25MB/100k, stale-state cases. Add integrated tests on small deterministic fixtures and manual demo checklist; inspect numeric tolerance and warning consistency. Confirm no analytical statistics computed from chart-sampled rows.
- **Expected files/outputs:** `tests/test_integration.py`, refined existing targeted tests, audited output notes in docs or README.
- **Required automated tests:** Full `pytest -q`, scenario tests, cross-session smoke where feasible; intentionally break fixtures to ensure tests detect errors.
- **Independent statistical/numerical validation:** Independent library/hand/invariant checks recorded with input and expected outputs; check warnings scientifically, not only string equality.
- **Measurable acceptance:** Test matrix satisfies all REQ-02–16 criteria, no critical numerical discrepancies, recorded manual signoff.
- **Definition of done:** Owner performs independent spot checks before stabilization.
- **Risks/blockers:** Test self-reference (same wrong implementation as expected), stale hidden state, overlooked edge cases.

### T035 — Complete method, data, privacy, and licensing documentation

- **Milestone / target:** Documentation / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Document statistical and scientific meaning in a fresh-clone usable repository.
- **SPEC references:** SPEC §§1–3,6.3,8.3,11,13.2,14 COURSE-03/04; REQ-06/13/16/18. **Dependencies/prerequisites:** T026,T031,T033.
- **Implementation scope:** Summarize actual T041 scenario-based utility results and limitations in existing README/docs; do not imply external usability or adoption.  README: audience, method definitions/references, workflows, supported labels, install/test/launch/rebuild commands, demo walkthrough, verification evidence, no PHI, deployment status/local fallback. Docs: methodology (Brier/AUROC/calibration/KS/TVD/transform), data dictionary, cohort and artificial overlap, limitations, source attribution/license and reproducer manifest. Add `LICENSE` for original code, third-party credits separately. Do not imply clinical validation, fairness certification or chronological shift.
- **Expected files/outputs:** `README.md`, `LICENSE`, `docs/methodology.md`, `docs/data_dictionary.md`, `docs/limitations.md`, `docs/reproduction.md`.
- **Required automated tests:** Check markdown links and run every documented command; grep forbidden claims/unsupported features; source license compliance checklist.
- **Independent statistical/numerical validation:** Verify equations match implemented functions and example numbers/denominators; reproduce claims against test results.
- **Measurable acceptance:** All required docs accurate, license present, use instructions and source provenance complete, no invented tests or credentials.
- **Definition of done:** Owner reads the methodology and README with fresh eyes.
- **Risks/blockers:** Documentation drift, missing source attribution or deployment exception, sensitive data committed in history.

### T036 — Preserve verifiable agentic-development and human-review evidence

- **Milestone / target:** Ongoing agentic evidence / G6. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Ensure instructor-required repo-aware agentic coding and meaningful verification can be shown truthfully.
- **SPEC references:** SPEC §§10,13.2 COURSE-02/05; REQ-18. **Dependencies/prerequisites:** T001,T002 (ongoing through implementation).
- **Implementation scope:** Develop with Claude Code or equivalent repo-aware agent reading/editing/running code; log concrete task, commit, command/test result, failure caught and correction as work progresses. Keep a minimal private or repository-safe evidence notebook, screenshots/terminal excerpts and authentic commit history; optional `AI_USAGE.md` only if useful. Separate agent output from human independent statistical validation. Prepare an actual example for the required video.
- **Expected files/outputs:** Real git commits, reviewed diffs, concise safe evidence notes (optional `AI_USAGE.md`); no mandatory extra artifact.
- **Required automated tests:** Check logged commands and commit hashes correspond to real runs; inspect no personal records/keys included.
- **Independent statistical/numerical validation:** Human can explain one failure, numerical check, and resulting correction without relying on agent assurance.
- **Measurable acceptance:** Credible evidence of agentic editing/testing and direct user review exists before recording.
- **Definition of done:** Owner verifies narrative is true and understands the implementation.
- **Risks/blockers:** Chat-only copy/paste would not satisfy course requirement; retrospective invented evidence unacceptable.

### T037 — Reproduce in clean Python 3.11 checkout and verify full UCI regeneration

- **Milestone / target:** Reproducibility / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Prove the submission artifact is reproducible outside the development session.
- **SPEC references:** SPEC §§3.5,8.2–8.3,13.2 COURSE-03/04; REQ-04/06/16/18. **Dependencies/prerequisites:** T003,T031,T034,T035.
- **Implementation scope:** From fresh clone/clean venv, install pinned requirements, run full pytest and Streamlit app locally without network to UCI, confirm demo works; inspect push/PR CI green. In a separate documented manual job, download known canonical UCI or use verified --source fallback and regenerate three files; verify SHA-256 manifest and row/partition assertions. Audit git for raw IDs, secrets, private data and unwanted generated caches.
- **Expected files/outputs:** Recorded clean-clone command/output and manifest comparison; updates to `docs/reproduction.md` and README if necessary.
- **Required automated tests:** Fresh install, test run, app smoke, separate full checksum/regen; CI no UCI download.
- **Independent statistical/numerical validation:** Inspect source/derived hashes, class counts/partition proof, tests and warnings; no claim of full regeneration until observed.
- **Measurable acceptance:** Fresh clone works as documented and UCI artifacts reproduce in pinned environment, CI green, privacy scan clear.
- **Definition of done:** Owner performs or watches independent clean-clone run.
- **Risks/blockers:** Dependency environment drift, upstream archive changes, time for full regeneration, platform-specific serialization.

### T038 — Validate optional public deployment or documented local fallback

- **Milestone / target:** Deployment or exception / G6. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Meet official Track A submission handling without expanding statistical product scope.
- **SPEC references:** SPEC §2,D20; §13.2 COURSE-04; REQ-18. **Dependencies/prerequisites:** T033,T035,T037.
- **Implementation scope:** Prefer short bounded attempt at Streamlit deployment only after required local app/tests/docs; verify public demo is public/synthetic and 25MB/100k rules persist. If deployment is blocked, document concrete reason and working fresh-clone local alternative prominently in README; determine correct Canvas third-link handling rather than making up URL. No promise of PHI safety.
- **Expected files/outputs:** Verified deployment URL OR explicit README exception, launch evidence, final URL-handling note.
- **Required automated tests:** Incognito/alternate-browser app run and one full demo scenario if deployed; fallback fresh-clone test documented.
- **Independent statistical/numerical validation:** Check output matches known demo summary and privacy notice even when hosted; no invented link.
- **Measurable acceptance:** Working URL or legitimate documented fallback consistent with instructor policy; unresolved Canvas link behavior escalated.
- **Definition of done:** Human verifies external access and fallback reason.
- **Risks/blockers:** Hosting/build quotas, missing dependency, linked-video issues; do not drop testing/docs for hosting polish.

### T039 — Record, caption, and independently verify 5–10 minute demonstration

- **Milestone / target:** Video / G6. **Effort:** Medium. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** Provide a truthful practical demonstration of completed app and development/verification workflow.
- **SPEC references:** SPEC §2,§13.2,§14 COURSE-02/05; REQ-18. **Dependencies/prerequisites:** T034,T035,T036,T037,T038.
- **Implementation scope:** Center screen demonstration on both §14 flagship cases, use T041 verified evidence and discuss utility boundaries, then briefly show remaining required functionality.  Rehearse working app screen (not slides-only), record 5–10 minutes: purpose/user, real labeled and reference/shift/constructed scenario, metrics/calibration/subgroup/KS-TVD/stress, limitations, actual agentic coding episode and at least one failure caught by independent test. Record 30-second audio test; captions reviewed. Upload public/unlisted YouTube or U-M-link-accessible MP4 and test rights.
- **Expected files/outputs:** Video URL, tested captions/audio, concise shot list internal only.
- **Required automated tests:** Play whole recording, time duration, audible narration, captions and sharing settings and signed-out/private-window access as appropriate; run app path seen in video.
- **Independent statistical/numerical validation:** Check every spoken statistic against actual app output and avoid clinical/temporal drift assertions.
- **Measurable acceptance:** Accessible video is 5–10 min, shows actual running software and agentic workflow plus verification limitation, not fictional features.
- **Definition of done:** Owner personally watches final cut and opens link incognito or U-M account.
- **Risks/blockers:** Recording failures, permission restrictions, app UI regression after recording.

### T040 — Freeze release and verify final Canvas submission

- **Milestone / target:** Final / Dec 17 3:30 PM ET HARD. **Effort:** Small. **Human review:** Yes. **Status:** Not started (repo progress unverified).
- **Objective:** End with actually submitted reproducible project, not merely a working local app.
- **SPEC references:** SPEC §§8.3,9 G6,13.2–13.3,14 COURSE-03–05; REQ-18. **Dependencies/prerequisites:** T034,T035,T037,T038,T039.
- **Implementation scope:** Verify tested commit SHA is pushed; CI green; all files, README/LICENSE/data and docs included; no credentials/PHI in repo/history. Check repo/video/deployment URLs (or documented deployment exception and instructor-compatible Canvas handling), public/private permissions, video length/access/captions, demo data provenance and final registration. Submit exactly course-required URLs through Canvas before Dec 17 3:30 PM ET, capture receipt; do not do enhancements after freeze.
- **Expected files/outputs:** Final repository commit and CI URL, accessible video, deployed URL or documented exception, Canvas receipt.
- **Required automated tests:** Fresh clone spot check, end-to-end demo and URL access in alternate session; compare submitted commit SHA to tested SHA.
- **Independent statistical/numerical validation:** No numerical or scientific claim in README/video contradicts verified app; all scenario/export labels consistent.
- **Measurable acceptance:** G0–G6 and §14 evidence accepted; links and Canvas receipt verified; no unverified test/deployment claims.
- **Definition of done:** Mandatory human final signoff and Canvas submission.
- **Risks/blockers:** Missed cutoff, link permissions, last-minute edits after verification; target Dec 16 completion.

## 5. Dependency map

Default order: **T001 → T002 → T003 → T004 (record only) → T026 → T005–T016 → T022–T023 → T027–T032 → T041 → T017–T021 → T024–T025 → T033–T040**. All dependencies in §4 remain authoritative. T004 is record-only and does not block code. T026–T031 can run early after T002, respecting source gates; if blocked, continue validated fixture work but never claim UCI/utility completion.

```text
T001 -> T002 -> T003 (CI); T004 historical evidence check after T001
T002 -> T005 -> T006 -> T007 -> T008 -> T009 -> T010
                        T007,T009 -> T011 -> T012
                                    T009,T011 -> T013
T008 -> T014 -> T015 -> T016 (plus T011,T013)
T008 -> T022 -> T023 (plus T013,T015,T016)
T002 -> T026 -> T027 -> T028 -> T029 -> T030 -> T031
T013,T016,T023,T029,T030,T031 -> T032 working core -> T041 utility
T041,T008,T011 -> T017 -> T018 (plus T013)
T041,T012 -> T019/T020 -> T021 (plus T013)
T008,T015,T017,T019,T020,T023 -> T024 -> T025 (plus stat tables)
T010,T011,T013,T016,T018,T021,T023,T024,T025,T032 -> T033
T033,T041 -> T034; T026,T031,T033 -> T035
T001,T002 -> T036 ongoing evidence, finalize before T039
T003,T031,T034,T035 -> T037 -> T038 (plus T033,T035)
T034,T035,T036,T037,T038 -> T039 -> T040 (plus T034,T035,T037,T038)
```

Critical source risk is T026–T032; scientific risk is shared-bin/rank correctness at T016/T023/T041. Prioritize focused defects, not optional polishing. T036 captures actual agent use from the first task. All original G0–G6 gates remain required; full release also requires SPEC §14 evidence. A failing dependency is not satisfied by a stub or a favorable agent summary.

## 6. Requirement-to-task traceability matrix

**Source of IDs:** `SPEC_AUDIT.md` §5's compact REQ-01–REQ-18 are traceability aliases only; the binding text remains SPEC §§1–14 and D1–D41; aliases are reproduced here and the historical audit is optional. COURSE-01–05 are from SPEC §13.3. Every row below names **implementation** tasks and at least one independently observable **acceptance**. Cross-cutting privacy, interpretation and course obligations are not treated as optional.

| Requirement | Source | Implementing task(s) | Test/acceptance evidence (minimum) |
|---|---|---|---|
| REQ-01 Three workflows and non-goals | §§1–2,4.1,6.1; D14,D22 | T009,T011,T032,T033 | Standalone, two-cohort labeled/unlabeled and bundled original/shift work; unavailable tabs explain why; no real-time inference |
| REQ-02 Validation and privacy | §4; D14,D34,D40 | T002,T006,T007,T012,T013,T034 | Invalid/out-of-range probabilities rejected, 25MB/100k limits, no silent rows lost, session-only handling and no sensitive logs |
| REQ-03 Positive-class and label semantics | §§4.1–4.3; D23,D29 | T007,T011,T034 | Explicit non-0/1 positive class and event declaration, valid one-class, partial labels rejected, full unlabeled allowed |
| REQ-04 UCI preparation/leakage | §§3.1–3.3; D1–D10 | T026,T027,T028,T029,T031 | Discharge-feature review, one encounter/patient, 60/20/20 disjoint, dev-only fit, fixed logistic, output schema |
| REQ-05 Artificial age-selection cohort | §3.4; D25–D28 | T030,T031,T032 | 50% without replacement (integer-rounded for odd n), 3:1 older-weight logic, unchanged original p/y, explicit overlap/artifice |
| REQ-06 Source integrity/reproducibility | §3.5; D36,D37 | T026,T031,T035,T037 | Known source SHA verified **before** processing; auto/manual retrieval, manifest and matching output hashes, attribution |
| REQ-07 Counts, Brier/AUROC, ROC | §5.1; D13,D21 | T008,T009,T010,T034 | Brier hand 0.225; AUROC hand 0.75 and sklearn; ties/one-class N/A; ROC diagram proper |
| REQ-08 Calibration and reliability diagrams | §5.2; D11,D17 | T014,T015,T016,T023,T034 | Shared reference quantiles, ties/0/1 coverage, count sums, effective/empty bins and coherent interactive plots |
| REQ-09 Subgroups | §5.3; D13,D30–D32 | T017,T018,T034 | Missing retained, n sum, n<30/event<5/nonevent<5 warnings, >20 categories not dropped, N/A AUROC |
| REQ-10 Numeric/prediction shift and missingness | §5.4; D15,D16 | T012,T019,T021,T034 | KS SciPy/hand comparison; explicit complete denominators, unavailable all-missing/no-p, no p-values |
| REQ-11 Categorical shift | §5.4; D15,D16 | T012,T020,T021,T034 | TVD hand 0.5/disjoint 1/identical 0 and union Missing; compatible same-named features |
| REQ-12 Positive-scale log-odds stress | §5.5; D18 | T022,T023,T034 | Identity/endpoints/rank, fixed y/reference, recomputed Brier/calibration, artificial labeling |
| REQ-13 Deterministic descriptions/limitations | §§1,5.6,6.3,11; D33 | T024,T033,T035,T034 | Every narrative from structured result; no grade/clinical/fairness/causal/real drift claim |
| REQ-14 State and app UX | §§4.4,6.1; D22,D28,D35 | T009,T011,T013,T032,T033,T034 | Mode, mapping, file contents, bins, group, scenario, stress changes invalidate old results/exports |
| REQ-15 Safe aggregate-only CSV | §§4.4,6.2; D19,D34 | T025,T033,T034 | Overall/calibration/group/shift/settings CSVs, unavailable reasons, scenario IDs; formula safety; no record rows/IDs |
| REQ-16 Tests/CI/clean run | §§2,7–10; D38,D39,D41 | T002,T003,T005,T034,T035,T037 | Python 3.11 venv, pinned deps, CI push/PR with synthetic fixtures, full independent tests, clean clone/run |
| REQ-17 Checkpoint | §13.1; COURSE-01 | T001,T004 (historically T001,T002,T004) | Accessible GitHub current code; 5–10 steps/status/feedback/video plan Google Doc; Canvas Website URL receipt by Nov 23 11:59 PM |
| UTILITY-01 Independent scenario-based utility | §14; PC-04 | T016,T023,T032,T041,T034,T035,T039 | U-N/U-C/U-S/U-F actual aggregate evidence, independent reference checks, owner task outcomes, limitations and reruns; no external participants |
| REQ-18 Final submission | §13.2–13.3; COURSE-02–05 | T033,T035,T036,T037,T038,T039,T040 | LICENSE/history, agentic coding use, working app or explained deployment fallback, real demo video and all Canvas URLs by Dec 17 3:30 PM |

### Complete approved §2 MVP cross-check

SPEC §2's required items **1–14** map as follows. This second mapping ensures an acceptable deliverable does not disappear inside general REQ aliases:

| SPEC §2 item | Task IDs | Final observable outcome |
|---|---|---|
| 1. Guided single-page Streamlit | T002,T009,T011,T013,T033 | Setup, Run Evaluation, six results tabs |
| 2. Three modes | T009,T011,T032,T033 | Demo + standalone + two-upload including unlabeled |
| 3. Strict validation/limits | T006,T007,T012,T013 | Error messages and complete-row invariants; 25MB/100k |
| 4. Core metrics and ROC | T008–T010 | Correct tables and definedness-controlled ROC |
| 5. Shared quantile calibration | T014–T016 | One reference-derived edge object, two-cohort table/plot |
| 6. Categorical subgroup | T017–T018 | All groups, counts, thresholds, warnings |
| 7. Numeric/categorical shift | T019–T021 | KS/TVD, missingness, comparative plots |
| 8. Artificial log-odds stress | T022–T023 | Monotone transform, metrics/calibration comparison |
| 9. Deterministic interpretation | T024 | Rule-driven qualified narratives |
| 10. Aggregate CSV | T025,T033 | Provenance-rich safe exports, no record-level output |
| 11. Reproducible UCI demo | T026–T032 | Verified source, fixed model, three CSVs, hashes |
| 12. Independent tests and CI | T003, targeted tests T005–T034, T037 | Passing unit/integration, push/PR CI, manual regen |
| 13. Docs and video | T035,T036,T039 | README/methods/provenance/dictionary/limitations and agentic demo video |
| 14. Python 3.11 clean reproducibility | T002,T003,T037 | Pinned install/test/launch/regenerate in new environment |

### §13 course requirements and decision-register coverage

| Course item | Tasks | Specific verification |
|---|---|---|
| COURSE-01 | T001,T004 (historical T001,T002,T004) | GitHub access, Doc Commenter rights, correct Canvas Website URL and receipt |
| COURSE-02 | T036,T039 | Repo-aware agent used; real task/diff/run/failure evidence, video explanation |
| COURSE-03 | T002,T035,T037,T040 | README, LICENSE, real commits, source credits, no secrets/IDs, fresh clone |
| COURSE-04 | T035,T037,T038,T040 | Public app URL demonstrated or concrete README fallback and Canvas handling |
| COURSE-05 | T036,T038,T039,T040 | 5–10 minute audible/captioned video, live app, agentic lesson, accessible URL and final Canvas receipt |

**Decisions D1–D41 all retained**: D1–D10 map primarily to T026–T031; D11–D17 to T014–T021/T034 (with D12/D17 remaining deferred); D18 to T022–T023; D19–D24 to T007–T013/T025; D25–D28 to T030–T032; D29–D32 to T007/T017–T018; D33 to T024; D34–D35 to T006/T013/T025; D36–D37 to T026–T032; D38–D41 to T001–T004/T034–T040. This is **implementation coverage**, not a reinterpretation of those decisions. Deferred decisions D12/D17 require documentation and respect of non-goals, **not** implementation of bootstrap/calibration regression.

## 7. Human verification checkpoints and approvals

The following are **mandatory direct owner inspections** before the respective gate is marked accepted. Human review can be one concise artifact and a reproduced calculation, not a new discovery interview. Coding may continue in independent lanes while a review is pending, but dependent **release** gates must not silently pass.

| Review / tasks | What to inspect directly | Evidence sufficient for owner acceptance |
|---|---|---|
| **V0 repo and checkpoint** T001,T002,T004 | Existing git state, selected commit, real pushed code; existing checkpoint Doc status/feedback/video plan and Canvas receipt if available | Existing evidence where available; submitted per owner, missing historical receipt/access recorded unverified; no resubmission or code blocker |
| **V1 validation/mapping** T006,T007,T011,T012,T013 | Upload valid/invalid files, 0/1 and non-0/1 classes, mapping per cohort, fully unlabeled vs partial; duplicated IDs, 25MB/100k; session switch | Concrete negative-input test output; n preservation; warning does not reveal ID; no stale results after file/content/mapping changes |
| **V2 Brier/AUROC** T008–T010 | Hand 0.225 Brier, 0.75 AUROC sample, ties, one-class, predicted-positive semantics, ROC axes and diagonal | Hand calculation agrees with code and sklearn; one-class N/A while Brier remains valid; screenshot of correct ROC |
| **V3 calibration** T014–T016 | Reference-only unique quantile cuts; tied/all-equal reference, 0/1 and new outside-range evaluation; effective bins, interval closure, plot points | Printed edge vector, per-row bin IDs, bins totaling n, same edges for both cohorts, plot/table manual reconciliation |
| **V4 subgroup** T017–T018 | All missing/unknown and valid categories, one-class groups, n<30/event<5/nonevent<5, 21-category case | Group-n sum equals cohort n, correct warning flags, all 21 rows remain sortable, no hidden merging |
| **V5 KS/TVD** T019–T021 | Finite-only numeric series with missing denominators, hand KS examples, union-category TVD and absent prediction score in unlabeled mode | KS matches SciPy; TVD 0.5 hand example; all missingness visible; no p-values or false significance statement |
| **V6 log-odds stress** T022–T023 | Exact p=0,1; p=.5 transformed, b>0, identity, AUROC tolerance, original y/reference fixed; artificial shift labeling | Formula/invariants and table/plot reviewed; comparison does not mutate reference; unlabeled disables sim |
| **V7 UCI provenance/data leakage** T026–T031 | Original UCI file checksum and license; discharge variable timing; patient sampling before splits; 60/20/20 stratification; feature allowlist; all learned preprocessing fit only on development; 3:1 age weights and 50% subset; hash manifest | Source link + fixed checksum, raw code mapping review, partition and fit assertions, consistent output hashes after pinned rerun, documented original/artificial overlap |
| **V8 exports/privacy** T024,T025,T013,T033 | Aggregate CSVs and formula-like subgroup labels, missing statuses, selected scenario; session isolation and privacy language | Open exported CSVs, inspect dangerous prefixes and no row-level y/p/ID; toggling controls invalidates download |
| **V11 core utility** T041 | SPEC §14 U-N/U-C/U-S/U-F on bundled data; fixed settings, independent checks | Sole owner records task outcomes, aggregate evidence and limitations; fix and rerun material defects before G4 |
| **V9 whole-app scientific review** T033–T035,T037 | All modes, plots, tables, warnings; method docs/no clinical claims; tests and full demo reproduction | Four walkthroughs; actual executed pytest/CI; fresh clone and offline demo; signed checklist of no critical mismatch |
| **V10 release** T036,T038–T040 | Genuine agentic workflow episode, video actual app and limits, repository/LICENSE/credits, hosting or fallback, all URL permissions and Canvas | Owner watches video, opens each link in a private/signed-out browser session as appropriate, checks sharing permissions personally, confirms submission receipt and tested commit SHA |

**Approval rule:** At each review the agent must show **(a)** input and expected result, **(b)** actual output (no screenshots alone for numerical values), **(c)** independent check or invariant, **(d)** relevant failed/edge tests, **(e)** exact commands and commit, **(f)** any unresolved limitation. If a critical mismatch remains, mark task Blocked; do not mask it by rounding, dropping rows, changing the model or revising the methodological decision without authorization.

## 8. Testing and CI strategy

**Test pyramid, colocated with implementation:**

- **Tiny independent fixtures** (T005 onward): manually specified y,p and expected numerical values; malformed/limit/one-class/unlabeled/NaN/missing/category/tie cases. Expected values must not be generated by the function being tested.
- **Unit tests** immediately in each task: NumPy vs hand/scikit-learn for Brier/AUROC; hand/SciPy KS; hand TVD; calibration count/bin-edge invariants; subgroup count conservation; endpoint-safe stress and rank/identity; CSV-escape and negative-input checks. Use tolerances where floating-point differences are expected, exact equality for counts/identity endpoints/partitions when relevant.
- **Metamorphic/invariant tests:** input row permutation does not change aggregate statistics; swapping KS cohorts preserves KS, TVD symmetric; duplicate reference/eval numeric distributions yield KS=0; identical categorical distributions TVD=0; every valid predicted probability assigned to one bin, `sum(bin_n)=n`; subgroup `sum(n_g)=n`; valid `b>0` is monotone for distinct interior values except representation collisions; all normalized proportions are in [0,1]. Ensure test fixtures' own expectations are independently checked.
- **App integration tests:** Streamlit mode/config choices, valid/invalid uploads, stale-run invalidation on byte changes and all analysis settings, no record cache/disk writes, complete disabled-state messages; use Streamlit's testing harness where reliable and supplement with manual smoke tests. Avoid tests that falsely pass because no real UI was rendered.
- **Routine CI:** Python 3.11; pinned dependency install, `python -m pytest -q`, import or Streamlit smoke, on push and pull request. CI **does not** fetch the full UCI dataset, perform a costly model fit, depend on a private account, or require an API key. Limit fixture size and memory. Keep visible failure logs rather than treating green UI as proof of numerical validity.
- **Separate release/manual regeneration:** With source licensing cleared and a known committed source SHA, retrieve the canonical UCI artifact (or checksum-equivalent `--source`), run the complete deterministic seed-42 pipeline in pinned environment, inspect patient/split/feature/leakage assertions, compare generated CSV hashes to committed manifest. Record exact commands and versions. This can be a manual release gate and is **not** a network/CPU dependency of normal CI.
- **Regression and fresh-clone:** T034 plus T037 rerun **all** relevant checks after final integration; T040 verifies the submitted SHA is the SHA tested. A green test suite does not independently validate scientific meaning, cohort provenance, or video claims.

**Minimum numerical oracle registry (keep in tests/docs):**

| Method | Independent expectation / invariant |
|---|---|
| Brier | y=[0,1,1,0], p=[0.1,0.8,0.4,0.7] => `(0.01+0.04+0.36+0.49)/4 = 0.225`; verify sklearn. Perfect predictions -> 0. |
| AUROC | y=[0,0,1,1], p=[0.1,0.4,0.35,0.8] => 0.75 by positive-negative pair counting; exact ties -> 0.5; one-class -> N/A. |
| Calibration | Reference-only cut points, same assignment boundaries in eval, endpoints [0,1], constant reference => one effective bin; occupied bin count sum equals eligible n. |
| Subgroups | Partition conservation including Missing; Brier computed for one-class subgroup even though AUROC N/A; n/event warnings. |
| Numeric KS | Identical arrays -> 0; completely separated numeric arrays -> 1; compare SciPy `.statistic`, not p-value. |
| Categorical TVD | Ref (A:3,B:1) versus eval (A:1,B:3) -> 0.5; identical -> 0; disjoint -> 1; union includes Missing. |
| Distortion | p=.5 -> `expit(a)`; a=0,b=2,p=.2 -> `1/17`; (0,1) identity including p=0/1; strict interior ranks preserved up to finite precision. |
| UCI splits | Exactly one encounter per patient before seed-42 60/20/20 stratification; disjoint patients and no fit on held-out; repeat source hash and derived hashes. |
| Privacy/exports | Every exported table aggregate only, dangerous cell strings formula-neutralized, no record ID/prediction rows; stale state and wrong-mode actions prevented. |

**Test gate rule:** Each task executes its own targeted tests **before** merging; after a coherent slice or gate run the entire synthetic suite. Record red tests and corrections in genuine agentic-development evidence. CI will not automatically catch every UI/hosting/privacy issue: owner must conduct the manual checkpoints above.

## 9. Schedule and checkpoints

**Calendar basis:** November 27, 2026; about three weeks remain and four other projects, exams, assignments and an interview compete for time. No daily schedule or assumption of uninterrupted work. Internal targets are flexible, not promises.

| Window | Priority and decision |
|---|---|
| Now through early December | T001 reconciliation, minimal foundation, early T026 source verification, validated fixtures, calibration then stress. Advance UCI preparation when unblocked. Protect November 30/early December competing deliverables. |
| Aim by Dec 6 (flexible core target) | T032 working UCI core and T041 solo evaluation. Fix material defects before subgroup/shift; if delayed, freeze all optional work and assess feasibility immediately. |
| Following core through Dec 12 | T017–T021/T024–T025, T033 full integration, T034/T035 quality/docs; protect Dec 8–9 exams and Dec 11 other-project submissions. T036 continuous. Start reproduction/docs when dependencies permit. |
| Dec 12–16 | Protect clean reproduction, final testing, README/LICENSE, bounded deployment or documented exception, evidence and real 5–10-minute video, accessible links. Other project Dec 15 deadline remains protected. Target Dec 16 release-ready/early submission. |
| Dec 17, 3:30 PM ET | Hard final Canvas cutoff; verify receipt, no new optional features. |

If mandatory scope is at risk, seek explicit instructor/owner approval for any omission early rather than silently reclassifying work as optional. Preserve core validity and course compliance; report actual partial status if necessary. The November 23 checkpoint is historical, submitted per owner. No inferred approval of final scope reduction.

## 10. Contingency and scope management

| Trigger | Immediate action and fallback | Must remain true / escalation threshold |
|---|---|---|
| Repo absent/inaccessible or unexpectedly advanced | T001 inventories GitHub/local; obtain access and preserve any current modules. If empty, initialize only minimum G0; if existing, verify before marking tasks Done. | Never overwrite work based on plan defaults; checkpoint still needs actual current code pushed/accessible. |
| Checkpoint is imminent | Stop attempts at UCI, calibration or polish; push real code and complete instructor Doc/Canvas procedure before cutoff. | No manufactured progress; working prototype is **not** checkpoint-mandatory. |
| UCI download/format/checksum changes | Try official canonical URL and exact-hash local `--source` fallback; record failure. Never automatically adopt a new hash. Check source variable timing/rights separately. | T026–T031 cannot be accepted without verified data. If an unavoidable external dependency defeats approved UCI pipeline, **seek explicit owner/instructor approval** for a documented deviation; synthetic test fixtures are not an unapproved substitute. |
| Field available only after discharge or source licensing prohibits approved distribution | Block release-sensitive demo pipeline, document exact evidence, seek an approved minimal predictor/artifact policy change rather than leak future data or commit prohibited records. | Do not silently alter D5–D7, fabricate attribution, or certify privacy. |
| Numerical checks fail | Use smallest hand example and library comparison; trace type/label/p values and step where result first diverges; add reproducer regression test; do not silence warnings/round to match. | Wrong statistical result blocks the task and associated gate; safe app code alone does not establish validity. |
| Calibration ties or all-equal p | Apply tested unique-reference-cut convention; one effective bin when necessary, full [0,1] coverage, explicit counts/warnings. | Do not split tied probabilities to force 10 bins or use evaluation quantiles. |
| Incomplete UI integration | Keep the simple single-page path; trim decorative plots, extra charts and complex styling; present N/A for unsupported mode. Reuse structured results to avoid duplicated math. | Six tabs and three workflows, required plots/tables, state invalidation and aggregate exports still mandatory by G6. |
| Resource/performance slow | Vectorize summaries; cap **charts only**, show sampling notice; reject >25MB or >100k before expensive processing; keep full eligible rows in stats. | Never subsample silently for AUROC/Brier/KS/TVD or drop invalid required rows. |
| Missing implementation time before Dec 6 core target | Freeze **all optional items** in SPEC §2 (bootstrap, calibration regression, PR curves, log-loss, new drift metrics/alerts, extra scenarios, HTML/PDF, package, UI polish). Reprioritize after verifying existing modules, protect exam/stabilization blocks; use controlled recovery for mandatory gaps after the core. | Do not drop any of the 14 required MVP items or §13 course rules without explicit instructor and owner approval; ask for deadline flexibility early if genuinely impossible. |
| Deployment unavailable | Limit hosting attempts; verify local clean clone, put concrete reason and working reproducible local instructions in README, confirm Canvas third-link policy with instructor. | Never invent deployed URL; instructor's explicit documented exception does not cancel working app requirement. |
| Fresh-clone or UCI reproduction fails | Stop release, pin/diagnose dependencies, source hash and deterministic ordering, rerun source/derived checks; do not rewrite manifest to conceal mismatch. | T037 is required before final signoff; do not label it Done on a local-only success. |
| Video recording/link or final Canvas fails | Rehearse and test permissions by Dec 14–15; 30-second audio test, captions, alternative approved hosting if one fails, early submission on Dec 16; retain buffer for link failures. | Show actual app and agentic workflow; 5–10 minutes; verify instructor/classmate accessibility; submit before Dec 17 3:30 PM. |

**Scope rule:** Preserve D1–D41 and mandatory G0–G6. Implementation defaults may be documented without owner approval only when they are truly routine and scientifically neutral. Any departure from discharge-only features, per-patient sampling, 60/20/20, calibration boundaries, unlabeled-mode semantics, CSV privacy, or verified UCI bundled demonstration must be flagged for **explicit approval before execution**. No new planning interview, alternative product architecture, database, clinical inference, or user-trained model is permitted at Stage 2.

## 11. Master implementation checklist

Check only after tested acceptance and owner review. T004 is historical, submitted per owner; do not repeat it. All implementation statuses remain unverified pending T001. Dependencies in §4 are authoritative; task numbers are identifiers, not sequence numbers. V11 is the new solo core evaluation checkpoint; V0–V10 retain their meanings.

| Done | Task | Title | Dependencies | Milestone / target | Review | Status |
|---|---|---|---|---|---|---|
| [ ] | T001 | Inspect and reconcile existing repository | — | Reconcile / G0 | V0 | Not started |
| [ ] | T002 | Establish environment/contracts | T001 | Foundation / G0 | V0 | Not started |
| [ ] | T003 | Test harness and push/PR CI | T002 | Foundation / G0 | — | Not started |
| [ ] | T004 | Reconcile submitted checkpoint (record only) | T001 | Historical checkpoint (Nov 23 hard cutoff; submitted per owner) | V0 | Submitted per owner; receipt/access unverified |
| [ ] | T026 | UCI source/license/timing | T002 | Early UCI source branch / G1 | V7 | Not started |
| [ ] | T005 | Tiny independent fixtures | T002 | Foundation / G1–G2 | — | Not started |
| [ ] | T006 | CSV reader, limits, parser | T005 | Foundation / G1–G2 | V1 | Not started |
| [ ] | T007 | Label and probability mapping | T006 | Foundation / G1–G2 | V1 | Not started |
| [ ] | T008 | Pure performance metrics | T007 | Foundation / G1–G2 | V2 | Not started |
| [ ] | T009 | First standalone metrics UI | T007,T008 | Foundation / G1–G2 | V2 | Not started |
| [ ] | T010 | Interactive ROC | T008,T009 | Foundation / G1–G2 | V2 | Not started |
| [ ] | T011 | Two-cohort/unlabeled modes | T007,T009 | Foundation / G1–G2 | V1 | Not started |
| [ ] | T012 | Compatible features and IDs | T011 | Foundation / G1–G2 | V1 | Not started |
| [ ] | T013 | State/privacy invalidation | T009,T011 | Foundation / G1–G2 | V1,V8 | Not started |
| [ ] | T014 | Shared quantile edges | T008 | Flagship calibration / G3 | V3 | Not started |
| [ ] | T015 | Calibration bin tables | T014,T008 | Flagship calibration / G3 | V3 | Not started |
| [ ] | T016 | Calibration plot and UI | T011,T013,T015 | Flagship calibration / G3 | V3 | Not started |
| [ ] | T022 | Stable log-odds distortion | T008 | Flagship stress / G5 | V6 | Not started |
| [ ] | T023 | Simulation UI | T013,T015,T016,T022 | Flagship stress / G5 | V6 | Not started |
| [ ] | T027 | Normalize target/patient encounter | T026 | UCI demo branch / G1 | V7 | Not started |
| [ ] | T028 | Stratified 60/20/20 split | T027 | UCI demo branch / G1 | V7 | Not started |
| [ ] | T029 | Development-only logistic pipeline | T028 | UCI demo branch / G1 | V7 | Not started |
| [ ] | T030 | Artificial age-shift cohort | T029 | UCI demo branch / G1 | V7 | Not started |
| [ ] | T031 | Manifest and UCI regeneration | T026–T030 | UCI demo branch / G1 | V7 | Not started |
| [ ] | T032 | Bundled demo UI | T013,T016,T023,T029,T030,T031 | Working core / G1, G3, G5 | V7,V9 | Not started |
| [ ] | T041 | Independent flagship core utility validation | T032,T016,T023 | Core utility / §14 | V11 | Not started |
| [ ] | T017 | Subgroup metrics | T008,T011,T041 | Supporting features / G4 after T041 | V4 | Not started |
| [ ] | T018 | Subgroup UI | T013,T017 | Supporting features / G4 after T041 | V4 | Not started |
| [ ] | T019 | Numeric/prediction KS | T012,T041 | Supporting features / G4 after T041 | V5 | Not started |
| [ ] | T020 | Categorical TVD | T012,T041 | Supporting features / G4 after T041 | V5 | Not started |
| [ ] | T021 | Shift visualization | T013,T019,T020 | Supporting features / G4 after T041 | V5 | Not started |
| [ ] | T024 | Rule-based findings | T008,T015,T017,T019,T020,T023 | Supporting findings / G6 | V8 | Not started |
| [ ] | T025 | Aggregate safe CSV exports | T015,T017,T019,T020,T023,T024 | Supporting exports / G6 | V8 | Not started |
| [ ] | T033 | Six-tab full integration | T010,T011,T013,T016,T018,T021,T023–T025,T032 | Full integration / G6 | V9 | Not started |
| [ ] | T034 | Integrated numerical/state audit | T033,T041 | Regression / G6 | V9 | Not started |
| [ ] | T035 | README/method/docs/LICENSE | T026,T031,T033 | Documentation / G6 | V9 | Not started |
| [ ] | T036 | Agentic-development evidence | T001,T002; ongoing | Ongoing agentic evidence / G6 | V10 | Not started |
| [ ] | T037 | Clean clone + full regen | T003,T031,T034,T035 | Reproducibility / G6 | V9 | Not started |
| [ ] | T038 | Hosting or documented fallback | T033,T035,T037 | Deployment or exception / G6 | V10 | Not started |
| [ ] | T039 | Recorded demonstration | T034–T038 | Video / G6 | V10 | Not started |
| [ ] | T040 | Final verify + Canvas submit | T034,T035,T037–T039 | Final / Dec 17 3:30 PM ET HARD | V10 | Not started |

### Post-checkpoint planning consistency check

- [x] All original 40 task IDs preserved, one new T041 inserted after T032 and before G4; no ID renumbering.
- [x] All 14 SPEC §2 items, D1–D41, G0–G6, REQ-01–18 and COURSE-01–05 retained; §14 utility evidence added.
- [x] Source audit early, core calibration/stress before supporting features; dependencies checked; independent UCI lane retained.
- [x] Checkpoint submitted per owner, no re-submission; actual repo progress remains unverified.
- [x] No new participants, frameworks, dataset, feature breadth or daily planning deliverables.
- [ ] Actual implementation, test, source/derived SHA reproduction, deployment, utility results and final submission remain unverified.

**Execution disposition:** Begin T001 in the existing repository now; no additional planning interview required. Review each agent change and proceed in §1 order.
