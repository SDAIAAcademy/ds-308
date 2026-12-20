---
course: "Data Storytelling and Decision Briefings"
code: "DS-308"
version: "2027.4.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-308/"
---

# Data Storytelling and Decision Briefings

Turn a finished analysis into a recommendation a decision maker can act on, in two pages and ten minutes

Participants turn a completed analysis into a recommendation a decision maker can act on. Analysts at a fictional regional public health cluster (the case organisation) have finished a study of missed outpatient appointments and a text-reminder pilot. Participants frame the decision, build an answer-first storyline from fourteen findings of mixed value, redesign exploratory charts to explain, state uncertainty in plain Arabic and English, weigh whether a result is worth its cost on the measure the committee asked for, write a two-page decision memo and give an assessed live briefing to a panel playing the cluster's executives. Chart construction is DS-203.

- **Audience:** Practitioners. Data scientists and analysts who have completed the level 200 set or can show equivalent work: an analysis they framed, carried out and explained to a stakeholder.
- **Prerequisites:** DS-203 Exploratory Analysis and Visualisation; DS-201 Statistical Inference by Simulation; Reads confidence intervals and effect sizes; Brings a completed analysis of their own or works from the one provided
- **Case study:** A regional public health cluster: The case organisation is a fictional regional public health cluster whose analysts have finished a study of missed outpatient appointments (30,000 appointments in six clinics in 2025) and a randomised 12-week text-reminder pilot (5,012 appointments). Participants frame the decision for the chief executive, sort fourteen findings of mixed value, redesign the charts, put the interval into plain words, write the memo, test whether reminders are worth their cost on the measure the committee asked for, and defend the recommendation. All data is synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Applied): Analyse a decision context to name the decision maker, options, criteria and the evidence that would change the choice, given a stakeholder request and the completed analysis
- LO2 (Applied): Draft an answer-first storyline that groups and orders the supporting reasons and discards weak findings, given fourteen findings of mixed relevance
- LO3 (Applied): Prepare explanatory charts whose titles state the finding, with the reference lines the decision uses and a labelled break where a measure changed, annotated for one message in Arabic and English, given exploratory charts and a monthly report from the analysis
- LO4 (Applied): Draft plain-language statements of uncertainty, value and risk using ranges, natural frequencies, scenarios, expected value and like-for-like comparisons, given pilot estimates with intervals and costs
- LO5 (Performance): Deliver a decision memo stating recommendation, evidence on the stated objective, uncertainty, alternatives and what to monitor, given a two-page limit
- LO6 (Performance): Defend a recommendation in a live briefing under questioning, given a ten-minute slot and a panel with unseen challenges

## Day 1: Find the decision

From a request to a decision, and from fourteen findings to one storyline

#### [day1#title] Find the decision

*SDAIA Academy · Data Storytelling and Decision Briefings*

Day 1: From a request to a decision, and from fourteen findings to one storyline

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-308

#### [day1#agenda] Find the decision

*Today*

- **Session 1 · Analyses serve decisions**: A request is not a decision: name who decides, between which options, by which test
- **Session 2 · Know the audience**: What each reader knows, needs and will challenge, and the number that answers each challenge
- **Session 3 · From findings to claims**: Sort findings into claims that carry the recommendation, context and discards, and see where selective reporting starts
- **Session 4 · Answer first**: Lead with the answer, then group the reasons under three points a reader can repeat

#### [day1#course-map] The course at a glance

*Data Storytelling and Decision Briefings*

### Session 1: Analyses serve decisions

#### [day1#s1] Analyses serve decisions

*Session 1*

- Tell a request about the past from the decision behind it
- Name the decision maker, the options and the criteria
- State the evidence that would change the choice

Course map: Day 1 of 3, session 1 of 4

#### [day1#course-assumes] What this course assumes you know

*Refresher*

- In a randomised pilot, chance decides who gets the new service. Those who do not are the control arm.
- The effect is the gap between the two groups. A gap between two percentages is counted in percentage points, or points.
- A 95% interval (confidence interval, CI) is the range of true effects that fit the data.
- A result is statistically significant when chance alone would rarely produce it; its interval then excludes zero.

More depth: DS-201.

#### [day1#the-case] An analysis is finished; a decision is three weeks away

*A regional public health cluster*

- **The problem:** missed outpatient appointments in six clinics
- **The pilot:** 12 weeks, 5,012 appointments randomised to a text reminder or none
- **The analysts** left fourteen findings, three charts and a list of approved numbers
- **The ask:** two pages and ten minutes on the executive committee's agenda

- **The people.** The chief executive decides. The operations director runs outpatient operations, the finance director holds the budget, the patient experience lead speaks for patients. The analyst is you, for three days.

#### [day1#request-is-not-decision] What must the chief executive decide?

*Read the request twice*

- **What was asked.** "Did the pilot work? I need something I can decide on, not the whole analysis. Two pages at most, and ten minutes on the agenda."
- **What must be decided.** Should the cluster buy the text-reminder platform for every outpatient clinic this year?

> **What goes wrong.** Answering the literal question, which is about the past: "yes, it worked" leaves the chief executive to do the deciding alone.

#### [day1#four-parts-of-a-frame] A decision frame is one page that turns a request into a choice someone can make

*From request to decision*

- **Who decides.** One person or one committee, named
- **Options.** At least three courses of action
- **Criteria.** The tests each option is judged by
- **What would change it.** The result that would make you recommend another option

A reviewer accepts it when they can say who decides, between what, and by which test.

#### [day1#do-nothing-is-an-option] Which option is missing from this list?

*The options at the cluster*

| Option | What it costs or risks |
| --- | --- |
| Roll out reminders to every clinic, in two phases | Platform fee and messages; patients without a mobile |
| Remind only appointments booked over 30 days ahead | Same fee, fewer messages, misses some |
| Extend the pilot for another 12 weeks | Three more months of misses while waiting |
| **Do nothing: keep the current process** | The missed slots continue |

"Do nothing" stays on the list: every other option is measured against it.

#### [day1#size-the-problem] How many appointments were missed in 2025?

*The size of the problem*

- **30,000** appointments in six clinics, 2025
- **5,901** missed (no-show)
- **19.7%** miss rate: about one in five

Booked under 7 days ahead: 11.4% missed. Booked over 30 days ahead: 27.4% missed.

#### [day1#criteria-are-measurable] What do these criteria still need before they can judge an option?

*Criteria*

| Criterion | Owner | Threshold |
| --- | --- | --- |
| Cost per extra attended visit | Finance | under SAR 60 |
| Fall in the miss rate | Operations | at least 2 points |
| No group of patients worse served | Patient experience | yes or no |

> **Test.** If you cannot say what result would fail it, it is a wish, not a criterion.

#### [day1#what-would-change-the-choice] Write down the result that would make you recommend something else

*The fourth part*

- An effect too small to keep the cost per extra visit under the ceiling
- Evidence that patients without a mobile end up worse off
- A national platform available within the year at no cost to the cluster

> **Why now.** Written before the memo, this list tells you which numbers the memo must show and which question the panel will ask.

#### [day1#framing-is-ai-off] Framing is judgement: the first lab is done without an assistant

