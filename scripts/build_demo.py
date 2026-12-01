"""Offline demo preparation: UCI source metadata and integrity gate (T026).

Scope of this module at T026: source identity, the committed expected SHA-256
digest, and verification helpers only. Normalization, selection, splitting,
model fitting and export are later tasks (T027-T031) and are NOT implemented.

The expected digest is deliberately a committed constant. It is never updated
automatically; a changed upstream file must stop the build until the owner makes
a deliberate, reviewed revision of ``EXPECTED_SHA256``.
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

SOURCE_METADATA = {
    "dataset": "Diabetes 130-US Hospitals for Years 1999-2008",
    "landing_page": "https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008",
    "doi": "https://doi.org/10.24432/C5230J",
    # UNVERIFIED (recorded from recall, not inspected in this environment):
    # owner must confirm the exact URL/filename on the official page (V7).
    "archive_url": "https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip",
    "archive_filename": "diabetes+130-us+hospitals+for+years+1999-2008.zip",
    "data_member": "diabetic_data.csv",
    "mapping_member": "IDS_mapping.csv",
    "license": "UNVERIFIED (owner must confirm on the official UCI page before any data is committed)",
}

# Committed expected SHA-256 of the canonical source artifact.
# None = NOT YET RESOLVED. The owner must download the artifact manually from the
# official page, compute the digest independently, and commit it here. Never guess.
EXPECTED_SHA256: str | None = None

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


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 2 or args[0] != "--source":
        print("usage: build_demo.py --source PATH  (T026: integrity check only)", file=sys.stderr)
        return 2
    try:
        digest = verify_source_file(Path(args[1]))
    except (SourceIntegrityError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"Source verified: sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
