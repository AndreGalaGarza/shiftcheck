"""Independent T012 partial checks; no real identifiers or network."""
import pandas as pd
import pytest
from shiftcheck.shift_compat import feature_compatibility, id_overlap


def test_shared_types_exclusions_and_explicit_numeric_category():
    a = pd.DataFrame({"id": [1, 2], "target": [0, 1], "age": [30, 40], "code": [0, 1], "a_only": [1, 2], "conflict": [1, 2]})
    b = pd.DataFrame({"id": [2, 3], "target": [1, 0], "age": [50, 60], "code": [1, 0], "b_only": [1, 2], "conflict": ["x", "y"]})
    before_a, before_b = a.copy(deep=True), b.copy(deep=True)
    r = feature_compatibility(a, b, excluded={"id", "target"}, type_overrides={"code": "categorical"})
    assert r["compatible"] == {"age": "numeric", "code": "categorical"}
    assert "conflict" in r["incompatible"]
    assert r["reference_only"] == ["a_only"] and r["evaluation_only"] == ["b_only"]
    pd.testing.assert_frame_equal(a, before_a); pd.testing.assert_frame_equal(b, before_b)
    with pytest.raises(ValueError):
        feature_compatibility(a, b, excluded={"target"}, type_overrides={"target": "numeric"})


def test_aggregate_ids_only_no_mutation_or_identifier_disclosure():
    a = pd.DataFrame({"id": ["secret-A", "secret-A", None, "secret-B"]})
    b = pd.DataFrame({"key": ["secret-A", "secret-C", ""]})
    before_a, before_b = a.copy(deep=True), b.copy(deep=True)
    r = id_overlap(a, b, "id", "key")
    assert r["reference"] == {"rows": 4, "missing": 1, "nonmissing": 3, "distinct": 2, "duplicate_rows": 1}
    assert r["evaluation"]["missing"] == 1 and r["shared_distinct"] == 1
    assert "secret" not in repr(r) and "shared ID scheme" in r["note"]
    assert id_overlap(a, b, "id", None)["shared_distinct"] is None
    pd.testing.assert_frame_equal(a, before_a); pd.testing.assert_frame_equal(b, before_b)


def test_malformed_inputs_fail_without_partial_result():
    a = pd.DataFrame([[1, 2]], columns=["x", "x"])
    with pytest.raises(ValueError): feature_compatibility(a, a)
    with pytest.raises(ValueError): id_overlap(pd.DataFrame({"x": [1]}), pd.DataFrame({"x": [1]}), "missing", "x")
