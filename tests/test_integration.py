"""T033/T034 end-to-end journeys with independent checks of supporting results."""
import csv
import io
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from sklearn.metrics import brier_score_loss, roc_auc_score
from streamlit.testing.v1 import AppTest

from shiftcheck import demo
from shiftcheck.exports import export_aggregate_tables


def _app(app_path, mode=None):
    at = AppTest.from_file(str(app_path), default_timeout=120).run()
    if mode:
        at.radio(key="mode").set_value(mode).run()
    return at


def _downloads(at):
    return at.get("download_button")


def _independent_ks(a, b):
    grid = np.union1d(a, b)
    fa = np.searchsorted(np.sort(a), grid, side="right") / len(a)
    fb = np.searchsorted(np.sort(b), grid, side="right") / len(b)
    return float(np.max(np.abs(fa - fb)))


def _independent_tvd(a, b):
    levels = set(a) | set(b)
    return 0.5 * sum(abs(a.count(v) / len(a) - b.count(v) / len(b)) for v in levels)


def test_demo_journey_supporting_results_match_independent_arithmetic(app_path):
    at = _app(app_path, "Built-in demonstration")
    at.radio(key="demo_scenario").set_value(demo.AGE_SHIFT).run()
    at.selectbox(key="subgroup_demo").select("race").run()
    assert not _downloads(at)  # no stale or premature downloads
    at.button(key="run_demo").click().run()
    assert not at.exception
    res = at.session_state["demo_result"]
    ref = pd.read_csv(demo.DATA_DIR / demo.REFERENCE_FILE)
    ev = pd.read_csv(demo.DATA_DIR / demo.SCENARIOS[demo.AGE_SHIFT])
    shift = res["shift"]
    assert shift["prediction"]["ks"] == pytest.approx(_independent_ks(ref.y_prob, ev.y_prob), abs=1e-12)
    assert len(shift["numeric"]) == 7 and len(shift["categorical"]) == 3
    for item in shift["numeric"]:
        f = item["feature"]
        assert item["ks"] == pytest.approx(_independent_ks(ref[f], ev[f]), abs=1e-12)
    for item in shift["categorical"]:
        f = item["feature"]
        a, b = (list(x[f].fillna("Missing").astype(str)) for x in (ref, ev))
        assert item["tvd"] == pytest.approx(_independent_tvd(a, b), abs=1e-12)
    for table, frame in zip(res["subgroups"], (ref, ev)):
        assert sum(r["n"] for r in table["rows"]) == len(frame)
        for row in table["rows"]:
            key = frame.race.fillna("Unknown/Missing")
            part = frame[key == row["group"]]
            assert row["n"] == len(part) and row["events"] == part.y_true.sum()
            assert row["brier"].value == pytest.approx(brier_score_loss(part.y_true, part.y_prob), abs=1e-12)
            if part.y_true.nunique() == 2:
                assert row["auroc"].value == pytest.approx(roc_auc_score(part.y_true, part.y_prob), abs=1e-12)
    assert len(_downloads(at)) == 9  # 7 tables + extended_metrics.csv + HTML report
    codes = {f["code"] for f in res["findings"]}
    assert {"CONSTRUCTED_SHIFT", "SHIFT_KS", "SHIFT_TVD", "ARTIFICIAL_BRIER"} <= codes
    files = export_aggregate_tables(res, res["settings"])
    for data in files.values():
        rows = list(csv.DictReader(io.StringIO(data.decode())))
        assert len(rows) < 1000 and rows[0]["scenario"] == demo.AGE_SHIFT
        assert b"ref-0" not in data and b"cmp-0" not in data
    at.selectbox(key="subgroup_demo").select("gender").run()  # setting change
    assert "demo_result" not in at.session_state and not _downloads(at)


def _standalone(app_path, data):
    at = _app(app_path)
    at.file_uploader(key="upload").upload("s.csv", data); at.run()
    at.selectbox(key="outcome_col").select("y").run()
    at.selectbox(key="prob_col").select("p").run()
    return at


