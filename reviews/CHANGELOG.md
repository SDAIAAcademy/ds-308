# Changes

## 2027.5.0 (2026-12-20)

The course now promises only what it holds.

- Assessment: the supervised rewrite is no longer promised, because the course holds no findings list or marking guide for it. Its 20% is shared between the other two parts: the decision memo counts for 45% and the live briefing with its questions for 55%. Passing stays at 70% overall and at least 60% on the live briefing. Changed in the README, on `agenda`, `rubric` (notes) and `course-result` (capstone day), and in the notes of day 3.
- Capstone day: the 45 minutes of the rewrite go to the briefings and the panel's review.
- AI policy: AI stays off in Lab 1.1, and the briefing and its answers stay unaided.
- No slide id, checkpoint key, outcome, practice question, data file or lab code changed.

## 2027.4.0 (2026-12-20)

Corrections after a check of every figure and statement against the full run of the labs. No measured number, lab computation, data table, checkpoint key or practice-bank key changed.

- Corrected: the title of the rebuilt monthly report (`series-break-after`, Lab 2.1) now says that about half of the July jump is a new definition of missed. It said that the jump was not more patients missing, but 2.0 of the 4.3 points are a rise on the old definition. The task, the solution, the change notes and the answer key of Lab 2.1 say the same.
- Corrected: two model answers in the solution of Lab 3.4. U2 says that most of the gain is refilled slots; U5 says that the case is a bet with a positive expected value and about a 1 in 5 chance of falling short.
- Corrected: word counts. The reference memo has 571 words (`two-pages`, `not-the-memo-aloud`, the answer key, checkpoint 1 of Lab 3.3); the script in the solution of Lab 3.3 has 331 words, 2.9 minutes.
- Corrected, trainer notes: `say-what-is-not-known` no longer says that its passage is in the reference script; `mix-shift-total` no longer says that the new booking rule opened appointments up to 60 days ahead, since bookings already ran to 75 days.
- Corrected, capstone: the 3.0 minutes on rural re-routed routes is the change against unchanged rural routes (finding K02, the answer key, the notes of `what-the-panel-looks-for`).
- Changed: one weak option in each of `check-series-break`, `check-reversal` and the practice question `uncertainty-restate-test`, so that only the key fits. Keys and positions unchanged.

## 2027.3.0 (2026-12-20)

Pacing pass: each term is introduced where the course first needs it, and slides reveal their points in the order the trainer speaks them. No topic, dataset, measured number, lab code, checkpoint key or practice-bank key changed.

- Added: day 1 opens with a map of the course (`course-map`) and one line on each idea it assumes (`course-assumes`): the randomised pilot, the control arm, the effect in percentage points, the 95% interval and significance. Recap lines for the bootstrap and the expected value.
- Changed: a slide that asks the room to predict no longer shows the answer first: its heading is a question or names the topic, and the finding is the last reveal. Kickers name ideas, not lab steps, and the trainer notes follow the presses.
- Changed: `title-states-finding` keeps one before-and-after pair (the lead-time chart); the July title stays on `series-break-after`.
- Changed: `natural-frequencies` starts from the percentages and reveals the counts; `mix-shift-total` shows the total before the bands; `proxy-moved-more` and `priced-on-objective` hold back the results on slots served.
- Changed: the summary of day 3 session 2 asks its questions instead of answering them.
- Changed: README outcomes LO3 to LO5 now match the manifest. One sentence of Lab 2.3 and five sentences of the practice questions are reworded so that no term comes before its introduction; no key changed.
- Fixed: the closing slide names only courses that are live.
- Fixed: `who-could-be-harmed` says what the 31.4% counts (appointments for patients aged 60 or over with no mobile); `breakeven-recall` no longer gives the margin over the break-even as 0.1 points (it is about 0.2 before rounding); the honest version in `misleading-emphasis` says by how much five of six clinics improved; the first assumption in `assumptions-under-it` has a threshold (2 points).
- Changed: the three grounds for a discard are now the last reveal of `context-is-not-discard`, after the cases that show them.

## 2027.2.0 (2026-12-14)

Source: alignment of the data-science track, so that this course starts where DS-203 ends and covers the communication topics it owns.

- Case names (rule: no invented proper names for case organisations, no real places): the case organisation is now "a regional public health cluster", the capstone's "a regional education directorate", and the districts in the appointment data are coded D-01 to D-08 (D-08 is the small village of finding F09). The helper module is now `health.py`, and quick mode is `HEALTH_QUICK=1`. The data was regenerated from the same seed: every value is unchanged, only the labels.
- Re-aimed: day 2 session 1 is now "Titles, reference lines and breaks". Chart choice and decluttering are left to DS-203 (one recall slide, `recap-marks-encodings`). New slides `reference-lines`, `series-break-before`, `series-break-why`, `series-break-after` and checkpoint `check-series-break`; removed `remove-what-does-not-serve`, `monthly-before-after`, `mobile-after` and `check-explanatory`.
- Lab 2.1 rewritten: a finding title and a reference line on the lead-time chart, and a labelled break where the monthly report's definition of missed changed (new data `monthly_report.csv`).
- Added: two slides on mix shift in day 2 session 4 (`mix-shift-total`, `mix-shift-brief`, new data `phase_one_bands.csv`); the day 3 review checkpoint `review-day2` now tests it.
- Replaced: day 3 session 2 "Checking AI-drafted material" is now "Significance, value and the stated objective": ten new slides from `breakeven-recall` to `check-value`, and a new Lab 3.2 (`D3_2_value_and_objective`). The old lab, its data and its slides are removed.
- Revised to match: the reference memo, the briefing script, practice answer C2 and the slides that quote them now price reminders on slots that served a patient (SAR 44 per extra visit); the unseen challenges U1, U2 and U5 and the answer key follow.
- Capstone: the verification log becomes the number ledger; the rubric names value against cost; weights unchanged.
- Outcomes LO3, LO4 and LO5 reworded for the new scope.
- Questions: 16 exam-style practice items added; 4 retired (`verify-invented`, `verify-narrowed`, `verify-95`, `chart-zero-baseline`); `chart-remove-legend` moved to session 2; `defend-shape` revised; 15 wrong options lengthened so that the key is not the longest option.
- Review fixes: `series-break-why` now splits July's 4.3 points as 2.3 for the new definition and 2.0 on the old one (the 2.5 is the three-month average), and the answer key says the same; the notes of `memo-after-check` give 90% of the 4.0-point rise as 3.6 points. `significance-vs-value` and `expected-value` now say they build on DS-201, `mix-shift-total` recalls DS-203's fixed-mix rate, and the notes of `request-is-not-decision` place the frame after DS-310's framing before analysis.
