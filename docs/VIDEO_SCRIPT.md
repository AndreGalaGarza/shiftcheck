# SHIFTCheck video presentation script

**Status: APPROVED. On 2026-12-16 the owner confirmed having personally read, reviewed, understood and approved this complete script** (chat statement). Drafted by Claude Code at the owner's direction from the committed code, verified results and development records. Target length about 9 minutes (course requirement: 5 to 10).

Read aloud **only** the quoted lines under "NARRATION". Everything else is instructions.

## Recording preparation (do not read aloud)

**Tabs, in this order, in one private/incognito window**

1. App: <https://shiftcheck.streamlit.app/>
2. Repository: <https://github.com/AndreGalaGarza/shiftcheck>
3. CI runs: <https://github.com/AndreGalaGarza/shiftcheck/actions>
4. Failed runs: <https://github.com/AndreGalaGarza/shiftcheck/actions?query=is%3Afailure>
5. Development record: <https://github.com/AndreGalaGarza/shiftcheck/blob/main/docs/agentic-evidence.md>
6. AI usage: <https://github.com/AndreGalaGarza/shiftcheck/blob/main/AI_USAGE.md>
7. This script: <https://github.com/AndreGalaGarza/shiftcheck/blob/main/docs/VIDEO_SCRIPT.md>

**Test files** (synthetic, only for section 8): `%USERPROFILE%\shiftcheck-testfiles\mixed_reference.csv` and `unlabeled_features.csv`.

**Starting state**

- Tab 1 freshly loaded. The app opens in **Standalone labeled upload** mode; leave it there. You click "Built-in demonstration" on camera.
- Do not click anything else first. Defaults are correct: bins 10, subgroup `age`, intercept shift 0, scale 1.
- If the app says it is asleep, click the button to wake it and wait before recording.
- Do one silent practice run of the clicks. Sections 3 and 5 take a few seconds to compute.

**Keep outside the recording region:** this script (second monitor, phone or printout), bookmarks bar, taskbar, other tabs, terminal, email and chat.

**Before you press record**

- Turn on Do Not Disturb.
- Browser zoom 110 to 125%, so table numbers are readable.
- Check free space on `C:` (at least 3 GB).
- Snipping Tool: `Win+Shift+R`, drag over the browser window, turn the **microphone on**.
- Record a 30-second test and play it back: voice audible, text readable, nothing private visible.

**Takes:** one take is fine. Each section starts from a stable screen, so you can record sections separately and join them.

---

## 1. The problem (0:00 to 0:45)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Show tab 1: the SHIFTCheck title and the red privacy warning.

**NARRATION — READ ALOUD**
> Hi, this is SHIFTCheck, my BIOSTAT 615 final project.
>
> Suppose a hospital analytics team has a model that predicts the chance of readmission. Before trusting it in a new group of patients, they need to check two things. Discrimination: does it rank higher-risk patients above lower-risk ones? That is what AUROC measures. And calibration: when it says eight percent, do about eight percent actually have the event?
>
> A model can keep the same ranking while its probabilities get much worse. SHIFTCheck shows both, side by side. It is for research and education, not for clinical decisions.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
Title "SHIFTCheck", subtitle, red warning about public or synthetic data.

## 2. Data and model (0:45 to 1:45)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Under **Mode**, click **Built-in demonstration**. Point the cursor along the gray captions.

**NARRATION — READ ALOUD**
> The built-in demonstration uses the UCI Diabetes 130-US Hospitals dataset, covering 1999 to 2008. The outcome is a readmission within thirty days, as recorded in that dataset.
>
> The pipeline keeps one random encounter per patient, then splits patients sixty, twenty, twenty into development, reference and comparison groups.
>
> The model is a fixed logistic regression with eight predictors: age, length of stay, counts of lab tests, procedures and medications, and prior outpatient, emergency and inpatient visits. It was fitted on development data only. I approved leaving out the number of diagnoses, because it may not be known at discharge.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
Header "Built-in demonstration", "Original held-out comparison" selected. Caption shows n = 14,304, age 60+ 66.8%, reference 67.1%.

## 3. Original comparison: performance (1:45 to 3:00)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Scroll down and click **Run Evaluation**. Wait for the tabs. Stay on **Performance**.

**NARRATION — READ ALOUD**
> First I compare the reference group with the original held-out comparison group.

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Scroll to the reference cohort's table and its 95% interval table. Then scroll to the comparison cohort's tables.

