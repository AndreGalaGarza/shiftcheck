"""Offline partitions, fixed model and constructed shift (PLAN T028-T030).

Used only by ``scripts/build_demo.py``; the Streamlit app never imports this
module or fits any model.
"""
from __future__ import annotations

import re
import warnings

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.exceptions import ConvergenceWarning
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from demo_cohort import NUMERIC_PREDICTORS, PREDICTORS, SUBGROUPS

SEED = 42
PARTITIONS = ("development", "reference", "comparison")
# L2 penalty, C=1 (SPEC §3.3). scikit-learn 1.9 deprecates ``penalty="l2"``;
# ``l1_ratio=0.0`` is the documented equivalent.
MODEL_SETTINGS = {"C": 1.0, "l1_ratio": 0.0, "class_weight": None, "max_iter": 1000,
                  "random_state": SEED, "solver": "lbfgs"}
_AGE = re.compile(r"^\[(\d+)-(\d+)\)$")


def partition_indices(y, seed: int = SEED) -> dict[str, np.ndarray]:
    """Outcome-stratified disjoint 60/20/20 row positions (one row per patient).

    Two seeded stratified splits: 60% development, then the remaining 40% is
    halved. scikit-learn rounds the held-out size up at each step.
    """
    y = np.asarray(y)
    positions = np.arange(y.size)
    try:
        dev, rest = train_test_split(positions, train_size=0.6, random_state=seed, stratify=y)
        ref, comp = train_test_split(rest, train_size=0.5, random_state=seed, stratify=y[rest])
    except ValueError as exc:
        raise ValueError(f"Cannot make stratified 60/20/20 partitions: {exc}") from None
    parts = {"development": np.sort(dev), "reference": np.sort(ref), "comparison": np.sort(comp)}
    for name, rows in parts.items():
        if np.unique(y[rows]).size != 2:
            raise ValueError(f"The {name} partition does not contain both outcome classes")
    combined = np.concatenate(list(parts.values()))
    if combined.size != y.size or np.unique(combined).size != y.size:
        raise ValueError("Partitions are not disjoint and exhaustive")
    return parts


def model_frame(data: pd.DataFrame) -> pd.DataFrame:
    """Exactly the allowed predictors; missing age becomes the level ``Unknown``."""
    x = data.loc[:, list(PREDICTORS)].copy()
    x["age"] = x["age"].astype(object).where(x["age"].notna(), "Unknown")
    for col in NUMERIC_PREDICTORS:
        x[col] = x[col].astype(float)
    return x


def build_pipeline() -> Pipeline:
    prep = ColumnTransformer([
        ("age", OneHotEncoder(handle_unknown="ignore"), ["age"]),
        ("numeric", Pipeline([("impute", SimpleImputer(strategy="median")),
                              ("scale", StandardScaler())]), list(NUMERIC_PREDICTORS)),
    ], remainder="drop")
    return Pipeline([("prep", prep), ("model", LogisticRegression(**MODEL_SETTINGS))])


def fit_development(data: pd.DataFrame) -> Pipeline:
    """Fit all learned preprocessing and the model on the development rows only."""
    with warnings.catch_warnings():
        warnings.simplefilter("error", ConvergenceWarning)  # investigate, never suppress
        return build_pipeline().fit(model_frame(data), data["y_true"].to_numpy())


def predict(pipeline: Pipeline, data: pd.DataFrame) -> np.ndarray:
    positive = list(pipeline.classes_).index(1)
    return pipeline.predict_proba(model_frame(data))[:, positive]


def export_frame(data: pd.DataFrame, prob: np.ndarray, prefix: str) -> pd.DataFrame:
    """Analysis-ready rows with synthetic IDs only (not formal anonymization)."""
    out = pd.DataFrame({"row_id": [f"{prefix}-{i:06d}" for i in range(1, len(data) + 1)],
                        "y_true": data["y_true"].to_numpy(dtype=int),
                        "y_prob": np.asarray(prob, dtype=float)})
    x = model_frame(data)
    out["age"] = x["age"].to_numpy()
    for col in SUBGROUPS:
        out[col] = data[col].astype(object).to_numpy()  # missing stays blank
    for col in NUMERIC_PREDICTORS:
        values = x[col].to_numpy()
        finite = values[~np.isnan(values)]
        out[col] = (pd.array(values, dtype="Float64").astype("Int64")
                    if np.all(finite == np.round(finite)) else values)
    return out


def age_is_60_plus(value) -> bool:
    """True only for a recognized UCI interval ``[lo-hi)`` with lo >= 60."""
    match = _AGE.match(value.strip()) if isinstance(value, str) else None
    return bool(match) and int(match.group(1)) >= 60


def age_weights(ages) -> np.ndarray:
    return np.array([3.0 if age_is_60_plus(a) else 1.0 for a in ages])


def age_enriched_subset(comparison: pd.DataFrame, seed: int = SEED) -> pd.DataFrame:
    """floor(n/2) rows without replacement, weight 3 for age >= 60, else 1.

    Outcomes are never read for selection; selected rows are returned unchanged
    in stable ``row_id`` order. This subset overlaps the original comparison.
    """
    ordered = comparison.sort_values("row_id", kind="stable").reset_index(drop=True)
    if ordered["row_id"].duplicated().any():
        raise ValueError("Synthetic row IDs must be unique")
    weights = age_weights(ordered["age"])
    chosen = np.random.default_rng(seed).choice(
        len(ordered), size=len(ordered) // 2, replace=False, p=weights / weights.sum())
    return ordered.iloc[np.sort(chosen)].reset_index(drop=True)
