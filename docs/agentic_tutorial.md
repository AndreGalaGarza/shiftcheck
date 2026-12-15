# Building a statistics app with a coding agent: lessons from SHIFTCheck

A short, practical account of how SHIFTCheck was built with repository-aware coding agents (Claude Code; Codex for some checks) and what held up under scrutiny. Every episode below happened; commit hashes and files are in this repository. The aim is a workflow another student could follow, not a claim that the agent is infallible.

## 1. Turn the statistics into a contract before writing code
`planning/SPEC.md` fixes definitions (Brier without clipping; calibration bins from reference quantiles only; undefined statistics reported as `N/A — reason`), numbered decisions D1–D41, and acceptance gates. `planning/PLAN.md` splits the work into 41 tasks, each with *independent* validation and a human-review flag. Two habits paid off repeatedly:
- **Write the expected numbers by hand first.** Brier for y = [0,1,1,0], p = [.1,.8,.4,.7] is 0.225; AUROC for y = [0,0,1,1], p = [.1,.4,.35,.8] is 0.75. These small oracles live in tests the agent cannot "fix" by changing the implementation.
- **Say what must never happen**: no silent row deletion, no zeros for undefined values, no row-level exports. Negative requirements become tests.

## 2. Give the agent one bounded task and demand evidence
The prompt pattern: *task, files it may touch, the SPEC sections, the oracle values, the tests to run, and what to report*. Reports must contain exact commands and outputs; "all tests pass" without a log is not evidence. The project ledger (`TASK_STATUS.md`) captured this at first, then went stale after 2026-12-02 when the work moved faster than the ledger. Lesson: a status file is only as true as its last update; the plan now says to trust the repository and tests instead.

## 3. Let a second, independent check find what the first missed
- **Cross-agent review.** Codex re-checked Claude Code's T007 cohort-mapping and found that equivalent numeric event labels and mixed boolean probabilities were wrongly accepted; it fixed them and added regression tests (`docs/agentic-evidence.md`).
- **A verifier that does not import the app.** `scripts/verify_core.py` recomputes counts, bin edges, Brier, AUROC and stress results with NumPy/scikit-learn only (729 checks, largest difference 5.6e-17). If the app and the verifier share code, they can share a bug.
- **Library cross-checks for every new statistic** (2026-12-15): rank-based bootstrap AUROC against `roc_auc_score`; Wilson against SciPy's `binomtest(...).proportion_ci`; calibration slope against `LogisticRegression(C=inf)`; calibration-in-the-large against a root-finder (`brentq`) on the score equation; hand cases for average precision and log-loss.

## 4. Failures that tests or humans caught (real, with fixes)
1. **Green locally, red in CI.** 17 GitHub Actions runs failed after commit `6cafb65` while local tests passed. A download helper bound a cache path as a default argument, so the test override was ignored; a cached UCI zip on the developer machine hid it, while in CI the test tried the network and a no-network guard stopped it. Fixed in `88a2b84`. *Lesson:* look at CI, do not assume local equals CI, and make "no network in tests" an enforced rule rather than a convention.
2. **A chart that was technically correct and unreadable.** Headless tests passed, but a real-browser screenshot showed the reliability diagram's x-axis stretched to about −1.5…2.4 (`scaleanchor` without `constrain`). Fixed in `a090d5b`. *Lesson:* automated tests of a figure's data do not test its appearance; look at it.
3. **A privacy gap in "aggregate" exports.** Review found that an unmapped identifier-like column could put one row per record into subgroup exports. The first fix failed its own new test because counts were summed across cohorts; corrected in `ea09dba`. *Lesson:* ask the agent to attack its own privacy claim, and keep the failing test.
4. **A crash found by writing the missing test.** Adding tests for required details exposed a duplicate-chart error when two cohorts produced identical figures; the agent had piped pytest into `tail`, which hid the failing exit status and the broken commit `8eb5758` was pushed. Fixed with explicit chart keys in `ed593d8`. *Lesson:* never pipe away the exit code.
5. **A test that was wrong, not the code (2026-12-15).** A new test asserted that a seeded 95% confidence interval for the calibration intercept contained 0. It failed (the interval's lower bound was +0.011). The code was correct: a 95% interval misses about 1 time in 20 by design, so the assertion had a built-in false-alarm rate. The fix was to assert a 4-standard-error band (false alarms about 6e-5) and to record why. *Lesson:* a failing test needs diagnosis in both directions; but do not "fix" it merely to turn it green, and write down the argument.

## 5. Design decisions that the human must own
Agents are good at implementing a defined method and weak at deciding what the method may claim. Decisions kept with the owner: which predictors are admissible at discharge (one was dropped because its timing could not be verified, `docs/spec-deviations.md`); whether confidence intervals may be applied to nested cohorts (they may not: the age-enriched cohort is a subset of the original comparison, so no contrast between them is formed); whether a deferred method may be built (the owner amended the scope in writing); and what counts as evidence (the utility evaluation and V-checks are performed by the owner, never by an agent).

## 6. Use simulation to test the methods themselves
A passing unit test says a formula is implemented as intended, not that the method behaves well. `scripts/simulation_study.py` generates data where the truth is known (a perfectly calibrated model), applies controlled changes, and records coverage and bias. The design was written first (`docs/simulation/README.md`), then run. Findings that a test would not have produced: exact monotone transformations changed neither AUROC nor average precision (difference exactly 0), but rounding the transformed probabilities did (up to 0.059); slope and intercept followed the theory 1/b and −a/b within Monte-Carlo error; and the AUROC percentile bootstrap **undercovered with few events** (0.85–0.87 at 4–14 events), which is why the app now warns about it. Report unfavourable results; the tutorial's most useful sentence is "the interval was not reliable here".

## 7. Safe delegation, resources and recovery
- **Preserve before editing.** Commit and push before and after each change; verify the remote matches; keep non-Git files (the raw dataset) checksummed. Do not repeat full-directory archives: copy only what is new and verify.
- **Branch the risky work.** New statistics lived on a branch and were merged only after the owner's acceptance checks.
- **Cheap models, narrow tasks, escalate only for hard statistics.** The expensive part of this project was verification, not typing.
- **The deadline is a requirement.** The plan fixes a code freeze, a protected final window and a fallback commit (tag `submission-safe-baseline`); optional features that are not verified by the freeze are reverted rather than half-shipped.

## 8. A reusable checklist
1. Write definitions, oracles and prohibitions before code.
2. One bounded task per prompt; require commands and outputs.
3. Verify with something that does not import the code under test.
4. Look at the product (charts, errors, exports), not just at assertions.
5. When a test fails, ask whether the test or the code is wrong; justify the answer.
6. Test the *method* with simulation when you can know the truth.
7. Keep scientific claims, scope changes and acceptance with the human; write the limits down.
