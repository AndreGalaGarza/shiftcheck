# SHIFTCheck — Specification Audit

**Stage:** 1 — specification audit and documentation reconstruction  
**Audit date:** November 20, 2026 (America/Detroit)  
**Project:** BIOSTAT 615, Fall 2026, Track A  
**Disposition:** Implementation-planning ready **after adoption of a narrow, append-only course-compliance addendum**. Existing statistics, architecture, non-goals, 41 decisions, and G0–G6 stay unchanged.

## 1. Executive assessment

The original `SPEC.md` is a detailed, substantially implementation-ready technical baseline with objective numerical checks. It provides a credible offline evaluation system rather than a clinical product. No fundamental statistical contradiction or infeasible algorithm was established. The required patient-disjoint preparation pipeline, reference-consistent calibration, missingness denominators, explicitly artificial selection shift, one-class AUROC rules, session invalidation, and reproducible testing are appropriately specified.

**One confirmed course-compliance blocker** appears outside the core statistics: the original specification omitted mandatory checkpoint/document handling and final grading deliverables. The revised SPEC **appends §13 only**; no original sections or decisions are edited. The remaining issues are verification/engineering work, not reasons to restart requirements discovery. No tests, data regenerations, actual repository, or original interview transcript were independently verified in this audit.

### Evidence and hierarchy

- **Primary technical baseline:** supplied `SPEC.md`, read completely (original §§1–12 and decisions 1–41).
- **Approved proposal:** `BIOSTAT 615 SHIFTCheck Final Project Proposal.md` available as a previously saved Library source. Its general project commitments are supported by the more specific approved SPEC; earlier proposal *open design decisions* were resolved later in SPEC. Proposal approval is user-reported; direct grading comments were not independently examined.
- **Course instructions inspected:** `project_proposal.html`, `project_checkpoint.html`, `project_description.html`, `project_submission_guidelines.html`, and the provided BIOSTAT 615 syllabus. These explicitly state deliverables and grading rules; they supersede conflicting technical-document delivery expectations.
- **Schedule evidence:** `Fall_2026_All_Final_Projects_Weeks_3-7_Plan(1).md`, explicitly dated **November 16, 2026**, examined as an integrated execution plan, **not** a verified Nov 17 update.
- **Unavailable:** a separately titled **Fall 2026 Final Project Minimum Viable Products** document, a confirmed Nov 17-or-newer revised plan, direct original grilling-interview dialogue, instructor proposal feedback, and any live Canvas update newer than the supplied materials. Their contents are not inferred.
- **External cross-check:** [UCI dataset 296](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008) currently identifies 101,766 encounters, source CSV, DOI 10.24432/C5230J and **CC BY 4.0**. This is a page-level check, **not** a downloaded-artifact checksum, complete source audit, or guarantee of privacy.

## 2. Coverage matrix (A1)

