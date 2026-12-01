"""Import and Streamlit startup smoke tests (SPEC §8.2, G0).

These run the real page headlessly with Streamlit's AppTest, so no server
starts and no network is used.
"""

import importlib

import pytest
from streamlit.testing.v1 import AppTest

PRIVACY_TEXT_FRAGMENT = "For public or synthetic data only"


@pytest.mark.parametrize(
    "module",
    ["shiftcheck", "shiftcheck.results", "shiftcheck.validation", "shiftcheck.metrics", "shiftcheck.exports"],
)
def test_package_modules_import(module):
    assert importlib.import_module(module) is not None


def test_app_starts_without_exception(app_path):
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    assert not at.exception, f"app raised: {[e.value for e in at.exception]}"


def test_app_shows_privacy_warning_at_startup(app_path):
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    assert not at.exception
    warnings = [e.value for e in at.error]
    assert any(PRIVACY_TEXT_FRAGMENT in w for w in warnings), warnings


def test_app_title_rendered(app_path):
    at = AppTest.from_file(str(app_path), default_timeout=30).run()
    assert [t.value for t in at.title] == ["SHIFTCheck"]
