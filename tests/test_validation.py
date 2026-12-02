"""T006: safe CSV reading and hard resource limits (SPEC §§4.3-4.4)."""

import io
import tomllib

import numpy as np
import pandas as pd
import pytest

from shiftcheck import validation
from shiftcheck.validation import (
    MAX_ROWS,
    MAX_UPLOAD_BYTES,
    ValidationError,
    read_uploaded_csv,
)


def _csv_of_size(n_bytes: int, rows: int = 1000) -> bytes:
    """Valid CSV of exactly n_bytes: header + rows, padding in the last row's note."""
    head = b"id,note\n"
    fixed = len(head) + sum(len(b"%d,\n" % i) for i in range(rows))
    pad_total = n_bytes - fixed
    base, extra = divmod(pad_total, rows)
    assert base >= 1 and base < 100_000  # stay under the csv field-size cap
    body = b"".join(
        b"%d," % i + b"a" * (base + (1 if i < extra else 0)) + b"\n" for i in range(rows)
    )
    return head + body


def test_limits_constants():
    assert MAX_UPLOAD_BYTES == 25 * 1024 * 1024
    assert MAX_ROWS == 100_000


def test_valid_fixture_returns_all_rows(fixture_dir):
    raw = (fixture_dir / "binary_labeled.csv").read_bytes()
    df = read_uploaded_csv(raw, "binary_labeled.csv")
    expected = len(pd.read_csv(io.BytesIO(raw)))
    assert len(df) == expected > 0
    assert list(df.columns) == list(pd.read_csv(io.BytesIO(raw)).columns)


def test_accepts_file_like_and_uses_its_name(fixture_dir):
    f = io.BytesIO((fixture_dir / "binary_labeled.csv").read_bytes())
    f.name = "upload.CSV"
    assert len(read_uploaded_csv(f)) > 0


def test_utf8_bom_accepted():
    df = read_uploaded_csv(b"\xef\xbb\xbfid,p\n1,0.5\n", "a.csv")
    assert list(df.columns) == ["id", "p"]


@pytest.mark.parametrize("name", ["a.txt", "a.xlsx", "a.csv.exe", "a"])
def test_wrong_extension_rejected(name):
    with pytest.raises(ValidationError, match="csv"):
        read_uploaded_csv(b"a,b\n1,2\n", name)


def test_exact_byte_limit_accepted_and_one_over_rejected():
    ok = _csv_of_size(MAX_UPLOAD_BYTES)
    assert len(ok) == MAX_UPLOAD_BYTES
    assert len(read_uploaded_csv(ok, "a.csv")) == 1000
    with pytest.raises(ValidationError, match="25 MB"):
        read_uploaded_csv(ok + b"x", "a.csv")


