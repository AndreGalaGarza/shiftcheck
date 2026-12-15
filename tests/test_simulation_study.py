"""Checks of the simulation study's data-generating mechanism and a reduced end-to-end run."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "simulation_study.py"
spec = importlib.util.spec_from_file_location("simulation_study", SCRIPT)
sim = importlib.util.module_from_spec(spec)
sys.modules["simulation_study"] = sim
spec.loader.exec_module(sim)


def test_intercept_solves_target_prevalence_and_draws_are_reproducible():
    rng = sim.rng_for(9, 0)
    y, p, _, _ = sim.draw(rng, 200_000, 0.07)
    assert p.mean() == pytest.approx(0.07, abs=0.002) and y.mean() == pytest.approx(0.07, abs=0.003)
    a = sim.draw(sim.rng_for(9, 1), 50, 0.07)
    b = sim.draw(sim.rng_for(9, 1), 50, 0.07)
    assert all(np.array_equal(u, v, equal_nan=True) for u, v in zip(a, b))


def test_calibrated_dgp_has_slope_one_and_distortion_follows_theory():
    from shiftcheck.calibration_fit import calibration_regression
    from shiftcheck.simulation import distort_probabilities
    y, p, _, _ = sim.draw(sim.rng_for(9, 2), 300_000, 0.10)
    f = calibration_regression(y, p)
    assert abs(f["calibration_slope"]["value"] - 1) < 4 * f["calibration_slope"]["se"]
    q = distort_probabilities(p, -1.0, 2.0)
    g = calibration_regression(y, q)
    assert g["calibration_slope"]["value"] == pytest.approx(0.5, abs=4 * g["calibration_slope"]["se"])   # 1/b
    assert g["calibration_intercept"]["value"] == pytest.approx(0.5, abs=4 * g["calibration_intercept"]["se"])  # -a/b


def test_population_shift_mechanisms_move_the_right_quantity():
    from shiftcheck.calibration_fit import calibration_regression
    y, p, _, _ = sim.draw(sim.rng_for(9, 3), 200_000, 0.07, delta=0.5)
    c = calibration_regression(y, p)["calibration_in_the_large"]
    assert 0.35 < c["value"] < 0.65                                   # outcome intercept shift ~ +0.5
    _, _, x1, _ = sim.draw(sim.rng_for(9, 4), 20_000, 0.07, miss=0.3)
    assert np.isnan(x1).mean() == pytest.approx(0.3, abs=0.02)


def test_quick_run_writes_all_outputs(tmp_path):
    sys.argv = ["simulation_study.py", "--quick", "--out", str(tmp_path)]
    sim.main()
    for name in ("results_e1_invariance.csv", "results_e2_distortion.csv", "results_e3_coverage.csv",
                 "results_e4_population_shift.csv", "results_e5_ks_sample_size.csv", "RESULTS.md",
                 "figures/e3_coverage.html"):
        assert (tmp_path / name).exists()
    import pandas as pd
    e1 = pd.read_csv(tmp_path / "results_e1_invariance.csv")
    assert e1["auroc_diff_exact"].abs().max() < 1e-12            # RQ1: exact monotone transform
