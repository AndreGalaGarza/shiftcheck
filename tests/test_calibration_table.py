"""Hand-derived calibration table checks independent of plotting."""

import json

import numpy as np
import pytest

from shiftcheck.calibration import calibration_table, make_calibration_edges


def test_shared_bins_counts_and_hand_values():
    edges = make_calibration_edges([0.1, 0.2, 0.6, 0.8], 2)
    ref = calibration_table(edges, [0, 1, 1, 0], [0.1, 0.2, 0.6, 0.8], cohort="reference")
    assert [r["n"] for r in ref["bins"]] == [2, 2]
    assert [r["events"] for r in ref["bins"]] == [1, 1]
    assert [r["mean_predicted"] for r in ref["bins"]] == pytest.approx([0.15, 0.7])
    assert [r["observed_rate"] for r in ref["bins"]] == [0.5, 0.5]
    assert sum(r["n"] * r["mean_predicted"] for r in ref["bins"]) / 4 == pytest.approx(0.425)
    other = calibration_table(edges, [0, 1], [0, 1], cohort="comparison")
    assert other["edges"] == ref["edges"]
    assert sum(r["n"] for r in other["bins"]) == 2


def test_empty_bin_is_explicit_and_never_a_zero_rate():
    edges = make_calibration_edges([0.1, 0.2, 0.6, 0.8], 2)
    result = calibration_table(edges, [1, 1], [0.7, 0.8])
    empty, occupied = result["bins"]
    assert empty["n"] == 0 and empty["status"] == "unavailable"
    assert empty["mean_predicted"] is None and empty["observed_rate"] is None
    assert occupied["observed_rate"] == 1.0
    json.dumps(result, allow_nan=False)


def test_constant_reference_and_unavailable_inputs():
    edges = make_calibration_edges([0.5, 0.5], 10)
    table = calibration_table(edges, [0, 1], [0, 1])
    assert edges.effective_bins == 1 and table["bins"][0]["n"] == 2
    assert table["bins"][0]["observed_rate"] == 0.5
    assert calibration_table(edges, None, [0.5])["status"] == "unavailable"
    assert calibration_table(edges, [1], None)["status"] == "unavailable"
    assert calibration_table(edges, [], [])["reason"] == "no observations"
    with pytest.raises(ValueError):
        calibration_table(edges, [0, 1], [0.5])
    with pytest.raises(ValueError):
        calibration_table(edges, [0, np.nan], [0.2, 0.8])


def test_reliability_axes_equal_and_cover_all_points():
    from shiftcheck.plots import build_calibration_figure

    table = {"status": "valid", "cohort": "c", "n": 2, "bins": [
        {"status": "valid", "mean_predicted": .05, "observed_rate": .2, "interval": "a", "n": 1, "events": 0}]}
    fig = build_calibration_figure([table])
    assert fig.layout.xaxis.range == fig.layout.yaxis.range
    assert fig.layout.xaxis.range[0] == 0 and .2 <= fig.layout.xaxis.range[1] <= 1
