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
  drift. No significance testing or confidence intervals are provided.
- Predictor availability at discharge rests on source descriptions;
  `number_diagnoses` was omitted for that reason (see `spec-deviations.md`).
- Excluding race and gender from predictors does not establish fairness.
- Small subgroups are unstable even above the warning thresholds.
- Strict validation rejects files with any invalid required value.
- Uploads: CSV only, ≤ 25 MB and ≤ 100,000 rows. Session-only processing is not
  a guarantee of confidentiality or immediate deletion. Use public or synthetic
  data only. Category labels from uploaded files appear in tables and exports.
- Very high-cardinality subgroup columns are retained in full and can be slow.
- Bundled files are byte-reproducible in the pinned environment on the build
  machine; other CPU/BLAS builds could differ in the last floating-point digits.
