# Capstone: the routing study

A fictional regional education directorate (the capstone's case organisation) tried a routing tool on 36 of its 110
school-bus routes for one term. The Director General needs a recommendation she can take to
the steering committee: two pages, and ten minutes with the committee. All data here is synthetic.

## What is in this folder

| File | What it holds |
|---|---|
| `data/request.md` | The Director General's request |
| `data/findings.json` | Twelve findings of mixed value from the analysts, K01 to K12 |
| `data/routes.csv` | Each route before and after the term: group, area, school type, students, average ride, on-time arrival, daily cost, students riding over 60 minutes |
| `data/costs.json` | The licence cost, the number of school days and the directorate's rule on the longest ride |
| `data/numbers.json` | The analysts' number ledger for the findings |

## What you do

1. Frame the decision: who decides, between which options (doing nothing among them), by which criteria, and
   what would change the choice.
2. Sort the twelve findings into claims, context and discards, with a reason for each discard.
3. Write the answer-first storyline: a headline and three supporting points.
4. Rebuild the charts you need so that each title states its finding, in Arabic and in English, with the same
   numbers.
5. State the uncertainty in plain words, the assumptions, what would reverse the recommendation, and who could be
   harmed. Price the option on the measure the decision maker asked for, and weigh it by expected value.
6. Write the two-page memo on the template of Lab 3.1 (`../data/memo_template.md`), with every number traced.
7. Keep a number ledger: every number in the memo, with its unit and source. If an assistant helped you polish,
   trace every number it touched back to the ledger.
8. Rehearse the ten-minute briefing.

## What you submit

A link to a public GitHub repository holding:

- `memo.md` (or a PDF of it): the two-page memo;
- `charts/`: the code or specifications of every chart in the memo and the briefing, in both languages;
- `ledger.csv`: every number in the memo, with its name, value, unit and source;
- the memo's drafting history: commit as you write, not once at the end.

The capstone is individual. Assistants may be used to polish the memo, provided every number is traced to the
ledger. The briefing and your answers to the panel are unaided.

## How it is scored

The rubric is on the capstone slides and in the course page. Passing the course needs 70% overall and at least
60% on the live briefing.
