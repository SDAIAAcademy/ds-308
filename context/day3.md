---
course: "Data Storytelling and Decision Briefings"
code: "DS-308"
version: "2027.2.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-308/slides/day3.html"
---

# Data Storytelling and Decision Briefings

## Day 3: Brief and defend

The two-page memo, the numbers checked, the briefing defended

#### [day3#title] Brief and defend

*SDAIA Academy · Data Storytelling and Decision Briefings*

Day 3: The two-page memo, the numbers checked, the briefing defended

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-308

#### [day3#agenda] Brief and defend

*Today*

- **Session 1 · The two-page memo**: A memo the decision maker can act on: recommendation, evidence, uncertainty, alternatives, what to monitor, limits
- **Session 2 · Significance, value and the stated objective**: A clear effect can be worth less than it costs and an unclear one can be a good bet; decide on expected value, measured on what the decision maker asked for
- **Session 3 · Spoken briefings**: A briefing is not the memo read aloud: answer first, signposts, timing, and saying what is not known
- **Session 4 · Handling hard questions**: Answer, evidence, limit; and when the evidence cannot answer, say so and say how you would find out

#### [day3#review-day2] The total rose while every band fell. What do you brief?

*Review of Day 2*

**Question:** In phase one's first quarter every booking band was missed less, yet the total rose from 19.3% to 20.4%. Far-ahead bookings went from 22% to 45%; at last quarter's mix the rate is 18.0%. What do you say first?

- A. Missed appointments rose 1.1 points, so phase one is not working
- B. Every band was missed less; at last quarter's mix the rate fell to 18.0%
- C. Report only the like-for-like 18.0% and leave the total out
- D. The rate fell about 1.4 points, the average of the four band changes

### Session 1: The two-page memo

#### [day3#s1] The two-page memo

*Session 1*

- Write a recommendation paragraph that leads
- Support it with three points, each with its number and source
- Trace every number to the number ledger

Course map: Day 3 of 3, session 1 of 4

#### [day3#memo-anatomy] Six sections, in the order the decision maker needs them

*The two-page template*

| Section | What it holds |
| --- | --- |
| 1. Recommendation | What to do, by when, at what cost: the answer first |
| 2. Evidence | Three points, each one claim with its number and source |
| 3. Uncertainty | The range in natural frequencies; the assumptions that matter |
| 4. Alternatives considered | Each option, and why it was not chosen |
| 5. What we will monitor | The measure, the threshold, who checks |
| 6. Limits and who could be harmed | What the analysis cannot say; who could be left behind |

#### [day3#recommendation-leads] The first paragraph must be enough to decide

*Section 1, from the reference memo*

- Buy the text-reminder platform and send a reminder before every outpatient appointment, in two phases, with a phone call for patients who have no registered mobile. In the pilot, reminders cut missed appointments by 4.6 points, at about SAR 31 per extra attended visit, under finance's ceiling of SAR 60. We will check the effect every month and return to the committee if it falls below 2.4 points.

- The action first; then the one number, the cost against the test, the protection, the condition

#### [day3#evidence-points] Each evidence point: one claim, its number, its source

*Section 2*

1. **Missed appointments are a large, steady loss.** 5,901 of 30,000 missed in 2025. (F11, F04)
2. **Reminders work.** Randomised, 5,012 appointments: 18.6% missed without, 14.0% with. (F01)
3. **They pay for themselves.** About SAR 31 per extra visit; SAR 56 at the low end. (F02, F13)

> **The source in brackets** lets a reviewer audit a claim in seconds.

#### [day3#number-ledger] Every number in the memo comes from one list, with its unit and its source

*The number ledger*

| name | value | unit | source |
| --- | --- | --- | --- |
| `effect_pp` | 4.6 | points | F01 |
| `cost_per_visit` | 31 | SAR | F02; costs.json |
| `breakeven_pp` | 2.4 | points | costs.json; computed |
| `nomobile_share` | 11.9 | % | F05 |

Four of the 52 rows of `labs/data/ledger.csv`.

