"""Data parsing and validation (CSV reading, resource limits).

T006 scope: safe CSV reading with hard resource limits. Label/probability
mapping and cohort validity are PLAN T007 and are not implemented here.

Policy (SPEC §§4.3-4.4, D14, D34, D40):
- CSV only; at most 25 MB per file (checked before any parsing) and 100,000
  data rows per dataset (checked before the DataFrame is built).
- The raw header is inspected with the ``csv`` module *before* pandas can
  rename duplicate columns to ``a.1``-style names.
- Oversized or malformed input is rejected, never truncated.
- Nothing is cached, logged or written to disk. Error messages never include
  cell values; they may name header fields and row/column counts only.
"""

from __future__ import annotations

import csv
import io
from typing import Iterable

import pandas as pd

# Approved upload limits (SPEC §4.4, D40). Streamlit's ``maxUploadSize`` in
# .streamlit/config.toml (megabytes) is aligned with MAX_UPLOAD_BYTES.
MAX_UPLOAD_BYTES = 25 * 1024 * 1024
MAX_ROWS = 100_000


class ValidationError(ValueError):
    """Input rejected. The message is short, actionable and free of record data."""


def _read_bytes(source) -> bytes:
    """Return raw bytes from bytes-like or file-like input, bounded by the limit."""
    if isinstance(source, (bytes, bytearray, memoryview)):
        data = bytes(source)
    elif hasattr(source, "read"):
        data = source.read(MAX_UPLOAD_BYTES + 1)
        if isinstance(data, str):
            raise ValidationError("Upload must be a binary CSV file.")
    else:
        raise ValidationError("Unsupported upload object; expected CSV bytes.")
    if len(data) > MAX_UPLOAD_BYTES:
        raise ValidationError(
            f"File exceeds the {MAX_UPLOAD_BYTES // (1024 * 1024)} MB limit; "
            "it was not read. Reduce the file size and try again."
        )
    return data


def _decode(data: bytes) -> str:
    if b"\x00" in data:
        raise ValidationError("File is not a valid UTF-8 text CSV (binary content found).")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise ValidationError(
            "Unsupported encoding; save the file as UTF-8 CSV and try again."
        ) from None


def _inspect_header(header: list[str]) -> None:
    names = [h.strip() for h in header]
    if any(n == "" for n in names):
        raise ValidationError("Header contains an empty column name.")
    seen: set[str] = set()
    dupes: list[str] = []
    for n in names:
        if n in seen and n not in dupes:
            dupes.append(n)
        seen.add(n)
    if dupes:
        shown = ", ".join(repr(d) for d in dupes[:5])
        raise ValidationError(
            f"Duplicate column names are not allowed: {shown}. Rename them and re-upload."
        )


def read_uploaded_csv(
    source,
    filename: str | None = None,
    required_columns: Iterable[str] = (),
) -> pd.DataFrame:
    """Safely read one uploaded CSV into a DataFrame, or raise ValidationError.

    ``source`` is raw bytes or a binary file-like object (e.g. a Streamlit
    ``UploadedFile``); ``filename`` defaults to ``source.name`` when present.
    Checks, in order: extension, byte limit, emptiness, encoding, raw header
    (empty/duplicate names), structural row scan with row limit, required
    columns. Only then is pandas used, so a rejected file never produces a
    partial frame. All rows are returned; none are dropped or truncated.
    """
    name = filename if filename is not None else getattr(source, "name", None)
    if name is not None and not str(name).lower().endswith(".csv"):
        raise ValidationError("Only .csv files are supported.")

    data = _read_bytes(source)  # byte limit enforced before any parsing
    if not data.strip():
        raise ValidationError("File is empty.")
    text = _decode(data)

    # Structural scan on the raw text (before pandas mangles duplicate headers).
    try:
        reader = csv.reader(io.StringIO(text, newline=""), strict=True)
        header: list[str] | None = None
        n_rows = 0
        for row in reader:
            if not row:  # blank line; pandas skips these too
                continue
            if header is None:
                header = row
                _inspect_header(header)
                continue
            if len(row) != len(header):
                raise ValidationError(
                    f"Malformed CSV: data row {n_rows + 1} has {len(row)} fields; "
                    f"expected {len(header)}."
                )
            n_rows += 1
            if n_rows > MAX_ROWS:
                raise ValidationError(
                    f"Dataset exceeds the {MAX_ROWS:,}-row limit; it was not analyzed. "
                    "Reduce the number of rows and try again."
                )
    except csv.Error:
        raise ValidationError("Malformed CSV (unparseable quoting or oversized field).") from None

    if header is None:
        raise ValidationError("File is empty.")
    if n_rows == 0:
        raise ValidationError("File has a header but no data rows.")

    columns = [h.strip() for h in header]
    missing = [c for c in required_columns if c not in columns]
    if missing:
        raise ValidationError(
            "Missing required column(s): " + ", ".join(repr(c) for c in missing) + "."
        )

    try:
        df = pd.read_csv(io.StringIO(text), skipinitialspace=False)
    except (pd.errors.ParserError, pd.errors.EmptyDataError, ValueError):
        raise ValidationError("Malformed CSV; the file could not be parsed.") from None

    if len(df) != n_rows or list(df.columns) != header:
        # Defensive: parser disagreed with the structural scan; never analyze it.
        raise ValidationError("Malformed CSV; row or column count could not be reconciled.")
    df.columns = columns
    return df
