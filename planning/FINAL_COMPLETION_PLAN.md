# SHIFTCheck — Final Completion and Academic Excellence Plan

**Created:** 2026-12-15 (America/Detroit). **Status of this document:** governing roadmap; supplements, never replaces, `PLAN.md`, `SPEC.md` (SHA-256 `d8b9c135…0b0e53`, unchanged), `INTERVIEW_DECISIONS.md`, `ASSIGNMENT_INSTRUCTIONS.md`. Original T001–T041, D1–D41, G0–G6, V0–V11, COURSE-01–05 are preserved. New work uses prefixed IDs `P1-xx … P6-xx`; `SC-xx` are scope conflicts.
**Authorization:** the owner approved this strategy on 2026-12-15 but has **not yet authorized implementation**. Nothing below is started. Implementation begins only on an explicit owner message; that message should also name which `SC-xx` items it authorizes (§14).
**Deadline:** Thursday 2026-12-17, 3:30 PM America/Detroit (ASSIGNMENT_INSTRUCTIONS.md; SPEC §13.2). Late submissions are not accepted.

Evidence labels: **[REC]** recorded in repo documents, not re-verified; **[VER]** verified in the 2026-12-15 planning session; **[NEW]** to be produced.

---

## 1. Executive summary

SHIFTCheck already implements all 14 required SPEC §2 items and all of PLAN T001–T040 in code, with 289 recorded passing tests, 729 recorded independent numerical checks (0 failures), green CI, and a documented public deployment [REC]. What is missing for a *submission* is not code but **owner verification and delivery**: V0–V11 acceptance, the owner's U-N/U-C/U-S/U-F evaluation (all NOT RUN), the video, and the Canvas submission. What is missing for *distinction* is statistical depth: the app is purely descriptive (no uncertainty, no calibration regression, no PR/log-loss), has no experimental validation beyond one artificial shift, and no AI-usage/tutorial documentation.

Strategy: Phase 1 secures a submission-safe baseline and unblocks the owner gates (mandatory). Phases 2–3 add uncertainty-aware calibration and a small reproducible simulation study (the main academic contribution). Phase 4 adds product value conditionally. Phase 5 documents agentic development (including the optional tutorial the instructor highlighted). Phase 6 freezes, verifies, records and submits. **Time is the binding constraint (~2 days):** the plan is ordered so every phase boundary is a shippable state, and optional work is cut from the bottom of §9 upward.

## 2. Current implementation baseline

Source: 2026-12-15 read-only audit plus repository files. Repo `main` = `origin/main` = `95bb064` [VER]; code unchanged since `1eba38e` (later commits docs only) [VER via git diff --stat].

| Area | Baseline |
|---|---|
| Tasks T001–T041 | 2 COMPLETE (T003, T005); 33 IMPLEMENTED BUT UNVERIFIED (owner review pending); 3 PARTIALLY COMPLETE (T036, T037, T041); 2 NOT STARTED (T039, T040); T004 HUMAN-ONLY (unverified receipt) |
| MVP §2 | 1 COMPLETE (item 12), 12 IMPLEMENTED BUT UNVERIFIED, 1 PARTIAL (item 13: video missing) |
| Modules | `shiftcheck/{validation,metrics,calibration,subgroup,shift,shift_compat,simulation,stress,interpretation,exports,analysis,results,session,categories,demo,plots}.py`, `app.py`, `ui_tabs.py`, `scripts/{build_demo,demo_cohort,demo_model,verify_core,acceptance_evidence}.py` |
| Model/data | Fixed 8-predictor logistic (nine-predictor D7 deviation, owner-approved 2026-12-02, instructor reply recorded PC-07); cohorts ref n=14,304, original n=14,304, age-shift n=7,152 (nested subset of original) [REC] |
| Stack | Python 3.11; numpy 2.4.6, pandas 3.1.1, scipy 1.17.1, scikit-learn 1.9.1, plotly 7.1.0, streamlit 1.67.0, pytest 9.2.0 (no statsmodels/matplotlib/kaleido) |
| Deployment | <https://shiftcheck.streamlit.app/> documented, checked 2026-12-03 by the agent [REC]; not re-verified; version correspondence unknown |
| Stale/unreliable | `TASK_STATUS.md` ledger (last snapshot 2026-12-02, HEAD `fe6e6de`) — **not authoritative** |
| Utility evaluation | `docs/utility-evaluation.md`: all four tasks NOT RUN; owner sign-off blank |
| Owner checklist | `docs/FINAL_STUDENT_CHECKLIST.md`: all owner fields blank |

Preservation facts verified in this session [VER]: worktree clean, 0 ahead/behind, `git ls-remote` HEAD = local HEAD; 6 snapshots in `~/backups/shiftcheck/` all pass `sha256sum -c` and the newest git bundle verifies; the UCI zip hash (`f82ac129…112a`) matches inside the newest tarball; a new independent copy exists at `/mnt/c/Users/asgala/shiftcheck-nongit-backup/` (zip + SHA256SUMS, verified). WSL ext4 780 GB free, but **Windows C: has 13 GB free (98% full); the WSL VHDX is ~205 GB and can grow only into that 13 GB.**

## 3. Remaining required course deliverables (mandatory, M)

1. Owner acceptance V0–V11 incl. V7 UCI source/rights/timing review (PLAN §7).
2. Owner-performed U-N/U-C/U-S/U-F on the final bundled demo (SPEC §14.2; T041).
3. Clean-clone reproduction on the final commit (T037; COURSE-03).
4. Verified public deployment matching the final commit, or documented fallback (T038; COURSE-04).
5. 5–10 min captioned video showing the live app, the agentic workflow, ≥1 verification/failure lesson, limitations (T039; COURSE-05).
6. Final Canvas submission of repository, video, deployment URLs and retained receipt (T040).
7. Verify (not resubmit) the Nov 23 checkpoint receipt/access (T004/V0; owner-only).
8. README, LICENSE, credits, methods; no secrets/PHI/raw UCI IDs in repo (COURSE-03).

