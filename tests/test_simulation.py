"""Independent checks of the specified artificial log-odds transform."""

import math

import numpy as np
import pytest
from sklearn.metrics import roc_auc_score

from shiftcheck.simulation import distort_probabilities


def test_identity_endpoints_and_no_mutation():
    p = np.array([0.0, 0.2, 0.5, 0.8, 1.0])
    before = p.copy()
    out = distort_probabilities(p)
    np.testing.assert_allclose(out, before, rtol=0, atol=1e-15)
    np.testing.assert_array_equal(p, before)
    assert out is not p and out[0] == 0 and out[-1] == 1


def test_hand_values_and_strict_order():
    p = np.array([0.2, 0.5, 0.8])
    out = distort_probabilities(p, 0, 2)
    np.testing.assert_allclose(out, [1 / 17, 0.5, 16 / 17], rtol=0, atol=1e-15)
    assert np.all(np.diff(out) > 0)
    assert distort_probabilities([0.5], math.log(3), 7)[0] == pytest.approx(0.75)
    y = [0, 1, 0]
    assert roc_auc_score(y, p) == roc_auc_score(y, out)


@pytest.mark.parametrize("a,b", [(0, 0), (0, -1), (float('nan'), 1), (float('inf'), 1), (0, float('nan')), (0, float('inf'))])
def test_invalid_parameters_rejected(a, b):
    with pytest.raises(ValueError):
        distort_probabilities([0.5], a, b)


@pytest.mark.parametrize("p", [[-0.1], [1.1], [float('nan')], [float('inf')], [[0.5]]])
def test_invalid_probabilities_rejected(p):
    with pytest.raises(ValueError):
        distort_probabilities(p)


def test_extreme_finite_parameters_have_finite_outputs():
    out = distort_probabilities([0, 0.01, 0.5, 0.99, 1], 1e308, 1e308)
    assert np.isfinite(out).all() and np.all((out >= 0) & (out <= 1))
    assert out[0] == 0 and out[-1] == 1
