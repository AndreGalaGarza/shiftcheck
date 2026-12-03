"""T027-T031 pipeline logic on tiny synthetic source-shaped data (no UCI, no network)."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_demo as bd  # noqa: E402
import demo_cohort as dc  # noqa: E402
import demo_model as dm  # noqa: E402


def _raw(n_patients=200, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n_patients):
        for j in range(1 + (i % 3 == 0)):  # every third patient has two encounters
            rows.append({
                "patient_nbr": str(1000 + i), "encounter_id": str(10 * i + j),
                "readmitted": ("<30" if i % 5 == 0 else ">30" if i % 2 else "NO"),
                "age": ["[40-50)", "[60-70)", "[70-80)", "?"][i % 4],
                **{c: str(int(rng.integers(0, 9))) for c in dc.NUMERIC_PREDICTORS},
                "race": ["Caucasian", "?", "Asian"][i % 3], "gender": ["Female", "Male"][i % 2],
            })
    return pd.DataFrame(rows)


def test_one_encounter_per_patient_target_and_row_order_invariance():
    raw = _raw()
    a = dc.prepare_cohort(raw)
    b = dc.prepare_cohort(raw.sample(frac=1, random_state=7))
    assert len(a.data) == 200 == len(set(a.patient_ids))
    assert list(a.encounter_ids) == list(b.encounter_ids)
    pd.testing.assert_frame_equal(a.data, b.data)
    assert a.data["y_true"].sum() == 40  # every fifth patient is "<30"
    flipped = raw.assign(readmitted="NO")  # selection never depends on outcome
    assert list(dc.prepare_cohort(flipped).encounter_ids) == list(a.encounter_ids)
    assert not {"patient_nbr", "encounter_id", "readmitted"} & set(a.data.columns)


def test_unexpected_target_code_rejected():
    raw = _raw()
    raw.loc[0, "readmitted"] = "30"
    with pytest.raises(ValueError, match="Outcome"):
        dc.prepare_cohort(raw)


def test_partitions_disjoint_stratified_60_20_20():
    y = np.array([1] * 100 + [0] * 900)
    parts = dm.partition_indices(y)
    assert [len(parts[k]) for k in dm.PARTITIONS] == [600, 200, 200]
    assert [int(y[parts[k]].sum()) for k in dm.PARTITIONS] == [60, 20, 20]
    assert len(set(np.concatenate(list(parts.values())))) == 1000
    again = dm.partition_indices(y)
    assert all(np.array_equal(parts[k], again[k]) for k in parts)
    with pytest.raises(ValueError):
        dm.partition_indices(np.array([1] + [0] * 20))


def test_fit_uses_development_only_and_allowed_features():
    data = dc.prepare_cohort(_raw()).data
    dev, held = data.iloc[:120].copy(), data.iloc[120:].copy()
    held["time_in_hospital"] = 1000.0
    held.loc[held.index[0], "num_medications"] = np.nan
    held["age"] = "[110-120)"  # unseen level tolerated
    pipe = dm.fit_development(dev)
    numeric = pipe.named_steps["prep"].named_transformers_["numeric"]
    expected = dev[list(dc.NUMERIC_PREDICTORS)].astype(float)
    assert np.allclose(numeric.named_steps["impute"].statistics_, expected.median())
    assert np.allclose(numeric.named_steps["scale"].mean_, expected.mean())
    assert list(pipe.feature_names_in_) == list(dc.PREDICTORS)
    assert not {"race", "gender", "y_true", "number_diagnoses"} & set(dc.PREDICTORS)
    p = dm.predict(pipe, held)
    assert np.isfinite(p).all() and ((p >= 0) & (p <= 1)).all()
    assert pipe.named_steps["model"].n_iter_[0] < 1000
    assert np.allclose(numeric.named_steps["scale"].mean_, expected.mean())  # unchanged by predict


def test_age_parsing_and_weights():
    ages = ["[50-60)", "[60-70)", "[90-100)", "Unknown", "?", None, "75"]
    assert list(dm.age_weights(ages)) == [1, 3, 3, 1, 1, 1, 1]


def test_age_enriched_subset_is_unmodified_no_replacement_half():
    frame = pd.DataFrame({"row_id": [f"cmp-{i:03d}" for i in range(101)],
                          "age": ["[60-70)", "[20-30)"] * 50 + ["Unknown"],
                          "y_true": [0, 1] * 50 + [0], "y_prob": np.linspace(0, 1, 101)})
    sub = dm.age_enriched_subset(frame)
    assert len(sub) == 50 and sub["row_id"].is_unique
    pd.testing.assert_frame_equal(
        sub, frame[frame.row_id.isin(sub.row_id)].reset_index(drop=True))
    pd.testing.assert_frame_equal(sub, dm.age_enriched_subset(frame.sample(frac=1, random_state=1)))
    relabeled = dm.age_enriched_subset(frame.assign(y_true=1 - frame.y_true))
    assert list(relabeled.row_id) == list(sub.row_id)  # outcomes never used


def test_build_is_deterministic_and_exports_no_source_ids():
    raw = _raw()
    files, manifest = bd.build(raw)
    files2, manifest2 = bd.build(raw.sample(frac=1, random_state=3))
    assert files == files2 and manifest == manifest2
    header = files["demo_reference.csv"].split(b"\n")[0].decode().split(",")
    assert header == ["row_id", "y_true", "y_prob", "age", "race", "gender", *dc.NUMERIC_PREDICTORS]
    assert [manifest["cohorts"][n]["n"] for n in sorted(files)] == [20, 40, 40]