*AI policy in the labs*

- **AI-off.** Lab 1.1 and the supervised rewrite of the assessment
- **AI-tutor.** Feedback on your drafts in the other labs; you write, it comments
- **AI-full.** Polishing the capstone memo, with every number checked and logged

#### [day1#check-frame] Which line belongs in the decision frame?

*Checkpoint*

**Question:** You are framing the chief executive's request. Which of these is a decision, written the way the frame needs it?

- A. Did the text-reminder pilot work?
- B. Should the cluster buy the reminder platform for every clinic this year?
- C. The pilot cut missed appointments by 4.6 points
- D. Is the cost per extra visit under SAR 60?

#### [day1#lab-1-1] Decision frame (AI-off)

Lab 1.1 · 25 min

Recompute the size of the problem from the 2025 appointments and write a one-page decision frame for the chief executive's request, without AI, for a peer to accept.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D1_1_decision_frame.ipynb)

- [ ] Read the request and name what is really asked (4 min)
- [ ] Recompute the baseline numbers from the data (7 min)
- [ ] Decision maker, decision and options (6 min)
- [ ] Criteria and the evidence that would change the choice (6 min)
- [ ] Save one page and swap it with a reviewer (2 min)
- [ ] ✱ Stretch: Frame the same request as the finance director would

### Session 2: Know the audience

#### [day1#s2] Know the audience

*Session 2*

- Map stakeholders by what they know, need and will challenge
- Prepare the number each challenge needs
- Order a briefing around the decision maker

Course map: Day 1 of 3, session 2 of 4

#### [day1#four-readers] Each reader arrives knowing something different and needing something different

*One decision, four readers*

| Reader | Knows | Needs |
| --- | --- | --- |
| Chief executive | Misses are a problem; not the pilot numbers | A yes or no she can defend, with the cost |
| Operations director | The clinics and the pilot from inside | A rollout the clerks can carry |
| Finance director | The budget and the SAR 60 ceiling | Cost per extra visit, and how sure we are |
| Patient experience lead | Complaints from older patients | Assurance nobody is left worse off |

#### [day1#know-need-challenge] A stakeholder map answers three questions about each reader

*Preparing for the readers*

1. **Knows** sets what you can skip and what you must explain
2. **Needs** sets what the memo must contain for them
3. **Will challenge** sets the number you prepare in advance

> **Write the challenge as a question** in their words. You will hear it on Day 3.

#### [day1#challenge-needs-a-number] Every challenge you can predict deserves a number you have already checked

*Before the meeting*

| Challenge | Who | The number that answers it |
| --- | --- | --- |
| What happens to slots freed at short notice? | The operations director | 62% of slots cancelled ahead were refilled |
| What about patients without a mobile? | The patient experience lead | They missed 24.0% of appointments in 2025 |
| Will the effect last after the first months? | The finance director | The effect in each four-week block of the pilot |

#### [day1#effect-by-block] Did the effect last for all twelve weeks?

*The effect over time*

| Item | Value |
| --- | --- |
| Weeks 1-4 | 6.2 points |
| Weeks 5-8 | 5.7 points |
| Weeks 9-12 | 1.9 points |

Fewer missed appointments with a reminder than without, per four-week block.

The effect was smaller in the last four weeks. Say so before someone asks.

#### [day1#order-for-the-decider] The chief executive comes first. Whose question comes second?

*Ordering a briefing*

1. **The chief executive:** the decision and the recommendation
2. **The finance director:** the cost criterion, which can stop it
3. **The patient experience lead:** the risk to patients, and what protects them
4. **The operations director:** how it is delivered

> **Rule.** The decision maker, then the test that can stop it. Not the most enthusiastic reader: the operations director wants it most, and that matters least to whether it happens.

#### [day1#curse-of-knowledge] Which of the four readers could repeat the analyst's sentence?

*Writing for a reader*

- **The analyst writes.** "The effect was 4.6 percentage points (95% CI 2.5 to 6.6), statistically significant."
- **The chief executive needs.** "With a reminder, about 5 fewer appointments in every 100 were missed; the true figure could be as low as 3 or as high as 7."

You know the analysis too well to see what a reader does not know.

#### [day1#phone-numbers-are-personal-data] May the cluster text reminders to the phone numbers it already holds?

*The patient experience lead's other worry*

- A phone number is personal data: it can identify a person, so the **Personal Data Protection Law** covers it
- The law ties processing to the purpose the data was collected for, with listed exceptions such as the person's consent
- The question belongs to the data protection officer; the memo names it and who answers it

> **For the frame.** This is a criterion with a yes or no: is the use approved?

#### [day1#check-audience] Which number do you prepare for the finance director?

*Checkpoint*

**Question:** The finance director will approve spending only under SAR 60 per extra attended visit, and she will ask whether the effect lasts. Which number do you have ready for her?

- A. 62% of slots cancelled ahead were refilled
- B. 81% of surveyed patients want reminders
- C. 19.7% of 2025 appointments were missed
- D. The effect in each four-week block: 6.2, 5.7 and 1.9 points

#### [day1#lab-1-2] Four stakeholders

Lab 1.2 · 25 min

Map the chief executive, operations, finance and patient experience by what they know, need and will challenge, and compute from the pilot the number each challenge needs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D1_2_stakeholders.ipynb)

- [ ] Read the four briefs (3 min)
- [ ] Map what each knows, needs and will challenge (8 min)
- [ ] Compute the number each challenge needs (7 min)
- [ ] Order the briefing for the decision maker (4 min)
- [ ] Ask the tutor what your map misses (3 min)
- [ ] ✱ Stretch: Add a fifth stakeholder: the clinic clerks who send the reminders

### Session 3: From findings to claims

#### [day1#s3] From findings to claims

*Session 3*

- Tell a finding, a claim and a recommendation apart
- Discard fished subgroups, self-selected groups and small cells
- Give a reason for every finding left out

Course map: Day 1 of 3, session 3 of 4

#### [day1#finding-claim-recommendation] Three sentences from one analysis. What job does each one do?

*What analysts mix up*

- Misses fell from 18.6% to 14.0% with a reminder (F01). **Finding:** what the data shows.
- Reminders work: a randomised test of the option on the table. **Claim:** why the finding matters to the decision.
- Send a reminder before every outpatient appointment. **Recommendation:** what to do.

#### [day1#three-buckets] Every finding goes into one of three buckets, with a reason

*Sorting fourteen findings*

- **Claim.** Carries the recommendation. Sound, relevant, on the decision.
- **Context.** True and useful, but too weak or too narrow to carry weight.
- **Discard.** Must not reach the memo. Kept in a list, each with its reason.

The reference sort: 5 claims, 4 context, 5 discards.

#### [day1#relevance-test] Where do these two findings go?

*Sorting*

- **F08 · lobby wait.** The average wait in the clinic lobby was 34 minutes. **Discard:** true, important, and about another decision.
- **F14 · a prediction model.** An intern's model predicts who will miss an appointment. **Discard:** not tested, and not one of the options.

> **True is not enough.** If this finding were the opposite, would the recommendation change? If not, it is not a claim.

#### [day1#fished-weekday] Reminders sent on a Thursday cut misses by 5.9 points. Send them all on Thursday?

