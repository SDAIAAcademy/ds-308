---
course: "Data Storytelling and Decision Briefings"
code: "DS-308"
version: "2027.5.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-308/slides/day1.html"
---

# Data Storytelling and Decision Briefings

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

- **AI-off.** Lab 1.1: you frame the decision before any assistant does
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
