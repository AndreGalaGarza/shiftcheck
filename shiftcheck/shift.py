"""Descriptive two-cohort distribution shift (PLAN T019-T021, SPEC §5.4).

KS statistic for numeric values, total variation distance for categories. No
p-values, thresholds or alerts. Returned objects hold aggregates only; all
statistics use every eligible row.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import ks_2samp, wasserstein_distance

from .categories import category_labels

MISSING = "Missing"
HISTOGRAM_BINS = 30
SIDES = ("reference", "evaluation")


def _numeric_side(values) -> tuple[dict, np.ndarray]:
    series = pd.Series(values)
    if not pd.api.types.is_numeric_dtype(series) or pd.api.types.is_bool_dtype(series):
        if series.notna().any():
            raise ValueError("numeric shift requires numeric values")
    x = series.to_numpy(dtype=float, na_value=np.nan)
    finite = x[np.isfinite(x)]
    total, missing = int(x.size), int(np.isnan(x).sum())
    summary = {"n_total": total, "n_valid": int(finite.size), "n_missing": missing,
               "n_nonfinite": int(np.isinf(x).sum()),
               "missing_rate": missing / total if total else None}
    for name, fn in (("mean", np.mean), ("q25", lambda v: np.quantile(v, .25)),
                     ("median", np.median), ("q75", lambda v: np.quantile(v, .75)),
                     ("min", np.min), ("max", np.max)):
        summary[name] = float(fn(finite)) if finite.size else None
    return summary, finite


def compute_numeric_shift(reference, evaluation, *, name: str) -> dict:
    ref, r = _numeric_side(reference)
    ev, e = _numeric_side(evaluation)
    result = {"feature": name, "type": "numeric", "reference": ref, "evaluation": ev,
              "ks": None, "wasserstein": None, "status": "unavailable", "reason": None,
              "histogram": None}
    empty = [side for side, v in zip(SIDES, (r, e)) if not v.size]
    if empty:
        result["reason"] = f"no finite nonmissing values in the {' and '.join(empty)} cohort"
        return result
    result["ks"] = float(ks_2samp(r, e).statistic)
    with np.errstate(over="ignore", invalid="ignore"):
        w = float(wasserstein_distance(r, e))   # 1-Wasserstein distance, in the feature's own units
    result["wasserstein"] = w if np.isfinite(w) else None
    result["status"] = "valid"
    values = np.concatenate([r, e])
    with np.errstate(over="ignore"):
        if not np.isfinite(values.max() - values.min()):
            return result  # statistic is defined; the range is too wide to draw
    edges = np.histogram_bin_edges(values, bins=HISTOGRAM_BINS)
    result["histogram"] = {
        "edges": [float(v) for v in edges],
        "reference": [float(v) for v in np.histogram(r, edges)[0] / r.size],
        "evaluation": [float(v) for v in np.histogram(e, edges)[0] / e.size]}
    return result


def compute_categorical_shift(reference, evaluation, *, name: str) -> dict:
    """TVD over the union of categories, with missing as its own category."""
    series = [pd.Series(reference), pd.Series(evaluation)]
    labels = category_labels(series, MISSING)
    counts = [pd.Series(v, dtype=object).value_counts().to_dict() for v in labels]
    totals = [len(v) for v in labels]
    result = {"feature": name, "type": "categorical", "tvd": None, "jsd": None, "status": "unavailable",
              "reason": None, "categories": []}
    for side, c, total in zip(SIDES, counts, totals):
        missing = int(c.get(MISSING, 0))
        result[side] = {"n_total": total, "n_missing": missing,
                        "missing_rate": missing / total if total else None}
    if not all(totals):
        result["reason"] = "a cohort has no rows"
        return result
    for level in sorted(set(counts[0]) | set(counts[1]), key=lambda v: (v == MISSING, v)):
        r, e = int(counts[0].get(level, 0)), int(counts[1].get(level, 0))
        result["categories"].append({"category": level, "reference_count": r,
                                     "reference_proportion": r / totals[0],
                                     "evaluation_count": e,
                                     "evaluation_proportion": e / totals[1]})
    # Clamp only the floating-point excess above the mathematical bound of 1.
    result["tvd"] = min(1.0, float(0.5 * np.abs(
        np.array([c["reference_proportion"] for c in result["categories"]])
        - np.array([c["evaluation_proportion"] for c in result["categories"]])).sum()))
    ref_p = np.array([c["reference_proportion"] for c in result["categories"]])
    ev_p = np.array([c["evaluation_proportion"] for c in result["categories"]])
    m = 0.5 * (ref_p + ev_p)       # Jensen-Shannon divergence, base 2 (bounded in [0, 1]); 0*log 0 = 0
    kl = lambda a: float(np.sum(np.where(a > 0, a * np.log2(np.where(a > 0, a, 1) / np.where(m > 0, m, 1)), 0.0)))
    result["jsd"] = min(1.0, max(0.0, 0.5 * kl(ref_p) + 0.5 * kl(ev_p)))
    result["status"] = "valid"
    return result


def compute_shift(ref_frame, ev_frame, features: dict, ref_prob, ev_prob) -> dict:
    """``features`` maps same-named columns to ``numeric`` or ``categorical``."""
    numeric, categorical = [], []
    for name, kind in features.items():
        if kind == "numeric":
            numeric.append(compute_numeric_shift(ref_frame[name], ev_frame[name], name=name))
        elif kind == "categorical":
            categorical.append(compute_categorical_shift(ref_frame[name], ev_frame[name], name=name))
        else:
            raise ValueError(f"unsupported feature type for {name}")
    if ref_prob is None or ev_prob is None:
        side = "reference" if ref_prob is None else "evaluation"
        prediction = {"feature": "predicted probability", "type": "numeric", "status": "unavailable",
                      "reason": f"{side} cohort has no predicted probabilities", "ks": None,
                      "reference": None, "evaluation": None, "histogram": None}
    else:
        prediction = compute_numeric_shift(ref_prob, ev_prob, name="predicted probability")
    return {"prediction": prediction, "numeric": numeric, "categorical": categorical}
