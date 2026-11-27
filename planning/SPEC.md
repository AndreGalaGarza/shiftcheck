# ShiftCheck — Implementation Specification

**Project:** BIOSTAT 615, Track A — Interactive Statistical Visualization Application  
**Status:** Post-checkpoint revision v1.1 / implementation not yet verified  
**Prepared:** October 26, 2026; revised November 27, 2026  
**Course checkpoint:** November 23, 2026 — submitted per owner; exact receipt/access and technical progress unverified  
**Final deliverable:** December 17, 2026, 3:30 p.m. (America/Detroit)  
**Platform:** Python 3.11, Streamlit, NumPy, pandas, SciPy, scikit-learn, Plotly, pytest, GitHub Actions  
**Source:** Original project description and 41 confirmed decisions; owner-approved November 27 post-checkpoint direction (INTERVIEW_DECISIONS.md §6). Original course requirements and newer verified instructor instructions take precedence.

> **Implementation instruction:** Build the flagship core first, then finish the required full MVP. Implement in stages with automated verification before moving on. Section 14 adds the independent utility evaluation and sequencing contract; no required item is removed. Do not invent requirements, present synthetic shifts as real deployment drift, claim clinical validation, or report tests as passing unless executed. Where a minor engineering detail is not specified, choose a simple documented default, test it, and do not silently broaden the project scope.

## 1. Product mission and non-goals

ShiftCheck is an **offline binary classification reliability-evaluation application**. It evaluates **existing** predicted probabilities on labeled or unlabeled datasets; it is not a model-building service. Its primary objective is to help users examine:

- **Discrimination:** ROC curve and AUROC where outcomes are observed and both classes occur.
- **Probability prediction quality and calibration:** Brier score, observed event rate, mean predicted risk, quantile-bin reliability diagrams, and calibration tables.
- **Subgroup performance:** metrics stratified by one user-selected categorical variable, with sample-size warnings.
- **Population differences:** numeric two-sample Kolmogorov–Smirnov (KS) statistics, categorical total variation distance (TVD), and descriptive comparisons.
- **Artificial stress testing:** monotonic log-odds distortion of predictions to illustrate that ranking performance can remain stable while calibration changes.

The primary audience is healthcare data scientists and hospital analytics researchers evaluating existing binary clinical prediction models. Their plausible practical need is to investigate probability reliability across changing patient populations and evaluation conditions, particularly when AUROC alone conceals calibration problems. SHIFTCheck offers an interactive, consistent-bin comparison and controlled probability stress test in one workflow; no unsupported claim that comparable tools do not exist is made. Secondary audiences include biostatisticians, ML engineers and students. See §14 for the two flagship use cases. Analyses are for research, education, and offline assessment; **not for individual clinical decisions, deployment clearance, healthcare-device use, real-time inference, automated retraining, or EHR integration**.

**Key interpretive distinctions:** AUROC is not calibration; Brier score is not solely a calibration metric; distribution shift is not direct proof of performance failure; random held-out cohorts are not independent external or temporal validation; artificial shifts do not simulate actual clinical deployment; lack of a protected attribute in the prediction features does not establish fairness.

## 2. Scope contract

### Required for full MVP / final submission (not the first working core)

1. Working single-page Streamlit app with guided setup and results tabs.
2. Three workflows: bundled diabetes example; single labeled uploaded CSV; reference and comparison uploaded CSVs (comparison may be fully unlabeled).
3. Strict validation with explicit column mappings, class mapping, useful error messages, limits, and no silent omission of invalid required data.
4. Core metrics: AUROC, Brier score, event prevalence, mean predicted probability, with interactive ROC plot when defined.
5. Reference-consistent quantile calibration tables and interactive reliability diagrams.
6. One categorical subgroup at a time with counts, event rates, valid metrics, and clear warnings.
7. Numeric/prediction KS, categorical TVD, missingness reporting, and descriptive distribution visualizations.
8. Reproducible log-odds distortion simulation on the selected **labeled evaluation cohort** (or standalone labeled data), leaving labels and reference untouched.
9. Deterministic descriptive interpretation snippets (no AI-generated narratives, clinical judgments, or reliability grades).
10. Downloadable **aggregate CSV** results with analysis settings, cohort/scenario identifiers, and warnings. No automatic record-level export.
11. Reproducible UCI offline data-preparation and fixed-model training script, with bundled analysis-ready demo CSVs.
12. Independent numerical tests, invalid-input tests, reproducibility checks, **pytest**, and lightweight **GitHub Actions CI**.
13. README, methodology, provenance, data dictionary, limitations, and a **5–10-minute recorded demonstration**.
14. Runs locally in Python 3.11 from pinned dependencies; clear instructions for install/test/launch/regenerate.

**Implementation priority:** Items 4–5 and 8, with essential items 1–3, 11–12 and privacy/state safeguards, form the first working core. Validate both use cases under §14 before implementing items 6–7 and completing items 9–10 and release. All 14 items remain required by this approved SPEC; the feedback does not waive course or proposal obligations. Omitting any required item, including subgroup/shift functionality, three workflows, required exports, documentation/testing or bundled UCI artifacts, requires explicit scope approval from the instructor and owner before claiming a revised complete final scope. The deployment exception in §13 is already documented; it is not a waiver of functionality.

### Deferred until all required acceptance gates pass

Bootstrap CIs (including cluster-aware extensions); calibration intercept and slope; calibration-in-the-large regression; average precision and PR curves; log-loss if schedule permits; PSI/Jensen–Shannon divergence; KS p-values or automated alerts; threshold-based reliability labels; expanded or additional shift scenarios; multiple subgroup variables simultaneously; formal HTML/PDF reports; public Streamlit Community Cloud deployment; installable distributable package; automated tuning or new model types; extra plotting polish.

**Priority among optional improvements:** Public deployment is a high-priority enhancement **after** MVP correctness, testing, documentation, and local reproducibility. No optional work may displace required deliverables.

## 3. Demonstration dataset and offline model pipeline

### 3.1 Source and prediction target

