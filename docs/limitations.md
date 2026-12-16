# Limitations

- Research and education only. Not clinical decision support, deployment
  clearance, fairness certification or a medical device.
- Historical (1999–2008) encounter data; the target is dataset-recorded
  readmission within 30 days, not complete follow-up.
- The demo model is a deliberately simple fixed baseline with modest
  discrimination; it was not tuned or recalibrated.
- Reference and original comparison are random patient-disjoint **internal**
  holdouts: not temporal, external or new-site validation.
- The age-enriched cohort is a constructed subset **overlapping** the original
  comparison; differences are not independent evidence, causal age effects or
  drift. The app gives bootstrap, Wilson and Wald (regression) intervals for each
  cohort and for evaluation-minus-reference differences when the cohorts are treated
  as independent; no contrast is formed between the original and age-enriched
  cohorts because they overlap, and the age-enriched cohort is constructed, not
  observed drift. There are no drift p-values, alerts or thresholds.
- Predictor availability at discharge rests on source descriptions;
  `number_diagnoses` was omitted for that reason (see `spec-deviations.md`).
- The cohort does not filter on discharge disposition. Of the 71,518 selected encounters,
  1,309 (1.83%) ended in death (codes 11, 19, 20, 21; none has a 30-day readmission
  recorded) and 547 (0.76%) in hospice discharge (codes 13, 14; 24 have one). Patients
  who died could not be readmitted, so the outcome prevalence, the fitted model and all
  demonstration metrics include them as non-events; the effect of removing them was not
  evaluated. (Verified 2026-12-16 from the pinned UCI archive and the pipeline's own
  selection; the model and demo files are unchanged.)
- Excluding race and gender from predictors does not establish fairness.
- Small subgroups are unstable even above the warning thresholds.
- Strict validation rejects files with any invalid required value.
- Uploads: CSV only, ≤ 25 MB and ≤ 100,000 rows. Session-only processing is not
  a guarantee of confidentiality or immediate deletion. Use public or synthetic
  data only. Category labels from uploaded files appear in tables and exports.
- Very high-cardinality subgroup columns are retained in full and can be slow.
- Bundled files are byte-reproducible in the pinned environment on the build
  machine; other CPU/BLAS builds could differ in the last floating-point digits.
- Intervals (bootstrap, Wilson, Wald) describe sampling variability only; they assume
  independent rows and do not cover dependence, model misspecification or temporal and
  external validity. Percentile bootstrap intervals can undercover with few events
  (see `docs/simulation/RESULTS.md`). Calibration slope and intercept are N/A for one
  outcome class, constant predictions, separation or fewer than 20 usable rows;
  predictions of exactly 0 or 1 are excluded from those fits and counted.
- Average precision depends on prevalence and is not comparable across cohorts with
  different prevalence without the prevalence baseline. Log-loss is not clipped and is
  N/A when infinite.
- Simulation results apply to the simulated scenarios only.
- Aggregate exports are not anonymous: a subgroup or calibration bin containing one row
  reveals that row's outcome and probability. Warnings flag small groups, but the
  guarantee is only "no row-level export"; upload public or synthetic data only.
