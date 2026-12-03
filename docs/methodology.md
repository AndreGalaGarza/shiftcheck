# Methodology

All calculations are pure functions in `shiftcheck/`; the UI and the CSV
exports read the same aggregate object (`shiftcheck/analysis.py`).

## Performance (labeled cohorts)
- Observed prevalence `mean(y)`; mean predicted risk `mean(p)`.
- Brier score `mean((p − y)²)`, no clipping. It reflects calibration and
  discrimination together; it is not a pure calibration measure.
- AUROC and ROC from scikit-learn (`roc_auc_score`, `roc_curve`; standard tie
  handling). With one outcome class both are `N/A — reason`. AUROC measures
  ranking, not calibration. ROC charts draw at most 2,000 points (labeled when
  capped); AUROC always uses all rows.

## Calibration
Quantile cut points come from **reference** predictions only (standalone: the
cohort's own) using `numpy.quantile(..., method="higher")`. Coincident cuts are
collapsed and a cut equal to the reference minimum is dropped, so effective bins
may be fewer than requested (2–20, default 10). Bins are `[lower, upper)`; the
last is `[lower, 1]`; a value equal to a cut goes to the upper bin. The same
edges apply to every cohort and to stress-transformed predictions. Empty bins
are listed but not plotted. Diagram axes share one range zoomed to the data.

## Subgroups
One categorical variable at a time; numeric columns only after explicit
declaration, never binned. Missing/blank values form `Unknown/Missing`. No level
is dropped or merged. Warnings at `n < 30`, `events < 5` or `nonevents < 5` are
heuristics, not precision guarantees. No confidence intervals.

## Distribution shift
- Numeric features and predicted probability: two-sample Kolmogorov–Smirnov
  statistic (`scipy.stats.ks_2samp(...).statistic`) on finite nonmissing values,
  with total, used, missing and non-finite counts, mean and quartiles.
  Histograms are aggregated into 30 shared bins from all finite values.
- Categorical features: total variation distance
  `½ Σ |p_ref(c) − p_eval(c)|` over the union of categories, `Missing` included.
- No p-values, thresholds or alerts. A difference is not evidence of harm,
  cause, unfairness or temporal drift.

## Artificial probability stress
`p* = expit(a + b·logit(p))`, `b > 0`, computed with `log(p) − log1p(−p)`;
0 and 1 are preserved exactly. Labels, features, the reference and the original
predictions are unchanged. The map is strictly increasing in exact arithmetic,
so ranking is preserved; floating-point ties can change measured AUROC and are
flagged. Brier and calibration may get worse, better or stay the same.

## Descriptions and exports
Findings are fixed rules over computed values (no AI text, grades or
thresholds for importance). Exports are aggregate tables only. Text cells that a
spreadsheet could execute get a leading apostrophe. Level rows of
identifier-like columns (more than 20 levels, mostly one row each) are omitted
from exports.

## References
- Brier, G. W. (1950). Verification of forecasts expressed in terms of
  probability. *Monthly Weather Review*, 78, 1–3.
- Hanley, J. A., & McNeil, B. J. (1982). The meaning and use of the area under a
  ROC curve. *Radiology*, 143, 29–36.
- Van Calster, B., et al. (2019). Calibration: the Achilles heel of predictive
  analytics. *BMC Medicine*, 17, 230.
- Strack, B., et al. (2014). Impact of HbA1c measurement on hospital readmission
  rates. *BioMed Research International*, 781670.
