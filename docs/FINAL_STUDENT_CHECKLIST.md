# SHIFTCheck: final student checklist

**Deadline: Thursday, December 17, 2026, 3:30 p.m. America/Detroit (firm).**
Do the steps in order. Only you fill in blanks. Statuses: `PASS`, `FAIL`,
`LIMITED`, `NOT RUN`. If anything fails, stop, have it fixed, and repeat the
affected steps. Agent evidence (`acceptance-evidence.md`,
`core-verification.md`, `screenshots/`) is for comparison, not a substitute.

> **PROJECT COMPLETE (2026-12-16):** both Canvas assignments were submitted; grading is
> pending. The steps below are a historical record. See "Final submission (official
> instructions)" at the end. Keep the video's U-M Viewer access through **Dec 31, 2026**.

## Which version to check (read first)
Baseline = tag `submission-safe-baseline` (main). The enhancements (confidence intervals,
calibration regression, PR/log-loss, Wasserstein/Jensen–Shannon, HTML report, simulation
study, tutorial) are on branch `phase2-stats` and merge to `main` only after you finish
V1–V8 and V11 **on that branch** and tell the agent "merge" (the merge condition from
`planning/FINAL_COMPLETION_PLAN.md` SC-02). Checking out the branch: `git fetch && git checkout phase2-stats`
(Steps 3–4 below then test the candidate; every original expected value is unchanged).
If you find a defect you cannot resolve, the safe fallback is the tag.

## Step 0. Set up and record identity (5 min)
```bash
cd /home/asgala/projects/shiftcheck
source .venv/bin/activate
git status --short --branch && git log -1 --format=%H && git remote -v
sha256sum planning/SPEC.md data/demo_manifest.json
python -m pytest -q
gh run list --limit 1
```
Expect: clean `main`, SPEC hash starting `d8b9c135`, all tests passing, CI success.

- Date: ______  Commit: ______  Manifest hash: ______
- Test summary line: ______  CI result: ______
- **V0** (repo and November 23 checkpoint). Checkpoint receipt / Doc access seen?
  **Yes** (owner-reported 2026-12-15: receipt seen, submitted Nov 23, 2026 4:09 PM; Doc shared with hmkang@umich.edu as Commenter) (do not resubmit) Decision: **V0 accepted by owner (reported in chat; the agent did not see Canvas)**

## Step 1. Email the instructor (10 min, do first)
Predictor question resolved: the instructor's reply is recorded in
`docs/INSTRUCTOR_EMAIL.md` (reported 2026-12-05). No email action is needed. A
request to restore `number_diagnoses` would change every demo number, so repeat
Steps 2–7 if it ever happens.
- Sent: ______  Reply: recorded (owner-reported, 2026-12-05)  Action taken: none; eight-predictor model retained

## Step 2. UCI source review, V7 (30 min)
Read `docs/uci-provenance-review.md`, open the UCI page and Strack et al. Table 1
in your browser, then download independently:
```bash
d=$(mktemp -d) && curl -L -o "$d/uci.zip" "https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip"
sha256sum "$d/uci.zip"      # expect f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a
python scripts/build_demo.py --source "$d/uci.zip" --out "$d/regen"
for f in data/demo_*; do cmp "$f" "$d/regen/$(basename $f)" && echo "same $f"; done
python -m pytest -q tests/test_demo_pipeline.py tests/test_demo_model.py
```
Also read `scripts/demo_cohort.py` and `scripts/demo_model.py`: target mapping,
one random encounter per patient before splitting, 60/20/20, fit on development
only, weight 3 for age 60+, half without replacement.

