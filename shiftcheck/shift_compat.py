"""Pure, aggregate-only shift feature and ID checks (PLAN T012).

Claude Code designed this helper; Codex adapted and applied it. No records are
joined, dropped, cached, or returned by the ID summary.
"""
from __future__ import annotations

from collections.abc import Mapping
import pandas as pd


def _columns(frame, label):
    if not isinstance(frame, pd.DataFrame):
        raise ValueError(f"{label} must be a DataFrame")
    if not frame.columns.is_unique or any(not isinstance(c, str) for c in frame.columns):
        raise ValueError(f"{label} must have unique string column names")
    return list(frame.columns)


def feature_compatibility(reference, evaluation, *, excluded=(), type_overrides=None):
    """Classify same-named features; callers exclude mapped roles on either side.

    Explicit 'categorical' declarations preserve numeric-coded categories;
    explicit 'numeric' declarations require numeric types in both cohorts.
    Differently named fields require an upstream rename.
    """
    rc, ec = _columns(reference, "reference"), _columns(evaluation, "evaluation")
    excluded = set(excluded)
    declarations = {} if type_overrides is None else type_overrides
    if not isinstance(declarations, Mapping):
        raise ValueError("type_overrides must be a mapping")
    for name, kind in declarations.items():
        if name not in rc or name not in ec or name in excluded or kind not in ("numeric", "categorical"):
            raise ValueError("type declarations must name a shared, eligible column and a supported type")
    common = [c for c in rc if c in ec and c not in excluded]
    compatible, incompatible = {}, {}
    for name in common:
        a, b = reference[name], evaluation[name]
        declared = declarations.get(name)
        if declared == "categorical":
            compatible[name] = "categorical"
            continue
        numeric_a = pd.api.types.is_numeric_dtype(a.dtype) and not pd.api.types.is_bool_dtype(a.dtype)
        numeric_b = pd.api.types.is_numeric_dtype(b.dtype) and not pd.api.types.is_bool_dtype(b.dtype)
        if declared == "numeric" and not (numeric_a and numeric_b):
            incompatible[name] = "Declared numeric but a cohort is nonnumeric; correct upstream or declare categorical."
        elif declared is None and numeric_a != numeric_b:
            incompatible[name] = "Incompatible inferred types; correct upstream or explicitly declare categorical."
        else:
            compatible[name] = declared or ("numeric" if numeric_a else "categorical")
    return {"compatible": compatible, "incompatible": incompatible,
            "reference_only": [c for c in rc if c not in ec and c not in excluded],
            "evaluation_only": [c for c in ec if c not in rc and c not in excluded],
            "note": "Only same-named features are compared; rename differing names upstream."}


def _nonmissing_ids(frame, column, label):
    _columns(frame, label)
    if column not in frame.columns:
        raise ValueError(f"{label} ID column is not present")
    s = frame[column]
    missing = s.isna() | s.map(lambda x: isinstance(x, str) and not x.strip())
    valid = s.loc[~missing]
    try:
        distinct = int(valid.nunique())
    except TypeError as exc:
        raise ValueError(f"{label} IDs must be scalar values") from exc
    return valid, {"rows": len(s), "missing": int(missing.sum()),
                   "nonmissing": int(len(valid)), "distinct": distinct,
                   "duplicate_rows": int(len(valid) - distinct)}


def id_overlap(reference, evaluation, reference_id=None, evaluation_id=None):
    """Return aggregate missing, duplicate and overlap counts; never ID values."""
    _columns(reference, "reference")
    _columns(evaluation, "evaluation")
    ref = ev = None
    rs = es = None
    if reference_id is not None:
        ref, rs = _nonmissing_ids(reference, reference_id, "reference")
    if evaluation_id is not None:
        ev, es = _nonmissing_ids(evaluation, evaluation_id, "evaluation")
    shared = None
    if ref is not None and ev is not None:
        shared = int(ref[ref.isin(ev)].nunique())
    return {"reference": rs, "evaluation": es, "shared_distinct": shared,
            "note": "Overlap is interpretable only under a shared ID scheme; no rows were joined, removed or deduplicated."}
