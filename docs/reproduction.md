# Demo reproduction and source integrity (T026 — PARTIAL, owner action required)

Status: **source digest and rights NOT yet verified.** No UCI artifact was retrieved
in the T026 environment (no network access authorized), so no checksum was computed.
`EXPECTED_SHA256` in `scripts/build_demo.py` is intentionally `None`; the gate fails
closed until the owner commits a digest they computed themselves.

## Source (SPEC §3.1)
- UCI Diabetes 130-US Hospitals for Years 1999–2008:
  <https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008>,
  DOI <https://doi.org/10.24432/C5230J>.
- Archive URL/filename and member names in `SOURCE_METADATA` are **unverified recall**;
  confirm them on the official page.

## Owner checklist (V7)
1. Open the official page; confirm archive filename, member files (`diabetic_data.csv`,
   `IDS_mapping.csv`), license (reported as CC BY 4.0 — confirm), attribution text and
   redistribution terms for derived aggregate/prediction CSVs.
2. Download manually; run `sha256sum <archive>`; record the digest independently
   (e.g. in your own notes) and commit it as `EXPECTED_SHA256`.
3. Verify with `python scripts/build_demo.py --source <archive>` (exit 0 = match).
4. Review `docs/data_dictionary.md` timing evidence for the nine predictors.
5. Do not commit the raw archive or any source identifiers.

A changed upstream file must stop the build; the digest is never updated automatically.
Full regeneration (T027–T031) is not implemented yet.
