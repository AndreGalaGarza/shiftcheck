# Owner-only steps: evaluation, video, submission

Deadline: **Thursday, December 17, 2026, 3:30 p.m. America/Detroit** (firm).

## 1. Before recording
- [ ] Run the four tasks in `utility-evaluation.md`; record results; sign.
- [ ] V7: check the UCI page, license, your own `sha256sum`, predictor timing.
- [ ] Skim methodology, limitations and README; try one upload of a fixture and
      open the downloaded CSVs.
- [ ] Decide whether the instructor must be told about the two deviations in
      `spec-deviations.md`.

## 2. Video (5–10 minutes, real screen, your narration)
| Min | Show |
|---|---|
| 0–1 | Problem and user: AUROC can look similar while probabilities differ |
| 1–3.5 | Demo original comparison, then age-enriched: results clear, rerun, shared bins, per-bin table, what you observed (a small or unclear difference is a valid answer); say it is constructed and overlapping |
| 3.5–5.5 | Stress (−1, 1) and (0, 2): AUROC unchanged, Brier/calibration change; artificial |
| 5.5–7 | Subgroups, distribution shift, a CSV download, an unlabeled upload showing N/A |
| 7–9 | Your agentic workflow; one failure caught by verification (see `agentic-evidence.md`); how you checked numbers yourself |
| 9–10 | Limitations |

Quote numbers only from your own screen. Do a 30-second audio test, review
captions, upload (unlisted/public YouTube or U-M-accessible MP4), and check the
link in a private window.

## 3. Submission
- [ ] `git status` clean, CI green on the commit you demonstrate.
- [ ] README states "not deployed" with reason; check how Canvas handles the
      third (deployment) URL under that exception, or deploy yourself.
- [ ] Add AI-use disclosure wherever the course requires it.
- [ ] Submit repository URL, video URL and deployment-URL handling in Canvas;
      keep the receipt.
- [ ] If you can, verify the November 23 checkpoint receipt (do not resubmit).
