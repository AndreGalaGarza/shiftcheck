"""One aggregate analysis object shared by the UI tabs and the CSV exports.

Inputs are validated cohorts; the returned dictionary holds no row-level data.
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone

import numpy as np

from .calibration import calibration_table, make_calibration_edges
from .calibration_fit import calibration_regression
from .extra_metrics import compute_extra_metrics
from .uncertainty import (BOOT_SEED, DEFAULT_B, LEVEL, bootstrap_replicates, contrast_interval,
                          effective_b, percentile_interval, wilson_interval)
from .interpretation import build_descriptive_findings
from .metrics import compute_cohort_metrics
from .shift import compute_shift
from .stress import stress_comparison
from .subgroup import compute_subgroup_metrics
from .validation import ValidatedCohort


def run_metadata(mode: str, scenario: str, **settings) -> dict:
    now = datetime.now(timezone.utc)
    return {"run_id": uuid.uuid4().hex[:12], "run_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "mode": mode, "scenario": scenario, **settings}


def compute_extended(cohort: ValidatedCohort, metrics, *, seed: int, b: int):
    """Intervals, calibration regression and extra metrics for one labeled cohort.

    Returns ``(extended, replicates)``; ``replicates`` is kept out of the result dict.
    """
    if not (cohort.labeled and cohort.has_probabilities) or cohort.n_rows == 0:
        return None, None
    y, p = cohort.y_true, cohort.y_prob
    reps = bootstrap_replicates(y, p, b=b, seed=seed)
    brier = metrics.brier.value if metrics.brier.is_valid else None
    auroc = metrics.auroc.value if metrics.auroc.is_valid else None
    prev = wilson_interval(int(y.sum()), int(y.size))
    extended = {
        "intervals": {
            "auroc": percentile_interval(reps.auroc, auroc, name="auroc", b=reps.b, seed=seed),
            "brier": percentile_interval(reps.brier, brier, name="brier", b=reps.b, seed=seed),
            "prevalence": {"name": "prevalence", "status": "valid", "level": LEVEL, "method": "Wilson score",
                           "lower": prev[0], "upper": prev[1], "point": float(y.mean()), "reason": None,
                           "b": None, "seed": None, "n_failed": 0}},
        "bootstrap": {"b": reps.b, "requested_b": b, "seed": seed, "n_failed_auroc": reps.n_failed_auroc,
                      "level": LEVEL, "method": "percentile bootstrap of rows (independent rows assumed)"},
        "calibration_fit": calibration_regression(y, p),
        "extra": compute_extra_metrics(y, p, cohort=cohort.name)}
    return extended, reps


def add_bin_intervals(table: dict) -> None:
    """Attach Wilson intervals to occupied calibration bins (in place)."""
    for row in table.get("bins", []):
        ci = wilson_interval(int(row["events"]), int(row["n"])) if row["n"] else None
        row["rate_lower"], row["rate_upper"] = (None, None) if ci is None else ci


def analyze(reference: ValidatedCohort | None, evaluation: ValidatedCohort, *, n_bins: int,
            stress: tuple[float, float] | None = None, subgroup: str | None = None,
            features: dict | None = None, constructed_shift: bool = False,
            bootstrap_b: int = DEFAULT_B, contrast_independent: bool | None = None,
            contrast_note: str | None = None) -> dict:
    """Standalone (``reference=None``) or reference-versus-evaluation analysis."""
    cohorts = [c for c in (reference, evaluation) if c is not None]
    source = reference if reference is not None else evaluation
    calibration = None
    if source.labeled and source.has_probabilities:
        edges = make_calibration_edges(source.y_prob, n_bins)
        calibration = {
            "edges": edges.to_dict(),
            "source": "reference predictions only" if reference is not None else "this cohort's predictions",
            "tables": [calibration_table(edges, c.y_true, c.y_prob, cohort=c.name) for c in cohorts]}
    stressed = None
    if stress is not None and calibration and evaluation.labeled and evaluation.has_probabilities:
        stressed = stress_comparison(edges, evaluation.y_true, evaluation.y_prob, *stress,
                                     cohort=evaluation.name)
    groups = []
    if subgroup is not None:
        for c in cohorts:
            if c.labeled and subgroup not in c.frame.columns:
                raise ValueError(f"subgroup column is missing from the {c.name} cohort")
            column = c.frame[subgroup] if c.labeled else c.frame.index.to_series()
            groups.append(compute_subgroup_metrics(column, c.y_true, c.y_prob, cohort=c.name))
    shift = None
    if reference is not None:
        shift = compute_shift(reference.frame, evaluation.frame, features or {},
                              reference.y_prob, evaluation.y_prob)
    parts, reps = [], []
    for i, c in enumerate(cohorts):
        metrics = compute_cohort_metrics(c)
        extended, rep = compute_extended(c, metrics, seed=BOOT_SEED + i, b=bootstrap_b)
        parts.append({"metrics": metrics, "summary": c.to_dict(), "extended": extended})
        reps.append(rep)
    for block in (calibration, stressed):   # stress tables get Wilson intervals too
        for table in (block or {}).get("tables", []):
            if table.get("status", "valid") == "valid":
                add_bin_intervals(table)
    contrasts = None
    if reference is not None:
        contrasts = {"status": "unavailable", "rows": [], "reason": None}
        if reps[0] is None or reps[1] is None:
            contrasts["reason"] = "both cohorts must be labeled with probabilities"
        elif contrast_independent is False:
            contrasts["reason"] = contrast_note or "cohorts are not independent; independent-sample inference withheld"
        else:
            if reps[0].b != reps[1].b:  # recompute at a common resample count
                common = min(reps[0].b, reps[1].b)
                reps = [bootstrap_replicates(c.y_true, c.y_prob, b=common, seed=BOOT_SEED + i)
                        for i, c in enumerate(cohorts)]
            rows = []
            for which, label in (("auroc", "AUROC"), ("brier", "Brier score")):
                pts = [getattr(part["metrics"], which) for part in parts]
                a = pts[1].value if pts[1].is_valid else None
                r = pts[0].value if pts[0].is_valid else None
                ci = contrast_interval(reps[1], reps[0], which, a, r)
                ci["label"] = f"{label}: evaluation minus reference"
                rows.append(ci)
            contrasts.update(status="valid", rows=rows, reason=None,
                             note=contrast_note or "Assumes the two cohorts are independent samples (no shared patients).")
    result = {"cohorts": parts, "contrasts": contrasts,
              "calibration": calibration, "stress": stressed, "subgroups": groups,
              "subgroup": subgroup, "shift": shift, "constructed_shift": constructed_shift}
    result["findings"] = build_descriptive_findings(result)
    return result