#### [day3#trace-every-number] Trace every number before anyone else reads the draft

*Lab 3.1, step 4*

```python
# file: Lab 3.1
draft = rec + "\n" + "\n".join(ev)
missing = U.untraced(draft)
U.check(not missing,
        "every number is in the ledger")
```

- Lists each number with the ledger entry it matches
- A number with no match is a typo, a rounding the ledger lacks, or a number nobody approved
- Fix it, or add it to the ledger with its source: never leave it untraced

#### [day3#monitor-and-limits] What you will monitor, and who could be harmed, are part of the recommendation

*Sections 5 and 6*

- **Monitor.** The monthly gap between clinics with and without reminders in phase one; review below 2.4 points two months running. The miss rate of patients without a mobile (24.0% in 2025) must not rise.
- **Limits and harm.** 11.9% of appointments had no mobile; the pilot could not include them. Calls cost about SAR 289,413 a year and are untested. Dermatology: too few to decide.

#### [day3#two-pages] Two pages forces the choices a decision maker would otherwise make for you

*The limit is the point*

- **578** words in the reference memo
- **6** sections
- **0** numbers outside the ledger

> **What goes wrong.** Filling two pages because they are there. The limit is a ceiling, not a target.

#### [day3#check-memo] A number in your draft is not in the ledger. What do you do?

*Checkpoint*

**Question:** Your evidence section says "about SAR 30 per extra visit". The ledger holds 31. The memo goes to the committee tomorrow.

- A. Keep 30: it is close enough and easier to say
- B. Remove the cost from the evidence section and keep the rest
- C. Change the ledger to 30 to match the memo
- D. Write 31, or get a rounded figure approved and added to the ledger

#### [day3#lab-3-1] Recommendation and evidence

Lab 3.1 · 25 min

Draft the memo's recommendation and evidence sections from the two-page template, with every number traced to the number ledger.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D3_1_decision_memo.ipynb)

- [ ] Read the template and the reference storyline (3 min)
- [ ] Write the recommendation paragraph (7 min)
- [ ] Write the evidence section: three points (8 min)
- [ ] Trace every number to the ledger (5 min)
- [ ] Check the length and save (2 min)
- [ ] ✱ Stretch: Draft the alternatives section

### Session 2: Significance, value and the stated objective

#### [day3#s2] Significance, value and the stated objective

*Session 2*

- Tell whether a result is significant from whether it is worth its cost
- Weigh an option by expected value and the chance of a loss, using the interval
- Measure the stated objective, not the proxy that moved most

Course map: Day 3 of 3, session 2 of 4

#### [day3#breakeven-recall] The memo's cost line clears yesterday's break-even by 0.1 points

*Recall from Day 2*

- **2.4** points: below it, an extra visit costs over SAR 60
- **2.5 to 6.6** points fewer missed appointments, the pilot's range
- **SAR 31** per extra visit in the Session 1 memo

Two checks: is a clear result a good buy, and was the right thing measured?

#### [day3#significance-vs-value] Significance asks "is it zero?"; value asks "is it worth what it costs?"

*Builds on DS-201: practical significance*

- **Significance.** Whether the interval excludes zero. "p < 0.05" is a convention about chance, not about price or size.
- **Value.** The gain times what one unit is worth, minus the cost, across the whole interval.

> **Rule.** Decide on expected value, with the interval beside it, not on p < 0.05.

#### [day3#clear-not-worth-it] Clear but not worth it: reminders for far-ahead bookings only

*Lab 3.2, step 1*

- **5.8** points fewer missed (0.9 to 10.8): clearly above zero
- **22.0%** of appointments are booked over 30 days ahead
- **SAR 106** per extra visit, against a ceiling of SAR 60

A fixed fee over a fifth of the reminders: almost twice the ceiling per visit.

#### [day3#unclear-worth-it] Unclear but worth it: the next message in Dermatology

*Lab 3.2, step 2*

- Dermatology alone: 0.3 points, between −8.1 and 8.8. Not significant
- With the platform bought, one more message costs SAR 0.07
- It pays above 0.07 / 60 = **0.12 points**

