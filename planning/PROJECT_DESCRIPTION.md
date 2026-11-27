# SHIFTCheck — Project Description

**BIOSTAT 615 | Fall 2026 | Track A: Interactive Statistical Web Application**  
**Orientation document reconstructed November 20, 2026; revised November 27, 2026**  
**Authority:** `SPEC.md` v1.1 §§1–14 (including course-compliance §13 and post-checkpoint §14), the approved SHIFTCheck proposal, and the named BIOSTAT 615 course instructions. **For precise acceptance criteria, use `SPEC.md`, not this overview.**

## 1. Project overview and motivation

SHIFTCheck is an **offline, local-first statistical reliability-evaluation application** for **existing predicted probabilities** from binary clinical prediction models. Healthcare data scientists and hospital analytics researchers evaluating existing models may need to examine whether predicted risks remain reliable across changing patient populations and evaluation conditions. AUROC alone cannot reveal whether predicted probabilities match observed event frequencies. An interactive workflow that combines consistent-bin calibration comparisons with controlled probability transformations addresses this plausible practical analytical need; no claim is made that other tools lack comparable features.

The central demonstration uses historical hospital readmission data for patients with diabetes. SHIFTCheck is for research, education and offline evaluation, **not a clinical decision-support device, deployment clearance system, or model-training platform**. The bundled baseline model is fitted offline only, never during app execution.

## 2. Research and software objectives

**Flagship 1 — comparative calibration monitoring:** compare reference and evaluation cohorts using reference-derived shared bins, reliability diagrams, per-bin tables, Brier scores, prevalence, mean risk and AUROC/ROC where defined.

**Flagship 2 — interactive probability stress testing:** apply controlled monotonic log-odds transformations to evaluation predictions and inspect original vs transformed calibration and probability-based metrics while discrimination is theoretically invariant, subject to finite precision and ties. Transformations may improve, worsen or leave performance unchanged.

These form the first functioning core and central demonstration. Subgroup and distribution-shift analyses, rule-based findings and aggregate CSV exports follow after independent utility validation; all 14 full-MVP requirements and course obligations in SPEC §§2,13 remain binding. A first working core is not a complete final submission. Omission of a required functionality needs explicit instructor/owner approval, not inferred permission from feedback.

**Software objectives:** preserve three validated workflows, interactive Plotly, aggregate tables, clear warnings, privacy/resource safeguards, deterministic exports, reproducible preparation, independent checks, pytest and GitHub Actions CI.

## 3. Intended users and representative use cases

**Primary:** healthcare data scientists and hospital analytics researchers responsible for evaluating existing binary clinical prediction models. Secondary: biostatisticians, ML engineers, students and instructors.

1. **Cohort comparison:** a healthcare data scientist evaluates the same frozen readmission model on the reference cohort and a deliberately age-enriched evaluation cohort. Compare shared-bin reliability plots, Brier, AUROC, observed and mean predicted risks and actual cohort composition. A meaningful investigation may reveal differences or no clear differences; no directional result is required.
2. **Probability stress testing:** on fixed labeled evaluation records, apply controlled monotonic log-odds transformations to examine how calibration and Brier can change even when AUROC stays essentially the same. Compare with identity and inspect precision/tie caveats. No guaranteed worsening.

Both are controlled analytical examples, not genuine temporal or external validation, observed clinical deployment failures, causal effects, safety or fairness certification. The constructed cohort overlaps the original comparison; the frozen model is never refit on evaluation data.

**Independent scenario-based utility evaluation:** the sole student owner executes the two use cases and a short task-based walkthrough using the app and bundled dataset, independently cross-checks selected metrics and bins against arithmetic or established libraries, records actual task success/limitations and retains aggregate results, screenshots and test outputs. See SPEC §14 tasks U-N/U-C/U-S/U-F (identity and fixed nonidentity `(-1,1)` and `(0,2)`, ten requested bins). All outcomes are NOT RUN at this revision. This is technical and scenario-based validation, not a human-subjects, external usability or clinical validation study, or evidence of actual adoption. No recruitment, interviews, peer feedback or other participants. Evidence supports README, final report if applicable and video.

## 4. Data sources, inputs, schemas, and assumptions

### Built-in historical source

