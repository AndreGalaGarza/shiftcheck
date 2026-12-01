# Synthetic test fixtures (T005)

All files in this directory are **synthetic**, hand-written, and contain no
real or sensitive records. They are used by routine tests only; no fixture is
downloaded or derived from the UCI source. Expected values were derived by hand
arithmetic (not copied from any implementation) and are asserted independently
in `tests/test_fixtures.py`.

Pairwise AUROC = fraction of (positive, negative) pairs with p_pos > p_neg,
ties counted as 0.5.

| File | Shape | Hand-derived expectations |
|---|---|---|
| `binary_labeled.csv` | n=4, y=[0,1,1,0], p=[.1,.8,.4,.7] | events 2, nonevents 2, prevalence 0.5, mean p 0.5, Brier 0.225, AUROC 0.75 |
| `auc_hand_example.csv` | n=4, y=[0,0,1,1], p=[.1,.4,.35,.8] | AUROC 0.75 |
| `auc_ties.csv` | n=4, y=[0,1,0,1], p=[.2,.2,.6,.6] | AUROC 0.5 (two tied pairs contribute 0.5 each) |
| `endpoints.csv` | n=4, y=[0,1,0,1], p=[0,1,0,1] | Brier 0, AUROC 1.0 (probabilities at 0 and 1 are valid) |
| `one_class_negative.csv` | n=4, all y=0, p=[.1,.2,.3,.4] | prevalence 0, Brier 0.075, AUROC undefined (one class) |
| `unlabeled_features.csv` | n=4, no y/p columns; blanks in age, race, gender | features-only; missing age/race/gender each present once |
| `mixed_reference.csv` | n=6, labeled; events 3 (rows 2,3,6) | prevalence 0.5, Brier 0.4/6 ≈ 0.0667; one missing age, race, gender each |
| `mixed_comparison_shifted.csv` | n=6, labeled, older ages; events 3 (rows 7,10,12) | prevalence 0.5, Brier 0.5/6 ≈ 0.0833; one missing age, race, gender each |
| `invalid_prob_out_of_range.csv` | p = -0.1 and 1.2 present | must be rejected (2 invalid rows) |
| `invalid_prob_nonfinite.csv` | p = NaN, Inf, blank | must be rejected (3 invalid rows) |
| `invalid_label_partial.csv` | one blank y among labeled rows | partial labels must be rejected in labeled mode |
| `string_labels_needs_positive.csv` | y in {yes, no} | requires an explicitly declared positive label; no guessed sign |
| `invalid_duplicate_headers.csv` | header contains `age` twice | must be rejected before pandas mangles names |
| `header_only.csv` | header, zero data rows | empty dataset must be rejected |

Event coding: the fixtures use explicit 0/1 labels except `string_labels_needs_positive.csv`,
which deliberately has no inferable positive class.
