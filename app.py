"""SHIFTCheck Streamlit entry point (UI only; calculations live in ``shiftcheck/``).

Run with:  streamlit run app.py
"""

import streamlit as st

PRIVACY_WARNING = (
    "**For public or synthetic data only.** Do not upload identifiable, sensitive, "
    "or confidential clinical records. This is a research/education tool, not a "
    "clinical decision support system."
)
HOSTING_NOTE = (
    "If this app is publicly hosted, it runs in a third-party environment. Session "
    "storage is not guaranteed to be secret or to be deleted immediately."
)


def main() -> None:
    st.set_page_config(page_title="SHIFTCheck", layout="wide")
    st.title("SHIFTCheck")
    st.caption("Offline reliability evaluation of existing binary-classifier predicted probabilities")

    st.error(PRIVACY_WARNING, icon="⚠️")
    st.info(HOSTING_NOTE)

    st.markdown(
        "**Development status:** analysis workflows are not implemented yet. "
        "Upload, validation and metrics will be added in later development tasks."
    )


main()
