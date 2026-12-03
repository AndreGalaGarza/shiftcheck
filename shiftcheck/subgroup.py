"""One-variable subgroup performance (PLAN T017, SPEC §5.3). Aggregates only."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .categories import category_labels
from .metrics import compute_core_metrics

MISSING = "Unknown/Missing"
MIN_N, MIN_EVENTS, MIN_NONEVENTS = 30, 5, 5
MANY_CATEGORIES = 20


def small_sample_warnings(n: int, events: int) -> list[str]:
    """Heuristic interpretation warnings, not precision guarantees."""
    out = []
    if n < MIN_N:
        out.append(f"n < {MIN_N}")
    if events < MIN_EVENTS:
        out.append(f"events < {MIN_EVENTS}")
    if n - events < MIN_NONEVENTS:
        out.append(f"nonevents < {MIN_NONEVENTS}")
    return out


def compute_subgroup_metrics(groups: pd.Series, y_true, y_prob, *, cohort: str) -> dict:
    """Metrics for every level of ``groups``; no level is dropped or merged."""
    if y_true is None or y_prob is None:
        return {"cohort": cohort, "status": "unavailable",
                "reason": "subgroup performance requires outcomes and probabilities",
                "rows": [], "warnings": [], "n": None}
    y, p = np.asarray(y_true), np.asarray(y_prob, dtype=float)
    if len(groups) != y.size or y.shape != p.shape:
        raise ValueError("groups, outcomes and probabilities must have equal length")
    labels = category_labels([groups], MISSING)[0]
    rows = []
    for level in sorted(set(labels), key=lambda v: (v == MISSING, v)):
        chosen = labels == level
        m = compute_core_metrics(y[chosen], p[chosen], cohort=cohort)
        n, events = int(m.n.value), int(m.n_events.value)
        rows.append({"cohort": cohort, "group": level, "n": n, "events": events,
                     "nonevents": n - events, "prevalence": m.prevalence,
                     "mean_predicted_risk": m.mean_predicted_risk, "brier": m.brier,
                     "auroc": m.auroc, "warnings": small_sample_warnings(n, events)})
    warnings = []
    if len(rows) > MANY_CATEGORIES:
        warnings.append(f"{cohort}: {len(rows)} categories (more than {MANY_CATEGORIES}); "
                        "all are retained, and many are likely to be small.")
    total = sum(r["n"] for r in rows)
    if total != y.size:
        raise AssertionError("subgroup counts do not reconcile")
    return {"cohort": cohort, "status": "valid", "reason": None, "rows": rows,
            "warnings": warnings, "n": int(total)}
