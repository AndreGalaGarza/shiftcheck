"""Contract tests for MetricResult serialization and status semantics."""

import json
import math

import numpy as np
import pytest

from shiftcheck.results import MetricResult, Status


def test_valid_result_round_trips_through_json():
    r = MetricResult.valid(
        "brier", 0.225, n=4, warnings=("small sample",), cohort="reference", scenario="original"
    )
    d = json.loads(r.to_json())
    assert d == {
        "name": "brier",
        "status": "valid",
        "value": 0.225,
        "reason": None,
        "n": 4,
        "warnings": ["small sample"],
        "cohort": "reference",
        "scenario": "original",
    }
    assert MetricResult.from_json(r.to_json()) == r


def test_valid_zero_is_a_real_zero():
    # A genuine computed zero (e.g., perfect Brier) stays a valid 0.0.
    r = MetricResult.valid("brier", 0)
    assert r.status is Status.VALID
    assert r.value == 0.0 and isinstance(r.value, float)


@pytest.mark.parametrize("factory", [MetricResult.unavailable, MetricResult.error])
def test_undefined_results_serialize_as_null_not_zero(factory):
    r = factory("auroc", "only one outcome class present", n=10)
    d = json.loads(r.to_json())
    assert d["value"] is None
    assert d["value"] != 0
    assert d["status"] in {"unavailable", "error"}
    assert d["reason"] == "only one outcome class present"
    assert '"value": null' in r.to_json()
    assert MetricResult.from_json(r.to_json()) == r


@pytest.mark.parametrize("bad_value", [0, 0.0, 0.5, float("nan")])
def test_unavailable_rejects_any_numeric_value(bad_value):
    with pytest.raises(ValueError):
        MetricResult(name="auroc", status=Status.UNAVAILABLE, value=bad_value, reason="one class")


@pytest.mark.parametrize("status", [Status.UNAVAILABLE, Status.ERROR])
@pytest.mark.parametrize("reason", [None, "", "   "])
def test_undefined_results_require_reason(status, reason):
    with pytest.raises(ValueError):
        MetricResult(name="auroc", status=status, reason=reason)


@pytest.mark.parametrize("bad_value", [None, float("nan"), float("inf"), -math.inf, True, "0.5"])
def test_valid_requires_finite_real_value(bad_value):
    with pytest.raises(ValueError):
        MetricResult(name="brier", status=Status.VALID, value=bad_value)


def test_numpy_scalars_are_accepted_and_made_json_safe():
    r = MetricResult.valid("prevalence", np.float64(0.25), n=int(np.int64(8)))
    assert type(r.value) is float
    assert json.loads(r.to_json())["value"] == 0.25


@pytest.mark.parametrize("bad_n", [-1, 2.0, True])
def test_n_must_be_nonnegative_int(bad_n):
    with pytest.raises(ValueError):
        MetricResult.valid("brier", 0.1, n=bad_n)


def test_status_string_is_coerced_and_unknown_rejected():
    assert MetricResult(name="x", status="unavailable", reason="r").status is Status.UNAVAILABLE
    with pytest.raises(ValueError):
        MetricResult(name="x", status="pass", value=1.0)


def test_display_text_never_shows_zero_for_undefined():
    assert MetricResult.unavailable("auroc", "only one outcome class").display_text() == (
        "N/A — only one outcome class"
    )
    assert MetricResult.valid("brier", 0.225).display_text() == "0.225"


def test_result_is_immutable():
    r = MetricResult.valid("brier", 0.1)
    with pytest.raises(AttributeError):
        r.value = 0.0  # type: ignore[misc]
