"""SHIFTCheck Streamlit entry point (UI only; calculations live in ``shiftcheck/``).

Run with:  streamlit run app.py

Three modes (bundled demonstration, standalone labeled upload, two-dataset
comparison) share one validation and analysis path. Uploaded data and results
live only in this browser session's ``st.session_state``; only bundled demo
files are cached, nothing is logged or written to disk, and no row-level data
is stored in the results.
"""

import hashlib

import pandas as pd
import streamlit as st

from shiftcheck import demo
from shiftcheck import __version__
from shiftcheck.analysis import analyze, run_metadata
from shiftcheck.categories import looks_like_identifier
from shiftcheck.plots import build_roc_figure, build_calibration_figure
from shiftcheck.session import fingerprint, current_result
from shiftcheck.shift_compat import feature_compatibility, id_overlap
from ui_tabs import show_extended, show_contrasts, show_stress_extended, show_downloads, show_shift, show_subgroups
from shiftcheck.validation import (
    CohortMapping,
    ValidationError,
    check_cross_cohort,
    read_uploaded_csv,
    validate_cohort,
)

PRIVACY_WARNING = (
    "**For public or synthetic data only.** Do not upload identifiable, sensitive, "
    "or confidential clinical records. This is a research/education tool, not a "
    "clinical decision support system."
)
HOSTING_NOTE = (
    "If this app is publicly hosted, it runs in a third-party environment. Session "
    "storage is not guaranteed to be secret or to be deleted immediately."
)

MODES = ["Built-in demonstration", "Standalone labeled upload", "Two-dataset comparison"]
DEMO = MODES[0]
STANDALONE = MODES[1]
COMPARISON = MODES[2]

UNLABELED = "(no outcome column — fully unlabeled)"
SELECT = "(select…)"
NOT_DECLARED = "(not declared)"
NO_PROB = "(no probability column — features only)"
RESULT_KEY = "standalone_result"
COMPARISON_KEY = "comparison_result"
DEMO_KEY = "demo_result"
RESULT_KEYS = {DEMO: DEMO_KEY, "Standalone labeled upload": RESULT_KEY,
               "Two-dataset comparison": COMPARISON_KEY}
TABS = ["Performance", "Calibration", "Subgroups", "Distribution Shift",
        "Stress Testing", "Downloads"]
MAX_LABEL_OPTIONS = 50
NO_ID = "(no ID column)"
NO_SUBGROUP = "(none)"

# Tiny synthetic example with hand-checkable values: Brier 0.225, AUROC 0.75.
EXAMPLE_NAME = "synthetic_example.csv"
EXAMPLE_CSV = b"id,outcome,predicted_probability\n1,0,0.1\n2,1,0.8\n3,1,0.4\n4,0,0.7\n"


def _load_source(prefix: str = "", label: str = "Upload a CSV file", allow_example: bool = True):
    """Return ``(DataFrame, source_id)`` or ``(None, None)``; errors shown at the uploader."""
    upload = st.file_uploader(
        f"{label} (≤ 25 MB, ≤ 100,000 rows)", type=["csv"], key=f"{prefix}upload"
    )
    use_example = (
        st.checkbox("Use the built-in synthetic example (4 rows)", key="use_example")
        if allow_example
        else False
    )
    if upload is not None:
        data, name = upload.getvalue(), upload.name
        if use_example:
            st.caption("An uploaded file is present, so it is used instead of the example.")
    elif use_example:
        data, name = EXAMPLE_CSV, EXAMPLE_NAME
    else:
        return None, None
    try:
        df = read_uploaded_csv(data, name)
    except ValidationError as exc:
        st.error(f"Upload rejected: {exc}")
        return None, None
    return df, hashlib.sha256(data).hexdigest()


def _label_choices(series: pd.Series) -> list:
    values = [v for v in pd.unique(series.dropna()) if str(v).strip() != ""]
    values = [v.item() if hasattr(v, "item") else v for v in values]
    return sorted(values, key=str)[:MAX_LABEL_OPTIONS]


