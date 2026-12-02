"""SHIFTCheck Streamlit entry point (UI only; calculations live in ``shiftcheck/``).

Run with:  streamlit run app.py

Current slice (PLAN T009): standalone labeled evaluation — CSV upload (or the
built-in synthetic example), explicit column/label mapping, validation, and a
deliberate "Run Evaluation" step that shows core metrics. Uploaded data and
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

UNLABELED = "(no outcome column — fully unlabeled)"
SELECT = "(select…)"
NOT_DECLARED = "(not declared)"
RESULT_KEY = "standalone_result"
MAX_LABEL_OPTIONS = 50

# Tiny synthetic example with hand-checkable values: Brier 0.225, AUROC 0.75.
EXAMPLE_NAME = "synthetic_example.csv"
EXAMPLE_CSV = b"id,outcome,predicted_probability\n1,0,0.1\n2,1,0.8\n3,1,0.4\n4,0,0.7\n"


def _load_source():
    """Return ``(DataFrame, source_id)`` or ``(None, None)``; errors shown at the uploader."""
    upload = st.file_uploader("Upload a CSV file (≤ 25 MB, ≤ 100,000 rows)", type=["csv"], key="upload")
    use_example = st.checkbox("Use the built-in synthetic example (4 rows)", key="use_example")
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


def _mapping_controls(df: pd.DataFrame) -> CohortMapping:
    cols = list(df.columns)
    outcome = st.selectbox("Outcome column", [UNLABELED] + cols, key="outcome_col")
    prob = st.selectbox("Predicted-probability column", [SELECT] + cols, key="prob_col")
    oc = None if outcome == UNLABELED else outcome
    pc = None if prob == SELECT else prob
    pos = neg = None
    if oc is None:
        st.caption("Fully unlabeled: only mean predicted risk can be computed.")
    elif _is_numeric_01(df[oc]):
        st.caption("Numeric 0/1 outcome: 1 is the event.")
    else:
        choices = _label_choices(df[oc])
        pos = _pick_label("Positive-event label (required)", f"pos_{oc}", choices, SELECT)
        neg = _pick_label(
            "Negative label (optional)", f"neg_{oc}", choices, NOT_DECLARED
        )
    return CohortMapping(outcome_column=oc, probability_column=pc, positive_label=pos, negative_label=neg)


def _count_text(r) -> str:
    return str(int(r.value)) if r.is_valid else r.display_text()


def _show_results(res: dict) -> None:
    m, summary = res["metrics"], res["summary"]
    st.subheader("Performance")
    if summary["event_definition"]:
        st.caption(f"Event definition: {summary['event_definition']} · rows evaluated: {summary['n_rows']}")
    else:
        st.caption(f"Unlabeled cohort · rows evaluated: {summary['n_rows']}")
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

    mapping = _mapping_controls(df)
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


def main() -> None:
    st.set_page_config(page_title="SHIFTCheck", layout="wide")
    st.title("SHIFTCheck")
    st.caption("Offline reliability evaluation of existing binary-classifier predicted probabilities")

    st.error(PRIVACY_WARNING, icon="⚠️")
    st.info(HOSTING_NOTE)

    mode = st.radio("Mode", MODES, index=1, key="mode", horizontal=True)
    if mode == STANDALONE:
        _standalone()
    else:
        st.session_state.pop(RESULT_KEY, None)
        st.info(f"{mode} is not available yet in this development build.")


main()
