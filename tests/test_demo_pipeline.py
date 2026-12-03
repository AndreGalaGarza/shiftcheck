"""T026 checksum-gate tests on tiny in-memory fixtures (no network, no UCI data)."""

import hashlib
import importlib.util
from pathlib import Path

import pytest

_PATH = Path(__file__).resolve().parents[1] / "scripts" / "build_demo.py"
_spec = importlib.util.spec_from_file_location("build_demo", _PATH)
bd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bd)

PAYLOAD = b"tiny,fixture\n1,2\n"
# Independent oracle: hashlib on the literal bytes, not the function under test.
GOOD = hashlib.sha256(PAYLOAD).hexdigest()


def test_checksum_accepts_identical_bytes():
    assert bd.verify_digest(bd.sha256_bytes(PAYLOAD), GOOD) == GOOD


def test_checksum_rejects_altered_bytes():
    with pytest.raises(bd.SourceIntegrityError, match="mismatch"):
        bd.verify_digest(bd.sha256_bytes(PAYLOAD + b"x"), GOOD)


def test_checksum_local_file_fallback_matches_same_hash(tmp_path):
    f = tmp_path / "src.bin"
    f.write_bytes(PAYLOAD)
    assert bd.sha256_file(f) == GOOD
    assert bd.verify_source_file(f, GOOD) == GOOD
    f.write_bytes(PAYLOAD + b"x")
    with pytest.raises(bd.SourceIntegrityError):
        bd.verify_source_file(f, GOOD)


def test_checksum_unset_expected_digest_fails_not_passes(monkeypatch):
    monkeypatch.setattr(bd, "EXPECTED_SHA256", None)
    with pytest.raises(bd.SourceIntegrityError, match="unset"):
        bd.verify_digest(GOOD)


def test_checksum_malformed_expected_digest_rejected():
    with pytest.raises(bd.SourceIntegrityError, match="malformed"):
        bd.verify_digest(GOOD, "abc")


def test_checksum_never_updates_expected_digest_automatically(monkeypatch):
    monkeypatch.setattr(bd, "EXPECTED_SHA256", GOOD)
    with pytest.raises(bd.SourceIntegrityError):
        bd.verify_digest(bd.sha256_bytes(b"other"))
    assert bd.EXPECTED_SHA256 == GOOD


def test_checksum_cli_exit_codes(tmp_path, monkeypatch):
    f = tmp_path / "src.bin"
    f.write_bytes(PAYLOAD)
    monkeypatch.setattr(bd, "EXPECTED_SHA256", GOOD)
    assert bd.main(["--source", str(f), "--verify-only"]) == 0
    f.write_bytes(b"changed")
    assert bd.main(["--source", str(f), "--verify-only"]) == 1
    monkeypatch.setattr(bd, "CACHE", f)
    assert bd.main(["--verify-only"]) == 1  # cached download is verified too
