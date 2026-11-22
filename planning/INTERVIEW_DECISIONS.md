# SHIFTCheck — Interview Decisions Reconstruction

**Reconstructed:** November 20, 2026  
**Record type:** Decision register reconstructed from the actual `SPEC.md`, **not** an original interview transcript.  
**Scope:** Exactly the 41 numbered decisions in original SPEC §12, with their original meanings preserved. No dialogue, question, answer, or unrecorded reasoning is invented.

## 1. Provenance and confidence protocol

The permitted categories are: **(1) Explicitly documented in SPEC.md**, **(2) Directly supported by accessible original interview records**, **(3) Reasonably inferred from the specification or proposal**, and **(4) Routine implementation detail not historically decided**. In the 41-row register below, **all adopted decisions are Category 1**, because they appear verbatim in SPEC §12 and in elaborated sections. **No item is classified Category 2**: the original interview dialogue was not available to inspect. Any reason shown below is either explicitly supported by nearby SPEC text or is a direct explanatory inference; it is **not quoted or claimed as the interviewee's spoken rationale**. Unspecified implementation conventions are separated after the register as Category 4.

**Primary source:** original supplied `SPEC.md` §§1–12, especially §12. **Secondary source:** `BIOSTAT 615 SHIFTCheck Final Project Proposal.md`, whose early open questions were resolved in the approved specification. The November 20 audit addendum §13 handles instructor submission requirements without adding or renumbering interview decisions.

## 2. Complete decision register (1–41)

