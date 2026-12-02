"""T009 app smoke tests: upload -> validation -> Run Evaluation -> metrics.

Headless Streamlit AppTest; no server, no network. Expected numbers are hand
derived (Brier 0.225 and AUROC 0.75 for y=[0,1,1,0], p=[.1,.8,.4,.7]).
"""

import pytest
from streamlit.testing.v1 import AppTest


def _new(app_path):
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    assert not at.exception
    return at


def _metric_rows(at):
    """Rendered metric table as {metric: value text}."""
    assert len(at.table) == 1
    df = at.table[0].value
    return dict(zip(df.index, df["Value"]))


def _select(at, key, value):
    at.selectbox(key=key).select(value)
    return at.run()


def _upload(at, name, data):
    at.file_uploader(key="upload").upload(name, data)
    return at.run()


def _button(at):
    return at.button(key="run")


def test_no_results_before_input(app_path):
    at = _new(app_path)
    assert len(at.table) == 0 and not at.button
    assert any("begin" in i.value for i in at.info)


def test_example_end_to_end_exact_values(app_path):
    at = _new(app_path)
    at.checkbox(key="use_example").check().run()
    assert not at.exception
    assert len(at.table) == 0
    # Probability column must be chosen explicitly; Run stays disabled until valid.
    assert any("probability column is required" in e.value for e in at.error)
    assert _button(at).disabled
    _select(at, "outcome_col", "outcome")
    at = _select(at, "prob_col", "predicted_probability")
    assert all("For public" in e.value for e in at.error)  # only the privacy banner
    assert not _button(at).disabled
    assert len(at.table) == 0  # valid inputs alone show nothing until Run
    _button(at).click().run()
    assert not at.exception
    rows = _metric_rows(at)
    assert rows == {
        "Observations (n)": "4",
        "Events": "2",
        "Non-events": "2",
        "Observed prevalence": "0.500",
        "Mean predicted risk": "0.500",
        "Brier score": "0.225",
        "AUROC": "0.750",
    }


def _run_example(app_path):
    at = _new(app_path)
    at.checkbox(key="use_example").check().run()
    _select(at, "outcome_col", "outcome")
    at = _select(at, "prob_col", "predicted_probability")
    _button(at).click().run()
    assert len(at.table) == 1
    return at


def test_changing_mapping_clears_results_immediately(app_path):
    at = _run_example(app_path)
    at = _select(at, "outcome_col", "id")  # not a valid binary outcome mapping
    assert len(at.table) == 0
    assert _button(at).disabled
    # Going back does not resurrect the old result; Run must be clicked again.
    at = _select(at, "outcome_col", "outcome")
    assert len(at.table) == 0
    _button(at).click().run()
    assert _metric_rows(at)["Brier score"] == "0.225"


def test_changing_data_source_clears_results(app_path):
    at = _run_example(app_path)
    at = _upload(at, "other.csv", b"y,p\n0,0.2\n1,0.9\n")
    assert len(at.table) == 0


def test_invalid_probability_file_gives_error_and_no_metrics(app_path, fixture_dir):
    at = _new(app_path)
    at = _upload(at, "bad.csv", (fixture_dir / "invalid_prob_out_of_range.csv").read_bytes())
    _select(at, "outcome_col", "y_true")
    at = _select(at, "prob_col", "y_prob")
    assert any("[0, 1]" in e.value for e in at.error)
    assert len(at.table) == 0
    assert _button(at).disabled
    # Error text states counts, not cell values.
    assert not at.exception


@pytest.mark.parametrize(
    "name,data,fragment",
    [
        ("empty.csv", b"", "empty"),
        ("dup.csv", b"a,a\n1,2\n", "Duplicate column"),
        ("ragged.csv", b"a,b\n1,2,3\n", "Malformed"),
        ("hdr.csv", b"a,b\n", "no data rows"),
    ],
)
def test_rejected_files_show_error_near_upload_without_metrics(app_path, name, data, fragment):
    at = _new(app_path)
    at = _upload(at, name, data)
    assert not at.exception
    assert any("Upload rejected" in e.value and fragment in e.value for e in at.error)
    assert len(at.table) == 0 and not at.button


