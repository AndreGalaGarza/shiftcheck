"""T008 tests: core labeled-cohort metrics (SPEC §5.1, §8.1).

Expected values are hand-derived (arithmetic in comments) or come from
sklearn used as a separate oracle in the test, never from the code under test.
"""

import json

import numpy as np
import pytest
from sklearn.metrics import brier_score_loss, roc_auc_score

from shiftcheck.metrics import compute_cohort_metrics, compute_core_metrics
from shiftcheck.results import Status
from shiftcheck.validation import CohortMapping, read_uploaded_csv, validate_cohort


def _fx(fixture_dir, name):
    return read_uploaded_csv((fixture_dir / name).read_bytes(), name)


# --- counts / Brier ------------------------------------------------------------
def test_hand_brier_0_225_and_counts():
    y = np.array([0, 1, 1, 0])
    p = np.array([0.1, 0.8, 0.4, 0.7])
    m = compute_core_metrics(y, p)
    # (0.1^2 + 0.2^2 + 0.6^2 + 0.7^2)/4 = (0.01+0.04+0.36+0.49)/4 = 0.225
    assert m.brier.status is Status.VALID
    assert m.brier.value == pytest.approx(0.225, abs=1e-12)
    assert m.brier.value == pytest.approx(brier_score_loss(y, p), abs=1e-12)
    assert (m.n.value, m.n_events.value, m.n_nonevents.value) == (4, 2, 2)
    assert m.prevalence.value == 0.5
    # mean p = (0.1+0.8+0.4+0.7)/4 = 0.5
    assert m.mean_predicted_risk.value == pytest.approx(0.5, abs=1e-12)


def test_perfect_brier_is_zero():
    m = compute_core_metrics(np.array([0, 1, 1, 0]), np.array([0.0, 1.0, 1.0, 0.0]))
    assert m.brier.status is Status.VALID and m.brier.value == 0.0
    assert m.auroc.value == 1.0


def test_confidently_wrong_brier_is_one_and_not_clipped():
    m = compute_core_metrics(np.array([0, 1, 1, 0]), np.array([1.0, 0.0, 0.0, 1.0]))
    assert m.brier.value == 1.0
    assert m.auroc.value == 0.0  # valid zero AUROC, distinct from unavailable
    assert m.auroc.status is Status.VALID


def test_endpoint_probabilities_do_not_fail_or_clip():
    m = compute_core_metrics(np.array([1, 0]), np.array([1.0, 0.0]))
    assert m.brier.value == 0.0 and m.mean_predicted_risk.value == 0.5


def test_no_rounding():
    y = np.array([0, 1, 0])
    p = np.array([1 / 3, 2 / 3, 0.1])
    m = compute_core_metrics(y, p)
    expected = ((1 / 3) ** 2 + (1 / 3) ** 2 + 0.1**2) / 3
    assert m.brier.value == pytest.approx(expected, abs=1e-15)
    assert m.prevalence.value == pytest.approx(1 / 3, abs=1e-15)


# --- AUROC / ROC -----------------------------------------------------------------
def test_hand_auroc_0_75_and_roc_shape():
    y = np.array([0, 0, 1, 1])
    p = np.array([0.1, 0.4, 0.35, 0.8])
    m = compute_core_metrics(y, p)
    # Positive-negative pairs: (0.35>0.1) (0.35<0.4) (0.8>0.1) (0.8>0.4) -> 3/4
    assert m.auroc.value == pytest.approx(0.75, abs=1e-12)
    assert m.auroc.value == pytest.approx(roc_auc_score(y, p), abs=1e-12)
    assert m.roc is not None and m.roc_reason is None
    assert m.roc.fpr[0] == 0 and m.roc.tpr[0] == 0
    assert m.roc.fpr[-1] == 1 and m.roc.tpr[-1] == 1
    assert np.all(np.diff(m.roc.fpr) >= 0) and np.all(np.diff(m.roc.tpr) >= 0)
    # Trapezoid area under the returned curve equals AUROC (independent check).
    area = float(np.sum(np.diff(m.roc.fpr) * (m.roc.tpr[1:] + m.roc.tpr[:-1]) / 2))
    assert area == pytest.approx(0.75, abs=1e-12)


def test_tied_scores_auroc_half(fixture_dir):
    df = _fx(fixture_dir, "auc_ties.csv")
    # y=[0,1,0,1], p=[.2,.2,.6,.6]: every pos/neg pair is tied or split evenly -> 0.5
    m = compute_core_metrics(df["y_true"].to_numpy(), df["y_prob"].to_numpy())
    assert m.auroc.value == pytest.approx(0.5, abs=1e-12)


