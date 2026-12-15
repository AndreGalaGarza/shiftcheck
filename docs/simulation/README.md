# SHIFTCheck simulation study: pre-specified design (P3-01)

Written **before** any results were generated; criteria below are not changed after seeing results.
Run: `python scripts/simulation_study.py` (about 5–10 minutes, CPU only; `--quick` for a smoke run).
Outputs: `results_*.csv`, `RESULTS.md`, `figures/*.html` in this folder. Seed 42 throughout
(`numpy.random.SeedSequence([42, experiment, cell])`).

## Research questions
- **RQ1** Are ranking metrics (AUROC, average precision) unchanged by strictly increasing probability transformations, apart from ties and floating-point precision?
- **RQ2** How do Brier score, log-loss, calibration-in-the-large, calibration intercept and slope respond to the log-odds transformation `q = expit(a + b·logit p)`? Theory: if p is perfectly calibrated, regressing the outcome on `logit q` gives slope `1/b` and intercept `−a/b`.
- **RQ3** Do the bootstrap percentile intervals (AUROC, Brier), Wilson interval (prevalence) and Wald intervals (calibration-in-the-large, slope) reach near-nominal 95% coverage as sample size and prevalence vary?
- **RQ4** How do the descriptive shift measures (KS, TVD, missingness) and the calibration statistics respond to different *real* population changes?
- **RQ5** How often do estimators fail (resamples without both classes, unavailable calibration fits) in rare-event, small-sample settings?

## Data-generating mechanism
`x1, x2 ~ N(0,1)` independent (reference), `g ~ Bernoulli(0.3)`. Model log-odds `η = b0 + 0.9·x1 + 0.5·x2`, with `b0` solved (400,000-draw reference sample, seed 0) so mean(expit η) equals the target prevalence. Reported probability `p = expit(η)`. Outcome `y ~ Bernoulli(expit(s·η + δ + γ·g))` with defaults `s = 1, δ = 0, γ = 0`, so **the model is perfectly calibrated unless a scenario changes the outcome mechanism**. Population targets: Brier and AUROC from a 2,000,000-draw sample; calibration targets (intercept 0, slope 1, CITL 0) are exact in theory.

## Distinguishing real shift from prediction transformation
- **Prediction transformation** (RQ1, RQ2): the model output is altered; outcomes and features are unchanged.
- **Population shift** (RQ4): the data-generating distribution changes (covariate mean of `x1`; outcome intercept δ; outcome log-odds slope `s`; subgroup effect γ; MCAR missingness in `x1`) while the model's `p = expit(η)` is unchanged. These are simulated mechanisms, not observed clinical drift.

## Experiments, sizes and replication
| Exp | Question | Design | Replications |
|---|---|---|---|
| E1 | RQ1 | n = 2000, prevalence 7%; transforms (−1,1), (0,2), (0.5,0.5), (1,1.5); exact vs rounded-to-2-decimals q (forced ties) | 100 |
| E2 | RQ2 | n = 5000, prevalence 7%; a ∈ {−1,−0.5,0,0.5,1} × b ∈ {0.5,0.75,1,1.5,2} | 100 per cell |
| E3 | RQ3, RQ5 | n ∈ {200, 500, 2000, 10000} × prevalence ∈ {2%, 7%, 20%}; bootstrap B = 200 | 200 per cell |
| E4 | RQ4 | n = 5000, prevalence 7%; baseline; x1 mean +0.5 and +1.0; outcome intercept δ = ±0.5; outcome slope s = 0.7 and 1.5; subgroup γ = 0.7; MCAR 30% missing x1; evaluation vs an independent reference sample | 100 per scenario |
| E5 | RQ4 | KS statistic for x1 shift +0.5 at n ∈ {200, 1000, 5000} | 100 per n |

Monte-Carlo error: with 200 replications a coverage proportion near 0.95 has standard error ≈ 0.015, so coverage between about 0.92 and 0.98 is not distinguishable from nominal; with 100 replications the standard error of a mean is reported in the tables.

## Pre-specified reporting
Bias (mean estimate − target) with Monte-Carlo SE, empirical SD, mean interval width, coverage with Monte-Carlo SE, failure rates (bootstrap resamples without both classes; unavailable calibration fits), runtime. Null and unfavourable results are reported. No claim is made beyond the scenarios run.

## Limits
One simple logistic data-generating family; independent rows; bootstrap B = 200 inside coverage replications (smaller than the app's 1,000); percentile intervals. Results describe these scenarios only and are not clinical evidence.
