"""Data parsing and validation (CSV reading, limits, column/label mapping).

Not implemented yet: CSV parsing and strict validation are PLAN T006/T007.
"""

# Approved upload limits (SPEC §4.4, D40). Enforcement is implemented in T006.
MAX_UPLOAD_BYTES = 25 * 1024 * 1024
MAX_ROWS = 100_000