def test_all_equal_scores_auroc_half():
    m = compute_core_metrics(np.array([0, 1, 0, 1]), np.full(4, 0.3))
    assert m.auroc.value == 0.5


def test_hand_example_fixture_matches_hand_value(fixture_dir):
    df = _fx(fixture_dir, "auc_hand_example.csv")
    m = compute_core_metrics(df["y_true"].to_numpy(), df["y_prob"].to_numpy())
    assert m.auroc.value == pytest.approx(0.75, abs=1e-12)


# --- one-class / unavailable paths ----------------------------------------------
def test_one_class_retains_brier_prevalence_but_auroc_unavailable(fixture_dir):
    df = _fx(fixture_dir, "one_class_negative.csv")
    m = compute_core_metrics(df["y_true"].to_numpy(), df["y_prob"].to_numpy())
    # p=[.1,.2,.3,.4], y=0 -> Brier = (0.01+0.04+0.09+0.16)/4 = 0.075
    assert m.brier.value == pytest.approx(0.075, abs=1e-12)
    assert m.prevalence.value == 0.0
    assert (m.n_events.value, m.n_nonevents.value) == (0, 4)
    assert m.mean_predicted_risk.value == pytest.approx(0.25, abs=1e-12)
    assert m.auroc.status is Status.UNAVAILABLE
    assert m.auroc.value is None
    assert "one outcome class" in m.auroc.reason
    assert m.roc is None and m.roc_reason == m.auroc.reason
    assert m.auroc.display_text().startswith("N/A — ")


def test_one_class_positive():
    m = compute_core_metrics(np.array([1, 1, 1]), np.array([0.9, 0.8, 0.7]))
    assert m.prevalence.value == 1.0
    assert m.brier.value == pytest.approx((0.01 + 0.04 + 0.09) / 3, abs=1e-12)
    assert m.auroc.status is Status.UNAVAILABLE and "no nonevents" in m.auroc.reason
    assert m.roc is None


def test_unlabeled_everything_label_dependent_unavailable():
    m = compute_core_metrics(None, np.array([0.2, 0.4]))
    for r in (m.n, m.n_events, m.n_nonevents, m.prevalence, m.brier, m.auroc):
        assert r.status is Status.UNAVAILABLE and r.value is None and "unlabeled" in r.reason
    assert m.roc is None and "unlabeled" in m.roc_reason
    # Mean predicted risk does not need labels.
    assert m.mean_predicted_risk.value == pytest.approx(0.3, abs=1e-12)


def test_no_probabilities_keeps_counts_prevalence():
    m = compute_core_metrics(np.array([0, 1, 1]), None)
    assert (m.n.value, m.n_events.value, m.n_nonevents.value) == (3, 2, 1)
    assert m.prevalence.value == pytest.approx(2 / 3, abs=1e-15)
    for r in (m.mean_predicted_risk, m.brier, m.auroc):
        assert r.status is Status.UNAVAILABLE and "probab" in r.reason
    assert m.roc is None


def test_nothing_mapped():
    m = compute_core_metrics(None, None)
    assert all(
        r.status is Status.UNAVAILABLE
        for r in (m.n, m.prevalence, m.mean_predicted_risk, m.brier, m.auroc)
    )


def test_empty_arrays_are_unavailable_not_zero():
    m = compute_core_metrics(np.array([], dtype=int), np.array([], dtype=float))
    assert m.n.value == 0 and m.n_events.value == 0
    for r in (m.prevalence, m.mean_predicted_risk, m.brier, m.auroc):
        assert r.status is Status.UNAVAILABLE and r.value is None
    assert m.roc is None


# --- input guards ------------------------------------------------------------------
@pytest.mark.parametrize(
    "y,p",
    [
        ([0, 1, 2], [0.1, 0.2, 0.3]),
        ([0, 1], [0.1, 0.2, 0.3]),
        ([0, 1], [0.1, 1.2]),
        ([0, 1], [-0.1, 0.5]),
        ([0, 1], [0.1, float("nan")]),
        ([0, 1], [0.1, float("inf")]),
    ],
)
def test_invalid_inputs_raise_not_repaired(y, p):
    with pytest.raises(ValueError):
        compute_core_metrics(np.array(y), np.array(p))


def test_inputs_not_mutated():
    y = np.array([0, 1, 1, 0])
    p = np.array([0.1, 0.8, 0.4, 0.7])
    y0, p0 = y.copy(), p.copy()
    compute_core_metrics(y, p)
    assert np.array_equal(y, y0) and np.array_equal(p, p0)


