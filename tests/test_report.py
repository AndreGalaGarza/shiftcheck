"""HTML report: required sections, escaping and aggregate-only content."""
import re

from shiftcheck import demo
from shiftcheck.analysis import analyze, run_metadata
from shiftcheck.report import build_html_report
from shiftcheck.validation import validate_cohort


def _analysis(subgroup=None):
    ref = validate_cohort(demo.load_file(demo.REFERENCE_FILE)[0], demo.MAPPING, cohort="Reference")
    ev = validate_cohort(demo.load_file(demo.SCENARIOS[demo.AGE_SHIFT])[0], demo.MAPPING, cohort="Evaluation")
    res = analyze(ref, ev, n_bins=10, stress=(-1.0, 1.0), subgroup=subgroup, features=demo.FEATURES,
                  contrast_independent=True, bootstrap_b=200)
    res["settings"] = run_metadata("Built-in demonstration", demo.AGE_SHIFT, subgroup=subgroup)
    return res, ref, ev


def test_report_has_sections_and_is_aggregate_only():
    res, ref, ev = _analysis("race")
    html = build_html_report(res, res["settings"]).decode()
    for needle in ("SHIFTCheck analysis report", "Calibration-in-the-large", "95% Wilson", "ARTIFICIAL PROBABILITY TRANSFORMATION",
                   "Reference versus evaluation differences", "Distribution shift", "Subgroups: race", "Findings", "not clinical decision support"):
        assert needle in html, needle
    assert "Precision-recall curve" in html or "plotly" in html.lower()
    # no row-level content: the file must be small and contain no per-row y_prob columns
    assert len(html) < 300_000
    assert "y_prob" not in html and "y_true" not in html


def test_report_escapes_untrusted_strings():
    res, ref, ev = _analysis()
    res["settings"]["scenario"] = "<script>alert(1)</script>"
    res["findings"] = [{"text": "<img src=x onerror=alert(1)>"}]
    html = build_html_report(res, res["settings"]).decode()
    assert "<script>alert(1)</script>" not in html and "<img src=x" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    # the only script tag is the Plotly loader and inline figure scripts, never from user text
    assert not re.search(r"<script>alert", html)