def test_byte_limit_checked_before_parsing(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("parser must not run on oversized input")

    monkeypatch.setattr(validation.pd, "read_csv", boom)
    monkeypatch.setattr(validation.csv, "reader", boom)
    with pytest.raises(ValidationError, match="25 MB"):
        read_uploaded_csv(b"a" * (MAX_UPLOAD_BYTES + 1), "a.csv")


def test_file_like_read_is_bounded():
    class Spy(io.BytesIO):
        requested = None

        def read(self, n=-1):
            Spy.requested = n
            return super().read(n)

    f = Spy(b"a" * (MAX_UPLOAD_BYTES + 50))
    f.name = "a.csv"
    with pytest.raises(ValidationError):
        read_uploaded_csv(f)
    assert Spy.requested == MAX_UPLOAD_BYTES + 1


def _rows(n: int) -> bytes:
    return b"a\n" + b"1\n" * n


def test_exact_row_limit_accepted_and_one_over_rejected():
    assert len(read_uploaded_csv(_rows(MAX_ROWS), "a.csv")) == MAX_ROWS
    with pytest.raises(ValidationError, match="100,000-row"):
        read_uploaded_csv(_rows(MAX_ROWS + 1), "a.csv")


def test_row_limit_applies_before_dataframe_built(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("pandas must not run on oversized rows")

    monkeypatch.setattr(validation.pd, "read_csv", boom)
    with pytest.raises(ValidationError, match="row limit"):
        read_uploaded_csv(_rows(MAX_ROWS + 1), "a.csv")


def test_duplicate_headers_fixture_rejected(fixture_dir):
    raw = (fixture_dir / "invalid_duplicate_headers.csv").read_bytes()
    with pytest.raises(ValidationError, match="Duplicate column names") as e:
        read_uploaded_csv(raw, "d.csv")
    assert "age" in str(e.value)


def test_duplicate_header_detected_despite_pandas_mangling():
    # pandas would silently rename the second 'a' to 'a.1'
    assert list(pd.read_csv(io.BytesIO(b"a,a\n1,2\n")).columns) == ["a", "a.1"]
    with pytest.raises(ValidationError, match="Duplicate"):
        read_uploaded_csv(b"a,a\n1,2\n", "d.csv")


def test_duplicate_after_whitespace_strip_rejected():
    with pytest.raises(ValidationError, match="Duplicate"):
        read_uploaded_csv(b"a, a\n1,2\n", "d.csv")


def test_empty_header_name_rejected():
    with pytest.raises(ValidationError, match="empty column name"):
        read_uploaded_csv(b"a,\n1,2\n", "d.csv")


@pytest.mark.parametrize("raw", [b"", b"   \n\n  "])
def test_empty_file_rejected(raw):
    with pytest.raises(ValidationError, match="empty"):
        read_uploaded_csv(raw, "a.csv")


def test_header_only_rejected(fixture_dir):
    with pytest.raises(ValidationError, match="no data rows"):
        read_uploaded_csv((fixture_dir / "header_only.csv").read_bytes(), "h.csv")


def test_unsupported_encoding_rejected():
    with pytest.raises(ValidationError, match="UTF-8"):
        read_uploaded_csv("id,n\n1,caf\xe9\n".encode("latin-1"), "a.csv")


def test_binary_content_rejected():
    with pytest.raises(ValidationError):
        read_uploaded_csv(b"PK\x03\x04\x00\x00a,b\n1,2\n", "a.csv")


def test_ragged_row_rejected_without_echoing_values():
    secret = "SECRET-PATIENT-9917"
    with pytest.raises(ValidationError, match="Malformed CSV") as e:
        read_uploaded_csv(f"a,b\n1,2\n{secret},3,4\n".encode(), "a.csv")
    assert secret not in str(e.value)


def test_unterminated_quote_rejected_without_echo():
    secret = "SECRET-9917"
    with pytest.raises(ValidationError, match="Malformed CSV") as e:
        read_uploaded_csv(f'a,b\n1,"{secret}\n'.encode(), "a.csv")
    assert secret not in str(e.value)


def test_missing_required_columns():
    raw = b"y_true,y_prob\n0,0.1\n"
    assert len(read_uploaded_csv(raw, "a.csv", required_columns=["y_true"])) == 1
    with pytest.raises(ValidationError, match="Missing required") as e:
        read_uploaded_csv(raw, "a.csv", required_columns=["y_true", "age"])
    assert "'age'" in str(e.value)


def test_blank_lines_do_not_change_row_count():
    df = read_uploaded_csv(b"a,b\n1,2\n\n3,4\n\n", "a.csv")
    assert len(df) == 2


def test_quoted_embedded_newline_row_counted_once():
    df = read_uploaded_csv(b'a,b\n1,"x\ny"\n2,z\n', "a.csv")
    assert len(df) == 2


def test_non_bytes_source_rejected():
    with pytest.raises(ValidationError):
        read_uploaded_csv("a,b\n1,2\n", "a.csv")


def test_streamlit_upload_limit_aligned(repo_root):
    cfg = tomllib.loads((repo_root / ".streamlit" / "config.toml").read_text())
    assert cfg["server"]["maxUploadSize"] * 1024 * 1024 == MAX_UPLOAD_BYTES


# ---------------------------------------------------------------------------
# T007: explicit label/probability mapping and cohort validity
# (SPEC §§4.1-4.3, 5.6; D14, D23, D29). Expected values are hand-derived
# from the fixture contents, not from the functions under test.
# ---------------------------------------------------------------------------

from shiftcheck.validation import (  # noqa: E402
    CohortMapping,
    check_cross_cohort,
    validate_cohort,
)

LABELED = CohortMapping("y_true", "y_prob")


def _load(fixture_dir, name):
    return read_uploaded_csv((fixture_dir / name).read_bytes(), name)


def _csv(text: str) -> pd.DataFrame:
    return read_uploaded_csv(text.encode(), "x.csv")


# --- probabilities ---------------------------------------------------------


@pytest.mark.parametrize(
    "bad, reason",
    [
        ("NaN", "missing or blank"),
        ("", "missing or blank"),
        ("   ", "missing or blank"),
        ("Inf", "infinite"),
        ("-inf", "infinite"),
        ("abc", "non-numeric"),
        ("-1e-12", r"outside \[0, 1\]"),
        ("1.0000001", r"outside \[0, 1\]"),
    ],
)
def test_invalid_probability_rejected_not_dropped(bad, reason):
    df = _csv(f'y_true,y_prob\n0,0.2\n1,"{bad}"\n1,0.9\n')
    before = df.copy()
    with pytest.raises(ValidationError, match=reason) as e:
        validate_cohort(df, LABELED, cohort="reference")
    assert "1 value(s)" in str(e.value) and "No rows were dropped" in str(e.value)
    pd.testing.assert_frame_equal(df, before)  # input untouched


def test_probability_error_does_not_echo_cell_values():
    secret = "SECRET-PATIENT-4471"
    df = _csv(f"y_true,y_prob\n0,0.2\n1,{secret}\n")
    with pytest.raises(ValidationError) as e:
        validate_cohort(df, LABELED, cohort="reference")
    assert secret not in str(e.value)


def test_nonfinite_fixture_reports_all_three_rows(fixture_dir):
    df = _load(fixture_dir, "invalid_prob_nonfinite.csv")  # NaN, Inf, blank
    with pytest.raises(ValidationError) as e:
        validate_cohort(df, LABELED, cohort="reference")
    msg = str(e.value)
    assert "2 value(s) missing or blank" in msg  # NaN + blank
    assert "1 value(s) infinite" in msg


def test_out_of_range_fixture_reports_two_rows(fixture_dir):
    df = _load(fixture_dir, "invalid_prob_out_of_range.csv")  # -0.1 and 1.2
    with pytest.raises(ValidationError, match=r"2 value\(s\) outside \[0, 1\]"):
        validate_cohort(df, LABELED, cohort="reference")


def test_boolean_probabilities_rejected():
    df = pd.DataFrame({"y_true": [0, 1], "y_prob": [True, False]})
    with pytest.raises(ValidationError, match="boolean"):
        validate_cohort(df, LABELED, cohort="reference")


def test_probability_endpoints_and_numeric_strings_accepted(fixture_dir):
    res = validate_cohort(_load(fixture_dir, "endpoints.csv"), LABELED, cohort="reference")
    assert res.y_prob.tolist() == [0.0, 1.0, 0.0, 1.0]
    # Object column (one non-number elsewhere would be rejected) parses exactly.
    df = pd.DataFrame({"y_true": [0, 1], "y_prob": ["0", "1e-1"]})
    assert validate_cohort(df, LABELED, cohort="r").y_prob.tolist() == [0.0, 0.1]


# --- outcome mapping -------------------------------------------------------


def test_numeric_01_maps_directly(fixture_dir):
    df = _load(fixture_dir, "binary_labeled.csv")
    res = validate_cohort(df, LABELED, cohort="reference")
    assert res.y_true.tolist() == [0, 1, 1, 0]  # hand: fixture y column
    assert res.y_true.dtype == np.int8
    assert res.y_prob.tolist() == [0.1, 0.8, 0.4, 0.7]
    assert (res.n_rows, res.n_events, res.n_nonevents) == (4, 2, 2)
    assert res.event_definition == "outcome = 1"
    assert res.warnings == ()


def test_numeric_01_rejects_inverted_positive_label(fixture_dir):
    df = _load(fixture_dir, "binary_labeled.csv")
    ok = validate_cohort(df, CohortMapping("y_true", "y_prob", positive_label="1"), cohort="r")
    assert ok.y_true.tolist() == [0, 1, 1, 0]
    with pytest.raises(ValidationError, match="maps directly"):
        validate_cohort(df, CohortMapping("y_true", "y_prob", positive_label=0), cohort="r")


def test_float_01_labels_map_directly():
    df = pd.DataFrame({"y": [0.0, 1.0, 1.0], "p": [0.1, 0.2, 0.3]})
    assert validate_cohort(df, CohortMapping("y", "p"), cohort="r").y_true.tolist() == [0, 1, 1]


def test_two_string_labels_require_explicit_positive(fixture_dir):
    df = _load(fixture_dir, "string_labels_needs_positive.csv")  # no,yes,yes,no
    with pytest.raises(ValidationError, match="positive event"):
        validate_cohort(df, LABELED, cohort="reference")
    yes = validate_cohort(df, CohortMapping("y_true", "y_prob", "yes"), cohort="reference")
    assert yes.y_true.tolist() == [0, 1, 1, 0]
    # The event follows the declaration, not alphabetical order.
    no = validate_cohort(df, CohortMapping("y_true", "y_prob", "no"), cohort="reference")
    assert no.y_true.tolist() == [1, 0, 0, 1]
    with pytest.raises(ValidationError, match="not among"):
        validate_cohort(df, CohortMapping("y_true", "y_prob", "Yes"), cohort="reference")


def test_non01_numeric_codes_require_positive():
    df = pd.DataFrame({"y": [1, 2, 2, 1], "p": [0.1, 0.9, 0.8, 0.2]})
    with pytest.raises(ValidationError, match="positive event"):
        validate_cohort(df, CohortMapping("y", "p"), cohort="r")
    assert validate_cohort(df, CohortMapping("y", "p", 2), cohort="r").y_true.tolist() == [0, 1, 1, 0]
    assert validate_cohort(df, CohortMapping("y", "p", "1"), cohort="r").y_true.tolist() == [1, 0, 0, 1]
    with pytest.raises(ValidationError, match="must be a number"):
        validate_cohort(df, CohortMapping("y", "p", "two"), cohort="r")


def test_string_numeric_collision_compared_as_text():
    # A column mixing "1" and "yes" is text; nothing is guessed.
    df = _csv("y,p\n1,0.2\nyes,0.6\n1,0.3\n")
    with pytest.raises(ValidationError, match="positive event"):
        validate_cohort(df, CohortMapping("y", "p"), cohort="r")
    res = validate_cohort(df, CohortMapping("y", "p", "1"), cohort="r")
    assert res.y_true.tolist() == [1, 0, 1]


def test_boolean_labels_require_positive():
    df = _csv("y,p\nTrue,0.9\nFalse,0.1\n")
    with pytest.raises(ValidationError, match="positive event"):
        validate_cohort(df, CohortMapping("y", "p"), cohort="r")
    assert validate_cohort(df, CohortMapping("y", "p", True), cohort="r").y_true.tolist() == [1, 0]


def test_more_than_two_label_values_rejected():
    df = _csv("y,p\na,0.1\nb,0.2\nc,0.3\n")
    with pytest.raises(ValidationError, match="3 distinct values"):
        validate_cohort(df, CohortMapping("y", "p", "a"), cohort="r")
    df2 = pd.DataFrame({"y": [0, 1, 2], "p": [0.1, 0.2, 0.3]})
    with pytest.raises(ValidationError, match="3 distinct values"):
        validate_cohort(df2, CohortMapping("y", "p", 1), cohort="r")


def test_negative_label_restricts_values():
    df = _csv("y,p\nyes,0.1\nno,0.2\n")
    res = validate_cohort(df, CohortMapping("y", "p", "yes", "no"), cohort="r")
    assert res.y_true.tolist() == [1, 0]
    with pytest.raises(ValidationError, match="other than the declared"):
        validate_cohort(df, CohortMapping("y", "p", "yes", "maybe"), cohort="r")
    with pytest.raises(ValidationError, match="must differ"):
        validate_cohort(df, CohortMapping("y", "p", "yes", "yes"), cohort="r")


def test_equivalent_numeric_labels_are_rejected():
    df = pd.DataFrame({"y": [2, 2], "p": [0.2, 0.3]})
    with pytest.raises(ValidationError, match="labels must differ"):
        validate_cohort(df, CohortMapping("y", "p", "2", "2.0"), cohort="r")


def test_mixed_boolean_probability_is_rejected():
    df = pd.DataFrame({"y": [0, 1], "p": [True, 0.5]})
    with pytest.raises(ValidationError, match="boolean"):
        validate_cohort(df, CohortMapping("y", "p"), cohort="r")


# --- one class -------------------------------------------------------------


def test_one_class_numeric_retained_for_brier_and_prevalence(fixture_dir):
    res = validate_cohort(_load(fixture_dir, "one_class_negative.csv"), LABELED, cohort="r")
    assert res.y_true.tolist() == [0, 0, 0, 0]
    assert (res.n_rows, res.n_events, res.n_nonevents) == (4, 0, 4)
    assert any("Only one outcome class" in w and "AUROC" in w for w in res.warnings)
    # Inputs needed for Brier/prevalence are intact: hand Brier
    # (.01+.04+.09+.16)/4 = 0.075 and prevalence 0.
    assert np.mean((res.y_prob - res.y_true) ** 2) == pytest.approx(0.075, abs=1e-12)
    assert res.y_true.mean() == 0.0


def test_one_class_string_requires_unambiguous_declaration():
    df = _csv("y,p\nno,0.1\nno,0.2\n")
    with pytest.raises(ValidationError, match="Also declare the negative label"):
        validate_cohort(df, CohortMapping("y", "p", "yes"), cohort="r")
    neg = validate_cohort(df, CohortMapping("y", "p", "yes", "no"), cohort="r")
    assert neg.y_true.tolist() == [0, 0]
    pos = validate_cohort(df, CohortMapping("y", "p", "no"), cohort="r")
    assert pos.y_true.tolist() == [1, 1]
    assert any("all events" in w for w in pos.warnings)
    with pytest.raises(ValidationError, match="positive event"):
        validate_cohort(df, CohortMapping("y", "p"), cohort="r")


# --- partial / unlabeled ---------------------------------------------------


def test_partially_labeled_fixture_rejected(fixture_dir):
    df = _load(fixture_dir, "invalid_label_partial.csv")
    with pytest.raises(ValidationError, match="1 missing or blank label") as e:
        validate_cohort(df, LABELED, cohort="evaluation")
    assert "not treated as non-events" in str(e.value)


@pytest.mark.parametrize("blank", ["   ", "NA", ""])
def test_blank_string_labels_rejected(blank):
    df = _csv(f'y,p\nyes,0.1\n"{blank}",0.2\nno,0.3\n')
    with pytest.raises(ValidationError, match="missing or blank"):
        validate_cohort(df, CohortMapping("y", "p", "yes"), cohort="r")


def test_all_blank_outcome_requires_explicit_unlabeled_declaration():
    df = _csv("y,p\n,0.1\n,0.2\n")
    with pytest.raises(ValidationError, match="fully unlabeled"):
        validate_cohort(df, CohortMapping("y", "p"), cohort="evaluation")
    res = validate_cohort(df, CohortMapping(None, "p"), cohort="evaluation")
    assert not res.labeled and res.y_prob.tolist() == [0.1, 0.2]


def test_unlabeled_without_probabilities_for_features_only(fixture_dir):
    df = _load(fixture_dir, "unlabeled_features.csv")
    unl = CohortMapping(None, None)
    with pytest.raises(ValidationError, match="probability column is required"):
        validate_cohort(df, unl, cohort="evaluation")
    res = validate_cohort(df, unl, cohort="evaluation", require_probabilities=False)
    assert res.n_rows == 4 and res.y_true is None and res.y_prob is None
    assert not res.labeled and not res.has_probabilities
    assert res.n_events is None
    assert any("fully unlabeled" in w for w in res.warnings)
    assert res.frame is df


def test_unlabeled_cohort_cannot_declare_labels():
    df = pd.DataFrame({"p": [0.1]})
    with pytest.raises(ValidationError, match="no outcome column"):
        validate_cohort(df, CohortMapping(None, "p", "yes"), cohort="r")


# --- mapping structure -----------------------------------------------------


def test_missing_mapped_columns_and_same_column_rejected(fixture_dir):
    df = _load(fixture_dir, "binary_labeled.csv")
    with pytest.raises(ValidationError, match="not found: 'outcome'"):
        validate_cohort(df, CohortMapping("outcome", "y_prob"), cohort="r")
    with pytest.raises(ValidationError, match="must be different"):
        validate_cohort(df, CohortMapping("y_prob", "y_prob"), cohort="r")


def test_row_totals_preserved_for_every_valid_fixture(fixture_dir):
    cases = {
        "binary_labeled.csv": LABELED,
        "mixed_reference.csv": LABELED,
        "mixed_comparison_shifted.csv": LABELED,
        "auc_ties.csv": LABELED,
    }
    for name, m in cases.items():
        df = _load(fixture_dir, name)
        res = validate_cohort(df, m, cohort="r")
        assert res.n_rows == len(df) == len(res.y_true) == len(res.y_prob)
        assert res.n_events + res.n_nonevents == res.n_rows


def test_mapping_summary_is_aggregate_and_json_serializable(fixture_dir):
    import json

    res = validate_cohort(
        _load(fixture_dir, "string_labels_needs_positive.csv"),
        CohortMapping("y_true", "y_prob", "yes"),
        cohort="evaluation",
    )
    d = res.to_dict()
    json.dumps(d, allow_nan=False)
    assert d["positive_label"] == "yes" and d["n_events"] == 2 and d["n_rows"] == 4
    assert not any(isinstance(v, (list, np.ndarray)) and len(v) == 4 for v in d.values())


# --- cross-cohort ----------------------------------------------------------


def test_independent_mappings_and_event_declaration(fixture_dir):
    ref = validate_cohort(_load(fixture_dir, "binary_labeled.csv"), LABELED, cohort="reference")
    ev_df = pd.DataFrame({"readmit": ["Y", "N", "N"], "score": [0.7, 0.2, 0.4]})
    ev = validate_cohort(ev_df, CohortMapping("readmit", "score", "Y"), cohort="evaluation")
    assert ev.y_true.tolist() == [1, 0, 0]
    with pytest.raises(ValidationError, match="same positive event"):
        check_cross_cohort(ref, ev, consistent_event_meaning_declared=False)
    with pytest.raises(ValidationError, match="same positive event"):
        check_cross_cohort(ref, ev, consistent_event_meaning_declared="yes")
    check_cross_cohort(ref, ev, consistent_event_meaning_declared=True)


def test_cross_cohort_unlabeled_rules(fixture_dir):
    ref = validate_cohort(_load(fixture_dir, "binary_labeled.csv"), LABELED, cohort="reference")
    feat = validate_cohort(
        _load(fixture_dir, "unlabeled_features.csv"),
        CohortMapping(None, None),
        cohort="evaluation",
        require_probabilities=False,
    )
    # Features-only unlabeled evaluation: no event semantics to declare.
    check_cross_cohort(ref, feat, consistent_event_meaning_declared=False)
    # Unlabeled evaluation WITH probabilities still predicts an event.
    unl_p = validate_cohort(
        pd.DataFrame({"p": [0.3, 0.4]}), CohortMapping(None, "p"), cohort="evaluation"
    )
    with pytest.raises(ValidationError, match="same positive event"):
        check_cross_cohort(ref, unl_p, consistent_event_meaning_declared=False)
    # Reference must be labeled.
    with pytest.raises(ValidationError, match="Reference cohort must be labeled"):
        check_cross_cohort(feat, ref, consistent_event_meaning_declared=True)


# --- T011: two-cohort modes end to end (validation -> metrics) ---------------
# Hand arithmetic. mixed_reference: y=[0,1,1,0,0,1], p=[.2,.7,.6,.3,.1,.9]
#   Brier = (.04+.09+.16+.09+.01+.01)/6 = .4/6; every event outscores every
#   non-event so AUROC = 1; mean risk = 2.8/6; prevalence = .5.
# Evaluation with independent names: y=[1,0,1,0], p=[.3,.6,.9,.2]
#   Brier = (.49+.36+.01+.04)/4 = .225; AUROC = 3/4 (pairs: .3>.6 no, rest yes).

from shiftcheck.metrics import compute_cohort_metrics  # noqa: E402


def _ref(fixture_dir):
    return validate_cohort(_load(fixture_dir, "mixed_reference.csv"), LABELED, cohort="Reference")


def test_labeled_labeled_independent_mappings_all_rows_and_metrics(fixture_dir):
    ref = _ref(fixture_dir)
    ev_df = pd.DataFrame({"label": ["Y", "N", "Y", "N"], "risk": [0.3, 0.6, 0.9, 0.2]})
    ev = validate_cohort(ev_df, CohortMapping("label", "risk", "Y"), cohort="Evaluation")
    check_cross_cohort(ref, ev, consistent_event_meaning_declared=True)
    mr, me = compute_cohort_metrics(ref), compute_cohort_metrics(ev)
    assert mr.n.value == 6 and me.n.value == 4  # every row retained
    assert mr.brier.cohort == "Reference" and me.brier.cohort == "Evaluation"
    assert mr.brier.value == pytest.approx(0.4 / 6, abs=1e-12)
    assert mr.auroc.value == pytest.approx(1.0, abs=1e-12)
    assert mr.mean_predicted_risk.value == pytest.approx(2.8 / 6, abs=1e-12)
    assert me.brier.value == pytest.approx(0.225, abs=1e-12)
    assert me.auroc.value == pytest.approx(0.75, abs=1e-12)


def test_labeled_unlabeled_with_probabilities_computes_no_outcome_metrics(fixture_dir):
    ref = _ref(fixture_dir)
    ev = validate_cohort(
        pd.DataFrame({"p": [0.3, 0.4, 0.8]}), CohortMapping(None, "p"), cohort="Evaluation"
    )
    check_cross_cohort(ref, ev, consistent_event_meaning_declared=True)
    me = compute_cohort_metrics(ev)
    assert me.mean_predicted_risk.value == pytest.approx(1.5 / 3, abs=1e-12)
    for m in (me.n, me.n_events, me.n_nonevents, me.prevalence, me.brier, me.auroc):
        assert not m.is_valid and m.value is None and "unlabeled" in m.reason
    assert me.roc is None
    # Reference metrics are unaffected by the evaluation cohort.
    assert compute_cohort_metrics(ref).brier.value == pytest.approx(0.4 / 6, abs=1e-12)


def test_unlabeled_without_probabilities_has_only_na_never_zero(fixture_dir):
    ref = _ref(fixture_dir)
    ev = validate_cohort(
        _load(fixture_dir, "unlabeled_features.csv"),
        CohortMapping(None, None),
        cohort="Evaluation",
        require_probabilities=False,
    )
    check_cross_cohort(ref, ev, consistent_event_meaning_declared=False)
    me = compute_cohort_metrics(ev)
    assert ev.n_rows == 4  # rows retained
    for m in (me.n, me.n_events, me.prevalence, me.mean_predicted_risk, me.brier, me.auroc):
        assert m.value is None and m.reason and m.display_text().startswith("N/A — ")
    assert "probab" in me.mean_predicted_risk.reason.lower()


def test_labeled_evaluation_requires_probabilities_and_complete_labels(fixture_dir):
    df = _load(fixture_dir, "invalid_label_partial.csv")
    with pytest.raises(ValidationError, match="missing or blank label"):
        validate_cohort(df, LABELED, cohort="Evaluation", require_probabilities=False)
    with pytest.raises(ValidationError, match="probability column is required"):
        validate_cohort(df, CohortMapping("y_true", None), cohort="Evaluation")


def test_wrong_event_mapping_requires_explicit_correction():
    ev_df = pd.DataFrame({"y": ["no", "yes", "no"], "p": [0.2, 0.7, 0.3]})
    with pytest.raises(ValidationError, match="positive event"):
        validate_cohort(ev_df, CohortMapping("y", "p"), cohort="Evaluation")
    # Declaring the wrong value as positive is not guessed away; it flips the events.
    wrong = validate_cohort(ev_df, CohortMapping("y", "p", "no"), cohort="Evaluation")
    right = validate_cohort(ev_df, CohortMapping("y", "p", "yes"), cohort="Evaluation")
    assert wrong.y_true.tolist() == [1, 0, 1] and right.y_true.tolist() == [0, 1, 0]