def _is_numeric_01(series: pd.Series) -> bool:
    if pd.api.types.is_bool_dtype(series) or not pd.api.types.is_numeric_dtype(series):
        return False
    return set(series.dropna().unique().tolist()) <= {0, 1}


def _pick_label(prompt: str, key: str, choices: list, placeholder: str):
    shown = [placeholder] + [str(c) for c in choices]
    picked = st.selectbox(prompt, shown, key=key)
    return None if picked == placeholder else choices[shown.index(picked) - 1]


def _mapping_controls(df: pd.DataFrame, prefix: str = "", role: str = "standalone"):
    """Per-cohort mapping widgets; returns ``(CohortMapping, problem_or_None)``.

    ``role``: ``standalone`` (unlabeled allowed, default choice), ``reference``
    (must be labeled) or ``evaluation`` (labeled or *explicitly* unlabeled;
    probabilities may be omitted only by an explicit "features only" choice).
    Nothing is defaulted for the two-cohort roles, so no label is guessed.
    """
    cols = list(df.columns)
    problem = None
    st.caption("Predicted probabilities must be the probability of the positive event you map here.")
    if role == "standalone":
        outcome = st.selectbox("Outcome column", [UNLABELED] + cols, key=f"{prefix}outcome_col")
    elif role == "reference":
        outcome = st.selectbox("Outcome column (required)", [SELECT] + cols, key=f"{prefix}outcome_col")
    else:
        outcome = st.selectbox(
            "Outcome column", [SELECT, UNLABELED] + cols, key=f"{prefix}outcome_col"
        )
    if role == "evaluation":
        prob = st.selectbox(
            "Predicted-probability column", [SELECT, NO_PROB] + cols, key=f"{prefix}prob_col"
        )
        if outcome == SELECT:
            problem = "Evaluation cohort: choose an outcome column or declare it fully unlabeled."
        elif prob == SELECT:
            problem = (
                "Evaluation cohort: choose a predicted-probability column, or explicitly "
                "choose 'features only' when no probabilities exist."
            )
        pc = None if prob in (SELECT, NO_PROB) else prob
    else:
        prob = st.selectbox("Predicted-probability column", [SELECT] + cols, key=f"{prefix}prob_col")
        pc = None if prob == SELECT else prob
        if role == "reference" and outcome == SELECT:
            problem = "Reference cohort: an outcome column is required (the reference must be labeled)."
    oc = None if outcome in (UNLABELED, SELECT) else outcome
    pos = neg = None
    if oc is None:
        if outcome == UNLABELED:
            st.caption(
                "Fully unlabeled: only mean predicted risk can be computed."
                if role == "standalone"
                else "Fully unlabeled: no outcome metrics are computed; outcomes are never inferred."
            )
    elif _is_numeric_01(df[oc]):
        st.caption("Numeric 0/1 outcome: 1 is the event.")
    else:
        choices = _label_choices(df[oc])
        pos = _pick_label("Positive-event label (required)", f"{prefix}pos_{oc}", choices, SELECT)
        neg = _pick_label(
            "Negative label (optional)", f"{prefix}neg_{oc}", choices, NOT_DECLARED
        )
    mapping = CohortMapping(
        outcome_column=oc, probability_column=pc, positive_label=pos, negative_label=neg
    )
    return mapping, problem


def _id_control(df, prefix, mapping):
    mapped = {mapping.outcome_column, mapping.probability_column}
    chosen = st.selectbox("Optional ID column (summary only)",
                          [NO_ID] + [c for c in df.columns if c not in mapped],
                          key=f"{prefix}id_col")
    return None if chosen == NO_ID else chosen


