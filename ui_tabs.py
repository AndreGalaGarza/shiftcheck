"""Streamlit rendering of the supporting result tabs (no calculations here)."""
import pandas as pd
import streamlit as st

from shiftcheck.exports import export_aggregate_tables
from shiftcheck.report import build_html_report
from shiftcheck.plots import (build_category_figure, build_histogram_figure, build_pr_figure,
                              build_subgroup_figure)

CHART_LEVELS = 15
PLOT_CATEGORIES = 30


def _fmt(value, digits=4):
    return "N/A" if value is None else f"{value:.{digits}f}"


def _missing(side) -> str:
    if side["missing_rate"] is None:
        return "N/A"
    return f"{side['n_missing']} ({side['missing_rate']:.2%})"


def show_subgroups(res) -> None:
    if not res["subgroups"]:
        st.info("No subgroup variable selected. Choose one in the setup controls and run again.")
        return
    run_id = res["settings"]["run_id"]
    st.caption(f"Subgroup variable: {res['subgroup']}. Every level is retained, including "
               "Unknown/Missing. Warnings (n < 30, events < 5 or nonevents < 5) are heuristic.")
    valid = [t for t in res["subgroups"] if t["status"] == "valid"]
    for table in res["subgroups"]:
        st.markdown(f"**{table['cohort']}**")
        if table["status"] != "valid":
            st.info(f"Subgroup performance unavailable: {table['reason']}.")
            continue
        for warning in table["warnings"]:
            st.warning(warning)
        flagged = sum(bool(r["warnings"]) for r in table["rows"])
        if flagged:
            st.warning(f"{table['cohort']}: {flagged} subgroup(s) have small sample or outcome counts.")
        rows = [{"Group": r["group"], "n": r["n"], "Events": r["events"], "Non-events": r["nonevents"],
                 "Prevalence": r["prevalence"].display_text(4),
                 "Mean predicted": r["mean_predicted_risk"].display_text(4),
                 "Brier": r["brier"].display_text(4), "AUROC": r["auroc"].display_text(4),
                 "Warnings": "; ".join(r["warnings"])} for r in table["rows"]]
        st.dataframe(pd.DataFrame(rows).set_index("Group"), width="stretch")
        st.caption(f"Group counts sum to {sum(r['n'] for r in table['rows'])} of {table['n']} rows.")
    if valid:
        totals = {}
        for table in valid:
            for r in table["rows"]:
                totals[r["group"]] = totals.get(r["group"], 0) + r["n"]
        levels = st.multiselect(
            "Levels shown in the chart (tables above stay complete)", list(totals),
            default=sorted(totals, key=lambda k: -totals[k])[:CHART_LEVELS], key=f"levels_{run_id}")
        if levels:
            ordered = [level for level in totals if level in levels]  # table order
            st.plotly_chart(build_subgroup_figure(valid, ordered), width="stretch",
                            key="subgroup_chart")