Grading context (ASSIGNMENT_INSTRUCTIONS.md): working artifact 40, repo quality/reproducibility/deployment 20, video 20; "outstanding" signals: tutorial, tests/CI, deployed app, a method not in existing software, strong documentation. Instructor reply (PC-07): original-proposal requirements need not all be met; assessment emphasizes novelty/practical utility and complexity. **This does not waive course requirements or owner V-checks.**

## 4. Six-phase execution plan

Priority codes: **M** mandatory course/SPEC; **A** approved high-value enhancement; **C** conditional enhancement; **L** lower priority. Effort: agent hours (Ag) / owner hours (Ow). Status of every task below: **NOT STARTED** unless stated.

### Phase 1 — Submission-safe baseline (all M; Ag 3–4 h, Ow ~2.5 h)

**Objective:** prove the existing MVP is valid, reproducible, recoverable and submittable if all later work stops; clear owner gates so enhancements may proceed legitimately.
**Refs:** T001, T003, T026, T031, T032, T037, T038, T041, V0–V11, SPEC §§3, 8, 14.

| ID | Task | Pri | Notes / acceptance |
|---|---|---|---|
| P1-01 | Session preflight: git status incl. ignored, ahead/behind, `ls-remote`; `sha256sum -c` on newest snapshot only (unchanged older ones already verified 2026-12-15); `df` for WSL and `/mnt/c`; confirm independent non-Git copy; recovery commit+push of any eligible work | M | Stop editing if protection inadequate (§10) |
| P1-02 | Verify SPEC hash; reconcile audit vs repo (files, module list, test count) | M | Report deviations; never edit SPEC |
| P1-03 | Run `python -m pytest -q`; record counts | M | Distinguish from the recorded 289 |
| P1-04 | Run `scripts/verify_core.py` (no `--write` unless owner wants refreshed doc); confirm 0 failures at 1e-12 | M | |
| P1-05 | Launch app headless/real browser if available; walk demo → original → age-shift → stress (−1,1),(0,2); inspect for defects | M | Screenshots only as evidence; fix only required-functionality defects with regression tests |
| P1-06 | Verify deployment: signed-out HTTP access; demo runs; compare deployed behavior/commit with HEAD (Streamlit Cloud tracks `main`; confirm last reboot/commit via app "Manage app" is owner-only) | M | Record exactly what was and was not verifiable |
| P1-07 | UCI provenance re-review: source hash, CC BY 4.0, target mapping (`<30`=1), one encounter/patient, 60/20/20 stratified patient-disjoint, DEV-only fit, no ID/race/gender predictors; read `docs/uci-provenance-review.md` | M | Agent prepares the checklist; **V7 sign-off is owner-only** |
| P1-08 | Eight- vs nine-predictor: re-read `docs/spec-deviations.md`; confirm docs state timing of `number_diagnoses` is unverified; investigate other predictors' discharge availability (time_in_hospital, lab/procedure/medication counts, prior-year visits) from Strack et al. Table 1; flag any genuine leakage concern to the owner. **Do not change the model** (would invalidate every demo number and the frozen manifest) unless owner authorizes (SC-07) | M | |
| P1-09 | Prepare owner walkthrough packet: concise ordered V0–V8 + V11 steps from `FINAL_STUDENT_CHECKLIST.md` with expected values; batch all human requests in one message | M | |
| P1-10 | **Owner:** execute V0–V8 (checklist Steps 0–3), V7 review (Step 2), V11 U-N/U-C/U-S/U-F on the baseline (Step 4); write genuine observations/statuses | M, HUMAN-ONLY | Agents never fill owner fields |
| P1-11 | Fix any material defects found (focused regression tests; rerun affected checks) | M | |
| P1-12 | Update the stale ledger or mark it historical in the new execution record (§16); do not rely on it | M | Minimal; no new admin docs |
| P1-13 | Tag/record the submission-safe baseline commit (commit SHA noted in this plan's §16 log); confirm push + CI green | M | Fallback = this commit |
| P1-14 | Reconcile docs claims (README/limitations/evidence) with verified state; fix inaccuracies | M | |

**Proceed to Phase 2 when:** P1-01–P1-09, P1-11, P1-13 done and P1-10 V11 recorded (owner may run in parallel with Phase 2 coding, but **no Phase 2 feature merges to `main` before P1-10's V11 baseline is recorded**; develop on a branch or defer merge — see SC-02).
**Fallback:** if Phase 1 finds a critical numerical/privacy defect, Phases 2–5 stop; fix, retest, go to Phase 6.

### Phase 2 — Statistical sophistication (Ag 7–10 h, Ow ~0.5 h review)

**Objective:** uncertainty-aware reliability assessment: CIs, calibration regression, PR/log-loss. All require SC-01/SC-02 authorization (§14).
**Design decisions (recorded here; not yet owner-approved):**
- **Implementation:** no new dependencies. Own NumPy IRLS/Newton logistic fit, verified against `sklearn.linear_model.LogisticRegression(penalty=None)` and hand cases (statsmodels may be used for *one-off offline cross-checks only if already installed*; do not install).
- **Bootstrap:** percentile CIs, level 95% default, seed 42 (`numpy.random.default_rng`), B default 1000 (UI 200–2000), vectorized resampling, rank-based AUROC (verified vs `roc_auc_score` at 1e-12), compute budget cap (n×B limit; clear message when exceeded). Resamples lacking both classes are discarded and **counted**; if >5% fail → CI N/A with reason. Computed only on Run, session-scoped, never cached.
- **Calibration-bin event rates:** Wilson score intervals (analytic, deterministic).
- **Cluster-aware bootstrap:** only when the user maps a cluster/patient ID column and repeated IDs exist (resample clusters). Demo has one encounter/patient → ordinary bootstrap; no clustering in demo.
- **Dependence:** reference vs original comparison are patient-disjoint → independent-sample contrast CIs allowed. **Age-shift ⊂ original is nested → never apply independent-sample inference**; per-cohort CIs only; a contrast of age-shift vs original is reported as descriptive with explicit "nested/overlapping, no inferential contrast" text unless a documented parent-resample method is implemented (P2-12, conditional). For uploads: if ID overlap > 0 between cohorts, withhold contrast CIs and warn; if no IDs mapped, state the independence assumption next to every contrast CI.
- **Calibration regression** (labeled cohorts): (i) **calibration-in-the-large**: logistic regression of y on offset `logit(p)` with intercept only (ideal 0); (ii) **calibration intercept and slope**: y ~ a + b·logit(p) (ideal a=0, b=1); report as distinct quantities with Wald and/or profile/bootstrap CI (choose Wald + bootstrap cross-check in tests). Probabilities exactly 0/1 make logit infinite: **documented handling** — exclude from the regression with count shown **or** clip at ε=1e-12 for this regression only; default exclude-and-report, flag N/A if >X% excluded (X set at implementation, documented). This differs from Brier/AUROC "no clipping" (SPEC §5.1) and must be documented. N/A with reason for: one-class outcome, constant predictions (slope unidentified), complete/quasi-complete separation, non-convergence, n below stated minimum.
- **AP / PR / log-loss:** `average_precision_score`, `precision_recall_curve` with prevalence baseline line; AP N/A if no events; log-loss computed without clipping, **N/A with reason when an infinite term occurs** (p=0 with y=1 or p=1 with y=0); document that AP/precision depend on prevalence and are not comparable across cohorts with different prevalence without that baseline.
- Integrate into `analysis.py` result objects → `ui_tabs.py` tables/plots → `exports.py` (formula-safe, aggregate-only). Single calculation path; unlabeled/subgroup/stress/state invalidation must keep working (stress tab recomputes the new metrics on transformed probabilities; **slope/intercept under stress must be shown as artificial**).

| ID | Task | Pri | Refs |
|---|---|---|---|
| P2-01 | Fast deterministic AUROC + bootstrap engine (`shiftcheck/uncertainty.py`), degenerate-resample accounting, budget cap | A | D12; SC-01 |
| P2-02 | Wilson intervals for calibration-bin event rates + CIs on prevalence/mean risk | A | SPEC §5.2 |
| P2-03 | Bootstrap CIs for AUROC, Brier (per cohort) | A | |
| P2-04 | Independent-cohort contrast CIs (reference vs comparison) with overlap/ID guard; nested-cohort suppression logic | A | §2.1 |
| P2-05 | Calibration-in-the-large (offset model) with SE/CI | A | D17; SC-01 |
| P2-06 | Calibration intercept + slope (joint) with SE/CI; failure/N/A taxonomy | A | D17 |
| P2-07 | Average precision + PR curve + prevalence baseline | A | SC-01 |
| P2-08 | Log-loss with infinite-term N/A handling | A | |
| P2-09 | UI integration: new Performance/Calibration sections, N/A formatting, interpretive text (deterministic rules only; no thresholds/grades) | A | D33 |
| P2-10 | Stress-testing integration (new metrics original vs transformed; ties note) | A | §5.5 |
| P2-11 | Export integration + formula-safety/privacy tests; subgroup CIs only if cheap (else defer to P4-05) | A | D19 |
| P2-12 | Parent-resample CI for nested age-shift vs original (demo-only, uses manifest membership) | C | only if time permits |
| P2-13 | Math documentation in `docs/methodology.md` (definitions, ideal values, assumptions, limitations) | A | |
| P2-14 | Verification: hand cases, sklearn cross-checks, edge-case matrix (§7), seed reproducibility, runtime benchmark at n=100k; run full suite + `verify_core.py`; extend `acceptance_evidence.py` | A | |

**Proceed when:** P2-01–P2-10, P2-13, P2-14 pass; full suite + CI green; no regression in existing evidence; commit+push.
**Defer rule:** if at Dec 16 09:00 P2-05/06 are not verified, keep P2-01–P2-04, P2-07, P2-08 and defer calibration regression (documented as future work).

### Phase 3 — Experimental and scientific validation (Ag 4–6 h, Ow ~0.5 h)

**Objective:** evidence about SHIFTCheck's *methods*, not just the interface. Offline script `scripts/simulation_study.py` (not part of the app), outputs aggregate CSV + tables under `docs/simulation/`; compute budget small and fixed.

**Research questions:** RQ1 Are ranking metrics invariant under strictly increasing probability transformations (up to ties/precision)? RQ2 How do Brier, log-loss, calibration-in-the-large/slope respond to controlled intercept/slope distortion? RQ3 Do bootstrap/Wilson CIs achieve near-nominal coverage across n and prevalence? RQ4 How do KS/TVD respond to covariate shift, missingness shift, and sample size? RQ5 How often do estimators fail (degenerate resamples, separation, non-convergence) in rare-event/small-n settings?

**Design (simplest meaningful):** data-generating mechanism: latent logit `η = β₀ + β₁x₁ + β₂x₂ + β₃·g`, covariates Gaussian/binary; "model probabilities" `p = expit(η)` (so the truth is perfectly calibrated: known population targets: slope=1, CITL=0, true AUROC/Brier by large-sample numerical integration with n=10⁶ and fixed seed). Seed 42 with `SeedSequence.spawn`. Scenarios: no-shift baseline; covariate shift (mean shift in x₁); prevalence shift (change β₀ in outcome generation, model unchanged); intercept distortion (a ∈ {−1,−0.5,0,0.5,1}); slope distortion (b ∈ {0.5,0.75,1,1.5,2}); combined (a,b); missingness shift (MCAR/MAR rates 0–40%); subgroup-specific distortion; reduced n ∈ {250, 1000, 5000}; severity grid. Distinguish **true population shift** (covariate/prevalence/missingness: data-generating change) from **prediction transformations** (a,b: model-output change) in every table/caption. Replications: R=200 for coverage (Monte-Carlo SE ≈ 1.5 pp at 95%), R=1000 for point-estimator bias where cheap; bootstrap B=200 inside coverage reps. Prevalences {2%, 7%, 20%}. Report bias, empirical SD, mean CI width, coverage, failure/N-A rates, runtime. Figures: tables always; PNG figures only if a figure backend is authorized (SC-06), otherwise Plotly HTML figures.

| ID | Task | Pri |
|---|---|---|
| P3-01 | Fix RQs, DGP, scenarios, seeds, budget in a short `docs/simulation/README.md` before running (pre-registration of design; no post hoc changes to criteria) | A |
| P3-02 | Population-truth computation (n=10⁶) and unit tests of the DGP | A |
| P3-03 | Invariance experiment (RQ1) incl. forced-tie case | A |
| P3-04 | Distortion-response experiment (RQ2) | A |
| P3-05 | CI-coverage experiment (RQ3), failure accounting (RQ5) | A |
| P3-06 | Shift-measure response: KS/TVD vs covariate/missingness shift and n (RQ4) | A |
| P3-07 | Runtime/memory benchmark at n=1k/10k/100k for app-critical paths | A |
| P3-08 | Aggregate results CSV + figures/tables + honest interpretation (incl. null/negative findings); no coverage claim beyond what was run | A |
| P3-09 | Extra robustness tests: rare outcomes, tiny subgroups, constant predictions, extreme probs, ties, missingness, malformed/overlapping cohorts, leakage safeguards (add to pytest; seeded randomized tests, **no hypothesis dependency**) | A |
| P3-10 | End-to-end app test of new features via Streamlit AppTest | A |

**Proceed when:** P3-01–P3-08 results retained; P3-09/10 pass. **Defer rule:** if Phase 2 slips, run only RQ1, RQ3 (n=1000, prevalence 7%) and RQ2 at reduced grid; document reduced design truthfully.

### Phase 4 — Practical utility and product quality (conditional; Ag 6–10 h, Ow ~0.5 h)

All Phase 4 items are **C or L** and are cut first. Only items whose value-to-risk is high are scheduled.

| ID | Task | Pri | Notes |
|---|---|---|---|
| P4-01 | Wasserstein-1 distance for numeric features (SciPy `wasserstein_distance`; in feature units) | C | Descriptive; no thresholds |
| P4-02 | Jensen–Shannon divergence (categorical on union incl. Missing; base-2, bounded [0,1]) | C | Define smoothing = none; zero-prob handled by convention 0·log0=0 |
| P4-03 | PSI (numeric: reference-quantile bins reusing calibration edge logic; categorical: union incl. Missing; ε-smoothing documented) | C | **No** conventional "PSI>0.25" labels (conflicts D16/D33) |
| P4-04 | Additional distribution visuals (ECDF overlays already exist; add difference plot) | L | |
| P4-05 | Subgroup CIs (Wilson for rate; bootstrap for AUROC if n permits) and clearer sparse warnings | C | One variable at a time retained |
| P4-06 | Intersectional (two-variable) subgroup table | L | Needs SC-04; sparse-cell handling; cap on cells |
| P4-07 | UI/UX consistency pass (formatting, tooltips, terminology, labeled/unlabeled and actual/simulated distinction); responsive check | C | Targeted edits only, no rewrite |
| P4-08 | Performance responsiveness fixes only where P3-07 shows >5 s on 100k rows | C | |
| P4-09 | HTML analytical report from existing analysis objects (self-contained, aggregate-only, Plotly HTML figures, config + provenance + limitations) using stdlib/Jinja2 already pinned transitively | C | SC-05 |
| P4-10 | PDF report | L | Needs new dependency or kaleido/pdf engine (SC-05); **default: document "print HTML to PDF"; do not add dependencies** |
| P4-11 | Deployment refresh: confirm `requirements.txt` unchanged or deployable, bundled demo and one upload workflow, resource use; owner reboots/checks Cloud app | C→M for correspondence | Version correspondence itself is M (P6-09) |
| P4-12 | Demonstrated-utility vignette: one documented analytic story using real evidence (e.g., "AUROC unchanged, slope/CITL change under (−1,1)") | A | feeds video |

### Phase 5 — Course-specific distinction (Ag 2–3 h, Ow ~0.5 h review)

| ID | Task | Pri | Notes |
|---|---|---|---|
| P5-01 | Methodology/technical documentation update: math definitions, experimental design + *actual* results, assumptions, limitations, references, screenshots, example workflows | A | Uses real P3 outputs only |
| P5-02 | Consider concise methods report (≤4 pages md) | L | only if buffer |
| P5-03 | Strengthen `docs/agentic-evidence.md` with real events only (CI-red episode, axis bug, export gap, duplicate-chart crash, plus genuine new ones) | A | No manufactured failures |
| P5-04 | Create `AI_USAGE.md`: tools actually used (Claude Code; Codex per existing record — **owner confirms**), contributions, owner role, verification, limits | A | Owner reviews attribution |
| P5-05 | Agentic coding tutorial (`docs/agentic_tutorial.md`, 1,500–2,500 words): spec→tasks, prompts that worked/failed, independent numerical checking, detecting agent errors (real examples), human responsibility, safe delegation/backups | A | Optional per course; highest-visibility distinction |
| P5-06 | README polish: contributions list, results summary, links, deployment status, limitations | M | |
| P5-07 | Truthfulness audit: grep forbidden claims (clinical validity, adoption, drift as real) | M | |
| P5-08 | Attribution/license audit (UCI CC BY 4.0, third-party licenses) | M | |

### Phase 6 — Finalize and submit (mandatory; Ag 2–3 h, Ow ~4–5 h)

| ID | Task | Pri | Maps to |
|---|---|---|---|
| P6-01 | **Code freeze** (optional-development cutoff §8); tag candidate commit | M | |
| P6-02 | Final full pytest + `verify_core.py` + new-method verification; CI green on the candidate SHA | M | T034 |
| P6-03 | Clean-clone in fresh venv from the pushed SHA; run documented commands; regenerate UCI artifacts from `data/raw` zip and compare bytes | M | T037 |
| P6-04 | Regenerate acceptance evidence for final commit | M | |
| P6-05 | **Owner:** complete remaining V0–V11 on the final version | M, HUMAN-ONLY | |
| P6-06 | **Owner:** repeat U-N/U-C/U-S/U-F on final version if any change since Phase 1 V11 affected them; record genuine statuses and sign | M, HUMAN-ONLY | T041/T034 |
| P6-07 | Finalize README/methodology/limitations/provenance/reproduction/attribution; docs match verified state | M | T035 |
| P6-08 | **Owner:** verify Nov 23 checkpoint receipt/access (no resubmission) | M, HUMAN-ONLY | T004 |
| P6-09 | Verify deployed app = candidate SHA (signed-out access, demo, one upload) | M | T038 |
| P6-10 | Verify repo public access (signed out), CI, LICENSE | M | |
| P6-11 | Video outline updated with *verified* numbers and actual results | M | T039 |
| P6-12 | Concise owner recording instructions + shot list | M | |
| P6-13 | **Owner:** record, caption, upload video (public/unlisted YouTube or U-M MP4); 30 s audio test | M, HUMAN-ONLY | |
| P6-14 | **Owner:** watch final cut; check statements vs app; open link in private window | M, HUMAN-ONLY | |
| P6-15 | Verify all three URLs, permissions, video length 5–10 min | M | |
| P6-16 | **Owner:** Canvas submission (repo, video, deployment URLs) before cutoff | M, HUMAN-ONLY | T040 |
| P6-17 | **Owner:** retain Canvas receipt; record time | M, HUMAN-ONLY | |
| P6-18 | Confirm final Git sync, submitted SHA = tested SHA, backups of final state | M | |
| P6-19 | Final report: deliverables, completed/deferred enhancements, limitations, status | M | |
| P6-20 | Post-submission: no changes unless a blocking defect is found before the deadline | M | |

## 5. Task inventory counts

| Phase | Tasks | M | A | C | L | Human-only |
|---|---|---|---|---|---|---|
| 1 | 14 | 14 | 0 | 0 | 0 | 1 (P1-10) |
| 2 | 14 | 0 | 13 | 1 | 0 | 0 |
| 3 | 10 | 0 | 10 | 0 | 0 | 0 |
| 4 | 12 | 0 | 1 | 8 | 3 | 0 (owner Cloud check inside P4-11) |
| 5 | 8 | 3 | 4 | 0 | 1 | 0 (owner reviews attribution) |
| 6 | 20 | 20 | 0 | 0 | 0 | 7 (P6-05, -06, -08, -13, -14, -16, -17) |
| **Total new** | **78** | 37 | 28 | 9 | 4 | 8 (plus owner-side Cloud/attribution checks) |

(Counts verified by grep of §4 tables. P4-11 is C; its version-correspondence element is mandated by P6-09. Original T001–T041 keep their §2 statuses.)

## 6. Dependencies and acceptance criteria (summary)

- P1 gates everything. P1-10's V11 baseline gates **merging** P2+ to `main` (SC-02).
- P2-01 → P2-03/04; P2-05 → P2-06; P2-01..08 → P2-09/10/11 → P2-14. P2 → P3-03..06 (simulations call the same functions). P3-07 independent of P2 after P1.
- P4 items depend on P2 analysis objects (P4-05, P4-09) or are standalone (P4-01–03).
- P5-01/05 depend on actual P2/P3 outputs; P5-03/04 can start immediately.
- P6-01 requires P1 complete and optional work either merged-and-verified or reverted.
- **Every task is Done only with:** code + tests executed (not asserted), independent numerical check where statistical, full suite green, commit + push, evidence line in §16. Human-only tasks are Done only with owner-supplied evidence.

## 7. Statistical validation requirements

For every new method: (1) mathematical definition in `docs/methodology.md`; (2) hand-computed case(s) in tests with expected values *not produced by the code under test*; (3) cross-check against an established library at ≤1e-9 (1e-12 where exact): `roc_auc_score`, `average_precision_score`, `precision_recall_curve`, `log_loss` (note sklearn clips; compare only on finite cases), `LogisticRegression(penalty=None)` for coefficients, `scipy.stats.wilson`-equivalent via `scipy.stats.binomtest(...).proportion_ci(method='wilson')`, `scipy.stats.wasserstein_distance`, `scipy.spatial.distance.jensenshannon`; (4) invariants: permutation invariance, seed reproducibility, CI contains point estimate (percentile case), monotone width in B/n where applicable, identity transform leaves values unchanged; (5) edge matrix: one class, constant predictions, p∈{0,1}, ties, n=1–5, tiny subgroups, all-missing, separation, non-convergence, nested/overlapping cohorts, ID overlap; (6) app-level AppTest for N/A display and stale-state invalidation; (7) no clipping of Brier/AUROC; (8) results never numeric zero for undefined values; (9) runtime budget check at 100,000 rows.
Existing tests/evidence must not be weakened; failing tests are investigated, not edited to pass.

## 8. Deadline-aware schedule

Assumes planning ends 2026-12-15 (time of day unknown). Agent effort ≈ 25–35 h of work cannot all fit; hence tiers. Owner effort total ≈ 7–8 h (Phase 1 ≈ 2.5 h, final repeat checks ≈ 1 h, video ≈ 2.5 h, verification/submission ≈ 1 h).

| Window (ET) | Critical path | Parallel / independent |
|---|---|---|
| Dec 15 (remaining) | P1-01…P1-09, P1-13; hand owner the P1-09 packet | P5-03/04 drafts; P2-01 on a feature branch only if SC-02 authorized |
| Dec 15 night – Dec 16 09:00 | Owner does P1-10 (V0–V8, V7, V11 baseline); agent develops P2-01…P2-08 on branch; P1-11 fixes | P3-01, P3-02 design/truth |
| **Decision checkpoint D1 (Dec 16 09:00)** | If P1-10 not done or critical defects: stop P2+, go to Phase 6 on baseline. Else merge verified P2 core. | |
| Dec 16 09:00–12:00 | P2-09…P2-14; P3-03…P3-06 (small designs), P3-07 | P5-01/05 using real outputs |
| **Optional-development CUTOFF (Dec 16 12:00)** | Anything unverified is reverted/deferred. Phase 4 only items finished by then. | |
| Dec 16 12:00–18:00 | P6-01…P6-07, P6-09…P6-12; owner repeat checks P6-05/06 | P5-06…P5-08 |
| Dec 16 18:00–22:00 | Owner records video (P6-13/14); P6-15 | |
| **Target submission: Dec 16 by 22:00** | P6-16/17/18 | |
| **PROTECTED WINDOW Dec 17 00:00–15:30** | Buffer only: link failures, re-upload, verification. **No feature work.** Hard stop 15:30. | |

**Submission-safe fallback:** the P1-13 baseline SHA (plus any verified increments merged before cutoff). If at any checkpoint the video or Canvas steps are at risk, abandon all remaining optional work immediately.
**Cut order (cut first → last):** P4-06, P4-10, P4-04, P5-02, P4-03, P4-02, P4-01, P4-09, P4-05, P4-08, P4-07, P2-12, P3 reduced designs, P2-05/06 (last cut among A items; deferral documented), P5-05 tutorial shortened. Never cut Phase 1, Phase 6, or P2-01–04/07/08 without owner decision.

## 9. Priority and deferral rules

1. Required functionality, validity, preservation, submission. 2. Calibration regression + uncertainty. 3. Simulation/validation. 4. AP/PR/log-loss. 5. Demonstrated utility. 6. Deployment/presentation. 7. Tutorial + attribution. 8. Complementary shift metrics, subgroup extensions, reports. 9. Everything else. Excluded unless the owner reverses: additional prediction models, hyperparameter tuning, packaging/PyPI, unrelated infrastructure. KS p-values/automated alerts and threshold-based reliability labels stay excluded (SC-03).
Any optional work not verified by the cutoff is reverted from `main` (kept on a branch), never half-shipped.

## 10. Preservation and backup requirements (applies to every session)

- **Start of session:** `git status --short --ignored`, ahead/behind, `git ls-remote origin HEAD`; recovery-commit and push eligible work; `df -h / /mnt/c`; confirm backup state. **Stop editing** if protection cannot be established.
- **Before each edit:** previous content recoverable (clean/pushed tree, or recovery commit). **After each edit batch:** commit (incl. unfinished work, clearly labeled), push, verify `ls-remote` equals local HEAD.
- **Non-Git content:** currently only `data/raw/uci-diabetes-296.zip` (re-downloadable, hash `f82ac129…112a`; present in 6 verified local tarballs; **independent copy at `/mnt/c/Users/asgala/shiftcheck-nongit-backup/`**, verified 2026-12-15). `.venv` and caches are reproducible from `requirements.txt` and are not backed up. New non-Git artifacts (simulation raw outputs, screenshots, video files) are: tracked in Git if small aggregates; otherwise copied **incrementally** (only new files, checksummed) to the independent location; verify free space first.
- **Prohibited:** repeated full-worktree archives; copying unchanged data/envs/caches; recursive archiving of backups; deleting existing backups (6 snapshots, ~1.3 GB total, retained) without explicit owner authorization; force-push; committing secrets/restricted data/raw UCI.
- **Storage:** Windows C: has ~13 GB free (98% full), VHDX ~205 GB; avoid large artifacts (video files stay out of the repo; keep outputs small); check `df /mnt/c` before any operation >100 MB. Windows free space is a standing **risk R1**; no action taken or needed now.
- **Independence finding (2026-12-15):** `Get-PhysicalDisk` shows a **single physical disk** (512 GB NVMe). `~/backups`, the WSL VHDX and `/mnt/c` all live on it, so the `/mnt/c` copy protects against WSL-filesystem loss, **not** disk failure. Physically independent protection is **GitHub (all tracked files, verified)** and, for the only non-Git file, the canonical public UCI download (hash-pinned). No other physical device or authorized cloud target exists; no secrets/restricted data may be pushed to Git. Everything else outside Git (`.venv`, caches) is reproducible.
- Never delete the 6 snapshots; if space becomes critical, ask the owner.

## 11. Academic integrity requirements

AI use is required and unrestricted by the course, but: disclose real workflow including failures; the owner must understand and be able to explain the artifact and its verification; credit data/code licenses (ASSIGNMENT_INSTRUCTIONS.md). Agents never perform owner attestations, V-sign-offs, the owner's utility evaluation, video recording, or Canvas submission. No fabricated results/coverage/tests/approvals/receipts. No external participants, feedback solicitation, or adoption/clinical-validity claims (PC-04). Artificial perturbations are never described as observed deployment drift. Tutorial and AI_USAGE.md describe only things that actually happened; the owner confirms which agents were used.

## 12. Human-only action inventory

| ID | Action | Est. owner time |
|---|---|---|
| H1 | V0: confirm Nov 23 checkpoint receipt/Doc access (do not resubmit) | 5 min |
| H2 | V7: UCI source/rights/timing review + own SHA check (checklist Step 2) | 30 min |
| H3 | V1–V6, V8 manual app checks (Step 3) | 45–60 min |
| H4 | V11: U-N/U-C/U-S/U-F on baseline (Step 4), sign `utility-evaluation.md` | 30–40 min |
| H5 | Repeat affected V/U checks on the final version | 45–60 min |
| H6 | Read methodology/README/AI_USAGE with fresh eyes; confirm attribution | 30 min |
| H7 | Streamlit Cloud: confirm/reboot deployed app tracks final SHA (if Cloud-side access needed) | 10 min |
| H8 | Record, caption, upload video; watch final cut; private-window link test | 2–2.5 h |
| H9 | Canvas submission + receipt capture | 20–30 min |
Batch H1–H4 in one request at start; H5–H7 in one at freeze; H8–H9 in one at the end.

## 13. Known risks and mitigations

| ID | Risk | Mitigation |
|---|---|---|
| R1 | Windows C: 98% full | Keep artifacts small; check `df`; no new bulk copies |
| R2 | Time: ~2 days | Tiers, cutoff, protected window, fallback SHA |
| R3 | Enhancements break verified core | Branch work; full suite + `verify_core.py` before merge; revert-on-fail |
| R4 | Owner checks late | Batch early; owner works in parallel; V11 gates merges |
| R5 | Bootstrap runtime in Streamlit Cloud (limited CPU) | B default 1000 with budget cap; benchmark P3-07; fall back to Wilson-only |
| R6 | Calibration regression instability (separation, p∈{0,1}) | Documented N/A taxonomy; tests |
| R7 | Misuse of CIs on nested/overlapping cohorts | Suppression logic P2-04; docs |
| R8 | Streamlit Cloud dependency drift from `requirements.txt` | No new deps; verify P6-09 |
| R9 | Demo numbers change if model altered | Do not alter model/manifest (SC-07) |
| R10 | Video length/permissions failure | Rehearse; early upload; buffer window |
| R11 | Stale ledger misleads agents | Use §16 log; ignore `TASK_STATUS.md` |
| R12 | Claim inflation in docs/video | P5-07 truthfulness audit |
| R13 | `number_diagnoses` timing remains unverified | Documented limitation; instructor reply recorded |
| R14 | Context/usage limits | Concise progress log; commit often; handoff-ready §16 |

## 14. Scope conflicts and authorization requirements

The owner's 2026-12-15 approval covers this strategy; the following items conflict with approved documents (SPEC §2 "deferred until all required acceptance gates pass", D12/D16/D17/D31/D33/D39, and project `CLAUDE.md` invariants listing "no calibration regression, bootstrap CIs, drift p-values/thresholds/alerts"). **The SPEC file itself must not be edited** (hash-locked); amendments are recorded in `docs/spec-deviations.md` and the owner's implementation-authorization message. `CLAUDE.md` is owner-controlled; it should be updated by the owner if the owner wants agents to treat the items below as permitted.

| ID | Conflict | Needed authorization (proposed resolution) |
|---|---|---|
| SC-01 | Bootstrap CIs, calibration intercept/slope/CITL, AP/PR, log-loss, JS/PSI/Wasserstein are *deferred* until "all required acceptance gates pass" (SPEC §2; D12, D17) and listed as forbidden in `CLAUDE.md` | Owner states in the implementation message that these are authorized as approved enhancements. **Gate sequencing issue:** G6/§14 acceptance is not yet met → SC-02 |
| SC-02 | PLAN/SPEC require T041 owner sign-off and all gates before extras | Proposed: develop enhancements on a branch; **merge to `main` only after P1-10 baseline V11 is recorded**; document in `spec-deviations.md` |
| SC-03 | KS p-values/alerts and threshold-based reliability labels: D16/§5.4/D33/§5.6 forbid; SPEC §2 lists as deferred (internal contradiction) | **Stay excluded** (default). Reversal requires an explicit owner decision plus documented scientific justification |
| SC-04 | Multi-variable subgroups vs D31 (one variable at a time) | Authorize only if P4-06 is reached; else deferred |
| SC-05 | HTML/PDF reports; PDF needs a new dependency; D39 pins the approved stack | HTML with already-pinned libs only; PDF = "print to PDF" unless owner authorizes a dependency |
| SC-06 | Publication-quality PNG figures need matplotlib/kaleido (not in stack) | Default: Plotly HTML figures + tables; a dev-only `requirements-dev.txt` requires owner authorization |
| SC-07 | Changing the model (e.g., adding `number_diagnoses` or removing suspect predictors) would change all demo numbers | Not planned; any change needs explicit owner authorization and repeat of Phases 1 evidence |
| SC-08 | `CLAUDE.md` says "no new … bootstrap CIs" and "Preserve all required MVP features" | Owner to confirm that this plan supersedes those lines for approved items (or edit CLAUDE.md) |
| SC-09 | PLAN T041 requires the **owner** personally perform U-tasks; enhancements add new analyses | Owner repeats affected U/V checks on final version (P6-06) |
| SC-10 | Instructor policy: PC-07 says original-proposal requirements need not all be met; this plan **adds** scope | Not a conflict with course rules; no instructor action needed. Do not request feedback from others (PC-04) |

None of these blocks Phase 1. SC-01/02 must be resolved before Phase 2 merges.

## 15. Definition of final project completion

All of: (a) `main` at tested SHA, pushed, CI green, working tree clean; (b) full pytest, `verify_core.py` and new-method verifications pass on that SHA; (c) clean-clone reproduction and UCI artifact regeneration verified; (d) V0–V11 owner-completed with genuine evidence and the §14 U-tasks recorded PASS/FAIL/LIMITED with limitations; (e) deployed app verified equal to the tested SHA (or documented fallback); (f) README/LICENSE/credits/methodology/limitations/provenance accurate, `AI_USAGE.md` present; (g) video 5–10 min, captioned, publicly/unlisted accessible, matching verified numbers; (h) Canvas submitted with all required URLs before 2026-12-17 15:30 ET and receipt retained; (i) final recoverability confirmed. Enhancements count only if verified and documented; unfinished enhancements are listed as deferred, not claimed.

## 16. Resumption protocol and execution log

**Protocol for any new Claude Code/Codex session:** (1) read this file §§1, 4, 8, 10, 14 and the log below; (2) run P1-01 preflight; (3) check `git log` since the last logged SHA; (4) confirm which SC-xx items the owner authorized (look for the implementation-authorization record below); (5) take the lowest-numbered eligible NOT STARTED task per §6 dependencies, honoring the cutoff and cut order; (6) after each task: run targeted tests, then full suite, commit, push, verify remote; append one line to the log; (7) never mark HUMAN-ONLY tasks done without owner-supplied evidence; (8) at the cutoff or on any critical failure, jump to Phase 6 on the last verified SHA; (9) use the cheapest sufficient model/effort; no paid usage; change approach after 10–15 minutes without progress; (10) keep handoff capacity.

**Implementation authorization record (owner message, 2026-12-15):** implementation of this plan authorized, beginning with Phase 1. **SC-01, SC-02: approved** (merge to `main` only after mandatory acceptance gates; see §14). **SC-08: approved** (`CLAUDE.md` amended by appended section; prior text preserved). **SC-03: stays excluded.** **SC-05/SC-06: HTML reports and Plotly HTML figures by default.** **SC-07: model retained** unless scientific verification finds a genuine defect. SC-04 (multi-variable subgroups) and SC-09/SC-10 not separately addressed: SC-04 remains deferred unless P4-06 is reached; no new dependencies. Owner directs default-YES for permissible technical decisions and batching of human-only tasks.

**Execution log** (append-only; status ∈ COMPLETE / IMPLEMENTED BUT UNVERIFIED / PARTIALLY COMPLETE / NOT STARTED / BLOCKED / DEFERRED / HUMAN-ONLY):

| Date | Task | Status | Evidence / SHA |
|---|---|---|---|
| 2026-12-15 | Planning session preflight (git sync, 6 snapshot checksums, UCI zip hash, independent non-Git copy created, disk check) | COMPLETE | `git ls-remote` = `95bb064`; `/mnt/c/Users/asgala/shiftcheck-nongit-backup/` verified |
| 2026-12-15 | This plan created | COMPLETE (document only) | commit recorded below |
| 2026-12-15 | P1-01 preflight (resumed session) | COMPLETE | tree clean, 0/0 vs origin at `bf5e16b`; independent-device check below |
| 2026-12-15 | P1-02 SPEC hash | COMPLETE | `d8b9c135…` unchanged |
| 2026-12-15 | P1-03 pytest | COMPLETE | 289 passed in 28.8 s (freshly run) |
| 2026-12-15 | P1-04 verify_core.py | COMPLETE | 729 checks, 0 failures, max diff 5.55e-17 (freshly run) |
| 2026-12-15 | P1-05 app launch | PARTIALLY COMPLETE | `streamlit run` headless: `/_stcore/health` 200 locally; AppTest journeys in the suite; no real-browser walkthrough by agent (owner V-checks cover) |
| 2026-12-15 | P1-06 deployment | PARTIALLY COMPLETE | signed-out HTTP 200 for <https://shiftcheck.streamlit.app/> (cookie handshake), health endpoint 303; **demo run and commit correspondence not verifiable by agent** → H7 |
| 2026-12-15 | P1-07/P1-08 provenance + predictors | COMPLETE (agent review) | `docs/uci-provenance-review.md` re-read: hash, CC BY 4.0, timing table; no new defect found; `number_diagnoses` timing remains unverified/documented; model retained; **V7 sign-off HUMAN-ONLY** |
| 2026-12-15 | P1-09 owner packet | COMPLETE | `docs/FINAL_STUDENT_CHECKLIST.md` Steps 0–4 (expected values included) is the packet |
| 2026-12-15 | P1-10 owner V0–V8, V7, V11 | HUMAN-ONLY, NOT STARTED | awaiting owner; checklist updated to test the candidate branch |
| 2026-12-15 | P1-12/P1-13 baseline tag | COMPLETE | tag `submission-safe-baseline` → `0fefa35` (main); ledger declared non-authoritative |
| 2026-12-15 | P2-01…P2-11, P2-13, P2-14 | IMPLEMENTED BUT UNVERIFIED (owner review pending) | branch `phase2-stats`; `shiftcheck/{uncertainty,calibration_fit,extra_metrics}.py`; `docs/extended-verification.md`; 317 tests pass (local fresh, clean clone, CI green on branch) |
| — | P2-12 parent-resample contrast for nested cohorts | DEFERRED | not needed; nested cohorts are intentionally not contrasted |
| 2026-12-15 | P3-01…P3-09 | COMPLETE (agent evidence) | `docs/simulation/` README (pre-specified), RESULTS.md, INTERPRETATION.md, `scripts/simulation_study.py`, `tests/test_simulation_study.py`; full run 286 s |
| 2026-12-15 | P3-10 end-to-end app tests | IMPLEMENTED BUT UNVERIFIED | `tests/test_integration.py` additions |
| 2026-12-15 | P4-01 Wasserstein, P4-02 JSD | IMPLEMENTED BUT UNVERIFIED | `shiftcheck/shift.py`; tests in `tests/test_shift.py` |
| — | P4-03 PSI | DEFERRED (by decision) | threshold-dependent; documented in methodology |
| 2026-12-15 | P4-09 HTML report | IMPLEMENTED BUT UNVERIFIED | `shiftcheck/report.py`, `tests/test_report.py`; PDF = print-to-PDF |
| — | P4-04, P4-05, P4-06, P4-07, P4-08, P4-10, P4-11 | DEFERRED / NOT STARTED | feature freeze 2026-12-15; P4-11 verified under P6-09 |
| 2026-12-15 | P5-01, P5-03, P5-04, P5-05, P5-06 | IMPLEMENTED BUT UNVERIFIED (owner reads) | `docs/methodology.md`, `docs/agentic-evidence.md`, `AI_USAGE.md`, `docs/agentic_tutorial.md`, README |
| 2026-12-15 | P6-03 clean clone + UCI regeneration (candidate `403520b`) | COMPLETE (agent) | fresh venv, 317 passed; four demo artifacts byte-identical to committed |
| — | P5-02 methods report, P5-07/08 audits, P6-01/02/04/07 | see next entries | |
| — | Remaining owner tasks (P1-10, P6-05, -06, -08, -13, -14, -16, -17) | HUMAN-ONLY, NOT STARTED | |

**Exact next eligible task when implementation is authorized: P1-01** (session preflight), followed by P1-02…P1-09 in order.