def _feature_controls(ref_df, ev_df, ref_map, ev_map, ref_idc, ev_idc, source_key):
    excluded = {c for c in (ref_map.outcome_column, ref_map.probability_column, ref_idc,
                            ev_map.outcome_column, ev_map.probability_column, ev_idc) if c is not None}
    st.subheader("Shift features")
    st.caption("Only same-named compatible features are available; rename differing headers upstream. Mapped outcomes, probabilities and IDs are excluded.")
    aliases = st.multiselect("Additional ID/outcome/prediction aliases to exclude",
                             [c for c in ref_df.columns if c in ev_df.columns and c not in excluded],
                             key=f"excluded_aliases_{source_key}")
    excluded.update(aliases)
    shared = [c for c in ref_df.columns if c in ev_df.columns and c not in excluded]
    declarations = {}
    for name in shared:
        key = hashlib.sha256((source_key + name).encode()).hexdigest()
        kind = st.selectbox(f"Type of {name}", ["auto", "numeric", "categorical"], key=f"feature_type_{key}")
        if kind != "auto":
            declarations[name] = kind
    report = feature_compatibility(ref_df, ev_df, excluded=excluded, type_overrides=declarations)
    for name, why in report["incompatible"].items():
        st.warning(f"{name}: {why}")
    if report["reference_only"] or report["evaluation_only"]:
        st.caption("Some feature names occur in only one cohort; rename upstream to compare them.")
    options = list(report["compatible"])
    id_like = [c for c in options if report["compatible"][c] == "categorical" and any(
        looks_like_identifier(f[c].value_counts()) for f in (ref_df, ev_df))]
    if id_like:
        st.caption(f"Not preselected because they look like identifiers: {', '.join(id_like)}.")
    selected = st.multiselect("Features to compare", options,
                              default=[c for c in options if c not in id_like],
                              format_func=lambda c: f"{c} ({report['compatible'][c]})",
                              key=f"shift_features_{source_key}")
    return selected, declarations, report, tuple(aliases)


def _show_id_summary(summary):
    for label, key in (("Reference", "reference"), ("Evaluation", "evaluation")):
        item = summary[key]
        if item is not None:
            st.caption(f"{label} IDs: {item['missing']:,} missing, {item['distinct']:,} distinct, {item['duplicate_rows']:,} duplicate rows; all rows retained.")
            if item["duplicate_rows"]:
                st.warning(f"{label} has repeated IDs; no rows were removed.")
    if summary["shared_distinct"] is not None:
        st.caption(f"Distinct IDs present in both files: {summary['shared_distinct']:,}.")
        if summary["shared_distinct"]:
            st.warning("Overlapping IDs are interpretable only if both files use the same ID scheme; no rows were removed.")
    st.caption(summary["note"])


def _subgroup_control(frames, excluded, key, options=None, default=0):
    """Choose at most one subgroup variable; numeric codes need explicit consent."""
    if options is None:
        options = [c for c in frames[0].columns
                   if c not in excluded and all(c in f.columns for f in frames)]
    chosen = st.selectbox("Subgroup variable (one categorical column)", [NO_SUBGROUP] + list(options),
                          index=default, key=key)
    if chosen == NO_SUBGROUP:
        return None
    numeric = any(pd.api.types.is_numeric_dtype(f[chosen]) and not pd.api.types.is_bool_dtype(f[chosen])
                  for f in frames)
    if numeric and not st.checkbox(
            f"Treat numeric column {chosen} as categorical codes (never binned automatically)",
            key=f"{key}_numeric_{chosen}"):
        st.info("Subgroup analysis is off until the numeric column is declared categorical.")
        return None
    return chosen


def _mapping_signature(mapping):
    return {"outcome": mapping.outcome_column, "probability": mapping.probability_column,
            "positive": repr(mapping.positive_label), "negative": repr(mapping.negative_label)}


def _count_text(r) -> str:
    return str(int(r.value)) if r.is_valid else r.display_text()


