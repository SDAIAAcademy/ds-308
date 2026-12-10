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
| Dermatology | 0.3 points, 301 appointments, interval -8.1 to 8.8 | F03 |

## Planted problems and the lab that finds each

| Planted | Where | Found in |
|---|---|---|
| Thursday "best weekday", 5.9 points: the best of seven, picked after the fact | F06, `pilot.csv` `reminder_weekday` | Lab 1.3 step 3 |
| Repliers miss 3.0%: self-selection, not an effect | F07, `replied_confirm` | Lab 1.3 step 3 |
| Lobby wait 34 minutes: true, another decision | F08 | Lab 1.3 |
| Wadi Al-Ghaf, 2 of 7: a small cell to suppress | F09, `district` | Lab 1.3 |
| Intern's model (area under the curve 0.71): not an option | F14 | Lab 1.3 |
| Dermatology shows no effect: a small, noisy subgroup | F03 | Labs 1.3 and 2.4 |
| The effect fades in weeks 9 to 12 | F10, `week` | Labs 1.2, 2.2 and 2.4 |
| Patients without a mobile were excluded from the pilot | F05 | Labs 1.2, 2.4 and 3.1 |
| Seven errors in Raqim's summary | `raqim_summary.md`, `reference/raqim_errors.json` | Lab 3.2 |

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

- **Lab 2.1.** Miss rate by lead-time band 11.4%, 18.6%, 21.7%, 27.4%; monthly miss rate 18.3% to
  22.0%; share without a mobile by age band 5.0%, 2.8%, 5.5%, 20.3%, 51.3% (75 or over). The
  third chart surprises: the analysts drew counts, which hid the share.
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

- **Lab 3.1.** Reference sections: `reference/memo_sections.json`; the full reference memo is
  `data/reference_memo.md` (504 words, every number in the ledger). The checks: the
  recommendation leads with the action and fits 90 words; three evidence points each name a
  finding; every number traces to the ledger.
- **Lab 3.2.** Raqim's summary holds seven planted errors (`reference/raqim_errors.json`): 5,200
  appointments (altered, truth 5,012); "a reduction of 46%" (wrong unit: 4.6 points, relative 25%);
  interval 4.0 to 5.2 (altered, truth 2.5 to 6.6); "Every clinic benefited" (overstated:
  Dermatology 0.3 points); SAR 22 (altered, truth 31); SAR 3.2 million a year (invented); 21% without
  a mobile (altered, truth 11.9%). Eight of the fifteen numbers extracted are not in the ledger;
  "95%" is the interval's level, not an error.
- **Lab 3.3.** Reference script 325 words: 2.8 minutes at 116 words a minute (a 58-word paragraph
  read in 30 seconds). The answer and a number fall in the first 30 seconds.
- **Lab 3.4.** Practice types are in `reference/challenge_types.json`; C5 (emergency admissions)
  cannot be answered from the evidence. The five unseen challenges and what a strong answer holds
  are in `solutions/unseen_challenges.md`: keep that page off the screen.

## Capstone: Al-Sarawat Education Directorate

Data in `labs/capstone/data/`, from the same generator (seed 570). Planted:

| Finding | What it is | Where it belongs |
|---|---|---|
| K01 | Re-routed rides changed by -7.8 minutes against unchanged routes (interval -9.3 to -6.4) | The main claim |
| K02, K03 | Rural re-routed routes: only -3.0 minutes, and students riding over 60 minutes rose from 53 to 61 | Who could be harmed; the directorate's rule on the longest ride |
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
