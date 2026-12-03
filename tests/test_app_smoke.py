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
    at.radio(key="mode").set_value("Built-in demonstration").run()
    assert not at.exception
    assert any("Click **Run Evaluation**" in i.value for i in at.info)
    at.radio(key="mode").set_value("Two-dataset comparison").run()
    assert not at.exception
    assert any("Upload both CSV files" in i.value for i in at.info)


# --- T010: ROC chart in the end-to-end path -------------------------------------
def _roc_charts(at):
    # Calibration introduces a second Plotly figure; keep ROC checks specific.
    import json
    return [c for c in at.get("plotly_chart")
            if json.loads(c.proto.spec)["layout"]["xaxis"]["title"]["text"].startswith("False positive rate")]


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


# --- T011: two-dataset comparison (independent mappings, unlabeled evaluation) --
# Hand values. Reference mixed_reference.csv: Brier .4/6=0.067, AUROC 1.000, mean
# risk 2.8/6=0.467, prevalence 0.500. Evaluation y=[1,0,1,0], p=[.3,.6,.9,.2]
# (columns label/risk): Brier 0.225, AUROC 0.750, mean risk 0.500.
EVAL_LABELED = b"label,risk\n1,0.3\n0,0.6\n1,0.9\n0,0.2\n"


def _tables(at):
    return [dict(zip(t.value.index, t.value["Value"])) for t in at.table]


def _cmp_app(app_path, fixture_dir, ev_name="eval.csv", ev_data=EVAL_LABELED):
    at = _new(app_path)
    at.radio(key="mode").set_value("Two-dataset comparison").run()
    at.file_uploader(key="ref_upload").upload(
        "ref.csv", (fixture_dir / "mixed_reference.csv").read_bytes()
    )
    at = at.run()
    at.file_uploader(key="ev_upload").upload(ev_name, ev_data)
    return at.run()


def _map_ref(at):
    _select(at, "ref_outcome_col", "y_true")
    return _select(at, "ref_prob_col", "y_prob")


def test_two_cohort_labeled_labeled_end_to_end(app_path, fixture_dir):
    at = _cmp_app(app_path, fixture_dir)
    at = _map_ref(at)
    assert at.button(key="run_cmp").disabled  # evaluation mapping not yet chosen
    _select(at, "ev_outcome_col", "label")
    at = _select(at, "ev_prob_col", "risk")
    assert any("same positive event" in e.value for e in at.error)
    assert at.button(key="run_cmp").disabled
    at = at.checkbox(key="same_event").check().run()
    assert not at.button(key="run_cmp").disabled
    assert len(at.table) == 0  # nothing until Run
    at = at.button(key="run_cmp").click().run()
    assert not at.exception
    ref, ev = _tables(at)
    assert ref["Observations (n)"] == "6" and ev["Observations (n)"] == "4"
    assert ref["Brier score"] == "0.067" and ref["AUROC"] == "1.000"
    assert ref["Mean predicted risk"] == "0.467" and ref["Observed prevalence"] == "0.500"
    assert ev["Brier score"] == "0.225" and ev["AUROC"] == "0.750"
    headers = [s.value for s in at.subheader]
    assert "Reference cohort (labeled)" in headers and "Evaluation cohort (labeled)" in headers
    assert len(_roc_charts(at)) == 2


def test_two_cohort_unlabeled_with_probabilities_shows_only_mean_risk(app_path, fixture_dir):
    unl = (fixture_dir / "binary_labeled.csv").read_bytes()  # y_true is ignored: declared unlabeled
    at = _cmp_app(app_path, fixture_dir, "u.csv", unl)
    at = _map_ref(at)
    _select(at, "ev_outcome_col", "(no outcome column — fully unlabeled)")
    at = _select(at, "ev_prob_col", "y_prob")
    assert at.button(key="run_cmp").disabled  # event meaning must still be declared
    at = at.checkbox(key="same_event").check().run()
    at = at.button(key="run_cmp").click().run()
    ref, ev = _tables(at)
    assert ref["Brier score"] == "0.067"
    assert ev["Mean predicted risk"] == "0.500"
    for k in ("Observations (n)", "Events", "Non-events", "Observed prevalence", "Brier score", "AUROC"):
        assert ev[k].startswith("N/A — ") and "unlabeled" in ev[k]
    assert len(_roc_charts(at)) == 1  # reference only
    assert any("fully unlabeled" in i.value and "never treated as zero" in i.value for i in at.info)
    assert "Evaluation cohort (unlabeled)" in [s.value for s in at.subheader]


