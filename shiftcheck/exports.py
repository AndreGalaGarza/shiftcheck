"""Aggregate-only CSV exports (PLAN T025, SPEC §4.4 and §6.2).

Inputs are the aggregate analysis objects shown in the UI; no row-level values
or identifiers are available here. Every text cell is neutralized against
spreadsheet formula execution; numbers stay numeric.
"""
from __future__ import annotations

import csv
import io
import unicodedata

from .categories import looks_like_identifier
from .results import MetricResult

_DANGEROUS = ("=", "+", "-", "@", "＝", "＋", "－", "＠")
OMITTED = "level rows omitted from export: identifier-like column (mostly one row per level)"
METHODS = {
    "auroc": "sklearn.metrics.roc_auc_score",
    "brier": "mean((p - y)^2), no clipping",
    "calibration": "reference-prediction quantile edges (standalone: own cohort); ties collapsed",
    "numeric_shift": "scipy.stats.ks_2samp statistic on finite nonmissing values; no p-value",
    "categorical_shift": "total variation distance over union of categories incl. Missing",
    "stress": "expit(a + b*logit(p)), endpoints preserved; ARTIFICIAL",
}


def safe_cell(value):
    """Prefix an apostrophe when text could be read as a spreadsheet formula."""
    if value is None:
        return ""
    if isinstance(value, bool) or isinstance(value, (int, float)):
        return value
    text = str(value)
    start = 0
    while start < len(text) and (text[start].isspace() or unicodedata.category(text[start]).startswith("C")):
        start += 1
    if text[start:start + 1] in _DANGEROUS or text[:1] in ("\t", "\r", "\n"):
        return "'" + text
    return text


def _csv(columns: list[str], rows: list[dict]) -> bytes:
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\r\n")
    writer.writerow(columns)
    for row in rows:
        writer.writerow([safe_cell(row.get(c)) for c in columns])
    return buffer.getvalue().encode("utf-8")


def _metric(row: dict, metric: MetricResult) -> dict:
    return {**row, "metric": metric.name, "value": metric.value, "status": metric.status.value,
            "reason": metric.reason, "n": metric.n}