- Dataset: UCI **Diabetes 130-US Hospitals for Years 1999–2008**: <https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008> (DOI: <https://doi.org/10.24432/C5230J>).
- The source contains hospital **encounters**, possibly multiple per patient. Use source identifiers only in the offline preparation step to select one encounter per patient; do not use IDs as predictors.
- Define the positive class: `y_true = 1` when `readmitted == "<30"`; `y_true = 0` when `readmitted` is `">30"` or `"NO"`. Verify that all source outcome codes match these expected categories; reject other values.
- **Prediction time:** hospital discharge. Only use variables obtainable by discharge; verify source field definitions and document this assumption before model fitting. The model forecasts recorded inpatient readmission within 30 days after discharge, not any readmission ever.
- Do not assert that the dataset gives a reliable chronological order or represents current healthcare practice.

### 3.2 Selection and partitions

1. Load the source with explicit column types and normalize source missingness markers (for example, `?`) **before** model preprocessing; retain a data-quality/provenance summary.
2. Sort records by stable, documented source keys before random selection. Using a **seed-42** random generator, choose **one encounter uniformly at random per patient**. Selection must not depend on source row order, outcome, or future outcomes. Assert patient IDs unique in resulting rows.
3. Using a reproducible outcome-stratified split (seed 42), partition the selected patients into **60% model development, 20% reference evaluation, and 20% original comparison evaluation**. Partitions must be disjoint by patient and by observation. Verify counts and class representation; fail informatively if constraints cannot be met.
4. Fit all learned preprocessing and the logistic model **only on development data**. Apply the frozen pipeline to both held-out cohorts. No held-out data may be used for model fitting, preprocessing fitting, feature selection, tuning, or calibration fitting.
5. Export independently predicted probabilities for reference and original comparison; record actual cohort counts and observed prevalences.

### 3.3 Predictors, preprocessing, and classifier

| Role | UCI column | Processing |
|---|---|---|
| Predictor: age group | `age` | Normalize missing/unknown to `Unknown`; one-hot encode |
| Predictor: length of stay | `time_in_hospital` | Median imputation then standard scaling |
| Predictor: labs | `num_lab_procedures` | Median imputation then standard scaling |
| Predictor: procedures | `num_procedures` | Median imputation then standard scaling |
| Predictor: medications | `num_medications` | Median imputation then standard scaling |
| Predictor: prior outpatient visits | `number_outpatient` | Median imputation then standard scaling |
| Predictor: prior emergency visits | `number_emergency` | Median imputation then standard scaling |
| Predictor: prior inpatient visits | `number_inpatient` | Median imputation then standard scaling |
| Predictor: diagnoses count | `number_diagnoses` | Median imputation then standard scaling |
| Evaluation subgroup only | `race`, `gender` | Standardize source missing markers; **not** model predictors |

Use `ColumnTransformer` and scikit-learn `Pipeline`; categorical handling must tolerate previously unseen age groups without crashing. Numeric imputation medians, scaler parameters, and category mappings must be learned on development rows exclusively. Verify that each selected source predictor is meaningful and available at discharge. Never include `patient_nbr`, `encounter_id`, `readmitted`, any derived target, race, or gender as predictors.

Classifier: `sklearn.linear_model.LogisticRegression(penalty="l2", C=1.0, class_weight=None, max_iter=1000, random_state=42)` with a solver supporting L2 and documented/tested version-specific behavior. **No hyperparameter tuning, class reweighting, automatic probability recalibration, or selection of the best model on evaluation data.** Check for training convergence warnings rather than suppressing them. The goal is a transparent baseline, not state-of-the-art readmission prediction.

### 3.4 Artificial cohort — constructed age-composition shift

- Start **only** from the original held-out comparison cohort, and choose **50%** of its encounters, without replacement.
- Use **seed 42** and stable row ordering, with per-row sampling weights **3** if age interval is **60 or above**, otherwise **1**. Unrecognized or missing ages receive weight 1. Define/test UCI age-interval parsing explicitly; do not infer exact ages.
- Selection **must not use observed outcomes**. Preserve original predicted probabilities, outcomes, and feature values of selected encounters. No fabricated, duplicated, or edited patient records.
- Do **not** promise a particular final percentage aged 60+. Report actual sample counts, age composition, missing age fraction, and event prevalence.
- This artificial evaluation cohort **overlaps** the original comparison cohort by design; it is not an independent sample. State that difference prominently. It is a **constructed selection shift**, not genuine temporal drift or external validation.

### 3.5 Offline files and exact reproduction

Suggested outputs:

```text
data/demo_reference.csv
data/demo_comparison_original.csv
data/demo_comparison_age_shift.csv
```

Each exported file contains only **synthetic row IDs** (not source patient or encounter IDs), `y_true`, `y_prob`, `age`, `race`, `gender`, and the nine predictors above (with the age predictor not duplicated). Synthetic IDs should be deterministic and unique; they are **not evidence of formal anonymization**. Do not commit the original UCI files, raw personal identifiers, or fitted-pipeline training artifacts containing source identifiers.

Suggested command: `python scripts/build_demo.py [--source PATH]`. Download UCI data automatically by default, with a documented local-file fallback. Verify expected schema, row counts where applicable, and **a committed known SHA-256 checksum** of the canonical source artifact: merely computing and printing a new checksum is not sufficient verification. If the upstream file changes, stop and require a deliberate checksum/source revision; do not silently accept different input. Keep a manifest of source URL/DOI, fixed source checksum, preprocessing rules, selection/split seed, dependency versions, cohort sizes, model settings, exported file SHA-256 hashes, and code version. Test output equivalence with the pinned environment. Verify UCI terms/licensing and repository redistribution suitability before publication.

The **app must never train the demonstration model at runtime**; it loads bundled files without internet access.

## 4. Input contracts and validation

### 4.1 Supported user flows

| Mode | Required input | Allowed outcome-dependent analyses |
|---|---|---|
| Bundled demonstration | Reference + selected comparison scenario, both labeled | All MVP analyses |
| Standalone labeled upload | One CSV containing positive-class probabilities and binary outcomes | Performance, calibration, subgroups, stress test; no two-cohort shift |
| Reference + evaluation uploads | Reference labeled; evaluation labeled or explicitly **fully unlabeled** | Two-cohort shift always; evaluate each labeled cohort only |

In a feature-only distribution-shift comparison, the unlabeled evaluation file may lack predicted probabilities; predicted-probability KS and mean prediction are unavailable in that case. If unlabeled evaluation predictions exist and are valid, prediction-distribution summaries are permitted, but **no** observed-outcome performance/calibration metrics.

### 4.2 Column mapping

- For uploaded reference and evaluation data, choose **outcome and probability columns independently** for each file.
- Numeric `0`/`1` labels map directly. For any other two-valued labels, require the user to **explicitly choose** the positive event; never guess positive class from sorting or label names. If one class is absent, a known/mapped positive class must still be unambiguous; AUROC is unavailable, but Brier/event rate remain defined.
- Tell users probabilities must predict the **selected positive event**, and obtain a user declaration of consistent event meaning across cohorts; the app cannot infer semantic equivalence from numeric codes alone.
- For subgroup analysis, select one valid categorical column from the current dataset; in the demo suggest `age`, `race`, and `gender`. Never treat an unbinned continuous variable as a categorical subgroup automatically.
- For distribution shift, compare **only same-named, type-compatible** feature columns. Users must rename differently named features upstream. Exclude IDs, outcome columns, and all accidentally mapped prediction columns from generic feature lists; handle predicted probability shift in its explicit module.
- Allow optional identifier column selection in each file. Report repeated IDs within each dataset and nonmissing overlapping IDs across datasets as warnings, without joining, deduplicating, blocking, or deleting rows. ID overlap is meaningful only if both datasets share the same ID scheme. Do not display full sensitive identifiers in warnings or logs.

### 4.3 Missing and invalid values

- Strictly reject missing, `NaN`, infinite, nonnumeric, or out-of-`[0,1]` required prediction values; reject malformed or ambiguous outcome encodings; no silent deletion of invalid observations.
- For **labeled** performance analyses, outcome must be complete and binary, but a one-class dataset remains valid for Brier, prevalence, and mean predicted risk. AUROC and the ROC curve become **unavailable with reason**, not zero or 0.5.
- A comparison dataset may be **explicitly fully unlabeled**. Reject partially missing outcome labels in labeled mode. When no labels are supplied, disable outcome-dependent analyses. Required probability validation applies only when probabilities are being used for an analysis.
- Distribution-shift numeric features: compare **nonmissing finite values**, and **separately** show original denominators, nonmissing counts, missing counts and rates. Never silently ignore missingness; document exclusion from the KS calculation. If either cohort lacks nonmissing numeric values, return `unavailable` and an explanation.
- Categorical feature shift: count missing values as a distinct `Missing` category; combine all represented categories from both cohorts when computing TVD. Distinguish missing markers from legitimate values; normalize ambiguous placeholders carefully.
- Subgroups: map missing/unknown to explicit `Unknown/Missing` category (or consistently documented canonical value). Keep them in metrics and counts. Never silently drop these rows.
- Invalid CSV, duplicate column names, missing required columns, unsupported encodings, invalid types, or limit violations should produce concise actionable errors. Keep messages free of record-level sensitive data.

### 4.4 Resource and privacy limits

- Accept **CSV only**, at most **25 MB per file** and **100,000 rows per dataset**, both locally and in public hosting. Check bytes before parsing and row count before heavy computation; set a Streamlit upload-size configuration consistent with the policy. Reject, do not truncate, oversized datasets.
- Compute all reported metrics from **all valid eligible rows**, not chart samples. Cap/downsample **visualization data only**, clearly labeling if sampled/aggregated. Keep tables paginated or bounded as appropriate.
- Show prominent warnings against uploading **confidential, identifiable, or protected health data**. Public deployment must not be represented as suitable for sensitive clinical data.
- Uploaded records/results live only in the user's **Streamlit session state**; no app-managed disk persistence, external DB, record logging, or global cache of uploaded inputs or derived outputs. Cache **only bundled demonstration files** if desired. Invalidate stale results whenever file content, schema mapping, analysis settings, or selected demo scenario changes.
- Session-scoped memory is **not a guarantee of immediate deletion or confidentiality**; acknowledge third-party hosting limitations.
- Aggregate CSV exports must protect against spreadsheet formula injection if string labels/settings begin with dangerous formula prefixes (`=`, `+`, `-`, `@`); preserve intended labels while making exports safe to open.

## 5. Statistical definitions and required behavior

### 5.1 Core metrics (labeled cohorts only)

- `n`, positive events, nonevents, observed prevalence `mean(y)`, mean predicted risk `mean(p)`.
- **Brier score:** `mean((p - y)**2)` implemented with NumPy; no logit clipping. Range `[0,1]` for valid inputs. Compare against a hand-computed example and `sklearn.metrics.brier_score_loss` in tests.
- **AUROC:** `sklearn.metrics.roc_auc_score`; only when both outcome classes are present. ROC curves from `sklearn.metrics.roc_curve`; include diagonal reference and descriptive axes. Ties are handled according to sklearn conventions. A one-class subset suppresses AUROC and ROC with an explanatory warning.
- Optional log loss is **not** an MVP acceptance dependency.

### 5.2 Calibration

- Default **10 quantile bins**, user-adjustable through a bounded control (e.g., 2–20); treat this range as an engineering default, not a separately approved project decision.
- For two-cohort comparisons, build **quantile boundaries from reference predicted probabilities only**; use those identical probability boundaries for the current comparison cohort. For standalone evaluations, use quantiles of the one labeled cohort.
- Support valid probabilities across the **entire [0,1] domain**, even if evaluation predictions fall outside the reference sample's observed range. Collapse coincident quantile boundaries due to tied predictions; report the **effective** number of bins, which may be below the request. Do not arbitrarily split tied prediction values to satisfy a count.
- For each occupied bin return interval bounds, `n`, mean prediction, event count, and observed event frequency; empty bins are not plotted as defined points and should be accounted for in the UI. Counts across bins **must total eligible observations**.
- Plot `x=mean_predicted`, `y=observed_event_rate`, with diagonal `y=x`, cohort legend, counts in hover/table, and a caution that binning and sample size affect interpretation.
- Show **overall** mean predicted risk vs observed prevalence alongside this plot, without claiming aggregate agreement implies full calibration.

### 5.3 Subgroups

- One selected categorical variable at a time. In demo offer age, race, gender. Allow arbitrary well-formed categorical user columns except mapped IDs/targets/predictions.
- For **each** subgroup report `n`, number of events, nonevents, event prevalence, mean predicted risk, Brier, AUROC if defined; when comparing two cohorts keep cohort identity explicit.
- Warn on **`n < 30` OR `events < 5` OR `nonevents < 5`**. These are **heuristic interpretation warnings**, not precision guarantees. If one class, AUROC unavailable even though Brier is valid.
- When more than **20** categories exist, warn but retain all groups. Provide a sortable complete table and user-selectable categories for charts; never automatically collapse rare groups. Sum of all subgroup `n` values must equal cohort size including `Unknown/Missing`.

### 5.4 Distribution shift

- **Numeric fields and predicted probabilities:** two-sample KS statistic (`scipy.stats.ks_2samp(...).statistic`). No KS p-values required. Include means/medians (and helpful quantiles), nonmissing counts, missing rates, and distribution/ECDF/histogram plots. Interpret KS as a **descriptive magnitude**, not clinical harm.
- **Categorical fields:** TVD = `0.5 * sum_c(abs(prop_ref[c] - prop_eval[c]))`, over the union of categories, including `Missing`; implement in NumPy/pandas and verify hand examples. Include frequency/proportion comparison plots.
- If a feature's types are incompatible, return a validation message; do not silently coerce a categorical feature to numeric or vice versa. Avoid auto testing and automated pass/fail thresholds.
- Descriptive differences may be shown without implied independence, significance, or causal effects.

### 5.5 Probability-distortion simulation

For labeled **selected comparison** data (or standalone labeled data), with reference unchanged, compute:

```text
p* = expit(a + b * logit(p))    where b > 0
```

Provide sliders for intercept shift `a` and positive scale `b`, default `(a=0, b=1)` (choose bounded, documented engineering ranges that keep the UI usable). Keep observed `y` and all feature values unchanged. Use numerically stable `scipy.special.expit`, `log`, and `log1p`. Treat exact probability endpoints **0 and 1** explicitly, preserving them under a strictly increasing extended-logit transformation; avoid clipping merely to compute Brier/AUROC or changing identity endpoints. A finite precision implementation may introduce ties and minor apparent AUROC differences; warn if observed instead of promising strict bitwise invariance.

Display original vs distorted AUROC, Brier, mean predicted risk, and calibration plot/table using the same reference-derived edges (standalone: original undistorted cohort edges); do not re-bin from transformed predictions. Report deltas descriptively; a transformation can improve, worsen or leave Brier/calibration unchanged. Clearly distinguish numerical ties from true ranking changes. Clearly label **ARTIFICIAL PROBABILITY TRANSFORMATION**. Test identity `(0,1)` and rank preservation for distinct interior probabilities and `b>0`. If outcomes are unavailable, disable the simulation with an explanation.

### 5.6 Deterministic descriptions and missing metrics

Compute user-facing, **rule-based** descriptions from statistics, such as direction of mean risk versus observed prevalence, whether the comparison has higher observed prevalence, unavailable AUROC causes, and observed shift in feature distribution. Avoid assigning labels like `Safe`, `Unreliable`, `Stable`, `Pass`, `Fail`, and avoid claiming fairness, causation, or deployment suitability. Do not introduce invented numerical thresholds for drift or metric differences.

All statistical functions should return structured values plus **warnings/reasons for undefined metrics** rather than misleading sentinel values or unhandled exceptions. Format unavailable results in Streamlit as `N/A — reason`, never as a valid numeric zero.

## 6. App UX contract

### 6.1 Single-page workflow

1. Landing explanation and privacy warning.
2. Mode selector: built-in demonstration / standalone labeled upload / two-dataset comparison.
3. For demo: load reference + **original comparison** by default; selector switches comparison to **artificial age shift**. Show explicit label and cohort construction note. All tabs/exported results update or become stale until re-run.
4. For uploads: CSV previews and counts, independent outcome/probability mapping per cohort, explicit binary label mapping as needed, optional ID mapping, subgroup selection, compatible feature selection.
5. Configure calibration bins, distribution features, subgroup category plot filters, and stress parameters; trigger **Run Evaluation** to compute/update metrics from validated data. Changing any relevant input invalidates prior computed output, so old results are never presented as current.
6. Tabs: **Performance**, **Calibration**, **Subgroups**, **Distribution Shift**, **Stress Testing**, **Downloads**. Tabs unavailable due to mode/labels should explain why, not throw.
7. Show explanatory text and contextual warnings adjacent to metrics/plots. Display reference and comparison values consistently; no misleading precision or implied pass/fail criteria.

### 6.2 Reporting

Provide downloadable CSVs (one per logical rectangular table is acceptable): overall metrics; calibration bin results; subgroup table; numeric/categorical shift summaries; deterministic narrative codes or warnings/settings manifest. CSV metadata must identify mode, **selected scenario**, date or analysis run ID, cohort row counts, column mappings, positive event definition, calibration bin choice/effective bins, statistical methods, unavailable metrics, and **simulated vs actual** results. Do not automatically export row-level predictions or IDs. Formatted HTML/PDF reports are optional, not a release gate.

### 6.3 Privacy and accuracy UX

Prominently show: "For public or synthetic data only. Do not upload identifiable, sensitive, or confidential clinical records. This is a research/education tool, not a clinical decision support system." Explain that public hosting is a third-party environment and session storage is not guaranteed secret or instantly deleted.

## 7. Code organization and interfaces

Use ordinary Python modules so computational logic is independent of Streamlit; avoid unnecessary framework abstraction. Suggested structure:

```text
shiftcheck/
  app.py
  requirements.txt
  .streamlit/config.toml
  .gitignore
  README.md
  SPEC.md
  shiftcheck/
    __init__.py
    validation.py
    metrics.py
    calibration.py
    subgroup.py
    shift.py
    simulation.py
    interpretation.py
    exports.py
    demo.py
  scripts/
    build_demo.py
  data/
    demo_reference.csv
    demo_comparison_original.csv
    demo_comparison_age_shift.csv
    demo_manifest.json
  tests/
    conftest.py
    test_validation.py
    test_metrics.py
    test_calibration.py
    test_subgroup.py
    test_shift.py
    test_simulation.py
    test_interpretation.py
    test_exports.py
    test_demo_pipeline.py
  docs/
    methodology.md
    data_dictionary.md
    limitations.md
    reproduction.md
  .github/workflows/tests.yml
```

These are **suggested** filenames; developers may simplify while preserving public functionality, tests, and separation of concerns. Do not introduce a database or a remote inference API.

Suggested pure/stateless function responsibilities:

```python
validate_dataset(...) -> ValidationResult
compute_performance_metrics(y_true, y_prob) -> MetricResult
make_calibration_edges(reference_prob, n_bins) -> CalibrationEdges
compute_calibration_table(y_true, y_prob, edges) -> pd.DataFrame
compute_subgroup_metrics(df, group_col, outcome_col, prob_col) -> pd.DataFrame
compute_numeric_shift(reference_values, evaluation_values) -> ShiftResult
compute_categorical_shift(reference_values, evaluation_values) -> ShiftResult
distort_probabilities(y_prob, intercept_shift=0.0, scale=1.0) -> np.ndarray
build_descriptive_findings(analysis_results) -> list[str]
export_aggregate_tables(analysis_results, settings) -> dict[str, bytes]
```

Agree on serializable, typed return schemas with metric `value`, `status`, `reason`, `n`, and warnings where applicable. Make every function deterministic given the same inputs and random seed. No Streamlit calls inside math functions.

## 8. Tests and acceptance criteria

### 8.1 Numerical correctness and boundary tests

**Validation:** reject out-of-range negative/>1 probabilities, `NaN`/`Inf`, missing labels/predictions, unexpected label categories, inappropriate partial labeling, malformed CSV, incompatible feature types, oversized bytes/rows; accept entirely unlabeled evaluation mode. Check explicit event mapping and no silent deletion. Verify overlapping/duplicate IDs warn without record removal.

**Metrics:** perfect binary predictions have Brier 0; confidently wrong predictions yield large Brier; hand-computed Brier equals NumPy result; AUROC equals manually checked small example and sklearn; one-class outcome returns AUROC unavailable while preserving valid Brier/prevalence.

**Calibration:** every eligible row belongs to exactly one bin, including boundaries 0/1 and comparison predictions beyond reference observed extremes; reference and comparison share exactly the same bin edges; repeated probabilities lower the effective bins without splitting ties; bin counts sum to eligible `n`; empty bins do not create invalid plotted points.

**Subgroups:** all categories, including missing/unknown, retained; subgroup counts sum to full `n`; warnings triggered by `n<30`, events<5 or nonevents<5; one-class subgroup AUROC unavailable; >20 categories warns but does not drop or merge groups.

**Shift:** identical categorical distributions have TVD 0; known category example yields exact TVD; KS returns 0 for identical numeric arrays and a known nonzero result for different arrays; missing counts/rates are correct and numeric calculations use only explicitly counted finite/nonmissing rows; empty nonmissing numeric data mark KS unavailable.

**Simulation:** `(a,b)=(0,1)` returns original predictions within numerical tolerance, including endpoints; any chosen `b>0` preserves rank for distinct interior values subject to representation; reject `b<=0`; original labels and reference predictions never change; metrics recomputed on the transformed probabilities.

**Reporting:** exports exclude row-level patient data; include scenario and provenance/settings; protect strings that Excel might evaluate as formulas; unavailable values are identified and not misrepresented as zeros.

**Demo preprocessing:** one encounter per patient; deterministic selection after source row shuffle; 60/20/20 outcome-stratified patient-disjoint partitions; development-only imputation/scaling/encoding; exact target mapping; neither IDs nor race/gender in predictors; no postdischarge data leakage; training convergence evaluated; same canonical input produces expected demo hash manifest; age-shift cohort is a no-replacement subset of original comparison, with age-weight logic 3:1 and unchanged y/p; test statistical characteristics without assuming a fixed realized 60+ proportion.

**State/privacy:** uploaded results not cached globally, no written upload contents or record logs; a changed file/mapping/scenario/settings cannot display previously computed results as if current; upload limits checked; all mode-dependent tabs fail gracefully.

### 8.2 CI policy

Run `python -m pytest -q` on GitHub Actions **pushes and pull requests** using Python 3.11 and pinned requirements. Routine CI uses **small, deterministic synthetic fixtures**; it must not download the UCI source or require network access beyond normal dependency installation. Include a lightweight import/syntax or Streamlit smoke test. The full offline dataset-regeneration test is a separately documented/manual reproducibility check, not mandatory on each CI execution.

### 8.3 Definition of done

A feature is **done** only when (1) behavior matches the input/output contract; (2) numerical outputs agree with an independent hand example/library or invariant; (3) negative/edge cases are covered; (4) warnings and UI behavior are tested; (5) docs explain assumptions and limits; (6) relevant CI tests pass. The final MVP additionally requires a clean local launch following README commands, a complete example walkthrough, reproducible demo artifacts, source/limits documentation, an accessible 5–10-minute recording, and a green CI run. **No untested optional feature counts toward MVP completion.**

## 9. Implementation phases and acceptance gates

Gate IDs and contents are retained; implementation priority is G0, G1 validation slice/G2, G3, G5, completed G1 demo branch, §14 core and utility check, G4, then G6. G1 source work begins early and may close before G3/G5 if ready. Synthetic fixtures permit G2/G3/G5 development before full G1 closure; they do not replace the required UCI demo. G6 requires all original gates plus §14 utility evidence.

| Gate | Required work | Acceptance before advancing |
|---|---|---|
| **G0 — Repository and contracts** | Python 3.11 environment, pinned dependency file, module scaffold, CI skeleton, privacy text, type/return schemas | Fresh install + imports work; test workflow starts; documented project scope |
| **G1 — Demo preparation + validation** | UCI retrieval with pinned source verification/manual fallback, selection, partitions, fixed logistic model, three bundled CSVs, upload parsing, mapping, strict validation | Deterministic patient-unique exports; no leakage; validated synthetic fixtures; upload/invalid-input tests pass |
| **G2 — Core performance** | Counts, prevalence, mean predicted risk, Brier, AUROC, interactive ROC | Hand examples and sklearn comparisons pass; one-class cases handled cleanly |
| **G3 — Calibration** | Reference-defined quantile bins, two-cohort reliability diagrams and tables | Ties/endpoints/out-of-range evaluated; bin counts reconcile; coherent comparison graphics |
| **G5 — Simulation** | Interactive log-odds distortion, identity and rank tests, original-vs-transformed comparisons | Labels/reference unchanged; endpoint-safe implementation; simulation clearly marked |
| **G4 — Subgroups + distribution** | One subgroup variable, warnings, full sortable table, KS/TVD, missingness and plots | Small/unlabeled/unknown/high-cardinality edge cases pass; no significance claims |
| **G6 — Integration + release** | Guided tabs, invalidation, deterministic summaries, aggregate CSV export, docs, CI, presentation | All local tests + CI green; full example works; privacy/limitations visible; reproducible installation/recording |

**Checkpoint — November 23, 2026 (historical):** The earlier G0–G2/preliminary G3 target was aspirational, not a course requirement. Owner reports checkpoint submitted and instructor feedback received; exact receipt, permissions and actual technical completion remain unverified. Reconcile once in T001/T004; do not repeat the checkpoint.

**Final submission — December 17, 2026, 3:30 p.m.:** G0–G6 complete, §14 utility evidence retained, tests and docs, GitHub repository, presentation, and working locally reproducible app. Defer optional enhancements if any acceptance gate remains incomplete.

## 10. Developer workflow and verification discipline

For each gate: (a) propose a brief implementation plan; (b) write code/tests in small units; (c) execute targeted tests; (d) inspect failures; (e) run the full applicable test suite; (f) document changes, residual risks, and how results were independently verified; (g) only then proceed. Do not interpret "code runs" or "AI agent says fixed" as correctness. Note runtime, time/space considerations, precision issues, and privacy consequences for key statistics. Where reasonable, keep NumPy operations vectorized and avoid quadratic pairwise AUROC implementations.

**Do not claim** tests ran, demo artifacts were reproduced, source licensing was verified, or app deployed unless evidence exists. Keep unverified external source assumptions as verification items, not facts.

## 11. Key known limitations and open verification items

- **Historical data** may not represent modern care; target is dataset-recorded readmission, not comprehensive patient follow-up.
- The random reference/comparison split is **internal holdout**, not temporal drift, new-site validation, or external clinical validation.
- The artificial age-shift cohort is a selected **subset** of the original comparison cohort and therefore overlaps it, unlike the model-development/reference cohorts.
- No confidence intervals in MVP; subgroup estimates may be unstable even above chosen warning thresholds.
- KS/TVD describe different distributional aspects and **do not** establish model harm, fairness, causality, or deployment readiness.
- Strict required-data rejection may make some real-world uploads unavailable; missing-feature comparisons have explicit limited denominators.
- Public Streamlit upload warnings and session-only processing do **not** certify secure handling of PHI.
- Verify UCI source format, source-artifact hash, license/redistribution constraints, availability/timing of each nine predictor fields, and data documentation **before** distributing demonstration exports.
- Check any additional current Canvas project instructions/rubric against this spec. The project summary/syllabus available here establish Track A and the 5–10-minute recording, but separate grading criteria may add requirements.

## 12. Confirmed decision register (1–41)

| # | Decision |
|---|---|
| 1 | Precompute bundled UCI predictions; offline reproducible training script |
| 2 | Exactly one encounter per patient |
| 3 | Select encounter uniformly at random, seed 42, stable source-independent order |
| 4 | Outcome-stratified 60/20/20 development/reference/comparison split |
| 5 | Predict 30-day readmission risk at hospital discharge |
| 6 | Age is a model predictor; race/gender only for subgroup analysis |
| 7 | Predefined nine age/clinical/utilization predictors |
| 8 | Development-fitted numeric median imputation; missing age = Unknown |
| 9 | One-hot encode age; standardize numeric predictors using development fit |
| 10 | Fixed L2 logistic regression, C=1, class_weight=None, max_iter=1000, no tuning |
| 11 | Reference-defined quantile calibration boundaries shared across cohorts |
| 12 | Bootstrap confidence intervals optional after MVP |
| 13 | Valid subgroup metrics retained, warnings when n<30 or event/nonevent count<5; AUROC N/A for one class |
| 14 | Strict required-input validation; fully unlabeled comparison allowed; no silent row drops |
| 15 | Explicit shift missingness; nonmissing numeric comparisons; categorical Missing group |
| 16 | Descriptive KS (numeric/probabilities) + TVD (categorical); no p-values/alerts |
| 17 | Calibration regression intercept/slope optional after MVP |
| 18 | Distort selected labeled evaluation predictions; reference/labels fixed |
| 19 | Aggregate CSV download required; HTML report optional |
| 20 | Local reproducibility required; public hosting high-priority optional |
| 21 | Custom NumPy/pandas stats plus sklearn AUROC/ROC and SciPy KS |
| 22 | Single-page guided Streamlit setup, Run Evaluation, result tabs |
| 23 | Independent outcome/probability mappings; same-named compatible shift features |
| 24 | Optional ID mapping; duplicate/overlap warnings; no automatic deletion |
| 25 | Additional explicitly artificial distribution-shift cohort |
| 26 | Artificial cohort enriched for patients >=60 years |
| 27 | Without-replacement 50% selection, 3x weights for >=60, seed 42 |
| 28 | Switch between original and artificial comparison; original default |
| 29 | Accept 0/1; explicit positive-label mapping for other binary encodings |
| 30 | Unknown/missing values retained as a separate subgroup with valid metrics |
| 31 | One arbitrary valid categorical subgroup variable at a time |
| 32 | Warn above 20 subgroup categories; retain all, sortable table, chart selection |
| 33 | Deterministic descriptive summaries; no AI narratives or reliability grades |
| 34 | CSV uploads locally/publicly, explicit privacy warnings, no intended persistence/logging |
| 35 | Upload/results session-scoped; global cache only bundled demo; stale results invalidated |
| 36 | Bundle minimal analysis-ready predictions/outcomes/subgroups/features with synthetic IDs; no raw UCI in repo |
| 37 | Automated UCI download, integrity checking, manual fallback, seed/version/hash manifest |
| 38 | pytest plus small-fixture GitHub Actions CI on pushes/PRs |
| 39 | Python 3.11, standard venv, pinned requirements.txt |
| 40 | Maximum 25 MB and 100,000 rows per uploaded CSV |
| 41 | Strict MVP-first development with stage-specific acceptance gates |

---

**Use this specification as the implementation source of truth.** If a proposed change conflicts with a confirmed decision or expands the MVP, flag it for the project owner rather than making the change silently. Never omit validation and edge cases to gain time for optional features.

## 13. Mandatory BIOSTAT 615 course-submission addendum — November 20, 2026

**Authority and compatibility:** This section incorporates course requirements verified against the supplied `project_checkpoint.html`, `project_description.html`, and `project_submission_guidelines.html`. It supplements delivery/acceptance requirements only; it does **not** replace §§1–12, alter the 41 confirmed decisions, add statistical features, or convert optional public deployment into a mandatory expansion of the approved technical MVP. If Canvas publishes newer instructions, follow those.

### 13.1 Checkpoint: Monday, November 23, 2026, 11:59 p.m. America/Detroit

- Push **current, actually existing code** to an instructor-accessible GitHub repository. Public is the default. If private, add GitHub user `hyunminkang` as collaborator and state the reason in the checkpoint Google Doc's optional comments section; finalize any special sharing arrangement with the instructor by this checkpoint.
- Make a copy of the course's checkpoint Google Doc template; provide its header (name/uniqname, project title, Track A, repository URL), **5–10 project steps** marked `Working`, `Not working` (with reason), or `Not started`; **feedback requested** (or `None`); and a **video plan** (hosting, target minutes, and presentation style). Share the Doc with `hmkang@umich.edu` as **Commenter**.
- Submit the Google Doc URL to the Canvas checkpoint assignment as a **Website URL**, and verify the repository and Doc can be opened by the instructor. The checkpoint is graded on current code and honest documentation, **not** on the amount of implementation completed. The earlier G0–G2/preliminary-G3 target remains aspirational, not an instructor-mandated checkpoint gate.

### 13.2 Final: Thursday, December 17, 2026, 3:30 p.m. America/Detroit

- Submit via Canvas **three URLs**: repository, 5–10-minute video, and deployed Track A app URL. If the app is not deployed, the final guideline expressly permits a documented exception: the README must explain **why** and supply fully working fresh-clone local install/run instructions; do not invent a deployed link or present nondeployment as equivalent to the preferred deployed deliverable. Check Canvas handling of the third URL if relying on this exception.
- Repository must contain a **`LICENSE` file** for original project code; a real commit history; working code; pinned dependencies; and a README describing purpose/audience, methods and references, app use, verification, third-party credits/license compliance, and deployment status/local reproduction. Repo is normally public; any private alternative must have been agreed with the instructor by the checkpoint. No credentials or private records in repository or history.
- **Use an agentic coding tool** during implementation (a CLI/IDE agent able to read, edit, and run the repository); chat-only copy/paste does not meet the course requirement. Verify and understand its output. An `AI_USAGE.md` or development tutorial is **optional**, not a required submitted file; preserving credible examples of agent use/testing is recommended to support the required video explanation.
- The 5–10-minute video must show the **working application in an actual screen demonstration**, explain the **agentic development workflow and at least one concrete verification/failure lesson**, and discuss limitations. A public/unlisted YouTube link or U-M-accessible shared MP4 is supported; verify link access, audible narration, and captions. Video/repository links may be shared with classmates.
- Automated `pytest` and GitHub Actions CI remain **required by this approved project SPEC** even though the instructor's general final guidelines describe automated tests and CI as optional enrichment across the class. Keep the stronger approved project commitment.

### 13.3 Additional course acceptance checks

| ID | Required verifiable outcome | Source |
|---|---|---|
| COURSE-01 | Before checkpoint cutoff: GitHub current code accessible; Google Doc with steps/status, feedback, and video plan shared as Commenter; Doc URL submitted in Canvas Website URL field | `project_checkpoint.html` |
| COURSE-02 | Agentic repo-aware coding tool used during implementation; author independently tests and understands generated computations | `project_description.html`; `project_submission_guidelines.html` |
| COURSE-03 | Final repository has `LICENSE`, realistic history, documented source credits, and clean-clone install/run instructions | `project_submission_guidelines.html` |
| COURSE-04 | Deployment URL works publicly, **or** README documents why undeployed and verifies the fresh-clone local fallback; never imply deployment when absent | `project_submission_guidelines.html` |
| COURSE-05 | Final Canvas includes repository/video/deployment-link handling; 5–10-minute video has a real app screen demonstration and agentic-workflow/verification discussion; URLs and permissions checked | `project_submission_guidelines.html` |

### 13.4 Minimal change log (November 20, 2026)

| Location | Change | Why essential |
|---|---|---|
| **New §13** (append-only; original §§1–12 unchanged) | Specify actual checkpoint cutoff, Google Doc format, permissions, Canvas Website URL submission, and non-MVP checkpoint grading | The original §9 stated only a technical checkpoint target; the official checkpoint specifies additional mandatory deliverables |
| **New §13** | Add repository `LICENSE`, required agentic coding, final link submission rules, and video content/permissions | These instructor-mandated acceptance conditions were omitted or underspecified in §2, §8, and §9 |
| **New §13** | Describe instructor's expected deployed app and explicit documented no-deployment fallback | Avoid interpreting the approved decision to make hosting optional as an exemption from the instructor's deployment/README submission policy |

**Historical baseline preservation:** The November 20 addendum did not change the statistical architecture, non-goals, G0–G6 gates or decisions 1–41. November 27 adds §14 and reprioritizes execution, not methods or required final scope. `SPEC_AUDIT.md` historically supplied traceability aliases; PLAN §6 reproduces them, so its absence is not a coding blocker.


## 14. Post-checkpoint flagship core and independent utility evaluation (November 27, 2026)

### 14.1 Intended analytical tasks and core acceptance

- **Use case U1 — comparative calibration monitoring:** a healthcare data scientist uses the frozen readmission model's reference cohort and deliberately age-enriched evaluation cohort to investigate whether probability calibration differs. Display shared reference-derived bin boundaries, reliability plots, per-bin counts/means/events/rates, effective bin count, overall prevalence/mean risk, Brier and AUROC/ROC where defined. The original comparison remains the default; switch to constructed age enrichment explicitly. Report actual age composition/counts/prevalence from the manifest or verified aggregate calculation. Do not imply the comparison is temporal/external validation, a clinical deployment failure, a causal age effect or statistically significant change. The age cohort is a subset of the original comparison; reference and original comparison are patient-disjoint. Similar/no material observed differences are valid findings.
- **Use case U2 — interactive probability stress testing:** on the selected labeled evaluation cohort (or standalone labeled data), manipulate intercept `a` and positive scale `b` in §5.5 while preserving labels, features, reference and original predictions. Show original and transformed Brier, AUROC, mean risk and shared-bin calibration together; identify the settings and artificial nature. Ranking and AUROC are mathematically invariant for a strictly increasing transformation in exact arithmetic; floating-point ties can change measured AUROC. Do not promise worse calibration/Brier or guarantee invariant finite-precision AUROC.

**First working core milestone (not final MVP):** validated essential input modes and privacy/state controls, core metrics and ROC, U1 and U2 with their independent fixture tests, verified bundled UCI pipeline and both demo scenarios, no runtime fitting. At T032 demonstrate these paths locally; unfinished supporting tabs must be visibly not implemented, not falsely presented as successful or confused with mode-specific N/A. T041 verifies this core and completes the utility evaluation before T017–T021, T024–T025. Supporting work remains required. A blocked UCI branch allows fixture-only development but not a passed core/utility gate; do not call a synthetic substitute a UCI demonstration.

### 14.2 Prespecified independent scenario-based utility evaluation

The sole student owner executes the following small task set in the running app using the bundled UCI data, deterministic controls and existing synthetic tests. Claude Code may prepare and run technical checks, but the owner personally checks outputs and executes the UI tasks. No recruitment, interviews, surveys, observation of others, feedback solicitation, peer/external usability review or human-subjects study. This is technical validation and scenario-based utility evidence, not clinical validation or evidence of actual user adoption, user satisfaction, or comparative superiority over other tools.

| Task | Procedure (fixed before implementation) | Acceptance and expected evidence (not results) |
|---|---|---|
| U-N (numerical) | Reuse §8.1 hand fixtures; on reference, original and age-enriched exports independently calculate counts, mean risk, prevalence, Brier via sklearn `brier_score_loss`, AUROC via `roc_auc_score` when defined. Independently derive 10-bin reference quantiles using NumPy and the documented boundary/tie rule, then assign rows and compute bin aggregates using direct arithmetic, not the app functions. Compare with visible values and underlying unrounded aggregates. | Counts/edges/assignments and undefined reasons reconcile; floating statistics within absolute `1e-12` (display rounded to its documented precision); discrepancies beyond tolerance investigated, not rounded away. Retain aggregate expected/observed differences, settings, test commands/results. |
| U-C (cohort comparison) | Launch locally, choose bundled original comparison at default 10 requested bins and Run Evaluation; record reference and comparison summaries. Switch to constructed age-enriched comparison, verify old results invalidated, rerun. Inspect the same reference bins and plot/table, overall metrics and realized age composition; record one evidence-based comparison, including no clear difference if that is observed. | Both runs succeed; reference summaries/edges unchanged, bin counts equal cohort n, Brier/AUROC and calibration distinguish concepts, actual age enrichment described without assuming direction or statistical significance; cohort labels and overlap clear. Retain aggregate tables/plot screenshot and a brief observation/limitation. |
| U-S (stress) | On the same labeled age-enriched evaluation cohort and 10 requested bins, run identity `(a,b)=(0,1)`, then fixed nonidentity `(-1,1)` and `(0,2)` separately from the original probabilities. Record original/transformed metrics/deltas, calibration, controls and warning if ties change. Independently compute transformation (direct stable log-odds/expit on original p with endpoints preserved), Brier, AUROC and bin aggregates; inspect rank/ties and unchanged reference/y/features. | Identity agrees within `1e-12`, exact endpoints fixed; nonidentity values and metrics match independent checks within `1e-12`; no order reversal, and AUROC agrees within `1e-12` when ties unchanged. If ties change, reconcile measured AUROC against independent calculation and explain; never hide discrepancy. Record actual direction of change, including improvement or no change. Retain aggregate original/transformed results, screenshots and test output. |
| U-F (functional workflow) | Owner executes U-C/U-S as task-based checks: load and run both scenarios; switch/rerun and identify calibration difference or lack thereof; apply both stress settings, reset identity, and inspect N/A/stale states (use a tiny unlabeled fixture to confirm stress is disabled). Use existing manual smoke checks instead of a new testing system. | Each step recorded `PASS`, `FAIL`, `LIMITED`, or `NOT RUN`, with brief reason and evidence pointer. Success means app supports the analytical task with correct, understandable scenario/metric labels, not that a desired empirical result appears. Fix material defects and rerun affected tasks before claiming core validated. |

Use one short evidence table in existing docs/README or test notes: task, run/commit and data-manifest hash, settings, expected/observed aggregate or evidence path, status, limitation/fix and rerun. Keep screenshots/aggregate outputs and actual test logs only as needed for README, any required final report or other course documentation, and video. No uploaded or source identifiers/row-level exports, no fabricated result, no extra study infrastructure. All outcomes initially **NOT RUN**. No performance-improvement or minimum metric-difference threshold; genuine null findings are valid. If source verification or a critical correctness defect blocks evaluation, record the blocker and resolve or explicitly seek instructor-approved scope deviation; a partial demo is not a passed gate.

### 14.3 Release and change control

T041 is the only new task ID; it consolidates existing V2/V3/V6/V7 checks with the owner walkthrough. Reuse evidence in T034, T035 and T039; rerun affected utility tasks after any material change and confirm the demonstrated version matches the final tested commit. Preserve all 14 §2 commitments, D1–D41, G0–G6 and COURSE-01–05. Instructor feedback recommends prioritization and clearer utility; it does not explicitly authorize deleting requirements. Only the already-deferred enhancements in §2 can be omitted without a new scope decision; hosting follows the existing §13 exception. A final report is not established as a separate mandatory deliverable by the five supplied PEPs; verify any newer rubric, use evidence for report if required, and do not invent an obligation. The owner conducts all testing independently, including signed-out/private-window URL access checks; mandatory course submission and instructor access are not external usability research.
