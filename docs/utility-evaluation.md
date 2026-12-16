# Owner scenario-based utility evaluation (SPEC §14.2, checkpoint V11)

**Performed by the student owner on 2026-12-15** (observations, with their AI-assisted parts identified, are in `FINAL_STUDENT_CHECKLIST.md` Step 4). Automated technical
evidence is in [`core-verification.md`](core-verification.md); it does not
count as this evaluation. No participants, feedback solicitation, adoption or
clinical-validation claims.

Setup: `source .venv/bin/activate && streamlit run app.py`, then choose
**Built-in demonstration**. Record the commit (`git rev-parse --short HEAD`)
and manifest hash (`sha256sum data/demo_manifest.json`).

| Task | What to do | Status | Date / commit / manifest | Observation, limitation, fix and rerun |
|---|---|---|---|---|
| U-N numerical | Run `python scripts/verify_core.py`; compare a few values in the app (n, prevalence, mean risk, Brier, AUROC, bin counts) with the tables in `core-verification.md` | PASS | 2026-12-15; `phase2-stats` app code at `4bf38ef` (later commits before the run were documentation only); manifest `a71018cd020d…` | **PASS.** Owner-run checker: largest app-vs-independent difference 0.0 (tolerance 1e-12). Bin 0 hand check 47/1431 = 0.03284416 (owner arithmetic; filtering the reference file was ChatGPT-assisted). |
| U-C cohort comparison | Original comparison, 10 bins, Run Evaluation; note reference and comparison summaries. Switch to age-enriched: old results must disappear. Rerun; check reference and bin edges unchanged, bin totals = n; write one evidence-based comparison (a null finding is fine) | PASS | 2026-12-15; `phase2-stats` app code at `4bf38ef` (later commits before the run were documentation only); manifest `a71018cd020d…` | **PASS.** Old results cleared on switching; bin totals 14,304 and 7,152; difference intervals against the reference include zero. Interpretation owner-authored after ChatGPT feedback (verbatim in the checklist). The age-enriched cohort is constructed and overlaps the original. Overlap labels and some table columns were not separately reported by the owner. |
| U-S stress | On the age-enriched cohort run (a, b) = (0, 1), then (−1, 1), then (0, 2). Check identity gives zero change, AUROC unchanged unless a tie warning appears, and note the actual direction of Brier/calibration change | PASS | 2026-12-15; `phase2-stats` app code at `4bf38ef` (later commits before the run were documentation only); manifest `a71018cd020d…` | **PASS.** Brier 0.069777 → 0.072681 at (−1, 1) and 0.075177 at (0, 2); AUROC 0.638024 throughout. Interpretation owner-authored after ChatGPT feedback. Limitation found: stress bin tables showed N/A Wilson intervals; fixed in `9324546`, and the owner rechecked on the public app. |
| U-F functional | Rerun both scenarios, return to identity; change a slider and confirm results clear. In Two-dataset mode use `tests/fixtures/mixed_reference.csv` + `tests/fixtures/unlabeled_features.csv` (declare fully unlabeled, features only) and confirm stress is disabled with a reason | PASS | 2026-12-15; `phase2-stats` app code at `4bf38ef` (later commits before the run were documentation only); manifest `a71018cd020d…` | **PASS.** Both scenarios ran; returning to identity gave zero change; changes cleared results. The unlabeled stress-disabled step reuses the owner's V5 observation. |

Statuses: `PASS`, `FAIL`, `LIMITED`, `NOT RUN`. Full observations and attribution
are in [`FINAL_STUDENT_CHECKLIST.md`](FINAL_STUDENT_CHECKLIST.md) (Step 4). Statuses
are owner-reported in chat and entered by Claude Code. The public app was rechecked
after the merge. On 2026-12-16 the owner confirmed having reviewed this file and the
checklist and that they accurately represent the evaluation and the assistance received.

## Owner sign-off (to be typed by the owner personally)

Name: ______________________

Date: ______________________
