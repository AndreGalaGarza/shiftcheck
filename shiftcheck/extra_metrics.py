"""Average precision, precision-recall curve and log-loss (labeled cohorts).

Precision and average precision depend on outcome prevalence: a random ranking has
AP equal to the prevalence, so AP must be read against that baseline and is not
comparable across cohorts with different prevalence without it. Log-loss is
computed without probability clipping; it is infinite (reported unavailable) if any
event has p = 0 or any non-event has p = 1.
"""
from __future__ import annotations

import numpy as np
from scipy.special import xlogy, xlog1py
from sklearn.metrics import average_precision_score, precision_recall_curve

from .results import MetricResult


def compute_extra_metrics(y_true, y_prob, *, cohort: str | None = None) -> dict:
    y = np.asarray(y_true, dtype=np.int64)
    p = np.asarray(y_prob, dtype=np.float64)
    n = int(y.size)
    kw = {"n": n, "cohort": cohort}
    events = int(y.sum())
    prevalence = events / n if n else None
    out: dict = {"prevalence_baseline": prevalence, "pr_curve": None}
    if n == 0 or events == 0:
        out["average_precision"] = MetricResult.unavailable(
            "average_precision", "no events: precision-recall is undefined", **kw)
    else:
        out["average_precision"] = MetricResult.valid(
            "average_precision", float(average_precision_score(y, p)), **kw)
        prec, rec, thr = precision_recall_curve(y, p)
        out["pr_curve"] = {"precision": prec.tolist(), "recall": rec.tolist(), "baseline": prevalence}
    if n == 0:
        out["log_loss"] = MetricResult.unavailable("log_loss", "no rows", **kw)
    elif np.any((p == 0.0) & (y == 1)) or np.any((p == 1.0) & (y == 0)):
        out["log_loss"] = MetricResult.unavailable(
            "log_loss", "infinite: an event has p = 0 or a non-event has p = 1 (no clipping applied)", **kw)
    else:
        loss = -float(np.mean(xlogy(y, p) + xlog1py(1 - y, -p)))
        out["log_loss"] = MetricResult.valid("log_loss", loss, **kw)
    return out
