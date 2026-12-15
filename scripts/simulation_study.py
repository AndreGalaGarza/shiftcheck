"""Reproducible simulation study for SHIFTCheck's statistical methods (see docs/simulation/README.md).

Offline script; not used by the app. Usage: python scripts/simulation_study.py [--quick] [--out DIR]
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.special import expit
from scipy.stats import ks_2samp
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from shiftcheck.calibration_fit import calibration_regression  # noqa: E402
from shiftcheck.extra_metrics import compute_extra_metrics  # noqa: E402
from shiftcheck.simulation import distort_probabilities  # noqa: E402
from shiftcheck.uncertainty import bootstrap_replicates, percentile_interval, wilson_interval  # noqa: E402

SEED = 42
B1, B2, G_PROB = 0.9, 0.5, 0.3
_B0: dict[float, float] = {}


def b0_for(prev: float) -> float:
    if prev not in _B0:
        rng = np.random.default_rng(0)
        s = B1 * rng.standard_normal(400_000) + B2 * rng.standard_normal(400_000)
        _B0[prev] = brentq(lambda b: expit(b + s).mean() - prev, -15, 5)
    return _B0[prev]


def draw(rng, n, prev, *, x1_mean=0.0, delta=0.0, slope=1.0, gamma=0.0, miss=0.0):
    x1 = rng.standard_normal(n) + x1_mean
    x2 = rng.standard_normal(n)
    g = (rng.random(n) < G_PROB).astype(int)
    eta = b0_for(prev) + B1 * x1 + B2 * x2           # model log-odds (unchanged by population shift)
    p = expit(eta)
    y = (rng.random(n) < expit(slope * eta + delta + gamma * g)).astype(int)
    x1_obs = np.where(rng.random(n) < miss, np.nan, x1) if miss else x1
    return y, p, x1_obs, g


def rng_for(exp, cell):
    return np.random.default_rng(np.random.SeedSequence([SEED, exp, cell]))


def population_truth(prev, m=2_000_000):
    y, p, _, _ = draw(np.random.default_rng(SEED + 1), m, prev)
    return {"auroc": roc_auc_score(y, p), "brier": float(np.mean(p * (1 - p))), "prevalence": float(y.mean())}


def fit(y, p):
    f = calibration_regression(y, p)
    return {k: f[k] for k in ("calibration_in_the_large", "calibration_intercept", "calibration_slope")}, f


def e1(R):
    rows = []
    for ci, (a, b) in enumerate([(-1, 1), (0, 2), (0.5, 0.5), (1, 1.5)]):
        rng = rng_for(1, ci)
        for r in range(R):
            y, p, _, _ = draw(rng, 2000, 0.07)
            q = distort_probabilities(p, a, b)
            qr = np.round(q, 2)
            rows.append({"a": a, "b": b, "rep": r,
                         "auroc_diff_exact": roc_auc_score(y, q) - roc_auc_score(y, p),
                         "ap_diff_exact": compute_extra_metrics(y, q)["average_precision"].value
                         - compute_extra_metrics(y, p)["average_precision"].value,
                         "auroc_diff_rounded_ties": roc_auc_score(y, qr) - roc_auc_score(y, p),
                         "distinct_p": len(np.unique(p)), "distinct_q_rounded": len(np.unique(qr))})
    return pd.DataFrame(rows)


def e2(R):
    rows = []
    for ci, (a, b) in enumerate([(a, b) for a in (-1, -.5, 0, .5, 1) for b in (.5, .75, 1, 1.5, 2)]):
        rng = rng_for(2, ci)
        for r in range(R):
            y, p, _, _ = draw(rng, 5000, 0.07)
            q = distort_probabilities(p, a, b)
            _, f = fit(y, q)
            ex = compute_extra_metrics(y, q)
            rows.append({"a": a, "b": b, "rep": r, "brier": float(np.mean((q - y) ** 2)),
                         "log_loss": ex["log_loss"].value, "ap": ex["average_precision"].value,
                         "auroc": roc_auc_score(y, q),
                         "citl": f["calibration_in_the_large"]["value"], "intercept": f["calibration_intercept"]["value"],
                         "slope": f["calibration_slope"]["value"],
                         "theory_slope": 1 / b, "theory_intercept": -a / b})
    return pd.DataFrame(rows)


def e3(R, B, sizes, prevs):
    rows, truths = [], {p: population_truth(p) for p in prevs}
    ci = 0
    for n in sizes:
        for prev in prevs:
            rng, t0 = rng_for(3, ci), time.time()
            ci += 1
            for r in range(R):
                y, p, _, _ = draw(rng, n, prev)
                tr = truths[prev]
                if y.min() == y.max():
                    rows.append({"n": n, "prevalence": prev, "rep": r, "one_class_sample": 1})
                    continue
                reps = bootstrap_replicates(y, p, b=B, seed=int(rng.integers(1, 2**31)))
                auc = roc_auc_score(y, p)
                brier = float(np.mean((p - y) ** 2))
                ia = percentile_interval(reps.auroc, auc, name="auroc", b=reps.b, seed=0)
                ib = percentile_interval(reps.brier, brier, name="brier", b=reps.b, seed=0)
                w = wilson_interval(int(y.sum()), n)
                _, f = fit(y, p)
                citl, sl = f["calibration_in_the_large"], f["calibration_slope"]

                def cover(i, truth):
                    return None if i["status"] != "valid" else int(i["lower"] <= truth <= i["upper"])

                rows.append({"n": n, "prevalence": prev, "rep": r, "one_class_sample": 0,
                             "auroc_cover": cover(ia, tr["auroc"]), "auroc_width": ia["upper"] - ia["lower"] if ia["status"] == "valid" else None,
                             "brier_cover": cover(ib, tr["brier"]), "brier_width": ib["upper"] - ib["lower"] if ib["status"] == "valid" else None,
                             "prev_cover": int(w[0] <= prev <= w[1]), "prev_width": w[1] - w[0],
                             "citl_cover": cover(citl, 0.0), "citl_width": (citl["upper"] - citl["lower"]) if citl["status"] == "valid" else None,
                             "slope_cover": cover(sl, 1.0), "slope_width": (sl["upper"] - sl["lower"]) if sl["status"] == "valid" else None,
                             "auroc_bias": auc - tr["auroc"], "brier_bias": brier - tr["brier"],
                             "slope_est": sl["value"], "boot_failed_frac": reps.n_failed_auroc / reps.b,
                             "events": int(y.sum()), "auroc_ci_unavailable": int(ia["status"] != "valid"),
                             "fit_unavailable": int(sl["status"] != "valid")})
            print(f"  E3 n={n} prev={prev}: {time.time() - t0:.1f}s", flush=True)
    return pd.DataFrame(rows), truths


SCENARIOS = {
    "baseline (no shift)": {}, "covariate shift: x1 mean +0.5": {"x1_mean": 0.5},
    "covariate shift: x1 mean +1.0": {"x1_mean": 1.0},
    "outcome intercept +0.5": {"delta": 0.5}, "outcome intercept -0.5": {"delta": -0.5},
    "outcome slope 0.7 (model overconfident)": {"slope": 0.7},
    "outcome slope 1.5 (model underconfident)": {"slope": 1.5},
    "subgroup effect g=1 +0.7": {"gamma": 0.7}, "MCAR 30% missing x1": {"miss": 0.3}}


def e4(R):
    rows = []
    for ci, (name, kw) in enumerate(SCENARIOS.items()):
        rng = rng_for(4, ci)
        for r in range(R):
            yr, pr, x1r, gr = draw(rng, 5000, 0.07)
            ye, pe, x1e, ge = draw(rng, 5000, 0.07, **kw)
            _, f = fit(ye, pe)
            ex = compute_extra_metrics(ye, pe)
            ok_r, ok_e = ~np.isnan(x1r), ~np.isnan(x1e)
            tvd = 0.5 * sum(abs(np.mean(gr == v) - np.mean(ge == v)) for v in (0, 1))
            rows.append({"scenario": name, "rep": r, "prevalence_eval": ye.mean(),
                         "brier": float(np.mean((pe - ye) ** 2)), "log_loss": ex["log_loss"].value,
                         "auroc": roc_auc_score(ye, pe), "ap": ex["average_precision"].value,
                         "citl": f["calibration_in_the_large"]["value"], "slope": f["calibration_slope"]["value"],
                         "ks_x1": ks_2samp(x1r[ok_r], x1e[ok_e]).statistic, "ks_prediction": ks_2samp(pr, pe).statistic,
                         "tvd_g": tvd, "missing_rate_x1": float(1 - ok_e.mean())})
    return pd.DataFrame(rows)


def e5(R, sizes=(200, 1000, 5000)):
    rows = []
    for ci, n in enumerate(sizes):
        rng = rng_for(5, ci)
        for r in range(R):
            _, _, a, _ = draw(rng, n, 0.07)
            _, _, b, _ = draw(rng, n, 0.07, x1_mean=0.5)
            rows.append({"n": n, "rep": r, "ks_x1_shift_0.5": ks_2samp(a, b).statistic,
                         "ks_x1_noshift": ks_2samp(a, draw(rng, n, 0.07)[2]).statistic})
    return pd.DataFrame(rows)


def md_table(df, digits=4):
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join(f"{v:.{digits}f}" if isinstance(v, (float, np.floating)) else str(v) for v in r) + " |")
    return "\n".join(lines)


def mean_se(g, col):
    x = g[col].dropna()
    return pd.Series({f"{col}": x.mean(), f"{col}_se": x.std(ddof=1) / np.sqrt(len(x))})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "docs" / "simulation"))
    args = ap.parse_args()
    out = Path(args.out)
    (out / "figures").mkdir(parents=True, exist_ok=True)
    q = args.quick
    R1, R2, R3, R4, R5 = (5, 5, 10, 5, 5) if q else (100, 100, 200, 100, 100)
    sizes, prevs = ((200, 500), (0.07,)) if q else ((200, 500, 2000, 10000), (0.02, 0.07, 0.20))
    t = time.time()
    print("E1", flush=True); d1 = e1(R1); d1.to_csv(out / "results_e1_invariance.csv", index=False)
    print("E2", flush=True); d2 = e2(R2); d2.to_csv(out / "results_e2_distortion.csv", index=False)
    print("E3", flush=True); d3, truths = e3(R3, 200, sizes, prevs); d3.to_csv(out / "results_e3_coverage.csv", index=False)
    print("E4", flush=True); d4 = e4(R4); d4.to_csv(out / "results_e4_population_shift.csv", index=False)
    print("E5", flush=True); d5 = e5(R5); d5.to_csv(out / "results_e5_ks_sample_size.csv", index=False)

    s1 = d1.groupby(["a", "b"]).agg(max_abs_auroc_diff_exact=("auroc_diff_exact", lambda x: x.abs().max()),
                                    max_abs_ap_diff_exact=("ap_diff_exact", lambda x: x.abs().max()),
                                    mean_auroc_diff_rounded_ties=("auroc_diff_rounded_ties", "mean"),
                                    max_abs_auroc_diff_rounded_ties=("auroc_diff_rounded_ties", lambda x: x.abs().max()),
                                    mean_distinct_q_rounded=("distinct_q_rounded", "mean")).reset_index()
    s2 = d2.groupby(["a", "b"]).agg(brier=("brier", "mean"), log_loss=("log_loss", "mean"), auroc=("auroc", "mean"),
                                    citl=("citl", "mean"), intercept=("intercept", "mean"),
                                    intercept_theory=("theory_intercept", "first"), slope=("slope", "mean"),
                                    slope_theory=("theory_slope", "first"),
                                    slope_mc_se=("slope", lambda x: x.std(ddof=1) / np.sqrt(len(x)))).reset_index()
    s2["slope_bias"] = s2["slope"] - s2["slope_theory"]
    s2["intercept_bias"] = s2["intercept"] - s2["intercept_theory"]
    g3 = d3[d3.one_class_sample == 0]
    s3 = g3.groupby(["n", "prevalence"]).agg(
        reps=("rep", "count"), mean_events=("events", "mean"), auroc_cov=("auroc_cover", "mean"), brier_cov=("brier_cover", "mean"),
        prev_cov=("prev_cover", "mean"), citl_cov=("citl_cover", "mean"), slope_cov=("slope_cover", "mean"),
        auroc_width=("auroc_width", "mean"), brier_width=("brier_width", "mean"), slope_width=("slope_width", "mean"),
        auroc_bias=("auroc_bias", "mean"), brier_bias=("brier_bias", "mean"),
        boot_failed_frac=("boot_failed_frac", "mean"), auroc_ci_unavailable=("auroc_ci_unavailable", "mean"),
        fit_unavailable=("fit_unavailable", "mean")).reset_index()
    one = d3.groupby(["n", "prevalence"])["one_class_sample"].mean().reset_index(name="one_class_sample_rate")
    s3 = s3.merge(one, on=["n", "prevalence"])
    s4 = d4.groupby("scenario", sort=False).agg(prevalence_eval=("prevalence_eval", "mean"), brier=("brier", "mean"),
                                                 log_loss=("log_loss", "mean"), auroc=("auroc", "mean"), ap=("ap", "mean"),
                                                 citl=("citl", "mean"), slope=("slope", "mean"), ks_x1=("ks_x1", "mean"),
                                                 ks_prediction=("ks_prediction", "mean"), tvd_g=("tvd_g", "mean"),
                                                 missing_rate_x1=("missing_rate_x1", "mean")).reset_index()
    s5 = d5.groupby("n").agg(ks_noshift_mean=("ks_x1_noshift", "mean"), ks_shift_mean=("ks_x1_shift_0.5", "mean"),
                              ks_shift_sd=("ks_x1_shift_0.5", "std")).reset_index()
    mc = lambda R: 1.96 * (0.95 * 0.05 / R) ** 0.5
    text = f"""# Simulation results (generated by scripts/simulation_study.py{' --quick' if q else ''})

