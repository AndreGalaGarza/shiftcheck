"""Streamlit rendering of the supporting result tabs (no calculations here)."""
import pandas as pd
import streamlit as st

from shiftcheck.exports import export_aggregate_tables
from shiftcheck.plots import build_category_figure, build_histogram_figure, build_subgroup_figure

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
               "KS": _fmt(item["ks"]) if item["status"] == "valid" else f"N/A — {item['reason']}"}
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
    st.caption("Missing and non-finite values are excluded from KS and counted above.")
    categorical = shift["categorical"]
    if categorical:
        st.markdown("**Categorical features (total variation distance; Missing is a category)**")
        st.dataframe(pd.DataFrame([
            {"Feature": c["feature"],
             "TVD": _fmt(c["tvd"]) if c["status"] == "valid" else f"N/A — {c['reason']}",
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
    for name, data in export_aggregate_tables(res, res["settings"]).items():
        st.download_button(f"Download {name}", data, file_name=f"shiftcheck_{run}_{name}",
                           mime="text/csv", key=f"dl_{run}_{name}", on_click="ignore")
