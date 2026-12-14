---
course: "Data Storytelling and Decision Briefings"
code: "DS-308"
version: "2027.1.0"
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

- **Session 1 · Charts that explain**: An exploratory chart answers your questions; an explanatory chart answers the reader's, with the finding in its title
- **Session 2 · Annotation and emphasis**: One message per chart: direct labels, one colour for emphasis, one annotation, in Arabic and English
- **Session 3 · Uncertainty people can use**: Ranges and natural frequencies, and why words such as 'likely' are read so differently
- **Session 4 · What would change our mind**: The assumptions under a recommendation, the result that would reverse it, scenarios, and who could be harmed

#### [day2#review-day1] Which finding carries the recommendation?

*Review of Day 1*

**Question:** You are sorting the analysts' findings for the chief executive's decision on reminders. Which one is a claim, not context or a discard?

- A. 81% of surveyed patients said they would like reminders
- B. The average wait in the clinic lobby was 34 minutes
- C. Reminders cut missed appointments from 18.6% to 14.0% in a randomised pilot
- D. Reminders sent on Thursdays cut misses by 5.9 points

### Session 1: Charts that explain

#### [day2#s1] Charts that explain

*Session 1*

- Tell an exploratory chart from an explanatory one
- Write a chart title that states the finding
- Remove what does not serve the finding

#### [day2#exploratory-vs-explanatory] An exploratory chart answers your question; an explanatory chart answers the reader's

*Two jobs for a chart*

- **Exploratory.** For you, while you look. Many charts, default settings, titles that name variables. Fast and disposable.
- **Explanatory.** For a reader with ten minutes. One chart per message, the finding in the title, nothing that does not serve it.

> **What goes wrong.** Pasting the exploratory chart into the memo because it is correct. Correct is not the same as clear.

#### [day2#recap-marks-encodings] Building a chart is DS-203; this course decides what the chart says

*Recap from DS-203*

- A chart maps data to **marks** (bars, lines, points) through **encodings** (position, length, colour)
- Position and length are read most accurately; colour is for grouping and emphasis
- The labs use Vega-Altair, a Python interface to the Vega-Lite grammar; ggplot2 or a business intelligence tool work the same way

#### [day2#lead-chart-before] The analysts' lead-time chart is correct, and the reader still has to find the point

*The analysts' chart*

Figure: Bar chart titled no_show_rate by lead_band: four bars in alphabetical order, each a different colour, with a legend repeating the band names

- The title names two variables
- Bands in alphabetical order, not by days
- Four colours that mean nothing, and a legend for them
- Axis titles in code: `no_show_rate`

#### [day2#title-states-finding] Write the finding in the title, with its number

*The single biggest change*

| Before: names variables | After: states the finding |
| --- | --- |
| `no_show_rate by lead_band` | Appointments booked over 30 days ahead were missed 27.4% of the time |
| `rate by month, clinic` | About one appointment in five was missed in every month of 2025 |
| `has_mobile x age_band` | Half the appointments of patients aged 75 or over had no mobile to remind |

The subtitle says what is measured: the comparison, the population, the year.

#### [day2#lead-chart-after] Same data: ordered bands, one highlight, the finding on top

*Lab 2.1, the lead-time chart rebuilt*

Figure: Bar chart titled: appointments booked over 30 days ahead were missed 27.4% of the time, against 11.4% when booked under 7 days ahead. Bands in order of days, grey bars with the over 30 days bar in coral

#### [day2#remove-what-does-not-serve] Everything on the chart either serves the finding or competes with it

*Subtract before you add*

- **Legend**: replace with direct labels or an axis
- **Colours**: one for the message, grey for the rest
- **Gridlines and borders**: off, unless the reader reads values
- **Code names**: replace with words

> **Keep** what protects the reader from misreading: a zero baseline for bars, the unit, the population.

#### [day2#monthly-before-after] Six tangled clinic lines become one line that says the year was steady

*Lab 2.1, the monthly chart*

Figure: Before: six coloured lines, one per clinic, crossing each other month by month, with a legend

Figure: After: one line for the cluster, between 18.3% and 22.0% in every month of 2025, titled about one appointment in five was missed in every month

#### [day2#mobile-after] The chart that surprises the committee is the one about who is left out

*Lab 2.1, the third chart*

Figure: Bar chart of the share of appointments without a registered mobile by age band: 5.0% for 0 to 17, 2.8% for 18 to 39, 5.5% for 40 to 59, 20.3% for 60 to 74 and 51.3% for 75 or over, highlighted

#### [day2#check-explanatory] Which title makes the chart explanatory?

*Checkpoint*

**Question:** A bar chart shows the miss rate for four lead-time bands, from 11.4% to 27.4%. Which title turns it into an explanatory chart?

- A. Appointments booked over 30 days ahead were missed 27.4% of the time
- B. Miss rate by booking lead time, 2025
- C. Lead time and attendance: an overview
- D. Remind only appointments booked far ahead

#### [day2#lab-2-1] Charts retitled as findings

Lab 2.1 · 25 min

