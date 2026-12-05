# UCI provenance, license and predictor-timing evidence (for owner review, V7)

Prepared by the coding agent on 2026-12-03. **Not an owner attestation.**

## Source identity
| Item | Evidence |
|---|---|
| Dataset | Diabetes 130-US Hospitals for Years 1999-2008, UCI id 296 |
| Page | <https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008> |
| DOI | <https://doi.org/10.24432/C5230J> |
| Download | `https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip` |
| Members | `diabetic_data.csv`, `IDS_mapping.csv` |
| SHA-256 | `f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a` (retrieved 2026-12-01; a fresh download on 2026-12-03 matched) |
| Rows / patients | 101,766 encounters / 71,518 patients (page states 101766 instances) |

The checksum is the project's own record of the downloaded bytes; UCI was not
found to publish one. Your independent download is the independent check.

## License and attribution
Official page wording: "This dataset is licensed under a Creative Commons
Attribution 4.0 International (CC BY 4.0) license." and "This allows for the
sharing and adaptation of the datasets for any purpose, provided that the
appropriate credit is given." The page lists no other dataset-specific term; it
notes the data include age, gender and race.

Recommended citation: Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014).
*Diabetes 130-US Hospitals for Years 1999-2008* [Dataset]. UCI Machine Learning
Repository. https://doi.org/10.24432/C5230J.

Credit, license link and a statement of changes are in `data_dictionary.md`, the
manifest and `LICENSE`. Committed derived files contain synthetic row IDs only.

## Predictor timing at discharge
Descriptions are quoted from UCI's variable metadata
(<https://archive.ics.uci.edu/api/dataset?id=296>, read 2026-12-03). The timing
column is the agent's assessment; UCI does not state a prediction-time guarantee.

| Variable | Official description | Agent assessment | Your decision |
|---|---|---|---|
| `age` | "Grouped in 10-year intervals: [0, 10), [10, 20),..., [90, 100)" | Known at admission | |
| `time_in_hospital` | "Integer number of days between admission and discharge" | Known at discharge by definition | |
| `num_lab_procedures` | "Number of lab tests performed during the encounter" | Complete at discharge, assuming prompt recording | |
| `num_procedures` | "Number of procedures (other than lab tests) performed during the encounter" | Same assumption | |
| `num_medications` | "Number of distinct generic names administered during the encounter" | Same assumption | |
| `number_outpatient` | "Number of outpatient visits of the patient in the year preceding the encounter" | Prior history | |
| `number_emergency` | "Number of emergency visits of the patient in the year preceding the encounter" | Prior history | |
| `number_inpatient` | "Number of inpatient visits of the patient in the year preceding the encounter" | Prior history | |
| `number_diagnoses` (omitted) | "Number of diagnoses entered to the system" | **Timing not stated** | |
| `readmitted` (outcome) | "<30 if the patient was readmitted in less than 30 days, >30 if ... more than 30 days, and No for no record of readmission" | Target only; never a predictor | |

The introductory paper (Strack et al. 2014, Table 1;
<https://pmc.ncbi.nlm.nih.gov/articles/PMC3996476/>) is the fuller dictionary.
The 2026-12-03 automated fetch met a browser check and **did not read it**; open
it yourself.

## `number_diagnoses` investigation

Verified facts:
- SPEC §3.3 / D7 list nine predictors including this one, and §3.3 also requires
  verifying that each is available at discharge.
- The official description says only "entered to the system": no time.
- Source distribution (descriptive, outcome not used): range 1–16, never
  missing; 49,474 of 101,766 encounters (48.6%) equal exactly 9, and only 115
  (0.11%) exceed 9. It is never smaller than the number of recorded
  `diag_1`–`diag_3` fields.
- On 2026-12-02 the owner approved omitting it.

Inference (not established by the source): the pile-up at 9 looks like a
record-system or billing field limit. Hospital diagnosis coding is often
completed after discharge, so the final count may not exist at discharge.

Assessment: **do not restore on current evidence.** Availability cannot be
verified, which §3.3 requires; restoring it risks using later information.
Omitting it still departs from the approved nine-predictor list (D7), and the
owner's approval does not establish the instructor's. The instructor's
reply (reported 2026-12-05) resolved the predictor question; the model retains
the eight predictors (`spec-deviations.md`, `INSTRUCTOR_EMAIL.md`). Discharge
availability of `number_diagnoses` remains unverified. No with-versus-without model comparison was run:
choosing predictors by held-out performance would be post hoc selection.

**If restoration is directed** (decide before your utility evaluation, because
all demo numbers change): add `"number_diagnoses"` to `NUMERIC_PREDICTORS` in
`scripts/demo_cohort.py` and to `FEATURES` in `shiftcheck/demo.py`; rebuild with
`python scripts/build_demo.py`; update tests that count seven numeric features;
rerun pytest, `verify_core.py --write docs/core-verification.md` and
`acceptance_evidence.py --write docs/acceptance-evidence.md`; revise the data
dictionary, deviation record, README numbers and screenshots.
