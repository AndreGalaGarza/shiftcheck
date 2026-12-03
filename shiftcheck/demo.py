"""Bundled UCI demo loading (PLAN T032). Offline, read-only, never fits a model."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .validation import CohortMapping, read_uploaded_csv

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
MANIFEST_NAME = "demo_manifest.json"
REFERENCE_FILE = "demo_reference.csv"
ORIGINAL = "Original held-out comparison"
AGE_SHIFT = "Artificial age-enriched comparison (constructed shift)"
SCENARIOS = {ORIGINAL: "demo_comparison_original.csv", AGE_SHIFT: "demo_comparison_age_shift.csv"}
MAPPING = CohortMapping(outcome_column="y_true", probability_column="y_prob")
EVENT_NOTE = "Event: inpatient readmission recorded within 30 days after discharge (UCI '<30')."
SUBGROUP_SUGGESTIONS = ("age", "race", "gender")
FEATURES = {"age": "categorical", "race": "categorical", "gender": "categorical",
            **{name: "numeric" for name in (
                "time_in_hospital", "num_lab_procedures", "num_procedures", "num_medications",
                "number_outpatient", "number_emergency", "number_inpatient")}}


class DemoDataError(RuntimeError):
    """Bundled demo files are missing or do not match the manifest."""


def load_manifest(data_dir: Path = DATA_DIR) -> dict:
    try:
        return json.loads((Path(data_dir) / MANIFEST_NAME).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise DemoDataError("The bundled demo manifest is missing or unreadable.") from None


def load_file(name: str, data_dir: Path = DATA_DIR):
    """Return ``(DataFrame, sha256)`` after verifying bytes against the manifest."""
    manifest = load_manifest(data_dir)
    try:
        data = (Path(data_dir) / name).read_bytes()
        expected = manifest["files"][name]["sha256"]
    except (OSError, KeyError):
        raise DemoDataError(f"Bundled demo file {name} is missing.") from None
    digest = hashlib.sha256(data).hexdigest()
    if digest != expected:
        raise DemoDataError(f"Bundled demo file {name} does not match its recorded checksum.")
    return read_uploaded_csv(data, name), digest
