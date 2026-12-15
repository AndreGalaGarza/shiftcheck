# Verification of the uncertainty-aware statistics (agent-run, 2026-12-15)

Agent-run technical evidence at the commit that contains this file; **not** an owner evaluation (`utility-evaluation.md` is the owner's). Code: `shiftcheck/uncertainty.py`, `calibration_fit.py`, `extra_metrics.py`; tests: `tests/test_extended_stats.py`, `tests/test_simulation_study.py`, `tests/test_integration.py`.

## Independent checks (all executed; 314 tests pass in the full suite)
| Method | Independent oracle |
|---|---|
| Rank-based bootstrap AUROC (with ties) | `sklearn.roc_auc_score` on 6 tied resamples at 1e-12; replicate i recomputed from the same index draw |
| Bootstrap Brier | `mean((p-y)^2)` per replicate at 1e-12; same seed gives identical replicates, different seed different |
| Wilson interval | `scipy.stats.binomtest(...).proportion_ci(method="wilson")` for (0,10),(3,10),(10,10),(7,400),(1,2) at 1e-9 |
| Calibration-in-the-large | hand case p = 0.5 everywhere, 10 events of 40: a = logit(events/n) = ln(10/30); score equation root from `scipy.optimize.brentq` at 1e-7 |
| Calibration intercept and slope | `LogisticRegression(C=inf)` on logit(p) at 1e-5; recovery of 0/1 on calibrated data (4-SE band) |
| Average precision | hand value 0.5·1 + 0.5·(2/3) and `average_precision_score` at 1e-12 |
| Log-loss | hand value −(ln 0.8 + ln 0.9)/2, `sklearn.log_loss` at 1e-12; infinite cases are N/A |
| Edge cases | one class, constant predictions, separation, n < 20, endpoints 0/1 excluded and counted, degenerate resamples → N/A with reason |
| Stress transform | on the bundled data a shift of log-odds by −1 moves calibration-in-the-large by exactly +1 (test), slope unchanged |

(The hand-case row for CITL: with p = ½ every η = 0, so a = logit(events/n) = ln(10/30) = ln(1/3).)

## Bundled demo values (reproduce: see `tests/test_integration.py::test_demo_extended_*` or call `shiftcheck.analysis.analyze`; seed 42, 1,000 resamples)
| Cohort | AUROC [95% CI] | Brier [95% CI] | CITL | slope [95% CI] | AP | log-loss |
|---|---|---|---|---|---|---|
| Reference (n 14,304) | 0.6530 [0.6356, 0.6694] | 0.06551 [0.06201, 0.06892] | 0.008 | 1.051 [0.934, 1.169] | 0.1392 | 0.2497 |
| Original comparison (n 14,304) | 0.6385 [0.6206, 0.6561] | 0.06536 [0.06206, 0.06919] | −0.006 | 0.995 [0.881, 1.108] | 0.1434 | 0.2497 |
| Age-enriched (n 7,152) | 0.6380 [0.6138, 0.6620] | 0.06978 [0.06508, 0.07486] | 0.027 | 1.058 [0.898, 1.218] | 0.1605 | 0.2629 |

Evaluation minus reference (independent patient-disjoint cohorts): original AUROC −0.0145 [−0.0396, 0.0102], Brier −0.0002 [−0.0049, 0.0049]; age-enriched AUROC −0.0150 [−0.0461, 0.0164], Brier +0.0043 [−0.0019, 0.0105]. **All four intervals include 0**: the observed differences are within sampling variability. The age-enriched and original comparisons are nested, so no contrast between them is formed. Under (a, b) = (−1, 1) on the age-enriched cohort, calibration-in-the-large moves 0.027 → 1.027 with AUROC unchanged (as in `core-verification.md`).

Limits: percentile bootstrap and Wald intervals; independent rows assumed; intervals are descriptive and not drift tests. See `docs/simulation/INTERPRETATION.md` for coverage under simulation (AUROC interval undercovers with few events).