- **SAR 70** of messages per 1,000 appointments
- **SAR 2,760** of visits per 1,000, if it behaves like the cluster

#### [day3#expected-value] Expected value and the chance of a loss use the whole interval

*Builds on DS-201: expected value*

```python
# file: Lab 3.2 · step 4
net = 60 * gain / 100 * reminders - annual_cost
g = rng.normal(gain, se, 10_000)   # plausible gains
loss = ((60 * g / 100 * reminders - annual_cost) < 0).mean()
```

- Expected net value: the net value at the estimate
- Chance of a loss: the share of plausible gains below the break-even
- On missed appointments: about SAR 630,000 a year; 2 chances in 100 of a loss

#### [day3#stated-objective] The committee asked for visits; the pilot reported missed appointments

*Measure what was asked*

- **The proxy.** The missed-appointment rate: easy to count, and the pilot's headline.
- **The stated objective.** Slots that served a patient: the booked patient came, or the slot went to someone else. Finance pays per visit.

> **What goes wrong.** A reminder turns a miss into a cancellation; if nobody takes the slot, no extra patient is seen.

#### [day3#proxy-moved-more] Missed appointments fell 4.6 points; slots that served a patient rose 3.2

*Lab 3.2, step 3*

| In the pilot | Without a reminder | With a reminder |
| --- | --- | --- |
| Missed | 18.6% | 14.0% |
| Cancelled ahead | 2.1% | 6.1% |
| The booked patient came | 79.3% | 79.9% |
| Slot served a patient | 80.6% | 83.8% |

Most of the drop became cancellations, and 62% of cancelled slots were refilled. Gain: 3.2 points (1.1 to 5.3).

#### [day3#priced-on-objective] On slots served: SAR 44 per extra visit, and about a 1 in 5 chance of falling short

*The same option, priced on what was asked*

| Measure | Gain, points | SAR per extra visit | Expected net value a year | Chance below break-even |
| --- | --- | --- | --- | --- |
| Missed appointments | 4.6 (2.5 to 6.6) | 31 | about SAR 630,000 | about 2 in 100 |
| Slots that served a patient | 3.2 (1.1 to 5.3) | 44 | about SAR 239,000 | about 1 in 5 |

> **The decision.** Still worth buying, but not safe across the interval: phase one is the test.

#### [day3#memo-after-check] What changes in the memo before it goes out

*Lab 3.2, step 5*

| Section | Session 1 draft | After the check |
| --- | --- | --- |
| Evidence 3 | SAR 31 per extra visit | SAR 44, on slots that served a patient |
| Uncertainty | Under the ceiling across the range | 1 in 5 chance the gain is below 2.4 points |
| Alternatives | Far-ahead only: not priced | SAR 106 per extra visit |
| Monitor | The miss-rate gap | Slots served, and the refill rate |

The lever: at 90% of cancelled slots refilled, the gain would be about 4.2 points.

#### [day3#check-value] Significant, or worth it?

*Checkpoint*

**Question:** Far-ahead only: 5.8 points (0.9 to 10.8), SAR 106 per extra visit. Dermatology alone: 0.3 points (−8.1 to 8.8); a message there pays above 0.12 points. The ceiling is SAR 60. What do you recommend?

- A. Choose far-ahead only, since its effect is significant and Dermatology's is not
- B. Drop Dermatology from the rollout until a larger trial there shows a clear effect
- C. Reject far-ahead only as too costly, and keep Dermatology because a message costs little
- D. Use neither result, because both intervals are too wide for a decision

#### [day3#lab-3-2] Worth it, and on the objective

Lab 3.2 · 25 min

Price a clear option that is not worth it and an unclear one that is, recompute the pilot on slots that served a patient, weigh it by expected value, and revise the memo's evidence and monitoring lines.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D3_2_value_and_objective.ipynb)

