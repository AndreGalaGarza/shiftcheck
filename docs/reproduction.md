# Demo reproduction and source integrity (T026 — PARTIAL, owner action required)

Status: **technical source retrieval complete; owner V7 review pending.** On
2026-12-01 the official UCI download link was retrieved to ignored
`data/raw/uci-diabetes-296.zip`; SHA-256 was
`f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a`.
The archive integrity check passed and its members are `diabetic_data.csv` and
`IDS_mapping.csv`. The digest is pinned in `scripts/build_demo.py`; the owner must
independently verify source, checksum, rights and timing at V7.

## Source (SPEC §3.1)
- UCI Diabetes 130-US Hospitals for Years 1999–2008:
  <https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008>,
  DOI <https://doi.org/10.24432/C5230J>.
- The official page identifies these files and CC BY 4.0; attribution and the
  implications for derived outputs still require owner review.

## Owner checklist (V7)
1. Open the official page; independently confirm archive filename, member files (`diabetic_data.csv`,
   `IDS_mapping.csv`), CC BY 4.0 license, attribution text and
   redistribution terms for derived aggregate/prediction CSVs.
2. Independently verify the download and run `sha256sum <archive>`; compare the
   result with the committed `EXPECTED_SHA256` and record the actual review.
3. Verify with `python scripts/build_demo.py --source <archive>` (exit 0 = match).
4. Review `docs/data_dictionary.md` timing evidence for the nine predictors.
5. Do not commit the raw archive or any source identifiers.

A changed upstream file must stop the build; the digest is never updated automatically.
Full regeneration (T027–T031) is not implemented yet.
