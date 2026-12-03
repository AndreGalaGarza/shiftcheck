"""One aggregate analysis object shared by the UI tabs and the CSV exports.

Inputs are validated cohorts; the returned dictionary holds no row-level data.
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone

from .calibration import calibration_table, make_calibration_edges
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


def analyze(reference: ValidatedCohort | None, evaluation: ValidatedCohort, *, n_bins: int,
            stress: tuple[float, float] | None = None, subgroup: str | None = None,
            features: dict | None = None, constructed_shift: bool = False) -> dict:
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
    result = {"cohorts": [{"metrics": compute_cohort_metrics(c), "summary": c.to_dict()}
                          for c in cohorts],
              "calibration": calibration, "stress": stressed, "subgroups": groups,
              "subgroup": subgroup, "shift": shift, "constructed_shift": constructed_shift}
    result["findings"] = build_descriptive_findings(result)
    return result