*Finding F06*

| Item | Value |
| --- | --- |
| Saturday | 1.9 |
| Friday | 4.1 |
| Monday | 4.8 |
| Wednesday | 4.9 |
| Tuesday | 5.1 |
| Sunday | 5.5 |
| Thursday | 5.9 |

Points fewer missed than the control arm, by the weekday of the reminder. About 320 to 370 appointments each.

**Picked after the fact.** The pilot planned no weekday comparison, and one of seven always comes first. Chance alone gives a spread like this.

#### [day1#self-selection] Why did patients who replied "confirm" miss so few appointments?

*Finding F07*

- **3.0%** missed among repliers
- **18.6%** missed in the control arm

> **They were coming anyway.** Replying is a choice the patient makes, so repliers differ from the rest: self-selection.

> **The fair comparison.** Reminder against no reminder, never repliers against everyone else.

#### [day1#small-cells] "In district D-08, 2 of 7 appointments were missed." Two reasons to leave it out?

*Finding F09*

- **It means nothing:** seven appointments are too few to judge a district
- **It can point to a person:** D-08 is a small village, where such a count may identify a patient
- A count of so few people is a small cell: suppress it in anything that leaves the analysis team, under the data classification rules

#### [day1#misleading-emphasis] Every number here is true. What does each first version leave out?

*Emphasis*

| Choice | First version | Honest version |
| --- | --- | --- |
| Which weeks | "6.2 points fewer misses" | 4.6 points over 12 weeks, smaller at the end |
| Which clinics | "Every clinic benefited" | Five of six by 3 points or more; Dermatology 0.3, interval -8.1 to 8.8 |
| Which unit | "A 25% reduction" | 4.6 points, from 18.6% to 14.0% |

> **Selective reporting** is choosing the true numbers that flatter the story.

#### [day1#context-is-not-discard] Two more findings: which bucket?

*Sorting*

- **F03 · Dermatology.** 0.3 points on 301 appointments, a wide interval. **Context:** say it; do not build an exclusion on it.
- **F12 · the survey.** 81% want reminders, but only 9% answered. **Context at most:** never as evidence of effect.

Context stays, with its weakness stated. A discard is off the decision, unsound, or unsafe to publish.

#### [day1#check-findings] What do you do with the repliers' 3.0%?

*Checkpoint*

**Question:** Finding F07: patients who replied "confirm" to the reminder missed only 3.0% of appointments, against 18.6% in the control arm. Where does it go?

- A. A claim: replying cuts misses by over 15 points
- B. Context: it supports the recommendation
- C. Discard, with the reason: repliers chose to reply and were coming anyway
- D. Keep it, since the number itself is correct

#### [day1#lab-1-3] Sort fourteen findings

Lab 1.3 · 25 min

Sort the analysts' fourteen findings into claims, context and discards with a reason each, and test two traps (the best weekday and the repliers) in the pilot data.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D1_3_sort_findings.ipynb)

- [ ] Read the fourteen findings against the decision (4 min)
- [ ] Sort each into claim, context or discard, with a reason (9 min)
- [ ] Test two traps in the data: the best weekday and the repliers (5 min)
- [ ] Compare with a peer, then with the key (5 min)
- [ ] Save the sorted list (2 min)
- [ ] ✱ Stretch: Rewrite one discarded finding so it could honestly serve as context

### Session 4: Answer first

#### [day1#s4] Answer first

*Session 4*

- Write situation, complication, question and answer
- Write a headline a reader could act on alone
- Group findings under three supporting points

Course map: Day 1 of 3, session 4 of 4

#### [day1#two-orders] An analysis ends with the answer; a briefing is answer first

*The order of a briefing*

1. **How you found it** data, methods, results
2. **The answer** on the last page

1. **The answer** in the first sentence
2. **Why to believe it** three points, then the detail

#### [day1#scqa] Four sentences take the reader from what they accept to what you recommend

*Situation, complication, question, answer (SCQA)*

| Part | At the cluster |
| --- | --- |
| Situation | One outpatient appointment in five is missed across the cluster's clinics. |
| Complication | A 12-week randomised pilot of text reminders has ended, and the platform must be bought or dropped. |
| Question | Should the cluster send text reminders for every outpatient appointment? |
| Answer | Yes: roll them out in two phases, with a phone call for patients without a mobile. |

#### [day1#the-headline] A reader should be able to act on the headline alone

*The headline test*

- Send a text reminder before every outpatient appointment: in the pilot it cut missed appointments by 4.6 points, at about SAR 31 per extra visit.

- 25 words, under the 30-word limit of Lab 1.4
- Every number in it is in the number ledger, the list of approved figures with their sources

#### [day1#three-points] Three points answer "why should I believe the headline?"

*Group the reasons*

1. **The problem is large and steady:** 5,901 missed slots in 2025 in six clinics (F11, F04)
2. **Reminders work and pay for themselves:** 4.6 points fewer misses, SAR 31 per extra visit against a SAR 60 ceiling (F01, F02, F13)
3. **Two risks have a plan:** a phone call for patients without a mobile, and a monthly check of the effect (F05, F10)

The headline and its three points are the storyline.

#### [day1#mece] Points that do not overlap and together leave nothing out

*Grouping rules*

- No finding sits under two points
- Every claim supports some point
- No discarded finding comes back
- Points ordered the way the decision maker will ask

> **The name for it.** Mutually exclusive, collectively exhaustive (MECE). Use the idea, not the jargon, with your readers.

#### [day1#peer-test] If a peer cannot repeat it after one reading, it is not finished

*Testing a storyline*

1. **30 seconds** the peer reads the headline and points
2. **Hide it** they say back what to do and why
3. **Compare** was the action kept? a number?

> **Usual result.** The action survives; the numbers do not. Keep one number in the headline, rounded, with its unit.

#### [day1#tutor-feedback] The tutor comments on your draft; it does not write it

*AI-tutor*

Prompt for Free hosted model:

```text
You are a tutor for analysts learning to brief decision makers.
Give at most five short bullet points of feedback. Do not rewrite it.
Never add a number that is not in the draft.
```

- Runs on a free hosted model when a key is set
- Without one, a rule-based stand-in checks length, units and jargon, and says it is a stand-in
- You decide what to change

#### [day1#check-answer-first] Which opening sentence is answer first?

*Checkpoint*

**Question:** You have ten minutes with the executive committee. Which first sentence follows the answer-first structure?

- A. We ran a 12-week randomised pilot on 5,012 appointments.
- B. One outpatient appointment in five is missed.
- C. Send a reminder before every appointment: it cut misses by 4.6 points.
- D. Should we buy the reminder platform for every clinic?

#### [day1#lab-1-4] Headline and three points

Lab 1.4 · 25 min

Write the situation, complication, question and answer, a headline of 30 words or fewer and three supporting points with their findings, then test them on a peer.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D1_4_answer_first.ipynb)

