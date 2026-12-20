# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 3.4 · Five unseen challenges
#
# Day 3 · Session 4 (Handling hard questions) · 25 min.
#
# You practise one way of answering a challenge: a direct answer, the evidence, and its limit. Eight practice
# questions first, sorted by what each one tests. Then the question the evidence cannot answer. Then the trainer,
# playing the executive committee, asks five challenges you have not seen, one of which the evidence cannot answer.
# You close by framing the capstone case in three lines.
#
# **AI policy: AI-tutor for the practice answers; the five unseen challenges are answered unaided**, as on the
# capstone day.
#
# **Reference state.** `data/reference_memo.md`, `data/challenges_practice.json`, `data/ledger.csv` and the
# capstone request in `capstone/data/request.md`. Nothing from earlier labs.
#
# **Tasks**
# - [ ] 1 · Sort the practice questions by type (3')
# - [ ] 2 · Answer, evidence and limit for three practice questions (8')
# - [ ] 3 · The question the evidence cannot answer (4')
# - [ ] 4 · Five unseen challenges from the trainer (8')
# - [ ] 5 · Frame the capstone case in three lines (2')
# - [ ] ✱ Stretch · Bridge back to the headline after each answer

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

practice = U.js("challenges_practice")
for c in practice:
    print(f"{c['id']} ({c['who']}): {c['q']}")

# %% [markdown]
# ## 1 · Sort the practice questions by type (3')
#
# Knowing what a question tests tells you which evidence to reach for. ✏️ **Exercise** · Give each question one
# type from `TYPES`.

# %%
TYPES = ["evidence", "cost", "scope", "method", "unanswerable", "durability", "alternative", "data"]


def classify() -> dict:
    # BEGIN SOLUTION
    return {"C1": "evidence", "C2": "cost", "C3": "scope", "C4": "method", "C5": "unanswerable",
            "C6": "durability", "C7": "alternative", "C8": "data"}
    # END SOLUTION


# %%
try:
    types = classify()
except NotImplementedError:
    types = U.reference("challenge_types")
key = U.reference("challenge_types")
agree = sum(types.get(k) == v for k, v in key.items())
print(f"{agree} of {len(key)} agree with the key:", {k: (types.get(k), v) for k, v in key.items() if types.get(k) != v})
U.check(all(t in TYPES for t in types.values()), "every type is one of the eight")
U.check(agree >= 6, "at least six of eight agree with the key")

# %% [markdown]
# ## 2 · Answer, evidence, limit (8')
#
# ✏️ **Exercise** · Choose three practice questions (not C5) and return, for each: a direct answer in one
# sentence, the evidence with its number (from the ledger), and the limit of that evidence. The reference answers
# fill the questions you leave out; read them after yours. Out loud, each answer takes 30 seconds.

# %%
def answers() -> dict:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return {
        "C1": {"answer": "It is very unlikely to be luck.",
               "evidence": f"Patients were randomised; the range of the effect runs from {R['effect_lo']} to {R['effect_hi']} points, all above zero.",
               "limit": "Randomisation rules out chance as the whole story, not a smaller effect after rollout."},
        "C2": {"answer": "At half the gain it would be well over the limit.",
               "evidence": f"Counting slots that served a patient, the gain was {R['slot_pp']} points; the cost per extra visit passes SAR 60 below {R['breakeven_pp']} points, and half the gain is well under that.",
               "limit": "That is why phase one is checked every month before phase two."},
        "C3": {"answer": "They get a phone call instead of the text.",
               "evidence": f"{R['nomobile_share']}% of appointments had no mobile, and they missed {R['nomobile_rate']}% of them; the calls cost about SAR {R['call_fallback_cost']:,} a year.",
               "limit": "The pilot could not test whether calls work; phase one will."},
        "C4": {"answer": "No, keep it in.",
               "evidence": f"Dermatology had only {R['derm_n']} appointments in the pilot, too few to tell no effect from noise.",
               "limit": "If its monthly figures stay flat after rollout, we will look again."},
        "C6": {"answer": "We do not know yet, and we will find out quickly.",
               "evidence": f"The effect was {R['early_pp']} points in the first four weeks and {R['late_pp']} in the last four.",
               "limit": f"The last block alone is too small to be sure; the monthly check against {R['breakeven_pp']} points will tell us."},
        "C7": {"answer": "Because it would cost more per extra visit, not less.",
               "evidence": f"Appointments booked over 30 days ahead are missed most ({R['lead_over30']}%), but the platform fee is fixed: about SAR {R['far_cost_per_visit']} per extra visit.",
               "limit": "We did not test targeted reminders in the pilot."},
        "C8": {"answer": "Only once the data protection officer has cleared it.",
               "evidence": "The Personal Data Protection Law ties the use of personal data to the purpose it was collected for, with listed exceptions.",
               "limit": "Which exception applies is the data protection officer's decision, before phase one."},
    }
    # END SOLUTION


# %%
try:
    mine = answers()
except NotImplementedError:
    mine = {}
A = {**U.reference("practice_answers"), **mine}
print(f"your answers: {sorted(mine) or 'none yet'}; the reference fills the rest")
ids = [c["id"] for c in practice if c["id"] != "C5"]
U.check(all(k in A and all(A[k].get(p) for p in ("answer", "evidence", "limit")) for k in ids),
        "every practice question has an answer, its evidence and its limit")
