# UCI source data dictionary and discharge-timing review (T026 — DRAFT, unverified)

Status: **the official dictionary was not inspected** (no network access in this
environment). The "Timing assessment" column is a *proposed* reading from column
names (SPEC §3.3), pending owner review against the official documentation. Exact
original codes, missing symbols and age-interval strings below must be confirmed
against the real file (T027 will test them); nothing here is evidence-backed yet.

## Outcome (SPEC §3.1)
`readmitted`: expected codes `<30` (→ `y_true=1`), `>30` and `NO` (→ 0). Any other value
must be rejected. Prediction time: hospital discharge.

## Predictors (SPEC §3.3)
| Column | Proposed timing assessment (UNVERIFIED) |
|---|---|
| `age` | Registration/demographic; known at discharge. Source format believed to be 10-year intervals such as `[0-10)`…`[90-100)`; missing marker believed `?` — confirm. |
| `time_in_hospital` | Length of stay; known at discharge (not before). Acceptable under discharge-time prediction. |
| `num_lab_procedures` | Count during encounter; known at discharge. |
| `num_procedures` | Count during encounter; known at discharge. |
| `num_medications` | Count during encounter; known at discharge. |
| `number_outpatient` | Prior-year visits before encounter; confirm definition. |
| `number_emergency` | Prior-year visits before encounter; confirm definition. |
| `number_inpatient` | Prior-year visits before encounter; confirm definition. |
| `number_diagnoses` | Diagnoses entered at encounter; confirm it is final at discharge. |

Subgroup-only (not predictors): `race`, `gender` (missing marker believed `?`;
`gender` may include an `Unknown/Invalid` level — confirm).
Never predictors: `encounter_id`, `patient_nbr`, `readmitted`, race, gender.

## Open items for owner
- Confirm each row above against the official dictionary; any timing violation must be
  reported as a proposed deviation, not silently kept.
- Confirm license and redistribution scope before any demo CSV is committed.