def _show_results(res: dict, title: str = "Performance") -> None:
    m, summary = res["metrics"], res["summary"]
    st.subheader(title)
    if summary["event_definition"]:
        st.caption(f"Event definition: {summary['event_definition']} · rows evaluated: {summary['n_rows']}")
    elif summary["has_probabilities"]:
        st.caption(f"Unlabeled cohort · rows evaluated: {summary['n_rows']}")
    else:
        st.caption(
            f"Unlabeled cohort without probabilities · rows retained: {summary['n_rows']}. "
            "No outcome or prediction metrics exist for this cohort."
        )
    for w in summary["warnings"]:
        st.warning(w)
    rows = [
        ("Observations (n)", _count_text(m.n)),
        ("Events", _count_text(m.n_events)),
        ("Non-events", _count_text(m.n_nonevents)),
        ("Observed prevalence", m.prevalence.display_text()),
        ("Mean predicted risk", m.mean_predicted_risk.display_text()),
        ("Brier score", m.brier.display_text()),
        ("AUROC", m.auroc.display_text()),
    ]
    st.table(pd.DataFrame(rows, columns=["Metric", "Value"]).set_index("Metric"))
    st.caption(
        "Descriptive statistics for these rows only; lower Brier is better. They are not "
        "pass/fail criteria, and similar mean risk and prevalence do not by themselves "
        "imply good calibration."
    )
    # ROC is drawn only when defined (both outcome classes); otherwise say why.
    if m.roc is not None and m.auroc.is_valid:
        st.plotly_chart(build_roc_figure(m.roc, m.auroc.value), width="stretch",
                        key=f"roc_{summary['cohort']}")
    elif m.roc_reason:
        st.info(f"ROC curve not shown: {m.roc_reason}.")


def _show_calibration(calibration, metrics):
    st.subheader("Calibration")
    edges = calibration["edges"]
    st.caption(f"Edges from {calibration['source']}; requested bins {edges['requested_bins']}, effective bins {edges['effective_bins']}. Equal cut values enter the upper bin; the final interval includes 1.")
    if edges["effective_bins"] < edges["requested_bins"]:
        st.warning("Tied or repeated reference quantiles reduced the effective bin count.")
    for table in calibration["tables"]:
        st.markdown(f"**{table['cohort']}**")
        if table["status"] != "valid":
            st.info(f"Calibration unavailable: {table['reason']}.")
            continue
        total = sum(row["n"] for row in table["bins"])
        if total != table["n"]:
            st.error("Calibration bin counts do not reconcile; no diagram is shown.")
            return
        rows = [{"Bin": r["bin"], "Interval": r["interval"], "n": r["n"], "Events": r["events"],
                 "Mean predicted": f"{r['mean_predicted']:.4f}" if r["n"] else "N/A — empty bin",
                 "Observed rate": f"{r['observed_rate']:.4f}" if r["n"] else "N/A — empty bin",
                 "95% Wilson interval": (f"{r['rate_lower']:.4f} to {r['rate_upper']:.4f}"
                                         if r.get("rate_lower") is not None else "N/A")}
                for r in table["bins"]]
        st.dataframe(pd.DataFrame(rows).set_index("Bin"), width="stretch")
        st.caption(f"Bin counts sum to {total} of {table['n']} observations; {sum(r['n'] == 0 for r in table['bins'])} empty bin(s).")
        m = metrics[table["cohort"]]
        st.caption(f"Overall mean predicted risk {m.mean_predicted_risk.display_text()} vs observed prevalence {m.prevalence.display_text()}.")
    st.plotly_chart(build_calibration_figure(calibration["tables"]), width="stretch",
                    key="calibration_chart")
    st.caption("Both axes share one range, zoomed to the occupied bins (not necessarily 0–1).")
    st.caption("Binning and sample size affect interpretation. Similar overall mean risk and prevalence do not establish calibration across bins.")


def _stress_controls(prefix, enabled):
    st.subheader("Stress testing")
    st.markdown("**ARTIFICIAL PROBABILITY TRANSFORMATION**")
    st.caption("This simulated log-odds transformation is not observed temporal drift. Outcomes and the reference cohort remain unchanged.")
    if not enabled:
        st.info("Stress testing requires a labeled evaluation cohort with probabilities.")
        return None
    a = st.slider("Intercept shift a", -3.0, 3.0, 0.0, 0.1, key=f"{prefix}_a")
    b = st.slider("Positive scale b", 0.2, 3.0, 1.0, 0.1, key=f"{prefix}_b")
    return (a, b)


