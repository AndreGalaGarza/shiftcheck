"""Self-contained aggregate HTML analysis report (approved enhancement P4-09).

Built from the same aggregate analysis object as the CSV exports: no row-level values,
predictions or identifiers. Every dynamic string is HTML-escaped. Figures are Plotly
HTML fragments (the Plotly library is loaded from a CDN when the file is viewed).
"""
from __future__ import annotations

from html import escape

from .categories import looks_like_identifier
from .plots import build_calibration_figure, build_pr_figure
from .exports import OMITTED

LIMITS = (
    "Research and education only; not clinical decision support. Intervals describe sampling "
    "variability and assume independent rows. Random held-out cohorts are not external or temporal "
    "validation. Artificial transformations and constructed cohorts are not observed drift. "
    "Similar mean risk and prevalence do not establish calibration. No pass/fail criteria are implied.")


def _t(rows: list[list], header: list[str]) -> str:
    head = "".join(f"<th>{escape(str(h))}</th>" for h in header)
    body = "".join("<tr>" + "".join(f"<td>{escape(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def _ci(i) -> str:
    if i is None:
        return "N/A"
    return (f"{i['lower']:.4f} to {i['upper']:.4f}" if i["status"] == "valid" else f"N/A — {i['reason']}")


def _val(m) -> str:
    return m.display_text(4)


def build_html_report(analysis: dict, settings: dict) -> bytes:
    parts: list[str] = []
    h = lambda text, level=2: parts.append(f"<h{level}>{escape(text)}</h{level}>")
    p = lambda text: parts.append(f"<p>{escape(text)}</p>")
    fig = lambda f: parts.append(f.to_html(full_html=False, include_plotlyjs=False))
    h("SHIFTCheck analysis report", 1)
    p(f"Run {settings['run_id']} at {settings['run_utc']} · mode: {settings['mode']} · scenario: {settings['scenario']}")
    p(LIMITS)
    h("Configuration")
    cfg = [[k, v] for k, v in settings.items() if k not in ("run_id", "run_utc") and v not in (None, "")]
    parts.append(_t(cfg, ["Setting", "Value"]))
    if analysis.get("calibration"):
        e = analysis["calibration"]["edges"]
        p(f"Calibration bins: requested {e['requested_bins']}, effective {e['effective_bins']}; edges from "
          f"{analysis['calibration']['source']}.")
    h("Cohorts and performance")
    for part in analysis["cohorts"]:
        s, m, ext = part["summary"], part["metrics"], part.get("extended")
        h(f"{s['cohort']} cohort", 3)
        p(f"{s['n_rows']} rows · event definition: {s['event_definition'] or 'no outcome (unlabeled)'}")
        rows = [["Events", _val(m.n_events), ""], ["Observed prevalence", _val(m.prevalence),
                 _ci(ext["intervals"]["prevalence"]) if ext else "N/A"],
                ["Mean predicted risk", _val(m.mean_predicted_risk), ""],
                ["Brier score", _val(m.brier), _ci(ext["intervals"]["brier"]) if ext else "N/A"],
                ["AUROC", _val(m.auroc), _ci(ext["intervals"]["auroc"]) if ext else "N/A"]]
        if ext:
            rows += [["Average precision", _val(ext["extra"]["average_precision"]), ""],
                     ["Log-loss", _val(ext["extra"]["log_loss"]), ""]]
            for key, label in (("calibration_in_the_large", "Calibration-in-the-large (ideal 0)"),
                               ("calibration_intercept", "Calibration intercept (ideal 0)"),
                               ("calibration_slope", "Calibration slope (ideal 1)")):
                f = ext["calibration_fit"][key]
                rows.append([label, f"{f['value']:.4f}" if f["status"] == "valid" else f"N/A — {f['reason']}", _ci(f)])
        parts.append(_t(rows, ["Statistic", "Estimate", "95% interval"]))
        if ext:
            b = ext["bootstrap"]
            p(f"AUROC and Brier: percentile bootstrap, {b['b']} resamples, seed {b['seed']}. Prevalence: Wilson. "
              "Calibration regression: Wald.")
            curve = ext["extra"]["pr_curve"]
            if curve:
                ap = ext["extra"]["average_precision"]
                fig(build_pr_figure(curve, ap.value if ap.is_valid else None, cohort=s["cohort"]))
    c = analysis.get("contrasts")
    if c and c["status"] == "valid":
        h("Reference versus evaluation differences")
        parts.append(_t([[r["label"], "N/A" if r["point"] is None else f"{r['point']:+.4f}", _ci(r)]
                         for r in c["rows"]], ["Difference", "Estimate", "95% interval"]))
        p(c["note"])
    elif c:
        p(f"Difference intervals unavailable: {c['reason']}.")
    cal = analysis.get("calibration")
    if cal:
        h("Calibration")
        for t in cal["tables"]:
            if t["status"] != "valid":
                p(f"{t['cohort']}: calibration unavailable — {t['reason']}")
                continue
            parts.append(_t([[r["interval"], r["n"], r["events"],
                              f"{r['mean_predicted']:.4f}" if r["n"] else "N/A",
                              f"{r['observed_rate']:.4f}" if r["n"] else "N/A",
                              f"{r['rate_lower']:.4f} to {r['rate_upper']:.4f}" if r.get("rate_lower") is not None else "N/A"]
                             for r in t["bins"]], [t["cohort"] + " bin", "n", "Events", "Mean predicted",
                                                   "Observed rate", "95% Wilson"]))
        fig(build_calibration_figure(cal["tables"]))
    stress = analysis.get("stress")
    if stress:
        h("ARTIFICIAL PROBABILITY TRANSFORMATION")
        p(f"Simulated: a = {stress['a']:g}, b = {stress['b']:g}. Not observed drift; outcomes and reference unchanged.")
        rows = [[lbl, _val(getattr(stress["original"], a)), _val(getattr(stress["distorted"], a))]
                for lbl, a in (("AUROC", "auroc"), ("Brier score", "brier"), ("Mean predicted risk", "mean_predicted_risk"))]
        ext = stress.get("extended")
        if ext:
            for key, lbl in (("calibration_in_the_large", "Calibration-in-the-large"), ("calibration_slope", "Calibration slope")):
                rows.append([lbl] + [f"{ext[s]['calibration_fit'][key]['value']:.4f}" if ext[s]["calibration_fit"][key]["status"] == "valid"
                                     else "N/A" for s in ("original", "distorted")])
            rows.append(["Log-loss"] + [_val(ext[s]["extra"]["log_loss"]) for s in ("original", "distorted")])
        parts.append(_t(rows, ["Statistic", "Original", "Artificial"]))
    groups = analysis.get("subgroups") or []
    if groups:
        h(f"Subgroups: {settings.get('subgroup')}")
        for t in groups:
            if t["status"] != "valid":
                p(f"{t['cohort']}: unavailable — {t['reason']}")
            elif looks_like_identifier(r["n"] for r in t["rows"]):
                p(f"{t['cohort']}: {OMITTED}")
            else:
                parts.append(_t([[r["group"], r["n"], r["events"], _val(r["prevalence"]), _val(r["brier"]), _val(r["auroc"]),
                                  "; ".join(r["warnings"])] for r in t["rows"]],
                                [t["cohort"] + " group", "n", "Events", "Prevalence", "Brier", "AUROC", "Warnings"]))
    shift = analysis.get("shift")
    if shift:
        h("Distribution shift (descriptive; not significance tests)")
        rows = [[i["feature"], f"{i['ks']:.4f}" if i["status"] == "valid" else f"N/A — {i['reason']}"]
                for i in [shift["prediction"], *shift["numeric"]]]
        parts.append(_t(rows, ["Numeric feature", "KS statistic"]))
        if shift["categorical"]:
            parts.append(_t([[i["feature"], f"{i['tvd']:.4f}" if i["status"] == "valid" else f"N/A — {i['reason']}"]
                             for i in shift["categorical"]], ["Categorical feature", "TVD"]))
    h("Findings")
    parts.append("<ul>" + "".join(f"<li>{escape(f['text'])}</li>" for f in analysis["findings"]) + "</ul>")
    style = ("body{font-family:system-ui,sans-serif;max-width:960px;margin:2rem auto;padding:0 1rem;color:#1d2330}"
             "table{border-collapse:collapse;margin:.6rem 0}td,th{border:1px solid #c9ced8;padding:.25rem .55rem;"
             "text-align:left;font-size:.9rem}th{background:#eef1f6}h1{font-size:1.5rem}")
    doc = ("<!doctype html><html lang='en'><head><meta charset='utf-8'><title>SHIFTCheck report</title>"
           "<script src='https://cdn.plot.ly/plotly-3.0.0.min.js' charset='utf-8'></script>"
           f"<style>{style}</style></head><body>" + "\n".join(parts) + "</body></html>")
    return doc.encode("utf-8")
