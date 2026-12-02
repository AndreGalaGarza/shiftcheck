"""SHIFTCheck Streamlit entry point (UI only; calculations live in ``shiftcheck/``).

Run with:  streamlit run app.py

Current slice (PLAN T009, T011): standalone labeled evaluation and two-dataset
(reference vs. evaluation) input — CSV upload (or the built-in synthetic
example), explicit per-file column/label mapping, validation, and a deliberate
run step that shows core metrics per cohort. Uploaded data and
results live only in this browser session's ``st.session_state``; nothing is
cached globally, logged or written to disk, and no row-level data is stored in
the results.
"""

import hashlib

import pandas as pd
import streamlit as st

from shiftcheck.metrics import compute_cohort_metrics
from shiftcheck.plots import build_roc_figure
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
STANDALONE = MODES[1]
COMPARISON = MODES[2]

UNLABELED = "(no outcome column — fully unlabeled)"
SELECT = "(select…)"
NOT_DECLARED = "(not declared)"
NO_PROB = "(no probability column — features only)"
RESULT_KEY = "standalone_result"
COMPARISON_KEY = "comparison_result"
MAX_LABEL_OPTIONS = 50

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
        st.plotly_chart(build_roc_figure(m.roc, m.auroc.value), width="stretch")
    elif m.roc_reason:
        st.info(f"ROC curve not shown: {m.roc_reason}.")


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
    cohort, error = None, None
    try:
        cohort = validate_cohort(df, mapping, cohort="Evaluation")
    except ValidationError as exc:
        error = str(exc)
    if error:
        st.error(error)

    # Any change to the data or mapping immediately discards earlier results.
    sig = (source_id, mapping.outcome_column, mapping.probability_column,
           repr(mapping.positive_label), repr(mapping.negative_label))
    stored = st.session_state.get(RESULT_KEY)
    if stored is not None and (stored["sig"] != sig or cohort is None):
        st.session_state.pop(RESULT_KEY, None)

    if st.button("Run Evaluation", type="primary", disabled=cohort is None, key="run"):
        st.session_state[RESULT_KEY] = {
            "sig": sig,
            "metrics": compute_cohort_metrics(cohort),
            "summary": cohort.to_dict(),
        }

    res = st.session_state.get(RESULT_KEY)
    if res is not None:
        _show_results(res)
    elif cohort is not None:
        st.info("Inputs are valid. Click **Run Evaluation** to compute metrics.")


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
            st.caption(f"{len(ref_df):,} rows × {len(ref_df.columns)} columns")
            ref_map, ref_problem = _mapping_controls(ref_df, "ref_", "reference")
    with c_ev:
        st.subheader("Evaluation cohort")
        ev_df, ev_id = _load_source("ev_", "Upload the evaluation CSV", allow_example=False)
        if ev_df is not None:
            st.caption(f"{len(ev_df):,} rows × {len(ev_df.columns)} columns")
            ev_map, ev_problem = _mapping_controls(ev_df, "ev_", "evaluation")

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

    def _m(m):
        return (m.outcome_column, m.probability_column, repr(m.positive_label), repr(m.negative_label))

    # Any change to either file, either mapping or the event declaration drops old results.
    sig = (ref_id, ev_id, same_event, _m(ref_map), _m(ev_map))
    stored = st.session_state.get(COMPARISON_KEY)
    if stored is not None and (stored["sig"] != sig or ref is None):
        st.session_state.pop(COMPARISON_KEY, None)

    if st.button("Run Comparison", type="primary", disabled=ref is None, key="run_cmp"):
        st.session_state[COMPARISON_KEY] = {
            "sig": sig,
            "cohorts": [
                {"metrics": compute_cohort_metrics(c), "summary": c.to_dict()} for c in (ref, ev)
            ],
        }

    res = st.session_state.get(COMPARISON_KEY)
    if res is None:
        if ref is not None:
            st.info("Inputs are valid. Click **Run Comparison** to compute metrics.")
        return
    for title, part in zip(("Reference cohort", "Evaluation cohort"), res["cohorts"]):
        kind = "labeled" if part["summary"]["labeled"] else "unlabeled"
        _show_results(part, f"{title} ({kind})")
    if not res["cohorts"][1]["summary"]["labeled"]:
        st.info(
            "The evaluation cohort is fully unlabeled, so no outcome-dependent metrics "
            "(prevalence, Brier, AUROC, ROC, calibration) are computed for it; missing "
            "values are never treated as zero or as non-events. Feature-shift analysis is "
            "not yet available in this development build."
        )


def main() -> None:
    st.set_page_config(page_title="SHIFTCheck", layout="wide")
    st.title("SHIFTCheck")
    st.caption("Offline reliability evaluation of existing binary-classifier predicted probabilities")

    st.error(PRIVACY_WARNING, icon="⚠️")
    st.info(HOSTING_NOTE)

    mode = st.radio("Mode", MODES, index=1, key="mode", horizontal=True)
    if mode != STANDALONE:
        st.session_state.pop(RESULT_KEY, None)
    if mode != COMPARISON:
        st.session_state.pop(COMPARISON_KEY, None)
    if mode == STANDALONE:
        _standalone()
    elif mode == COMPARISON:
        _comparison()
    else:
        st.info(f"{mode} is not available yet in this development build.")


main()