- Your SHA-256: **f82ac129da2ddd2299391ff6fbae3a6a58b3edcf59ac9d7bd480c00fe453112a (owner-run download, matches)**  Four files identical: **yes — reference, original comparison, age-shift comparison, manifest (owner-run)**
- License and attribution acceptable: **Owner confirmed CC BY 4.0 on the UCI page; README and data dictionary credit, DOI, original authors and the code-vs-data licence distinction reviewed (owner-reported 2026-12-15)**
- Predictor timing: **Owner reviewed Strack et al. Table 1 and the timing assessment; explicitly accepts all eight retained predictors as plausibly available at discharge, subject to the documented recording assumptions (owner-reported 2026-12-15)**
- `number_diagnoses` position: resolved — omitted; eight-predictor model retained per owner-approved deviation (2026-12-02) and reported instructor reply (2026-12-05); see `spec-deviations.md`
- Code review: owner inspected cohort selection (one random encounter per patient, outcome not used), stratified 60/20/20 partition, preprocessing, model fit and the `build_demo.py` caller; development-only fitting confirmed by `pipeline = demo_model.fit_development(frames["development"])`. The `SEED = 42` constant (`scripts/demo_model.py:23`) was not shown to the owner; agent verified it automatically (also `"seed": 42` in `data/demo_manifest.json`).
- **V7** decision: **PASS (owner-reported 2026-12-15; seed constant agent-verified)**

