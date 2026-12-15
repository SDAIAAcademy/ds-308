# Data Storytelling and Decision Briefings: labs

## Quick start

- Google Colab: open a notebook from the course page; its first cell clones this repository.
- Locally: clone the repository, then from `labs/` run `uv sync` once and `uv run jupyter lab`. Python 3.11 or
  later; everything runs on a laptop processor, with no model download.

Each lab starts from the files in `data/`: none needs the output of another lab. An exercise you skip is replaced
by its reference result (`data/reference/`), so every later cell still runs. Set `HEALTH_QUICK=1` for a faster run
of the bootstrap in Lab 2.3.

The AI-tutor cells use a free hosted model through OpenRouter when the key
`OPENROUTER_API_KEY` is set (copy `.env.example` to `.env`, or use the Colab Secrets panel). Without a key, or
when the free model is busy, a rule-based stand-in answers and says so in its first line: the labs never stop.
Free models change every few weeks: set `TUTOR_MODEL` to one listed at openrouter.ai with a price of 0.

`prepare_data.py` writes every file in `data/` and `capstone/data/` from a fixed seed (the same bytes on every
run): all data is synthetic.

| Unit | Session | Notebook |
|---|---|---|
| Before Day 1 | Setup check | [`00_setup_check.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/00_setup_check.ipynb) |
| Day 1 | Session 1 · Analyses serve decisions | [`D1_1_decision_frame.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D1_1_decision_frame.ipynb) |
| Day 1 | Session 2 · Know the audience | [`D1_2_stakeholders.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D1_2_stakeholders.ipynb) |
| Day 1 | Session 3 · From findings to claims | [`D1_3_sort_findings.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D1_3_sort_findings.ipynb) |
| Day 1 | Session 4 · Answer first | [`D1_4_answer_first.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D1_4_answer_first.ipynb) |
| Day 2 | Session 1 · Titles, reference lines and breaks | [`D2_1_reference_lines_breaks.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_1_reference_lines_breaks.ipynb) |
| Day 2 | Session 2 · Annotation and emphasis | [`D2_2_bilingual_annotation.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_2_bilingual_annotation.ipynb) |
| Day 2 | Session 3 · Uncertainty people can use | [`D2_3_natural_frequencies.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_3_natural_frequencies.ipynb) |
| Day 2 | Session 4 · What would change our mind | [`D2_4_what_would_change.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D2_4_what_would_change.ipynb) |
| Day 3 | Session 1 · The two-page memo | [`D3_1_decision_memo.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D3_1_decision_memo.ipynb) |
| Day 3 | Session 2 · Significance, value and the stated objective | [`D3_2_value_and_objective.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D3_2_value_and_objective.ipynb) |
| Day 3 | Session 3 · Spoken briefings | [`D3_3_spoken_briefing.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D3_3_spoken_briefing.ipynb) |
| Day 3 | Session 4 · Handling hard questions | [`D3_4_hard_questions.ipynb`](https://colab.research.google.com/github/SDAIAAcademy/ds-308/blob/main/labs/D3_4_hard_questions.ipynb) |

The notebooks are generated from the percent-format sources in `labs/_src/` by `labs/_tools/py2nb.py` (`uv run python _tools/py2nb.py` from `labs/`), which also writes the solutions to `labs/solutions/`. Edit the sources, not the notebooks.

On Windows, running a notebook from the command line (`jupyter execute`) needs `PYTHONUTF8=1` so the Arabic in
Labs 2.2 and 2.3 is read correctly; Jupyter Lab and Colab need nothing.
