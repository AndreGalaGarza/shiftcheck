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

## 2026-12-03 — Claude Code completion session

Claude Code (repository-aware, running commands) built T027 tests, T028–T033,
T041 technical checks, T017–T021, T024–T025, T034–T035 and these documents,
committing and pushing after each step (see `git log`, from `6cafb65` on). The
owner was asked once, about evaluation sequencing (`spec-deviations.md`).

Verification and failures worth showing:

- **Red CI that passed locally.** From `6cafb65`, 17 GitHub Actions runs failed
  while local tests passed. `download_source` bound its cache path as a default
  argument, so a test override was ignored; locally a cached UCI zip hid it, in
  CI the test tried the network and the no-network guard stopped it. The agent
  did not check CI until later in the session. Fixed in `88a2b84`; CI green.
- **Unreadable reliability diagram.** Headless tests passed, but a real-browser
  screenshot showed the x-axis stretched to about −1.5…2.4 (`scaleanchor`
  without `constrain`). Fixed in `a090d5b`.
- **Export privacy gap.** Review found an unmapped identifier-like column could
  put one row per record into "aggregate" exports; the first fix still failed
  its own new test (counts summed across cohorts) before being corrected
  (`ea09dba`).
- **Independent numbers.** `scripts/verify_core.py` recomputes counts, bins,
  Brier, AUROC and stress results without the app's functions: 729 checks, 0
  failures.
- **Clean clone** at `88a2b84`: new virtual environment, 288 tests passed, fresh
  UCI download regenerated all four demo artifacts byte-identically.

Owner review of all of this remains pending.

## 2026-12-03 — submission preparation (Claude Code)

- A review of SPEC §4.2/§6.1 and T021 found three missing required details
  (comparison-mode previews, positive-event note, categorical missing rates).
- The test written for them exposed a **crash**: two cohorts with identical ROC
  figures raised a duplicate-element error. The agent had piped pytest into
  `tail`, so the failing commit `8eb5758` was pushed anyway; fixed with explicit
  chart keys in `ed593d8` (289 passed).
- Added `scripts/acceptance_evidence.py` (V0–V11 automated evidence). No owner
  inspection, evaluation, recording or submission was performed.

## 2026-12-15 — completion-plan session (Claude Code)

- Planning and read-only audit first (`planning/FINAL_COMPLETION_PLAN.md`); owner authorized implementation and scope amendments SC-01/02/08 in writing.
- Phase 1 re-verification run fresh: 289 tests passed, `verify_core.py` PASS (729 checks, 0 failures); the signed-out request to the deployed URL succeeded after the cookie handshake; local `streamlit run` health endpoint returned 200. Storage check: a single physical NVMe disk hosts WSL, backups and the Windows copy, so only GitHub is physically independent.
- Phase 2/3 on branch `phase2-stats`: bootstrap/Wilson intervals, calibration-in-the-large/intercept/slope, average precision and PR curve, log-loss, simulation study (`docs/simulation/`). Verified against independent oracles (`docs/extended-verification.md`); 314 tests pass.
- Failure caught: a new test asserted that one seeded 95% interval contained 0 and failed; the code was right and the test had a ~5% designed false-alarm rate, corrected to a 4-SE band (see `docs/agentic_tutorial.md` §4.5).
- Finding from the simulation: the AUROC percentile bootstrap undercovered with few events; the app now warns below 50 events.
- Not done by agents (owner-only): V0–V11, the §14 utility evaluation, the video and the Canvas submission.

## 2026-12-15 status update (historical entries above are unchanged)

Statements above that human reviews are "pending" describe the state when they were written. Since then the owner reported completing V0-V8 and V11 (`docs/FINAL_STUDENT_CHECKLIST.md`, with owner observations, ChatGPT-assisted inspections and automated checks distinguished), `phase2-stats` was merged into `main` (`c56ee67`, CI green, 318 tests), and the owner reported checking the public app. One display defect surfaced in the owner's checks (stress-tab bin tables showed N/A Wilson intervals while the chart caption mentioned them); it was fixed in `9324546` with a test. Not yet done: the video and the Canvas submission (owner).
