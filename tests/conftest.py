"""Shared pytest configuration for the routine (CI) test suite.

Routine tests are deterministic, use small synthetic fixtures only, and must
not touch the network. The UCI source is never downloaded by these tests.
"""

import socket
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
APP_PATH = REPO_ROOT / "app.py"
FIXTURE_DIR = Path(__file__).resolve().parent / "fixtures"


@pytest.fixture(scope="session")
def repo_root() -> Path:
    return REPO_ROOT


@pytest.fixture(scope="session")
def fixture_dir() -> Path:
    """Directory of small synthetic CSV fixtures (see tests/fixtures/README.md)."""
    return FIXTURE_DIR


@pytest.fixture(scope="session")
def app_path() -> Path:
    return APP_PATH


@pytest.fixture(autouse=True)
def _block_network(monkeypatch):
    """Fail loudly if any test attempts a socket connection."""

    def _refuse(*args, **kwargs):
        raise RuntimeError("Network access is not allowed in routine tests.")

    monkeypatch.setattr(socket.socket, "connect", _refuse)
    monkeypatch.setattr(socket, "create_connection", _refuse)
