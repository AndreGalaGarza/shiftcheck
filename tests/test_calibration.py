"""T014 tests: reference-consistent quantile calibration edges (SPEC §5.2, §8.1, D11).

Expected cuts/bin IDs are hand-traced in comments (numpy "higher" quantile:
virtual index (n-1)*k/B rounded up, 0-based in the sorted reference) or
checked against an independent brute-force interval-membership oracle built
from the displayed boundary table, never from ``assign_bins`` itself.
"""

import json

import numpy as np
import pytest

from shiftcheck.calibration import (
    DEFAULT_N_BINS,
    CalibrationEdges,
    assign_bins,
    make_calibration_edges,
)


def _oracle_bins(edges: CalibrationEdges, p):
    """Brute-force membership in displayed intervals; returns IDs and hit counts."""
    table = edges.boundary_table()
    ids, hits = [], []
    for v in p:
        matches = [
            row["bin"]
            for row in table
            if row["lower"] <= v and (v <= row["upper"] if row["upper_closed"] else v < row["upper"])
        ]
        hits.append(len(matches))
        ids.append(matches[0] if matches else -1)
    return np.array(ids), np.array(hits)


# --- hand trace -------------------------------------------------------------
def test_hand_trace_interior_cuts_and_p_0_02_05_1():
    ref = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8])
    e = make_calibration_edges(ref, 4)
    # n=8, B=4: indices ceil(7*.25)=2 -> .3, ceil(7*.5)=4 -> .5, ceil(7*.75)=6 -> .7
    assert e.interior_cuts == (0.3, 0.5, 0.7)
    assert e.edges == (0.0, 0.3, 0.5, 0.7, 1.0)
    assert e.effective_bins == 4 and not e.collapsed
    # 0 -> [0,.3); .2 -> [0,.3); .5 equals a cut -> upper bin [.5,.7); 1 -> [.7,1]
    got = assign_bins(e, [0.0, 0.2, 0.5, 1.0])
    assert got.tolist() == [0, 0, 2, 3]
    assert np.all(np.diff(got) >= 0)  # monotone in p
    # equality on every cut goes to the bin above
    assert assign_bins(e, [0.3, 0.5, 0.7]).tolist() == [1, 2, 3]
    # reference itself: two observations per bin
    assert np.bincount(assign_bins(e, ref), minlength=4).tolist() == [2, 2, 2, 2]


def test_boundary_table_convention():
    e = make_calibration_edges([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8], 4)
    t = e.boundary_table()
    assert [r["interval"] for r in t] == [
        "[0.0000, 0.3000)",
        "[0.3000, 0.5000)",
        "[0.5000, 0.7000)",
        "[0.7000, 1.0000]",
    ]
    assert all(r["lower_closed"] for r in t)
    assert [r["upper_closed"] for r in t] == [False, False, False, True]


# --- ties / duplicates / constant -------------------------------------------
def test_all_equal_reference_gives_one_bin():
    e = make_calibration_edges([0.3] * 5, 10)
    assert e.interior_cuts == ()
    assert e.edges == (0.0, 1.0)
    assert e.effective_bins == 1 and e.collapsed
    assert assign_bins(e, [0.0, 0.3, 0.99, 1.0]).tolist() == [0, 0, 0, 0]
    assert e.boundary_table()[0]["interval"] == "[0.0000, 1.0000]"


def test_ties_at_minimum_cut_dropped_not_split():
    ref = [0.2] * 6 + [0.5, 0.9]
    e = make_calibration_edges(ref, 4)
    # indices 2,4,6 -> .2,.2,.5 ; unique {.2,.5}; .2 == min dropped -> (.5,)
    assert e.interior_cuts == (0.5,)
    assert e.effective_bins == 2
    ids = assign_bins(e, ref)
    assert ids.tolist() == [0] * 6 + [1, 1]  # all tied .2 values share one bin


def test_duplicated_interior_quantiles_collapse():
    ref = [0.1] + [0.4] * 6 + [0.9]
    e = make_calibration_edges(ref, 4)
    # indices 2,4,6 -> .4,.4,.4 -> single cut .4
    assert e.interior_cuts == (0.4,)
    assert e.effective_bins == 2 <= 4
    assert assign_bins(e, ref).tolist() == [0] + [1] * 6 + [1]


def test_cut_at_reference_maximum_gives_closed_last_bin():
    ref = [0.0, 1.0, 1.0, 1.0]
    e = make_calibration_edges(ref, 2)
    # index ceil(3*.5)=2 -> 1.0 ; bins [0,1) and [1,1]
    assert e.interior_cuts == (1.0,)
    assert [r["interval"] for r in e.boundary_table()] == ["[0.0000, 1.0000)", "[1.0000, 1.0000]"]
    assert assign_bins(e, ref).tolist() == [0, 1, 1, 1]