| # | Area | SPEC references | Coverage | Evidence | Corrective action / verification |
|---:|---|---|---|---|---|
| 1 | Goals, users, non-goals | §§1–2; D20, D33 | Complete | Offline existing-probability evaluation; explicit no-clinical/nondeployment uses; 14 required MVP items, deferred list. | None. |
| 2 | Three input workflows | §§2, 4.1, 6.1; D14, D22 | Complete | Demo, standalone labeled, two-cohort labeled/unlabeled; disabled unavailable outputs. | Test all workflow/mode transitions. |
| 3 | Bundled-data preparation | §§3.1–3.5, 8.1; D1–D10, D25–D28, D36–D37 | Minor clarification | Discharge target, one encounter per patient, development-only pipeline, random split, age-shift subset, hashes. | Before producing artifacts, pin and verify canonical UCI file and field timing; test exact input/export hashes. |
| 4 | Schemas and validation | §§3.5, 4.1–4.4; D14, D23–D24, D29, D40 | Complete | Explicit independent mappings, positive class, one-class cases, strict probability validation, caps and privacy. | Test labels represented with mixed numeric/string encodings, missingness, duplicate columns, and 100k/25MB boundaries. |
| 5 | Core performance metrics | §§5.1, 8.1; D13, D21 | Complete | Brier, prevalence, mean predicted risk, sklearn ROC/AUROC, one-class unavailable. | Independent hand checks and library comparisons. |
| 6 | Calibration | §§5.2, 8.1; D11, D17 | Complete | Reference-only quantile edges, shared across cohorts, tied-edge collapse, [0,1] coverage, reconciliation tests. | Implement explicit interval inclusion rule; test all-equal reference predictions. |
| 7 | Subgroup analysis | §§4.2, 4.3, 5.3; D13, D30–D32 | Complete | Exactly one categorical group; n/event warnings; Unknown retained; >20-category warning and sortable table. | Test counts and all edge cases. |
| 8 | Distribution-shift comparison | §§4.1–4.3, 5.4; D15–D16, D23 | Complete | Finite nonmissing numeric KS; categorical missing as category; union-support TVD; no p-values or claims. | Verify matched feature types and denominators with hand cases. |
| 9 | Probability-distortion simulation | §§5.5, 8.1; D18 | Complete | expit(a+b logit(p)), b>0, endpoints preserved, labels/reference fixed, identity/rank tests. | Implement and test finite precision warnings and one-class behavior. |
| 10 | App UX and state | §§4.4, 6.1, 8.1; D22, D28, D35 | Complete | Run Evaluation and six tabs; no stale results after input/mapping/scenario/settings changes. | Integration tests for invalidation and mode changes. |
| 11 | Aggregate exports and privacy | §§4.4, 6.2–6.3, 8.1; D19, D34–D36 | Complete | Session processing, no record exports, CSV formula-injection mitigation, provenance and warnings. | Test cross-session leakage and aggregated CSV escaping. |
| 12 | Architecture, dependencies, interfaces | §§2, 7, 9 G0; D21, D39 | Complete | Python 3.11, Streamlit and separated modules, typed stateless computation interfaces, pinned deps. | Document chosen return-schema details at G0. |
| 13 | Numerical tests and CI | §§8.1–8.3, 9; D38, D41 | Complete | Fixtures, invariants, manual regeneration, push/PR CI, staged gates. | Run, do not merely claim, tests and fresh-install smoke test. |
| 14 | Reproducibility, limitations | §§3.5, 10–11; D1–D4, D25–D27, D37 | Minor clarification | Source and output hash manifest, patient-overlap warning, historic cohort limits, no external/temporal validation. | Confirm canonical source checksum and actual redistribution/attribution, model field timing. |
| 15 | Checkpoint and final deliverables | §§2, 8.3, 9, 11; new §13 | Material issue — corrected | Original SPEC omitted checkpoint Google Doc/Canvas details, mandatory repo license, explicit agentic coding and demo-video rubric. | Adopt append-only §13 course-compliance correction; verify links and permissions. |

**Coverage judgement:** 12 areas Complete, 2 Minor clarification, and 1 Material issue **corrected** by SPEC §13. “Complete” describes the written requirements and acceptance logic, not implemented or passing code.

## 3. Contradictions, blockers and implementation risks (A2)

### 3.1 Findings ranked by severity

#### B-01 — BLOCKER (course submission; resolved in revised SPEC)
**Evidence/problem.** Original §§2, 9, 11 omit exact instructor checkpoint Google Doc/Canvas workflow, LICENSE, mandatory agentic coding, required video coverage and deployment/fallback documentation. Treating original §9 alone as complete would risk a noncompliant submission.

**Smallest action.** Append only new §13. Keep decision 20: public hosting remains a high-priority optional technical enhancement, while official delivery expects a deployed URL or an explicit, credible README exception.

**Source.** Verified course `project_checkpoint.html`, `project_description.html`, `project_submission_guidelines.html`; SPEC §§2, 9.

#### I-01 — IMPORTANT BUT NONBLOCKING
**Evidence/problem.** Canonical UCI ZIP/CSV SHA-256 is not embedded in SPEC and dataset has not been downloaded or regenerated here. A printed hash alone cannot verify integrity.

**Smallest action.** At G1 deliberately choose a canonical UCI archive, pin SHA-256 in repo, verify prior to training; manual source fallback must match exactly.

**Source.** SPEC §3.5, D37; official UCI page.

