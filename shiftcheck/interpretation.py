"""Deterministic rule-based descriptions (PLAN T024, SPEC §5.6).

Every sentence is derived from a computed value or status. No thresholds for
"meaningful" differences, no grades, and no clinical, fairness, causal or
deployment conclusions. ``EQUAL_TOL`` only absorbs floating-point noise.
"""
from __future__ import annotations

EQUAL_TOL = 1e-12


def _direction(a: float, b: float, higher="higher than", lower="lower than", same="equal to"):
    if abs(a - b) <= EQUAL_TOL:
        return same
    return higher if a > b else lower


def build_descriptive_findings(analysis: dict) -> list[dict]:
    out: list[dict] = []

    def add(code, cohort, text):
        out.append({"code": code, "cohort": cohort, "text": text})

    cohorts = analysis["cohorts"]
    for part in cohorts:
        name, m = part["summary"]["cohort"], part["metrics"]
        if not part["summary"]["labeled"]:
            add("UNLABELED", name, f"{name} cohort has no outcomes, so outcome-dependent "
                "metrics are not available.")
            continue
        if m.mean_predicted_risk.is_valid and m.prevalence.is_valid:
            word = _direction(m.mean_predicted_risk.value, m.prevalence.value)
            add("RISK_VS_PREVALENCE", name,
                f"{name}: mean predicted risk ({m.mean_predicted_risk.value:.4f}) is {word} "
                f"observed prevalence ({m.prevalence.value:.4f}). Overall agreement does not "
                "by itself describe calibration across bins.")
        if not m.auroc.is_valid:
            add("AUROC_UNAVAILABLE", name, f"{name}: AUROC and ROC unavailable — {m.auroc.reason}.")
    if len(cohorts) == 2 and all(p["summary"]["labeled"] for p in cohorts):
        r, e = (p["metrics"].prevalence for p in cohorts)
        if r.is_valid and e.is_valid:
            word = _direction(e.value, r.value)
            add("PREVALENCE_COMPARISON", "Evaluation",
                f"Evaluation observed prevalence ({e.value:.4f}) is {word} reference "
                f"prevalence ({r.value:.4f}).")
    calibration = analysis.get("calibration")
    if calibration and calibration["edges"]["effective_bins"] < calibration["edges"]["requested_bins"]:
        add("FEWER_BINS", "All", f"Tied reference quantiles gave {calibration['edges']['effective_bins']} "
            f"effective bins of {calibration['edges']['requested_bins']} requested.")
    for table in analysis.get("subgroups") or []:
        flagged = sum(bool(r["warnings"]) for r in table["rows"])
        if flagged:
            add("SMALL_SUBGROUPS", table["cohort"],
                f"{table['cohort']}: {flagged} of {len(table['rows'])} subgroup(s) have small "
                "sample or outcome counts; interpret their estimates with caution.")
    shift = analysis.get("shift")
    if shift:
        for item in [shift["prediction"], *shift["numeric"], *shift["categorical"]]:
            metric, label = ("ks", "KS statistic") if item["type"] == "numeric" else ("tvd", "total variation distance")
            if item["status"] != "valid":
                add("SHIFT_UNAVAILABLE", "Comparison",
                    f"{item['feature']}: {label} unavailable — {item['reason']}.")
            else:
                add("SHIFT_" + metric.upper(), "Comparison",
                    f"{item['feature']}: {label} {item[metric]:.4f} between reference and "
                    "evaluation (descriptive magnitude only).")
    stress = analysis.get("stress")
    if stress:
        before, after = stress["original"].brier, stress["distorted"].brier
        if before.is_valid and after.is_valid:
            word = _direction(after.value, before.value, "higher than", "lower than", "equal to")
            add("ARTIFICIAL_BRIER", "Evaluation (artificial)",
                f"Artificial transformation (a={stress['a']:g}, b={stress['b']:g}): Brier score "
                f"({after.value:.6f}) is {word} the original ({before.value:.6f}).")
        if stress["ties_introduced"] or stress["auroc_changed"]:
            add("ARTIFICIAL_TIES", "Evaluation (artificial)", "Floating-point transformation "
                "introduced ties or changed AUROC.")
    if analysis.get("constructed_shift"):
        add("CONSTRUCTED_SHIFT", "Evaluation", "The evaluation cohort is a constructed "
            "age-enriched subset overlapping the original comparison; it is not temporal drift "
            "or external validation.")
    return out
