"""Artificial probability stress on the log-odds scale (SPEC §5.5).

This does not alter labels or the reference cohort. Finite precision can
collapse distinct extreme outputs into ties, so rank invariance is not exact
in every floating-point calculation.
"""

from __future__ import annotations

import numpy as np
from scipy.special import expit


def distort_probabilities(probabilities, a: float = 0.0, b: float = 1.0) -> np.ndarray:
    """Return expit(a + b * logit(p)), preserving exact endpoints.

    The input must be a one-dimensional, finite vector in [0, 1]; the
    intercept must be finite and the scale finite and strictly positive.
    The returned array is separate from the input and is never clipped.
    """
    try:
        a, b = float(a), float(b)
        p = np.asarray(probabilities, dtype=np.float64)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("probabilities and parameters must be numeric") from exc
    if not np.isfinite(a) or not np.isfinite(b) or b <= 0:
        raise ValueError("a must be finite and b must be finite and positive")
    if p.ndim != 1 or not np.isfinite(p).all() or np.any((p < 0) | (p > 1)):
        raise ValueError("probabilities must be a finite 1-D vector in [0, 1]")
    result = p.copy()
    interior = (p > 0) & (p < 1)
    # Large but finite parameters can overflow the transformed logit; expit
    # correctly maps those signed infinities to the limiting probabilities.
    with np.errstate(over="ignore"):
        logits = np.log(p[interior]) - np.log1p(-p[interior])
        result[interior] = expit(a + b * logits)
    return result
