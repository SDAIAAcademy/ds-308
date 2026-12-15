# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 1.1 · Frame the decision (AI-off)
#
# Day 1 · Session 1 (Analyses serve decisions) · 25 min.
#
# The cluster's chief executive asked "did the pilot work?". That is a question about the past.
# Her real question is a decision. In this lab you recompute the three numbers that size the problem, then write a
# one-page decision frame: who decides, what the options are, by which criteria, and what evidence would change the
# choice. A peer reviews it.
#
# **AI policy: AI-off.** Do this lab without an assistant. The supervised rewrite of the assessment is AI-off too.
#
# **Reference state.** `data/request.md` (the request), `data/appointments_2025.csv` (30,000 appointments of 2025),
# `data/stakeholders.json`, `data/costs.json`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the request and name what is really asked (4')
# - [ ] 2 · Recompute the baseline numbers from the data (7')
# - [ ] 3 · Decision maker, decision and options (6')
# - [ ] 4 · Criteria and the evidence that would change the choice (6')
# - [ ] 5 · Save one page and swap it with a reviewer (2')
# - [ ] ✱ Stretch · Frame the same request as the finance director would

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-308.git"
    if not Path("/content/data-storytelling").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/data-storytelling"], check=True)
    os.chdir("/content/data-storytelling/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("health.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import pandas as pd
import health as U

# %% [markdown]
# ## 1 · Read the request (4')
#
# Read it twice. Underline the words that name a choice someone must make, and the people who will weigh in.

# %%
print(U.text("request.md"))
for s in U.js("stakeholders"):
    print(f"- {s['name']}: {s['role']}")

# %% [markdown]
# ## 2 · The baseline numbers (7')
#
# ✏️ **Exercise** · From the 2025 appointments, return the number of appointments, the number missed (`status ==
# "no_show"`), the miss rate in percent (one decimal), and the miss rate for appointments booked under 7 days and
# over 30 days ahead (`lead_days`).

# %%
base = U.csv("appointments_2025")


def baseline_numbers(df: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    return {
        "appointments": len(df),
        "missed": int((df.status == "no_show").sum()),
        "rate": float(round(U.miss_rate(df), 1)),
        "under7": float(round(U.miss_rate(df[df.lead_days < 7]), 1)),
        "over30": float(round(U.miss_rate(df[df.lead_days > 30]), 1)),
    }
    # END SOLUTION


# %%
try:
    nums = baseline_numbers(base)
except NotImplementedError:
    R = U.reference("numbers")
    nums = {"appointments": R["baseline_n"], "missed": R["missed_slots_2025"], "rate": R["baseline_rate"],
            "under7": R["lead_under7"], "over30": R["lead_over30"]}
print(nums)
U.check(nums["missed"] == U.reference("numbers")["missed_slots_2025"], "missed appointments match the analysis")
U.check(abs(nums["rate"] - U.reference("numbers")["baseline_rate"]) < 0.05, "the miss rate matches the analysis")

# %% [markdown]
# 🔍 About one appointment in five is missed. Is that the decision, or the reason a decision is needed?

# %% [markdown]
# ## 3 · Decision maker, decision, options (6')
#
# ✏️ **Exercise** · Fill `frame_part_one()`. The decision is a question that ends in a choice ("Should we ... ?"),
# not "did it work". Give at least three options, and keep "do nothing" as one of them: it is always an option,
# and it is the one the others are compared with.

# %%
def frame_part_one() -> dict:
    # BEGIN SOLUTION
    return {
        "decision_maker": "The Chief Executive, with the executive committee",
        "decision": "Should the cluster buy the text-reminder platform for every outpatient clinic this year?",
        "options": [
            "Roll out reminders to every clinic, in two phases",
            "Remind only appointments booked over 30 days ahead",
            "Extend the pilot for another 12 weeks before deciding",
            "Do nothing: keep the current process",
        ],
    }
    # END SOLUTION


# %%
try:
    part1 = frame_part_one()
except NotImplementedError:
    ref = U.reference("frame")
    part1 = {k: ref[k] for k in ("decision_maker", "decision", "options")}
U.check(part1["decision"].strip().endswith("?"), "the decision is written as a question")
U.check(not part1["decision"].lower().startswith(("did ", "was ", "how ")), "the decision looks forward, not back")
U.check(len(part1["options"]) >= 3, "at least three options")
U.check(any("nothing" in o.lower() or "current" in o.lower() for o in part1["options"]), "'do nothing' is an option")

# %% [markdown]
# ## 4 · Criteria, and what would change the choice (6')
#
# ✏️ **Exercise** · Name the criteria the four stakeholders will judge by, each one measurable (a number, a
# threshold or a clear yes/no). Then write the evidence that would change the choice: a result which, if you saw
# it, would make you recommend a different option. Use `data/costs.json` for finance's ceiling.

# %%
print(U.js("costs"))


def frame_part_two() -> dict:
    # BEGIN SOLUTION
    c = U.js("costs")
    return {
        "criteria": [
            f"Cost per extra attended visit under SAR {c['threshold_sar_per_extra_visit']} (finance)",
            "Missed-appointment rate falls by at least 2 points (operations)",
            "No group of patients is worse served than today (patient experience)",
        ],
        "would_change": [
            "An effect too small to keep the cost per extra visit under the ceiling",
            "Evidence that patients without a mobile are left worse off",
            "A national platform available to the cluster within the year at no cost",
        ],
    }
    # END SOLUTION


# %%
try:
    part2 = frame_part_two()
except NotImplementedError:
    ref = U.reference("frame")
    part2 = {k: ref[k] for k in ("criteria", "would_change")}
measurable = [c for c in part2["criteria"] if any(ch.isdigit() for ch in c) or " no " in f" {c.lower()} "]
U.check(len(part2["criteria"]) >= 3, "three or more criteria")
U.check(len(measurable) == len(part2["criteria"]), "every criterion has a threshold or a clear yes/no")
U.check(len(part2["would_change"]) >= 2, "at least two results that would change the choice")

# %% [markdown]
# ## 5 · One page, then a reviewer (2')
#
# The cell writes your frame to `out/decision_frame.md`. Swap with your neighbour: the reviewer accepts the frame
# when they can say, without asking you, who decides, between what, and by which test.

# %%
frame = {**part1, **part2}
page = (f"# Decision frame\n\n**Decision maker.** {frame['decision_maker']}\n\n**Decision.** {frame['decision']}\n\n"
        "**Options**\n" + "\n".join(f"- {o}" for o in frame["options"]) +
        "\n\n**Criteria**\n" + "\n".join(f"- {c}" for c in frame["criteria"]) +
        "\n\n**Evidence that would change the choice**\n" + "\n".join(f"- {w}" for w in frame["would_change"]) +
        f"\n\n**Size of the problem.** {nums['missed']:,} of {nums['appointments']:,} appointments missed in 2025 "
        f"({nums['rate']}%).\n")
U.save("decision_frame.md", page)
U.check(U.words(page) <= 400, f"fits on one page ({U.words(page)} words)")
reviewer = {"who decides": True, "between what": True, "by which test": True}  # ✏️ your reviewer's answers
print("accepted" if all(reviewer.values()) else "revise: " + ", ".join(k for k, v in reviewer.items() if not v))

# %% [markdown]
# ## ✱ Stretch · The finance director's frame
#
# The finance director would frame the same request differently. Write her decision question and her one criterion.

# %%
def finance_frame() -> dict:
    # BEGIN SOLUTION
    return {"decision": "Should this year's budget fund the reminder platform?",
            "criterion": "Cost per extra attended visit under SAR 60, at the low end of the pilot's range"}
    # END SOLUTION


try:
    print(finance_frame())
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why is "did the pilot work?" not yet a decision?
#    <details><summary>Answer</summary>It asks about the past. A decision names a choice between options, made by
#    someone, by a test. The pilot's result is evidence for that choice.</details>
# 2. Why keep "do nothing" in the options?
#    <details><summary>Answer</summary>Every other option is judged against it: its cost is the missed slots that
#    continue.</details>
# 3. What makes "the evidence that would change the choice" useful before you write the memo?
#    <details><summary>Answer</summary>It tells you which numbers the memo must show and which challenge the panel
#    will raise.</details>
#
# **Carry forward.** `out/decision_frame.md`. Lab 1.2 starts from the supplied stakeholder briefs, not from this file.
