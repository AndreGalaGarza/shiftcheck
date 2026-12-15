# Video outline (5–10 minutes; target about 8)

Record your actual screen and narrate in your own words. The numbers below are
agent-verified (`core-verification.md`, code and data as committed); confirm
each on screen. Fill the blanks only after your own evaluation. Re-record
numbers if the data or model changes.

| Time | Screen | Talking points |
|---|---|---|
| 0:00–0:45 | Title and privacy banner | Who: analysts checking an existing risk model's probabilities. Question: can AUROC look similar while probability quality differs? Not clinical decision support |
| 0:45–1:30 | Demo mode captions | UCI 1999–2008 data; 30-day readmission; fixed logistic model fitted offline on development patients only; eight predictors (say why `number_diagnoses` is out) |
| 1:30–3:30 | Original comparison → Run → Performance, Calibration. Switch to age-enriched (results clear) → Run | Reference n 14,304: Brier 0.0655, AUROC 0.653. Original n 14,304: 0.0654, 0.639. Age-enriched n 7,152: 0.0698, 0.638; age 60+ 81.9% vs 66.8%; prevalence 7.80% vs 7.22%. Same reference bins. Constructed, overlapping subset; no significance or temporal claim. My observation: ______ |
| 3:30–5:00 | (a,b) = (0,1), then (−1,1), then (0,2); Stress Testing tab | Identity: no change. (−1,1): mean risk 0.0302, Brier 0.0727. (0,2): 0.0106, 0.0752. AUROC stays 0.6380. Artificial transformation; Brier need not worsen in general. My observation: ______ |
| 5:00–5:45 | Performance tab, 95% intervals; Calibration tab (error bars, slope) | New: bootstrap/Wilson intervals, calibration-in-the-large, intercept and slope, average precision. Honest message: reference vs original and age-enriched AUROC/Brier differences all have intervals that include 0 (e.g. AUROC −0.0145 [−0.0396, 0.0102]); the age-enriched subset overlaps the original so no contrast between them is formed. Stress (−1,1) moves calibration-in-the-large 0.027 → 1.027 while AUROC stays 0.6380. Simulation: AUROC interval undercovers with few events (docs/simulation/INTERPRETATION.md). *Confirm every number on screen* |
| 5:45–6:30 | Subgroups (age), Distribution Shift, Downloads | Small-group warnings and N/A AUROC; KS of predicted probability about 0.10 and age TVD about 0.15 (read exact values on screen); descriptive only; aggregate CSV only |
| 6:30–6:50 | Two-dataset mode with fully unlabeled fixture | Shift still works; outcome metrics say N/A with a reason |
| 6:50–8:30 | Terminal, GitHub history, CI | Agentic workflow: spec → plan → agent edits, tests, commits. One lesson in detail, e.g. CI red for 17 runs while local tests passed (hidden cached file), the unreadable reliability axes that only a real browser showed, or the test that wrongly required a seeded 95% interval to contain the truth (tutorial §4.5). How I checked numbers myself: ______ |
| 8:30–9:15 | `limitations.md` | Historical data, internal holdout, modest discrimination, intervals assume independent rows and are descriptive, no fairness or clinical claims, public demo at shiftcheck.streamlit.app (third-party hosting; public or synthetic data only) |

Before upload: 30-second audio test; watch the whole file; length 5–10 minutes;
captions reviewed; no personal data, tokens or notifications visible; link opens
in a private window.
