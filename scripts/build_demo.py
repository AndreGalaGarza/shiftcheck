"""Offline demo build: verified UCI source -> bundled CSVs + manifest (T026-T031).

Usage:  python scripts/build_demo.py [--source PATH] [--out DIR] [--verify-only]

Without ``--source`` the official archive is downloaded (cached, git-ignored).
Either way the bytes must match the committed SHA-256 before anything is read.

The expected digest is deliberately a committed constant. It is never updated
automatically; a changed upstream file must stop the build until the owner makes
a deliberate, reviewed revision of ``EXPECTED_SHA256``.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
import urllib.request
import zipfile
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
CACHE = ROOT / "data" / "raw" / "uci-diabetes-296.zip"
EXPECTED_SOURCE_ROWS = 101_766
EXPECTED_SOURCE_PATIENTS = 71_518
PINNED = ("numpy", "pandas", "scipy", "scikit-learn")

SOURCE_METADATA = {
    "dataset": "Diabetes 130-US Hospitals for Years 1999-2008",
    "landing_page": "https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008",
    "doi": "https://doi.org/10.24432/C5230J",
    # URL verified against the official UCI download link; owner V7 remains pending.
    "archive_url": "https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip",
    "archive_filename": "diabetes+130-us+hospitals+for+years+1999-2008.zip",
    "data_member": "diabetic_data.csv",
    "mapping_member": "IDS_mapping.csv",
    "license": "CC BY 4.0 (UCI page; owner V7 and derived-output review pending)",
}

# Committed expected SHA-256 of the canonical source artifact.
# Downloaded from the official UCI link and hashed 2026-12-01. Independent owner
# V7 verification remains required; never automatically replace this value.
EXPECTED_SHA256: str | None = "f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a"

_HEX64 = re.compile(r"^[0-9a-f]{64}$")


class SourceIntegrityError(RuntimeError):
    """Raised when the source artifact cannot be verified against the committed digest."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path, chunk_size: int = 1 << 20) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_digest(actual: str, expected: str | None = None) -> str:
    """Return ``actual`` if it equals the committed digest, else raise.

    ``expected`` defaults to the module constant. An unset or malformed expected
    digest is an error, never a pass, and the constant is never rewritten.
    """
    if expected is None:
        expected = EXPECTED_SHA256
    if expected is None:
        raise SourceIntegrityError(
            "No expected SHA-256 is committed (EXPECTED_SHA256 is unset). "
            "The owner must record the verified digest; refusing to continue."
        )
    expected = expected.lower()
    if not _HEX64.match(expected):
        raise SourceIntegrityError("Committed expected SHA-256 is malformed.")
    if actual.lower() != expected:
        raise SourceIntegrityError(
            f"Source checksum mismatch: expected {expected}, got {actual.lower()}. "
            "The expected digest is not updated automatically; a deliberate, "
            "reviewed source/checksum revision is required."
        )
    return actual.lower()


def verify_source_file(path: Path, expected: str | None = None) -> str:
    """Hash a local file (``--source`` fallback or a downloaded copy) and verify it."""
    return verify_digest(sha256_file(Path(path)), expected)


def download_source(destination: Path | None = None) -> Path:
    """Fetch the official archive; never overwrite an existing file."""
    destination = CACHE if destination is None else destination
    if destination.exists():
        return destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(SOURCE_METADATA["archive_url"],
                                     headers={"User-Agent": "demo-build/1.0"})
    with urllib.request.urlopen(request, timeout=120) as response:
        data = response.read()
    verify_digest(sha256_bytes(data))
    with destination.open("xb") as handle:
        handle.write(data)
    return destination


def read_source(path: Path):
    """Read the verified archive's data member with every column as text."""
    import pandas as pd

    verify_source_file(path)
    with zipfile.ZipFile(path) as archive:
        payload = archive.read(SOURCE_METADATA["data_member"])
    return pd.read_csv(io.BytesIO(payload), dtype=str, keep_default_na=False)


def _pipeline_modules():
    if str(SCRIPTS) not in sys.path:
        sys.path.insert(0, str(SCRIPTS))
    import demo_cohort
    import demo_model

    return demo_cohort, demo_model


def _describe(frame, demo_model) -> dict:
    ages = frame["age"].astype(str)
    older = int(sum(demo_model.age_is_60_plus(a) for a in ages))
    return {"n": int(len(frame)), "events": int(frame["y_true"].sum()),
            "prevalence": float(frame["y_true"].mean()),
            "mean_predicted_risk": float(frame["y_prob"].mean()),
            "age_counts": {k: int(v) for k, v in sorted(ages.value_counts().items())},
            "age_60_plus": older, "age_60_plus_fraction": older / len(frame),
            "age_unknown": int((ages == "Unknown").sum())}