- [ ] Situation, complication, question, answer (5 min)
- [ ] Write the headline (5 min)
- [ ] Group three supporting points with their findings (7 min)
- [ ] Peer test: can they repeat it after one reading? (5 min)
- [ ] Tutor feedback and one revision (3 min)
- [ ] ✱ Stretch: The same storyline for the finance director in 50 words

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Frame first.** Who decides, between which options, by which test, and what would change your mind.
- **Sort with reasons.** Claims carry the recommendation; every discard has its reason written down.
- **Answer first.** A headline a reader could act on alone, then three points they can repeat.

#### [day1#next] Day 2: Make it clear

*Next*

Tomorrow the storyline gets its charts and its uncertainty in plain words. Finish any lab at home; each one starts from supplied files.

## Day 2: Make it clear

Charts that explain, and uncertainty in words a reader can use

#### [day2#title] Make it clear

*SDAIA Academy · Data Storytelling and Decision Briefings*

Day 2: Charts that explain, and uncertainty in words a reader can use

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-308

#### [day2#agenda] Make it clear

*Today*

- **Session 1 · Titles, reference lines and breaks**: A chart for a decision states its finding in the title, shows the value the decision compares against, and breaks the series where the measure changed
- **Session 2 · Annotation and emphasis**: One message per chart: direct labels, one colour for emphasis, one annotation, in Arabic and English
- **Session 3 · Uncertainty people can use**: Ranges and natural frequencies, and why words such as 'likely' are read so differently
- **Session 4 · What would change our mind**: The assumptions under a recommendation, the result that would reverse it, scenarios, who could be harmed, and reading the monitoring when the mix shifts

#### [day2#review-day1] Which finding carries the recommendation?

*Review of Day 1*

**Question:** You are sorting the analysts' findings for the chief executive's decision on reminders. Which one is a claim, not context or a discard?

- A. 81% of surveyed patients said they would like reminders
- B. The average wait in the clinic lobby was 34 minutes
- C. Reminders cut missed appointments from 18.6% to 14.0% in a randomised pilot
- D. Reminders sent on Thursdays cut misses by 5.9 points

### Session 1: Titles, reference lines and breaks

#### [day2#s1] Titles, reference lines and breaks

*Session 1*

- Write a chart title that states the finding
- Add only the reference lines the decision uses, labelled on the chart
- Break and label a series where a definition or instrument changed

Course map: Day 2 of 3, session 1 of 4

#### [day2#exploratory-vs-explanatory] An exploratory chart answers your question; an explanatory chart answers the reader's

*Two jobs for a chart*

- **Exploratory.** For you, while you look. Many charts, default settings, titles that name variables. Fast and disposable.
- **Explanatory.** For a reader with ten minutes and a decision. The finding in the title, the comparison on the chart, nothing they could misread.

> **What goes wrong.** Pasting the exploratory chart into the memo because it is correct. Correct is not the same as clear.

#### [day2#recap-marks-encodings] A correct chart needs up to three additions before it can carry a decision

*From correct to ready*

> **Recap.** Building a chart means choosing its type, order, zero line and colours. Lab 2.1 gives you those ready made.

- A **title** that states the finding
- A **line** at the value the decision compares against
- A **gap** in the series where the measure itself changed

The labs use Vega-Altair; ggplot2 or a business intelligence tool work the same way.

#### [day2#lead-chart-before] This chart is correct. Which of the three additions does it need?

*The analysts' chart*

Figure: Bar chart titled no_show_rate by lead_band: four bars, each a different colour, with a legend repeating the band names

- **What is the finding?** The title names two variables
- **Is 27% high?** Nothing on the chart says what a normal rate is

#### [day2#title-states-finding] Write the finding in the title, with its number

*The single biggest change*

- **Before: names variables.** `no_show_rate by lead_band`
- **After: states the finding.** Appointments booked over 30 days ahead were missed 27.4% of the time, well above the 19.7% average

- The subtitle says what is measured: the comparison, the population, the year
- Compute first, then title: the committee will check the title against the chart

#### [day2#reference-lines] A reference line puts on the chart the value the decision compares against

*Compared with what?*

| Kind | In this case | What it lets the reader say |
| --- | --- | --- |
| Average or baseline | The cluster's 2025 rate, 19.7% | Which groups are above normal |
| Target or threshold | Finance's SAR 60 ceiling | Whether the option passes |
| Event | The week the reminders start | Why the series moves there |

- Thin and dashed, in grey: it is context, not data
- Labelled on the chart with what it is and its value, never in a legend
- Only lines the decision uses: a round number nobody chose tells a story you did not compute

#### [day2#lead-chart-after] Same bars: a finding title and the average the reader compares against

*The booking chart, rebuilt*

Figure: Bar chart titled: appointments booked over 30 days ahead were missed 27.4% of the time, well above the 19.7% average. Grey bars in order of days with a dashed line at 19.7% labelled 2025 average

#### [day2#series-break-before] What will the committee conclude from this report?

*The cluster's monthly report*

Figure: Line chart titled missed_rate by month: one joined line from January to December 2025 that jumps from 20.0% in June to 24.3% in July, on an axis that starts near 18%

- 20.0% in June, 24.3% in July: a rise of 4.3 points
- One joined line, so it reads as one measure: more patients are missing appointments
- Nothing on the chart says what happened in July

#### [day2#series-break-why] From July the booking system counts a late cancellation as missed

*What changed in July*

| Month | No-shows only | No-shows and late cancellations | Gap (points) |
| --- | --- | --- | --- |
| July | 22.0% | 24.3% | 2.3 |
| August | 20.2% | 22.9% | 2.7 |
| September | 18.7% | 21.3% | 2.6 |

Three months were counted both ways while the systems overlapped: the new definition adds 2.3 to 2.7 points, about 2.5. In July it is 2.3 of the 4.3 points; on the old definition, July rose 2.0 points from June.

#### [day2#series-break-after] A series break is a labelled gap in the line where the measure changed

*The report, rebuilt*

Figure: Line chart titled: about half of the July jump is a new definition of missed. Two separate segments, January to June labelled no-shows only and July to December labelled no-shows and late cancellations, with a dashed rule at July labelled new booking system

#### [day2#check-series-break] How should the report show a change of definition?

*Checkpoint*

**Question:** The published rate rose from 20.0% in June to 24.3% in July, when late cancellations began to count as missed. Months counted both ways differ by 2.5 points. What should the chart show?

- A. One joined line, with the change of definition explained in a footnote below it
- B. A break in July, each definition labelled, and about 2.5 points named as the new count
- C. One line, with 2.5 points subtracted from July on and no note saying so
- D. Only January to June on the chart, so that the two definitions never meet

#### [day2#lab-2-1] A finding title, a reference line and a labelled break

Lab 2.1 · 25 min

Give the analysts' lead-time chart a finding title and the cluster average as a reference line, and rebuild the monthly report so the July change of definition is a labelled break, not a jump.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_1_reference_lines_breaks.ipynb)

- [ ] Audit the two exploratory charts (4 min)
- [ ] Compute the findings and the reference values (5 min)
- [ ] Lead-time chart: a finding title and a reference line (6 min)
- [ ] Monthly report: break the series where the definition changed (7 min)
- [ ] Note each change and save before and after (3 min)
- [ ] ✱ Stretch: Show the three months counted both ways, so the reader sees the size of the change

### Session 2: Annotation and emphasis

#### [day2#s2] Annotation and emphasis

