"""Data parsing and validation (CSV reading, resource limits, cohort mapping).

T006: safe CSV reading with hard resource limits.
T007: explicit per-cohort outcome/probability mapping and cohort validity.

Reading policy (SPEC §§4.3-4.4, D14, D34, D40):
- CSV only; at most 25 MB per file (checked before any parsing) and 100,000
  data rows per dataset (checked before the DataFrame is built).
- The raw header is inspected with the ``csv`` module *before* pandas can
  rename duplicate columns to ``a.1``-style names.
- Oversized or malformed input is rejected, never truncated.
- Nothing is cached, logged or written to disk. Error messages never include
  cell values; they may name header fields and row/column counts only.

Mapping policy (SPEC §§4.1-4.3, D14, D23, D29):
- Each cohort has its own :class:`CohortMapping` (outcome column, probability
  column, declared positive/negative labels); mappings are never shared.
- ``outcome_column=None`` is the explicit "fully unlabeled" declaration. A
  mapped outcome column must be complete: any missing/blank label is rejected
  (missing labels are never treated as non-events).
- A numeric outcome whose observed values are a subset of {0, 1} maps
  directly (1 = event). Every other two-valued encoding (strings, booleans,
  other numeric codes) requires an explicitly declared positive label; the
  sign is never guessed from sorting or names. A one-class outcome stays
  valid; if the only observed value is not the declared positive label, the
  negative label must also be declared so the mapping is unambiguous.
- Probabilities, when mapped or required, must all be finite numeric values
  in [0, 1] (endpoints allowed). Invalid rows are counted and rejected, never
  dropped. A probability column may be omitted only when no prediction
  analysis is requested (``require_probabilities=False``).
- Two-cohort comparisons require the user's declaration that both cohorts
  use the same event meaning; equivalence is never inferred from codes.
- Row totals are preserved: validated arrays have one entry per input row
  and the input DataFrame is not modified.
"""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass, field
from typing import Any, Iterable

import numpy as np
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


# ---------------------------------------------------------------------------
# T007: explicit label/probability mapping and cohort validity
# ---------------------------------------------------------------------------

Label = str | int | float | bool


@dataclass(frozen=True)
class CohortMapping:
    """User-selected column roles and event definition for ONE cohort.

    ``outcome_column=None`` explicitly declares the cohort fully unlabeled.
    ``probability_column=None`` means no predicted probabilities are mapped.
    ``positive_label`` names the observed outcome value that means the event;
    it is required unless the outcome is numeric 0/1. ``negative_label`` is
    optional, but needed when a one-class outcome does not contain the
    declared positive label.
    """

    outcome_column: str | None = None
    probability_column: str | None = None
    positive_label: Label | None = None
    negative_label: Label | None = None


@dataclass(frozen=True)
class ValidatedCohort:
    """A cohort that passed mapping validation (all rows retained).

    ``y_true`` is an int8 array of 0/1 (1 = declared event) or ``None`` when
    the cohort is explicitly unlabeled; ``y_prob`` is a float64 array in
    [0, 1] or ``None`` when no probability column was mapped. Both have
    exactly ``n_rows`` entries. ``frame`` is the unmodified input DataFrame.
    """

    name: str
    n_rows: int
    mapping: CohortMapping
    event_definition: str | None
    y_true: np.ndarray | None
    y_prob: np.ndarray | None
    frame: pd.DataFrame = field(repr=False, compare=False)
    warnings: tuple[str, ...] = ()

    @property
    def labeled(self) -> bool:
        return self.y_true is not None

    @property
    def has_probabilities(self) -> bool:
        return self.y_prob is not None

    @property
    def n_events(self) -> int | None:
        return None if self.y_true is None else int(self.y_true.sum())

    @property
    def n_nonevents(self) -> int | None:
        return None if self.y_true is None else self.n_rows - int(self.y_true.sum())

    def to_dict(self) -> dict[str, Any]:
        """Aggregate, JSON-serializable mapping summary (no row-level data)."""

        def _lab(v: Label | None) -> Any:
            return None if v is None else (v if isinstance(v, (bool, int, str)) else float(v))

        return {
            "cohort": self.name,
            "n_rows": self.n_rows,
            "labeled": self.labeled,
            "has_probabilities": self.has_probabilities,
            "outcome_column": self.mapping.outcome_column,
            "probability_column": self.mapping.probability_column,
            "positive_label": _lab(self.mapping.positive_label),
            "negative_label": _lab(self.mapping.negative_label),
            "event_definition": self.event_definition,
            "n_events": self.n_events,
            "n_nonevents": self.n_nonevents,
            "warnings": list(self.warnings),
        }


