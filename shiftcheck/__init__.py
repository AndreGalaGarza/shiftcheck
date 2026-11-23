"""SHIFTCheck: offline reliability evaluation of existing binary-classifier probabilities.

Layout (SPEC §7): pure, Streamlit-free modules for parsing/validation,
calculations and exports; ``app.py`` at the repository root handles UI only.
"""

from shiftcheck.results import MetricResult, Status

__all__ = ["MetricResult", "Status"]
__version__ = "0.1.0.dev0"