*Session 2*

- Choose the one message a chart carries
- Replace a legend with direct labels and one annotation
- Lay out the same chart in Arabic with the same numbers

Course map: Day 2 of 3, session 2 of 4

#### [day2#one-message] Decide the one message the chart carries, in one sentence

*Before you draw*

- Reminders cut missed appointments in every block, but the gap narrowed to 1.9 points in weeks 9 to 12.

- At most 20 words, with a number: it becomes the title
- Everything else on the chart either supports that sentence or goes

#### [day2#pilot-by-block] Why did the gap narrow: which of the two arms moved?

*The pilot in numbers*

| Block | No reminder | With a reminder | Gap |
| --- | --- | --- | --- |
| Weeks 1-4 | 18.7% | 12.5% | 6.2 |
| Weeks 5-8 | 19.1% | 13.4% | 5.7 |
| Weeks 9-12 | 17.9% | 16.0% | 1.9 |

Both moved: with a reminder 2.6 points up, without one 1.2 points down.

#### [day2#direct-labels] A direct label names each line where it ends, so the legend can go

*Labels*

1. **With a legend** eye on the line, then the legend, then back to the line
2. **Direct labels** the name and the last value sit at the end of each line

> **Bonus.** Direct labels do not depend on telling colours apart.

#### [day2#one-colour] Three roles on the chart, three treatments

*Colour is emphasis*

- **The subject.** The reminder line, the one the message is about: a strong colour, thicker
- **The comparison.** The line without a reminder, in grey: present, readable, quiet
- **The annotation.** A short note on the chart: one accent, at the point that matters

#### [day2#pilot-chart-annotated] One annotation, at the moment the message is about

*The pilot chart in English*

Figure: Line chart of missed appointments by four-week block: the reminder line in blue at 12.5%, 13.4% and 16.0%, the no-reminder line in grey at 18.7%, 19.1% and 17.9%, labelled at their ends, with one note at weeks 9 to 12: gap 1.9 points, check monthly after rollout

#### [day2#bilingual-rules] Two languages, one table of numbers

*Arabic and English*

- Both versions draw from the **same data**: only the words change
- **Western digits** in both, as the memo and the ledger use them
- The Arabic title states the same finding and is aligned to the right
- Decide the direction of the time axis once, and keep it in every chart

> **What goes wrong.** Retyping numbers into the second version. One digit changes, and the panel finds it.

#### [day2#pilot-chart-arabic] The same chart for an Arabic reader, with the same numbers

*The pilot chart in Arabic*

Figure: The same line chart with Arabic title, labels and annotation, the title aligned to the right, and the same values in Western digits: 12.5%, 13.4%, 16.0% with a reminder and 18.7%, 19.1%, 17.9% without

#### [day2#check-annotation] What should the one annotation say?

*Checkpoint*

**Question:** Your pilot chart shows the gap between the arms shrinking to 1.9 points in weeks 9 to 12. You may add one annotation. Which one?

- A. Weeks 9-12: 16.0% and 17.9%
- B. Randomised, about 830 appointments per arm per block
- C. Reminders stopped working after week 8
- D. Gap 1.9 points: check monthly after rollout

#### [day2#lab-2-2] The pilot chart in two languages

Lab 2.2 · 25 min

Annotate the pilot chart for one message, with direct labels and one annotation, then make the Arabic version with the same numbers.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_2_bilingual_annotation.ipynb)

- [ ] Build the pilot chart by four-week block (4 min)
- [ ] Choose the one message (3 min)
- [ ] Direct labels instead of a legend (5 min)
- [ ] One annotation where it matters (5 min)
- [ ] The Arabic version with the same numbers (6 min)
- [ ] Save both and compare them side by side (2 min)
- [ ] ✱ Stretch: One bilingual chart for a printed memo

### Session 3: Uncertainty people can use

#### [day2#s3] Uncertainty people can use

*Session 3*

- Restate an interval as a range in natural frequencies
- Avoid verbal probability words that readers misread
- Test a statement on a non-specialist

Course map: Day 2 of 3, session 3 of 4

#### [day2#interval-answers-how-sure] The pilot found 4.6 points fewer misses. Could the true effect be 3? Could it be 1?

*What the analysis gives you*

- **18.6%** missed without a reminder
- **14.0%** missed with a reminder
- **2.5 to 6.6** points fewer, 95% interval

An effect of 3 points fits the data; 1 point does not.

#### [day2#two-methods-agree] Does a second method give the same range?

*Where the interval comes from*

> **Recap.** A bootstrap draws new samples from the data itself, with replacement, many times, and keeps the middle 95% of the results.

| Method | Interval, points |
| --- | --- |
| Formula (normal approximation) | 2.5 to 6.6 |
| Bootstrap, 4,000 resamples | 2.6 to 6.5 |

The method is not the message.

#### [day2#natural-frequencies] How would you say this result without a percentage?

*For a reader who is not an analyst*

18.6% missed without a reminder, 14.0% with one; 4.6 points fewer (2.5 to 6.6).

- **19 in 100** missed without a reminder
- **14 in 100** missed with a reminder
- **3 to 7** fewer in every 100, the range around 5

A count of cases out of a stated group is a natural frequency. Per 1,000 appointments: 186 and 140 missed, 46 fewer (between 25 and 66).

#### [day2#verbal-probability] What percentage does "likely" mean to you?

*Words for chance*

| Phrase | Median answer | Middle 80% of answers |
| --- | --- | --- |
| Almost certainly | 95% | 85% to 99% |
| Likely | 70% | 60% to 86% |
| We believe | 70% | 50% to 85% |
| We doubt | 25% | 9% to 43% |
| Unlikely | 20% | 9% to 35% |

The full range for "likely", from 46 readers: 40% to 90%. Give the number, not the word.

#### [day2#absolute-before-relative] "A 25% reduction" and "4.6 points fewer" are the same result; lead with the one people can picture

*Two ways to state one change*

- **Relative.** The fall as a share of the start: 25% fewer missed. Sounds large; hides that the start was 18.6%.
- **Absolute.** The fall itself: from about 19 to about 14 in every 100. The reader sees the start and the end.

> **Rule.** Absolute first, in natural frequencies. Add the relative figure only if someone asks for it.

#### [day2#the-paragraph] 58 words a chief executive can restate after one reading

*The reference paragraph*

- Without a reminder, about 19 in every 100 appointments were missed; with a text reminder, about 14. So reminders saved about 5 appointments in every 100. The true saving could be as low as 3 or as high as 7 in every 100. Even at the low end, the cost per extra visit stays under the finance ceiling.

- No "confidence interval", no "percentage points", no "significant"
- The range as two numbers, and what the range means for the decision

#### [day2#timed-restatement] The test is whether a non-specialist restates it correctly, against a timer

*Does the paragraph work?*

1. **Read once** 30 seconds, then hide the paragraph
2. **Restate** in their own words, timed
3. **Score** the saving and a range kept, within a minute

#### [day2#check-uncertainty] Which sentence will a non-specialist restate correctly?

*Checkpoint*

**Question:** You must tell the chief executive what the pilot found and how sure you are. Which sentence works best?

