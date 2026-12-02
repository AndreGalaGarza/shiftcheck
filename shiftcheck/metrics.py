"""Pure statistical calculations (no Streamlit imports).

Core labeled-cohort metrics (PLAN T008, SPEC §5.1): counts, prevalence, mean
predicted risk, Brier score, AUROC and ROC-curve data. Calibration, subgroup,
shift and simulation modules follow in T014–T022.

Undefined statistics are returned as ``unavailable`` :class:`MetricResult`
values with a reason, never as a numeric zero (SPEC §5.6). All valid labeled
rows are used as denominators; nothing is clipped, rounded or dropped.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

import numpy as np
from sklearn.metrics import roc_auc_score, roc_curve

from .results import MetricResult
from .validation import ValidatedCohort

__all__ = ["RocCurveData", "CoreMetrics", "compute_core_metrics", "compute_cohort_metrics"]

_NO_LABELS = "cohort is unlabeled (no outcome column mapped)"
_NO_PROBS = "no predicted-probability column mapped"
_NO_ROWS = "no observations"


@dataclass(frozen=True)
class RocCurveData:
    """Output of ``sklearn.metrics.roc_curve`` (positive class = declared event)."""

    fpr: np.ndarray
    tpr: np.ndarray
    thresholds: np.ndarray

    def to_dict(self) -> dict[str, Any]:
        # sklearn's first threshold is +inf, which is not valid JSON -> None.
        return {
            "fpr": [float(v) for v in self.fpr],
            "tpr": [float(v) for v in self.tpr],
            "thresholds": [float(v) if math.isfinite(v) else None for v in self.thresholds],
        }


@dataclass(frozen=True)
class CoreMetrics:
    """SPEC §5.1 metrics for one labeled cohort.

    ``roc`` is ``None`` exactly when ``roc_reason`` explains why it is
    unavailable (one outcome class, unlabeled, no probabilities, no rows).
    """

    n: MetricResult
    n_events: MetricResult
    n_nonevents: MetricResult
    prevalence: MetricResult
    mean_predicted_risk: MetricResult
    brier: MetricResult
    auroc: MetricResult
    roc: RocCurveData | None
    roc_reason: str | None

    def to_dict(self) -> dict[str, Any]:
        return {
            "n": self.n.to_dict(),
            "n_events": self.n_events.to_dict(),
            "n_nonevents": self.n_nonevents.to_dict(),
            "prevalence": self.prevalence.to_dict(),
            "mean_predicted_risk": self.mean_predicted_risk.to_dict(),
            "brier": self.brier.to_dict(),
            "auroc": self.auroc.to_dict(),
            "roc": None if self.roc is None else self.roc.to_dict(),
            "roc_reason": self.roc_reason,
        }


def compute_core_metrics(
    y_true: np.ndarray | None,
    y_prob: np.ndarray | None,
    *,
    cohort: str | None = None,
) -> CoreMetrics:
    """Compute core metrics from 0/1 outcomes and probabilities in [0, 1].

    ``y_true=None`` means an unlabeled cohort; ``y_prob=None`` means no
    probability column. Inputs are assumed validated (see ``validation``);
    shape/range violations are rejected with ``ValueError`` rather than
    silently repaired.
    """
    y = None if y_true is None else np.asarray(y_true)
    p = None if y_prob is None else np.asarray(y_prob, dtype=np.float64)

    if y is not None:
        if y.ndim != 1 or not np.isin(y, (0, 1)).all():
            raise ValueError("y_true must be a 1-D array of 0/1 values")
        y = y.astype(np.int64)
    if p is not None:
        if p.ndim != 1 or not np.isfinite(p).all() or p.min(initial=0.0) < 0 or p.max(initial=1.0) > 1:
            raise ValueError("y_prob must be a 1-D array of finite values in [0, 1]")
    if y is not None and p is not None and y.shape != p.shape:
        raise ValueError("y_true and y_prob must have the same length")

    kw: dict[str, Any] = {"cohort": cohort}
    n_obs = int((y if y is not None else p).shape[0]) if (y is not None or p is not None) else 0

    def unavailable(name: str, reason: str) -> MetricResult:
        return MetricResult.unavailable(name, reason, n=n_obs, **kw)

    # --- counts and prevalence (need labels) -------------------------------
    if y is None:
        n_res = unavailable("n", _NO_LABELS)
        ev = unavailable("n_events", _NO_LABELS)
        nev = unavailable("n_nonevents", _NO_LABELS)
        prev = unavailable("prevalence", _NO_LABELS)
    elif n_obs == 0:
        n_res = MetricResult.valid("n", 0, n=0, **kw)
        ev = MetricResult.valid("n_events", 0, n=0, **kw)
        nev = MetricResult.valid("n_nonevents", 0, n=0, **kw)
        prev = unavailable("prevalence", _NO_ROWS)
    else:
        n_events = int(y.sum())
        n_res = MetricResult.valid("n", n_obs, n=n_obs, **kw)
        ev = MetricResult.valid("n_events", n_events, n=n_obs, **kw)
        nev = MetricResult.valid("n_nonevents", n_obs - n_events, n=n_obs, **kw)
        prev = MetricResult.valid("prevalence", float(np.mean(y)), n=n_obs, **kw)

    # --- probability-based metrics ----------------------------------------
    if p is None or n_obs == 0:
        reason = _NO_PROBS if p is None else _NO_ROWS
        mean_risk = unavailable("mean_predicted_risk", reason)
    else:
        mean_risk = MetricResult.valid("mean_predicted_risk", float(np.mean(p)), n=n_obs, **kw)

    if y is None or p is None or n_obs == 0:
        reason = _NO_LABELS if y is None else (_NO_PROBS if p is None else _NO_ROWS)
        brier = unavailable("brier", reason)
    else:
        # SPEC §5.1: NumPy mean squared error, no clipping.
        brier = MetricResult.valid("brier", float(np.mean((p - y) ** 2)), n=n_obs, **kw)

    # --- AUROC / ROC (need both classes) ----------------------------------
    roc: RocCurveData | None = None
    if y is None:
        auc_reason: str | None = _NO_LABELS
    elif p is None:
        auc_reason = _NO_PROBS
    elif n_obs == 0:
        auc_reason = _NO_ROWS
    else:
        n_pos = int(y.sum())
        if n_pos == 0:
            auc_reason = "only one outcome class present (no events); AUROC and ROC are undefined"
        elif n_pos == n_obs:
            auc_reason = "only one outcome class present (no nonevents); AUROC and ROC are undefined"
        else:
            auc_reason = None

    if auc_reason is None:
        auroc = MetricResult.valid("auroc", float(roc_auc_score(y, p)), n=n_obs, **kw)
        fpr, tpr, thr = roc_curve(y, p)
        roc = RocCurveData(fpr=fpr, tpr=tpr, thresholds=thr)
    else:
        auroc = unavailable("auroc", auc_reason)

    return CoreMetrics(
        n=n_res,
        n_events=ev,
        n_nonevents=nev,
        prevalence=prev,
        mean_predicted_risk=mean_risk,
        brier=brier,
        auroc=auroc,
        roc=roc,
        roc_reason=auc_reason,
    )


def compute_cohort_metrics(cohort: ValidatedCohort) -> CoreMetrics:
    """Core metrics for a validated cohort (single calculation path for UI/exports)."""
    return compute_core_metrics(cohort.y_true, cohort.y_prob, cohort=cohort.name)
