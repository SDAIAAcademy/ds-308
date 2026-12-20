# Answer key for trainers

Data Storytelling and Decision Briefings (DS-308). All data is synthetic and written by
`labs/prepare_data.py` (seed 569, standard library only, the same bytes on every run). The
reference answers the safety-net cells load are in `labs/data/reference/`.

## The case in numbers

| Number | Value | Where |
|---|---|---|
| 2025 appointments, six clinics | 30,000 | `appointments_2025.csv`, F11 |
| Missed in 2025 | 5,901 (19.7%) | F11 |
| Missed, booked under 7 days / over 30 days ahead | 11.4% / 27.4% | F04 |
| Appointments without a registered mobile | 11.9%; they missed 24.0% | F05 |
| Aged 60 or over without a mobile | 31.4% | F05 |
| Pilot appointments, randomised | 5,012 in 12 weeks | `pilot.csv`, F01 |
| Miss rate, control / reminder | 18.6% / 14.0% | F01 |
| Effect | 4.6 points, 95% interval 2.5 to 6.6 | F01 |
| Relative reduction | 25% | ledger |
| Cost per extra attended visit | SAR 31 (21 to 56 across the interval); ceiling SAR 60 | F02, `costs.json` |
| Break-even effect at the ceiling | 2.4 points | ledger |
| Effect by four-week block | 6.2, 5.7, 1.9 points | F10 |
| Dermatology | 0.3 points, 301 appointments, interval -8.1 to 8.8; one extra message pays above 0.12 points | F03, `costs.json` |
| Slots that served a patient, control / reminder | 80.6% / 83.8%: a gain of 3.2 points (1.1 to 5.3) | `pilot.csv` status and `slot_refilled`, ledger |
| Priced on slots served | SAR 44 per extra visit; expected net value SAR 239,000 a year; 22% chance below the break-even | ledger, `reference/value_objective.json` |
| Reminders for bookings over 30 days ahead only | 5.8 points (0.9 to 10.8), 1,141 appointments; SAR 106 per extra visit | ledger |
| Monthly report, June to July 2025 | +4.3 points, of which 2.3 is the new definition (about 2.5 over the three months counted both ways) | `monthly_report.csv`, `reference/chart_findings.json` |
| Mix shift, Q4 2025 to Q1 2026 (rehearsal) | total 19.3% to 20.4%, every band lower, 18.0% at the Q4 mix | `phase_one_bands.csv`, `reference/mix_shift.json` |

## Planted problems and the lab that finds each

| Planted | Where | Found in |
|---|---|---|
| Thursday "best weekday", 5.9 points: the best of seven, picked after the fact | F06, `pilot.csv` `reminder_weekday` | Lab 1.3 step 3 |
| Repliers miss 3.0%: self-selection, not an effect | F07, `replied_confirm` | Lab 1.3 step 3 |
| Lobby wait 34 minutes: true, another decision | F08 | Lab 1.3 |
| District D-08 (a village), 2 of 7: a small cell to suppress | F09, `district` | Lab 1.3 |
| Intern's model (area under the curve 0.71): not an option | F14 | Lab 1.3 |
| Dermatology shows no effect: a small, noisy subgroup | F03 | Labs 1.3 and 2.4 |
| The effect fades in weeks 9 to 12 | F10, `week` | Labs 1.2, 2.2 and 2.4 |
| Patients without a mobile were excluded from the pilot | F05 | Labs 1.2, 2.4 and 3.1 |
| About half of the July jump in the monthly report is a change of definition (2.3 of 4.3 points) | `monthly_report.csv` | Lab 2.1 step 4 |
| The total rises while every booking band falls: a mix shift | `phase_one_bands.csv` | Day 2 Session 4; Day 3 review |
| The miss rate moved more than slots that served a patient | `pilot.csv` `status`, `slot_refilled` | Lab 3.2 step 3 |
| A significant option that is not worth it; an unclear one that is | `pilot.csv` `lead_days`, `clinic` | Lab 3.2 steps 1 and 2 |

## Day 1

- **Lab 1.1.** Baseline: 30,000 appointments, 5,901 missed, 19.7%; 11.4% and 27.4% by lead time.
  The reference frame is `reference/frame.json`. Accept any decision written as a forward
  question with "do nothing" among three or more options and measurable criteria.
- **Lab 1.2.** Effect by block 6.2, 5.7, 1.9 points; 62% of slots cancelled ahead refilled; the
  no-mobile miss rate 24.0%. Reference order: chief executive, finance, patient experience,
  operations.
- **Lab 1.3.** Key: claims F01, F02, F05, F11, F13; context F03, F04, F10, F12; discards F06,
  F07, F08, F09, F14. Arguable: F03 or F10 as claims. Not arguable: F06, F07, F09 as anything
  but discards. Weekday effects run from 1.9 (Saturday) to 5.9 (Thursday) points.
