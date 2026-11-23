"""Typed, JSON-serializable result contracts shared by all analysis modules.

Every scalar statistic is returned as a :class:`MetricResult` with an explicit
:class:`Status`:

* ``valid`` — ``value`` is a finite number.
* ``unavailable`` — the statistic is undefined for these inputs (for example,
  AUROC when only one outcome class is present). ``value`` is ``None`` and
  ``reason`` explains why.
* ``error`` — computation could not be completed because of invalid input or
  an unexpected failure. ``value`` is ``None`` and ``reason`` explains why.

Undefined statistics are never represented as a numeric zero (or 0.5, or NaN);
they serialize as JSON ``null`` with a status and reason (SPEC §5.6, §7).
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from enum import Enum
from numbers import Real
from typing import Any

__all__ = ["Status", "MetricResult"]


class Status(str, Enum):
    VALID = "valid"
    UNAVAILABLE = "unavailable"
    ERROR = "error"


@dataclass(frozen=True)
class MetricResult:
    """One scalar statistic with status, reason, sample size and metadata."""

    name: str
    status: Status
    value: float | None = None
    reason: str | None = None
    n: int | None = None
    warnings: tuple[str, ...] = field(default_factory=tuple)
    cohort: str | None = None
    scenario: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("name must be a non-empty string")
        status = Status(self.status)  # accepts Status or its string value
        object.__setattr__(self, "status", status)

        if status is Status.VALID:
            v = self.value
            if isinstance(v, bool) or not isinstance(v, Real):
                raise ValueError("valid result requires a real numeric value")
            v = float(v)
            if not math.isfinite(v):
                raise ValueError("valid result value must be finite")
            object.__setattr__(self, "value", v)
        else:
            if self.value is not None:
                raise ValueError(f"{status.value} result must have value=None")
            if not isinstance(self.reason, str) or not self.reason.strip():
                raise ValueError(f"{status.value} result requires a non-empty reason")

        if self.n is not None:
            if isinstance(self.n, bool) or not isinstance(self.n, int) or self.n < 0:
                raise ValueError("n must be a non-negative int or None")

        warnings = tuple(self.warnings)
        if not all(isinstance(w, str) for w in warnings):
            raise ValueError("warnings must be strings")
        object.__setattr__(self, "warnings", warnings)

    # --- constructors -----------------------------------------------------
    @classmethod
    def valid(cls, name: str, value: float, **kwargs: Any) -> MetricResult:
        return cls(name=name, status=Status.VALID, value=value, **kwargs)

    @classmethod
    def unavailable(cls, name: str, reason: str, **kwargs: Any) -> MetricResult:
        return cls(name=name, status=Status.UNAVAILABLE, reason=reason, **kwargs)

    @classmethod
    def error(cls, name: str, reason: str, **kwargs: Any) -> MetricResult:
        return cls(name=name, status=Status.ERROR, reason=reason, **kwargs)

    # --- serialization ----------------------------------------------------
    @property
    def is_valid(self) -> bool:
        return self.status is Status.VALID

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "status": self.status.value,
            "value": self.value,
            "reason": self.reason,
            "n": self.n,
            "warnings": list(self.warnings),
            "cohort": self.cohort,
            "scenario": self.scenario,
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), allow_nan=False)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MetricResult:
        return cls(
            name=data["name"],
            status=Status(data["status"]),
            value=data.get("value"),
            reason=data.get("reason"),
            n=data.get("n"),
            warnings=tuple(data.get("warnings", ())),
            cohort=data.get("cohort"),
            scenario=data.get("scenario"),
        )

    @classmethod
    def from_json(cls, text: str) -> MetricResult:
        return cls.from_dict(json.loads(text))

    def display_text(self, digits: int = 3) -> str:
        """User-facing text; unavailable/error results render as ``N/A — reason``."""
        if self.is_valid:
            return f"{self.value:.{digits}f}"
        return f"N/A — {self.reason}"
