"""Plotly figure builders (no Streamlit imports; PLAN T010, SPEC §5.1).

Figures are built only from already-computed aggregate results, so the UI,
tests and any export share one path and no row-level data enters a figure.
"""

from __future__ import annotations

import math

import numpy as np
import plotly.graph_objects as go

from .metrics import RocCurveData

__all__ = ["ROC_X_TITLE", "ROC_Y_TITLE", "build_roc_figure", "build_calibration_figure"]

ROC_X_TITLE = "False positive rate (1 − specificity)"
ROC_Y_TITLE = "True positive rate (sensitivity)"
MAX_ROC_POINTS = 2000  # display cap only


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
    total = len(roc.fpr)
    keep = (np.arange(total) if total <= MAX_ROC_POINTS
            else np.unique(np.linspace(0, total - 1, MAX_ROC_POINTS).round().astype(int)))
    fpr, tpr, thresholds = roc.fpr[keep], roc.tpr[keep], roc.thresholds[keep]
    title = ("ROC curve" if total <= MAX_ROC_POINTS else
             f"ROC curve (display shows {len(keep):,} of {total:,} points; AUROC uses all rows)")
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=[float(v) for v in fpr],
            y=[float(v) for v in tpr],
            mode="lines+markers",
            name=f"{name} (AUROC {auroc:.3f})",
            customdata=[_threshold_text(float(t)) for t in thresholds],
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
        title=title,
        xaxis={"title": ROC_X_TITLE, "range": [0, 1], "constrain": "domain"},
        yaxis={"title": ROC_Y_TITLE, "range": [0, 1], "scaleanchor": "x", "scaleratio": 1,
               "constrain": "domain"},
        legend={"orientation": "h", "y": -0.2},
        height=480,
    )
    return fig



MAX_CURVE_POINTS = 400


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
            error_y=({"type": "data", "symmetric": False, "thickness": 1, "width": 3,
                      "array": [r["rate_upper"] - r["observed_rate"] for r in rows],
                      "arrayminus": [r["observed_rate"] - r["rate_lower"] for r in rows]}
                     if all(r.get("rate_lower") is not None for r in rows) else None),
            customdata=[[r["interval"], r["n"], r["events"]] for r in rows],
            hovertemplate=("bin %{customdata[0]}<br>mean predicted %{x:.4f}"
                           "<br>observed rate %{y:.4f}<br>n=%{customdata[1]}, "
                           "events=%{customdata[2]}<extra></extra>")))
    # Equal ranges on both axes, zoomed to the occupied bins so low-risk
    # predictions stay legible; double-click or autoscale shows more.
    points = [v for trace in fig.data[1:] for v in (*trace.x, *trace.y)]
    points += [y + e for trace in fig.data[1:] if trace.error_y and trace.error_y.array is not None
               for y, e in zip(trace.y, trace.error_y.array)]
    upper = min(1.0, max(points) * 1.15) if points and max(points) > 0 else 1.0
    fig.update_layout(title="Reliability diagram (shared reference bins; bars = 95% Wilson interval)",
                      xaxis={"title": "Mean predicted probability", "range": [0, upper],
                             "constrain": "domain"},
                      yaxis={"title": "Observed event frequency", "range": [0, upper],
                             "scaleanchor": "x", "scaleratio": 1, "constrain": "domain"},
                      legend={"orientation": "h", "y": -0.2}, height=480)
    return fig


def _grouped_bars(x, series, *, title, x_title, y_title) -> go.Figure:
    fig = go.Figure([go.Bar(name=name, x=x_values, y=y_values, customdata=custom,
                            hovertemplate="%{x}<br>%{y:.4f}<br>%{customdata}<extra></extra>")
                     for name, x_values, y_values, custom in series])
    fig.update_layout(title=title, barmode="group", xaxis={"title": x_title, "type": "category",
                      "categoryorder": "array", "categoryarray": x},
                      yaxis={"title": y_title}, legend={"orientation": "h", "y": -0.3}, height=480)
    return fig


def build_subgroup_figure(tables: list[dict], levels: list[str]) -> go.Figure:
    """Observed prevalence and mean predicted risk for the chosen levels only."""
    series = []
    for table in tables:
        rows = [r for r in table["rows"] if r["group"] in levels]
        for key, label in (("prevalence", "observed prevalence"),
                           ("mean_predicted_risk", "mean predicted risk")):
            series.append((f"{table['cohort']}: {label}", [r["group"] for r in rows],
                           [r[key].value for r in rows],
                           [f"n={r['n']}, events={r['events']}" for r in rows]))
    return _grouped_bars(levels, series, title="Subgroup event rate and mean predicted risk",
                         x_title="Subgroup level", y_title="Proportion")


def build_histogram_figure(item: dict) -> go.Figure:
    """Pre-aggregated shared-bin proportions computed from all finite values."""
    edges = item["histogram"]["edges"]
    mids = [(a + b) / 2 for a, b in zip(edges[:-1], edges[1:])]
    fig = go.Figure([go.Bar(name=side.title(), x=mids, y=item["histogram"][side], opacity=0.6,
                            width=[b - a for a, b in zip(edges[:-1], edges[1:])])
                     for side in ("reference", "evaluation")])
    fig.update_layout(title=f"Distribution: {item['feature']}", barmode="overlay",
                      xaxis={"title": item["feature"]},
                      yaxis={"title": "Proportion of finite values"},
                      legend={"orientation": "h", "y": -0.3}, height=420)
    return fig


def build_category_figure(item: dict, limit: int = 30) -> go.Figure:
    shown = sorted(item["categories"], key=lambda c: -(c["reference_proportion"]
                   + c["evaluation_proportion"]))[:limit]
    names = [c["category"] for c in shown]
    series = [(side.title(), names, [c[f"{side}_proportion"] for c in shown],
               [f"count={c[f'{side}_count']}" for c in shown]) for side in ("reference", "evaluation")]
    return _grouped_bars(names, series, title=f"Category proportions: {item['feature']}",
                         x_title=item["feature"], y_title="Proportion of rows")


def build_pr_figure(curve: dict, ap: float | None, *, cohort: str) -> go.Figure:
    """Precision-recall curve with the prevalence (no-skill) baseline."""
    fig = go.Figure()
    recall, precision = curve["recall"], curve["precision"]
    thinned = len(recall) > MAX_CURVE_POINTS
    if thinned:  # display only: evenly spaced points, endpoints kept; statistics use all rows
        keep = sorted(set(round(i * (len(recall) - 1) / (MAX_CURVE_POINTS - 1)) for i in range(MAX_CURVE_POINTS)))
        recall, precision = [recall[i] for i in keep], [precision[i] for i in keep]
    fig.add_trace(go.Scatter(x=recall, y=precision, mode="lines",
                             name=f"{cohort}" + ("" if ap is None else f" (AP {ap:.3f})"),
                             line={"shape": "hv"}))
    fig.add_trace(go.Scatter(x=[0, 1], y=[curve["baseline"]] * 2, mode="lines",
                             name=f"Prevalence baseline ({curve['baseline']:.3f})",
                             line={"dash": "dash", "color": "gray"}, hoverinfo="skip"))
    fig.update_layout(title="Precision-recall curve" + (" (display thinned to evenly spaced points)" if thinned else ""), xaxis={"title": "Recall", "range": [0, 1]},
                      yaxis={"title": "Precision", "range": [0, 1.02]},
                      legend={"orientation": "h", "y": -0.25}, height=420)
    return fig