# --- endpoints / outside reference range ------------------------------------
def test_endpoints_0_and_1_in_reference():
    ref = [0.0, 0.0, 0.5, 1.0]
    e = make_calibration_edges(ref, 2)
    # index ceil(3*.5)=2 -> .5
    assert e.interior_cuts == (0.5,)
    assert assign_bins(e, ref).tolist() == [0, 0, 1, 1]


def test_comparison_outside_reference_range_is_assigned():
    ref = [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]
    e = make_calibration_edges(ref, 3)
    # n=7: ceil(6/3)=2 -> .40, ceil(12/3)=4 -> .50
    assert e.interior_cuts == (0.40, 0.50)
    comp = [0.0, 0.01, 0.29, 0.61, 0.99, 1.0]
    assert assign_bins(e, comp).tolist() == [0, 0, 0, 2, 2, 2]
    ids, hits = _oracle_bins(e, comp)
    assert hits.tolist() == [1] * len(comp)


# --- shared edges, no recomputation -----------------------------------------
def test_same_edges_used_for_reference_and_comparison():
    ref = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8])
    comp = np.array([0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95])
    e = make_calibration_edges(ref, 4)
    before = e.to_dict()
    ref_ids = assign_bins(e, ref)
    comp_ids = e.assign(comp)
    assert e.to_dict() == before  # assignment does not alter edges
    # comparison is binned on the reference cuts (.3,.5,.7), not its own quantiles
    assert comp_ids.tolist() == [2, 2, 3, 3, 3, 3, 3, 3]
    own = make_calibration_edges(comp, 4)
    assert own.interior_cuts != e.interior_cuts
    assert ref_ids.tolist() == [0, 0, 1, 1, 2, 2, 3, 3]
    with pytest.raises(Exception):
        e.interior_cuts = (0.5,)  # frozen


def test_deterministic_and_serializable():
    ref = [0.12, 0.5, 0.33, 0.33, 0.9, 0.01]
    a, b = make_calibration_edges(ref), make_calibration_edges(list(reversed(ref)))
    assert a == b and a.requested_bins == DEFAULT_N_BINS == 10
    d = json.loads(json.dumps(a.to_dict()))
    assert d["effective_bins"] == a.effective_bins and d["edges"][0] == 0.0 and d["edges"][-1] == 1.0


# --- invariants over many random cases (independent oracle) -----------------
def test_random_invariants_against_bruteforce_oracle():
    rng = np.random.default_rng(42)
    for trial in range(60):
        n = int(rng.integers(1, 80))
        ref = rng.uniform(0, 1, n)
        if trial % 3 == 0:
            ref = np.round(ref, 1)  # heavy ties
        comp = np.concatenate([rng.uniform(0, 1, 50), [0.0, 1.0], ref])
        for bins in range(2, 21):
            e = make_calibration_edges(ref, bins)
            assert 1 <= e.effective_bins <= bins
            cuts = np.array(e.interior_cuts)
            assert np.all(np.diff(cuts) > 0)
            assert np.all(np.isin(cuts, ref))  # cuts are observed reference values
            if cuts.size:
                assert cuts[0] > ref.min() and cuts[-1] <= ref.max()
            ids = assign_bins(e, comp)
            assert ids.min() >= 0 and ids.max() < e.effective_bins
            oracle, hits = _oracle_bins(e, comp)
            assert np.all(hits == 1)  # each p in exactly one interval
            assert np.array_equal(ids, oracle)
            ref_counts = np.bincount(assign_bins(e, ref), minlength=e.effective_bins)
            assert ref_counts.sum() == n
            assert np.all(ref_counts > 0)  # no empty reference bin
            order = np.argsort(comp, kind="stable")
            assert np.all(np.diff(ids[order]) >= 0)  # monotone assignment
            # tied values never split across bins
            for v in np.unique(ref):
                assert np.unique(assign_bins(e, ref[ref == v])).size == 1


# --- input validation -------------------------------------------------------
@pytest.mark.parametrize("bad", [1, 21, 0, -3, 2.5, True, "10", None])
def test_rejects_bad_n_bins(bad):
    with pytest.raises(ValueError):
        make_calibration_edges([0.1, 0.2], bad)


@pytest.mark.parametrize("good", [2, 20, np.int64(7)])
def test_accepts_bounded_n_bins(good):
    assert make_calibration_edges([0.1, 0.2, 0.3], good).requested_bins == int(good)


@pytest.mark.parametrize(
    "bad",
    [[], [0.1, np.nan], [0.1, np.inf], [-0.01, 0.5], [0.5, 1.01], [[0.1, 0.2]]],
)
def test_rejects_invalid_reference(bad):
    with pytest.raises(ValueError):
        make_calibration_edges(bad, 4)


def test_assign_rejects_invalid_inputs():
    e = make_calibration_edges([0.1, 0.5, 0.9], 2)
    with pytest.raises(ValueError):
        assign_bins(e, [0.2, 1.5])
    with pytest.raises(ValueError):
        assign_bins(e, [np.nan])
    with pytest.raises(TypeError):
        assign_bins((0.0, 0.5, 1.0), [0.2])
    assert assign_bins(e, []).tolist() == []
