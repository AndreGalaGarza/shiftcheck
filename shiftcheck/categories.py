"""One canonical way to turn a column into category labels (no row removal)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .validation import _blank_mask


def _text(value) -> str:
    # Numeric-coded categories: 1 and 1.0 are the same code across files.
    if isinstance(value, (float, np.floating)) and float(value).is_integer():
        return str(int(value))
    return str(value)


def looks_like_identifier(counts) -> bool:
    """More than 20 levels, most occurring once: effectively one value per record."""
    counts = list(counts)
    return len(counts) > 20 and sum(c == 1 for c in counts) > len(counts) / 2


def category_labels(columns: list[pd.Series], missing_name: str) -> list[np.ndarray]:
    """Label arrays for each column; missing/blank values become ``missing_name``.

    A literal value spelled like ``missing_name`` is kept distinct by suffixing
    it with ``" (literal text)"``.
    """
    out = []
    for column in columns:
        missing = _blank_mask(column)
        labels = np.empty(len(column), dtype=object)
        for i, (value, gone) in enumerate(zip(column.astype(object).to_numpy(), missing)):
            if gone:
                labels[i] = missing_name
            else:
                text = _text(value)
                labels[i] = f"{text} (literal text)" if text == missing_name else text
        out.append(labels)
    return out