- A. The effect was 4.6 percentage points (95% CI 2.5 to 6.6)
- B. About 5 fewer missed in every 100 appointments, and somewhere between 3 and 7
- C. Reminders very likely reduce missed appointments
- D. Reminders cut missed appointments by 25%

#### [day2#lab-2-3] An interval in natural frequencies

Lab 2.3 · 25 min

Recompute the pilot's interval, check it with a bootstrap, rewrite it as natural frequencies per 100 and per 1,000 appointments, and time a non-specialist restating it.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_3_natural_frequencies.ipynb)

- [ ] Recompute the effect and its interval (5 min)
- [ ] Bootstrap the interval and compare (4 min)
- [ ] Rewrite it as natural frequencies per 100 and per 1,000 (6 min)
- [ ] Write the paragraph without jargon (5 min)
- [ ] Timed test on a non-specialist (5 min)
- [ ] ✱ Stretch: The same paragraph in Arabic, with the same numbers

### Session 4: What would change our mind

#### [day2#s4] What would change our mind

*Session 4*

- List the assumptions a recommendation rests on
- Compute the result that would reverse it
- Name who could be harmed and what protects them
- Brief a like-for-like figure when the mix shifts

Course map: Day 2 of 3, session 4 of 4

#### [day2#assumptions-under-it] List each assumption with the sign that it has failed

*What the recommendation rests on*

| Assumption | You would see, if it were wrong |
| --- | --- |
| The pilot's effect holds in every clinic | The miss rate falls by less than 2 points |
| The effect stops fading | The monthly gap keeps shrinking |
| Fee and message price stay as quoted | Cost per visit over the ceiling at the same effect |
| Patients without a mobile can be reached | Their miss rate rises |

#### [day2#break-even] How small can the effect get before an extra visit costs more than SAR 60?

*Finance's test, turned around*

```python
# file: Lab 2.4 · break-even
reminded = 540_000 * mobile_share
annual = 640_000 + 0.07 * reminded
# SAR per visit = annual / (effect/100 * reminded)
breakeven = 100 * annual / (60 * reminded)
```

- **2.4** points: the break-even; below it, a visit costs over SAR 60
- **2.5** points: the low end of the pilot's interval

#### [day2#three-scenarios] Three scenarios: what would each extra visit cost?

*After the rollout*

| Scenario | Effect, points | SAR per extra visit |
| --- | --- | --- |
| The pilot's effect | 4.6 | 31 |
| Low end of the interval | 2.5 | 56 |
| Weeks 9 to 12 only | 1.9 | 76 |

The ceiling is SAR 60 per extra attended visit: two scenarios pass finance's test, one fails it.

#### [day2#cost-curve] The cost per extra visit climbs steeply as the effect shrinks

*Every scenario on one chart*

Figure: Curve of SAR per extra visit against the effect from 1 to 8 points, falling from over 140 to under 20, crossing the dashed SAR 60 ceiling at 2.4 points, with the pilot's interval from 2.5 to 6.6 shaded

#### [day2#who-could-be-harmed] A text cannot reach a patient with no mobile: how many are they?

*Who could be harmed*

- **11.9%** of 2025 appointments had no registered mobile
- **31.4%** of appointments for patients aged 60 or over had no mobile
- **24.0%** of appointments with no mobile were missed

The patients the pilot could not include already miss more than most.

#### [day2#protection-costs] What would it add, each year, to phone the patients a text cannot reach?

*Protecting them has a price*

- Reminders alone: SAR 673,302 a year
- With the calls: SAR 962,715 a year, about SAR 289,000 more
- The pilot cannot say whether calls cut misses: that is a **limit to state**, not to hide

#### [day2#reversal-statement] A reversal statement says in advance what result would change your recommendation

*The sentence that makes you credible*

- If, after rollout, reminders cut missed appointments by less than 2.4 points for two months in a row, the cost per extra visit is over SAR 60 and we would return to the committee to narrow reminders to appointments booked over 30 days ahead.

- The measure, the threshold, and what you would do
- It goes into the memo's "What we will monitor"

#### [day2#mix-shift-total] The total rose from 19.3% to 20.4%. Are the reminders failing?

*After the first quarter of phase one*

| Booked ahead | Share, Q4 2025 | Missed, Q4 2025 | Share, Q1 2026 | Missed, Q1 2026 |
| --- | --- | --- | --- | --- |
| Under 7 days | 24.7% | 11.9% | 14.0% | 11.0% |
| 7 to 14 days | 25.5% | 18.0% | 17.0% | 16.7% |
| 15 to 30 days | 27.9% | 21.0% | 24.0% | 19.5% |
| Over 30 days | 21.9% | 27.2% | 45.0% | 25.3% |
| **All appointments** | 100% | **19.3%** | 100% | **20.4%** |

Every band fell by 0.9 to 1.9 points. The total rose 1.1 points, because bookings over 30 days ahead, the ones missed most, went from about a fifth of appointments to almost half: a mix shift.

#### [day2#mix-shift-brief] How would you say this to the committee in two sentences?

*How to brief it*

- **18.0%** like for like: Q1 2026 rates at the Q4 2025 mix, against 19.3%
- **20.4%** the total as recorded: more far-ahead bookings

- "Every kind of booking was missed less than last quarter. The overall rate rose because far more appointments are now booked over 30 days ahead, the kind missed most. At last quarter's mix, the rate fell from 19.3% to 18.0%."

- Compute the like-for-like figure: this quarter's rates weighted by the earlier quarter's shares
- Show the parts beside the total, and name what moved the mix

#### [day2#check-reversal] Which result should reverse the recommendation?

*Checkpoint*

**Question:** Finance's ceiling is SAR 60 per extra attended visit, which the pilot's costs reach at an effect of 2.4 points. After rollout, which result should send you back to the committee?

- A. One month in which the effect is 2.1 points
- B. An effect of 3.5 points, below the pilot's 4.6
- C. An effect below 2.4 points for two months in a row
- D. A slight fall in patient satisfaction with the messages

#### [day2#lab-2-4] Assumptions and the reversal point

Lab 2.4 · 25 min

List the assumptions under the recommendation, compute the break-even effect and three scenarios, and name who could be harmed and what the fallback costs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_4_what_would_change.ipynb)

- [ ] List the assumptions behind the recommendation (5 min)
- [ ] Compute the break-even effect (5 min)
- [ ] Three scenarios: cost per extra visit (6 min)
- [ ] Who could be harmed, and the fallback's cost (5 min)
- [ ] Write the reversal statement (4 min)
- [ ] ✱ Stretch: A chart of cost per extra visit against the effect, with the ceiling marked

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **The title is the finding.** A reference line the decision uses, a labelled break where the measure changed, one annotation; the same numbers in both languages.
- **Frequencies, not jargon.** About 5 fewer in every 100, between 3 and 7. Test it on someone who is not an analyst.
- **Name the reversal.** The assumptions, the break-even, the scenarios and who could be harmed; like for like when the mix moves.

#### [day2#next] Day 3: Brief and defend

*Next*

Tomorrow you write the memo, test whether it is worth its cost on the committee's own measure, and brief and defend it out loud.

## Day 3: Brief and defend

The two-page memo, the numbers checked, the briefing defended