- **Lab 1.4.** Reference headline (25 words) and three points: `reference/storyline.json`.

## Day 2

- **Lab 2.1.** Miss rate by lead-time band 11.4%, 18.6%, 21.7%, 27.4%, against the 2025 average of
  19.7% (the reference line). The published report rises 4.3 points from June (20.0%) to July (24.3%);
  in the three months counted both ways the new definition adds 2.3, 2.7 and 2.6 points (about 2.5), so in July
  2.3 of the 4.3 points is the new definition and 2.0 is a rise on the old one (22.0% against 20.0%).
  Accept any rebuild that keeps both segments, labels each definition and marks July; reject a
  joined line, a footnote only, or dropped months.
- **Lab 2.2.** Miss rates by block, no reminder and with a reminder: 18.7 and 12.5, 19.1 and 13.4,
  17.9 and 16.0 (gaps 6.2, 5.7, 1.9 points). The last block's interval crosses zero (-1.7 to 5.5):
  "reminders stopped working" is not supported; "check monthly" is.
- **Lab 2.3.** 4.6 points (2.5 to 6.6), bootstrap 2.6 to 6.5 with 4,000 resamples (2.6 to 6.4
  with 400 in quick mode). Per 100: 19 and 14 missed, 5 fewer (3 to 7); per 1,000: 186 and 140,
  46 fewer (25 to 66).
- **Lab 2.4.** Annual cost SAR 673,302, as in the ledger;
  break-even 2.4 points; scenarios SAR 31, 56 and 76 per extra visit (pilot, low end, weeks 9
  to 12); patients without a mobile 11.9% of appointments, 24.0% missed; call fallback SAR
  289,413 a year.

## Day 3

- **Lab 3.1.** Reference sections: `reference/memo_sections.json` (the Session 1 draft, SAR 31 per
  extra visit on missed appointments); the full reference memo, `data/reference_memo.md` (571 words,
  every number in the ledger), is the memo after the Lab 3.2 revision. The checks: the
  recommendation leads with the action and fits 90 words; three evidence points each name a
  finding; every number traces to the ledger.
- **Lab 3.2.** Far-ahead only: 5.8 points (0.9 to 10.8), clearly above zero, at SAR 106 per extra
  visit (fee spread over 22.0% of the reminders). Dermatology: 0.3 points (-8.1 to 8.8), not
  significant, but one extra message pays above 0.12 points. Slots that served a patient: 80.6% and
  83.8%, a gain of 3.2 points (1.1 to 5.3), against 4.6 fewer missed: reminded patients cancelled
  ahead more often (6.1% against 2.1%) and 62% of cancelled slots were refilled. Priced on slots
  served: SAR 44 per extra visit; expected net value about SAR 239,000 a year; about 21% of 10,000
  normal draws (seed 4) fall below the break-even (the ledger's 22% is the exact normal
  probability). On missed appointments the same chance is about 2%. Stretch: at 90% refilled, 4.2
  points and SAR 34. The revised lines are in `reference/value_objective.json`.
- **Lab 3.3.** The solution's script has 331 words: 2.9 minutes at 116 words a minute (a 58-word paragraph
  read in 30 seconds). The answer and a number fall in the first 30 seconds.
- **Lab 3.4.** Practice types are in `reference/challenge_types.json`; C5 (emergency admissions)
  cannot be answered from the evidence. The five unseen challenges and what a strong answer holds
  are in `solutions/unseen_challenges.md`: keep that page off the screen.

## Capstone: the education directorate

Data in `labs/capstone/data/`, from the same generator (seed 570). Planted:

| Finding | What it is | Where it belongs |
|---|---|---|
| K01 | Re-routed rides changed by -7.8 minutes against unchanged routes (interval -9.3 to -6.4) | The main claim |
| K02, K03 | Rural re-routed routes: only -3.0 minutes against unchanged rural routes, and students riding over 60 minutes rose from 53 to 61 | Who could be harmed; the directorate's rule on the longest ride |
| K04 | On-time arrival up 5.1 points | Supporting claim |
| K05, K06 | SAR 372,150 saved over the term on 36 routes, against a SAR 210,000 licence a term | The finance test; scaling to 110 routes is an assumption to state |
| K07 | Driver aged over 50, 11 minutes: one of eight groups compared | Discard: picked after the fact |
| K08 | Route R087, 4 students | Discard: a small cell |
| K09 | The vendor's brochure, 25% shorter | Discard: not evidence |
| K10 | Driver turnover 14% | Discard: another decision |
| K11 | Survey, 77% satisfied, 6% response | Context at most |
| K12 | Girls' and boys' routes, within the noise | Context or discard |

A strong memo recommends the tool for urban routes (or all routes with a rural exception or a stop-merging rule),
states the rural harm against the 60-minute rule, prices the licence against the savings, and says what it cannot
know (for example, how the tool performs in a term with different enrolment). Several verdicts are defensible; the
rubric scores the reasoning.
