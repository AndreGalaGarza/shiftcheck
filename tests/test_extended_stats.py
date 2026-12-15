"""Independent checks for uncertainty, calibration regression and extra metrics (P2)."""
import math

import numpy as np
import pytest
from scipy.optimize import brentq
from scipy.special import expit
from scipy.stats import binomtest
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, log_loss, roc_auc_score

from shiftcheck.calibration_fit import calibration_regression
from shiftcheck.extra_metrics import compute_extra_metrics
from shiftcheck.uncertainty import (BOOT_SEED, auroc_batch, bootstrap_replicates, contrast_interval,
                                    effective_b, percentile_interval, wilson_interval)


def _data(n=400, seed=3):
    rng = np.random.default_rng(seed)
    p = rng.beta(2, 8, n)
    return (rng.random(n) < p).astype(int), p


def test_auroc_batch_matches_sklearn_including_ties():
    rng = np.random.default_rng(0)
    p = np.round(rng.random((6, 50)), 1)          # heavy ties
    y = (rng.random((6, 50)) < 0.4).astype(np.int64)
    got = auroc_batch(y, p)
    for i in range(6):
        assert got[i] == pytest.approx(roc_auc_score(y[i], p[i]), abs=1e-12)


def test_auroc_batch_one_class_is_nan():
    assert np.isnan(auroc_batch(np.zeros((1, 5), dtype=np.int64), np.linspace(0, 1, 5)[None])[0])


def test_bootstrap_replicates_reproduce_manual_resampling_and_seed():
    y, p = _data(60)
    r = bootstrap_replicates(y, p, b=effective_b(60, 200), seed=7)
    idx = np.random.default_rng(7).integers(0, 60, size=(r.b, 60))   # single chunk at this size
    for i in (0, 5, r.b - 1):
        assert r.auroc[i] == pytest.approx(roc_auc_score(y[idx[i]], p[idx[i]]), abs=1e-12)
        assert r.brier[i] == pytest.approx(np.mean((p[idx[i]] - y[idx[i]]) ** 2), abs=1e-12)
    r2 = bootstrap_replicates(y, p, b=200, seed=7)
    assert np.array_equal(r.auroc, r2.auroc)
    assert not np.array_equal(r.auroc, bootstrap_replicates(y, p, b=200, seed=8).auroc)


def test_interval_contains_point_and_budget_cap():
    y, p = _data()
    r = bootstrap_replicates(y, p)
    ci = percentile_interval(r.auroc, roc_auc_score(y, p), name="auroc", b=r.b, seed=r.seed)
    assert ci["status"] == "valid" and ci["lower"] < roc_auc_score(y, p) < ci["upper"]
    assert effective_b(100_000, 1000) == 500 and effective_b(14_304, 1000) == 1000
    assert effective_b(10_000_000, 1000) == 200  # floor


def test_degenerate_resamples_make_interval_unavailable():
    y = np.array([1] + [0] * 29)
    p = np.linspace(0.01, 0.9, 30)
    r = bootstrap_replicates(y, p, b=300)
    assert r.n_failed_auroc > 0.05 * r.b
    ci = percentile_interval(r.auroc, roc_auc_score(y, p), name="auroc", b=r.b, seed=r.seed)
    assert ci["status"] == "unavailable" and ci["lower"] is None and ci["reason"]


@pytest.mark.parametrize("k,n", [(0, 10), (3, 10), (10, 10), (7, 400), (1, 2)])
def test_wilson_matches_scipy(k, n):
    lo, hi = wilson_interval(k, n)
    ref = binomtest(k, n).proportion_ci(confidence_level=0.95, method="wilson")
    assert lo == pytest.approx(ref.low, abs=1e-9) and hi == pytest.approx(ref.high, abs=1e-9)
    assert wilson_interval(0, 0) is None


def test_contrast_requires_independent_streams():
    y, p = _data()
    a = bootstrap_replicates(y, p, b=200, seed=1)
    b = bootstrap_replicates(y, p, b=200, seed=2)
    ci = contrast_interval(a, b, "auroc", 0.7, 0.7)
    assert ci["status"] == "valid" and ci["lower"] < 0 < ci["upper"]
    with pytest.raises(ValueError):
        contrast_interval(a, a, "auroc", 0.7, 0.7)


def test_citl_hand_example_and_score_equation():
    # p = 0.5 everywhere => eta = 0 => CITL = logit(events/n) exactly (10/40 events)
    y = np.array([1] * 10 + [0] * 30)
    fit = calibration_regression(y, np.full(40, 0.5))
    assert fit["calibration_in_the_large"]["value"] == pytest.approx(math.log(1 / 3), abs=1e-9)
    assert fit["calibration_slope"]["status"] == "unavailable"      # constant predictions
    y, p = _data(800)
    eta = np.log(p / (1 - p))
    root = brentq(lambda a: np.sum(y - expit(a + eta)), -10, 10)   # independent root finder
    assert calibration_regression(y, p)["calibration_in_the_large"]["value"] == pytest.approx(root, abs=1e-7)


