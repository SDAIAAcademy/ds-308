---
course: "Data Storytelling and Decision Briefings"
code: "DS-308"
version: "2027.5.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-308/slides/day2.html"
---

# Data Storytelling and Decision Briefings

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
