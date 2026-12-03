"""Generate automated evidence for checkpoints V0-V11 (never an owner approval).

Usage:  python scripts/acceptance_evidence.py [--write docs/acceptance-evidence.md]

Expected values are stated literally or computed independently; observed values
come from the application's modules. V7 also needs the cached, git-ignored UCI
zip in data/raw/ (it is not downloaded here).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import ks_2samp
from sklearn.metrics import brier_score_loss, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]

from shiftcheck.analysis import analyze, run_metadata  # noqa: E402
from shiftcheck.calibration import assign_bins, calibration_table, make_calibration_edges  # noqa: E402
from shiftcheck.exports import export_aggregate_tables  # noqa: E402
from shiftcheck.metrics import compute_core_metrics  # noqa: E402
from shiftcheck.shift import compute_categorical_shift, compute_numeric_shift  # noqa: E402
from shiftcheck.shift_compat import id_overlap  # noqa: E402
from shiftcheck.simulation import distort_probabilities  # noqa: E402
from shiftcheck.subgroup import compute_subgroup_metrics  # noqa: E402
from shiftcheck.validation import (MAX_ROWS, MAX_UPLOAD_BYTES, CohortMapping,  # noqa: E402
                                   ValidationError, read_uploaded_csv, validate_cohort)

FIXTURES = ROOT / "tests" / "fixtures"
lines: list[str] = []
failures: list[str] = []


def section(title):
    lines.extend(["", f"## {title}", "", "| Case | Expected | Observed | Result |", "|---|---|---|---|"])


def row(case, expected, observed, ok):
    cell = lambda v: str(v).replace("|", "\\|").replace("\n", " ")
    lines.append(f"| {cell(case)} | {cell(expected)} | {cell(observed)} | {'match' if ok else '**MISMATCH**'} |")
    if not ok:
        failures.append(case)


def near(case, expected, observed, tol=1e-12):
    row(case, repr(expected), repr(observed), abs(expected - observed) <= tol)


def rejected(case, fragment, action):
    try:
        action()
    except (ValidationError, ValueError) as exc:
        row(case, f"rejected, mentions '{fragment}'", str(exc), fragment in str(exc))
    else:
        row(case, "rejected", "accepted", False)


def tests(label, *files):
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                          *[f"tests/{f}" for f in files]], cwd=ROOT, capture_output=True, text=True)
    last = run.stdout.strip().splitlines()[-1]
    lines.extend(["", f"{label}: `python -m pytest -q {' '.join('tests/' + f for f in files)}` → `{last}`"])
    if run.returncode:
        failures.append(label)


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def fixture(name):
    return read_uploaded_csv((FIXTURES / name).read_bytes(), name)


def v0():
    section("V0 — repository and contract")
    spec = hashlib.sha256((ROOT / "planning" / "SPEC.md").read_bytes()).hexdigest()
    row("SPEC.md SHA-256", "d8b9c135…0b0e53", spec,
        spec == "d8b9c135d55ea0f399c9fee82313c993eb5b35c45b67573d02c6f10b490b0e53")
    row("remote", "AndreGalaGarza/shiftcheck", git("remote", "get-url", "origin"),
        "AndreGalaGarza/shiftcheck" in git("remote", "get-url", "origin"))
    lines.extend(["", "Checkpoint (T004): submitted per owner; receipt and instructor access **not verified**."])


def v1():
    section("V1 — validation, mapping, privacy, state")
    m = CohortMapping("y_true", "y_prob")
    for name, word in (("invalid_prob_out_of_range.csv", "outside [0, 1]"),
                       ("invalid_prob_nonfinite.csv", "cohort"),
                       ("invalid_label_partial.csv", "missing or blank")):
        rejected(name, word, lambda: validate_cohort(fixture(name), m, cohort="Evaluation"))
    rejected("invalid_duplicate_headers.csv", "uplicate", lambda: fixture("invalid_duplicate_headers.csv"))
    rejected("string labels without a declared positive", "never inferred",
             lambda: validate_cohort(fixture("string_labels_needs_positive.csv"), m, cohort="Evaluation"))
    c = validate_cohort(fixture("string_labels_needs_positive.csv"),
                        CohortMapping("y_true", "y_prob", positive_label="yes"), cohort="Evaluation")
    expected = int((fixture("string_labels_needs_positive.csv").y_true == "yes").sum())
    row("string labels, positive='yes': events", expected, c.n_events, c.n_events == expected)
    rejected("one byte over the 25 MB limit", "25",
             lambda: read_uploaded_csv(b"a" * (MAX_UPLOAD_BYTES + 1), "big.csv"))
    rejected(f"{MAX_ROWS + 1:,} data rows", "100,000",
             lambda: read_uploaded_csv(b"p\n" + b"0\n" * (MAX_ROWS + 1), "long.csv"))
    ids = id_overlap(pd.DataFrame({"i": ["a", "a", "b"]}), pd.DataFrame({"i": ["b", "c"]}), "i", "i")
    row("ID summary (reference a,a,b; evaluation b,c)", "1 duplicate row, 1 shared, no values",
        f"{ids['reference']['duplicate_rows']} duplicate, {ids['shared_distinct']} shared",
        ids["reference"]["duplicate_rows"] == 1 and ids["shared_distinct"] == 1)
    tests("State, session isolation and mode tests", "test_validation.py", "test_session_invalidation.py",
          "test_app_smoke.py", "test_shift_compat.py", "test_shift_compat_ui.py")


def v2():
    section("V2 — Brier, AUROC, ROC")
    m = compute_core_metrics(np.array([0, 1, 1, 0]), np.array([.1, .8, .4, .7]))
    near("Brier, y=[0,1,1,0] p=[.1,.8,.4,.7]: (.01+.04+.36+.49)/4", (.01 + .04 + .36 + .49) / 4, m.brier.value)
    near("AUROC same data: 3 of 4 pairs ordered", 0.75, m.auroc.value)
    near("AUROC y=[0,0,1,1] p=[.1,.4,.35,.8]", 0.75,
         compute_core_metrics(np.array([0, 0, 1, 1]), np.array([.1, .4, .35, .8])).auroc.value)
    near("AUROC all tied", 0.5, compute_core_metrics(np.array([0, 1]), np.array([.3, .3])).auroc.value)
    one = compute_core_metrics(np.array([0, 0, 0]), np.array([.1, .2, .3]))
    near("one class: Brier still defined", (.01 + .04 + .09) / 3, one.brier.value)
    row("one class: AUROC", "N/A with reason, no ROC", one.auroc.display_text(),
        not one.auroc.is_valid and one.roc is None)
    tests("Metric and ROC tests", "test_metrics.py")


def v3():
    section("V3 — reference-bin calibration")
    ref = np.array([.1, .2, .3, .4, .5, .6, .7, .8])
    edges = make_calibration_edges(ref, 4)
    hand = [float(sorted(ref)[math.ceil(7 * k / 4)]) for k in (1, 2, 3)]
    row("reference .1….8, 4 bins: cuts (order statistics)", hand, list(edges.interior_cuts),
        list(edges.interior_cuts) == hand)
    probe = np.array([0.0, hand[0], .55, 1.0])
    ids = assign_bins(edges, probe).tolist()
    expected = [int(sum(p >= c for c in hand)) for p in probe]
    row(f"bin IDs for {probe.tolist()} (equal to cut → upper)", expected, ids, ids == expected)
    constant = make_calibration_edges(np.full(5, .3), 10)
    row("all-equal reference, 10 requested", 1, constant.effective_bins, constant.effective_bins == 1)
    y, p = np.array([0, 1, 1, 0]), np.array([0.0, .05, .95, 1.0])
    table = calibration_table(edges, y, p)
    counts = [r["n"] for r in table["bins"]]
    row("evaluation outside reference range incl. 0 and 1", "counts sum to 4, empty bins N/A", counts,
        sum(counts) == 4 and all(r["mean_predicted"] is None for r in table["bins"] if not r["n"]))
    tests("Calibration tests", "test_calibration.py", "test_calibration_table.py", "test_calibration_ui.py")


def v4():
    section("V4 — subgroups")
    groups = pd.Series([f"g{i:02d}" for i in range(21)] + [None])
    y = np.array([i % 2 for i in range(22)])
    out = compute_subgroup_metrics(groups, y, np.linspace(.1, .9, 22), cohort="Evaluation")
    row("21 levels + 1 missing", "22 rows, n sums to 22, >20 warning",
        f"{len(out['rows'])} rows, sum {sum(r['n'] for r in out['rows'])}, {len(out['warnings'])} warning",
        len(out["rows"]) == 22 and sum(r["n"] for r in out["rows"]) == 22 and bool(out["warnings"]))
    last = out["rows"][-1]
    row("missing level", "Unknown/Missing, AUROC N/A, Brier valid", f"{last['group']}; {last['auroc'].display_text()}",
        last["group"] == "Unknown/Missing" and not last["auroc"].is_valid and last["brier"].is_valid)
    tests("Subgroup tests", "test_subgroup.py", "test_integration.py")


def v5():
    section("V5 — KS and TVD")
    row("KS identical", 0.0, compute_numeric_shift([1, 2, 3], [1, 2, 3], name="x")["ks"],
        compute_numeric_shift([1, 2, 3], [1, 2, 3], name="x")["ks"] == 0)
    near("KS fully separated", 1.0, compute_numeric_shift([0, 1], [5, 6], name="x")["ks"])
    out = compute_numeric_shift([1, 2, 3, 4, np.nan], [3, 4, 5, 6], name="x")
    near("KS [1,2,3,4,NaN] vs [3,4,5,6] against SciPy", float(ks_2samp([1, 2, 3, 4], [3, 4, 5, 6]).statistic), out["ks"])
    r = out["reference"]
    row("denominators", "total 5, used 4, missing 1", f"total {r['n_total']}, used {r['n_valid']}, missing {r['n_missing']}",
        (r["n_total"], r["n_valid"], r["n_missing"]) == (5, 4, 1))
    near("TVD A:3 B:1 vs A:1 B:3", 0.5, compute_categorical_shift(list("AAAB"), list("ABBB"), name="c")["tvd"])
    near("TVD disjoint", 1.0, compute_categorical_shift(list("AA"), list("BB"), name="c")["tvd"])
    near("TVD missing on one side only", 0.5, compute_categorical_shift(["A", None], ["A", "A"], name="c")["tvd"])
    tests("Shift tests", "test_shift.py")


def v6():
    section("V6 — artificial log-odds stress")
    near("p=.5, a=-1, b=2 → expit(-1)", 1 / (1 + math.e), float(distort_probabilities([.5], -1, 2)[0]))
    near("p=.2, a=0, b=2 → 1/17", 1 / 17, float(distort_probabilities([.2], 0, 2)[0]))
    p = np.array([0, 1e-9, .3, 1.0])
    for a, b in ((0, 1), (-1, 1), (0, 2)):
        q = distort_probabilities(p, a, b)
        row(f"endpoints and order, (a,b)=({a},{b})", "0 and 1 fixed, strictly increasing", q.tolist(),
            q[0] == 0 and q[-1] == 1 and bool(np.all(np.diff(q) > 0)))
    rejected("b = 0", "positive", lambda: distort_probabilities([.5], 0, 0))
    before = p.copy()
    distort_probabilities(p, 1, 2)
    row("input not modified", before.tolist(), p.tolist(), np.array_equal(before, p))
    tests("Stress tests", "test_simulation.py", "test_stress_comparison.py", "test_stress_ui.py")


def v7():
    section("V7 — UCI source, partitions, leakage (agent evidence; owner review required)")
    import build_demo as bd
    import demo_cohort as dc
    import demo_model as dm

    if not bd.CACHE.exists():
        row("cached source zip", "present", "absent: run scripts/build_demo.py first", False)
        return
    digest = bd.sha256_file(bd.CACHE)
    row("source SHA-256", bd.EXPECTED_SHA256, digest, digest == bd.EXPECTED_SHA256)
    rejected("altered source bytes", "mismatch", lambda: _raise(bd))
    raw = bd.read_source(bd.CACHE)
    row("encounters / patients", "101766 / 71518", f"{len(raw)} / {raw.patient_nbr.nunique()}",
        (len(raw), raw.patient_nbr.nunique()) == (101766, 71518))
    row("raw outcome codes", "<30, >30, NO only", raw.readmitted.value_counts().to_dict(),
        set(raw.readmitted) == {"<30", ">30", "NO"})
    cohort = dc.prepare_cohort(raw)
    row("one encounter per patient", 71518, f"{len(cohort.data)} rows, {len(set(cohort.patient_ids))} patients",
        len(cohort.data) == len(set(cohort.patient_ids)) == 71518)
    parts = dm.partition_indices(cohort.data.y_true.to_numpy())
    sets = {k: set(cohort.patient_ids[v]) for k, v in parts.items()}
    summary = {k: (len(v), int(cohort.data.y_true.iloc[v].sum())) for k, v in parts.items()}
    row("partitions (n, events)", "≈60/20/20 stratified", summary,
        abs(summary["development"][0] / 71518 - .6) < 1e-4)
    overlap = sum(len(sets[a] & sets[b]) for a, b in (("development", "reference"),
                  ("development", "comparison"), ("reference", "comparison")))
    row("patient overlap between partitions", 0, overlap, overlap == 0)
    development = cohort.data.iloc[parts["development"]]
    pipe = dm.fit_development(development)
    row("model input columns", list(dc.PREDICTORS), list(pipe.feature_names_in_),
        list(pipe.feature_names_in_) == list(dc.PREDICTORS))
    numeric = pipe.named_steps["prep"].named_transformers_["numeric"]
    means = development[list(dc.NUMERIC_PREDICTORS)].mean().to_numpy(dtype=float)
    everyone = cohort.data[list(dc.NUMERIC_PREDICTORS)].mean().to_numpy(dtype=float)
    row("scaler means equal development-only means (not all-patient means)", "equal; differ from all",
        f"max diff dev {np.max(np.abs(numeric.named_steps['scale'].mean_ - means)):.1e}, "
        f"all {np.max(np.abs(numeric.named_steps['scale'].mean_ - everyone)):.1e}",
        np.allclose(numeric.named_steps["scale"].mean_, means, rtol=0, atol=1e-12)
        and not np.allclose(numeric.named_steps["scale"].mean_, everyone, rtol=0, atol=1e-12))
    iterations = int(pipe.named_steps["model"].n_iter_[0])
    row("solver convergence", "< 1000 iterations", iterations, iterations < 1000)
    files, _ = bd.build(raw)
    for name, data in files.items():
        same = data == (ROOT / "data" / name).read_bytes()
        row(f"regenerated {name} equals committed", "identical bytes", hashlib.sha256(data).hexdigest(), same)
    original = pd.read_csv(ROOT / "data" / "demo_comparison_original.csv")
    shifted = pd.read_csv(ROOT / "data" / "demo_comparison_age_shift.csv")
    unchanged = original.set_index("row_id").loc[shifted.row_id].reset_index().equals(shifted)
    row("age-shift cohort", f"floor({len(original)}/2) unchanged original rows, no repeats",
        f"{len(shifted)} rows", unchanged and shifted.row_id.is_unique and len(shifted) == len(original) // 2)
    tests("Pipeline tests", "test_demo_pipeline.py", "test_demo_model.py", "test_demo_app.py")


def _raise(bd):
    try:
        bd.verify_digest(bd.sha256_bytes(b"altered"))
    except bd.SourceIntegrityError as exc:
        raise ValueError(str(exc)) from None


def v8():
    section("V8 — interpretation and aggregate-export safety")
    df = pd.DataFrame({"y": [0, 1, 0, 1], "p": [.1, .8, .4, .7], "g": ["=HYPERLINK(1)", "+x", "@y", "ok"]})
    cohort = validate_cohort(df, CohortMapping("y", "p"), cohort="Evaluation")
    result = analyze(None, cohort, n_bins=2, stress=(-1, 1), subgroup="g")
    result["settings"] = run_metadata("Standalone labeled upload", "synthetic", subgroup="g")
    files = export_aggregate_tables(result, result["settings"])
    groups = sorted({r["group"] for r in csv.DictReader(io.StringIO(files["subgroup_metrics.csv"].decode()))})
    row("formula-like subgroup labels", "apostrophe-prefixed", groups,
        groups == ["'+x", "'=HYPERLINK(1)", "'@y", "ok"])
    headers = {h for data in files.values() for h in data.decode().splitlines()[0].split(",")}
    row("row-level columns in any export", "none of y_true, y_prob, row_id", sorted(files),
        not headers & {"y_true", "y_prob", "row_id", "y", "p"})
    lines.extend(["", "Example findings text (read for scientific wording):", ""]
                 + [f"- {f['text']}" for f in result["findings"]])
    tests("Findings/export tests", "test_interpretation_exports.py")


def v9_v11():
    lines.extend(["", "## V9 — whole application"])
    tests("Full suite", "")
    lines.extend([
        "", "Four journeys (demo, standalone, labeled comparison, fully unlabeled with and without "
        "probabilities) are in `tests/test_integration.py`. Clean-clone and browser evidence: "
        "`agentic-evidence.md`, `screenshots/` (automated captures).",
        "", "## V10 — release", "",
        "Repository, LICENSE and credits exist. Video, captions, link permissions, Canvas submission "
        "and receipt: **not done** (owner).",
        "", "## V11 — flagship utility", "",
        "Automated numerics: `core-verification.md`. Owner tasks U-N/U-C/U-S/U-F: **NOT RUN** "
        "(`utility-evaluation.md`)."])


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path)
    args = parser.parse_args(argv)
    manifest = hashlib.sha256((ROOT / "data" / "demo_manifest.json").read_bytes()).hexdigest()
    lines.extend(["# Automated acceptance evidence, V0–V11", "",
                  "Generated by `python scripts/acceptance_evidence.py --write docs/acceptance-evidence.md`.",
                  "**Agent-run technical evidence only. It records no owner inspection or approval**; "
                  "owner decisions are blank in `FINAL_STUDENT_CHECKLIST.md`.", "",
                  f"- Code commit: `{git('rev-parse', 'HEAD')}`",
                  f"- Demo manifest SHA-256: `{manifest}`"])
    for step in (v0, v1, v2, v3, v4, v5, v6, v7, v8, v9_v11):
        step()
    lines.extend(["", "## Summary", "",
                  "All automated cases matched." if not failures else f"MISMATCHES: {failures}"])
    text = "\n".join(lines) + "\n"
    if args.write:
        args.write.write_text(text, encoding="utf-8")
    print("failures:", failures or "none")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