def _blank_mask(s: pd.Series) -> np.ndarray:
    """Missing values: NaN/None (incl. pandas NA markers) or whitespace-only text."""
    mask = s.isna().to_numpy()
    if not (pd.api.types.is_numeric_dtype(s) or pd.api.types.is_bool_dtype(s)):
        text = s.astype("string").str.strip()
        mask = mask | (text == "").fillna(False).to_numpy(dtype=bool)
    return mask


def _parse_probabilities(s: pd.Series) -> tuple[np.ndarray | None, list[str]]:
    """Return (float array, problems). Problems hold counts only, never values."""
    n = len(s)
    missing = _blank_mask(s)
    if pd.api.types.is_bool_dtype(s):
        return None, [f"{n} value(s) are boolean, not numeric probabilities"]
    if not pd.api.types.is_numeric_dtype(s):
        bool_count = sum(isinstance(v, (bool, np.bool_)) for v in s)
        if bool_count:
            return None, [f"{bool_count} value(s) are boolean, not numeric probabilities"]
    if pd.api.types.is_numeric_dtype(s):
        values = s.to_numpy(dtype="float64", na_value=np.nan)
        nonnumeric = np.zeros(n, dtype=bool)
    else:
        values = pd.to_numeric(s, errors="coerce").to_numpy(dtype="float64", na_value=np.nan)
        nonnumeric = np.isnan(values) & ~missing
    nonfinite = np.isinf(values)
    finite = np.isfinite(values)
    out_of_range = np.zeros(n, dtype=bool)
    out_of_range[finite] = (values[finite] < 0.0) | (values[finite] > 1.0)

    problems = []
    for count, what in (
        (int(missing.sum()), "missing or blank"),
        (int(nonnumeric.sum()), "non-numeric"),
        (int(nonfinite.sum()), "infinite"),
        (int(out_of_range.sum()), "outside [0, 1]"),
    ):
        if count:
            problems.append(f"{count} value(s) {what}")
    return (None if problems else values), problems


def _same_number(a: Any, b: Label) -> bool:
    try:
        return float(a) == float(b)
    except (TypeError, ValueError):
        return False


def _map_outcome(
    s: pd.Series, mapping: CohortMapping
) -> tuple[np.ndarray, str, list[str]]:
    """Map a complete outcome column to 0/1. Raises ValidationError on problems."""
    col = mapping.outcome_column
    pos, neg = mapping.positive_label, mapping.negative_label
    missing = _blank_mask(s)
    if missing.all():
        raise ValidationError(
            f"Outcome column {col!r} has no observed labels. To analyze an unlabeled "
            "cohort, select 'no outcome column (fully unlabeled)' explicitly."
        )
    if missing.any():
        raise ValidationError(
            f"Outcome column {col!r} has {int(missing.sum())} missing or blank label(s). "
            "Labeled analyses require every label; missing labels are not treated as "
            "non-events. Complete the labels or declare the cohort fully unlabeled."
        )

    is_bool = pd.api.types.is_bool_dtype(s)
    is_numeric = pd.api.types.is_numeric_dtype(s) and not is_bool
    if is_numeric:
        values = s.to_numpy(dtype="float64")
        if not np.isfinite(values).all():
            raise ValidationError(f"Outcome column {col!r} contains infinite values.")
        observed = sorted(set(values.tolist()))
        if set(observed) <= {0.0, 1.0}:
            # Numeric 0/1 maps directly: 1 = event (SPEC §4.2, D29).
            if pos is not None and not (not isinstance(pos, bool) and _same_number(pos, 1)):
                raise ValidationError(
                    f"Outcome column {col!r} is numeric 0/1, which maps directly with 1 as "
                    "the event; a different positive label cannot be declared. Recode "
                    "upstream if 0 denotes the event."
                )
            if neg is not None and not (not isinstance(neg, bool) and _same_number(neg, 0)):
                raise ValidationError(
                    f"Outcome column {col!r} is numeric 0/1; the negative label must be 0."
                )
            return (values == 1.0).astype(np.int8), "outcome = 1", []

        def matches(label: Label) -> np.ndarray:
            if isinstance(label, bool) or not _same_number(label, label):
                raise ValidationError(
                    f"Declared label for numeric outcome column {col!r} must be a number."
                )
            return values == float(label)
    else:
        text = s.astype(str).to_numpy()
        observed = sorted(set(text.tolist()))

        def matches(label: Label) -> np.ndarray:
            return text == str(label)

    if len(observed) > 2:
        raise ValidationError(
            f"Outcome column {col!r} has {len(observed)} distinct values; a binary "
            "outcome must have at most two."
        )
    if pos is None:
        raise ValidationError(
            f"Outcome column {col!r} is not numeric 0/1. Explicitly select which value "
            "is the positive event; it is never inferred from names or sort order."
        )
    if pos == neg or (neg is not None and (
        str(pos) == str(neg) or (is_numeric and _same_number(pos, neg))
    )):
        raise ValidationError("Positive and negative labels must differ.")

    is_pos = matches(pos)
    if neg is not None:
        is_neg = matches(neg)
        if not (is_pos | is_neg).all():
            raise ValidationError(
                f"Outcome column {col!r} contains values other than the declared "
                "positive and negative labels."
            )
    elif len(observed) == 2:
        if not is_pos.any():
            raise ValidationError(
                f"Declared positive label {pos!r} is not among the two observed values "
                f"of outcome column {col!r}."
            )
    elif not is_pos.any():
        # One class observed and it is not the declared event: require the
        # negative label too, so a typo cannot silently create all non-events.
        raise ValidationError(
            f"Outcome column {col!r} has a single observed value that does not match "
            f"the declared positive label {pos!r}. Also declare the negative label to "
            "confirm that every row is a non-event."
        )
    return is_pos.astype(np.int8), f"outcome = {pos!r}", []


