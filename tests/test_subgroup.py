"""T017: every level retained; thresholds; one-class and missing handling."""
import numpy as np
import pandas as pd
from sklearn.metrics import brier_score_loss, roc_auc_score

from shiftcheck.subgroup import MISSING, compute_subgroup_metrics, small_sample_warnings


def test_counts_reconcile_and_match_hand_selected_rows():
    g = pd.Series(["a", "a", "a", "b", "b", None, " ", MISSING])
    y = np.array([0, 1, 1, 0, 0, 1, 0, 1])
    p = np.array([.1, .8, .4, .2, .3, .9, .5, .6])
    out = compute_subgroup_metrics(g, y, p, cohort="Evaluation")
    rows = {r["group"]: r for r in out["rows"]}
    assert set(rows) == {"a", "b", MISSING, f"{MISSING} (literal text)"}
    assert sum(r["n"] for r in out["rows"]) == 8 == out["n"]
    assert rows[MISSING]["n"] == 2 and rows[f"{MISSING} (literal text)"]["n"] == 1
    assert rows["a"]["brier"].value == brier_score_loss(y[:3], p[:3])
    assert rows["a"]["auroc"].value == roc_auc_score(y[:3], p[:3])
    assert not rows["b"]["auroc"].is_valid and rows["b"]["brier"].value == np.mean(p[3:5] ** 2)


def test_threshold_equality():
    assert small_sample_warnings(30, 5) == []
    assert small_sample_warnings(29, 5) == ["n < 30"]
    assert small_sample_warnings(30, 4) == ["events < 5"]
    assert small_sample_warnings(30, 26) == ["nonevents < 5"]
    assert small_sample_warnings(30, 25) == []


def test_many_categories_warn_but_retain():
    g = pd.Series([f"c{i}" for i in range(21)])
    out = compute_subgroup_metrics(g, np.zeros(21, int), np.full(21, .5), cohort="X")
    assert len(out["rows"]) == 21 and out["warnings"]
    assert not compute_subgroup_metrics(g[:20], np.zeros(20, int), np.full(20, .5), cohort="X")["warnings"]


def test_unlabeled_is_unavailable():
    out = compute_subgroup_metrics(pd.Series(["a"]), None, np.array([.5]), cohort="X")
    assert out["status"] == "unavailable" and out["rows"] == []
