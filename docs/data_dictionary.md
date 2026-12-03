# Data dictionary and source credit

## Source and license
Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). *Diabetes 130-US
Hospitals for Years 1999-2008* [Dataset]. UCI Machine Learning Repository.
<https://doi.org/10.24432/C5230J>. Licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode) (license
statement re-read on the official UCI page on 2026-12-03). **Changes made:** one
encounter per patient selected; columns reduced; outcome recoded; patients
partitioned; model predictions added; synthetic row IDs; an age-weighted subset
constructed. The MIT license in `LICENSE` does not cover `data/`.

## Bundled files (`data/`)
| Column | Meaning |
|---|---|
| `row_id` | Synthetic deterministic ID (`ref-`, `cmp-`); not a source identifier, not formal anonymization |
| `y_true` | 1 if source `readmitted == "<30"`, 0 for `">30"` or `"NO"` |
| `y_prob` | Predicted probability from the frozen development-only logistic model |
| `age` | 10-year interval such as `[60-70)`; missing would be `Unknown` |
| `race`, `gender` | Subgroup evaluation only, **not predictors**; blank = source `?`; `gender` may be `Unknown/Invalid` |
| `time_in_hospital` | Length of stay, days |
| `num_lab_procedures`, `num_procedures`, `num_medications` | Counts during the encounter |
| `number_outpatient`, `number_emergency`, `number_inpatient` | Visits in the year before the encounter |

`demo_manifest.json` records source checksum, rules, seed, package versions,
model settings, cohort sizes, prevalence, age composition and file hashes.

## Predictor timing
Prediction time is hospital discharge. The eight predictors are read from the
UCI variable descriptions and Strack et al. (2014), Table 1, as encounter
counts or prior-year history available by discharge. This is a documented
assumption; **independent owner review (V7) is still pending.**
`number_diagnoses` is excluded (see `spec-deviations.md`).