def validate_cohort(
    df: pd.DataFrame,
    mapping: CohortMapping,
    *,
    cohort: str,
    require_probabilities: bool = True,
) -> ValidatedCohort:
    """Validate one cohort's mapping; return normalized arrays or raise ValidationError.

    No row is ever dropped: either every row is valid for the mapped roles or
    the cohort is rejected with an explanation (counts only, no cell values).
    ``require_probabilities`` is False only when no prediction analysis is
    requested (for example, a features-only distribution-shift comparison).
    """
    if not isinstance(mapping, CohortMapping):
        raise TypeError("mapping must be a CohortMapping")
    if not isinstance(df, pd.DataFrame):
        raise TypeError("df must be a pandas DataFrame")
    label = f"{cohort} cohort"
    if len(df) == 0:
        raise ValidationError(f"{label}: dataset has no rows.")

    oc, pc = mapping.outcome_column, mapping.probability_column
    if oc is not None and oc == pc:
        raise ValidationError(
            f"{label}: the outcome and probability columns must be different columns."
        )
    absent = [c for c in (oc, pc) if c is not None and c not in df.columns]
    if absent:
        raise ValidationError(
            f"{label}: mapped column(s) not found: " + ", ".join(repr(c) for c in absent) + "."
        )
    if oc is None and (mapping.positive_label is not None or mapping.negative_label is not None):
        raise ValidationError(
            f"{label}: event labels were declared but no outcome column is mapped."
        )

    warnings: list[str] = []
    y_prob = None
    if pc is None:
        if require_probabilities:
            raise ValidationError(
                f"{label}: a predicted-probability column is required for the requested "
                "analyses. It may be omitted only for a features-only comparison."
            )
    else:
        y_prob, problems = _parse_probabilities(df[pc])
        if problems:
            raise ValidationError(
                f"{label}: probability column {pc!r} must contain finite numbers in [0, 1] "
                "for every row; found " + "; ".join(problems) + ". No rows were dropped; "
                "correct the file and re-upload."
            )

    y_true = None
    event_definition = None
    if oc is not None:
        try:
            y_true, event_definition, w = _map_outcome(df[oc], mapping)
        except ValidationError as exc:
            raise ValidationError(f"{label}: {exc}") from None
        warnings.extend(w)
        n_events = int(y_true.sum())
        if n_events in (0, len(y_true)):
            which = "events" if n_events == len(y_true) else "non-events"
            warnings.append(
                f"Only one outcome class observed (all {which}); AUROC and ROC are "
                "unavailable, while Brier score, prevalence and mean predicted risk "
                "remain defined."
            )
    else:
        warnings.append(
            "Cohort declared fully unlabeled; outcome-dependent analyses are disabled."
        )

    result = ValidatedCohort(
        name=cohort,
        n_rows=len(df),
        mapping=mapping,
        event_definition=event_definition,
        y_true=y_true,
        y_prob=y_prob,
        frame=df,
        warnings=tuple(warnings),
    )
    # Row totals preserved (no silent omission).
    for arr in (result.y_true, result.y_prob):
        assert arr is None or len(arr) == result.n_rows
    return result


def check_cross_cohort(
    reference: ValidatedCohort,
    evaluation: ValidatedCohort,
    *,
    consistent_event_meaning_declared: bool,
) -> None:
    """Validate a reference/evaluation pair; raise ValidationError if not allowed.

    The reference must be labeled (SPEC §4.1). Whenever event semantics matter
    (evaluation labeled or carrying probabilities), the user must declare that
    both cohorts' labels and probabilities refer to the same event; this is a
    user declaration, never inferred from label codes or column names.
    """
    if not reference.labeled:
        raise ValidationError(
            "Reference cohort must be labeled; only the evaluation cohort may be "
            "fully unlabeled."
        )
    if (evaluation.labeled or evaluation.has_probabilities) and not (
        consistent_event_meaning_declared is True
    ):
        raise ValidationError(
            "Confirm that the reference and evaluation outcomes and probabilities refer "
            "to the same positive event. The app cannot infer this from label codes."
        )
