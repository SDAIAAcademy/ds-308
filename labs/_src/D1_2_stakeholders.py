# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 1.2 · Four stakeholders
#
# Day 1 · Session 2 (Know the audience) · 25 min.
#
# Four people will read the memo and sit at the briefing. Each knows something different, needs something
# different, and will challenge something different. You map them, and for each challenge you prepare the number
# that answers it, computed from the pilot.
#
# **AI policy: AI-tutor.** You may ask the tutor (task 5) for feedback on your map; it does not write it for you.
#
# **Reference state.** `data/stakeholders.json` (four briefs), `data/pilot.csv` (5,012 pilot appointments),
# `data/costs.json`, `data/ledger.csv`. Nothing from Lab 1.1.
#
# **Tasks**
# - [ ] 1 · Read the four briefs (3')
# - [ ] 2 · Map what each knows, needs and will challenge (8')
# - [ ] 3 · Compute the number each challenge needs (7')
# - [ ] 4 · Order the briefing for the decision maker (4')
# - [ ] 5 · Ask the tutor what your map misses (3')
# - [ ] ✱ Stretch · Add a fifth stakeholder: the clinic clerks who send the reminders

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
    while not Path("nakhla.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import pandas as pd
import nakhla as U

# %% [markdown]
# ## 1 · The four briefs (3')

# %%
people = U.js("stakeholders")
for p in people:
    print(f"{p['name']} ({p['role']})\n  {p['brief']}\n")

# %% [markdown]
# ## 2 · Know, need, challenge (8')
#
# ✏️ **Exercise** · For each person, one line each: what they already **know**, what they **need** from you to act,
# and the **challenge** they will raise. Write the challenge as the question they would ask, in their words.

# %%
def stakeholder_map() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"name": "Chief Executive", "knows": "misses are a problem; not the pilot's numbers",
         "needs": "a yes or no she can defend to the board, with the cost",
         "challenge": "Why not wait for a national platform?"},
        {"name": "Operations Director", "knows": "the clinics and the pilot from the inside",
         "needs": "a rollout plan the clerks can carry",
         "challenge": "What happens to slots freed at short notice?"},
        {"name": "Finance Director", "knows": "the budget and the ceiling of SAR 60 per extra visit",
         "needs": "the cost per extra attended visit, and how sure we are",
         "challenge": "Will the effect last after the first months?"},
        {"name": "Patient Experience Lead", "knows": "complaints from older patients",
         "needs": "assurance that nobody is left worse off",
         "challenge": "What about patients without a mobile number?"},
    ]
    # END SOLUTION


# %%
try:
    smap = stakeholder_map()
except NotImplementedError:
    smap = U.reference("stakeholder_map")
U.check(len(smap) == 4 and all(m.get(k) for m in smap for k in ("knows", "needs", "challenge")),
        "four people, each with knows, needs and challenge")
U.check(all(m["challenge"].strip().endswith("?") for m in smap), "every challenge is a question")
print(pd.DataFrame(smap).to_string(index=False))

# %% [markdown]
# ## 3 · The number each challenge needs (7')
#
# ✏️ **Exercise** · Compute from the pilot: (a) the miss rate in the reminder arm by 4-week block (weeks 1 to 4,
# 5 to 8, 9 to 12) against control, for the finance director; (b) the share of cancelled-ahead slots that were refilled, for
# The operations director; (c) the 2025 miss rate of appointments with no mobile number, for the patient experience lead. Return them in a dict.

# %%
pilot = U.csv("pilot")
base = U.csv("appointments_2025")


def challenge_numbers() -> dict:
    # BEGIN SOLUTION
    blocks = {}
    for name, (a, b) in {"weeks 1-4": (1, 4), "weeks 5-8": (5, 8), "weeks 9-12": (9, 12)}.items():
        e = U.pilot_effect(pilot[pilot.week.between(a, b)])
        blocks[name] = float(round(e["diff"], 1))
    canc = pilot[pilot.cancelled_ahead == "yes"]
    return {
        "effect_by_block": blocks,
        "refill_pct": round(100 * (canc.slot_refilled == "yes").mean()),
        "nomobile_rate": float(round(U.miss_rate(base[base.has_mobile == "no"]), 1)),
    }
    # END SOLUTION


# %%
try:
    cn = challenge_numbers()
except NotImplementedError:
    cn = U.reference("challenge_numbers")
print(cn)
R = U.reference("numbers")
U.check(cn["refill_pct"] == R["refill_pct"], "refilled share matches the analysis")
U.check(abs(cn["nomobile_rate"] - R["nomobile_rate"]) < 0.05, "no-mobile miss rate matches")
U.check(abs(cn["effect_by_block"]["weeks 9-12"] - R["late_pp"]) < 0.05, "the last block matches F10")

# %% [markdown]
# 🔍 The effect in weeks 9 to 12 is much smaller than in weeks 1 to 4. Which stakeholder will see that first, and
# what will they conclude? Keep the answer: it is Day 2's session 4.

# %% [markdown]
# ## 4 · Order the briefing (4')
#
# ✏️ **Exercise** · The decision maker has ten minutes. Return the four challenges in the order you will answer them
# in the briefing, the decision maker's first, and say in one line why.

# %%
def briefing_order() -> tuple[list[str], str]:
    # BEGIN SOLUTION
    return (["Chief Executive", "Finance Director", "Patient Experience Lead", "Operations Director"],
            "The decision first, then the criterion that can stop it (cost), then the risk to patients, then delivery.")
    # END SOLUTION


# %%
try:
    order, why = briefing_order()
except NotImplementedError:
    order, why = U.reference("briefing_order")["order"], U.reference("briefing_order")["why"]
U.check(order[0] == "Chief Executive", "the decision maker's question comes first")
U.save("stakeholders.md", "# Stakeholder map\n\n" + "\n".join(f"- **{m['name']}**: knows {m['knows']}; needs {m['needs']}; "
                                           f"will ask: {m['challenge']}" for m in smap) +
       f"\n\nOrder: {', '.join(order)}. {why}\n")

# %% [markdown]
# ## 5 · Ask the tutor (3')
#
# The tutor reads your map and says what it misses. With no key set you get a rule-based stand-in. Decide
# yourself what to change.

# %%
draft = "\n".join(f"{m['name']}: needs {m['needs']}; will ask {m['challenge']}" for m in smap)
print(U.tutor(draft, "Which stakeholder concern is missing or answered without a number?"))

# %% [markdown]
# ## ✱ Stretch · The clinic clerks
#
# The clerks send the reminders and take the cancellations. Add them to the map.

# %%
def clerks() -> dict:
    # BEGIN SOLUTION
    return {"name": "Clinic clerks", "knows": "the daily schedule and the phone calls",
            "needs": "a fair share of the new work", "challenge": "Who refills a slot cancelled the evening before?"}
    # END SOLUTION


try:
    print(clerks())
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why write each challenge in the stakeholder's own words?
#    <details><summary>Answer</summary>Because that is how it will be asked in the room; your prepared answer must fit
#    that question, not the one you would prefer.</details>
# 2. The finance director and the operations director both care about cost. What separates their needs?
#    <details><summary>Answer</summary>The finance director needs the cost per extra visit and its range; the operations director needs the work the
#    rollout puts on his clerks.</details>
# 3. Which challenge cannot be answered from the pilot alone?
#    <details><summary>Answer</summary>The patient experience lead's: the pilot excluded patients without a mobile, so it says nothing about
#    how a fallback would work for them.</details>
#
# **Carry forward.** `out/stakeholders.md`; the numbers of task 3 return in the memo (Lab 3.1 uses the ledger).