#### [day3#title] Brief and defend

*SDAIA Academy · Data Storytelling and Decision Briefings*

Day 3: The two-page memo, the numbers checked, the briefing defended

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-308

#### [day3#agenda] Brief and defend

*Today*

- **Session 1 · The two-page memo**: A memo the decision maker can act on: recommendation, evidence, uncertainty, alternatives, what to monitor, limits
- **Session 2 · Significance, value and the stated objective**: Is a clear effect worth its cost, and did the pilot measure what the decision maker asked for? Decide on expected value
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

- Action first; then one number, the cost against the test, the protection, the condition

#### [day3#evidence-points] Each evidence point: one claim, its number, its source

*Section 2*

1. **Missed appointments are a large, steady loss.** 5,901 of 30,000 missed in 2025. (F11, F04)
2. **Reminders work.** Randomised, 5,012 appointments: 18.6% missed without, 14.0% with. (F01)
3. **They pay for themselves.** About SAR 31 per extra visit; SAR 56 at the low end. (F02, F13)

> **The source in brackets** lets a reviewer audit a claim in seconds.

#### [day3#number-ledger] Every number in the memo comes from one list, with unit and source

*The number ledger*

| name | value | unit | source |
| --- | --- | --- | --- |
| `effect_pp` | 4.6 | points | F01 |
| `cost_per_visit` | 31 | SAR | F02; costs.json |
| `breakeven_pp` | 2.4 | points | costs.json; computed |
| `nomobile_share` | 11.9 | % | F05 |

Four of the 52 rows of `labs/data/ledger.csv`.

#### [day3#trace-every-number] Trace every number in the draft to the ledger

*Before anyone else reads the draft*

```python
# file: Lab 3.1
draft = rec + "\n" + "\n".join(ev)
missing = U.untraced(draft)
U.check(not missing,
        "every number is in the ledger")
```

- Lists each number with the ledger entry it matches
- No match: a typo, a rounding the ledger lacks, or a number nobody approved
- Fix it, or add it to the ledger with its source

#### [day3#monitor-and-limits] What you will monitor and who could be harmed belong in the recommendation

*Sections 5 and 6*

- **Monitor.** The monthly gap between clinics with and without reminders in phase one; review below 2.4 points two months running. The miss rate of patients without a mobile (24.0% in 2025) must not rise.
- **Limits and harm.** 11.9% of appointments had no mobile; the pilot could not include them. Calls cost SAR 289,413 a year and are untested. Dermatology: too few to decide.

#### [day3#two-pages] Two pages force the choices a decision maker would otherwise make

*The limit is the point*

- **571** words in the reference memo
- **6** sections
- **0** numbers outside the ledger

> **What goes wrong.** Filling two pages because they are there.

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

#### [day3#breakeven-recall] Even at its low end, the pilot only just clears yesterday's break-even

*Before the memo goes out*

- **2.4** points: below it, an extra visit costs over SAR 60
- **2.5 to 6.6** points fewer missed appointments, the pilot's range
- **SAR 31** per extra visit in the Session 1 memo

Two checks: is a clear result a good buy, and was the right thing measured?

#### [day3#significance-vs-value] Significance asks "is it zero?"; value asks "is it worth what it costs?"

*Two questions about one result*

- **Significance.** The interval excludes zero. The p-value says how rare data like this would be if there were no effect; p < 0.05 is a convention about chance, not price or size.
- **Value.** The gain times what one unit is worth, minus the cost, across the whole interval.

> **Rule.** Decide on value, with the interval beside it, not on p < 0.05.

#### [day3#clear-not-worth-it] Remind only the bookings made over 30 days ahead. Would you buy it?

*One of the alternatives*

- **5.8** points fewer missed (0.9 to 10.8)
- **22.0%** of appointments are booked over 30 days ahead
- **SAR 106** per extra visit, against a ceiling of SAR 60

**Clear, but not worth it.** The fixed fee falls on a fifth of the reminders: almost twice the ceiling per visit.

#### [day3#unclear-worth-it] What would leaving Dermatology out of the rollout save?

*A clinic with an unclear result*

- Dermatology alone: 0.3 points, between −8.1 and 8.8. Not significant
- With the platform bought, one more message costs SAR 0.07
- It pays above 100 × 0.07 / 60 = **0.12 points**

- **SAR 70** of messages per 1,000 appointments
- **SAR 2,760** of visits per 1,000, if it behaves like the cluster

**Unclear, but worth it.**

#### [day3#expected-value] How much is the option worth on average, and how often would it lose money?

*The whole interval, priced*

> **Recap.** An expected value is the average result over everything that could happen, weighted by chance.

```python
# file: Lab 3.2 · step 4
net = 60 * gain / 100 * reminders - annual_cost
# se: the spread behind the interval
g = rng.normal(gain, se, 10_000)   # plausible gains
loss = ((60 * g / 100 * reminders - annual_cost) < 0).mean()
```

- Expected net value: the net value at the estimate
- Chance of a loss: the share of plausible gains below the break-even
- On missed appointments: about SAR 630,000 a year; 2 chances in 100 of a loss

#### [day3#stated-objective] Did the pilot report what the committee asked for?

*Back to the request*

- **The proxy.** A measure that stands in for the real one. Here the miss rate: easy to count, and the pilot's headline.
- **The stated objective.** What the decision maker asked for. Here slots that served a patient: the booked patient came, or the slot went to someone else.

> **What goes wrong.** A reminder turns a miss into a cancellation; if nobody takes the slot, no extra patient is seen.

#### [day3#proxy-moved-more] Missed appointments fell 4.6 points. How much did slots that served a patient rise?

*The pilot, counted again*

| In the pilot | Without a reminder | With a reminder |
| --- | --- | --- |
| Missed | 18.6% | 14.0% |
| Cancelled ahead | 2.1% | 6.1% |
| The booked patient came | 79.3% | 79.9% |
| **Slot served a patient** | **80.6%** | **83.8%** |

The gain is 3.2 points (1.1 to 5.3): most of the drop became cancellations, and 62% of cancelled slots were refilled.

#### [day3#priced-on-objective] With a gain of 3.2 points, what does a visit cost, and how likely is a loss?

*The same option, priced on what was asked*

| Measure | Gain, points | SAR per extra visit | Expected net value a year | Chance below break-even |
| --- | --- | --- | --- | --- |
| Missed appointments | 4.6 (2.5 to 6.6) | 31 | about SAR 630,000 | about 2 in 100 |
| Slots that served a patient | 3.2 (1.1 to 5.3) | 44 | about SAR 239,000 | about 1 in 5 |

> **The decision.** Still worth buying, but not safe across the interval: phase one is the test.

#### [day3#memo-after-check] What changes in the memo before it goes out

*The memo, revised*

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

- **The memo.** 571 words, six headings, about fifty numbers. The reader skims, rereads, checks a figure.
- **The three-minute briefing.** 331 words, a handful of round numbers, and five signposts: spoken words such as "first" or "now the condition" that tell the listener where you are.

#### [day3#speaking-rate] Measure your own speaking rate before you write a timed script

*Timing*

- **58** words in the test paragraph
- **30 s** to read it at meeting pace
- **116** words a minute: 348 words in three minutes