**UCI Diabetes 130-US Hospitals for Years 1999–2008**, UCI #296, DOI [10.24432/C5230J](https://doi.org/10.24432/C5230J), is the offline demo source. The official [UCI dataset page](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008) lists **CC BY 4.0**. Before redistribution, document attribution, the exact downloaded canonical source checksum, field definitions, age bins, source limitations, and source-variable availability at discharge. The page-level license check is not equivalent to completed artifact verification.

**Target:** `y_true=1` for `readmitted == "<30"`; `y_true=0` for `">30"` or `"NO"`; reject unexpected codes. Prediction time is **hospital discharge**, and the interpretation is the dataset's recorded 30-day inpatient readmission outcome. The data are historical; random splits must never be described as a chronological or independent external validation cohort.

### Analysis-ready records

Bundled outputs contain **synthetic row IDs**, `y_true`, `y_prob`, `age`, `race`, `gender`, and the selected nine predictors (age appears only once). Eight numeric predictors are `time_in_hospital`, `num_lab_procedures`, `num_procedures`, `num_medications`, `number_outpatient`, `number_emergency`, `number_inpatient`, and `number_diagnoses`. Age is a categorical predictor; race and gender are **evaluation-only subgroup fields**, not model inputs. Synthetic IDs do not constitute a formal anonymization guarantee.

**Uploaded CSV contracts:** labeled evaluations need complete binary labels and positive-class probabilities in **[0,1]**, with mappings chosen explicitly. For nonnumeric binary codes, the user selects the positive class. For cross-cohort comparisons, the user also declares the same event meaning across both datasets. A **fully unlabeled** comparison can have no outcome column and can omit probabilities for feature-only shift. Partially missing labels in labeled mode, invalid required probabilities, invalid headers/types, nonfinite values and silent row deletion are forbidden. Same-named compatible feature columns may be compared; there is no automatic feature-name reconciliation. Missing numeric features are excluded from KS with their denominators shown; categorical missingness appears as a distinct level. Maximum upload size: **25 MB per CSV and 100,000 rows per dataset**.

## 5. Supported evaluation workflows

| Mode | Input | Available outputs | Unavailable or disabled |
|---|---|---|---|
| Bundled demonstration | Labeled reference plus either original comparison or explicitly constructed age-selection-shift cohort | All required analyses | None, provided labels and classes make each statistic defined |
| Standalone labeled CSV | One dataset of valid outcomes and positive-event probabilities | Performance, calibration, subgroup results, probability distortion, aggregate export | Two-cohort feature shift |
| Uploaded reference versus evaluation | Labeled reference; labeled **or explicitly fully unlabeled** evaluation | Cross-cohort feature-shift always; statistics for each labeled cohort; prediction-shift if valid probability columns exist | Unlabeled cohort AUROC, Brier, observed prevalence, calibration, outcome-dependent subgroup results, and stress simulation |

All workflows are **offline analysis of predictions**, not live model inference. One-class labeled subsets still support Brier, prevalence and mean predicted risk, but AUROC/ROC display `N/A — reason`.

## 6. Core functionality and expected outputs

The guided single-page Streamlit interface supports data mode selection, previews and size counts, independent column/positive-event mappings, optional IDs, selected subgroup/compatible shift features, quantile bin setting, and distortion controls. **Run Evaluation** computes validated results. Tabs: **Performance**, **Calibration**, **Subgroups**, **Distribution Shift**, **Stress Testing**, **Downloads**. Any input, file, mapping, scenario or relevant parameter change invalidates prior outputs until rerun.

The app presents overall `n`, event and nonevent counts, prevalence, mean prediction, Brier, AUROC/ROC; calibration plots and per-bin tables; subgroup tables and selected charts; KS/TVD summaries, numeric/categorical distribution plots and documented missingness; original-versus-transformed probability diagnostics; and deterministic descriptive findings and **aggregate-only CSV** exports. All tables include cohort/scenario identity, warnings and relevant settings; no individual record export is automatic.

## 7. Statistical methods and interpretation boundaries