def test_standalone_journey_many_groups_missing_and_chart_filter(app_path):
    lines = ["y,p,g,pid"] + [f"{i % 2},{(i + 1) / 50},g{i % 21},person{i}" for i in range(42)] + ["0,0.5,,personX", "1,0.6,,personY"]
    at = _standalone(app_path, "\n".join(lines).encode())
    at.selectbox(key="id_col").select("pid").run()
    key = [s.key for s in at.selectbox if str(s.key).startswith("subgroup_")][0]
    assert "pid" not in at.selectbox(key=key).options
    at.selectbox(key=key).select("g").run()
    at.button(key="run").click().run()
    assert not at.exception
    res = at.session_state["standalone_result"]
    rows = res["subgroups"][0]["rows"]
    assert len(rows) == 22 and sum(r["n"] for r in rows) == 44
    assert rows[-1]["group"] == "Unknown/Missing"
    assert any("more than 20" in w.value for w in at.warning)
    assert any("standalone evaluation has none" in i.value for i in at.info)
    chart = [m for m in at.multiselect if str(m.key).startswith("levels_")][0]
    chart.set_value(["g0"]).run()
    assert len(at.session_state["standalone_result"]["subgroups"][0]["rows"]) == 22
    exported = export_aggregate_tables(res, res["settings"])
    assert all(b"person" not in data for data in exported.values())
    assert "numeric_shift.csv" not in exported and len(_downloads(at)) == len(exported) + 1  # + HTML report


def test_numeric_subgroup_requires_explicit_declaration(app_path):
    at = _standalone(app_path, b"y,p,code\n0,.1,1\n1,.9,2\n")
    key = [s.key for s in at.selectbox if str(s.key).startswith("subgroup_")][0]
    at.selectbox(key=key).select("code").run()
    at.button(key="run").click().run()
    assert at.session_state["standalone_result"]["subgroups"] == []
    at.checkbox(key=f"{key}_numeric_code").check().run()
    assert "standalone_result" not in at.session_state
    at.button(key="run").click().run()
    assert len(at.session_state["standalone_result"]["subgroups"][0]["rows"]) == 2


def test_invalid_upload_shows_error_without_results(app_path):
    at = _standalone(app_path, b"y,p\n0,1.5\n1,.9\n")
    assert any("outside [0, 1]" in e.value for e in at.error)
    assert at.button(key="run").disabled and not _downloads(at)


@pytest.mark.parametrize("features_only", [False, True])
def test_unlabeled_comparison_journey(app_path, fixture_dir, features_only):
    at = _app(app_path, "Two-dataset comparison")
    ref = (fixture_dir / "mixed_reference.csv").read_bytes()
    if features_only:
        ev = (fixture_dir / "unlabeled_features.csv").read_bytes()
    else:
        ev = pd.read_csv(io.BytesIO(ref)).drop(columns="y_true").to_csv(index=False).encode()
    at.file_uploader(key="ref_upload").upload("r.csv", ref); at.run()
    at.file_uploader(key="ev_upload").upload("e.csv", ev); at.run()
    at.selectbox(key="ref_outcome_col").select("y_true").run()
    at.selectbox(key="ref_prob_col").select("y_prob").run()
    at.selectbox(key="ref_id_col").select("id").run()
    at.selectbox(key="ev_outcome_col").select("(no outcome column — fully unlabeled)").run()
    at.selectbox(key="ev_prob_col").select(
        "(no probability column — features only)" if features_only else "y_prob").run()
    at.selectbox(key="ev_id_col").select("id").run()
    if not features_only:
        at.checkbox(key="same_event").check().run()
    key = [s.key for s in at.selectbox if str(s.key).startswith("subgroup_cmp")][0]
    at.selectbox(key=key).select("race").run()
    at.button(key="run_cmp").click().run()
    assert not at.exception
    res = at.session_state["comparison_result"]
    assert res["stress"] is None
    assert [t["status"] for t in res["subgroups"]] == ["valid", "unavailable"]
    prediction = res["shift"]["prediction"]
    assert prediction["status"] == ("unavailable" if features_only else "valid")
    assert {c["feature"] for c in res["shift"]["categorical"]} >= {"race", "gender"}
    assert "id" not in res["features"]
    assert len(_downloads(at)) == 9  # 7 tables + extended_metrics.csv + HTML report


def test_labeled_comparison_journey(app_path, fixture_dir):
    at = _app(app_path, "Two-dataset comparison")
    ref = (fixture_dir / "mixed_reference.csv").read_bytes()
    ev = (fixture_dir / "mixed_comparison_shifted.csv").read_bytes()
    at.file_uploader(key="ref_upload").upload("r.csv", ref); at.run()
    at.file_uploader(key="ev_upload").upload("e.csv", ev); at.run()
    for k, v in (("ref_outcome_col", "y_true"), ("ref_prob_col", "y_prob"),
                 ("ev_outcome_col", "y_true"), ("ev_prob_col", "y_prob")):
        at.selectbox(key=k).select(v).run()
    at.checkbox(key="same_event").check().run()
    at.button(key="run_cmp").click().run()
    at.button(key="run_cmp").click().run()  # repeated Run is fine
    assert not at.exception
    res = at.session_state["comparison_result"]
    assert res["shift"] and res["stress"] and len(res["cohorts"]) == 2
    assert any("No subgroup variable selected" in i.value for i in at.info)