def _show_stress(stress):
    st.markdown("**ARTIFICIAL: original versus transformed probabilities**")
    original, distorted = stress["original"], stress["distorted"]
    st.caption(f"Settings: intercept shift a = {stress['a']:g}, scale b = {stress['b']:g}.")
    rows = []
    for name, attr in (("AUROC", "auroc"), ("Brier score", "brier"),
                       ("Mean predicted risk", "mean_predicted_risk")):
        before, after = getattr(original, attr), getattr(distorted, attr)
        delta = (f"{after.value - before.value:+.6f}" if before.is_valid and after.is_valid
                 else f"N/A — {before.reason or after.reason}")
        rows.append((name, before.display_text(6), after.display_text(6), delta))
    st.dataframe(pd.DataFrame(rows, columns=["Metric", "Original", "Artificial", "Change"])
                 .set_index("Metric"), width="stretch")
    if stress["auroc_changed"] or stress["ties_introduced"]:
        st.warning("AUROC changed and/or probabilities collapsed into ties after floating-point transformation; inspect numerical precision.")
    st.caption("Both versions use the original reference edges; distorted predictions are never used to re-bin.")
    for table in stress["tables"]:
        st.markdown(f"**{table['cohort']}**")
        rows = [{"Bin": r["bin"], "Interval": r["interval"], "n": r["n"], "Events": r["events"],
                 "Mean predicted": f"{r['mean_predicted']:.4f}" if r["n"] else "N/A — empty bin",
                 "Observed rate": f"{r['observed_rate']:.4f}" if r["n"] else "N/A — empty bin",
                 "95% Wilson interval": (f"{r['rate_lower']:.4f} to {r['rate_upper']:.4f}"
                                         if r.get("rate_lower") is not None else "N/A")}
                for r in table["bins"]]
        st.dataframe(pd.DataFrame(rows).set_index("Bin"), width="stretch")
    st.plotly_chart(build_calibration_figure(stress["tables"]), width="stretch",
                    key="stress_chart")


def _standalone() -> None:
    st.header("Standalone labeled evaluation")
    df, source_id = _load_source()
    if df is None:
        st.session_state.pop(RESULT_KEY, None)
        st.info("Upload a CSV or tick the synthetic example to begin.")
        return

    st.caption(f"{len(df):,} rows × {len(df.columns)} columns (first 5 rows shown, this session only)")
    st.dataframe(df.head(5), width="stretch")

    mapping, _ = _mapping_controls(df)
    idc = _id_control(df, "", mapping)
    cohort, error = None, None
    try:
        cohort = validate_cohort(df, mapping, cohort="Evaluation")
    except ValidationError as exc:
        error = str(exc)
    if error:
        st.error(error)
    if idc is not None:
        try:
            _show_id_summary(id_overlap(df, df, None, idc))
        except ValueError as exc:
            st.error(f"ID summary unavailable: {exc}")

    subgroup = None
    if cohort is not None and cohort.labeled:
        subgroup = _subgroup_control(
            [df], {mapping.outcome_column, mapping.probability_column, idc}, f"subgroup_{source_id}")
    # Full content digest and all active mapping settings determine validity.
    n_bins = st.slider("Requested calibration bins", 2, 20, 10, key="cal_bins")
    stress_settings = _stress_controls("stress_sa", cohort is not None and cohort.labeled and cohort.has_probabilities)
    fp = fingerprint(STANDALONE, source=source_id, mapping=_mapping_signature(mapping), id_column=idc,
                     subgroup=subgroup, n_bins=n_bins, stress=stress_settings)
    current_result(st.session_state, RESULT_KEY, fp, valid=cohort is not None)

    if st.button("Run Evaluation", type="primary", disabled=cohort is None, key="run"):
        result = analyze(None, cohort, n_bins=n_bins, stress=stress_settings, subgroup=subgroup)
        result["settings"] = run_metadata(
            STANDALONE, "uploaded single cohort (actual data)", app_version=__version__,
            subgroup=subgroup, id_column=idc, source_sha256=source_id)
        st.session_state[RESULT_KEY] = {"fingerprint": fp, **result, **result["cohorts"][0]}

    res = current_result(st.session_state, RESULT_KEY, fp, valid=cohort is not None)
    if res is not None:
        _show_tabs(res)
    elif cohort is not None:
        st.info("Inputs are valid. Click **Run Evaluation** to compute metrics.")


