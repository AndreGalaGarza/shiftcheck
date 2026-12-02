"""Reference-consistent quantile calibration edges (PLAN T014, SPEC §5.2, D11).

Pure, Streamlit-free. Edges are derived **only** from the reference cohort's
predicted probabilities (or, for a standalone evaluation, from the one
labeled cohort) and are then reused unchanged for every cohort.

Boundary convention (explicit, used everywhere):

* ``interior_cuts`` are unique, strictly increasing values ``c_1 < ... < c_m``
  with ``min(reference) < c_1`` and ``c_m <= max(reference)``.
* Displayed outer bounds are extended to the closed probability domain:
  ``edges = (0.0, c_1, ..., c_m, 1.0)``.
* Bin ``i`` is the left-closed, right-open interval ``[edges[i], edges[i+1])``,
  except the last bin, which is closed on both sides ``[c_m, 1.0]``.
* Assignment is ``numpy.searchsorted(interior_cuts, p, side="right")``: a
  probability exactly equal to a cut belongs to the bin **above** that cut.
  Every ``p`` in [0, 1] (including 0, 1 and values outside the reference's
  observed range) is assigned to exactly one bin; outer endpoints cannot be
  double-counted; a cut at 1 creates a final bin containing only 1.

Cut selection: for ``B`` requested bins, the candidate cuts are the reference
quantiles at ``k/B`` (``k = 1..B-1``) computed with ``numpy.quantile(...,
method="higher")``, so every cut is an observed reference value. Coincident
cuts (tied predictions) are collapsed, and cuts equal to the reference minimum
are dropped (they would only create an empty lower bin). Ties are never split,
so the **effective** number of bins may be below the request; a constant
reference yields one effective bin. Under this rule every effective bin
contains at least one reference observation.
"""

from __future__ import annotations

from dataclasses import dataclass
from numbers import Integral
from typing import Any

import numpy as np

__all__ = [
    "DEFAULT_N_BINS",
    "MIN_N_BINS",
    "MAX_N_BINS",
    "CalibrationEdges",
    "make_calibration_edges",
    "assign_bins",
    "calibration_table",
]

DEFAULT_N_BINS = 10
# SPEC §5.2: bounded control "e.g., 2–20" — engineering default, not a project decision.
MIN_N_BINS = 2
MAX_N_BINS = 20


def _as_probabilities(values: Any, what: str) -> np.ndarray:
    p = np.asarray(values, dtype=np.float64)
    if p.ndim != 1:
        raise ValueError(f"{what} must be a 1-D array of probabilities")
    if p.size and (not np.isfinite(p).all() or p.min() < 0.0 or p.max() > 1.0):
        raise ValueError(f"{what} must contain only finite values in [0, 1]")
    return p


@dataclass(frozen=True)
class CalibrationEdges:
    """One immutable edge object shared by reference and comparison cohorts."""

    requested_bins: int
    interior_cuts: tuple[float, ...]
    n_source: int

    @property
    def effective_bins(self) -> int:
        return len(self.interior_cuts) + 1

    @property
    def edges(self) -> tuple[float, ...]:
        """Displayed boundaries with outer bounds extended to [0, 1]."""
        return (0.0, *self.interior_cuts, 1.0)

    @property
    def collapsed(self) -> bool:
        """True when ties reduced the effective bins below the request."""
        return self.effective_bins < self.requested_bins

    def interval_label(self, bin_id: int, digits: int = 4) -> str:
        e = self.edges
        if not 0 <= bin_id < self.effective_bins:
            raise IndexError(f"bin_id {bin_id} outside 0..{self.effective_bins - 1}")
        right = "]" if bin_id == self.effective_bins - 1 else ")"
        return f"[{e[bin_id]:.{digits}f}, {e[bin_id + 1]:.{digits}f}{right}"

    def boundary_table(self) -> list[dict[str, Any]]:
        """Reviewable per-bin interval description (no counts; see T015)."""
        e = self.edges
        last = self.effective_bins - 1
        return [
            {
                "bin": i,
                "lower": e[i],
                "upper": e[i + 1],
                "lower_closed": True,
                "upper_closed": i == last,
                "interval": self.interval_label(i),
            }
            for i in range(self.effective_bins)
        ]

    def assign(self, prob: Any) -> np.ndarray:
        return assign_bins(self, prob)

    def to_dict(self) -> dict[str, Any]:
        return {
            "requested_bins": self.requested_bins,
            "effective_bins": self.effective_bins,
            "interior_cuts": list(self.interior_cuts),
            "edges": list(self.edges),
            "n_source": self.n_source,
            "convention": "bins are [lower, upper) except the last, [lower, 1.0]; "
            "p equal to a cut belongs to the upper bin",
        }


