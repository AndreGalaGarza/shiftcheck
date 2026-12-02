# UCI source data dictionary and discharge-timing review (T026 — DRAFT, unverified)

Status: **owner timing review pending.** The official UCI page and the linked
[Strack et al. (2014) Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3996476/)
were consulted. They describe encounter-based lab, procedure and medication counts
and prior-year visit counts; the diagnosis count is described as diagnoses entered
into the system, without explicitly establishing availability at discharge. The
timing assessments below remain provisional and need owner V7 review.
The downloaded archive contains all nine predictor columns, ten age bands from
`[0-10)` through `[90-100)`, and `readmitted` codes `<30`, `>30`, `NO`.
Missing-symbol handling remains to be verified.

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