def show_shift(res) -> None:
    shift = res["shift"]
    if shift is None:
        st.info("Distribution shift needs two cohorts; a standalone evaluation has none.")
        return
    st.caption("Descriptive differences between reference and evaluation. KS and TVD are not "
               "significance tests and do not establish harm, cause or deployment suitability.")
    numeric = [shift["prediction"], *shift["numeric"]]
    rows = []
    for item in numeric:
        row = {"Feature": item["feature"],
               "KS": _fmt(item["ks"]) if item["status"] == "valid" else f"N/A — {item['reason']}",
               "Wasserstein (feature units)": _fmt(item.get("wasserstein"), 4) if item["status"] == "valid" else "N/A"}
        for side, tag in (("reference", "Ref"), ("evaluation", "Eval")):
            d = item[side]
            row[f"{tag} used / total"] = "N/A" if d is None else f"{d['n_valid']} / {d['n_total']}"
            row[f"{tag} missing"] = "N/A" if d is None else f"{d['n_missing']} ({d['missing_rate']:.2%})"
            row[f"{tag} non-finite"] = "N/A" if d is None else str(d["n_nonfinite"])
            for stat in ("mean", "q25", "median", "q75"):
                row[f"{tag} {stat}"] = "N/A" if d is None else _fmt(d[stat])
        rows.append(row)
    st.markdown("**Numeric features and predicted probability (KS statistic)**")
    st.dataframe(pd.DataFrame(rows).set_index("Feature"), width="stretch")
    st.caption("Missing and non-finite values are excluded from KS and Wasserstein and counted above. "
               "Wasserstein is the average distance mass must move, in the feature's own units; "
               "Jensen–Shannon (0 to 1) complements TVD. Descriptive effect sizes, no thresholds.")
    categorical = shift["categorical"]
    if categorical:
        st.markdown("**Categorical features (total variation distance; Missing is a category)**")
        st.dataframe(pd.DataFrame([
            {"Feature": c["feature"],
             "TVD": _fmt(c["tvd"]) if c["status"] == "valid" else f"N/A — {c['reason']}",
             "Jensen–Shannon (base 2)": _fmt(c.get("jsd")) if c["status"] == "valid" else "N/A",
             "Ref n": c["reference"]["n_total"], "Ref missing": _missing(c["reference"]),
             "Eval n": c["evaluation"]["n_total"], "Eval missing": _missing(c["evaluation"]),
             "Categories": len(c["categories"])} for c in categorical]).set_index("Feature"),
            width="stretch")
    plottable = {i["feature"]: i for i in [*numeric, *categorical] if i["status"] == "valid" and (i["type"] == "categorical" or i["histogram"])}
    if not plottable:
        st.info("No feature has a defined comparison to plot.")
        return
    name = st.selectbox("Feature to plot", list(plottable), key=f"plot_{res['settings']['run_id']}")
    item = plottable[name]
    if item["type"] == "numeric":
        st.plotly_chart(build_histogram_figure(item), width="stretch", key="shift_histogram")
        st.caption("Histogram aggregated into shared bins from all finite values (no sampling).")
    else:
        st.plotly_chart(build_category_figure(item, PLOT_CATEGORIES), width="stretch",
                        key="shift_categories")
        if len(item["categories"]) > PLOT_CATEGORIES:
            st.caption(f"Chart shows the {PLOT_CATEGORIES} largest of {len(item['categories'])} "
                       "categories; the statistic and table use all of them.")
        st.dataframe(pd.DataFrame(item["categories"]).set_index("category"), width="stretch")


def show_downloads(res) -> None:
    st.markdown("**Aggregate CSV downloads**")
    st.caption("Aggregates, settings and findings only: no rows, predictions or IDs. Category "
               "labels from your file appear as text, so check them before sharing.")
    for finding in res["findings"]:
        st.text(f"• {finding['text']}")
    run = res["settings"]["run_id"]
    st.download_button("Download analysis report (HTML)", build_html_report(res, res["settings"]),
                       file_name=f"shiftcheck_{run}_report.html", mime="text/html", key=f"dl_{run}_report",
                       on_click="ignore")
    for name, data in export_aggregate_tables(res, res["settings"]).items():
        st.download_button(f"Download {name}", data, file_name=f"shiftcheck_{run}_{name}",
                           mime="text/csv", key=f"dl_{run}_{name}", on_click="ignore")


def _ci_text(item, digits=4) -> str:
    if item is None:
        return "N/A"
    if item["status"] != "valid":
        return f"N/A — {item['reason']}"
    return f"{item['lower']:.{digits}f} to {item['upper']:.{digits}f}"


def _fit_rows(fit: dict) -> list[dict]:
    labels = {"calibration_in_the_large": "Calibration-in-the-large (ideal 0)",
              "calibration_intercept": "Calibration intercept, joint fit (ideal 0)",
              "calibration_slope": "Calibration slope (ideal 1)"}
    rows = []
    for key, label in labels.items():
        e = fit[key]
        rows.append({"Statistic": label,
                     "Estimate": f"{e['value']:.4f}" if e["status"] == "valid" else f"N/A — {e['reason']}",
                     "95% CI (Wald)": _ci_text(e)})
    return rows


