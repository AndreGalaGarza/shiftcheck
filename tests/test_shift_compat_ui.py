"""T012 UI checks using synthetic files and aggregate-only ID warnings."""
import json
from streamlit.testing.v1 import AppTest


def test_comparison_features_ids_and_stale_results(app_path):
    ref = b"person,y,p,age,code\nsecret-A,0,.1,30,0\nsecret-A,1,.8,40,1\nsecret-B,1,.4,50,0\nsecret-C,0,.7,60,1\n"
    ev = b"person,label,risk,age,code\nsecret-A,0,.2,31,1\nsecret-D,1,.9,41,0\n"
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    at.radio(key="mode").set_value("Two-dataset comparison").run()
    at.file_uploader(key="ref_upload").upload("ref.csv", ref); at.run()
    at.file_uploader(key="ev_upload").upload("eval.csv", ev); at.run()
    at.selectbox(key="ref_outcome_col").select("y").run()
    at.selectbox(key="ref_prob_col").select("p").run()
    at.selectbox(key="ev_outcome_col").select("label").run()
    at.selectbox(key="ev_prob_col").select("risk").run()
    at.checkbox(key="same_event").check().run()
    at.selectbox(key="ref_id_col").select("person").run()
    at.selectbox(key="ev_id_col").select("person").run()
    assert not at.exception
    feature = next(w for w in at.multiselect if w.label == "Features to compare")
    assert set(feature.options) == {"age (numeric)", "code (numeric)"}
    displayed = " ".join(x.value for x in at.caption) + " ".join(x.value for x in at.warning)
    assert "secret-A" not in displayed and "1 duplicate rows" in displayed
    assert "Distinct IDs present in both files: 1" in displayed and "shared ID scheme" in displayed
    assert any("Overlapping IDs" in w.value for w in at.warning)
    at.button(key="run_cmp").click().run()
    assert len(at.table) == 2
    assert at.table[0].value.loc["Observations (n)", "Value"] == "4"
    assert at.table[1].value.loc["Observations (n)", "Value"] == "2"
    assert sum(json.loads(c.proto.spec)["layout"]["xaxis"]["title"]["text"].startswith("False positive rate") for c in at.get("plotly_chart")) == 2
    next(w for w in at.multiselect if w.label == "Features to compare").set_value(["age"]).run()
    assert len(at.table) == 0
    next(w for w in at.multiselect if w.label == "Additional ID/outcome/prediction aliases to exclude").set_value(["code"]).run()
    assert all("code" not in option for option in next(w for w in at.multiselect if w.label == "Features to compare").options)