| ID | Area | Adopted decision (SPEC §12 meaning preserved) | Rationale / source-supported explanation, not interview quotation | Source | Provenance / confidence | Implementation or verification implication |
|---:|---|---|---|---|---|---|
| 1 | Bundled data | Precompute bundled UCI predictions; offline reproducible training script | The app must run offline without training at runtime. | SPEC §12 D1; §§3.5, 4.1 | **1 — explicit in SPEC; high** | Bundle immutable analysis-ready CSVs; test regeneration. |
| 2 | Sampling | Exactly one encounter per patient | Avoid repeated-patient observations and cross-partition patient contamination. | SPEC §12 D2; §3.2 | **1 — explicit in SPEC; high** | Assert unique patient IDs before split. |
| 3 | Sampling | Select encounter uniformly at random, seed 42, stable source-independent order | Determinism and independence from raw row order. | SPEC §12 D3; §3.2 | **1 — explicit in SPEC; high** | Sort stable keys then seed 42; shuffle-source invariant. |
| 4 | Partitions | Outcome-stratified 60/20/20 development/reference/comparison split | Separate fitting from held-out evaluation; maintain class representation. | SPEC §12 D4; §3.2 | **1 — explicit in SPEC; high** | Verify 60/20/20, stratification and disjointness. |
| 5 | Target/time | Predict 30-day readmission risk at hospital discharge | The outcome is recorded postdischarge 30-day readmission. | SPEC §12 D5; §3.1 | **1 — explicit in SPEC; high** | Field-timing review; no postdischarge predictors. |
| 6 | Model features | Age is a model predictor; race/gender only for subgroup analysis | Avoid use of race and gender as model predictors while permitting group descriptions. | SPEC §12 D6; §3.3 | **1 — explicit in SPEC; high** | Keep race/gender evaluation-only. |
| 7 | Model features | Predefined nine age/clinical/utilization predictors | A small transparent fixed baseline is the demonstration purpose. | SPEC §12 D7; §3.3 | **1 — explicit in SPEC; high** | Exactly nine documented predictors. |
| 8 | Preprocessing | Development-fitted numeric median imputation; missing age = Unknown | Missing predictors should not leak held-out information. | SPEC §12 D8; §3.3 | **1 — explicit in SPEC; high** | Train medians on development; age Unknown. |
| 9 | Preprocessing | One-hot encode age; standardize numeric predictors using development fit | Use stable categorical encoding and scaled numeric features without leakage. | SPEC §12 D9; §3.3 | **1 — explicit in SPEC; high** | Train only development pipeline; tolerate unseen ages. |
| 10 | Model | Fixed L2 logistic regression, C=1, class_weight=None, max_iter=1000, no tuning | Transparent baseline, not model-search optimization. | SPEC §12 D10; §3.3 | **1 — explicit in SPEC; high** | Fixed LogisticRegression; check convergence. |
| 11 | Calibration | Reference-defined quantile calibration boundaries shared across cohorts | Consistent bin boundaries make cross-cohort comparisons interpretable. | SPEC §12 D11; §5.2 | **1 — explicit in SPEC; high** | Reference edges, full-domain assignment, tie tests. |
| 12 | Deferred inference | Bootstrap confidence intervals optional after MVP | Avoid extra cost/complexity before required MVP. | SPEC §12 D12; §2 | **1 — explicit in SPEC; high** | Do not include bootstrap CI in acceptance gates. |
| 13 | Subgroups | Valid subgroup metrics retained, warnings when n<30 or event/nonevent count<5; AUROC N/A for one class | Small groups and one-class cohorts produce unstable/undefined statistics. | SPEC §12 D13; §5.3 | **1 — explicit in SPEC; high** | Keep valid metrics, warn on heuristics, AUROC N/A. |
| 14 | Validation | Strict required-input validation; fully unlabeled comparison allowed; no silent row drops | No hidden exclusions; unlabeled data support only descriptive analyses. | SPEC §12 D14; §§4.1–4.3 | **1 — explicit in SPEC; high** | Distinguish labeled/unlabeled; reject invalid required rows. |
| 15 | Missingness | Explicit shift missingness; nonmissing numeric comparisons; categorical Missing group | Avoid concealed differences from selective numeric exclusion. | SPEC §12 D15; §§4.3, 5.4 | **1 — explicit in SPEC; high** | Report denominators and Missing category. |
| 16 | Shift | Descriptive KS (numeric/probabilities) + TVD (categorical); no p-values/alerts | Measures describe distribution differences, not model harm. | SPEC §12 D16; §5.4 | **1 — explicit in SPEC; high** | Implement descriptive KS/TVD, no p-value alerts. |
| 17 | Deferred calibration | Calibration regression intercept/slope optional after MVP | Not required for meaningful binned-calibration MVP. | SPEC §12 D17; §2 | **1 — explicit in SPEC; high** | No regression calibration acceptance gate. |
| 18 | Stress test | Distort selected labeled evaluation predictions; reference/labels fixed | Isolate effect of probability transformation from labels/reference. | SPEC §12 D18; §5.5 | **1 — explicit in SPEC; high** | Distort only labeled selected evaluation or standalone. |
| 19 | Reporting | Aggregate CSV download required; HTML report optional | Aggregate sharing without automated record-level exports. | SPEC §12 D19; §§2, 6.2 | **1 — explicit in SPEC; high** | CSV only mandatory; HTML optional. |
| 20 | Hosting | Local reproducibility required; public hosting high-priority optional | Local reproducibility prioritized over optional online service. | SPEC §12 D20; §§2, 11; addendum §13 | **1 — explicit in SPEC; high** | Meet course deployment-or-explain requirement. |
| 21 | Statistics stack | Custom NumPy/pandas stats plus sklearn AUROC/ROC and SciPy KS | Independent simple formulas combined with trusted ROC/KS libraries. | SPEC §12 D21; §§5, 7 | **1 — explicit in SPEC; high** | NumPy/pandas custom stats, sklearn ROC, SciPy KS. |
| 22 | UI | Single-page guided Streamlit setup, Run Evaluation, result tabs | A guided user flow separates setup and results. | SPEC §12 D22; §6.1 | **1 — explicit in SPEC; high** | Mode selector, Run Evaluation and tabs. |
| 23 | Mapping | Independent outcome/probability mappings; same-named compatible shift features | Distinct cohorts may use different prediction/outcome names; shift fields need comparability. | SPEC §12 D23; §4.2 | **1 — explicit in SPEC; high** | Independent mappings; compatible same-named features. |
| 24 | Identifiers | Optional ID mapping; duplicate/overlap warnings; no automatic deletion | Duplicates/overlaps are warnings, not justifications for unrequested deletion. | SPEC §12 D24; §4.2 | **1 — explicit in SPEC; high** | Warn only; do not join/dedupe or expose IDs. |
| 25 | Constructed cohort | Additional explicitly artificial distribution-shift cohort | Provide an explicitly artificial shift example. | SPEC §12 D25; §3.4 | **1 — explicit in SPEC; high** | Ship third CSV, mark constructed. |
| 26 | Constructed cohort | Artificial cohort enriched for patients >=60 years | Create a pedagogical age-composition comparison. | SPEC §12 D26; §3.4 | **1 — explicit in SPEC; high** | Identify older categories from age intervals. |
| 27 | Constructed cohort | Without-replacement 50% selection, 3x weights for >=60, seed 42 | Preserve original rows while selectively increasing older-age sampling odds. | SPEC §12 D27; §3.4 | **1 — explicit in SPEC; high** | Seed-42, 50% without replacement, 3:1 weights. |
| 28 | UI scenario | Switch between original and artificial comparison; original default | Original is the neutral comparison default. | SPEC §12 D28; §6.1 | **1 — explicit in SPEC; high** | Scenario selector; invalidate stale results. |
| 29 | Outcome mapping | Accept 0/1; explicit positive-label mapping for other binary encodings | Avoid inferring positive-event semantics from arbitrary encodings. | SPEC §12 D29; §4.2 | **1 — explicit in SPEC; high** | 0/1 direct; require explicit positive mapping otherwise. |
| 30 | Subgroups | Unknown/missing values retained as a separate subgroup with valid metrics | No implicit exclusion of incomplete subgroup category values. | SPEC §12 D30; §§4.3, 5.3 | **1 — explicit in SPEC; high** | Retain Unknown/Missing with counts and metrics. |
| 31 | Subgroups | One arbitrary valid categorical subgroup variable at a time | Support generic categorical columns while limiting scope. | SPEC §12 D31; §§4.2, 5.3 | **1 — explicit in SPEC; high** | Choose exactly one valid group at a time. |
| 32 | Subgroup UI | Warn above 20 subgroup categories; retain all, sortable table, chart selection | Preserve all categories; warn for unwieldy charts. | SPEC §12 D32; §5.3 | **1 — explicit in SPEC; high** | >20 warning, sortable table, chart filters. |
| 33 | Interpretation | Deterministic descriptive summaries; no AI narratives or reliability grades | Avoid invented clinical reliability scores or unsafe claims. | SPEC §12 D33; §5.6 | **1 — explicit in SPEC; high** | Pure rule-based snippets from computed stats. |
| 34 | Privacy | CSV uploads locally/publicly, explicit privacy warnings, no intended persistence/logging | Public/upload environments must not be implied PHI-safe. | SPEC §12 D34; §§4.4, 6.3 | **1 — explicit in SPEC; high** | Privacy warnings; avoid app persistence/logging. |
| 35 | State | Upload/results session-scoped; global cache only bundled demo; stale results invalidated | Prevent cross-session leakage and stale output misattribution. | SPEC §12 D35; §§4.4, 6.1 | **1 — explicit in SPEC; high** | Session scoped uploads/results; cache demo only. |
| 36 | Bundling | Bundle minimal analysis-ready predictions/outcomes/subgroups/features with synthetic IDs; no raw UCI in repo | Avoid committing raw source IDs while enabling offline examples. | SPEC §12 D36; §3.5 | **1 — explicit in SPEC; high** | Only minimal demo columns plus synthetic IDs. |
| 37 | Provenance | Automated UCI download, integrity checking, manual fallback, seed/version/hash manifest | Reproduction must verify the same source, not accept changed upstream data. | SPEC §12 D37; §3.5 | **1 — explicit in SPEC; high** | Known SHA-256, manual fallback, hashes/versions manifest. |
| 38 | Testing/CI | pytest plus small-fixture GitHub Actions CI on pushes/PRs | Small independent tests catch errors without CI dataset downloads. | SPEC §12 D38; §§8.1–8.2 | **1 — explicit in SPEC; high** | pytest on push/PR with synthetic fixtures. |
| 39 | Runtime | Python 3.11, standard venv, pinned requirements.txt | Reproducible standard Python installation. | SPEC §12 D39; §§2, 7 | **1 — explicit in SPEC; high** | Python 3.11 venv pinned requirements. |
| 40 | Resource bounds | Maximum 25 MB and 100,000 rows per uploaded CSV | Avoid expensive/misleading oversized uploads. | SPEC §12 D40; §4.4 | **1 — explicit in SPEC; high** | Enforce both bytes and rows pre-heavy work. |
| 41 | Delivery gates | Strict MVP-first development with stage-specific acceptance gates | Ensure verified MVP before optional features. | SPEC §12 D41; §§2, 8–10 | **1 — explicit in SPEC; high** | Follow G0–G6 with executed acceptance checks. |

