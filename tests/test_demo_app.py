"""T032 bundled demo: offline load, scenario switch, invariants (committed artifacts)."""

import pytest
from streamlit.testing.v1 import AppTest

from shiftcheck import demo


def _demo_app(app_path):
    at = AppTest.from_file(str(app_path), default_timeout=90).run()
    at.radio(key="mode").set_value("Built-in demonstration").run()
    assert not at.exception
    return at


def test_bundled_files_match_manifest_and_tampering_fails(tmp_path):
    for name in (demo.REFERENCE_FILE, *demo.SCENARIOS.values()):
        df, _ = demo.load_file(name)
        assert len(df) == demo.load_manifest()["cohorts"][name]["n"]
        (tmp_path / name).write_bytes((demo.DATA_DIR / name).read_bytes() + b"x")
    (tmp_path / demo.MANIFEST_NAME).write_bytes((demo.DATA_DIR / demo.MANIFEST_NAME).read_bytes())
    with pytest.raises(demo.DemoDataError, match="checksum"):
        demo.load_file(demo.REFERENCE_FILE, tmp_path)


def test_shift_cohort_is_unchanged_subset_of_original():
    original = demo.load_file(demo.SCENARIOS[demo.ORIGINAL])[0].set_index("row_id")
    shifted = demo.load_file(demo.SCENARIOS[demo.AGE_SHIFT])[0].set_index("row_id")
    assert shifted.index.is_unique and len(shifted) == len(original) // 2
    assert shifted.equals(original.loc[shifted.index])


def test_default_original_then_switch_invalidates_and_keeps_reference(app_path):
    at = _demo_app(app_path)
    assert at.radio(key="demo_scenario").value == demo.ORIGINAL
    at.button(key="run_demo").click().run()
    assert not at.exception
    first = at.session_state["demo_result"]
    at.radio(key="demo_scenario").set_value(demo.AGE_SHIFT).run()
    assert "demo_result" not in at.session_state and len(at.table) == 0
    assert any("ARTIFICIAL COHORT" in w.value for w in at.warning)
    at.button(key="run_demo").click().run()
    assert not at.exception
    second = at.session_state["demo_result"]
    assert second["calibration"]["edges"] == first["calibration"]["edges"]
    assert second["cohorts"][0]["metrics"].to_dict() == first["cohorts"][0]["metrics"].to_dict()
    manifest = demo.load_manifest()["cohorts"][demo.SCENARIOS[demo.AGE_SHIFT]]
    assert second["cohorts"][1]["metrics"].n.value == manifest["n"]
    assert sum(r["n"] for r in second["calibration"]["tables"][1]["bins"]) == manifest["n"]


def test_app_never_imports_training_code():
    import ast
    from tests.conftest import REPO_ROOT
    for path in [REPO_ROOT / "app.py", *(REPO_ROOT / "shiftcheck").glob("*.py")]:
        for node in ast.walk(ast.parse(path.read_text())):
            names = ([a.name for a in node.names] if isinstance(node, ast.Import)
                     else [node.module or ""] if isinstance(node, ast.ImportFrom) else [])
            assert not any(n.startswith(("build_demo", "demo_model", "demo_cohort",
                                         "sklearn.linear_model")) for n in names), path