Design and criteria: README.md in this folder (written before running). Seed 42. Replications: E1 {R1}, E2 {R2}, E3 {R3}, E4 {R4}, E5 {R5}.
Runtime {time.time() - t:.0f} s. Population truths used in E3: {', '.join(f'prevalence {k}: AUROC {v["auroc"]:.4f}, Brier {v["brier"]:.5f}' for k, v in truths.items())}.
**Simulated mechanisms only; not observed clinical drift. Results apply to these scenarios.**

## E1 (RQ1): ranking invariance under increasing transformations
{md_table(s1, 6)}

## E2 (RQ2): response to the log-odds transformation (mean over replications; theory slope 1/b, intercept -a/b)
{md_table(s2, 4)}

## E3 (RQ3, RQ5): interval coverage (nominal 0.95; Monte-Carlo half-width about {mc(R3):.3f}), widths, failures
{md_table(s3, 4)}

## E4 (RQ4): real population shifts with an unchanged model (reference sample independent of evaluation)
{md_table(s4, 4)}

## E5 (RQ4): KS statistic versus sample size
{md_table(s5, 4)}
"""
    (out / "RESULTS.md").write_text(text, encoding="utf-8")
    import plotly.graph_objects as go
    f = go.Figure()
    for prev in prevs:
        s = s3[s3.prevalence == prev]
        for col in ("auroc_cov", "brier_cov", "slope_cov"):
            f.add_trace(go.Scatter(x=s.n, y=s[col], mode="lines+markers", name=f"{col} (prev {prev})"))
    f.add_hline(y=0.95, line_dash="dash")
    f.update_layout(title="E3: empirical coverage of nominal 95% intervals", xaxis={"title": "n", "type": "log"},
                    yaxis={"title": "coverage", "range": [0.7, 1.0]})
    f.write_html(out / "figures" / "e3_coverage.html", include_plotlyjs="cdn")
    f = go.Figure()
    f.add_trace(go.Scatter(x=s2.slope_theory, y=s2.slope, mode="markers", name="estimated"))
    f.add_trace(go.Scatter(x=[0.4, 2.1], y=[0.4, 2.1], mode="lines", name="y = x", line={"dash": "dash"}))
    f.update_layout(title="E2: calibration slope, estimated vs theory 1/b", xaxis={"title": "theory 1/b"},
                    yaxis={"title": "mean estimated slope"})
    f.write_html(out / "figures" / "e2_slope.html", include_plotlyjs="cdn")
    print(f"done in {time.time() - t:.0f}s")


if __name__ == "__main__":
    main()
