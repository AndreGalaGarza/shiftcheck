"""Session-local result fingerprint and invalidation helpers (PLAN T013).

Claude Code proposed the design; Codex applied it. Never pass uploaded rows or
raw bytes here: callers pass file-content digests and analysis settings only.
"""
from __future__ import annotations

import hashlib
import json
from collections.abc import MutableMapping


def fingerprint(mode: str, **settings) -> str:
    """Hash a canonical versioned description of the current analysis."""
    payload = json.dumps({"version": 1, "mode": mode, "settings": settings},
                         sort_keys=True, default=repr, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def current_result(state: MutableMapping, key: str, expected: str, *, valid: bool):
    """Return only a matching session result; remove stale or invalid results."""
    result = state.get(key)
    if result is not None and (not valid or result.get("fingerprint") != expected):
        state.pop(key, None)
        return None
    return result
