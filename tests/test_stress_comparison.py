"""Hand-derived artificial stress comparisons (T023)."""
import numpy as np
import pytest
from shiftcheck.calibration import make_calibration_edges
from shiftcheck.stress import stress_comparison


def test_identity_and_nonidentity_keep_edges_labels_and_inputs():
    y = np.array([0, 1]); p = np.array([.2, .8]); yc, pc = y.copy(), p.copy()
    edges = make_calibration_edges(p, 2); before = edges.to_dict()
    ident = stress_comparison(edges, y, p, 0, 1, cohort="evaluation")
    assert ident["original"].brier.value == pytest.approx(ident["distorted"].brier.value, abs=1e-12)
    assert not ident["ties_introduced"] and not ident["auroc_changed"]
    out = stress_comparison(edges, y, p, 0, 2, cohort="evaluation")
    assert out["original"].brier.value == pytest.approx(.04, abs=1e-12)
    assert out["distorted"].brier.value == pytest.approx(1/289, abs=1e-12)
    assert out["original"].auroc.value == out["distorted"].auroc.value == 1
    assert out["tables"][0]["edges"] == out["tables"][1]["edges"] == before
    assert all(sum(row["n"] for row in t["bins"]) == 2 for t in out["tables"])
    np.testing.assert_array_equal(y, yc); np.testing.assert_array_equal(p, pc)
    assert edges.to_dict() == before


def test_representation_ties_flagged_and_one_class_remains_unavailable():
    p = np.array([.9, .99]); e = make_calibration_edges(p, 2)
    x = stress_comparison(e, [0, 1], p, 100, 10, cohort="evaluation")
    assert x["ties_introduced"] and x["auroc_changed"]
    one = stress_comparison(e, [0, 0], p, 0, 1, cohort="evaluation")
    assert one["original"].auroc.value is None and one["distorted"].auroc.value is None
    assert one["original"].brier.is_valid


@pytest.mark.parametrize("y,p,a,b", [(None,[.2],0,1),([1],None,0,1),([1],[.2],0,0),([1],[.2],float('nan'),1)])
def test_invalid_inputs_rejected(y,p,a,b):
    edges = make_calibration_edges([.2,.8], 2)
    with pytest.raises(ValueError): stress_comparison(edges,y,p,a,b,cohort="evaluation")
