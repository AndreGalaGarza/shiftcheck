"""T016 calibration plot, shared reference bins and invalidation checks."""
import json
from streamlit.testing.v1 import AppTest
from shiftcheck.calibration import calibration_table, make_calibration_edges
from shiftcheck.plots import build_calibration_figure


def test_figure_omits_empty_and_unavailable_bins():
    edges = make_calibration_edges([.1, .2, .6, .8], 2)
    table = calibration_table(edges, [1, 1], [.7, .8], cohort="Evaluation")
    unavailable = calibration_table(edges, None, [.2], cohort="Unlabeled")
    fig = build_calibration_figure([table, unavailable]).to_plotly_json()
    assert len(fig["data"]) == 2
    assert list(fig["data"][0]["x"]) == [0, 1] and list(fig["data"][0]["y"]) == [0, 1]
    assert list(fig["data"][1]["x"]) == [.75] and list(fig["data"][1]["y"]) == [1.0]
    assert list(fig["layout"]["xaxis"]["range"]) == [0, 1]
    assert list(fig["layout"]["yaxis"]["range"]) == [0, 1]


def test_standalone_calibration_and_bin_change_invalidates(app_path):
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    at.checkbox(key="use_example").check().run()
    at.selectbox(key="outcome_col").select("outcome").run()
    at.selectbox(key="prob_col").select("predicted_probability").run()
    at.button(key="run").click().run()
    assert not at.exception
    assert any("Bin counts sum to 4 of 4" in c.value for c in at.caption)
    charts = [json.loads(c.proto.spec) for c in at.get("plotly_chart")]
    assert any(x["layout"]["xaxis"]["title"]["text"] == "Mean predicted probability" for x in charts)
    at.slider(key="cal_bins").set_value(4).run()
    assert len(at.table) == 0 and not at.exception


def test_comparison_reuses_reference_bins_for_unlabeled_evaluation(app_path):
    ref = b"y,p\n0,.2\n1,.3\n0,.4\n1,.5\n"
    ev = b"p\n0\n1\n"
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    at.radio(key="mode").set_value("Two-dataset comparison").run()
    at.file_uploader(key="ref_upload").upload("ref.csv", ref); at.run()
    at.file_uploader(key="ev_upload").upload("eval.csv", ev); at.run()
    at.selectbox(key="ref_outcome_col").select("y").run()
    at.selectbox(key="ref_prob_col").select("p").run()
    at.selectbox(key="ev_outcome_col").select("(no outcome column — fully unlabeled)").run()
    at.selectbox(key="ev_prob_col").select("p").run()
    at.checkbox(key="same_event").check().run()
    at.button(key="run_cmp").click().run()
    assert not at.exception
    cal = at.session_state["comparison_result"]["calibration"]
    assert cal["source"] == "reference predictions only"
    assert sum(r["n"] for r in cal["tables"][0]["bins"]) == 4
    assert cal["tables"][1]["status"] == "unavailable"
    charts = [json.loads(c.proto.spec) for c in at.get("plotly_chart")]
    calibration = next(c for c in charts if c["layout"]["xaxis"]["title"]["text"] == "Mean predicted probability")
    assert len(calibration["data"]) == 2  # diagonal + reference; no unlabeled trace