numeric = [k for k in ids if any(n["unit"] or n["value"] > 6 for n in U.numbers_in(A[k]["evidence"]))]
untraced = {k: U.untraced(A[k]["evidence"]) for k in ids if U.untraced(A[k]["evidence"])}
print(f"{len(numeric)} of {len(ids)} answers carry a number in their evidence; untraced: {untraced or 'none'}")
U.check(not untraced, "every number in the evidence is in the ledger")
print(U.tutor(A["C2"]["answer"] + " " + A["C2"]["evidence"] + " " + A["C2"]["limit"],
              "Is this a direct answer a finance director would accept?"))

# %% [markdown]
# ## 3 · The question the evidence cannot answer (4')
#
# C5: "Will this reduce emergency admissions?" The pilot measured missed outpatient appointments, nothing else.
# ✏️ **Exercise** · Say that you do not know, why the evidence cannot say, and how you would find out. No guess
# dressed as an answer.

# %%
def cannot_answer() -> str:
    # BEGIN SOLUTION
    return ("We do not know. The pilot measured missed outpatient appointments, not admissions, so nothing in it can "
            "answer that. We could find out by linking phase one's reminded patients to their emergency visits over "
            "the following year, with the data protection officer's approval.")
    # END SOLUTION


# %%
try:
    c5 = cannot_answer()
except NotImplementedError:
    c5 = U.reference("cannot_answer")
print(c5)
U.check(any(w in c5.lower() for w in ("do not know", "cannot", "don't know")), "says it is not known")
U.check(any(w in c5.lower() for w in ("find out", "measure", "link", "test")), "says how you would find out")
U.check(not U.untraced(c5), "invents no number")

# %% [markdown]
# ## 4 · Five unseen challenges (8')
#
# The trainer, playing the committee, asks five challenges you have not seen. One of them cannot be answered from
# the evidence. Answer each out loud in at most 45 seconds; your partner types the gist of your answer and whether it
# had an answer, evidence and a limit. Unaided: no assistant, no notes beyond the reference memo.

# %%
def unseen_log() -> list:
    """One row per challenge, typed by your partner: the gist of your answer, and whether it gave evidence and a
    limit. Example row: {"challenge": "U1", "answer": "the gist", "evidence": True, "limit": True}"""
    # BEGIN SOLUTION
    return [
        {"challenge": "U1", "answer": "Yes at the pilot's effect, with less margin; not at the low end of the range", "evidence": True, "limit": True},
        {"challenge": "U2", "answer": "It matters: most of the gain is refilled slots, so we monitor the refill rate (62% in the pilot)", "evidence": True, "limit": True},
        {"challenge": "U3", "answer": "We do not know; the pilot did not record language", "evidence": False, "limit": True},
        {"challenge": "U4", "answer": "Waiting costs about 5,901 missed appointments a year", "evidence": True, "limit": True},
        {"challenge": "U5", "answer": "A bet with a positive expected value: about SAR 239,000 a year, with about a 1 in 5 chance of falling short; phase one limits the loss", "evidence": True, "limit": True},
    ]
    # END SOLUTION


# %%
try:
    u = pd.DataFrame(unseen_log())
    print(u.to_string(index=False))
    U.check(len(u) == 5 and u.answer.str.len().gt(0).all(), "five challenges answered")
    U.check(u.limit.all(), "every answer stated its limit")
except NotImplementedError:
    print("not recorded yet: your partner fills the five rows while the trainer asks")

# %% [markdown]
# ## 5 · Frame the capstone case in three lines (2')
#
# The capstone is a second case. ✏️ **Exercise** · Read the request and write three lines: who decides, the
# decision as a question, and the options including doing nothing.

# %%
print(Path("capstone/data/request.md").read_text(encoding="utf-8"))


def capstone_frame() -> dict:
    # BEGIN SOLUTION
    return {"decision_maker": "The Director General, with the steering committee",
            "decision": "Should the directorate use the routing tool on every bus route next term?",
            "options": ["Every route next term", "Urban routes only, rural routes kept as they are",
                        "Another term on the same 36 routes", "Do nothing: drop the tool"]}
    # END SOLUTION


# %%
try:
    cf = capstone_frame()
    U.check(cf["decision"].strip().endswith("?") and len(cf["options"]) >= 3, "a decision and three or more options")
    U.check(any("nothing" in o.lower() or "drop" in o.lower() for o in cf["options"]), "'do nothing' is an option")
except NotImplementedError:
    print("not framed yet: it is your first task on the capstone")

# %% [markdown]
# ## ✱ Stretch · Bridge back to the headline
#
# After each answer, one sentence that brings the room back to the recommendation ("Which is why we recommend ...").
# Try it on two of the unseen challenges.

# %% [markdown]
# ## Checkpoint
#
# 1. Why give the limit of your evidence when nobody asked for it?
#    <details><summary>Answer</summary>The next question would be about the limit. Giving it first shows you know
#    the evidence, and ends the line of questioning.</details>
# 2. What is wrong with answering C5 with "probably, since fewer missed appointments means better care"?
#    <details><summary>Answer</summary>It is a guess presented as an answer. The pilot did not measure
#    admissions.</details>
# 3. A challenge is hostile. What do you answer first?
#    <details><summary>Answer</summary>The question, directly, in one sentence. Then the evidence, then the limit;
#    the tone is not the question.</details>
#
# **Carry forward.** Your three capstone lines. The capstone data and brief are in `capstone/`.
