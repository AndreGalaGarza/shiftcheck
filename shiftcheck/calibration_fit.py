"""Calibration-in-the-large, calibration intercept and slope (logistic recalibration).

Definitions (Steyerberg & Vergouwe 2014; Van Calster et al. 2016), with
``eta = logit(p)`` the model's predicted log-odds and ``y`` the 0/1 outcome:

* calibration-in-the-large (CITL): ``a`` in ``logit P(y=1) = a + eta`` (slope fixed
  at 1 via an offset). Ideal 0; positive means events occur more often than
  predicted on average.
* calibration intercept and slope: ``a, b`` in ``logit P(y=1) = a + b * eta``
  fitted jointly. Ideal intercept 0 and slope 1; slope < 1 means predictions are
  too extreme (overfitting-like), > 1 too moderate. The jointly fitted intercept is
  *not* CITL and is interpreted only together with the slope.

Fitting is unpenalized maximum likelihood by Newton-Raphson with step halving;
Wald standard errors come from the observed information. Predictions equal to
exactly 0 or 1 have infinite log-odds: they are **excluded from these fits and
counted**; Brier/AUROC/log-loss elsewhere are unaffected. Fits are reported
unavailable (never a number) for one outcome class, too few rows, constant
predictions (slope), non-convergence or (quasi-)separation.
"""
from __future__ import annotations

import numpy as np
from scipy.special import expit
from scipy.stats import norm

MIN_ROWS = 20
MAX_ITER = 100
TOL = 1e-10
BETA_LIMIT = 25.0     # |coefficient| beyond this is treated as separation / divergence
LEVEL = 0.95


def _loglik(eta: np.ndarray, y: np.ndarray) -> float:
    return float(np.sum(y * eta - np.logaddexp(0.0, eta)))


def _newton(x: np.ndarray, y: np.ndarray, offset: np.ndarray):
    """Return (beta, covariance) or raise ValueError(reason)."""
    beta = np.zeros(x.shape[1])
    ll = _loglik(x @ beta + offset, y)
    for _ in range(MAX_ITER):
        mu = expit(x @ beta + offset)
        w = mu * (1 - mu)
        grad = x.T @ (y - mu)
        info = x.T @ (x * w[:, None])
        try:
            step = np.linalg.solve(info, grad)
        except np.linalg.LinAlgError:
            raise ValueError("information matrix is singular (predictions carry too little variation)")
        t = 1.0
        while True:
            new = beta + t * step
            new_ll = _loglik(x @ new + offset, y)
            if new_ll >= ll - 1e-12 or t < 1e-8:
                break
            t /= 2
        beta, ll = new, new_ll
        if np.max(np.abs(beta)) > BETA_LIMIT:
            raise ValueError("coefficient diverged: complete or quasi-complete separation")
        if np.max(np.abs(t * step)) < TOL:
            mu = expit(x @ beta + offset)
            info = x.T @ (x * (mu * (1 - mu))[:, None])
            return beta, np.linalg.inv(info)
    raise ValueError("fit did not converge")


def _entry(name, value=None, se=None, reason=None, n=None, level=LEVEL, ideal=None) -> dict:
    out = {"name": name, "status": "valid" if value is not None else "unavailable", "value": value,
           "se": se, "lower": None, "upper": None, "level": level, "method": "Wald (unpenalized ML)",
           "ideal": ideal, "reason": reason, "n": n}
    if value is not None:
        z = float(norm.ppf(1 - (1 - level) / 2))
        out["lower"], out["upper"] = float(value - z * se), float(value + z * se)
    return out


def calibration_regression(y_true, y_prob) -> dict:
    """CITL, intercept and slope for one labeled cohort (see module docstring)."""
    y = np.asarray(y_true, dtype=np.float64)
    p = np.asarray(y_prob, dtype=np.float64)
    keep = (p > 0.0) & (p < 1.0)
    n_excl = int((~keep).sum())
    y, p = y[keep], p[keep]
    n = int(y.size)
    eta = np.log(p) - np.log1p(-p)
    meta = {"n_used": n, "n_excluded_endpoint": n_excl}
    names = (("calibration_in_the_large", 0.0), ("calibration_intercept", 0.0), ("calibration_slope", 1.0))

    def fail(reason: str) -> dict:
        return {**meta, **{k: _entry(k, reason=reason, n=n, ideal=i) for k, i in names}}

    if n < MIN_ROWS:
        return fail(f"fewer than {MIN_ROWS} rows with predictions strictly between 0 and 1")
    if y.min() == y.max():
        return fail("only one outcome class present")
    out = dict(meta)
    try:
        beta, cov = _newton(np.ones((n, 1)), y, eta)
        out["calibration_in_the_large"] = _entry("calibration_in_the_large", float(beta[0]),
                                                  float(np.sqrt(cov[0, 0])), n=n, ideal=0.0)
    except ValueError as exc:
        out["calibration_in_the_large"] = _entry("calibration_in_the_large", reason=str(exc), n=n, ideal=0.0)
    if np.ptp(eta) == 0:
        why = "predictions are constant, so the slope is not identifiable"
        out["calibration_intercept"] = _entry("calibration_intercept", reason=why, n=n, ideal=0.0)
        out["calibration_slope"] = _entry("calibration_slope", reason=why, n=n, ideal=1.0)
        return out
    try:
        beta, cov = _newton(np.column_stack([np.ones(n), eta]), y, np.zeros(n))
        out["calibration_intercept"] = _entry("calibration_intercept", float(beta[0]),
                                               float(np.sqrt(cov[0, 0])), n=n, ideal=0.0)
        out["calibration_slope"] = _entry("calibration_slope", float(beta[1]),
                                           float(np.sqrt(cov[1, 1])), n=n, ideal=1.0)
    except ValueError as exc:
        out["calibration_intercept"] = _entry("calibration_intercept", reason=str(exc), n=n, ideal=0.0)
        out["calibration_slope"] = _entry("calibration_slope", reason=str(exc), n=n, ideal=1.0)
    return out