- [ ] Clear but not worth it: reminders for far-ahead bookings only (5 min)
- [ ] Unclear but worth it: the extra message in Dermatology (4 min)
- [ ] The objective: slots that served a patient (6 min)
- [ ] Expected net value and the chance of falling short (6 min)
- [ ] Revise the memo's evidence and monitoring lines (4 min)
- [ ] ✱ Stretch: The gain in slots served if the clinics refilled 90% of cancelled slots

### Session 3: Spoken briefings

#### [day3#s3] Spoken briefings

*Session 3*

- Cut a memo to a timed spoken script
- Put the answer in the first 30 seconds
- Use timed feedback to revise a delivery

Course map: Day 3 of 3, session 3 of 4

#### [day3#not-the-memo-aloud] A briefing is not the memo read aloud: a listener cannot go back

*Speaking is a different text*

- **The memo.** 578 words, six headings, about fifty numbers. The reader skims, rereads, checks a figure.
- **The three-minute briefing.** 321 words, five signposts, a handful of round numbers, each said in words a listener can hold.

#### [day3#speaking-rate] Measure your own speaking rate before you write a timed script

*Lab 3.3, step 1*

- **58** words in the test paragraph
- **30 s** to read it at meeting pace
- **116** words a minute: 348 words in three minutes

#### [day3#spoken-structure] Answer, three reasons, one condition, the answer again

*A spoken structure*

1. **Answer** in the first 30 seconds, with one number
2. **First, second, third** one reason and one number each
3. **The condition** what you do not know, and how you will find out
4. **Close** the answer again, then questions

#### [day3#first-thirty-seconds] In 30 seconds the committee knows what you recommend and why it is affordable

*The opening of the reference script*

- "Chief Executive, my recommendation is to buy the text-reminder platform and send a reminder before every outpatient appointment, in two phases. In our pilot, reminders cut missed appointments by about 5 in every 100. Counting only the slots that served a patient, each extra visit cost about SAR 44, under finance's limit of SAR 60."

#### [day3#say-what-is-not-known] Name the gap before the panel finds it, and say how you will close it

*Saying what is not known*

- "The effect was smaller in the last four weeks of the pilot. That may be chance, and we do not know yet. So we will check slots served every month, and if the gain falls below 2.4 points two months running, I will come back to this committee."

> **Pattern.** What we see, what we do not know, what we will do, and when you will hear.

#### [day3#timed-feedback] Two peers, a timer and three questions after the briefing

*Lab 3.3, steps 4 and 5*

1. What was the recommendation?
2. Which number do you remember?
3. Where did you lose the thread?

> **Pass:** within 20 seconds of three minutes, and the recommendation heard correctly.

#### [day3#ten-minutes] Ten minutes to brief, five minutes of questions, unaided

*On the capstone day*

- **10** minutes of briefing, with your charts
- **5** minutes of questions from the panel
- **2** assessors score it, recorded

#### [day3#check-briefing] Your three-minute script runs four minutes. What do you cut?

*Checkpoint*

**Question:** At your speaking rate the script takes four minutes. You must be at three. Which cut is right?

- A. Speak faster through the evidence and keep every sentence
- B. Drop the condition about the fading effect
- C. Cut each reason to one number; keep the answer and the condition
- D. Drop the opening answer, since the close repeats it

#### [day3#lab-3-3] A three-minute briefing

Lab 3.3 · 25 min

Cut the memo to a three-minute spoken script with the answer in the first 30 seconds, deliver it against a timer and record your peers' feedback.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D3_3_spoken_briefing.ipynb)

- [ ] Measure your speaking rate (3 min)
- [ ] Cut the memo to a three-minute script (8 min)
- [ ] Put the answer in the first 30 seconds (4 min)
- [ ] Deliver it with a timer (6 min)
- [ ] Record the peers' feedback (4 min)
- [ ] ✱ Stretch: A one-minute version for a corridor conversation

### Session 4: Handling hard questions

#### [day3#s4] Handling hard questions

*Session 4*

- Classify a challenge by what it tests
- Answer with a direct answer, the evidence and its limit
- Say what is not known without losing the room

Course map: Day 3 of 3, session 4 of 4

