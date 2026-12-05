# Explicit specification deviation

## UCI demo predictor availability — owner-approved, 2026-12-02

The frozen specification lists nine predictors for the fixed logistic demo model. The [original dataset paper, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3996476/) describes `number_diagnoses` as the number of diagnoses entered into the system but does not establish that the final count was available by the selected discharge-time prediction point. No claim of confirmed discharge-time availability is made.

The owner explicitly approved omitting `number_diagnoses` and retaining the other eight specified predictors: age, time in hospital, counts of laboratory procedures, other procedures and medications, and the prior-year outpatient, emergency and inpatient visit counts. Retain the fixed logistic model, target, patient selection and partition protocol, and all other requirements. This is a deviation from the frozen specification, which remains unchanged. Instructor confirmation is recorded in the section below.

The local official UCI archive SHA-256 is `f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a`. The UCI page identifies CC BY 4.0; required credit and license handling must accompany derived artifacts. The source data and model outputs have not been declared validated by this decision.

Provenance: owner selected “Approve the eight-predictor deviation” in this conversation on 2026-12-02. This is not a human utility evaluation or an attestation of feature availability.

## Instructor reply on the predictor question — reported 2026-12-05

Owner-reported reply to the question about excluding `number_diagnoses` and retaining eight predictors. In summary, the instructor said original-proposal requirements need not all be met, and that projects are assessed on novelty or practical utility and the complexity of the final outcome. The verbatim text is not published in this public repository.

Status: the predictor question is **resolved**; the eight-predictor demo model is retained. The frozen SPEC (D7 nine-predictor list) is unchanged, and this deviation remains documented here for owner review. The reply addresses original-proposal requirements; it does not establish that `number_diagnoses` was available at discharge, which remains unverified (V7 owner review still pending).

## Core-evaluation sequencing — owner-authorized, 2026-12-03

SPEC §14.1 and PLAN T041 place the owner's personal utility evaluation before
T017–T021 and T024–T025. Asked directly during implementation, the owner chose
"Build now, evaluate later": supporting features were built after the automated
core check (`core-verification.md`) and before the owner's evaluation, which
remains **required** on the final version (`utility-evaluation.md`, currently
NOT RUN). Accepted risk: a core defect found then may require rework. The
frozen SPEC is unchanged. No instructor approval is asserted.

## Implementation notes (no change to the statistical method)

- scikit-learn 1.9.1 deprecates `penalty="l2"`; the same L2 model (C = 1) is
  specified as `l1_ratio=0.0` with the `lbfgs` solver. It converged (35
  iterations, limit 1000).
- With seven numeric predictors plus age (eight predictors, per the deviation
  above), PLAN text mentioning "eight numeric predictors" does not apply.
- The suggested `demo.py` loads files only; offline training lives in `scripts/`.