def _show_tabs(res) -> None:
    metrics = {p["summary"]["cohort"]: p["metrics"] for p in res["cohorts"]}
    tabs = dict(zip(TABS, st.tabs(TABS)))
    with tabs["Performance"]:
        for part in res["cohorts"]:
            summary = part["summary"]
            if len(res["cohorts"]) == 1:
                _show_results(part, "Performance")
            else:
                kind = "labeled" if summary["labeled"] else "unlabeled"
                _show_results(part, f"{summary['cohort']} cohort ({kind})")
            show_extended(part)
        show_contrasts(res)
    with tabs["Calibration"]:
        if res["calibration"] is not None:
            _show_calibration(res["calibration"], metrics)
        else:
            st.info("Calibration unavailable: outcomes or probabilities are not mapped.")
    with tabs["Subgroups"]:
        show_subgroups(res)
    with tabs["Distribution Shift"]:
        show_shift(res)
    with tabs["Stress Testing"]:
        if res["stress"] is not None:
            _show_stress(res["stress"])
            show_stress_extended(res["stress"])
        else:
            st.info("Stress testing requires a labeled evaluation cohort with probabilities.")
    with tabs["Downloads"]:
        show_downloads(res)


def _show_pair(res) -> None:
    if not res["cohorts"][1]["summary"]["labeled"]:
        st.info(
            "The evaluation cohort is fully unlabeled, so no outcome-dependent metrics "
            "(prevalence, Brier, AUROC, ROC, calibration) are computed for it; missing "
            "values are never treated as zero or as non-events."
        )
    _show_tabs(res)


@st.cache_data(show_spinner=False)
def _demo_file(name: str):
    """Cached bundled files only; uploads are never cached (SPEC §4.4)."""
    return demo.load_file(name)


def _demo() -> None:
    st.header("Built-in demonstration: UCI diabetes 30-day readmission")
    try:
        manifest = demo.load_manifest()
        scenario = st.radio("Comparison cohort", list(demo.SCENARIOS), key="demo_scenario")
        ref_df, ref_id = _demo_file(demo.REFERENCE_FILE)
        ev_df, ev_id = _demo_file(demo.SCENARIOS[scenario])
        ref = validate_cohort(ref_df, demo.MAPPING, cohort="Reference")
        ev = validate_cohort(ev_df, demo.MAPPING, cohort="Evaluation")
    except (demo.DemoDataError, ValidationError) as exc:
        st.session_state.pop(DEMO_KEY, None)
        st.error(f"Demo unavailable: {exc}")
        return
    st.caption(
        f"{demo.EVENT_NOTE} A fixed logistic model was fitted offline on separate development "
        "patients; the app never trains. Reference and original comparison are patient-disjoint "
        "internal holdouts, not external or temporal validation. Source: UCI Diabetes 130-US "
        "Hospitals 1999–2008 (doi:10.24432/C5230J, CC BY 4.0)."
    )
    info = manifest["cohorts"][demo.SCENARIOS[scenario]]
    base = manifest["cohorts"][demo.REFERENCE_FILE]
    original = manifest["cohorts"][demo.SCENARIOS[demo.ORIGINAL]]
    st.caption(
        f"Selected comparison: n = {info['n']:,}, age 60+ {info['age_60_plus_fraction']:.1%}, "
        f"unknown age {info['age_unknown']:,}, event prevalence {info['prevalence']:.2%}. "
        f"Reference: n = {base['n']:,}, age 60+ {base['age_60_plus_fraction']:.1%}, "
        f"prevalence {base['prevalence']:.2%}."
    )
    if scenario == demo.AGE_SHIFT:
        st.warning(
            "**ARTIFICIAL COHORT.** Half of the original comparison, sampled without "
            "replacement with weight 3 for age 60+ (outcomes not used). It overlaps the "
            f"original comparison (age 60+ there: {original['age_60_plus_fraction']:.1%}). "
            "This is a constructed selection shift, not temporal drift or external validation."
        )
    subgroup = _subgroup_control([ref_df, ev_df], set(), "subgroup_demo",
                                 options=demo.SUBGROUP_SUGGESTIONS, default=1)
    n_bins = st.slider("Requested calibration bins", 2, 20, 10, key="cal_bins_demo")
    stress_settings = _stress_controls("stress_demo", True)
    fp = fingerprint(DEMO, scenario=scenario, reference=ref_id, evaluation=ev_id,
                     subgroup=subgroup, n_bins=n_bins, stress=stress_settings)
    current_result(st.session_state, DEMO_KEY, fp, valid=True)
    if st.button("Run Evaluation", type="primary", key="run_demo"):
        result = analyze(ref, ev, n_bins=n_bins, stress=stress_settings, subgroup=subgroup,
                         features=demo.FEATURES, constructed_shift=scenario == demo.AGE_SHIFT,
                         contrast_independent=True,
                         contrast_note=("Reference and comparison are patient-disjoint holdouts, so independent-sample "
                                        "bootstrap differences apply. The age-enriched cohort is a subset of the original "
                                        "comparison; the two comparison cohorts are nested and no difference between "
                                        "them is inferred."))
        result["settings"] = run_metadata(
            DEMO, scenario, app_version=__version__, subgroup=subgroup,
            features="; ".join(f"{k}:{v}" for k, v in demo.FEATURES.items()),
            event_note=demo.EVENT_NOTE, reference_sha256=ref_id, evaluation_sha256=ev_id,
            data_source="UCI doi:10.24432/C5230J (CC BY 4.0), bundled derived files",
            cohort_construction=("ARTIFICIAL age-enriched subset overlapping the original comparison"
                                 if scenario == demo.AGE_SHIFT else "patient-disjoint internal holdout"))
        st.session_state[DEMO_KEY] = {"fingerprint": fp, "scenario": scenario, **result}
    res = current_result(st.session_state, DEMO_KEY, fp, valid=True)
    if res is None:
        st.info("Click **Run Evaluation** to compute results for the selected cohort.")
        return
    st.caption(f"Results for: {res['scenario']}")
    _show_pair(res)


