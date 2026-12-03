"""T023 stress UI: artificial labeling, invariants and invalidation."""
import pytest
from streamlit.testing.v1 import AppTest


def test_standalone_identity_nonidentity_and_slider_invalidation(app_path):
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    at.checkbox(key="use_example").check().run()
    at.selectbox(key="outcome_col").select("outcome").run()
    at.selectbox(key="prob_col").select("predicted_probability").run()
    assert at.slider(key="stress_sa_a").value == 0 and at.slider(key="stress_sa_b").value == 1
    assert any("ARTIFICIAL PROBABILITY TRANSFORMATION" in x.value for x in at.markdown)
    at.button(key="run").click().run(); assert not at.exception
    result = at.session_state["standalone_result"]
    x = result["stress"]
    assert x["original"].brier.value == pytest.approx(.225)
    assert x["distorted"].brier.value == pytest.approx(.225)
    assert x["tables"][0]["edges"] == x["tables"][1]["edges"] == result["calibration"]["edges"]
    at.slider(key="stress_sa_b").set_value(2.0).run()
    assert len(at.table) == 0
    at.button(key="run").click().run(); assert not at.exception
    x = at.session_state["standalone_result"]["stress"]
    expected = ((1/82)**2 + (1/17)**2 + (9/13)**2 + (49/58)**2)/4
    assert x["original"].brier.value == pytest.approx(.225, abs=1e-12)
    assert x["distorted"].brier.value == pytest.approx(expected, abs=1e-12)
    assert x["original"].auroc.value == x["distorted"].auroc.value


def test_unlabeled_comparison_disables_stress(app_path):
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
    assert any("Stress testing requires a labeled" in x.value for x in at.info)
    assert not any(x.key == "stress_cmp_a" for x in at.slider)
    at.button(key="run_cmp").click().run()
    assert not at.exception and at.session_state["comparison_result"]["stress"] is None



def test_comparison_stress_keeps_reference_metrics_and_edges(app_path):
    ref = b"y,p\n0,.1\n1,.8\n1,.4\n0,.7\n"
    ev = b"label,risk\n0,.2\n1,.8\n"
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    at.radio(key="mode").set_value("Two-dataset comparison").run()
    at.file_uploader(key="ref_upload").upload("ref.csv", ref); at.run()
    at.file_uploader(key="ev_upload").upload("eval.csv", ev); at.run()
    at.selectbox(key="ref_outcome_col").select("y").run()
    at.selectbox(key="ref_prob_col").select("p").run()
    at.selectbox(key="ev_outcome_col").select("label").run()
    at.selectbox(key="ev_prob_col").select("risk").run()
    at.checkbox(key="same_event").check().run()
    at.button(key="run_cmp").click().run(); assert not at.exception
    before = at.session_state["comparison_result"]
    reference = before["cohorts"][0]["metrics"].to_dict()
    edges = before["calibration"]["edges"]
    at.slider(key="stress_cmp_b").set_value(2.0).run()
    assert len(at.table) == 0
    at.button(key="run_cmp").click().run(); assert not at.exception
    after = at.session_state["comparison_result"]
    assert after["cohorts"][0]["metrics"].to_dict() == reference
    assert after["calibration"]["edges"] == edges
    assert all(t["edges"] == edges for t in after["stress"]["tables"])
    assert after["stress"]["distorted"].brier.value == pytest.approx(1/289, abs=1e-12)