def export_aggregate_tables(analysis: dict, settings: dict) -> dict[str, bytes]:
    """Return ``filename -> CSV bytes``; ``settings`` must name run, mode and scenario."""
    run = {k: settings[k] for k in ("run_id", "run_utc", "mode", "scenario")}
    lead = list(run)
    files: dict[str, bytes] = {}
    names = ("n", "n_events", "n_nonevents", "prevalence", "mean_predicted_risk", "brier", "auroc")

    metric_rows = []
    for part in analysis["cohorts"]:
        for name in names:
            metric_rows.append(_metric({**run, "cohort": part["summary"]["cohort"],
                                        "data_kind": "actual"}, getattr(part["metrics"], name)))
    stress = analysis.get("stress")
    if stress:
        for kind, key in (("original", "original"), ("simulated (artificial)", "distorted")):
            for name in names:
                metric_rows.append(_metric(
                    {**run, "cohort": "Evaluation stress", "data_kind": kind,
                     "a": stress["a"], "b": stress["b"]}, getattr(stress[key], name)))
    files["overall_metrics.csv"] = _csv(
        lead + ["cohort", "data_kind", "a", "b", "metric", "value", "status", "reason", "n"], metric_rows)

    bin_rows = []
    calibration = analysis.get("calibration")
    tables = [("actual", t) for t in (calibration["tables"] if calibration else [])]
    if stress:
        tables += list(zip(("original", "simulated (artificial)"), stress["tables"]))
    for kind, table in tables:
        base = {**run, "cohort": table["cohort"], "data_kind": kind,
                "requested_bins": table["edges"]["requested_bins"],
                "effective_bins": table["edges"]["effective_bins"]}
        if not table["bins"]:
            bin_rows.append({**base, "status": table["status"], "reason": table["reason"]})
        bin_rows += [{**base, **r, "rate_lower_wilson95": r.get("rate_lower"),
                      "rate_upper_wilson95": r.get("rate_upper")} for r in table["bins"]]
    files["calibration_bins.csv"] = _csv(
        lead + ["cohort", "data_kind", "requested_bins", "effective_bins", "bin", "lower", "upper",
                "interval", "n", "events", "mean_predicted", "observed_rate", "rate_lower_wilson95",
                "rate_upper_wilson95", "status", "reason"], bin_rows)

    ext_rows = []
    for part in analysis["cohorts"]:
        ext = part.get("extended")
        if not ext:
            continue
        cohort = part["summary"]["cohort"]
        boot = ext["bootstrap"]
        for key in ("auroc", "brier", "prevalence"):
            i = ext["intervals"][key]
            ext_rows.append({**run, "cohort": cohort, "data_kind": "actual", "statistic": key,
                             "estimate": i["point"], "lower": i["lower"], "upper": i["upper"],
                             "level": i["level"], "method": i["method"], "resamples": i["b"],
                             "seed": i["seed"], "failed_resamples": i["n_failed"],
                             "status": i["status"], "reason": i["reason"]})
        for key in ("calibration_in_the_large", "calibration_intercept", "calibration_slope"):
            e = ext["calibration_fit"][key]
            ext_rows.append({**run, "cohort": cohort, "data_kind": "actual", "statistic": key,
                             "estimate": e["value"], "lower": e["lower"], "upper": e["upper"],
                             "level": e["level"], "method": e["method"], "status": e["status"],
                             "reason": e["reason"], "n_used": ext["calibration_fit"]["n_used"],
                             "n_excluded_endpoint": ext["calibration_fit"]["n_excluded_endpoint"]})
        for key in ("average_precision", "log_loss"):
            m = ext["extra"][key]
            ext_rows.append({**run, "cohort": cohort, "data_kind": "actual", "statistic": key,
                             "estimate": m.value, "status": m.status.value, "reason": m.reason,
                             "prevalence_baseline": ext["extra"]["prevalence_baseline"]})
    contrasts = analysis.get("contrasts")
    if contrasts and contrasts["status"] == "valid":
        for r in contrasts["rows"]:
            ext_rows.append({**run, "cohort": "Evaluation minus Reference", "data_kind": "actual",
                             "statistic": r["label"], "estimate": r["point"], "lower": r["lower"],
                             "upper": r["upper"], "level": r["level"], "method": r["method"],
                             "resamples": r["b"], "seed": r["seed"], "failed_resamples": r["n_failed"],
                             "status": r["status"], "reason": r["reason"]})
    elif contrasts:
        ext_rows.append({**run, "cohort": "Evaluation minus Reference", "data_kind": "actual",
                         "statistic": "differences", "status": "unavailable", "reason": contrasts["reason"]})
    if stress:
        for side, kind in (("original", "original"), ("distorted", "simulated (artificial)")):
            block = stress["extended"][side]
            for key in ("calibration_in_the_large", "calibration_intercept", "calibration_slope"):
                e = block["calibration_fit"][key]
                ext_rows.append({**run, "cohort": "Evaluation stress", "data_kind": kind, "a": stress["a"],
                                 "b": stress["b"], "statistic": key, "estimate": e["value"],
                                 "lower": e["lower"], "upper": e["upper"], "level": e["level"],
                                 "method": e["method"], "status": e["status"], "reason": e["reason"]})
            for key in ("average_precision", "log_loss"):
                m = block["extra"][key]
                ext_rows.append({**run, "cohort": "Evaluation stress", "data_kind": kind, "a": stress["a"],
                                 "b": stress["b"], "statistic": key, "estimate": m.value,
                                 "status": m.status.value, "reason": m.reason})
    if ext_rows:
        files["extended_metrics.csv"] = _csv(
            lead + ["cohort", "data_kind", "a", "b", "statistic", "estimate", "lower", "upper", "level",
                    "method", "resamples", "seed", "failed_resamples", "n_used", "n_excluded_endpoint",
                    "prevalence_baseline", "status", "reason"], ext_rows)

    group_rows = []
    for table in analysis.get("subgroups") or []:
        base = {**run, "variable": settings.get("subgroup"), "cohort": table["cohort"]}
        if not table["rows"]:
            group_rows.append({**base, "status": table["status"], "reason": table["reason"]})
        if looks_like_identifier(r["n"] for r in table["rows"]):
            group_rows.append({**base, "status": "unavailable", "reason": OMITTED})
            continue
        for r in table["rows"]:
            for name in ("prevalence", "mean_predicted_risk", "brier", "auroc"):
                group_rows.append(_metric(
                    {**base, "group": r["group"], "group_n": r["n"], "events": r["events"],
                     "nonevents": r["nonevents"], "warnings": "; ".join(r["warnings"])}, r[name]))
    if group_rows:
        files["subgroup_metrics.csv"] = _csv(
            lead + ["variable", "cohort", "group", "group_n", "events", "nonevents", "metric",
                    "value", "status", "reason", "warnings"], group_rows)

    shift = analysis.get("shift")
    if shift:
        numeric_rows = []
        for item in [shift["prediction"], *shift["numeric"]]:
            for side in ("reference", "evaluation"):
                numeric_rows.append({**run, "feature": item["feature"], "cohort": side,
                                     "ks": item["ks"], "wasserstein": item.get("wasserstein"), "status": item["status"],
                                     "reason": item["reason"], **(item[side] or {})})
        files["numeric_shift.csv"] = _csv(
            lead + ["feature", "cohort", "ks", "wasserstein", "status", "reason", "n_total", "n_valid", "n_missing",
                    "n_nonfinite", "missing_rate", "mean", "q25", "median", "q75", "min", "max"],
            numeric_rows)
        category_rows = []
        for item in shift["categorical"]:
            base = {**run, "feature": item["feature"], "tvd": item["tvd"], "jsd": item.get("jsd"), "status": item["status"],
                    "reason": item["reason"],
                    "reference_n": item["reference"]["n_total"],
                    "evaluation_n": item["evaluation"]["n_total"],
                    "reference_missing_rate": item["reference"]["missing_rate"],
                    "evaluation_missing_rate": item["evaluation"]["missing_rate"]}
            if any(looks_like_identifier(c[key] for c in item["categories"] if c[key])
                   for key in ("reference_count", "evaluation_count")):
                category_rows.append({**base, "reason": OMITTED})
            else:
                category_rows += [{**base, **c} for c in item["categories"]] or [base]
        files["categorical_shift.csv"] = _csv(
            lead + ["feature", "category", "reference_count", "reference_proportion",
                    "evaluation_count", "evaluation_proportion", "tvd", "jsd", "reference_n",
                    "evaluation_n", "reference_missing_rate", "evaluation_missing_rate",
                    "status", "reason"], category_rows)

    notes = [{**run, "kind": "finding", **f} for f in analysis.get("findings", [])]
    for part in analysis["cohorts"]:
        notes += [{**run, "kind": "warning", "code": "VALIDATION", "cohort": part["summary"]["cohort"],
                   "text": w} for w in part["summary"]["warnings"]]
    for table in analysis.get("subgroups") or []:
        notes += [{**run, "kind": "warning", "code": "SUBGROUP", "cohort": table["cohort"], "text": w}
                  for w in table["warnings"]]
    files["findings_and_warnings.csv"] = _csv(lead + ["kind", "code", "cohort", "text"], notes)

    manifest = [(k, v) for k, v in settings.items() if k not in run]
    for part in analysis["cohorts"]:
        s = part["summary"]
        for key in ("n_rows", "labeled", "has_probabilities", "outcome_column", "probability_column",
                    "positive_label", "negative_label", "event_definition"):
            manifest.append((f"{s['cohort']}.{key}", s[key]))
    if calibration:
        manifest += [("calibration.requested_bins", calibration["edges"]["requested_bins"]),
                     ("calibration.effective_bins", calibration["edges"]["effective_bins"]),
                     ("calibration.edge_source", calibration["source"])]
    manifest.append(("stress.included_simulated_results", bool(stress)))
    if stress:
        manifest += [("stress.a", stress["a"]), ("stress.b", stress["b"])]
    manifest += [(f"method.{k}", v) for k, v in METHODS.items()]
    files["settings_manifest.csv"] = _csv(
        lead + ["setting", "value"], [{**run, "setting": k, "value": v} for k, v in manifest])
    return files