- **AUROC/ROC:** scikit-learn ranking statistics, shown only when positive and negative outcomes both occur; AUROC is not calibration.
- **Brier score:** mean squared error of predicted risk, `mean((p-y)^2)`, implemented with NumPy and verified against hand cases and scikit-learn. It reflects more than calibration alone.
- **Calibration:** quantile-bin cut points determined by **reference predictions** and reused on the comparison cohort; standalone bins use that dataset. Default ten requested bins; coincident edges are collapsed, endpoints and comparison probabilities outside the reference's observed range are retained, and actual effective bin counts are displayed. Plot mean bin probability versus observed rate plus the overall mean-risk/prevalence pair.
- **Subgroups:** one user-selected categorical variable, including Missing/Unknown; report counts, event frequency, mean risk, Brier and defined AUROC. Warn for `n<30`, `events<5`, or `nonevents<5`; warn above 20 levels without dropping groups. These are heuristics, not guaranteed uncertainty bounds.
- **Shift:** numeric/prediction two-sample KS statistic (SciPy) on finite nonmissing values; categorical **total variation distance**, `0.5 sum_c |P_ref(c)-P_eval(c)|` over all levels, including Missing. These are descriptive; no automatic thresholds, KS p-values, causality or significance claims.
- **Simulation:** `p* = expit(a + b*logit(p))`, `b>0`, with labeled evaluation or standalone data; original labels, reference, and features stay fixed. `(a,b)=(0,1)` is the identity; exact p=0/1 endpoints are handled without casual clipping. Finite precision may alter observed ties and measured AUROC slightly. Mark all results **ARTIFICIAL PROBABILITY TRANSFORMATION**.

An unlabeled dataset cannot yield outcome-based performance. Random held-outs are not external validation; artificial selection shifts and transformations are not real clinical drift; subgroup differences do not automatically establish fairness issues; strong metrics do not mean clinical deployment suitability.

## 8. Demonstration dataset and offline model pipeline

An independently executable `scripts/build_demo.py` downloads (or accepts a local verified source for) UCI #296, checks a **committed known SHA-256**, expected columns/categories, missing-value conventions and source metadata, and creates deterministic outputs with seed 42. Stable sort precedes **uniform random one-encounter-per-patient selection**. The resulting unique-patient records are outcome-stratified into **60% development, 20% reference and 20% original comparison**, patient and observation disjoint.

A `ColumnTransformer`/scikit-learn `Pipeline` learns imputation, scaling, age encoding and a **fixed L2 logistic regression** (`C=1`, no class weighting, `max_iter=1000`) exclusively from development data. There is **no evaluation-set tuning, held-out preprocessing fitting, race/gender predictors, or live app model fitting**. The frozen pipeline predicts held-out reference and original comparison probabilities.

A third artificial cohort selects **50% without replacement** of original comparison rows using stable seed-42 weighted sampling (weight **3** for age interval 60+; **1** otherwise), without looking at outcomes. The selected original predictions, labels and features are unchanged. This selected cohort overlaps original comparison **by design**, must be explicitly labeled constructed selection shift, and must never be described as independent temporal drift.

Bundled files: `data/demo_reference.csv`, `data/demo_comparison_original.csv`, `data/demo_comparison_age_shift.csv`, plus source/output hash and environment manifest. The original UCI raw data and real patient/encounter identifiers are not committed.

## 9. Proposed software architecture

**Runtime:** Python 3.11, Streamlit, Plotly, pandas, NumPy, SciPy, scikit-learn. A single-page Streamlit controller orchestrates small, testable, deterministic `shiftcheck/` modules for validation, performance metrics, calibration, subgroup analysis, shift, simulation, interpretation, export, and demo loading. Stateless math functions are independent of Streamlit. The offline preparation script runs separately. Use standard `venv` and pinned `requirements.txt`; no database, EHR connection or remote prediction API. Suggested filenames are in SPEC §7 and may be simplified without changing capabilities.

Upload data and outputs are session-scoped, not globally cached, disk-persisted or record-logged. Cache only shipped demo content if helpful. Public hosting is technically optional post-MVP, but course guidelines prefer deployment and require a documented valid local-run fallback if none is available; do not claim public hosting is secure for protected health information.

## 10. Testing and scientific validation expectations