def test_intercept_slope_match_sklearn_unpenalized():
    y, p = _data(1500, seed=11)
    eta = (np.log(p) - np.log1p(-p)).reshape(-1, 1)
    ref = LogisticRegression(C=np.inf, tol=1e-12, max_iter=5000).fit(eta, y)
    fit = calibration_regression(y, p)
    assert fit["calibration_slope"]["value"] == pytest.approx(ref.coef_[0, 0], abs=1e-5)
    assert fit["calibration_intercept"]["value"] == pytest.approx(ref.intercept_[0], abs=1e-5)
    assert fit["calibration_slope"]["lower"] < fit["calibration_slope"]["value"] < fit["calibration_slope"]["upper"]


def test_calibrated_data_recovers_ideal_values():
    rng = np.random.default_rng(5)
    p = rng.beta(2, 6, 40000)
    y = (rng.random(40000) < p).astype(int)
    fit = calibration_regression(y, p)
    for key, ideal in (("calibration_in_the_large", 0), ("calibration_intercept", 0), ("calibration_slope", 1)):
        e = fit[key]
        # one seeded run: a 95% interval misses ~5% of the time by design, so test a
        # 4-SE band (false-alarm rate ~6e-5) instead of the 95% interval
        assert abs(e["value"] - ideal) < 4 * e["se"], key


def test_unavailable_cases_have_reasons_not_zeros():
    one = calibration_regression(np.zeros(50, dtype=int), np.linspace(0.1, 0.9, 50))
    assert all(one[k]["status"] == "unavailable" and one[k]["value"] is None
               for k in ("calibration_in_the_large", "calibration_intercept", "calibration_slope"))
    sep = calibration_regression(np.r_[np.zeros(30), np.ones(30)].astype(int),
                                 np.r_[np.linspace(0.05, 0.4, 30), np.linspace(0.6, 0.95, 30)])
    assert sep["calibration_slope"]["status"] == "unavailable" and "separation" in sep["calibration_slope"]["reason"]
    small = calibration_regression([0, 1, 0, 1], [0.2, 0.7, 0.3, 0.6])
    assert small["calibration_slope"]["status"] == "unavailable"


def test_endpoint_predictions_are_excluded_and_counted():
    y, p = _data(300)
    p2 = np.r_[p, [0.0, 1.0, 1.0]]
    y2 = np.r_[y, [0, 1, 0]]
    fit = calibration_regression(y2, p2)
    assert fit["n_excluded_endpoint"] == 3 and fit["n_used"] == 300
    base = calibration_regression(y, p)
    assert fit["calibration_slope"]["value"] == pytest.approx(base["calibration_slope"]["value"], abs=1e-12)


def test_average_precision_hand_and_sklearn():
    y, p = [0, 0, 1, 1], [0.1, 0.4, 0.35, 0.8]
    m = compute_extra_metrics(y, p)
    assert m["average_precision"].value == pytest.approx(0.5 * 1 + 0.5 * (2 / 3), abs=1e-12)  # hand
    assert m["average_precision"].value == pytest.approx(average_precision_score(y, p), abs=1e-12)
    assert m["prevalence_baseline"] == 0.5 and m["pr_curve"]["baseline"] == 0.5
    none = compute_extra_metrics([0, 0, 0], [0.1, 0.2, 0.3])
    assert none["average_precision"].status.value == "unavailable" and none["pr_curve"] is None


def test_log_loss_hand_sklearn_and_infinite_case():
    m = compute_extra_metrics([0, 1], [0.2, 0.9])
    assert m["log_loss"].value == pytest.approx(-(math.log(0.8) + math.log(0.9)) / 2, abs=1e-12)
    y, p = _data(500)
    assert compute_extra_metrics(y, p)["log_loss"].value == pytest.approx(log_loss(y, p), abs=1e-12)
    inf = compute_extra_metrics([1, 0], [0.0, 0.3])
    assert inf["log_loss"].status.value == "unavailable" and "infinite" in inf["log_loss"].reason
    ok = compute_extra_metrics([1, 0], [1.0, 0.0])      # perfect endpoint predictions are finite (0)
    assert ok["log_loss"].value == 0.0


def test_default_seed_constant():
    assert BOOT_SEED == 42


def test_stress_tables_carry_wilson_intervals():
    import numpy as np
    from shiftcheck.analysis import add_bin_intervals  # noqa: F401
    from shiftcheck import demo
    from shiftcheck.analysis import analyze
    from shiftcheck.validation import validate_cohort
    ref = validate_cohort(demo.load_file(demo.REFERENCE_FILE)[0], demo.MAPPING, cohort="Reference")
    ev = validate_cohort(demo.load_file(demo.SCENARIOS[demo.AGE_SHIFT])[0], demo.MAPPING, cohort="Evaluation")
    r = analyze(ref, ev, n_bins=10, stress=(-1.0, 1.0), bootstrap_b=50, contrast_independent=True)
    for table in r["stress"]["tables"]:
        for row in table["bins"]:
            if row["n"]:
                assert row["rate_lower"] <= row["observed_rate"] <= row["rate_upper"]
            else:
                assert row["rate_lower"] is None
