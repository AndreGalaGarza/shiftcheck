"""T024/T025: findings trace to values; exports are aggregate-only and formula-safe."""
import csv
import io

import numpy as np
import pandas as pd
import pytest

from shiftcheck.calibration import calibration_table, make_calibration_edges
from shiftcheck.exports import export_aggregate_tables, safe_cell
from shiftcheck.interpretation import build_descriptive_findings
from shiftcheck.metrics import compute_core_metrics
from shiftcheck.shift import compute_shift
from shiftcheck.stress import stress_comparison
from shiftcheck.subgroup import compute_subgroup_metrics

SETTINGS = {"run_id": "r1", "run_utc": "2026-01-01T00:00:00Z", "mode": "Two-dataset comparison",
            "scenario": "=cmd|' /C calc'!A0", "subgroup": "@group"}


def _analysis(ev_y=(1, 1)):
    ry, rp = np.array([0, 1, 1, 0]), np.array([.1, .8, .4, .7])
    ey, ep = (None if ev_y is None else np.array(ev_y)), np.array([.2, .9])
    edges = make_calibration_edges(rp, 2)
    cohorts = [{"metrics": compute_core_metrics(y, p, cohort=n),
                "summary": {"cohort": n, "n_rows": len(p), "labeled": y is not None,
                            "has_probabilities": True, "outcome_column": "y", "probability_column": "p",
                            "positive_label": "+yes", "negative_label": None,
                            "event_definition": "outcome = '+yes'", "warnings": []}}
               for n, y, p in (("Reference", ry, rp), ("Evaluation", ey, ep))]
    groups = pd.Series(["=HYPERLINK(1)", "  -2+3", "ok", "ok"])
    result = {
        "cohorts": cohorts,
        "calibration": {"edges": edges.to_dict(), "source": "reference",
                        "tables": [calibration_table(edges, ry, rp, cohort="Reference"),
                                   calibration_table(edges, ey, ep, cohort="Evaluation")]},
        "stress": None if ey is None else stress_comparison(edges, ey, ep, -1, 1, cohort="Evaluation"),
        "subgroups": [compute_subgroup_metrics(groups, ry, rp, cohort="Reference")],
        "shift": compute_shift(pd.DataFrame({"secretcol": ["a", "b"]}),
                               pd.DataFrame({"secretcol": ["a", "a"]}),
                               {"secretcol": "categorical"}, rp, ep),
    }
    result["findings"] = build_descriptive_findings(result)
    return result


def _rows(data):
    return list(csv.DictReader(io.StringIO(data.decode())))


def test_findings_directions_unavailable_and_wording():
    text = {f["code"]: f["text"] for f in _analysis()["findings"]}
    assert "is equal to observed prevalence" not in text["PREVALENCE_COMPARISON"]
    assert "is higher than reference" in text["PREVALENCE_COMPARISON"]
    assert "AUROC_UNAVAILABLE" in text and "SMALL_SUBGROUPS" in text and "SHIFT_TVD" in text
    unlabeled = {f["code"] for f in _analysis(None)["findings"]}
    assert "UNLABELED" in unlabeled and "PREVALENCE_COMPARISON" not in unlabeled
    joined = " ".join(f["text"].lower() for f in _analysis()["findings"])
    for word in ("safe", "unreliable", "stable", "pass", "fail", "significant", "fair", "deploy"):
        assert word not in joined.split()


@pytest.mark.parametrize("value", ["=1+1", "+1", "-1", "@x", " \t=1", "\x00=1", "\tabc", "＝1"])
def test_safe_cell_neutralizes(value):
    assert safe_cell(value) == "'" + value


def test_safe_cell_keeps_numbers_and_text():
    assert safe_cell(-0.5) == -0.5 and safe_cell("[0, 1)") == "[0, 1)" and safe_cell(None) == ""


def test_exports_complete_safe_and_aggregate():
    files = export_aggregate_tables(_analysis(), SETTINGS)
    assert set(files) == {"overall_metrics.csv", "calibration_bins.csv", "subgroup_metrics.csv",
                          "numeric_shift.csv", "categorical_shift.csv", "findings_and_warnings.csv",
                          "settings_manifest.csv", "extended_metrics.csv"}
    for data in files.values():
        rows = _rows(data)
        assert rows and rows[0]["run_id"] == "r1" and rows[0]["scenario"].startswith("'=")
        for row in rows:
            for cell in row.values():
                assert not cell.lstrip().startswith(("=", "@", "+")), cell
        assert not {"y_true", "y_prob", "row_id", "id"} & set(rows[0])
    auroc = [r for r in _rows(files["overall_metrics.csv"])
             if r["metric"] == "auroc" and r["cohort"] == "Evaluation"][0]
    assert auroc["value"] == "" and auroc["status"] == "unavailable" and "class" in auroc["reason"]
    groups = {r["group"] for r in _rows(files["subgroup_metrics.csv"])}
    assert groups == {"'=HYPERLINK(1)", "'  -2+3", "ok"}
    kinds = {r["data_kind"] for r in _rows(files["calibration_bins.csv"])}
    assert kinds == {"actual", "original", "simulated (artificial)"}


def test_unlabeled_export_marks_unavailable():
    files = export_aggregate_tables(_analysis(None), SETTINGS)
    rows = _rows(files["calibration_bins.csv"])
    assert any(r["status"] == "unavailable" and r["reason"] for r in rows)


def test_identifier_like_levels_are_not_exported():
    a = _analysis()
    names = pd.Series([f"person{i}" for i in range(25)])
    y, p = np.tile([0, 1], 13)[:25], np.linspace(0, 1, 25)
    a["subgroups"] = [compute_subgroup_metrics(names, y, p, cohort="Reference")]
    a["shift"] = compute_shift(pd.DataFrame({"n": names}), pd.DataFrame({"n": names}),
                               {"n": "categorical"}, p, p)
    a["findings"] = build_descriptive_findings(a)
    files = export_aggregate_tables(a, SETTINGS)
    assert all(b"person" not in data for data in files.values())
    assert b"identifier-like" in files["subgroup_metrics.csv"]
    assert b"identifier-like" in files["categorical_shift.csv"]


def test_large_roc_display_is_capped_without_changing_auroc():
    from shiftcheck.plots import MAX_ROC_POINTS, build_roc_figure

    rng = np.random.default_rng(0)
    p = rng.random(100_000)
    m = compute_core_metrics((rng.random(100_000) < p).astype(int), p)
    fig = build_roc_figure(m.roc, m.auroc.value)
    assert len(fig.data[0].x) <= MAX_ROC_POINTS < len(m.roc.fpr)
    assert "display shows" in fig.layout.title.text
    assert fig.data[0].x[0] == 0 and fig.data[0].x[-1] == 1