def show_extended(part) -> None:
    """Uncertainty-aware summary for one cohort (labeled cohorts with probabilities)."""
    ext = part.get("extended")
    if ext is None:
        return
    name, m = part["summary"]["cohort"], part["metrics"]
    st.markdown(f"**{name}: uncertainty and extended statistics**")
    boot = ext["bootstrap"]
    n_events = m.n_events.value if m.n_events.is_valid else None
    if n_events is not None and n_events < 50:
        st.warning(f"Only {int(n_events)} events: in the project's simulation study the AUROC bootstrap "
                   "interval undercovered when events were few (below about 50), so treat intervals as optimistic.")
    rows = [("AUROC", m.auroc.display_text(4), _ci_text(ext["intervals"]["auroc"])),
            ("Brier score", m.brier.display_text(4), _ci_text(ext["intervals"]["brier"])),
            ("Observed prevalence", m.prevalence.display_text(4), _ci_text(ext["intervals"]["prevalence"])),
            ("Average precision", ext["extra"]["average_precision"].display_text(4), "—"),
            ("Log-loss", ext["extra"]["log_loss"].display_text(4), "—")]
    st.dataframe(pd.DataFrame(rows, columns=["Statistic", "Estimate", "95% interval"]).set_index("Statistic"),
                 width="stretch")
    st.caption(f"AUROC and Brier: percentile bootstrap of rows, {boot['b']} resamples, seed {boot['seed']}, "
               f"{boot['n_failed_auroc']} resample(s) without both classes; assumes independent rows. "
               "Prevalence: Wilson score interval. Average precision is read against the prevalence "
               "baseline below (a random ranking scores about the prevalence).")
    fit = ext["calibration_fit"]
    st.dataframe(pd.DataFrame(_fit_rows(fit)).set_index("Statistic"), width="stretch")
    st.caption(f"Logistic recalibration on log-odds of the predicted probability (n = {fit['n_used']}; "
               f"{fit['n_excluded_endpoint']} prediction(s) of exactly 0 or 1 excluded because their log-odds "
               "are infinite). Calibration-in-the-large fixes the slope at 1; the joint intercept is not "
               "the same quantity and is read together with the slope. Slope below 1 means predictions "
               "are more extreme than outcomes support. These are descriptive estimates, not pass/fail criteria.")
    curve = ext["extra"]["pr_curve"]
    if curve:
        ap = ext["extra"]["average_precision"]
        st.plotly_chart(build_pr_figure(curve, ap.value if ap.is_valid else None, cohort=name),
                        width="stretch", key=f"pr_{name}")
    else:
        st.info(f"Precision-recall curve not shown: {ext['extra']['average_precision'].reason}.")


def show_contrasts(res) -> None:
    c = res.get("contrasts")
    if c is None:
        return
    st.markdown("**Reference versus evaluation: bootstrap differences**")
    if c["status"] != "valid":
        st.info(f"Difference intervals unavailable: {c['reason']}.")
        return
    rows = [{"Difference": r["label"],
             "Estimate": "N/A" if r["point"] is None else f"{r['point']:+.4f}",
             "95% interval": _ci_text(r)} for r in c["rows"]]
    st.dataframe(pd.DataFrame(rows).set_index("Difference"), width="stretch")
    st.caption(c["note"] + " Descriptive only: an interval including 0 is not evidence of equal "
               "performance, and intervals are not drift tests.")


def show_stress_extended(stress) -> None:
    ext = stress.get("extended")
    if not ext:
        return
    st.markdown("**ARTIFICIAL: calibration regression, average precision and log-loss**")
    rows = []
    for key, label in (("calibration_in_the_large", "Calibration-in-the-large"),
                       ("calibration_intercept", "Calibration intercept"),
                       ("calibration_slope", "Calibration slope")):
        row = {"Statistic": label}
        for side, tag in (("original", "Original"), ("distorted", "Artificial")):
            e = ext[side]["calibration_fit"][key]
            row[tag] = f"{e['value']:.4f}" if e["status"] == "valid" else f"N/A — {e['reason']}"
        rows.append(row)
    for key, label in (("average_precision", "Average precision"), ("log_loss", "Log-loss")):
        rows.append({"Statistic": label, "Original": ext["original"]["extra"][key].display_text(4),
                     "Artificial": ext["distorted"]["extra"][key].display_text(4)})
    st.dataframe(pd.DataFrame(rows).set_index("Statistic"), width="stretch")
    st.caption("A strictly increasing transformation leaves the ranking (AUROC, average precision) "
               "unchanged up to ties but changes calibration-in-the-large and slope and the log-loss. "
               "Simulated values only; they are not observed drift.")