#### I-02 — IMPORTANT BUT NONBLOCKING
**Evidence/problem.** The dataset landing page confirms CC BY 4.0 and discharge-oriented fields, but actual redistributable demo artifacts must carry correct attribution and limitations. Timing of all nine predictor measurements, missing markers, and specific age bins still needs audit against dataset dictionary.

**Smallest action.** Record dataset citation/CC BY attribution and code license separately; audit feature definitions and prohibit postdischarge leakage before model fit.

**Source.** SPEC §§3.1–3.5, 11; UCI #296.

#### I-03 — IMPORTANT BUT NONBLOCKING
**Evidence/problem.** Exact implementation of quantile interval closure/duplicate boundaries and degenerate single-unique-probability reference is intentionally unspecified. A careless implementation can drop comparison probabilities outside observed reference extrema.

**Smallest action.** Use a tested full-[0,1] partition; one effective bin for constant reference, deterministic inclusion of 0 and 1, shared effective bins, total-count invariant. No new statistical decision needed.

**Source.** SPEC §5.2, §8.1, G3.

#### I-04 — IMPORTANT BUT NONBLOCKING
**Evidence/problem.** Column/label semantic equivalence and cross-cohort feature compatibility cannot be inferred from same names or numeric codes. Duplicate IDs may not identify the same people across data sources.

**Smallest action.** Prompt declarations and optional ID-scheme warning; never join, automatically dedupe, coerce incompatible shift types, or guess positive class.

**Source.** SPEC §§4.2–4.3, D23–D24, D29.

#### I-05 — IMPORTANT BUT NONBLOCKING
**Evidence/problem.** A nominally ascending log-odds transform can collapse close floating-point values or saturate near endpoints, making exact rank/AUROC invariance overpromises.

**Smallest action.** Use log1p/expit and explicit endpoint behavior; identity tolerance and rank tests for representable interior values, report deviations honestly.

**Source.** SPEC §5.5, §8.1.

#### I-06 — IMPORTANT BUT NONBLOCKING
**Evidence/problem.** Streamlit session memory is not guaranteed secure or immediately deleted; public hosting may permit uploaded user data despite warning. Exported small subgroup counts may reveal sensitive information if user ignores instructions.

**Smallest action.** Enforce public/synthetic-only warning; no upload disk writes, record-level exports or global caching, and test state invalidation/cross-session separation. Do not promise PHI compliance.

**Source.** SPEC §§4.4, 6.3, 8.1, 11.

#### I-07 — IMPORTANT BUT NONBLOCKING
**Evidence/problem.** Reproducibility across different numerical libraries/BLAS versions is not automatically bitwise; the demo manifest must document pinned versions and tolerance/hash policy, not overpromise exact hashes before actual tests.

**Smallest action.** Use pinned Python packages, stable ordering, and deterministic selection; verify exact artifacts in one pinned build environment, recording environment details and any justified tolerances.

**Source.** SPEC §§3.5, 8.1–8.2.

#### I-08 — IMPORTANT BUT NONBLOCKING
**Evidence/problem.** No confirmed November 17 updated execution plan, standalone MVP document, raw original grilling transcript, or evidence of current implementation/repository state was available.

**Smallest action.** Use the existing SPEC and dated Nov 16 integrated plan only for sequencing. Do not infer tasks done or historical rationales; verify newer official Canvas changes before final submission.

**Source.** Available source inventory; Nov 16 plan.

#### M-01 — MINOR
**Evidence/problem.** Slider bounds, chart sampling, typed return-schema syntax, numeric display precision and table pagination unspecified.

**Smallest action.** Choose simple well-tested defaults at G0/UI implementation; document without reopening decisions.

**Source.** SPEC §§5.2, 5.5, 6–7.

#### M-02 — MINOR
**Evidence/problem.** Age source bin grammar and canonical missing/unknown placeholders need exact parsing conventions.

**Smallest action.** Validate actual observed UCI category codes, implement robust age-interval parse/test; keep unknown weight 1.

**Source.** SPEC §§3.3–3.4.

### 3.2 Special methodological checks

