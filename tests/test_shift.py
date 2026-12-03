"""T019/T020: KS and TVD against hand values and SciPy; missingness denominators."""
import numpy as np
import pandas as pd
import pytest
from scipy.stats import ks_2samp

from shiftcheck.shift import compute_categorical_shift, compute_numeric_shift, compute_shift


def test_ks_hand_values_and_denominators():
    assert compute_numeric_shift([1, 2, 3], [1, 2, 3], name="x")["ks"] == 0
    assert compute_numeric_shift([0, 1], [5, 6], name="x")["ks"] == 1
    out = compute_numeric_shift([1.0, 2.0, 3.0, 4.0, np.nan, np.inf], [3.0, 4.0, 5.0, 6.0], name="x")
    assert out["ks"] == 0.5 == ks_2samp([1, 2, 3, 4], [3, 4, 5, 6]).statistic
    r = out["reference"]
    assert (r["n_total"], r["n_valid"], r["n_missing"], r["n_nonfinite"]) == (6, 4, 1, 1)
    assert r["missing_rate"] == pytest.approx(1 / 6) and r["mean"] == 2.5
    for side in ("reference", "evaluation"):
        assert sum(out["histogram"][side]) == pytest.approx(1)


def test_ks_unavailable_when_no_values():
    out = compute_numeric_shift([np.nan, np.nan], [1.0], name="x")
    assert out["ks"] is None and "reference" in out["reason"]


def test_nonnumeric_not_coerced():
    with pytest.raises(ValueError):
        compute_numeric_shift(pd.Series(["1", "2"]), [1, 2], name="x")


def test_tvd_hand_values():
    assert compute_categorical_shift(list("AAAB"), list("ABBB"), name="c")["tvd"] == 0.5
    assert compute_categorical_shift(list("AB"), list("BA"), name="c")["tvd"] == 0
    assert compute_categorical_shift(list("AA"), list("BB"), name="c")["tvd"] == 1
    out = compute_categorical_shift(["A", None], ["A", "A"], name="c")
    assert out["tvd"] == 0.5 and out["reference"]["missing_rate"] == 0.5
    assert [c["category"] for c in out["categories"]] == ["A", "Missing"]
    literal = compute_categorical_shift(["Missing"], [None], name="c")
    assert literal["tvd"] == 1


def test_numeric_codes_match_across_dtypes():
    out = compute_categorical_shift(pd.Series([1, 2]), pd.Series([1.0, np.nan]), name="c")
    assert [c["category"] for c in out["categories"]] == ["1", "2", "Missing"]
    assert out["tvd"] == 0.5


def test_prediction_shift_unavailable_without_probabilities():
    f = pd.DataFrame({"x": [1, 2]})
    out = compute_shift(f, f, {"x": "numeric"}, np.array([.1, .2]), None)
    assert out["prediction"]["status"] == "unavailable" and out["numeric"][0]["ks"] == 0
