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
| U-N numerical | Run `python scripts/verify_core.py`; compare a few values in the app (n, prevalence, mean risk, Brier, AUROC, bin counts) with the tables in `core-verification.md` | NOT RUN | | |
| U-C cohort comparison | Original comparison, 10 bins, Run Evaluation; note reference and comparison summaries. Switch to age-enriched: old results must disappear. Rerun; check reference and bin edges unchanged, bin totals = n; write one evidence-based comparison (a null finding is fine) | NOT RUN | | |
| U-S stress | On the age-enriched cohort run (a, b) = (0, 1), then (−1, 1), then (0, 2). Check identity gives zero change, AUROC unchanged unless a tie warning appears, and note the actual direction of Brier/calibration change | NOT RUN | | |
| U-F functional | Rerun both scenarios, return to identity; change a slider and confirm results clear. In Two-dataset mode use `tests/fixtures/mixed_reference.csv` + `tests/fixtures/unlabeled_features.csv` (declare fully unlabeled, features only) and confirm stress is disabled with a reason | NOT RUN | | |

Statuses: `PASS`, `FAIL`, `LIMITED`, `NOT RUN`. Detailed steps and blank
observation fields are in [`FINAL_STUDENT_CHECKLIST.md`](FINAL_STUDENT_CHECKLIST.md)
(Step 4); summarize the outcomes here.

Outcomes (owner-reported 2026-12-15; details and attribution in the checklist; statistics from the pre-merge candidate, public app rechecked afterwards):

| Task | Status |
|---|---|
| U-N numerical | PASS: largest app-vs-independent difference 0.0 (tolerance 1e-12); first-bin hand check 47/1431 = 0.03284416 (owner arithmetic; filtering ChatGPT-assisted) |
| U-C cohort comparison | PASS: owner-authored interpretation recorded verbatim in the checklist |
| U-S stress | PASS: Brier 0.069777 -> 0.072681 at (-1,1) and 0.075177 at (0,2), AUROC 0.638024 throughout |
| U-F functional | PASS |

Owner sign-off (name, date): _owner to enter personally_