Rebuild the analysts' three exploratory charts in Vega-Altair so each title states its finding and everything that does not serve it goes, with a note on each change.

[D2_1_explanatory_charts.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_1_explanatory_charts.ipynb)

- [ ] Audit the three exploratory charts (4 min)
- [ ] Compute the finding each chart shows (6 min)
- [ ] Rebuild the lead-time chart: title, order, one highlight (6 min)
- [ ] Rebuild the other two charts (6 min)
- [ ] Note each change and save before and after (3 min)
- [ ] ✱ Stretch: Rebuild one of the charts in ggplot2 or a business intelligence tool

### Session 2: Annotation and emphasis

#### [day2#s2] Annotation and emphasis

*Session 2*

- Choose the one message a chart carries
- Replace a legend with direct labels and one annotation
- Lay out the same chart in Arabic with the same numbers

#### [day2#one-message] Decide the one message the chart carries, in one sentence

*Before you draw*

- Reminders cut missed appointments in every block, but the gap narrowed to 1.9 points in weeks 9 to 12.

- At most 20 words, with a number: it becomes the title
- Everything else on the chart either supports that sentence or goes

#### [day2#pilot-by-block] The gap between the arms was 6.2, 5.7 and then 1.9 points

*Lab 2.2, computed from the pilot*

| Block | No reminder | With a reminder | Gap |
| --- | --- | --- | --- |
| Weeks 1-4 | 18.7% | 12.5% | 6.2 |
| Weeks 5-8 | 19.1% | 13.4% | 5.7 |
| Weeks 9-12 | 17.9% | 16.0% | 1.9 |

#### [day2#direct-labels] Label the lines where they end, and drop the legend

*Legends make readers look away*

1. **With a legend** eye on the line, then the legend, then back to the line
2. **Direct labels** the name and the last value sit at the end of each line

> **Bonus.** Direct labels do not depend on telling colours apart.

#### [day2#one-colour] The reminder line in colour, the comparison in grey

*Colour is emphasis*

- **The subject.** The line the message is about: a strong colour, thicker
- **The comparison.** Grey: present, readable, quiet
- **The annotation.** One accent, at the point that matters

#### [day2#pilot-chart-annotated] One annotation, at the moment the message is about

*Lab 2.2, the English version*

Figure: Line chart of missed appointments by four-week block: the reminder line in blue at 12.5%, 13.4% and 16.0%, the no-reminder line in grey at 18.7%, 19.1% and 17.9%, labelled at their ends, with one note at weeks 9 to 12: gap 1.9 points, check monthly after rollout

#### [day2#bilingual-rules] Two languages, one table of numbers

*Arabic and English*

- Both versions draw from the **same data**: only the words change
- **Western digits** in both, as the memo and the ledger use them
- The Arabic title states the same finding and is aligned to the right
- Decide the direction of the time axis once, and keep it in every chart

> **What goes wrong.** Retyping numbers into the second version. One digit changes, and the panel finds it.

#### [day2#pilot-chart-arabic] The same chart for an Arabic reader, with the same numbers

*Lab 2.2, the Arabic version*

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

[D2_2_bilingual_annotation.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_2_bilingual_annotation.ipynb)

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

#### [day2#interval-answers-how-sure] 4.6 points fewer misses, and the interval says how sure: 2.5 to 6.6

*What the analysis gives you*

- **18.6%** missed without a reminder
- **14.0%** missed with a reminder
- **2.5 to 6.6** points fewer, 95% interval

#### [day2#two-methods-agree] A bootstrap gives the same range: the method is not the message

*Where the interval comes from*

| Method | Interval, points |
| --- | --- |
| Normal approximation | 2.5 to 6.6 |
| Bootstrap, 4,000 resamples | 2.6 to 6.5 |

Resampling each arm with replacement, the middle 95% of the differences (DS-201).

#### [day2#natural-frequencies] Say it as people out of a group: about 5 fewer missed in every 100

*Natural frequencies*

- **19 in 100** missed without a reminder
- **14 in 100** missed with a reminder
- **3 to 7** fewer in every 100, the range

Per 1,000 appointments: 186 and 140 missed, 46 fewer (between 25 and 66).

#### [day2#verbal-probability] "Likely" meant anything from 40% to 90% to the same 46 readers

*Words readers misread*

| Phrase | Median answer | Middle 80% of answers |
| --- | --- | --- |
| Almost certainly | 95% | 85% to 99% |
| Likely | 70% | 60% to 86% |
| We believe | 70% | 50% to 85% |
| We doubt | 25% | 9% to 43% |
| Unlikely | 20% | 9% to 35% |

#### [day2#absolute-before-relative] "A 25% reduction" and "4.6 points fewer" are the same result; lead with the one people can picture

*Absolute and relative*

- **Relative.** 25% fewer missed appointments. Sounds large; hides that the start was 18.6%.
- **Absolute.** From about 19 to about 14 in every 100. The reader sees the start and the end.

> **Rule.** Absolute first, in natural frequencies. Add the relative figure only if someone asks for it.