def build(raw):
    """Return ``(files: name -> CSV bytes, manifest)`` from a source DataFrame."""
    demo_cohort, demo_model = _pipeline_modules()
    cohort = demo_cohort.prepare_cohort(raw, seed=demo_model.SEED)
    parts = demo_model.partition_indices(cohort.data["y_true"].to_numpy(), seed=demo_model.SEED)
    patient_sets = {k: set(cohort.patient_ids[v]) for k, v in parts.items()}
    encounter_sets = {k: set(cohort.encounter_ids[v]) for k, v in parts.items()}
    for sets in (patient_sets, encounter_sets):
        if len(set().union(*sets.values())) != sum(len(s) for s in sets.values()):
            raise ValueError("Patients or encounters overlap between partitions")
    frames = {k: cohort.data.iloc[v].reset_index(drop=True) for k, v in parts.items()}
    pipeline = demo_model.fit_development(frames["development"])
    reference = demo_model.export_frame(
        frames["reference"], demo_model.predict(pipeline, frames["reference"]), "ref")
    comparison = demo_model.export_frame(
        frames["comparison"], demo_model.predict(pipeline, frames["comparison"]), "cmp")
    shifted = demo_model.age_enriched_subset(comparison)
    outputs = {"demo_reference.csv": reference,
               "demo_comparison_original.csv": comparison,
               "demo_comparison_age_shift.csv": shifted}
    files = {name: frame.to_csv(index=False, lineterminator="\n").encode("utf-8")
             for name, frame in outputs.items()}
    dev_y = frames["development"]["y_true"]
    manifest = {
        "schema_version": 1,
        "source": {**SOURCE_METADATA, "sha256": EXPECTED_SHA256, "rows": int(len(raw)),
                   "attribution": "Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). "
                   "Diabetes 130-US Hospitals for Years 1999-2008. UCI Machine Learning "
                   "Repository. https://doi.org/10.24432/C5230J. Licensed CC BY 4.0. "
                   "Derived files here are filtered, split and augmented with model predictions."},
        "code_sha256": {name: sha256_file(SCRIPTS / name)
                        for name in ("build_demo.py", "demo_cohort.py", "demo_model.py")},
        "python": "3.11",
        "packages": {name: metadata.version(name) for name in PINNED},
        "seed": demo_model.SEED,
        "outcome_mapping": demo_cohort.OUTCOME_MAP,
        "prediction_time": "hospital discharge",
        "predictors": list(demo_cohort.PREDICTORS),
        "subgroup_only": list(demo_cohort.SUBGROUPS),
        "spec_deviation": "number_diagnoses omitted (docs/spec-deviations.md)",
        "preprocessing": "age one-hot (missing -> Unknown; unseen ignored); numeric median "
                         "imputation then standard scaling; fitted on development rows only",
        "model": {"estimator": "sklearn.linear_model.LogisticRegression", "penalty": "l2",
                  **demo_model.MODEL_SETTINGS,
                  "iterations": int(pipeline.named_steps["model"].n_iter_[0]), "converged": True},
        "selection": cohort.provenance,
        "partitions": {"method": "outcome-stratified 60/20/20, patient-disjoint, seed 42",
                       "development": {"n": int(len(dev_y)), "events": int(dev_y.sum()),
                                       "prevalence": float(dev_y.mean())},
                       "patient_overlap": 0},
        "cohorts": {name: _describe(frame, demo_model) for name, frame in outputs.items()},
        "age_shift": {"method": "floor(n/2) of the original comparison without replacement, "
                      "seed 42, weight 3 for age interval lower bound >= 60 else 1; outcomes "
                      "not used", "overlaps_original_comparison": True,
                      "interpretation": "Constructed selection shift; not temporal drift or "
                      "external validation."},
        "files": {name: {"sha256": sha256_bytes(data), "bytes": len(data)}
                  for name, data in files.items()},
        "columns": list(reference.columns),
    }
    return files, manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the bundled SHIFTCheck demo files.")
    parser.add_argument("--source", type=Path, help="local copy of the official UCI zip")
    parser.add_argument("--out", type=Path, default=ROOT / "data")
    parser.add_argument("--verify-only", action="store_true", help="check the digest and stop")
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    try:
        source = args.source or download_source()
        digest = verify_source_file(source)
        print(f"Source verified: sha256={digest}")
        if args.verify_only:
            return 0
        raw = read_source(source)
        if len(raw) != EXPECTED_SOURCE_ROWS or raw["patient_nbr"].nunique() != EXPECTED_SOURCE_PATIENTS:
            raise ValueError("Source row or patient count differs from the verified source")
        files, manifest = build(raw)
    except (SourceIntegrityError, OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    args.out.mkdir(parents=True, exist_ok=True)
    files["demo_manifest.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    for name, data in files.items():
        (args.out / name).write_bytes(data)
        print(f"wrote {args.out / name} sha256={sha256_bytes(data)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
