# Changes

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