def test_two_cohort_feature_only_unlabeled_without_probabilities(app_path, fixture_dir):
    feat = (fixture_dir / "unlabeled_features.csv").read_bytes()
    at = _cmp_app(app_path, fixture_dir, "f.csv", feat)
    at = _map_ref(at)
    _select(at, "ev_outcome_col", "(no outcome column — fully unlabeled)")
    at = _select(at, "ev_prob_col", "(no probability column — features only)")
    # No event semantics to declare, so no confirmation is needed.
    assert not at.button(key="run_cmp").disabled
    at = at.button(key="run_cmp").click().run()
    assert not at.exception
    ref, ev = _tables(at)
    assert ref["Brier score"] == "0.067"
    for v in ev.values():
        assert v.startswith("N/A — ")  # nothing becomes 0 or a number
    assert any("rows retained: 4" in c.value for c in at.caption)
    assert len(_roc_charts(at)) == 1


def test_two_cohort_mapping_must_be_explicit_and_labels_complete(app_path, fixture_dir):
    at = _cmp_app(app_path, fixture_dir, "p.csv", (fixture_dir / "invalid_label_partial.csv").read_bytes())
    # Nothing is defaulted: reference and evaluation choices are required.
    assert any("outcome column is required" in e.value for e in at.error)
    at = _map_ref(at)
    assert any("choose an outcome column" in e.value for e in at.error)
    at = _select(at, "ev_outcome_col", "y_true")
    at = _select(at, "ev_prob_col", "y_prob")
    assert any("missing or blank label" in e.value for e in at.error)  # partial labels rejected
    assert at.button(key="run_cmp").disabled and len(at.table) == 0


def test_two_cohort_string_event_needs_explicit_positive_and_declaration(app_path, fixture_dir):
    ev = b"y,s\nno,0.2\nyes,0.7\nno,0.3\n"
    at = _cmp_app(app_path, fixture_dir, "s.csv", ev)
    at = _map_ref(at)
    _select(at, "ev_outcome_col", "y")
    at = _select(at, "ev_prob_col", "s")
    assert any("positive event" in e.value for e in at.error) and at.button(key="run_cmp").disabled
    at = _select(at, "ev_pos_y", "yes")
    at = at.checkbox(key="same_event").check().run()
    at = at.button(key="run_cmp").click().run()
    _, evt = _tables(at)
    assert evt["Events"] == "1" and evt["Brier score"] == "0.073"  # (.04+.09+.09)/3 = .22/3


def test_two_cohort_results_cleared_on_any_change(app_path, fixture_dir):
    at = _cmp_app(app_path, fixture_dir)
    at = _map_ref(at)
    _select(at, "ev_outcome_col", "label")
    at = _select(at, "ev_prob_col", "risk")
    at = at.checkbox(key="same_event").check().run()
    at = at.button(key="run_cmp").click().run()
    assert len(at.table) == 2
    at = at.checkbox(key="same_event").uncheck().run()
    assert len(at.table) == 0
    at = at.checkbox(key="same_event").check().run()
    assert len(at.table) == 0  # no resurrection; Run must be clicked again
    at = at.button(key="run_cmp").click().run()
    at = _select(at, "ev_prob_col", "label")  # not a probability column
    assert len(at.table) == 0 and at.button(key="run_cmp").disabled
