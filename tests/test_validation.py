"""T006: safe CSV reading and hard resource limits (SPEC §§4.3-4.4)."""

import io
import tomllib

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