# --- serialization / cohort wrapper -------------------------------------------------
def test_to_dict_is_strict_json_with_null_for_unavailable():
    m = compute_core_metrics(np.array([0, 0, 1, 1]), np.array([0.1, 0.4, 0.35, 0.8]))
    d = json.loads(json.dumps(m.to_dict(), allow_nan=False))  # inf threshold -> null
    assert d["auroc"]["value"] == pytest.approx(0.75)
    assert d["roc"]["thresholds"][0] is None
    one = compute_core_metrics(np.array([0, 0]), np.array([0.1, 0.2]))
    d1 = json.loads(json.dumps(one.to_dict(), allow_nan=False))
    assert d1["auroc"]["value"] is None and d1["auroc"]["status"] == "unavailable"
    assert d1["roc"] is None and d1["roc_reason"]


def test_validated_cohort_path_matches_hand_values(fixture_dir):
    df = _fx(fixture_dir, "binary_labeled.csv")
    cohort = validate_cohort(
        df, CohortMapping(outcome_column="y_true", probability_column="y_prob"), cohort="reference"
    )
    m = compute_cohort_metrics(cohort)
    assert m.brier.value == pytest.approx(0.225, abs=1e-12)
    assert m.brier.cohort == "reference"
    assert m.n_events.value == 2


def test_unlabeled_validated_cohort(fixture_dir):
    df = _fx(fixture_dir, "binary_labeled.csv")
    cohort = validate_cohort(
        df, CohortMapping(outcome_column=None, probability_column="y_prob"), cohort="comparison"
    )
    m = compute_cohort_metrics(cohort)
    assert m.brier.status is Status.UNAVAILABLE and m.roc is None


# --- T010: ROC figure data (shiftcheck.plots) ----------------------------------
def test_roc_figure_hand_example_axes_and_area():
    from shiftcheck.plots import ROC_X_TITLE, ROC_Y_TITLE, build_roc_figure

    y = np.array([0, 0, 1, 1])
    p = np.array([0.1, 0.4, 0.35, 0.8])
    m = compute_core_metrics(y, p)
    fig = build_roc_figure(m.roc, m.auroc.value)
    roc, diag = fig.data
    # Hand trace (descending p: .8 pos, .4 neg, .35 pos, .1 neg): corners
    # (0,0) -> (0,.5) -> (.5,.5) -> (.5,1) -> (1,1).
    assert list(zip(roc.x, roc.y)) == [(0, 0), (0, 0.5), (0.5, 0.5), (0.5, 1), (1, 1)]
    # Trapezoid area of drawn points: 0 + .25 + 0 + .5 = 0.75 = AUROC (hand) = sklearn.
    area = float(np.trapezoid(roc.y, roc.x))
    assert area == pytest.approx(0.75, abs=1e-12)
    assert area == pytest.approx(roc_auc_score(y, p), abs=1e-12)
    assert area == pytest.approx(m.auroc.value, abs=1e-12)
    # Axes: FPR on x, TPR on y, both [0,1]; diagonal is y=x.
    assert fig.layout.xaxis.title.text == ROC_X_TITLE and "False positive rate" in ROC_X_TITLE
    assert fig.layout.yaxis.title.text == ROC_Y_TITLE and "True positive rate" in ROC_Y_TITLE
    assert list(fig.layout.xaxis.range) == [0, 1] and list(fig.layout.yaxis.range) == [0, 1]
    assert list(diag.x) == list(diag.y) == [0.0, 1.0]
    # Hover thresholds: first point is +inf (nothing predicted positive).
    assert roc.customdata[0].startswith("∞") and roc.customdata[1] == "0.8"


def test_roc_figure_ties_match_sklearn_semantics():
    from shiftcheck.plots import build_roc_figure

    y = np.array([0, 1, 0, 1])
    p = np.array([0.5, 0.5, 0.5, 0.5])  # all tied -> chance, AUROC 0.5
    m = compute_core_metrics(y, p)
    roc = build_roc_figure(m.roc, m.auroc.value).data[0]
    assert list(zip(roc.x, roc.y)) == [(0, 0), (1, 1)]
    assert float(np.trapezoid(roc.y, roc.x)) == pytest.approx(0.5, abs=1e-12)


def test_roc_figure_refused_when_undefined():
    from shiftcheck.plots import build_roc_figure

    m = compute_core_metrics(np.array([0, 0, 0]), np.array([0.1, 0.2, 0.3]))
    assert m.roc is None and m.auroc.status is Status.UNAVAILABLE
    with pytest.raises(ValueError):
        build_roc_figure(m.roc, 0.5)