Use independent small arithmetic examples, scikit-learn/SciPy cross-checks, boundary fixtures (including one-class outcomes, 0/1 probabilities, tied quantiles and unseen comparison endpoints), invalid CSV/label/type/size tests, cohort count/ID uniqueness, leakage assertions, age weighted-sampling invariants, state invalidation tests, CSV formula-injection checks and complete manual offline demo reproduction. Run `pytest` in pinned Python 3.11 and lightweight GitHub Actions **push/PR CI** on synthetic fixtures; routine CI must not download the UCI source. Record actual test outcomes and never equate a running UI with valid statistical results.

## 11. Minimum viable scope

The **approved full project MVP** is all 14 deliverables in SPEC §2, not merely a metric dashboard: three workflows; validation/privacy; four core summaries and ROC; shared-bin calibration; one subgroup; KS/TVD and missingness; log-odds stress; rule-based interpretation; aggregate CSV; reproducible fixed-model UCI source pipeline and demo files; independent tests/CI; documentation and a 5–10-minute video; clean local install. A narrower **first working path** is allowed during incremental construction, but is not the final acceptance target. Gate sequence is G0–G6 (§9).

## 12. Non-goals and deferred enhancements

No real-time inference, new interactive user-trained model, retraining, clinical workflow integration, protected-data processing assurances, regulatory validation, fairness certification, clinical pass/fail judgement, genuine drift monitoring, automatic alerts, survival/multiclass/regression tasks, or causal inference.

Deferred until all mandatory gates pass: bootstrap confidence intervals; calibration regression intercept/slope; average precision/PR/log-loss; PSI/Jensen–Shannon and extra drift statistics; significant-drift alerts; multi-subgroup grids; extra simulations; HTML/PDF reporting; new models/tuning; public hosting/packaging as discretionary technical enhancements; visual polish. The **instructor's separate deployment preference and fallback rules still apply** (SPEC §13).

## 13. Course deliverables and deadlines

**Checkpoint — November 23, 2026, 11:59 p.m. America/Detroit:** current real code must be on an instructor-accessible GitHub repository; the course Google Doc template must contain 5–10 steps with honest status, requested feedback (or `None`), and a video plan. Share with the instructor as Commenter and submit its URL to Canvas as **Website URL**. A working MVP/prototype is **not** required at checkpoint. See SPEC §13 and `project_checkpoint.html`.

**Final — December 17, 2026, 3:30 p.m. America/Detroit:** functional Track A app, repository/README/**LICENSE**, correct attributions, documented methods/reproducibility, tests, and a **5–10-minute presentation** with actual app screen demonstration and substantive explanation of the **required agentic coding workflow and its verification**. Submit GitHub, video and deployment URLs through Canvas. App deployment is encouraged/expected; if not deployed, README must explain why and document reproducible fresh-clone local execution. Video hosting may be public/unlisted YouTube or a suitable U-M-accessible MP4. `AI_USAGE.md` is optional, as are instructor-level CI and testing enrichments; **this approved SPEC nevertheless requires pytest/CI**.

Course source: `project_description.html`, `project_checkpoint.html`, `project_submission_guidelines.html`. The owner reports checkpoint submitted and feedback received; do not repeat it. Technical completion remains unverified. The revised PLAN targets a functioning core early, then remaining required work, preserving December 16 readiness and December 17 hard cutoff. A separate final report is not established as mandatory by the available PEPs; verify any newer course rubric.

## 14. Limitations, risks and dependencies

Principal risks are UCI retrieval and SHA provenance, legal attribution/redistribution, field timing/missingness, deterministic patient-level selection, preprocessing leakage, class/event semantic mismatches, degenerate calibration bins, precision effects in log-odds transforms, unreliable small subgroups, public-upload confidentiality, Streamlit stale-state behavior, and deadline capacity. Mitigations are explicit assertions and guards, staged tests, clear warnings, manifest-based regeneration, no clinical claims and optional-feature freeze. The user's original grilling dialogue, an exact document called *Fall 2026 Final Project Minimum Viable Products*, and a confirmed Nov 17-or-newer integrated plan were not directly available for this reconstruction. Their absence does not change SPEC's recorded commitments.

**Authoritative implementation reference:** complete revised `SPEC.md` v1.1 (original §§1–12, course-compliance §13 and post-checkpoint §14); do not promote this orientation document above it.
