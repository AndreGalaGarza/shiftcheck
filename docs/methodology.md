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

## Uncertainty and extended statistics (approved enhancement, 2026-12-15)

*Added after the original methodology; the bundled demo numbers and the original metrics are unchanged.*

**Bootstrap intervals (AUROC, Brier).** Ordinary nonparametric bootstrap of rows: draw n rows with replacement, recompute the statistic, repeat B times (default 1,000; capped so n·B ≤ 5·10⁷, minimum 200), seed 42 (cohort index added to the seed so cohorts use independent streams). The 95% interval is the 2.5th–97.5th percentile of the replicates. AUROC uses average ranks (ties counted ½), verified against `roc_auc_score`. A resample containing one outcome class has no AUROC; such resamples are counted and, if more than 5% of resamples, the interval is reported *N/A* instead of being computed from a biased subset. Rows are assumed independent (the demo keeps one encounter per patient). Percentile intervals can have poor coverage for rare events and small n; see `docs/simulation/RESULTS.md`.

**Wilson intervals** for a proportion k/n (observed prevalence; event rate within each calibration bin): `centre = (p̂ + z²/2n)/(1 + z²/n)`, half-width `z·√(p̂(1−p̂)/n + z²/4n²)/(1 + z²/n)`, z = 1.96. Bin intervals treat the bin as fixed; they do not account for the bin edges being estimated from the reference.

**Contrasts between cohorts.** Evaluation − reference differences in AUROC and Brier use independently resampled replicates and are shown only when the cohorts can be treated as independent: bundled demo reference vs comparison (patient-disjoint); for uploads, withheld when the files are byte-identical or mapped IDs overlap, and otherwise shown with an explicit independence assumption. The age-enriched cohort is a subset of the original comparison (nested): the app never forms an inferential contrast between those two. An interval containing 0 is not evidence of equal performance and these intervals are not drift tests.

**Calibration regression.** With η = logit(p): *calibration-in-the-large* is a in logit P(y=1) = a + η (offset model, slope fixed at 1); ideal 0, positive means events more frequent than predicted. *Calibration intercept and slope* are a, b in logit P(y=1) = a + b·η fitted jointly; ideal a = 0, b = 1; b < 1 means predictions too extreme, b > 1 too moderate. The jointly fitted intercept differs from calibration-in-the-large and is interpreted with the slope. Unpenalized maximum likelihood by Newton–Raphson with step halving; Wald standard errors from the observed information; 95% Wald intervals. Predictions exactly 0 or 1 have infinite log-odds: they are excluded from these fits and counted (Brier, AUROC and the other metrics still use them). A fit is *N/A with a reason* for: fewer than 20 usable rows, one outcome class, constant predictions (slope), non-convergence, or complete/quasi-complete separation (|coefficient| > 25). Checked against `LogisticRegression(C=inf)`, an independent root-finder for the offset model and a hand case (p = ½ everywhere gives a = logit(events/n)).

**Average precision and precision–recall.** AP = Σ (Rₙ − Rₙ₋₁) Pₙ over the PR curve (`average_precision_score`); the no-skill baseline equals prevalence, so precision and AP depend on prevalence and must be read against it; AP is not comparable across cohorts with different prevalence without that baseline. N/A with no events.

**Log-loss.** −mean[y ln p + (1−y) ln(1−p)] without clipping; N/A (infinite) if any event has p = 0 or any non-event has p = 1. Log-loss and calibration statistics under the artificial stress transformation are simulated values.

**Complementary shift measures (descriptive, no thresholds).** *1-Wasserstein distance* between the finite nonmissing values of a numeric feature in the two cohorts (`scipy.stats.wasserstein_distance`): the average distance probability mass must move, in the feature's own units, so it is not comparable across features with different units. *Jensen–Shannon divergence* (base 2, range 0 to 1) between the two category distributions over the union of categories including Missing: `JSD = ½·KL(P‖M) + ½·KL(Q‖M)`, `M = (P+Q)/2`, with 0·log 0 = 0; the square root is the Jensen–Shannon distance returned by SciPy. Both are shown beside KS and TVD, with the same missingness denominators; no p-values, alerts or cut-offs. The Population Stability Index was not implemented: it depends on arbitrary binning and smoothing and is conventionally read against fixed thresholds, which the project excludes.

**Limitations.** Intervals describe sampling variability for the cohort as given; they do not cover model or data-collection uncertainty, dependence between rows, or temporal/external validity. None are used as pass/fail criteria.

## References
- Brier, G. W. (1950). Verification of forecasts expressed in terms of
  probability. *Monthly Weather Review*, 78, 1–3.
- Hanley, J. A., & McNeil, B. J. (1982). The meaning and use of the area under a
  ROC curve. *Radiology*, 143, 29–36.
- Van Calster, B., et al. (2019). Calibration: the Achilles heel of predictive
  analytics. *BMC Medicine*, 17, 230.
- Steyerberg, E. W., & Vergouwe, Y. (2014). Towards better clinical prediction models: seven steps for development and an ABCD for validation. *European Heart Journal*, 35, 1925–1931.
- Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *JASA*, 22, 209–212.
- Efron, B., & Tibshirani, R. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
- Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLoS ONE*, 10(3), e0118432.
- Strack, B., et al. (2014). Impact of HbA1c measurement on hospital readmission
  rates. *BioMed Research International*, 781670.