def test_upload_previews_event_note_and_categorical_missing_rates(app_path, fixture_dir):
    at = _app(app_path, "Two-dataset comparison")
    data = (fixture_dir / "mixed_reference.csv").read_bytes()
    at.file_uploader(key="ref_upload").upload("r.csv", data); at.run()
    at.file_uploader(key="ev_upload").upload("e.csv", data); at.run()
    assert len(at.dataframe) == 2  # one bounded preview per cohort
    assert all(len(d.value) <= 5 for d in at.dataframe)
    assert sum("positive event you map" in c.value for c in at.caption) == 2
    for k, v in (("ref_outcome_col", "y_true"), ("ref_prob_col", "y_prob"),
                 ("ev_outcome_col", "y_true"), ("ev_prob_col", "y_prob")):
        at.selectbox(key=k).select(v).run()
    at.checkbox(key="same_event").check().run()
    at.button(key="run_cmp").click().run()
    table = [d.value for d in at.dataframe if "TVD" in d.value.columns][0]
    assert all("%" in v for v in table["Ref missing"])


def test_demo_extended_statistics_are_present_deterministic_and_nested_cohorts_not_contrasted():
    """P2: intervals and calibration regression flow through analyze() for the bundled demo."""
    from shiftcheck import demo
    from shiftcheck.analysis import analyze
    from shiftcheck.validation import validate_cohort
    ref_df, _ = demo.load_file(demo.REFERENCE_FILE)
    ev_df, _ = demo.load_file(demo.SCENARIOS[demo.AGE_SHIFT])
    ref = validate_cohort(ref_df, demo.MAPPING, cohort="Reference")
    ev = validate_cohort(ev_df, demo.MAPPING, cohort="Evaluation")
    kw = dict(n_bins=10, stress=(-1.0, 1.0), contrast_independent=True)
    one, two = analyze(ref, ev, **kw), analyze(ref, ev, **kw)
    for part in one["cohorts"]:
        ext = part["extended"]
        auc = ext["intervals"]["auroc"]
        assert auc["status"] == "valid" and auc["lower"] < part["metrics"].auroc.value < auc["upper"]
        assert ext["bootstrap"]["b"] == 1000 and ext["bootstrap"]["seed"] in (42, 43)
        assert ext["calibration_fit"]["calibration_slope"]["status"] == "valid"
    assert one["cohorts"][0]["extended"]["intervals"] == two["cohorts"][0]["extended"]["intervals"]
    assert one["contrasts"]["status"] == "valid" and len(one["contrasts"]["rows"]) == 2
    for table in one["calibration"]["tables"]:
        assert all(r["rate_lower"] <= r["observed_rate"] <= r["rate_upper"] for r in table["bins"] if r["n"])
    ext = one["stress"]["extended"]
    # a uniform downward shift of log-odds by 1 lowers the fitted CITL by ~1 (slope stays near 1)
    d = (ext["distorted"]["calibration_fit"]["calibration_in_the_large"]["value"]
         - ext["original"]["calibration_fit"]["calibration_in_the_large"]["value"])
    assert d == pytest.approx(1.0, abs=1e-6)  # y ~ offset(logit q) with logit q = logit p - 1 => a' = a + 1
    withheld = analyze(ref, ev, n_bins=10, contrast_independent=False, contrast_note="shared IDs")
    assert withheld["contrasts"]["status"] == "unavailable" and "shared IDs" in withheld["contrasts"]["reason"]



def test_few_event_warning_and_na_reasons_render():
    """show_extended: caution under 50 events; unavailable statistics show N/A with a reason."""
    from streamlit.testing.v1 import AppTest

    def script():
        import pandas as pd
        import streamlit as st  # noqa: F401
        from shiftcheck.analysis import analyze
        from shiftcheck.validation import CohortMapping, validate_cohort
        from ui_tabs import show_extended
        n = 60
        df = pd.DataFrame({"y_true": [int(i % 12 == 0) for i in range(n)],
                           "y_prob": [(i + 1) / (n + 1) for i in range(n)]})
        cohort = validate_cohort(df, CohortMapping(outcome_column="y_true", probability_column="y_prob"),
                                 cohort="Evaluation")
        show_extended(analyze(None, cohort, n_bins=5)["cohorts"][0])

    at = AppTest.from_function(script, default_timeout=60).run()
    assert not at.exception
    assert any("Only 5 events" in w.value for w in at.warning)
    tables = [df.value for df in at.dataframe]
    assert any("Calibration slope" in str(t.index.tolist()) for t in tables)