def test_string_labels_require_explicit_positive(app_path, fixture_dir):
    at = _new(app_path)
    at = _upload(at, "s.csv", (fixture_dir / "string_labels_needs_positive.csv").read_bytes())
    _select(at, "outcome_col", "y_true")
    at = _select(at, "prob_col", "y_prob")
    assert any("positive event" in e.value for e in at.error)
    assert _button(at).disabled
    at = _select(at, "pos_y_true", "yes")
    assert _button(at).disabled is False
    _button(at).click().run()
    rows = _metric_rows(at)
    # y=[no,yes,yes,no], p=[.2,.7,.6,.3]: prevalence .5; Brier=(.04+.09+.16+.09)/4=.095
    assert rows["Events"] == "2" and rows["Brier score"] == "0.095"
    assert rows["AUROC"] == "1.000"


def test_one_class_shows_na_reason_not_zero(app_path, fixture_dir):
    at = _new(app_path)
    at = _upload(at, "o.csv", (fixture_dir / "one_class_negative.csv").read_bytes())
    _select(at, "outcome_col", "y_true")
    at = _select(at, "prob_col", "y_prob")
    _button(at).click().run()
    rows = _metric_rows(at)
    assert rows["AUROC"].startswith("N/A — ") and "one outcome class" in rows["AUROC"]
    assert rows["Brier score"] == "0.075" and rows["Observed prevalence"] == "0.000"
    assert any("Only one outcome class" in w.value for w in at.warning)


def test_unlabeled_cohort_only_mean_risk(app_path, fixture_dir):
    at = _new(app_path)
    at = _upload(at, "u.csv", (fixture_dir / "binary_labeled.csv").read_bytes())
    at = _select(at, "prob_col", "y_prob")  # outcome defaults to "fully unlabeled"
    _button(at).click().run()
    rows = _metric_rows(at)
    assert rows["Mean predicted risk"] == "0.500"
    for k in ("Observations (n)", "Events", "Brier score", "AUROC", "Observed prevalence"):
        assert rows[k].startswith("N/A — ") and "unlabeled" in rows[k]


def test_other_modes_do_not_throw(app_path):
    at = _new(app_path)
    for mode in ("Built-in demonstration", "Two-dataset comparison"):
        at.radio(key="mode").set_value(mode).run()
        assert not at.exception
        assert any("not available yet" in i.value for i in at.info)


# --- T010: ROC chart in the end-to-end path -------------------------------------
def _roc_charts(at):
    return at.get("plotly_chart")


def test_valid_labeled_example_shows_metrics_and_roc(app_path):
    import json

    at = _run_example(app_path)
    charts = _roc_charts(at)
    assert len(charts) == 1
    spec = json.loads(charts[0].proto.spec)
    roc, diag = spec["data"]
    assert spec["layout"]["xaxis"]["title"]["text"].startswith("False positive rate")
    assert spec["layout"]["yaxis"]["title"]["text"].startswith("True positive rate")
    # y=[0,1,1,0], p=[.1,.8,.4,.7]: descending .8(1) .7(0) .4(1) .1(0)
    # -> (0,0),(0,.5),(.5,.5),(.5,1),(1,1); area 0.75 = displayed AUROC.
    assert list(zip(roc["x"], roc["y"])) == [(0, 0), (0, 0.5), (0.5, 0.5), (0.5, 1), (1, 1)]
    assert "AUROC 0.750" in roc["name"]
    assert diag["x"] == diag["y"] == [0, 1]


def test_no_roc_before_run_or_after_input_change(app_path):
    at = _new(app_path)
    at.checkbox(key="use_example").check().run()
    _select(at, "outcome_col", "outcome")
    at = _select(at, "prob_col", "predicted_probability")
    assert len(_roc_charts(at)) == 0
    _button(at).click().run()
    assert len(_roc_charts(at)) == 1
    at = _select(at, "prob_col", "id")  # mapping change invalidates results
    assert len(_roc_charts(at)) == 0


def test_one_class_and_unlabeled_show_reason_not_chart(app_path, fixture_dir):
    at = _new(app_path)
    at = _upload(at, "o.csv", (fixture_dir / "one_class_negative.csv").read_bytes())
    _select(at, "outcome_col", "y_true")
    at = _select(at, "prob_col", "y_prob")
    _button(at).click().run()
    assert len(_roc_charts(at)) == 0
    assert any("ROC curve not shown" in i.value and "one outcome class" in i.value for i in at.info)

    at = _new(app_path)
    at = _upload(at, "u.csv", (fixture_dir / "binary_labeled.csv").read_bytes())
    at = _select(at, "prob_col", "y_prob")
    _button(at).click().run()
    assert len(_roc_charts(at)) == 0
    assert any("ROC curve not shown" in i.value and "unlabeled" in i.value for i in at.info)