## Step 3. Manual app checks, V1–V6 and V8 (45–60 min)
Launch (leave running; open <http://localhost:8501>):
```bash
streamlit run app.py
```
In a second terminal create small inputs:
```bash
mkdir -p /tmp/sc && python - <<'PY'
def write(name, rows): open(f"/tmp/sc/{name}", "w").write("\n".join(rows) + "\n")
write("v4_groups.csv", ["y_true,y_prob,g"] + [f"{i%2},{(i+1)/50},g{i%21:02d}" for i in range(42)] + ["1,0.5,"])
write("v3_tied.csv", ["y_true,y_prob", "0,0.3", "1,0.3", "0,0.3", "1,0.3"])
write("v5_ref.csv", ["y_true,y_prob,c,x", "0,0.2,A,0", "1,0.4,A,1", "0,0.6,A,0", "1,0.8,B,1"])
write("v5_eval.csv", ["y_true,y_prob,c,x", "0,0.2,A,5", "1,0.4,B,6", "0,0.6,B,5", "1,0.8,B,6"])
write("v8_formula.csv", ["y_true,y_prob,g", "0,0.1,=HYPERLINK(1)", "1,0.8,+x", "0,0.4,@y", "1,0.7,ok"])
PY
cp tests/fixtures/*.csv /tmp/sc/
```
From Windows, the folder is under `\\wsl$\<distribution>\tmp\sc`.
"Standalone" means **Mode → Standalone labeled upload**; map **Outcome column**
`y_true`, **Predicted-probability column** `y_prob`, then **Run Evaluation**.

| Check | Do | Expect | Observed | Decision |
|---|---|---|---|---|
| V1 invalid | Standalone with `invalid_prob_out_of_range`, `invalid_label_partial`, `invalid_duplicate_headers` | Each rejected with counts or column name; Run unavailable | Owner-reported 2026-12-15: all three rejected (2 values outside [0,1]; 1 missing/blank label; duplicate column 'age'); Run unavailable | PASS (owner-reported) |
| V1 labels | `string_labels_needs_positive`; then set **Positive-event label** `yes` | Blocked until chosen; then 2 events, 2 non-events | Owner-reported 2026-12-15: blocked until positive label chosen; with 'yes', 2 events and 2 non-events | PASS (owner-reported) |
| V1 stale/session | Run `binary_labeled`, move bins slider; also open a second browser tab | Results disappear; second tab is empty | Owner-reported 2026-12-15: results shown after Run, disappeared on moving bins slider; second tab had no file or results | PASS (owner-reported) |
| V2 | Standalone `binary_labeled`; `auc_ties`; `one_class_negative` | Brier 0.225, AUROC 0.750 (check Brier by hand); AUROC 0.500; Brier 0.075, AUROC N/A, no ROC | Owner-reported 2026-12-15: binary_labeled Brier 0.2250, AUROC 0.7500, prevalence 0.5, mean risk 0.5, ROC with steps, (0,0),(1,1) and diagonal; auc_ties AUROC 0.5000; one_class_negative Brier 0.0750, AUROC N/A with reason, no ROC; owner hand Brier 0.225 matches; new intervals/warnings/N/A explanations viewed, no defects | PASS (owner-reported) |
| V3 | `v3_tied`; `endpoints` | 1 effective bin with warning; bins `[0,1)` n=2 and `[1,1]` n=2 | Owner-reported 2026-12-15: v3_tied 10 requested, 1 effective bin, n=4, 2 events, mean predicted 0.3000, observed 0.5000, counts 4 of 4, tied-quantile warning; endpoints 2 effective bins, [0,1) n=2 and [1,1] n=2, counts 4 of 4; both diagrams show the diagonal and wide Wilson intervals. Neither file has an empty bin, so empty-bin N/A rendering was **not** owner-verified (automated evidence only: `tests/test_calibration_table.py`, `docs/acceptance-evidence.md` V3 case [2,0,0,2]) | PASS (owner-reported; empty-bin display automated only) |
| V4 | `v4_groups`, **Subgroup variable** `g` | 22 rows incl. Unknown/Missing; n sums to 43; >20 and small-group warnings; chart filter leaves table intact; sort works | Owner-reported 2026-12-15 (with browser screenshots): 22 categories retained, sum 43 of 43, >20 warning shown, all 22 flagged small, Unknown/Missing n=1, events=1, non-events=0, Brier 0.2500, AUROC N/A; removing g00-g02 from chart selector removed them from the chart while the table kept them; Brier column sort ascending worked | PASS (owner-reported) |
| V5 | **Two-dataset comparison**: `v5_ref` + `v5_eval`, map both, tick same-event, **Run Comparison** | Distribution Shift: KS x = 1.0000, predicted probability 0.0000, TVD c = 0.5000; no p-values | Owner-reported 2026-12-15: KS x 1.0000, KS predicted probability 0.0000, Wasserstein x 5.0000, TVD c 0.5000, Jensen-Shannon c 0.1887, missing counts shown, no p-values/alerts/pass-fail. | PASS (owner-reported) |
| V1/V5/V6 unlabeled | Reference `mixed_reference`; evaluation `unlabeled_features`, **fully unlabeled** and **features only** | Shift works; evaluation metrics and prediction KS N/A with reasons; stress disabled with reason | Owner-reported 2026-12-15: features-only unlabeled comparison (mixed_reference vs unlabeled_features): feature shift displayed, prediction KS N/A with reason, evaluation outcome metrics N/A with reasons, no evaluation ROC, bootstrap differences unavailable with reason, stress disabled with reason. The evaluation file has no probability column so the with-probabilities repeat was not applicable. `id` was left as an unmapped numeric feature (configuration choice). | PASS (owner-reported) |
| V1 IDs | Same files, **Optional ID column** `id` on both | Counts of shared/duplicate IDs only; nothing removed | | |
| V6 | Standalone `binary_labeled`, a = 0, b = 2, Run; Stress Testing | Hand values: p → 1/82, 16/17, 4/13, 49/58; Brier 0.225000 → 0.299158; AUROC 0.750 unchanged; labeled ARTIFICIAL | Owner-reported 2026-12-15 (binary_labeled, a=0, b=2): Brier 0.225000 → 0.299158; AUROC 0.750000 → 0.750000; mean predicted risk 0.500000 → 0.526473; ARTIFICIAL label and diagram present; original reference bin edges retained; empty artificial bins show 'N/A — empty bin' (this also gives owner-observed empty-bin evidence for V3). Calibration regression rows show N/A because fewer than 20 observations, so the artificial slope was **not** numerically verified here. Individual transformed probabilities were not inspected. | PASS for aggregates (owner-reported) |
| V8 | `v8_formula`, subgroup `g`, Run; **Downloads** → subgroup and settings CSVs; open them | Labels start with `'`; no rows, predictions or IDs; findings text makes no verdicts | Owner-reported 2026-12-15 (v8_formula.csv, run d2a634a2f94c): downloaded subgroup_metrics.csv, settings_manifest.csv and the HTML report; owner confirmed the HTML opened and showed settings, aggregate tables, charts, plain-text labels, the labeled artificial section and nonclinical findings, and that download buttons vanished after moving the bins slider. ChatGPT inspected the three files independently (not owner and not an automated test): labels begin with an apostrophe ('=HYPERLINK(1), '+x, '@y), only aggregates and configuration, no raw records or IDs. Not tested: execution of the files in Excel (literal protection verified only). Limitation: aggregates for singleton groups or bins reveal individual outcomes and probabilities, so exports are not anonymous; use public or synthetic data only. | PASS to the extent stated (owner-reported + ChatGPT inspection) |

**New in the candidate (V12, extended statistics).** Built-in demonstration → original comparison → bins 10 → Run → Performance tab:

| Check | Expect (agent-computed; confirm on screen) | Observed | Decision |
|---|---|---|---|
| Reference AUROC 95% interval | 0.653, 0.6356 to 0.6694 (1,000 resamples, seed 42) | | |
| Reference calibration slope | 1.051, 0.934 to 1.169; calibration-in-the-large 0.008 | | |
| Evaluation − reference AUROC | −0.0145, −0.0396 to 0.0102 (interval includes 0) | | |
| Age-enriched run: no contrast with the original comparison is shown | explanatory text present | | |
| Stress (−1, 1): calibration-in-the-large | 0.027 → 1.027; slope unchanged; labeled ARTIFICIAL | | |
| Downloads | 9 buttons: 7 tables + `extended_metrics.csv` + HTML report; report opens in a browser | | |
| A file with under 50 events | caution about optimistic AUROC interval | | |

Full set of values: `docs/extended-verification.md`; simulation findings: `docs/simulation/INTERPRETATION.md`.

Screenshots/CSVs kept at: ______   Limitations noticed: ______

## Step 4. Your utility evaluation, V11 (30–40 min)
You personally; no helpers, participants or feedback requests.

### U-N numerical
In the app: **Built-in demonstration** → **Artificial age-enriched comparison**
→ bins 10, a = 0, b = 1 → **Run Evaluation** → **Downloads** →
`overall_metrics.csv` and `calibration_bins.csv` into one empty folder. Then run
this with `DL` set to that folder (Windows downloads are under
`/mnt/c/Users/<you>/Downloads/...`). It uses only NumPy, pandas and
scikit-learn, not the app's functions; read it before trusting it.
```bash
DL=/path/to/folder python - <<'PY'
import glob, os
import numpy as np, pandas as pd
from sklearn.metrics import brier_score_loss, roc_auc_score
load = lambda n: pd.read_csv(f"data/{n}.csv")
ref = load("demo_reference"); s = np.sort(ref.y_prob.to_numpy()); n = len(s)
cuts = np.unique([s[-(-(n - 1) * k // 10)] for k in range(1, 10)]); cuts = cuts[cuts > s[0]]
print("interior cuts:", cuts.tolist())
def summary(y, p):
    return dict(n=len(y), n_events=int(y.sum()), prevalence=y.mean(), mean_predicted_risk=p.mean(),
                brier=brier_score_loss(y, p), auroc=roc_auc_score(y, p))
def bins(y, p):
    member = (p[:, None] >= cuts).sum(1)
    return [(int((member == i).sum()), int(y[member == i].sum()), p[member == i].mean(), y[member == i].mean())
            for i in range(len(cuts) + 1)]
data = {k: (d.y_true.to_numpy(), d.y_prob.to_numpy()) for k, d in
        (("Reference", ref), ("original", load("demo_comparison_original")), ("Evaluation", load("demo_comparison_age_shift")))}
for name, (y, p) in data.items():
    print("\n" + name, {k: float(v) for k, v in summary(y, p).items()})
    for i, b in enumerate(bins(y, p)): print("  bin", i, b[0], b[1], round(b[2], 6), round(b[3], 6))
y, p = data["Evaluation"]
for a, b in ((0, 1), (-1, 1), (0, 2)):
    q = p.copy(); inside = (p > 0) & (p < 1)
    q[inside] = 1 / (1 + np.exp(-(a + b * np.log(p[inside] / (1 - p[inside])))))
    print(f"\nstress ({a},{b})", {k: float(v) for k, v in summary(y, q).items()})
    print("  order preserved:", bool(np.all(np.diff(q[np.argsort(p, kind='stable')]) >= 0)),
          "new ties:", len(np.unique(p)) - len(np.unique(q)), "max |q-p|:", float(np.abs(q - p).max()))
    for i, row in enumerate(bins(y, q)): print("  bin", i, row[0], row[1], round(row[2], 6), round(row[3], 6))
folder = os.environ.get("DL")
if folder and glob.glob(f"{folder}/*overall_metrics.csv"):
    m = pd.read_csv(glob.glob(f"{folder}/*overall_metrics.csv")[0])
    c = pd.read_csv(glob.glob(f"{folder}/*calibration_bins.csv")[0])
    worst = 0.0
    for name in ("Reference", "Evaluation"):
        y, p = data[name]
        for key, value in summary(y, p).items():
            got = m[(m.cohort == name) & (m.data_kind == "actual") & (m.metric == key)].value.item()
            worst = max(worst, abs(got - value))
        t = c[(c.cohort == name) & (c.data_kind == "actual")].sort_values("bin")
        for row, (k, e, mp, rate) in zip(t.itertuples(), bins(y, p)):
            worst = max(worst, abs(row.n - k), abs(row.events - e), abs(row.mean_predicted - mp), abs(row.observed_rate - rate))
    print("\nlargest app-vs-independent difference:", worst, "(requirement <= 1e-12)")
else:
    print("\nSet DL to the download folder to compare with the app.")
PY
```
Spot-check at least one bin by your own separate filter or spreadsheet. Compare
the original comparison and the (−1,1), (0,2) results with the app too.

- Largest difference: **0.0 (owner ran the prepared checker; tolerance 1e-12)**  Hand spot-check: **bin 0: n=1431, events=47, mean predicted ≈ 0.03857991, observed rate ≈ 0.03284416. The owner personally computed 47/1431 = 0.03284416491 and confirmed agreement. The filtering of `demo_reference.csv` and comparison with the export was ChatGPT-assisted, not performed by the owner.**
- Status: **PASS (owner-reported; bin filter ChatGPT-assisted)**  Notes: owner ran age-enriched, 10 bins, identity.

### U-C cohort comparison
1. **Original held-out comparison**, bins 10, **Run Evaluation**. Record:

| | n | events | prevalence | mean risk | Brier | AUROC | age 60+ |
|---|---|---|---|---|---|---|---|
| Reference | 14,304 | 1,034† | 7.23%† | | 0.065511 | 0.653044 | 67.1%† |
| Original | 14,304 | 1,033† | 7.22% | | 0.065356 | 0.638525 | 66.8%† |
| Age-enriched | 7,152 | 558† | 7.80% | 0.076153 | 0.069777 | 0.638024 | 81.9%† |

(Owner-reported 2026-12-15 from screenshots and independent numbers; † = agent-computed from the committed CSVs, not an owner observation; blank cells were not reported. The age-enriched cohort is a subset overlapping the original comparison; each is compared with the independent reference, not with the other.)

2. Switch to the age-enriched comparison. Old results disappeared? **Yes (owner-reported)**
3. **Run Evaluation**. Reference values and bin intervals unchanged? **Owner-reported: 10 shared reference-derived bins, reference values unchanged**
   Bin counts sum to n? **Yes: 14,304 and 7,152 (calibration screenshot)**  Overlap/artificial labels clear? **Not separately reported by the owner; agent-verified: `app.py:492-493` shows the ARTIFICIAL COHORT / overlap text, and `tests/test_integration.py` exercises the age-enriched run**
   *Agent-computed from the committed demo CSVs (not owner observations):* events 1,034 / 1,033 / 558; prevalence 7.23% / 7.22% / 7.80%; age 60+ 67.1% / 66.8% / 81.9% (reference / original / age-enriched).
4. My evidence-based comparison (no clear difference is acceptable):
   **Owner-authored (after conceptual feedback from ChatGPT), verbatim:** "In the age-enriched cohort, the Brier score increased slightly from 0.0654 to 0.0698. The AUROC was 0.6385 in the original cohort and 0.6380 in the age-enriched cohort, making it virtually unchanged. The observed prevalence in the age-enriched cohort increased slightly from 7.22% to 7.80%. Since the confidence intervals for the performance difference both include zero, we cannot conclusively establish deterioration from the reference cohort to either of the evaluation cohorts."
5. Limitation: overlapping subset, constructed (artificial) enrichment, no temporal claim.   Screenshots: held by owner (path not recorded).   Status: **PASS (owner-reported)**

### U-S stress (age-enriched cohort, 10 bins)
For each, set **Intercept shift a** and **Positive scale b**, **Run Evaluation**,
open **Stress Testing**.

| (a, b) | Brier original → artificial | AUROC original → artificial | mean risk | calibration, in my words | tie warning |
|---|---|---|---|---|---|
| (0, 1) | 0.069777 → 0.069777 | 0.638024 → 0.638024 | 0.076153 | identity: no change | none reported |
| (−1, 1) | 0.069777 → 0.072681 | 0.638024 → 0.638024 | 0.076153 → 0.030168 | see owner interpretation below | none reported |
| (0, 2) | 0.069777 → 0.075177 | 0.638024 → 0.638024 | 0.076153 → 0.010587 | see owner interpretation below | none reported |

Calibration slope (age-enriched, owner-reported from screenshots): identity 1.0580; (−1, 1) 1.0580; (0, 2) 0.5290. All matched independent calculations.
Reference unchanged: not separately reported  Direction actually observed: Brier increased in both nonidentity settings; AUROC unchanged; mean risk decreased  Status: **PASS (owner-reported)**
**Owner-authored interpretation (after conceptual feedback from ChatGPT), verbatim:** "When the Shift and Scale transformations were applied to the probabilities to artificially shift the predicted log-odds downward and artificially double the log-odds, respectively, the Brier score increased in both cases, which causes the probability prediction accuracy to decrease. The AUROC remained exactly the same as the baseline in both cases, so the ranking of patients by predicted risk was preserved. The mean predicted risk decreased, so there was more underprediction relative to the observed prevalence. Finally, the calibration curve moved away from the perfect calibration line after these transformations were applied, causing calibration to worsen."
*ChatGPT's later note:* a higher Brier score and movement away from the diagonal *indicate* worse performance/calibration; they do not cause it. (Also, the (0, 2) setting changes the slope, not only the position, so "underprediction" is a description of mean risk versus prevalence only.)

### U-F functional workflow
| Step | Status | Reason / evidence |
|---|---|---|
| Load and run both scenarios | PASS | owner-reported 2026-12-15 |
| Switch, rerun, identify calibration difference or lack of it | PASS | owner-reported; intervals include 0 |
| Both stress settings, then reset to identity | PASS | owner returned (0,2)→(0,1), results cleared, rerun showed +0.000000 changes for AUROC, Brier, mean risk (screenshot) |
| Changing a control clears results and downloads | PASS | scenario switch and slider changes cleared results (owner-reported); downloads: see V8 |
| Unlabeled fixture (Step 3) disables stress with a reason | PASS | reused from owner V5 (features-only unlabeled comparison) |

**V11 sign-off** (owner types name and date personally)

Name: Andre Gala-Garza

Date signed: 2026-12-16

Evaluation date: 2026-12-15  commit: tested on `phase2-stats` (later fixed `9324546`)  manifest: `data/demo_manifest.json` unchanged
Defects, fixes and reruns: owner noticed stress-tab calibration tables showed N/A Wilson intervals while the chart caption mentioned them; fixed in `9324546` (`tests/test_extended_stats.py::test_stress_tables_carry_wilson_intervals`); the owner rechecked the stress tab on the public app (Step 6; line updated 2026-12-16 after signing).

## Step 5. Whole-app and clean-clone review, V9 (20 min)
```bash
d=$(mktemp -d) && git clone https://github.com/AndreGalaGarza/shiftcheck.git "$d/sc" && cd "$d/sc"
/usr/bin/python3.11 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -q && .venv/bin/streamlit run app.py
```
(`/usr/bin/python3.11` is deliberate: the `python3.11` shim on this machine
could not create a virtual environment.) Stop the other app first, then return
with `cd /home/asgala/projects/shiftcheck`.

Walk all four journeys (demo, standalone, labeled comparison, unlabeled
comparison) and read `README.md`, `methodology.md`, `limitations.md`.
- Result: ______  Inaccurate statements found: ______  **V9** decision: ______

## Step 6. Check the public deployment (10 min)
Live app: <https://shiftcheck.streamlit.app/> (the agent loaded it and ran the
bundled demo on 2026-12-03; that is not your check). In a private window, run
both demo scenarios, confirm the privacy warning, and compare a few values with
your local run. In the Streamlit Cloud settings, confirm the app deploys
`main` / `app.py` with Python 3.11.
- Private-window result: **Owner-reported 2026-12-15 on the public app:** original held-out comparison, Performance tab: reference AUROC 0.6530 [0.6356, 0.6694], Brier 0.0655 [0.0620, 0.0689], prevalence 0.0723 [0.0682, 0.0766], average precision 0.1392, log-loss 0.2497 (ChatGPT compared a screenshot with the expected values). Age-enriched, (a,b)=(-1,1): AUROC 0.638024 before and after, Brier 0.069777 → 0.072681, mean risk 0.076153 → 0.030168, both stress calibration tables show numeric 95% Wilson intervals for all ten occupied bins, diagram shows the bars (screenshot).
- Python 3.11 in Streamlit Community Cloud settings: **owner confirmed**. Branch / entry point: **not established by the owner** (dashboard did not show them).
- Agent evidence (read-only, no redeploy): public repo `AndreGalaGarza/shiftcheck`, default branch `main`; a push-event webhook to `share.streamlit.io` is active and its last 8 deliveries (latest 2026-12-15 22:00 UTC) all returned HTTP 200, which shows the repository association but not which branch or entry point is deployed. The public app already shows the stress-table fix `9324546`, which exists on both `phase2-stats` and `main`; `main` (`c56ee67`) has a tree identical to `phase2-stats` at the merge, so behaviour is the same either way. **Not verified:** the exact deployed branch, entry point and commit. README states `main` / `app.py` as the intended configuration.

## Step 7. Video, V10 (1–2 h)
Follow `docs/VIDEO_OUTLINE.md`.
- URL: <https://drive.google.com/file/d/1P5fabqDyNwldyg3Uquno30EJ2DEFUS8F/view>
- Length: **9 min 28 s** (owner-reported; recorded and edited, all script sections except optional Section 8).
- Audio/captions checked: **owner-reported 2026-12-16:** watched and reviewed the entire final video; automatic captions were generated, compared with the approved script by ChatGPT and corrected with AI assistance; the original caption track was disabled and the corrected track was seen enabled in signed-out Incognito Chrome. The final video and both VTT files (original, corrected) are saved locally and on Google Drive. The agent has not seen the video or the caption files.
- Access checks: before restriction, **owner-reported** that the link and corrected captions worked in signed-out Incognito Chrome. Access was then changed to University of Michigan, Viewer (**owner-reported; ChatGPT verified the settings screenshot**). **Agent check 2026-12-16, after the change:** an anonymous request returned HTTP 401. A classmate signed into their own U-M account opened and watched it (**owner-reported**).

## Step 8. Submit (30 min; aim for Dec 16)
```bash
git status --short --branch && git log -1 --format=%H && gh run list --limit 1
```
- [ ] Tested and demonstrated commit equals the submitted repository state.
- [x] Any AI-use disclosure the course requires is included (video and `AI_USAGE.md`).
- [x] Canvas, **Code** assignment (Website URL, one link): <https://github.com/AndreGalaGarza/shiftcheck>
- [x] Canvas, **Video** assignment (Website URL, one link): the video URL in Step 7.
      The app URL (<https://shiftcheck.streamlit.app/>) is in the README, not submitted separately.
- [x] Repository and app open signed out; video opens with U-M sign-in only (Viewer).
- Commit at submission: `fbe587a` (latest `main` commit at that time; later commits are administrative records only)  CI: success  Submitted: **Code Dec 16, 2026 5:25 PM ET; Video 5:27 PM ET** (owner-reported; ChatGPT verified the confirmation screenshots)  Receipts saved: **owner-confirmed, locally and on Google Drive**
- **V10** decision: ______

## Final submission (official instructions, received 2026-12-16)
The owner supplied the substance of `project_final_code.html` and
`project_final_video.html`. Both are due **Thu Dec 17, 2026, 3:30 p.m. ET**, no late
submissions. No ZIP, source upload, MP4 or VTT goes to Canvas.

**Code (60 points)**

| Requirement | Evidence (2026-12-16) |
|---|---|
| Public repository | GitHub API reports `public` (agent) |
| App URL near top of README; users, methods with references, walkthrough, verification, credits, documentation and reports linked | `README.md` (agent) |
| LICENSE, data licence | MIT; UCI CC BY 4.0 credited |
| No secrets or private data | Pattern scan of all history found no keys or passwords and no raw data or archive files (agent; a pattern scan is not proof) |
| Fresh-clone instructions | Agent clean clones: fresh venv, 317 passed (`403520b`); 318 passed (`ce1f568`). Code and requirements unchanged since `ce1f568` |
| App works in a private window | Owner-reported 2026-12-15 (Step 6) |

**Video (20 points).** Unless marked "agent", each entry is the owner's confirmation.

| Requirement | Evidence | State |
|---|---|---|
| MP4 on U-M Google Drive; general access University of Michigan, Viewer | Owner; ChatGPT verified the sharing-settings screenshot; anonymous request returns 401 (agent) | Met |
| A classmate, signed into their own U-M account, opens and plays it | Owner | Met |
| Link and sharing keep working through Dec 31, 2026 | Ongoing | **Owner: do not change before then** |
| At least 3 min (5–10 recommended) | 9:28 | Met |
| Audible narration; full video reviewed | Owner | Met |
| Tool purpose and users; agentic tools, examples, correctness checks | All intended script sections (optional Section 8 omitted) | Met |
| Software imagery authentic, none AI-generated or altered | Owner | Met |

**Known limitation:** the classmate reported that captions were not available on their phone
but were available on a computer. Captions are not a stated requirement.

## Submission record (2026-12-16)

| Assignment | Points | Submitted (ET) | Attempt | URL | Grade |
|---|---|---|---|---|---|
| Final Project Code Repository Submission | 60 | Dec 16, 5:25 PM | 1 | <https://github.com/AndreGalaGarza/shiftcheck> | Pending |
| Final Project Video Submission | 20 | Dec 16, 5:27 PM | 1 | <https://drive.google.com/file/d/1P5fabqDyNwldyg3Uquno30EJ2DEFUS8F/view> | Pending |

Source: owner report, with ChatGPT's inspection of both Canvas confirmation screenshots; the
agent did not see Canvas or the screenshots. Both preceded the deadline (last one 22 h 3 min
early). Owner-confirmed preservation, locally and on Google Drive: final MP4, original and
corrected VTT files, and both confirmation screenshots (not stored in this repository).
