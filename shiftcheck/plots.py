"""Plotly figure builders (no Streamlit imports; PLAN T010, SPEC §5.1).

Figures are built only from already-computed aggregate results, so the UI,
tests and any export share one path and no row-level data enters a figure.
"""

from __future__ import annotations

import math

import plotly.graph_objects as go

from .metrics import RocCurveData

__all__ = ["ROC_X_TITLE", "ROC_Y_TITLE", "build_roc_figure", "build_calibration_figure"]

ROC_X_TITLE = "False positive rate (1 − specificity)"
ROC_Y_TITLE = "True positive rate (sensitivity)"


def _threshold_text(t: float) -> str:
    # sklearn's first threshold is +inf (the point where nothing is predicted positive).
    return "∞ (no observation predicted positive)" if not math.isfinite(t) else f"{t:.6g}"


def build_roc_figure(roc: RocCurveData, auroc: float, *, cohort: str | None = None) -> go.Figure:
    """ROC curve from sklearn ``roc_curve`` output plus the chance diagonal.

    ``roc`` must be the object computed from the same ``y``/``p`` as ``auroc``;
    points keep sklearn's order (FPR non-decreasing) and are joined linearly,
    so the area under the drawn curve equals AUROC.
    """
    if roc is None:
        raise ValueError("ROC data is undefined; do not draw a ROC chart")
    name = f"{cohort} ROC" if cohort else "ROC"
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=[float(v) for v in roc.fpr],
            y=[float(v) for v in roc.tpr],
            mode="lines+markers",
            name=f"{name} (AUROC {auroc:.3f})",
            customdata=[_threshold_text(float(t)) for t in roc.thresholds],
            hovertemplate=(
                "FPR %{x:.3f}<br>TPR %{y:.3f}<br>threshold: %{customdata}<extra></extra>"
            ),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[0.0, 1.0],
            y=[0.0, 1.0],
            mode="lines",
            name="No-discrimination diagonal",
            line={"dash": "dash", "color": "gray"},
            hoverinfo="skip",
        )
    )
    fig.update_layout(
        title="ROC curve",
        xaxis={"title": ROC_X_TITLE, "range": [0, 1]},
        yaxis={"title": ROC_Y_TITLE, "range": [0, 1], "scaleanchor": "x", "scaleratio": 1},
        legend={"orientation": "h", "y": -0.2},
        height=480,
    )
    return fig



def build_calibration_figure(tables: list[dict]) -> go.Figure:
    """Draw aggregate occupied-bin points with a perfect-calibration diagonal."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=[0.0, 1.0], y=[0.0, 1.0], mode="lines",
                             name="Perfect calibration (y = x)",
                             line={"dash": "dash", "color": "gray"}, hoverinfo="skip"))
    for table in tables:
        if table["status"] != "valid":
            continue
        rows = [r for r in table["bins"] if r["status"] == "valid"]
        if not rows:
            continue
        fig.add_trace(go.Scatter(
            x=[r["mean_predicted"] for r in rows], y=[r["observed_rate"] for r in rows],
            mode="lines+markers", name=f"{table['cohort']} (n={table['n']})",
            customdata=[[r["interval"], r["n"], r["events"]] for r in rows],
            hovertemplate=("bin %{customdata[0]}<br>mean predicted %{x:.4f}"
                           "<br>observed rate %{y:.4f}<br>n=%{customdata[1]}, "
                           "events=%{customdata[2]}<extra></extra>")))
    fig.update_layout(title="Reliability diagram (shared reference bins)",
                      xaxis={"title": "Mean predicted probability", "range": [0, 1]},
                      yaxis={"title": "Observed event frequency", "range": [0, 1],
                             "scaleanchor": "x", "scaleratio": 1},
                      legend={"orientation": "h", "y": -0.2}, height=480)
    return fig
