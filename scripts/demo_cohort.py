"""Offline patient-unique UCI cohort preparation (PLAN T027).

Claude Code proposed this design; Codex adapted it. The owner approved omitting
number_diagnoses (docs/spec-deviations.md). No network, disk writes or logging.
IDs are returned separately, transiently, solely for disjoint partition checks.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import numpy as np
import pandas as pd

OUTCOME_MAP = {"<30": 1, ">30": 0, "NO": 0}
NUMERIC_PREDICTORS = ("time_in_hospital", "num_lab_procedures", "num_procedures",
                      "num_medications", "number_outpatient", "number_emergency", "number_inpatient")
PREDICTORS = ("age",) + NUMERIC_PREDICTORS
SUBGROUPS = ("race", "gender")
REQUIRED = ("patient_nbr", "encounter_id", "readmitted") + PREDICTORS + SUBGROUPS


@dataclass(frozen=True)
class CohortResult:
    data: pd.DataFrame
    patient_ids: np.ndarray = field(repr=False)
    encounter_ids: np.ndarray = field(repr=False)
    provenance: dict


def prepare_cohort(raw: pd.DataFrame, seed: int = 42) -> CohortResult:
    """Select one uniformly sampled encounter per patient, independent of outcome.

    Patient and encounter IDs are validated as digit strings and sorted
    lexicographically, giving a stable documented order independent of input
    row order. The caller should read source columns explicitly as strings.
    Errors and aggregate provenance contain no ID or record values.
    """
    if not isinstance(raw, pd.DataFrame) or not raw.columns.is_unique:
        raise ValueError("Source must be a DataFrame with unique columns")
    absent = [c for c in REQUIRED if c not in raw.columns]
    if absent:
        raise ValueError("Source is missing required columns: " + ", ".join(absent))
    if raw.empty:
        raise ValueError("Source contains no rows")
    work = raw.loc[:, list(REQUIRED)].copy(deep=True)
    for col in REQUIRED:
        text = work[col].astype("string")
        if col != "readmitted":
            text = text.str.strip()
        work[col] = text.mask(text.isin(["", "?"]))
    for col in ("patient_nbr", "encounter_id"):
        valid = work[col].str.fullmatch(r"[0-9]+").fillna(False)
        if not valid.all():
            raise ValueError(f"{col}: missing or malformed identifiers in {int((~valid).sum())} rows")
    if work["encounter_id"].duplicated().any():
        raise ValueError("Encounter identifiers must be unique")
    valid_outcome = work["readmitted"].isin(OUTCOME_MAP)
    if not valid_outcome.all():
        raise ValueError(f"Outcome contains {int((~valid_outcome).sum())} missing or unsupported codes")
    for col in NUMERIC_PREDICTORS:
        parsed = pd.to_numeric(work[col], errors="coerce")
        invalid = work[col].notna() & parsed.isna()
        values = parsed.to_numpy(dtype=float, na_value=np.nan)
        if invalid.any() or np.isinf(values).any():
            raise ValueError(f"{col}: nonnumeric or infinite values are not allowed")
        work[col] = values
    missing_input = {c: int(work[c].isna().sum()) for c in PREDICTORS + SUBGROUPS}
    ordered = work.sort_values(["patient_nbr", "encounter_id"], kind="stable").reset_index(drop=True)
    patients, starts, counts = np.unique(ordered["patient_nbr"].to_numpy(dtype=str), return_index=True, return_counts=True)
    offsets = np.random.default_rng(seed).integers(0, counts)
    chosen = ordered.iloc[starts + offsets].reset_index(drop=True)
    patient_ids = chosen["patient_nbr"].to_numpy(dtype=str).copy()
    encounter_ids = chosen["encounter_id"].to_numpy(dtype=str).copy()
    data = chosen.loc[:, list(PREDICTORS + SUBGROUPS)].copy()
    data["y_true"] = chosen["readmitted"].map(OUTCOME_MAP).astype("int8")
    provenance = {"seed": int(seed), "sort_keys": ["patient_nbr", "encounter_id"],
                  "input_rows": len(work), "input_patients": len(patients),
                  "patients_with_multiple_encounters": int((counts > 1).sum()),
                  "selected_rows": len(data), "selected_positive": int(data["y_true"].sum()),
                  "missing_input": missing_input,
                  "missing_selected": {c: int(data[c].isna().sum()) for c in PREDICTORS + SUBGROUPS},
                  "predictors": list(PREDICTORS), "excluded_predictor": "number_diagnoses (owner-approved deviation)"}
    return CohortResult(data, patient_ids, encounter_ids, provenance)
