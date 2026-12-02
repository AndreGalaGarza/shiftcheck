# Agentic development evidence

This is a factual, ongoing record; pending human reviews are not claimed as complete.

- T007: Claude Code implemented cohort mapping. Codex found that equivalent numeric event labels and mixed boolean probabilities were accepted, corrected those cases, added regression tests, and observed 124 passing tests. The resulting code was pushed in `e77fda8`.
- T008: Claude Code implemented core metrics; do-all independently ran 149 tests. Codex separately checked hand Brier 0.225, AUROC 0.75, sklearn agreement, and one-class unavailability. Commit `334e475` was pushed. Owner V2 remains pending.
- T009: the standalone UI was pushed in `15ee3dc`. An independent 162-test run and local server health check passed. The owner later reported personally checking the example values and warning, invalid probabilities, and explicit positive-label mapping, and approved the T009 slice only; this is not full V1 or V2 approval.
- T014: Claude Code implemented reference-consistent edges in `ea7d839`; do-all reported 191 independent tests passed. Codex hand-checked cut equality, endpoints and a constant reference. A later docstring correction is `fe6e6de`. Owner V3 remains pending.
- T011: Claude Code implemented the two-cohort candidate; Codex observed 208 passing tests before the additions below. Its owner inspection remains pending.
- T015 and T022: Codex authored calibration-table and probability-stress candidates under a previous runner restriction. Targeted checks passed, followed by 225 full-suite tests with the T011 candidate present. These exact source files were preserved in recovery checkpoint `0731c52`; do-all technical imports and reviews identify Codex, and owner V3/V6 remain pending.
- UCI source: the locally retained ignored archive hashes to `f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a`; the expected hash and source notes are in `553626e`. Independent owner source, rights and predictor timing review remains pending; the timing of `number_diagnoses` is not established by its source description.

Existing checkpoint submission and instructor feedback are owner-reported; receipt and access remain unverified. No external utility participants were recruited, no owner-only T041/V11 evaluation has been performed, and no scientific gate is approved by this note.