#### [day3#spoken-structure] One structure carries any short briefing

*A spoken structure*

1. **Answer** in the first 30 seconds, with one number
2. **First, second, third** one reason and one number each
3. **The condition** what you do not know, and how you will find out
4. **Close** the answer again, then questions

#### [day3#first-thirty-seconds] The committee hears the recommendation and its price first

*The opening of the reference script*

- "Chief Executive, my recommendation is to buy the text-reminder platform and send a reminder before every outpatient appointment, in two phases. In our pilot, reminders cut missed appointments by about 5 in every 100. Counting only the slots that served a patient, each extra visit cost about SAR 44, under finance's limit of SAR 60."

#### [day3#say-what-is-not-known] Name the gap before the panel finds it, and how you will close it

*Saying what is not known*

- "The effect was smaller in the last four weeks of the pilot. That may be chance, and we do not know yet. So we will check slots served every month, and if the gain falls below 2.4 points two months running, I will come back to this committee."

> **Pattern.** What we see, what we do not know, what we will do, and when you will hear.

#### [day3#timed-feedback] Two peers, a timer and three questions after the briefing

*Rehearse with listeners*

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

*What lies behind a question*

| Question from the practice set | What it tests |
| --- | --- |
| How sure are you the effect is not just luck? | Evidence |
| What if the effect is half what the pilot showed? | Cost |
| What happens to the patients who have no mobile? | Scope |
| Will the effect last after the first months? | Durability |
| Why not remind only appointments booked far ahead? | Alternative |
| Will this reduce emergency admissions? | Unanswerable |

#### [day3#answer-evidence-limit] A direct answer, the evidence, and its limit

*One shape for every answer*

- The finance director: "What if the effect is half what the pilot showed?"
- answer: At half the gain it would be well over the limit.
- evidence: The cost passes SAR 60 below 2.4 points; half of 3.2 is 1.6, about SAR 88 per visit.
- limit: That is why phase one is checked every month before phase two.

#### [day3#evidence-question] "How sure are you the effect is not just luck?"

*A question about the evidence*

- **Answer.** It is very unlikely to be luck.
- **Evidence.** Patients were randomised; the effect runs from 2.5 to 6.6 points, all above zero.
- **Limit.** That rules out chance as the whole story, not a smaller effect after rollout.

#### [day3#cannot-be-answered] "Will this reduce emergency admissions?"

*The question the evidence cannot answer*

- "We do not know. The pilot measured missed outpatient appointments, not admissions, so nothing in it can answer that. We could find out by linking phase one's reminded patients to their emergency visits over the following year, with the data protection officer's approval."

> **What goes wrong.** A plausible guess dressed as an answer: "probably, since fewer missed appointments means better care".

#### [day3#hostile-questions] Answer the question, not the tone

*When the tone is hard*

- Repeat the question in neutral words if it helps
- Give the direct answer in the first sentence, even if it is "no"
- Do not defend the analysis; show the evidence and its limit
- Bridge back to the recommendation in one sentence, then stop

#### [day3#capstone-case] A second decision: a school-bus routing tool at a regional education directorate

*The capstone case*

- The tool ran on 36 of 110 bus routes last term
- One wants it everywhere, one asks if it pays, one hears that village rides got longer
- Twelve findings of mixed value, a routes file, costs and a rule on the longest ride

- **You submit.** A public GitHub repository with the memo, charts, number ledger and drafting history. Then a ten-minute briefing and five minutes of questions.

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

## Capstone: Capstone project presentations

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Data Storytelling and Decision Briefings*

Capstone

Data Science Track · 3 teaching days + capstone day · 10 min talk and demo · 5 min Q&A · DS-308

#### [capstone#agenda] How the day runs

*Capstone*

- **Supervised rewrite**: without AI: a findings list turned into a one-page answer-first summary
- **Final preparation**: a last rehearsal of the ten-minute briefing, the charts on this screen
- **Briefings**: ten minutes each, then five minutes of questions from the panel
- **Review and closing**: the panel's review, what comes next

#### [capstone#the-brief] A regional education directorate: should the routing tool run on every bus route?

*The case*

- **The request.** "The routing tool ran on 36 of our 110 bus routes last term. The head of transport operations wants it on every route next term, the finance manager needs to know whether it pays for its licence, and the parent liaison officer has heard from parents in the villages that some rides got longer."

- Twelve findings of mixed value, K01 to K12
- The routes before and after, by area and school
- The licence cost and the rule on the longest ride
- The analysts' number ledger

#### [capstone#deliverables] A public repository: the memo, the charts, the ledger, the history

*What you submit*

- **The memo.** Two pages, the six sections of the template
- **The charts.** Source code or specs, in Arabic and English
- **Number ledger.** Every number in the memo, with its unit and source
- **Drafting history.** Commits that show how the memo was written

> **AI policy.** AI-full for polishing the memo, provided every number is traced to the ledger. The briefing and its answers are unaided.

#### [capstone#rubric] Six criteria, 100 points

*How the capstone is scored*

| Item | Value |
| --- | --- |
| Decision framed, recommendation first | 20% |
| Evidence chosen, grouped and sourced | 20% |
| Explanatory charts in Arabic and English | 15% |
| Uncertainty, value, limits and harm, in plain words | 15% |
| Every number traced to the ledger | 10% |
| The briefing and the answers | 20% |

#### [capstone#course-result] Three assessed pieces make the course result

*The course result*

- **20%** the supervised rewrite: 45 minutes, without AI
- **35%** the decision memo, on the rubric
- **45%** the live briefing and questions, two assessors

> **Passing.** 70% overall, and at least 60% on the live briefing.

#### [capstone#format] Ten minutes to brief, five to answer

*Format*

- **The answer.** In the first 30 seconds: what to do, and the one number that justifies it.
- **The reasons.** Three, each with its chart and one number, in the order the committee will ask.
- **The condition.** What you do not know, who could be harmed, what you will monitor.

> **The panel** plays the steering committee and asks at least one question the evidence cannot answer.

#### [capstone#what-the-panel-looks-for] The panel will look for what a careful analyst leaves out, and what they keep

*The case's traps*

- A subgroup picked after the fact, a single small route, a vendor's promise: discards, with reasons
- A survey with a low response rate: context at most
- The rural routes: who could be harmed, against the directorate's rule on the longest ride
- The licence against the savings: the test the finance lead will apply

#### [capstone#running-order] Who briefs when

*Running order*

| # | Presenter | Recommendation in one line |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final preparation · 20 minutes

*Before the first briefing*

Rehearse once against a timer, open your charts on this screen, check your repository link.

#### [capstone#now-presenting] Briefing

*Now briefing*

##### Questions

#### [capstone#review] What the briefings showed

*Panel review*

- **Strongest patterns.** What several briefings got right.
- **Common gaps.** What most memos or answers would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** brief one real decision at work with a two-page memo and its number ledger, and share it with your trainer
- **Your memo and charts stay yours:** keep the repository as a portfolio piece
- **Next Academy course:** DS-310 Problem Framing and Analytical Review

#### [capstone#thanks] Thank you

*SDAIA Academy*

Data Storytelling and Decision Briefings
