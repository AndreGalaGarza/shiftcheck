"""Session fingerprint and independent Streamlit session checks (T013)."""
from streamlit.testing.v1 import AppTest
from shiftcheck.session import current_result, fingerprint


def test_fingerprint_changes_for_each_setting_and_is_deterministic():
    base = {"source": "full-digest", "mapping": {"outcome": "y", "positive": "1"},
            "scenario": "original", "group": "race", "bins": 10, "stress": [0, 1]}
    expected = fingerprint("standalone", **base)
    assert expected == fingerprint("standalone", **dict(reversed(list(base.items()))))
    assert expected != fingerprint("comparison", **base)
    for key, value in (("source", "other-digest"), ("mapping", {"outcome": "other"}),
                       ("scenario", "shifted"), ("group", "age"), ("bins", 5), ("stress", [1, 1])):
        assert expected != fingerprint("standalone", **{**base, key: value})
    assert fingerprint("x", value=1) != fingerprint("x", value="1")


def test_stale_or_invalid_result_is_removed_only_in_its_session():
    f = fingerprint("x", source="abc")
    first = {"result": {"fingerprint": f, "value": 1}}
    second = {"result": {"fingerprint": f, "value": 2}}
    assert current_result(first, "result", f, valid=True)["value"] == 1
    assert current_result(first, "result", fingerprint("x", source="changed"), valid=True) is None
    assert "result" not in first and second["result"]["value"] == 2
    assert current_result(second, "result", f, valid=False) is None


def _run_file(app_path, data):
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    at.file_uploader(key="upload").upload("same.csv", data); at.run()
    at.selectbox(key="outcome_col").select("y").run()
    at.selectbox(key="prob_col").select("p").run()
    at.button(key="run").click().run()
    assert not at.exception and len(at.table) == 1
    return at


def test_same_name_changed_bytes_and_mode_clear_results(app_path):
    at = _run_file(app_path, b"y,p\n0,.1\n1,.9\n")
    at.file_uploader(key="upload").upload("same.csv", b"y,p\n0,.2\n1,.8\n"); at.run()
    assert not at.exception and len(at.table) == 0
    at.button(key="run").click().run(); assert len(at.table) == 1
    at.radio(key="mode").set_value("Two-dataset comparison").run()
    at.radio(key="mode").set_value("Standalone labeled upload").run()
    assert not at.exception and len(at.table) == 0


def test_separate_apptest_sessions_do_not_share_results(app_path):
    first = _run_file(app_path, b"y,p\n0,.1\n1,.9\n")
    second = AppTest.from_file(str(app_path), default_timeout=30).run()
    assert len(first.table) == 1 and len(second.table) == 0
    assert not second.exception