**No additional statistical BLOCKER confirmed.** Brier uses unmodified probabilities; ROC/AUROC are suppressed rather than imputed for one-class groups; calibration bin edges derive from reference and cover the full probability range; KS excludes explicitly reported nonfinite/missing numeric observations; categorical TVD uses union support and an explicit missing category; the synthetic age-shift sample overlaps the original comparison; and log-odds distortion is explicitly artificial. These are coherent if the written tests are implemented.

**Potentially consequential distinctions to retain:** one encounter per patient is chosen *before* outcome-stratified splitting and independent model fitting; source readmission is a dataset-recorded follow-up label, not a real-time target; age-weighted sampling uses age, never observed y; held-out internal cohorts are not temporal/external validation; a subgroup with one observed class still has defined prevalence/Brier; an unlabeled evaluation cohort never has label-dependent metrics.

## 4. Scope and feasibility (A3)

| Tier | Requirement source | Scope / rule |
|---|---|---|
| **Instructor-mandated** | Course files | Track A usable app; repo/public-by-default or arranged private access; agentic coding; documented clean launch and methods/credits/LICENSE; checkpoint status Doc + code; final three URLs and 5–10-minute video with real demo and AI workflow; deployment expected or explained README exception. |
| **Approved SPEC-required** | SPEC §2 | All three workflows, UCI training/preparation and three bundled CSVs, validation/privacy, core metrics/calibration/subgroups/shift/simulation, deterministic summaries, aggregate CSV exports, tests/CI and repro docs. |
| **Critical path for first functioning path** | SPEC gates | G0 environment/contracts → G1 one valid labeled input + demo pipeline/strict validation → G2 metrics → G3 calibration → G4 subgroup/shift → G5 stress → G6 integration/export/docs. A preliminary working path is a sequencing tactic, not permission to omit later required features. |
| **Optional/deferred** | SPEC §2 and decision register | Bootstrap CIs, calibration regressions, PR/AP, log-loss, additional drift statistics/alerts, elaborate reports, multiple simultaneous groupings, extra scenarios, polished hosting/package. Public hosting is technically optional in SPEC; the instructor nevertheless explicitly prefers deployment and requires a documented fallback if not deployed. |

**As of Friday, November 20, 2026:** the checkpoint is **Monday, Nov 23 at 11:59 p.m.** (approximately three calendar days away), and the final deadline is **Thursday, Dec 17 at 3:30 p.m.** (27 calendar days away). The Nov 16 plan targeted an early full MVP, but implementation status as of today is **not verified**. Do **not** mark its Nov 16–20 targets complete just because they appear in a plan. In light of competing coursework and a BIOSTAT 615 exam on Dec 9, the scope remains **ambitious but technically feasible only with strong gate discipline and early risk resolution**; a guarantee is not justified.

**Immediate checkpoint interpretation:** the instructor requires **some real current code pushed to GitHub**, 5–10 honest steps/statuses, feedback and video plan in the shared Google Doc, and its Canvas submission. **A finished prototype, G2, or G3 is NOT required by Nov 23.** Prefer a real tiny vertical slice over claiming unverified functionality.

**Schedule protection:** reserve time after first working path for the full offline UCI artifact audit, independent numerical tests, upload negative tests, integration/state privacy checks, documentation, clean-clone reproduction, agentic-workflow evidence, and video. Do not cut these because a UI plot renders. Drop optional features first, not approved safeguards.

## 5. Requirement-to-acceptance traceability (A4)

Original SPEC section numbering and confirmed decisions 1–41 are untouched. The following compact *audit-owned* stable IDs are cross-references, not a redefinition of requirements; implementation may reference them along with the more authoritative SPEC section and gate.

