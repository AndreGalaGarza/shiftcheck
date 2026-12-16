# AI usage statement

Course context: BIOSTAT 615 makes AI use required and unrestricted; the only conditions are honest disclosure of the real workflow (including what went wrong), that the owner can explain and check what is shipped, and crediting others' code and data (`planning/ASSIGNMENT_INSTRUCTIONS.md`, "Academic integrity and AI policy"). The owner confirmed the tool list below on 2026-12-15 (chat statement).

## Tools used
- **Claude Code**: primary implementation, testing, debugging and documentation agent. Model versions varied between sessions and were not individually recorded.
- **Codex**: secondary implementation and independent-verification agent (for example the T007 corrections, T015/T022 candidates and T014 hand checks recorded in `docs/agentic-evidence.md`).
- **ChatGPT**: project coordination, execution guidance, acceptance-check assistance, conceptual explanations and feedback. Specifically: guiding the owner through the final acceptance checks (V0–V8, V11 and the public-deployment check); inspecting screenshots and exported files the owner supplied (including the V8 downloads); helping filter `demo_reference.csv` and compare the first reference calibration bin with the exported calibration table; conceptual explanations and feedback on the owner's own U-C and U-S interpretations; and guidance preparing for the video and submission. The interpretations themselves were written by the owner.
- **do-all**: early automated task orchestration, with a ledger (`TASK_STATUS.md`) that stopped being updated on 2026-12-02 and is **not** authoritative.

## What the agents did
Planning documents were prepared before implementation (`planning/`). The agents implemented the Streamlit app, validation, metrics, calibration, subgroup, shift, stress, export and demo-build code, the pytest suite, CI, the independent verification scripts (`scripts/verify_core.py`, `scripts/acceptance_evidence.py`), and the documentation. From 2026-12-15 they added bootstrap/Wilson intervals, calibration-in-the-large/intercept/slope, average precision and precision-recall, log-loss, Wasserstein and Jensen-Shannon shift measures, an HTML report and a simulation study (`scripts/simulation_study.py`, `docs/simulation/`).

## What the owner did and decides
The owner set the project question and scope, approved decisions D1-D41 and the later scope amendments (`planning/INTERVIEW_DECISIONS.md`, `planning/FINAL_COMPLETION_PLAN.md` section 14), approved the eight-predictor deviation (`docs/spec-deviations.md`), and personally ran and observed the acceptance checks recorded in `docs/FINAL_STUDENT_CHECKLIST.md` (V0-V8 and V11: invalid-input, label, calibration, subgroup, shift, stress and download checks in the running app; the UCI download hash and byte-identical regeneration; the inspection of licence, predictor timing and cohort/model code; the numerical check run with a prepared script; and the public-deployment check). The video and the Canvas submission are the owner's. Each checklist row says whether it is an owner observation, an owner-authored interpretation, an AI-assisted inspection or an automated check.

## What was and was not independent
- **Owner-observed:** results seen in the app, scripts the owner ran, and the owner's own arithmetic (for example 47/1431 = 0.03284416).
- **AI-assisted:** the checks did not occur without AI help. ChatGPT guided the sequence, inspected supplied files and screenshots, and helped filter the demo reference file for the first-bin check; Claude Code prepared the test fixtures, the numerical checker script and the expected values. The V8 files were inspected by ChatGPT, not only by the owner. Excel's behaviour on the exported files was not tested.
- **Automated:** 318 pytest tests, `scripts/verify_core.py` (729 checks at tolerance 1e-12, computed without the app's functions), CI on every push, a clean-clone reproduction of the demo data, and for the new methods a root-finder, scikit-learn and SciPy cross-checks.
- The owner's U-C and U-S interpretations were written by the owner after conceptual feedback from ChatGPT; ChatGPT later noted that a higher Brier score and a curve farther from the diagonal indicate, rather than cause, worse performance.

## Failures found along the way
Listed in `docs/agentic-evidence.md`: red CI that passed locally, an unreadable reliability-diagram axis visible only in a real browser, an export privacy gap, a duplicate-chart crash, a test that wrongly required a seeded 95% interval to cover the truth (a ~5% false-alarm flaw in the test, not the code), and a display defect (stress-tab bin tables showed N/A Wilson intervals) that the owner noticed and an agent fixed.

## Limits
Agent summaries are not evidence; passing tests do not establish scientific validity. The demo model is a fixed baseline; predictor availability at discharge for one variable is unverified; simulation results describe only the simulated scenarios; no clinical validation or external feedback exists. Data: UCI Diabetes 130-US Hospitals (CC BY 4.0).

## Video presentation script (2026-12-16)
At the owner's direction, Claude Code drafted the complete word-for-word presentation script, `docs/VIDEO_SCRIPT.md`, from the implementation, the verified results and the recorded development history. It is kept in the repository for transparency. **Owner approval (2026-12-16):** the owner confirmed having personally read, reviewed, understood and approved the complete script, and would narrate it. That approval covered the script only.

## Owner confirmations and recording status (2026-12-16)
The owner confirmed having read this file from beginning to end and that it is accurate, and having reviewed `docs/FINAL_STUDENT_CHECKLIST.md` and `docs/utility-evaluation.md` and that they accurately represent the evaluation performed and the assistance received (these status lines were added after that reading). The owner reports having recorded and edited the video (9 minutes 28 seconds; all script sections except optional Section 8) and uploaded it to Google Drive, with automatic captions still being generated. Not yet verified: captions, a final review of the video, link accessibility and the Canvas submission.

## Final video and submission status (added 2026-12-16, after the reading above)
Reported by the owner: the entire final video was watched and reviewed (9 minutes 28 seconds). Automatic captions were generated, then **compared with the approved script by ChatGPT and corrected with AI assistance**; the original caption track was disabled and the corrected one seen enabled in signed-out Incognito Chrome. The video and both VTT files are saved locally and on Google Drive. These statements replace the "not yet verified" status of captions, video review and link accessibility above. The agent has not seen the video or captions. Still open: University of Michigan-only Viewer sharing, playback by a classmate, and both Canvas submissions. Claude Code did the final repository closeout (README summary of methods and verification, checklist reconciliation).


## Project closeout (added 2026-12-16)
The owner confirmed that both personal sign-offs were completed and that this file, including the section above, is accurate. The owner also confirmed that all software footage in the video is authentic, with nothing AI-generated or AI-altered; that the video is restricted to University of Michigan accounts (Viewer) and a classmate played it; and that both Canvas assignments were submitted on 2026-12-16. ChatGPT checked the sharing-settings screenshot and both Canvas confirmation screenshots. These statements replace the open items in the section above. Claude Code recorded them and did not see the video, captions or screenshots. Grades are pending.