def _comparison() -> None:
    st.header("Two-dataset comparison")
    st.caption(
        "Each file has its own column mapping. The reference must be labeled; the "
        "evaluation cohort may be labeled or explicitly fully unlabeled."
    )
    c_ref, c_ev = st.columns(2)
    with c_ref:
        st.subheader("Reference cohort")
        ref_df, ref_id = _load_source("ref_", "Upload the reference CSV", allow_example=False)
        if ref_df is not None:
            st.caption(f"{len(ref_df):,} rows × {len(ref_df.columns)} columns (first 5 rows shown, this session only)")
            st.dataframe(ref_df.head(5), width="stretch")
            ref_map, ref_problem = _mapping_controls(ref_df, "ref_", "reference")
            ref_idc = _id_control(ref_df, "ref_", ref_map)
    with c_ev:
        st.subheader("Evaluation cohort")
        ev_df, ev_id = _load_source("ev_", "Upload the evaluation CSV", allow_example=False)
        if ev_df is not None:
            st.caption(f"{len(ev_df):,} rows × {len(ev_df.columns)} columns (first 5 rows shown, this session only)")
            st.dataframe(ev_df.head(5), width="stretch")
            ev_map, ev_problem = _mapping_controls(ev_df, "ev_", "evaluation")
            ev_idc = _id_control(ev_df, "ev_", ev_map)

    if ref_df is None or ev_df is None:
        st.session_state.pop(COMPARISON_KEY, None)
        st.info("Upload both CSV files to begin.")
        return

    same_event = st.checkbox(
        "I confirm that both cohorts' outcomes and probabilities refer to the same "
        "positive event (required whenever the evaluation cohort has outcomes or probabilities).",
        key="same_event",
    )

    ref = ev = error = None
    try:
        if ref_problem or ev_problem:
            raise ValidationError(ref_problem or ev_problem)
        ref = validate_cohort(ref_df, ref_map, cohort="Reference")
        ev = validate_cohort(
            ev_df, ev_map, cohort="Evaluation",
            require_probabilities=ev_map.outcome_column is not None,
        )
        check_cross_cohort(ref, ev, consistent_event_meaning_declared=same_event)
    except ValidationError as exc:
        ref = ev = None
        error = str(exc)
    if error:
        st.error(error)

    selected, declarations, report, aliases = [], {}, None, ()
    if ref is not None:
        selected, declarations, report, aliases = _feature_controls(
            ref_df, ev_df, ref_map, ev_map, ref_idc, ev_idc, ref_id + ev_id)
        if ref_idc is not None or ev_idc is not None:
            try:
                _show_id_summary(id_overlap(ref_df, ev_df, ref_idc, ev_idc))
            except ValueError as exc:
                st.error(f"ID summary unavailable: {exc}")

    subgroup = None
    if ref is not None:
        labeled = [ref_df] + ([ev_df] if ev.labeled else [])
        subgroup = _subgroup_control(
            labeled, {ref_map.outcome_column, ref_map.probability_column, ref_idc,
                      ev_map.outcome_column, ev_map.probability_column, ev_idc, *aliases},
            f"subgroup_cmp_{ref_id}{ev_id}")
    n_bins = st.slider("Requested calibration bins", 2, 20, 10, key="cal_bins_cmp")
    stress_settings = _stress_controls("stress_cmp", ev is not None and ev.labeled and ev.has_probabilities)
    # Include all active inputs and settings; future controls must be added here.
    fp = fingerprint(COMPARISON, reference=ref_id, evaluation=ev_id,
                     same_event=same_event, reference_mapping=_mapping_signature(ref_map),
                     evaluation_mapping=_mapping_signature(ev_map), reference_id=ref_idc,
                     evaluation_id=ev_idc, types=sorted(declarations.items()),
                     features=sorted(selected), aliases=sorted(aliases), subgroup=subgroup, n_bins=n_bins,
                     stress=stress_settings)
    current_result(st.session_state, COMPARISON_KEY, fp, valid=ref is not None)

    if st.button("Run Comparison", type="primary", disabled=ref is None, key="run_cmp"):
        features = {c: report["compatible"][c] for c in selected}
        independent, note = True, ("Assumes the two files are independent samples with no shared patients; "
                                   "no ID column was mapped on both files, so this could not be checked.")
        if ref_id == ev_id:
            independent, note = False, "the two files are byte-identical, so the cohorts are not independent"
        elif ref_idc is not None and ev_idc is not None:
            shared = id_overlap(ref_df, ev_df, ref_idc, ev_idc)["shared_distinct"]
            if shared:
                independent, note = False, (f"{shared:,} ID value(s) occur in both files, so the cohorts may "
                                            "overlap (dependent samples)")
            else:
                note = "Assumes independent samples; the mapped ID columns share no values."
        result = analyze(ref, ev, n_bins=n_bins, stress=stress_settings, subgroup=subgroup,
                         features=features, contrast_independent=independent, contrast_note=note)
        result["settings"] = run_metadata(
            COMPARISON, "uploaded reference vs evaluation (actual data)", app_version=__version__,
            subgroup=subgroup, features="; ".join(f"{k}:{v}" for k, v in features.items()),
            excluded_aliases="; ".join(aliases), reference_id_column=ref_idc,
            evaluation_id_column=ev_idc, same_event_declared=same_event,
            reference_sha256=ref_id, evaluation_sha256=ev_id)
        st.session_state[COMPARISON_KEY] = {"fingerprint": fp, "features": features, **result}

    res = current_result(st.session_state, COMPARISON_KEY, fp, valid=ref is not None)
    if res is None:
        if ref is not None:
            st.info("Inputs are valid. Click **Run Comparison** to compute metrics.")
        return
    _show_pair(res)


def main() -> None:
    st.set_page_config(page_title="SHIFTCheck", layout="wide")
    st.title("SHIFTCheck")
    st.caption("Offline reliability evaluation of existing binary-classifier predicted probabilities")

    st.error(PRIVACY_WARNING, icon="⚠️")
    st.info(HOSTING_NOTE)

    mode = st.radio("Mode", MODES, index=1, key="mode", horizontal=True)
    for name, key in RESULT_KEYS.items():
        if name != mode:
            st.session_state.pop(key, None)
    {DEMO: _demo, STANDALONE: _standalone, COMPARISON: _comparison}[mode]()


main()
