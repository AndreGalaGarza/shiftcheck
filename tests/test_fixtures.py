"""Self-consistency tests for the synthetic T005 fixtures.

Expected values are hand-derived (see tests/fixtures/README.md) and checked with
stdlib arithmetic only. Nothing here calls shiftcheck code, so fixture errors
cannot be masked by the implementation under test.
"""

import csv
import math

import pytest

TOL = 1e-12


def read_rows(fixture_dir, name):
    with open(fixture_dir / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def labeled(fixture_dir, name):
    rows = read_rows(fixture_dir, name)
    y = [int(r["y_true"]) for r in rows]
    p = [float(r["y_prob"]) for r in rows]
    return y, p


def brier(y, p):
    return sum((pi - yi) ** 2 for yi, pi in zip(y, p)) / len(y)


def pairwise_auc(y, p):
    """Brute-force AUROC: ties count 0.5. Returns None when one class is absent."""
    pos = [pi for yi, pi in zip(y, p) if yi == 1]
    neg = [pi for yi, pi in zip(y, p) if yi == 0]
    if not pos or not neg:
        return None
    total = 0.0
    for a in pos:
        for b in neg:
            total += 1.0 if a > b else (0.5 if a == b else 0.0)
    return total / (len(pos) * len(neg))


def test_binary_labeled_hand_values(fixture_dir):
    y, p = labeled(fixture_dir, "binary_labeled.csv")
    assert len(y) == 4
    assert sum(y) == 2 and len(y) - sum(y) == 2  # events 2, nonevents 2
    assert math.isclose(sum(y) / len(y), 0.5, abs_tol=TOL)  # prevalence
    assert math.isclose(sum(p) / len(p), 0.5, abs_tol=TOL)  # mean predicted risk
    # (0.01 + 0.04 + 0.36 + 0.49) / 4 = 0.225
    assert math.isclose(brier(y, p), 0.225, abs_tol=TOL)
    assert math.isclose(pairwise_auc(y, p), 0.75, abs_tol=TOL)


def test_auc_hand_example(fixture_dir):
    y, p = labeled(fixture_dir, "auc_hand_example.csv")
    # positives .35, .8 vs negatives .1, .4: 3 of 4 pairs ordered correctly
    assert math.isclose(pairwise_auc(y, p), 0.75, abs_tol=TOL)


def test_auc_ties_count_half(fixture_dir):
    y, p = labeled(fixture_dir, "auc_ties.csv")
    # pairs: (.2,.2)=.5, (.2,.6)=0, (.6,.2)=1, (.6,.6)=.5 -> 2/4
    assert math.isclose(pairwise_auc(y, p), 0.5, abs_tol=TOL)


def test_endpoints_are_valid_probabilities(fixture_dir):
    y, p = labeled(fixture_dir, "endpoints.csv")
    assert set(p) == {0.0, 1.0}
    assert all(0.0 <= pi <= 1.0 for pi in p)
    assert brier(y, p) == 0.0
    assert math.isclose(pairwise_auc(y, p), 1.0, abs_tol=TOL)


def test_one_class_fixture_has_single_outcome(fixture_dir):
    y, p = labeled(fixture_dir, "one_class_negative.csv")
    assert set(y) == {0}
    assert pairwise_auc(y, p) is None  # AUROC must be unavailable, not 0 or 0.5
    # (0.01 + 0.04 + 0.09 + 0.16) / 4 = 0.075
    assert math.isclose(brier(y, p), 0.075, abs_tol=TOL)


def test_unlabeled_features_have_no_outcome_or_prediction(fixture_dir):
    rows = read_rows(fixture_dir, "unlabeled_features.csv")
    assert len(rows) == 4
    assert "y_true" not in rows[0] and "y_prob" not in rows[0]
    assert sum(r["age"] == "" for r in rows) == 1
    assert sum(r["race"] == "" for r in rows) == 1
    assert sum(r["gender"] == "" for r in rows) == 1


@pytest.mark.parametrize(
    "name, n, brier_expected, prevalence, events",
    [
        # Brier: .04 + .09 + .16 + .09 + .01 + .01 = .40 -> .40/6
        ("mixed_reference.csv", 6, 0.40 / 6, 0.5, 3),
        # Brier: .04 + .16 + .04 + .16 + .09 + .01 = .50 -> .50/6
        ("mixed_comparison_shifted.csv", 6, 0.50 / 6, 0.5, 3),
    ],
)
def test_two_cohort_mixed_fixtures(fixture_dir, name, n, brier_expected, prevalence, events):
    y, p = labeled(fixture_dir, name)
    rows = read_rows(fixture_dir, name)
    assert len(rows) == n
    assert sum(y) == events
    assert math.isclose(sum(y) / n, prevalence, abs_tol=TOL)
    assert math.isclose(brier(y, p), brier_expected, abs_tol=TOL)
    # Each mixed cohort contains a missing numeric, race and gender value.
    assert sum(r["age"] == "" for r in rows) == 1
    assert sum(r["race"] == "" for r in rows) == 1
    assert sum(r["gender"] == "" for r in rows) == 1


def test_cohorts_share_columns(fixture_dir):
    ref = read_rows(fixture_dir, "mixed_reference.csv")
    cmp_ = read_rows(fixture_dir, "mixed_comparison_shifted.csv")
    assert list(ref[0].keys()) == list(cmp_[0].keys())
    ids = [r["id"] for r in ref] + [r["id"] for r in cmp_]
    assert len(ids) == len(set(ids))  # no duplicated IDs across cohorts


def test_invalid_probability_fixtures_contain_invalid_values(fixture_dir):
    out = read_rows(fixture_dir, "invalid_prob_out_of_range.csv")
    bad = [r for r in out if not (0.0 <= float(r["y_prob"]) <= 1.0)]
    assert len(bad) == 2  # -0.1 and 1.2

    nonfin = read_rows(fixture_dir, "invalid_prob_nonfinite.csv")
    flagged = [r for r in nonfin if r["y_prob"] in ("", "NaN", "Inf")]
    assert len(flagged) == 3


def test_partial_label_fixture_has_blank_label(fixture_dir):
    rows = read_rows(fixture_dir, "invalid_label_partial.csv")
    blanks = [r for r in rows if r["y_true"] == ""]
    assert len(blanks) == 1
    assert len(rows) - len(blanks) >= 1


def test_string_labels_have_no_declared_positive(fixture_dir):
    rows = read_rows(fixture_dir, "string_labels_needs_positive.csv")
    assert {r["y_true"] for r in rows} == {"yes", "no"}


def test_duplicate_header_fixture(fixture_dir):
    with open(fixture_dir / "invalid_duplicate_headers.csv", newline="", encoding="utf-8") as fh:
        header = next(csv.reader(fh))
    assert header.count("age") == 2


def test_header_only_fixture_has_no_rows(fixture_dir):
    assert read_rows(fixture_dir, "header_only.csv") == []


def test_all_fixtures_are_small_and_present(fixture_dir):
    files = sorted(p.name for p in fixture_dir.glob("*.csv"))
    assert len(files) == 14
    for name in files:
        path = fixture_dir / name
        assert path.stat().st_size < 2_000, name