**NARRATION — READ ALOUD**
> In the reference group of about fourteen thousand patients, AUROC is 0.653, with a ninety-five percent interval from 0.636 to 0.669. That is modest. The Brier score, the average squared error of the probabilities, is 0.0655. In the comparison group, AUROC is 0.639 and the Brier score is 0.0654.
>
> The calibration slope, ideally one, is about 1.05 and 0.99.

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Scroll to **Reference versus evaluation: bootstrap differences**.

**NARRATION — READ ALOUD**
> The difference in AUROC is minus 0.0145, and its interval runs from about minus 0.040 to plus 0.010. It includes zero, so this does not establish a real difference.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
AUROC 0.6530 (0.6356 to 0.6694), Brier 0.0655. Comparison 0.6385, 0.0654. Difference −0.0145 (−0.0396 to 0.0102).

## 4. Calibration (3:00 to 3:30)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Click the **Calibration** tab. Scroll down to the reliability diagram.

**NARRATION — READ ALOUD**
> This is the reliability diagram. Patients are grouped into ten bins of predicted risk, with bin edges taken from the reference group only. Points on the dashed line are perfectly calibrated, and the bars are ninety-five percent Wilson intervals. Both groups stay fairly close to the line, with some departures in individual bins.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
Two sets of points with error bars around the diagonal.

## 5. The age-enriched comparison (3:30 to 4:35)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Scroll to the top. Click **Artificial age-enriched comparison**. The old results disappear. Click **Run Evaluation**, then stay on **Performance** and scroll to the comparison cohort and the differences.

**NARRATION — READ ALOUD**
> Changing the group clears the old results.
>
> This second group is constructed: half of the comparison group, sampled toward patients sixty and over, about 82 percent instead of 67. It is not real change over time.
>
> Here the Brier score is 0.0698 and AUROC is 0.638. My reading is this: compared with the original group, Brier went up slightly, from 0.0654, while AUROC was virtually unchanged, and the event rate rose from 7.2 to 7.8 percent. Brier depends on the event rate, so part of that increase reflects more events. Against the reference group, both difference intervals include zero, so we cannot conclude that performance deteriorated.

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Click **Distribution Shift**. Point to KS for predicted probability, then scroll to the categorical table and point to TVD for age.

**NARRATION — READ ALOUD**
> The shift tab does pick up the change in who is in the group. The KS statistic for predicted risk is about 0.10, and the total variation distance for age is about 0.15. These describe the inputs. They don't tell us whether the model got worse.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
n = 7,152; Brier 0.0698; AUROC 0.6380; differences −0.0150 (−0.0461 to 0.0164) and +0.0043 (−0.0019 to 0.0105). KS 0.0997; age TVD 0.1483.

## 6. Stress test (4:35 to 5:55)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Scroll up to **Stress testing**. Set **Intercept shift a** to **−1.0** (click the slider, then use the left arrow key 10 times). Leave scale at 1.0. Click **Run Evaluation**, then click **Stress Testing**.

**NARRATION — READ ALOUD**
> Now the stress test. I deliberately distort the age-enriched group's probabilities on the log-odds scale. This is artificial, and the screen says so. Outcomes stay the same.
>
> Shifting every log-odds down by one drops the average predicted risk from 7.6 percent to 3.0 percent, well below the 7.8 percent that actually happened. The Brier score rises from 0.0698 to 0.0727. But AUROC stays at 0.6380, because everyone keeps the same rank.

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Scroll to the regression rows (calibration-in-the-large), then the reliability diagram.

**NARRATION — READ ALOUD**
> Calibration-in-the-large moves from 0.03 to 1.03, meaning the predictions are now too low by about one unit of log-odds, and the points move away from the diagonal.

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Scroll up. Set **a** back to **0.0** (right arrow 10 times). Set **Positive scale b** to **2.0** (click it, right arrow 10 times). Click **Run Evaluation**, click **Stress Testing**.

**NARRATION — READ ALOUD**
> Next I double the log-odds instead. Average risk falls to 1.1 percent, the Brier score rises to 0.0752, the calibration slope halves to 0.53, and AUROC still doesn't move.
>
> So in both of these examples the ranking was preserved while the probabilities got worse. The higher Brier score and the distance from the diagonal are how we see that. It doesn't mean every transformation makes things worse; a good recalibration could improve them.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
(−1, 1): Brier 0.069777 → 0.072681, mean risk 0.076153 → 0.030168. (0, 2): Brier → 0.075177, mean risk → 0.010587, slope 0.5290. AUROC 0.638024 throughout.

## 7. Subgroups and export (5:55 to 6:25)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Click **Subgroups** and scroll to the comparison table. Then click **Downloads** and point at the buttons. Do not download.