#### [day2#the-paragraph] 58 words a chief executive can restate after one reading

*Lab 2.3, the reference paragraph*

- Without a reminder, about 19 in every 100 appointments were missed; with a text reminder, about 14. So reminders saved about 5 appointments in every 100. The true saving could be as low as 3 or as high as 7 in every 100. Even at the low end, the cost per extra visit stays under the finance ceiling.

- No "confidence interval", no "percentage points", no "significant"
- The range as two numbers, and what the range means for the decision

#### [day2#timed-restatement] The test is whether a non-specialist restates it correctly, against a timer

*The evidence for this outcome*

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

[D2_3_natural_frequencies.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_3_natural_frequencies.ipynb)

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

#### [day2#assumptions-under-it] Every recommendation rests on assumptions; list them with the sign that one has failed

*What the recommendation rests on*

| Assumption | You would see, if it were wrong |
| --- | --- |
| The pilot's effect holds in every clinic | The miss rate falls by less than the break-even |
| The effect stops fading | The monthly gap keeps shrinking |
| Fee and message price stay as quoted | Cost per visit over the ceiling at the same effect |
| Patients without a mobile can be reached | Their miss rate rises |

#### [day2#break-even] Below 2.4 points, each extra visit costs more than SAR 60

*Lab 2.4, from costs.json*

```python
# file: Lab 2.4 · break-even
reminded = 540_000 * mobile_share
annual = 640_000 + 0.07 * reminded
# SAR per visit = annual / (effect/100 * reminded)
breakeven = 100 * annual / (60 * reminded)
```

- **2.4** points: the break-even effect
- **2.5** points: the low end of the pilot's interval

#### [day2#three-scenarios] Three scenarios: two pass finance's test, one fails it

*Lab 2.4*

| Scenario | Effect, points | SAR per extra visit |
| --- | --- | --- |
| The pilot's effect | 4.6 | 31 |
| Low end of the interval | 2.5 | 56 |
| Weeks 9 to 12 only | 1.9 | 76 |

The ceiling is SAR 60 per extra attended visit.

#### [day2#cost-curve] The cost per extra visit climbs steeply as the effect shrinks

*Lab 2.4 stretch*

Figure: Curve of SAR per extra visit against the effect from 1 to 8 points, falling from over 140 to under 20, crossing the dashed SAR 60 ceiling at 2.4 points, with the pilot's interval from 2.5 to 6.6 shaded

#### [day2#who-could-be-harmed] The patients the pilot could not include are the ones most likely to miss

*Who could be harmed*

- **11.9%** of 2025 appointments had no registered mobile
- **24.0%** of their appointments were missed
- **31.4%** of appointments for patients aged 60 or over had no mobile

#### [day2#protection-costs] A phone call in place of the text adds about SAR 289,000 a year

*Protecting them has a price*

- Reminders alone: SAR 673,302 a year
- With a call for every appointment without a mobile: SAR 962,715 a year
- The pilot cannot say whether calls cut misses: that is a **limit to state**, not to hide

#### [day2#reversal-statement] Say in advance what result would make you change your recommendation

*The sentence that makes you credible*

- If, after rollout, reminders cut missed appointments by less than 2.4 points for two months in a row, the cost per extra visit is over SAR 60 and we would return to the committee to narrow reminders to appointments booked over 30 days ahead.

- The measure, the threshold, and what you would do
- It goes into the memo's "What we will monitor"

#### [day2#check-reversal] Which result should reverse the recommendation?

*Checkpoint*

**Question:** Finance's ceiling is SAR 60 per extra attended visit, which the pilot's costs reach at an effect of 2.4 points. After rollout, which result should send you back to the committee?

- A. One month in which the effect is 2.1 points
- B. An effect of 3.5 points, below the pilot's 4.6
- C. An effect below 2.4 points for two months in a row
- D. A fall in patient satisfaction with the messages

#### [day2#lab-2-4] Assumptions and the reversal point

Lab 2.4 · 25 min

List the assumptions under the recommendation, compute the break-even effect and three scenarios, and name who could be harmed and what the fallback costs.

[D2_4_what_would_change.ipynb](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_4_what_would_change.ipynb)

- [ ] List the assumptions behind the recommendation (5 min)
- [ ] Compute the break-even effect (5 min)
- [ ] Three scenarios: cost per extra visit (6 min)
- [ ] Who could be harmed, and the fallback's cost (5 min)
- [ ] Write the reversal statement (4 min)
- [ ] ✱ Stretch: A chart of cost per extra visit against the effect, with the ceiling marked

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **The title is the finding.** One message per chart, one colour for it, direct labels, one annotation; the same numbers in both languages.
- **Frequencies, not jargon.** About 5 fewer in every 100, between 3 and 7. Test it on someone who is not an analyst.
- **Name the reversal.** The assumptions, the break-even, the scenarios, and who could be harmed.

#### [day2#next] Day 3: Brief and defend

*Next*

Tomorrow you write the memo, check an assistant's summary number by number, and brief and defend the recommendation out loud.
