# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 1.4 · Headline and three points
#
# Day 1 · Session 4 (Answer first) · 25 min.
#
# You turn the sorted findings into an answer-first storyline: the situation, complication and question in one line
# each, then the answer as a headline, then three supporting points, each grouping the findings that carry it. A
# peer reads it once and repeats it back: if they cannot, the storyline is not done.
#
# **AI policy: AI-tutor.** Write the headline yourself; ask the tutor for feedback in task 5.
#
# **Reference state.** `data/findings.json` and the sorted key `data/reference/sort_key.json`. Nothing from Lab 1.3.
#
# **Tasks**
# - [ ] 1 · Situation, complication, question, answer (5')
# - [ ] 2 · Write the headline (5')
# - [ ] 3 · Group three supporting points with their findings (7')
# - [ ] 4 · Peer test: can they repeat it after one reading? (5')
# - [ ] 5 · Tutor feedback and one revision (3')
# - [ ] ✱ Stretch · The same storyline for the finance director in 50 words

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

# %%
F = U.findings()
key = U.reference("sort_key")
usable = {k: v for k, v in F.items() if key[k]["bucket"] != "discard"}
for k, v in usable.items():
    print(k, f"[{key[k]['bucket']}]", v, "\n")

# %% [markdown]
# ## 1 · SCQA (5')
#
# ✏️ **Exercise** · One sentence each. The situation is what the reader already accepts; the complication is what
# changed; the question is the one the reader now asks; the answer is your recommendation.

# %%
def scqa() -> dict:
    # BEGIN SOLUTION
    return {
        "situation": "One outpatient appointment in five is missed across the cluster's clinics.",
        "complication": "A 12-week randomised pilot of text reminders has ended, and the platform must be bought or dropped.",
        "question": "Should the cluster send text reminders for every outpatient appointment?",
        "answer": "Yes: roll them out in two phases, with a phone call for patients without a mobile.",
    }
    # END SOLUTION


# %%
try:
    s = scqa()
except NotImplementedError:
    s = U.reference("scqa")
U.check(all(s.get(k) for k in ("situation", "complication", "question", "answer")), "four parts written")
U.check(s["question"].strip().endswith("?"), "the question is a question")

# %% [markdown]
# ## 2 · The headline (5')
#
# ✏️ **Exercise** · One sentence, at most 30 words, that a reader could act on if they read nothing else: what to
# do, and the one number that justifies it.

# %%
def headline() -> str:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return (f"Send a text reminder before every outpatient appointment: in the pilot it cut missed appointments "
            f"by {R['effect_pp']} points, at about SAR {R['cost_per_visit']} per extra visit.")
    # END SOLUTION


# %%
try:
    h = headline()
except NotImplementedError:
    h = U.reference("storyline")["headline"]
print(h, f"({U.words(h)} words)")
U.check(U.words(h) <= 30, "30 words or fewer")
U.check(any(n["unit"] for n in U.numbers_in(h)), "carries a number with its unit")
U.check(not U.untraced(h), "every number in it is in the ledger")

# %% [markdown]
# ## 3 · Three supporting points (7')
#
# ✏️ **Exercise** · Three points that together answer "why should I believe the headline?". Group the findings
# under them: each usable finding goes under at most one point, and every claim is used. Order the points the way
# the decision maker will ask.

# %%
def points() -> list[dict]:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return [
        {"text": f"Missed appointments are a large, steady loss: {R['missed_slots_2025']:,} slots in 2025 in six clinics.",
         "findings": ["F11", "F04"]},
        {"text": f"Reminders work and pay for themselves: {R['effect_pp']} points fewer misses, SAR {R['cost_per_visit']} "
                 "per extra visit against a SAR 60 ceiling.",
         "findings": ["F01", "F02", "F13"]},
        {"text": "Two risks need a plan: patients without a mobile get a phone call, and the effect is checked monthly.",
         "findings": ["F05", "F10"]},
    ]
    # END SOLUTION


# %%
try:
    pts = points()
except NotImplementedError:
    pts = U.reference("storyline")["points"]
used = [f for p in pts for f in p["findings"]]
claims = {k for k, v in key.items() if v["bucket"] == "claim"}
U.check(len(pts) == 3, "three points")
U.check(len(used) == len(set(used)), "no finding under two points")
U.check(claims <= set(used), "every claim supports a point")
U.check(not any(key[f]["bucket"] == "discard" for f in used), "no discarded finding comes back")
for i, p in enumerate(pts, 1):
    print(f"{i}. {p['text']}  ({', '.join(p['findings'])})")

# %% [markdown]
# ## 4 · Peer test (5')
#
# Show your headline and three points to a peer for 30 seconds, then hide them. Type what they say back. The check
# looks for the action and the number in their words.

# %%
peer_said = "Remind everyone by text; it cut misses by about 4.6 points and costs around 31 riyals per extra visit."  # ✏️
kept_action = any(w in peer_said.lower() for w in ("remind", "text", "sms"))
kept_number = any(not U.untraced(n["raw"]) for n in U.numbers_in(peer_said))
print("action kept:", kept_action, "| a number kept:", kept_number)
U.check(kept_action, "the peer repeated the action")

# %% [markdown]
# ## 5 · Tutor feedback and one revision (3')

# %%
storyline = h + "\n" + "\n".join(f"- {p['text']}" for p in pts)
print(U.tutor(storyline, "Is the answer first? Does each point support the headline?"))
U.save("storyline.md", "# Storyline\n\n" + "\n".join(f"**{k.title()}.** {v}" for k, v in s.items()) +
       "\n\n## Headline\n" + storyline + "\n\nDiscarded: " +
       ", ".join(k for k, v in key.items() if v["bucket"] == "discard") + "\n")

# %% [markdown]
# ## ✱ Stretch · For the finance director, in 50 words

# %%
def for_finance_director() -> str:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return (f"Fund the reminder platform. At the pilot's effect it costs SAR {R['cost_per_visit']} per extra attended "
            f"visit, under your SAR 60 ceiling; at the low end of the range, SAR {R['cost_per_visit_hi']}. We will check "
            "the effect monthly and review if it falls below the break-even.")
    # END SOLUTION


try:
    m = for_finance_director()
    print(m, U.words(m), "words")
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does the answer come before the reasons in a briefing, when it comes last in an analysis?
#    <details><summary>Answer</summary>The reader's time is the constraint: they decide from the answer and read the
#    reasons only as far as they need to trust it.</details>
# 2. A point that groups F01, F02 and F13: what single sentence would you give it?
#    <details><summary>Answer</summary>Reminders work and pay for themselves.</details>
# 3. Your peer repeated the action but no number. What do you change?
#    <details><summary>Answer</summary>Keep one number in the headline, rounded and with its unit; cut the others to
#    the points.</details>
#
# **Carry forward.** `out/storyline.md`. Day 3's memo lab starts from the reference storyline.