def make_calibration_edges(reference_prob: Any, n_bins: int = DEFAULT_N_BINS) -> CalibrationEdges:
    """Build quantile edges from reference probabilities only.

    Raises ``ValueError`` for an empty or invalid probability vector or an
    out-of-range ``n_bins`` rather than silently repairing inputs.
    """
    if isinstance(n_bins, bool) or not isinstance(n_bins, Integral):
        raise ValueError("n_bins must be an integer")
    n_bins = int(n_bins)
    if not MIN_N_BINS <= n_bins <= MAX_N_BINS:
        raise ValueError(f"n_bins must be between {MIN_N_BINS} and {MAX_N_BINS}")

    p = _as_probabilities(reference_prob, "reference_prob")
    if p.size == 0:
        raise ValueError("reference_prob is empty; calibration edges are undefined")

    levels = np.arange(1, n_bins) / n_bins
    candidates = np.quantile(p, levels, method="higher")
    cuts = np.unique(candidates)  # sorted, coincident cuts collapsed
    cuts = cuts[cuts > p.min()]
    return CalibrationEdges(
        requested_bins=n_bins,
        interior_cuts=tuple(float(c) for c in cuts),
        n_source=int(p.size),
    )


def assign_bins(edges: CalibrationEdges, prob: Any) -> np.ndarray:
    """Zero-based bin IDs in ``0..edges.effective_bins-1`` for each probability.

    Uses the supplied edges as-is; never recomputes quantiles from ``prob``.
    """
    if not isinstance(edges, CalibrationEdges):
        raise TypeError("edges must be a CalibrationEdges instance")
    p = _as_probabilities(prob, "prob")
    cuts = np.asarray(edges.interior_cuts, dtype=np.float64)
    return np.searchsorted(cuts, p, side="right").astype(np.int64)


def calibration_table(
    edges: CalibrationEdges, y_true: Any, y_prob: Any, *,
    cohort: str | None = None, scenario: str | None = None,
) -> dict[str, Any]:
    """Summarize each shared reference bin, keeping empty bins explicit.

    Undefined tables and empty-bin rates use null values and reasons rather
    than numeric sentinel values. Inputs are never filtered or modified.
    """
    if not isinstance(edges, CalibrationEdges):
        raise TypeError("edges must be a CalibrationEdges instance")
    metadata = {"cohort": cohort, "scenario": scenario, "edges": edges.to_dict()}
    if y_true is None or y_prob is None:
        missing = "outcomes" if y_true is None else "probabilities"
        return {**metadata, "status": "unavailable", "reason": f"{missing} are not mapped", "n": None, "bins": []}
    p = _as_probabilities(y_prob, "y_prob")
    y = np.asarray(y_true)
    if y.ndim != 1 or y.shape != p.shape or not np.isin(y, (0, 1)).all():
        raise ValueError("outcomes must be a matching 1-D vector of 0/1 values")
    if not p.size:
        return {**metadata, "status": "unavailable", "reason": "no observations", "n": 0, "bins": []}
    ids = assign_bins(edges, p)
    rows = []
    for bounds in edges.boundary_table():
        selected = ids == bounds["bin"]
        n = int(selected.sum())
        events = int(y[selected].sum())
        rows.append({
            **bounds, "n": n, "events": events,
            "mean_predicted": float(p[selected].mean()) if n else None,
            "observed_rate": float(events / n) if n else None,
            "status": "valid" if n else "unavailable",
            "reason": None if n else "empty bin",
        })
    return {**metadata, "status": "valid", "reason": None, "n": int(p.size), "bins": rows}