## 3. Related decisions, scope boundaries and conflict policy

**Related clusters:** D1–D10 and D25–D28/D36–D37 concern reproducible historical demonstration construction; D11–D17/D21 and D29–D32 cover statistical interpretation/validation; D18/D33 cover artificial stress and rule-based findings; D19–D24/D34–D35/D39–D40 set UX, privacy, reporting and runtime; D38/D41 make testing and stage gates binding. This grouping is for retrieval only and does not supersede individual IDs.

**Authority:** The approved proposal contains some originally tentative options (e.g., numerical calibration-regression details, exact split ratio, model feature list, CI priority). Their final settled choices appear in SPEC D1–D41; this document does not reopen those questions. General course requirements (agentic tool, LICENSE, Canvas checkpoint/status/doc and final URLs/video) are a separate instructor-imposed overlay, not newly invented interview answers.

## 4. Narrowly unresolved engineering details (Category 4; not historic decisions)

- **Calibration bin assignment convention:** choose tested full-[0,1] boundary inclusion (including all-equal reference probabilities, ties and out-of-reference comparison values); no new statistical method required. SPEC §§5.2, 8.1.
- **Return-schema typing and UI formats:** simple serializable `value/status/reason/n/warnings`; reasonable precision and pagination; tests first. SPEC §7.
- **Visualization limits and slider ranges:** bounded deterministic defaults with clear chart-sampling labels, without changing metric denominators or accepted `b>0` behavior. SPEC §§4.4, 5.5, 6.1.
- **Canonical input selection and expected hashes:** must be recorded and tested after retrieving a specific verified UCI artifact, not guessed here. SPEC §3.5, D37.
- **Age interval normalization and unknowns:** verify raw UCI values; missing/unrecognized age receives weight 1, not a fabricated exact age. SPEC §§3.3–3.4, D26–D27.
- **Output file layouts and code module names:** filenames in SPEC §7 are suggestions; simplify only with same behavior, documented and tested.

## 5. Evidence gaps / no fabricated history

The original one-question-at-a-time grilling-interview transcript, original questions and answer sequence, any directly approved interview-specific rationales, and a verified Nov 17 update of the integrated execution plan were **not directly accessible**. No conclusion about what was said in the dialogue follows from a final specification title. The original §12 text is the strongest available record of 41 approved decisions and remains authoritative until the owner explicitly approves any change.