**NARRATION — READ ALOUD**
> Results can be broken down by subgroup, here by age. Small groups are flagged, and when a group has no events, AUROC is shown as not available instead of a made-up number.
>
> Downloads contain summaries, not patient rows. That is still not automatically anonymous, since a group of one reveals that person's outcome.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
Age groups with warnings; youngest comparison group AUROC "N/A". Download buttons listed.

## 8. OPTIONAL: unlabeled data (about 40 s extra) — record only if you reach this point before 6:15

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Scroll up, click **Two-dataset comparison**. Upload `mixed_reference.csv` on the left and `unlabeled_features.csv` on the right. Reference: outcome `y_true`, probability `y_prob`. Evaluation: outcome **(no outcome column — fully unlabeled)**, probability **(no probability column — features only)**. Scroll down, tick the event confirmation box if it is needed, click **Run Comparison**.

**NARRATION — READ ALOUD**
> Often new data has no outcomes yet. With this small synthetic file, SHIFTCheck still compares the features, and it says why outcome metrics are unavailable rather than guessing them.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
A note that the evaluation cohort is fully unlabeled; Distribution Shift tab has values.

## 9. How it was built with agents (6:25 to 7:55)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Tab 2: show the repository files and commit count. Then tab 5: scroll slowly through the development record.

**NARRATION — READ ALOUD**
> I built this with agentic coding tools. I set the question and scope, decided, for example, against p-values and pass-fail alerts, and ran the acceptance checks. Claude Code did most of the implementation, testing, debugging and documentation. Codex added some implementation and independent checking. ChatGPT helped me coordinate, understand concepts and work through the checks, and an early tool, do-all, ran tasks.
>
> One useful pattern was having a second agent review the first. Claude Code wrote the input mapping, and Codex found that it accepted some ambiguous labels and probability values, fixed that, and added tests.

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Tab 4: show the failed runs.

**NARRATION — READ ALOUD**
> It did not all go smoothly. Seventeen automated runs failed on GitHub while the tests passed locally, because a cached data file was hiding a bug. The tests also missed a broken reliability diagram, whose axis was badly stretched. A screenshot from a real browser showed it. Later, during my own checks, I noticed the stress tables showed "not available" for intervals that the chart described, and that was fixed with a new test.

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Tab 3: show the latest green run.

**NARRATION — READ ALOUD**
> At the end there are 318 automated tests, and a separate script that recomputes the core results without the app's functions passed all 729 checks. I ran a numerical checker the agent prepared, computed one calibration bin's event rate by hand, 47 out of 1431, and checked the public app. ChatGPT helped with filtering the data and reviewing my screenshots and exported files.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
Repository, record, red runs, then a green run.

## 10. Limitations and close (7:55 to 8:55)

**ON-SCREEN ACTIONS — DO NOT READ ALOUD**
Tab 6 (AI usage), then tab 7 (this script), then back to tab 2.

**NARRATION — READ ALOUD**
> The main limitations: old data, a simple model, and internal holdouts rather than external validation. The age-enriched group says nothing about age causing anything. The cohort also does not remove stays that ended in death or hospice. Intervals only reflect sampling variation, and in our simulations the AUROC interval was too narrow when events were very rare. Shift measures can completely miss a change in how outcomes happen.
>
> The lesson I take from this project is that passing tests are not enough; you have to look at the running application and check the numbers independently.
>
> Finally, a disclosure: Claude Code drafted this script, and it is in the GitHub repository.
>
> I reviewed it and I understand what I have presented.

> SHIFTCheck asks not only whether a model ranks patients well, but whether its probabilities can be believed. Thank you.

**EXPECTED SCREEN STATE — DO NOT READ ALOUD**
AI usage page, script page, repository home.

---

## If something goes wrong (do not read aloud)

| Problem | What to do |
|---|---|
| App asleep or slow | Wake it, wait, restart the current section. |
| Results vanished | Expected after any control change. Click **Run Evaluation** again. |
| Tab jumped back to Performance | Click the tab you need again. |
| Slider overshot | Click the slider and use the arrow keys, 0.1 per press. |
| Numbers differ from "Expected" | Stop. Check mode, cohort, bins 10, subgroup age, a and b. If they still differ, do not record; ask for help. |
| Upload section misbehaves | Skip section 8. It is optional. |
| Running long | Skip section 8, then section 7. Keep sections 6 and 9. |

After recording: watch the whole file, confirm the length is between 5 and 10 minutes, review captions, and test the video link in a private window.
