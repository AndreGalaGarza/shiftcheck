"""Independent technical check of the bundled core (SPEC §14.2 U-N, U-C, U-S).

The expected values below are computed with direct NumPy arithmetic and
scikit-learn from the bundled CSVs, not with ``shiftcheck`` functions, and are
compared with what the running Streamlit app (headless) stores for display.
Automated evidence only: it does not replace the owner's own evaluation.

Usage:  python scripts/verify_core.py [--write docs/core-verification.md]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import brier_score_loss, roc_auc_score
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
TOL = 1e-12
FILES = {"reference": "demo_reference.csv", "original": "demo_comparison_original.csv",
         "age_shift": "demo_comparison_age_shift.csv"}
SCENARIO_LABEL = {"original": "Original held-out comparison",
                  "age_shift": "Artificial age-enriched comparison (constructed shift)"}
SETTINGS = ((0.0, 1.0), (-1.0, 1.0), (0.0, 2.0))


def oracle_cuts(ref_p: np.ndarray, bins: int = 10) -> list[float]:
    """"Higher" quantile = order statistic at ceil((n-1)k/bins), integer arithmetic."""
    ordered = np.sort(ref_p)
    n = ordered.size
    picks = {float(ordered[-(-(n - 1) * k // bins)]) for k in range(1, bins)}
    return sorted(c for c in picks if c > ordered[0])


def oracle(y: np.ndarray, p: np.ndarray, cuts: list[float]) -> dict:
    member = np.zeros(p.size, dtype=int)
    for c in cuts:
        member += (p >= c).astype(int)  # equal to a cut -> upper bin
    bins = []
    for i in range(len(cuts) + 1):
        pi, yi = p[member == i], y[member == i]
        bins.append({"n": int(pi.size), "events": int(yi.sum()),
                     "mean_predicted": math.fsum(pi) / pi.size if pi.size else None,
                     "observed_rate": int(yi.sum()) / yi.size if yi.size else None})
    both = 0 < y.sum() < y.size
    return {"n": int(y.size), "n_events": int(y.sum()), "prevalence": int(y.sum()) / y.size,
            "mean_predicted_risk": math.fsum(p) / p.size,
            "brier": float(brier_score_loss(y, p)),
            "auroc": float(roc_auc_score(y, p)) if both else None, "bins": bins}


def oracle_transform(p: np.ndarray, a: float, b: float) -> np.ndarray:
    out = []
    for v in p.tolist():
        if v in (0.0, 1.0):
            out.append(v)
        else:
            z = a + b * (math.log(v) - math.log1p(-v))
            out.append(1 / (1 + math.exp(-z)) if z >= 0 else math.exp(z) / (1 + math.exp(z)))
    return np.array(out)


class Checks:
    def __init__(self):
        self.count = 0
        self.failures: list[str] = []
        self.max_diff = 0.0

    def same(self, label, expected, actual):
        self.count += 1
        if expected is None or actual is None or isinstance(expected, int):
            ok = expected == actual
        else:
            diff = abs(expected - actual)
            self.max_diff = max(self.max_diff, diff)
            ok = diff <= TOL
        if not ok:
            self.failures.append(f"{label}: expected {expected!r}, app {actual!r}")

    def true(self, label, condition):
        self.count += 1
        if not condition:
            self.failures.append(label)


def compare(checks, label, expected, metrics, table):
    for name in ("n", "n_events", "prevalence", "mean_predicted_risk", "brier", "auroc"):
        if metrics is not None:
            value = getattr(metrics, name).value
            if isinstance(expected[name], int):
                value = int(value)
            checks.same(f"{label} {name}", expected[name], value)
    if table is not None:
        checks.same(f"{label} bin count", len(expected["bins"]), len(table["bins"]))
        checks.same(f"{label} bin total", expected["n"], sum(r["n"] for r in table["bins"]))
        for i, (e, r) in enumerate(zip(expected["bins"], table["bins"])):
            for key in ("n", "events", "mean_predicted", "observed_rate"):
                checks.same(f"{label} bin {i} {key}", e[key], r[key])


def run_app(scenario: str, a: float, b: float) -> dict:
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=120).run()
    at.radio(key="mode").set_value("Built-in demonstration").run()
    at.radio(key="demo_scenario").set_value(SCENARIO_LABEL[scenario]).run()
    at.slider(key="stress_demo_a").set_value(a).run()
    at.slider(key="stress_demo_b").set_value(b).run()
    at.button(key="run_demo").click().run()
    if at.exception:
        raise RuntimeError(str([e.value for e in at.exception]))
    return at.session_state["demo_result"]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path)
    args = parser.parse_args(argv)
    from shiftcheck.simulation import distort_probabilities

    manifest_bytes = (ROOT / "data" / "demo_manifest.json").read_bytes()
    manifest = json.loads(manifest_bytes)
    frames, checks = {}, Checks()
    for key, name in FILES.items():
        raw = (ROOT / "data" / name).read_bytes()
        checks.true(f"{name} checksum", hashlib.sha256(raw).hexdigest() == manifest["files"][name]["sha256"])
        frames[key] = pd.read_csv(ROOT / "data" / name, float_precision="round_trip")
    arrays = {k: (f["y_true"].to_numpy(), f["y_prob"].to_numpy()) for k, f in frames.items()}
    cuts = oracle_cuts(arrays["reference"][1])
    expected = {k: oracle(*arrays[k], cuts) for k in FILES}

    summary_rows, stress_rows, reference_seen = [], [], []
    for scenario in ("original", "age_shift"):
        y, p = arrays[scenario]
        for a, b in SETTINGS if scenario == "age_shift" else SETTINGS[:1]:
            res = run_app(scenario, a, b)
            got_cuts = res["calibration"]["edges"]["interior_cuts"]
            checks.same("effective cuts", len(cuts), len(got_cuts))
            for e, g in zip(cuts, got_cuts):
                checks.same("cut", e, g)
            for index, key in enumerate(("reference", scenario)):
                compare(checks, key, expected[key], res["cohorts"][index]["metrics"],
                        res["calibration"]["tables"][index])
            reference_seen.append((res["cohorts"][0]["metrics"].to_dict(),
                                   res["calibration"]["tables"][0]))
            if scenario != "age_shift":
                continue
            q = oracle_transform(p, a, b)
            library = distort_probabilities(p, a, b)
            checks.true(f"({a},{b}) element-wise transform", float(np.max(np.abs(q - library))) <= TOL)
            order = np.argsort(p, kind="stable")
            checks.true(f"({a},{b}) no rank reversal", bool(np.all(np.diff(library[order]) >= 0)))
            ties = int(np.unique(p).size - np.unique(library).size)
            transformed = oracle(y, q, cuts)
            stress = res["stress"]
            compare(checks, f"original under ({a},{b})", expected[scenario], stress["original"], stress["tables"][0])
            compare(checks, f"transformed ({a},{b})", transformed, stress["distorted"], stress["tables"][1])
            if ties == 0:
                checks.same(f"({a},{b}) AUROC invariant", expected[scenario]["auroc"], stress["distorted"].auroc.value)
            if (a, b) == (0.0, 1.0):
                checks.true("identity within tolerance", float(np.max(np.abs(library - p))) <= TOL)
            stress_rows.append((a, b, transformed, ties))
        summary_rows.append(scenario)
    checks.true("reference unchanged across scenarios and settings",
                all(r == reference_seen[0] for r in reference_seen))
    endpoints = np.array([0.0, 0.5, 1.0])
    for a, b in SETTINGS:
        out = distort_probabilities(endpoints, a, b)
        checks.true(f"({a},{b}) endpoints fixed", out[0] == 0.0 and out[-1] == 1.0)

    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    status = "PASS" if not checks.failures else "FAIL"
    lines = ["# Core technical verification (automated, SPEC §14.2 U-N / U-C / U-S)", "",
             "Generated by `python scripts/verify_core.py --write docs/core-verification.md`. "
             "This is agent-run technical evidence, **not** the owner's evaluation "
             "(see `utility-evaluation.md`).", "",
             f"- Code commit at run: `{commit}`",
             f"- Demo manifest SHA-256: `{hashlib.sha256(manifest_bytes).hexdigest()}`",
             f"- Result: **{status}** — {checks.count} checks, {len(checks.failures)} failures; "
             f"largest absolute floating difference {checks.max_diff:.2e} (tolerance {TOL:g})",
             f"- Requested bins 10, effective {len(cuts) + 1}; interior cuts from reference only", "",
             "## Cohorts (independent values)", "",
             "| Cohort | n | Events | Prevalence | Mean risk | Brier | AUROC | Age 60+ |",
             "|---|---|---|---|---|---|---|---|"]
    for key, name in FILES.items():
        e = expected[key]
        lines.append(f"| {key} | {e['n']} | {e['n_events']} | {e['prevalence']:.6f} | "
                     f"{e['mean_predicted_risk']:.6f} | {e['brier']:.6f} | {e['auroc']:.6f} | "
                     f"{manifest['cohorts'][name]['age_60_plus_fraction']:.4f} |")
    lines += ["", "## Calibration by shared reference bin", "",
              "| Bin | Reference n / mean p / rate | Original n / mean p / rate | Age shift n / mean p / rate |",
              "|---|---|---|---|"]
    for i in range(len(cuts) + 1):
        cells = []
        for key in FILES:
            r = expected[key]["bins"][i]
            cells.append(f"{r['n']} / {r['mean_predicted']:.4f} / {r['observed_rate']:.4f}" if r["n"] else "0 / N/A")
        lines.append(f"| {i} | " + " | ".join(cells) + " |")
    base = expected["age_shift"]
    lines += ["", "## Artificial stress on the age-enriched cohort", "",
              "| (a, b) | Mean risk | Brier | AUROC | Change in Brier | New ties |", "|---|---|---|---|---|---|"]
    for a, b, t, ties in stress_rows:
        lines.append(f"| ({a:g}, {b:g}) | {t['mean_predicted_risk']:.6f} | {t['brier']:.6f} | "
                     f"{t['auroc']:.6f} | {t['brier'] - base['brier']:+.6f} | {ties} |")
    if checks.failures:
        lines += ["", "## Failures", ""] + [f"- {f}" for f in checks.failures[:50]]
    text = "\n".join(lines) + "\n"
    print(text)
    if args.write:
        args.write.write_text(text, encoding="utf-8")
    return 0 if not checks.failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
