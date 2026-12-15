"""Deterministic uncertainty estimates: percentile bootstrap and Wilson intervals.

Pure functions, no Streamlit. Resampling is an ordinary nonparametric bootstrap
of rows (appropriate when rows are independent, as in the bundled demo that keeps
one encounter per patient). Resamples that contain a single outcome class cannot
give an AUROC; they are counted and, if more than ``MAX_FAIL_FRACTION`` of all
resamples, the interval is reported unavailable rather than computed from a
biased subset. Seed and resample count are returned with every interval.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy.stats import norm, rankdata

BOOT_SEED = 42
DEFAULT_B = 1000
MIN_B = 200
BUDGET = 50_000_000       # cap on n * B so large cohorts stay responsive
LEVEL = 0.95
MAX_FAIL_FRACTION = 0.05
_CHUNK_CELLS = 4_000_000  # resample cells held in memory at once


def effective_b(n: int, requested: int = DEFAULT_B) -> int:
    """Resample count after the compute-budget cap (never below MIN_B)."""
    return int(max(MIN_B, min(requested, BUDGET // max(n, 1))))


def auroc_batch(y: np.ndarray, p: np.ndarray) -> np.ndarray:
    """Rank-based AUROC (ties = average ranks) for each row of ``y``/``p``; NaN if one class."""
    n1 = y.sum(axis=1).astype(np.float64)
    n0 = y.shape[1] - n1
    ranks = rankdata(p, axis=1, method="average")
    u = (ranks * y).sum(axis=1) - n1 * (n1 + 1) / 2
    with np.errstate(invalid="ignore", divide="ignore"):
        out = u / (n1 * n0)
    out[(n1 == 0) | (n0 == 0)] = np.nan
    return out


@dataclass
class BootReplicates:
    auroc: np.ndarray
    brier: np.ndarray
    b: int
    seed: int

    @property
    def n_failed_auroc(self) -> int:
        return int(np.isnan(self.auroc).sum())


def bootstrap_replicates(y, p, *, b: int = DEFAULT_B, seed: int = BOOT_SEED) -> BootReplicates:
    """AUROC and Brier for ``b`` row resamples (budget-capped), deterministic in ``seed``."""
    y = np.asarray(y, dtype=np.int64)
    p = np.asarray(p, dtype=np.float64)
    n = y.size
    if n == 0:
        raise ValueError("cannot bootstrap an empty cohort")
    b = effective_b(n, b)
    rng = np.random.default_rng(seed)
    step = max(1, _CHUNK_CELLS // n)
    auc, brier = [], []
    done = 0
    while done < b:
        m = min(step, b - done)
        idx = rng.integers(0, n, size=(m, n))
        yb, pb = y[idx], p[idx]
        auc.append(auroc_batch(yb, pb))
        brier.append(((pb - yb) ** 2).mean(axis=1))
        done += m
    return BootReplicates(np.concatenate(auc), np.concatenate(brier), b, seed)


def percentile_interval(reps: np.ndarray, point: float | None, *, name: str, level: float = LEVEL,
                        b: int, seed: int) -> dict:
    """Percentile interval from replicates with failure accounting; dict is JSON-safe."""
    reps = np.asarray(reps, dtype=np.float64)
    failed = int(np.isnan(reps).sum())
    base = {"name": name, "level": level, "method": "percentile bootstrap", "b": int(b),
            "seed": int(seed), "n_failed": failed, "point": point}
    if failed / len(reps) > MAX_FAIL_FRACTION or point is None:
        reason = ("too many resamples lacked one outcome class" if point is not None
                  else "statistic undefined for this cohort")
        return {**base, "status": "unavailable", "lower": None, "upper": None, "reason": reason}
    ok = reps[~np.isnan(reps)]
    lo, hi = np.quantile(ok, [(1 - level) / 2, 1 - (1 - level) / 2])
    return {**base, "status": "valid", "lower": float(lo), "upper": float(hi), "reason": None}


def wilson_interval(events: int, n: int, level: float = LEVEL) -> tuple[float, float] | None:
    """Wilson score interval for a proportion; ``None`` when n == 0."""
    if n <= 0:
        return None
    z = float(norm.ppf(1 - (1 - level) / 2))
    phat = events / n
    denom = 1 + z * z / n
    centre = (phat + z * z / (2 * n)) / denom
    half = z * math.sqrt(phat * (1 - phat) / n + z * z / (4 * n * n)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def contrast_interval(reps_a: BootReplicates, reps_b: BootReplicates, which: str,
                      point_a: float | None, point_b: float | None, *, level: float = LEVEL) -> dict:
    """Interval for (A - B) from independent replicate streams (cohorts must be independent)."""
    if reps_a.b != reps_b.b:
        raise ValueError("replicate counts must match")
    if reps_a.seed == reps_b.seed:
        raise ValueError("independent cohorts need different bootstrap seeds")
    diff = getattr(reps_a, which) - getattr(reps_b, which)
    point = None if point_a is None or point_b is None else point_a - point_b
    return percentile_interval(diff, point, name=f"{which} difference", level=level,
                               b=reps_a.b, seed=reps_a.seed)