#### [day3#question-types] Knowing what a question tests tells you which evidence to reach for

*What a challenge tests*

| Type | Example from the practice set |
| --- | --- |
| Evidence | How sure are you the effect is not just luck? |
| Cost | What if the effect is half what the pilot showed? |
| Scope | What happens to the patients who have no mobile? |
| Durability | Will the effect last after the first months? |
| Alternative | Why not remind only appointments booked far ahead? |
| Unanswerable | Will this reduce emergency admissions? |

#### [day3#answer-evidence-limit] A direct answer, the evidence, and its limit

*One shape for every answer*

- The finance director: "What if the effect is half what the pilot showed?"
- answer: At half the gain it would be well over the limit.
- evidence: The cost passes SAR 60 below 2.4 points; half of 3.2 is 1.6, about SAR 88 per visit.
- limit: That is why phase one is checked every month before phase two.

#### [day3#evidence-question] "Is it just luck?" is answered by the design, then the range

*Practice question C1*

- **Answer.** It is very unlikely to be luck.
- **Evidence.** Patients were randomised; the effect runs from 2.5 to 6.6 points, all above zero.
- **Limit.** That rules out chance as the whole story, not a smaller effect after rollout.

#### [day3#cannot-be-answered] "We do not know, and here is how we would find out"

*The question the evidence cannot answer*

- "We do not know. The pilot measured missed outpatient appointments, not admissions, so nothing in it can answer that. We could find out by linking phase one's reminded patients to their emergency visits over the following year, with the data protection officer's approval."

> **What goes wrong.** A plausible guess dressed as an answer: "probably, since fewer missed appointments means better care".

#### [day3#hostile-questions] Answer the question, not the tone

*When the tone is hard*

- Repeat the question in neutral words if it helps you and the room
- Give the direct answer in the first sentence, even if it is "no"
- Do not defend the analysis; show the evidence and its limit
- Bridge back to the recommendation in one sentence, then stop

#### [day3#capstone-case] A second decision: a school-bus routing tool at a regional education directorate

*The capstone case*

- The tool ran on 36 of 110 bus routes last term
- One person wants it everywhere, one asks if it pays for its licence, one hears that village rides got longer
- Twelve findings of mixed value, a routes file, costs and a rule on the longest ride

- **You submit.** A public GitHub repository with the two-page memo, the source charts, the number ledger and the memo's drafting history. Then a ten-minute briefing and five minutes of questions.

#### [day3#check-hard-questions] How do you answer a question the evidence cannot answer?

*Checkpoint*

**Question:** A panel member asks whether reminders will reduce emergency admissions. The pilot measured only missed outpatient appointments. What do you say?

- A. Probably yes: fewer missed appointments mean better-managed patients
- B. We do not know: the pilot did not measure admissions; here is how to find out
- C. That is outside the scope of the decision the committee is taking today
- D. Let me get back to you with the admissions figure after the meeting

#### [day3#lab-3-4] Five unseen challenges

Lab 3.4 · 25 min

Practise answer, evidence and limit on the practice questions, then answer five unseen challenges from the trainer, one of which the evidence cannot answer, and frame the capstone case.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D3_4_hard_questions.ipynb)

- [ ] Sort the practice questions by type (3 min)
- [ ] Answer, evidence and limit for three practice questions (8 min)
- [ ] The question the evidence cannot answer (4 min)
- [ ] Five unseen challenges from the trainer (8 min)
- [ ] Frame the capstone case in three lines (2 min)
- [ ] ✱ Stretch: Bridge back to the headline after each answer

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **One page decides.** The recommendation leads; every number comes from the ledger and traces back.
- **Worth it, on what was asked.** Decide on expected value with the interval; price the option on the committee's own measure.
- **Answer, evidence, limit.** Say the answer first; say what you do not know and how you would find out.

#### [day3#next] Capstone: the routing study

*Next*

Frame the decision, sort the twelve findings, build the charts, write the memo with its number ledger, and rehearse ten minutes. The data is in the capstone folder of the labs.
