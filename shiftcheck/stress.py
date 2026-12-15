"""Aggregate original-vs-artificial probability comparison (PLAN T023).

Claude Code proposed the design; Codex applied it. Inputs are not mutated.
"""
from __future__ import annotations
import numpy as np
from .calibration import CalibrationEdges, calibration_table
from .calibration_fit import calibration_regression
from .extra_metrics import compute_extra_metrics
from .metrics import compute_core_metrics
from .simulation import distort_probabilities


def stress_comparison(edges: CalibrationEdges, y_true, y_prob, a: float, b: float, *, cohort: str) -> dict:
    """Recompute metrics and calibration on original shared reference edges."""
    if y_true is None or y_prob is None:
        raise ValueError("stress testing requires labeled data with probabilities")
    y = np.asarray(y_true)
    p = np.asarray(y_prob, dtype=np.float64)
    q = distort_probabilities(p, a, b)
    original = compute_core_metrics(y, p, cohort=cohort)
    distorted = compute_core_metrics(y, q, cohort=f"{cohort} (artificial)")
    n_original, n_distorted = int(np.unique(p).size), int(np.unique(q).size)
    changed = (original.auroc.is_valid and distorted.auroc.is_valid
               and original.auroc.value != distorted.auroc.value)
    return {"a": float(a), "b": float(b), "original": original, "distorted": distorted,
            "tables": [calibration_table(edges, y, p, cohort=f"{cohort} — original"),
                       calibration_table(edges, y, q, cohort=f"{cohort} — artificial")],
            "extended": {"original": {"calibration_fit": calibration_regression(y, p),
                                      "extra": compute_extra_metrics(y, p, cohort=cohort)},
                         "distorted": {"calibration_fit": calibration_regression(y, q),
                                       "extra": compute_extra_metrics(y, q, cohort=f"{cohort} (artificial)")}},
            "distinct_original": n_original, "distinct_distorted": n_distorted,
            "ties_introduced": n_distorted < n_original, "auroc_changed": bool(changed)}