| Stable ID | Requirement | SPEC / gate | Objective acceptance |
|---|---|---|---|
| REQ-01 | Scope and modes | §§1–2, 4.1; G6 | All three modes work with correct labeling; inapplicable tabs explain unavailability. |
| REQ-02 | Input validation and privacy | §4; G1/G6 | Malformed/missing/ambiguous/over-limit inputs rejected; invalid rows not silently dropped; upload contents not persisted. |
| REQ-03 | Label semantics | §§4.2–4.3; G1 | Explicit positive-event mapping; both cohorts declare same event; one-class labeled data valid; partial labels rejected. |
| REQ-04 | Demo preparation and leakage | §3.1–3.3; G1 | Seed-42, one unique patient/encounter; 60/20/20 patient-disjoint; all fit on development only; target and feature timing verified. |
| REQ-05 | Artificial selection cohort | §3.4; G1 | 50% of original comparison sampled without replacement; weight 3 for age ≥60; no outcome-based selection; unchanged p/y and overlap documented. |
| REQ-06 | Reproduction and source integrity | §3.5; G1/G6 | Known committed canonical SHA-256 checked before processing; frozen environment and generated file hashes reproduce; source attribution/terms verified. |
| REQ-07 | Performance | §5.1; G2 | Brier and other summaries match hand/library benchmarks; AUROC/ROC N/A when one class. |
| REQ-08 | Calibration | §5.2; G3 | Reference-derived effective edges reused; all p including endpoints accounted for; bin counts reconcile; Plotly and table coherent. |
| REQ-09 | Subgroup analysis | §5.3; G4 | Every row appears in exactly one group, missing group present, warning heuristics and >20 categories work. |
| REQ-10 | Numeric shift | §5.4; G4 | KS matches hand/SciPy cases; missing counts displayed, no false p-values; unavailable for zero nonmissing. |
| REQ-11 | Categorical shift | §5.4; G4 | TVD includes union of levels and Missing; exact equality/known-difference unit tests. |
| REQ-12 | Simulation | §5.5; G5 | Identity and rank invariance within tolerance; labels/reference preserved; transformed Brier/calibration recomputed. |
| REQ-13 | Deterministic findings | §5.6; G6 | Findings use computed rules; no unsupported clinical, drift, fairness or pass/fail labels. |
| REQ-14 | UX state | §6.1; G6 | Changed file/schema/setting/scenario invalidates old results; mode-disabled tabs do not crash. |
| REQ-15 | Aggregate reporting | §§4.4, 6.2; G6 | Exports have mode/cohort/scenario/settings/availability/provenance, no per-record IDs, safe spreadsheet strings. |
| REQ-16 | Tests, CI, clean install | §§7–9; G0–G6 | pytest + smoke tests pass in local and 3.11 push/PR CI; clean-clone app launches; manual UCI regen documented. |
| REQ-17 | Checkpoint compliance | §13 COURSE-01 | By Nov 23 11:59 p.m., code accessible on GitHub and Google Doc status/feedback/video plan submitted via Canvas Website URL. |
| REQ-18 | Final course compliance | §13 COURSE-02–05 | Agentic development used, LICENSE and README present, deployment or explained fallback, valid Canvas links and compliant video by Dec 17 3:30 p.m. |

**Acceptance coverage:** Every core function has at least a testable invariant, negative case, or end-to-end observation. The course-specific delivery items were the notable missing criteria; they are now COURSE-01–05 in new SPEC §13. Tests identified here are **to execute during implementation**, not tests already run.

## 6. Recommended minimal corrections and SPEC version decision (Task D)

- **Original baseline SHA-256:** `50398a3fa4fe1c5547a928fa2621cbcf11e077b56fc2ae08b6213874ce8caf18` (computed from supplied `SPEC.md` bytes as read; audit does not alter that source file).
- **Correction adopted in Deliverable 4:** copy full original file into `SHIFTCheck_Stage1/SPEC.md` and append **only §13**, a course-delivery addendum plus change log.
- **Statistical/architectural changes:** none. **Confirmed decisions altered:** zero. **Change in feature scope:** zero.
- **Still pending before code/data publication:** UCI canonical artifact/checksum, independent source-variable timing review, output reproduction, packaging license/attribution implementation, and actual testing.
- **No owner approval needed for the course-compliance overlay:** it transcribes higher-priority instructor rules. Any future request to change a numbered methodological decision or suppress an approved core feature needs owner approval.

## 7. Readiness and Stage 2 entry criteria

**Decision: READY FOR IMPLEMENTATION PLANNING**, subject to using the revised complete SPEC. There is no need to repeat the grilling interview. Stage 2 may build gate-specific work orders on the existing G0–G6 structure with tests and acceptance links above. The missing original transcript and Nov 17 plan are not blockers because the existing design is fully recorded; neither may be presented as reviewed.

