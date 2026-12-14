# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 3.1 · Recommendation and evidence
#
# Day 3 · Session 1 (The two-page memo) · 25 min.
#
# You draft the two sections of the decision memo that carry the decision: the recommendation, which leads, and
# the evidence, three points each with its number and its source. Every number you write is traced to the number
# ledger, the list of figures the analysis approved for use. The template has six sections and a two-page limit.
#
# **AI policy: AI-tutor.** You write both sections; the tutor comments on them in task 4.
#
# **Reference state.** `data/memo_template.md`, `data/ledger.csv`, the reference storyline in
# `data/reference/storyline.json`. Nothing from Day 1 or Day 2.
#
# **Tasks**
# - [ ] 1 · Read the template and the reference storyline (3')
# - [ ] 2 · Write the recommendation paragraph (7')
# - [ ] 3 · Write the evidence section: three points (8')
# - [ ] 4 · Trace every number to the ledger (5')
# - [ ] 5 · Check the length and save (2')
# - [ ] ✱ Stretch · Draft the alternatives section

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

import re
import pandas as pd
import nakhla as U

# %% [markdown]
# ## 1 · The template, the storyline and the ledger (3')

# %%
print(U.text("memo_template.md"))
story = U.reference("storyline")
print("Headline:", story["headline"])
for p in story["points"]:
    print("-", p["text"], p["findings"])
led = U.ledger()
print(led.to_string(index=False))

# %% [markdown]
# ## 2 · The recommendation paragraph (7')
#
# ✏️ **Exercise** · One paragraph of at most 90 words. The first sentence says what to do. Then the one number
# that justifies it, the cost against finance's test, the protection for the people it could leave behind, and how
# you will know if it stops working.

# %%
def recommendation() -> str:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return ("Buy the text-reminder platform and send a reminder before every outpatient appointment, in two phases, "
            "with a phone call for patients who have no registered mobile. In the pilot, reminders cut missed "
            f"appointments by {R['effect_pp']} points, at about SAR {R['cost_per_visit']} per extra attended visit, under "
            f"finance's ceiling of SAR 60. We will check the effect every month and return to the committee if it falls "
            f"below {R['breakeven_pp']} points.")
    # END SOLUTION


# %%
try:
    rec = recommendation()
except NotImplementedError:
    rec = U.reference("memo_sections")["recommendation"]
first = U.sentences(rec)[0]
print(rec, f"\n({U.words(rec)} words)")
U.check(U.words(rec) <= 90, "90 words or fewer")
U.check(re.match(r"^(Buy|Send|Roll|Approve|Fund|Remind|Adopt|Extend|Do not|Stop)", first) is not None,
        "the first sentence starts with the action")
U.check("SAR" in rec, "states the cost")
U.check(any(w in rec.lower() for w in ("phone call", "call ", "without a mobile", "no registered mobile")),
        "names the protection for patients without a mobile")
U.check(any(w in rec.lower() for w in ("monitor", "check", "review")), "says how you will know if it stops working")

# %% [markdown]
# ## 3 · The evidence section (8')
#
# ✏️ **Exercise** · Three points, in the order of the storyline. Each is one claim with its number and, in
# brackets, the finding it comes from (F01 ...). No discarded finding (F06, F07, F08, F09, F14).

# %%
def evidence() -> list[str]:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return [
        f"Missed appointments are a large, steady loss. In 2025 the six clinics recorded {R['baseline_n']:,} appointments "
        f"and {R['missed_slots_2025']:,} were missed ({R['baseline_rate']}%). (F11, F04)",
        f"Reminders work. In a randomised 12-week pilot of {R['pilot_n']:,} appointments, {R['control_rate']}% were missed "
        f"without a reminder and {R['reminder_rate']}% with one. (F01)",
        f"They pay for themselves. At the pilot's effect each extra attended visit costs about SAR {R['cost_per_visit']}; "
        f"at the low end of the range, SAR {R['cost_per_visit_hi']}. Reminded patients also cancelled ahead more often "
        f"({R['cancel_reminder']}% against {R['cancel_control']}%), and {R['refill_pct']}% of those slots went to another "
        "patient. (F02, F13)",
    ]
    # END SOLUTION


# %%
try:
    ev = evidence()
except NotImplementedError:
    ev = U.reference("memo_sections")["evidence"]
DISCARDED = {"F06", "F07", "F08", "F09", "F14"}
cited = [set(re.findall(r"F\d\d", p)) for p in ev]
U.check(len(ev) == 3, "three points")
U.check(all(c for c in cited), "every point names its finding")
U.check(not set().union(*cited) & DISCARDED, "no discarded finding")
U.check(all(any(n["unit"] or n["value"] > 6 for n in U.numbers_in(re.sub(r"F\d\d", "", p))) for p in ev),
        "every point carries a number")

# %% [markdown]
# ## 4 · Trace every number to the ledger (5')
#
# The cell lists every number in your two sections and the ledger entry it matches. A number with no match is
# either a typing error, a rounding the ledger does not hold, or a number nobody approved: fix it or add it to the
# ledger with its source, with the analyst who owns the ledger.

# %%
draft = rec + "\n" + "\n".join(ev)
trace = pd.DataFrame([{"number": n["raw"], "unit": n["unit"],
                       "ledger": ", ".join(U.in_ledger(n["value"], n["unit"])) or "NOT FOUND"}
                      for n in U.numbers_in(re.sub(r"F\d\d", "", draft))
                      if n["unit"] or not 2000 <= n["value"] <= 2099])  # years are not ledger numbers
print(trace.to_string(index=False))
missing = U.untraced(re.sub(r"F\d\d", "", draft))
U.check(not missing, "every number is in the ledger" + (f" (not found: {missing})" if missing else ""))
print(U.tutor(draft, "Does the recommendation lead, and does each point carry one claim?"))

# %% [markdown]
# ## 5 · Length, and save (2')
#
# The whole memo has two pages: about 900 words. These two sections should take at most half.

# %%
memo = (U.text("memo_template.md")
        .replace("<One paragraph. The answer first: what to do, by when, at what cost.>", rec)
        .replace("<Three supporting points, each one claim with its number and source.>",
                 "\n".join(f"{i}. {p}" for i, p in enumerate(ev, 1))))
U.save("memo_draft.md", memo)
U.check(U.words(rec) + sum(U.words(p) for p in ev) <= 450, "the two sections fit in half of two pages")

# %% [markdown]
# ## ✱ Stretch · The alternatives section
#
# For each option of your decision frame other than the one you recommend, one or two sentences: what it would
# achieve and why it was not chosen. Keep "do nothing".

# %%
def alternatives() -> str:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return (f"Remind only appointments booked over 30 days ahead: they are missed most ({R['lead_over30']}%), but the "
            "platform fee is fixed, so fewer reminders raise the cost per extra visit. Extend the pilot: three more "
            f"months of missed appointments for a result we already have. Do nothing: about {R['missed_slots_2025']:,} "
            "missed appointments a year continue.")
    # END SOLUTION


try:
    alt_text = alternatives()
    print(alt_text)
    U.check(not U.untraced(alt_text), "every number in the alternatives is in the ledger")
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does the recommendation come before the evidence in the memo?
#    <details><summary>Answer</summary>The decision maker may read only the first paragraph. It must be enough to
#    decide.</details>
# 2. A number in your draft is not in the ledger. What are the two honest options?
#    <details><summary>Answer</summary>Correct it to the ledger's value, or get it approved and added with its
#    source. Never leave it untraced.</details>
# 3. Why name the finding (F01) after each point?
#    <details><summary>Answer</summary>So a reviewer can audit the claim against the analysis in seconds.</details>
#
# **Carry forward.** `out/memo_draft.md`. Lab 3.2 checks its cost line; Labs 3.3 and 3.4 start from the full
# reference memo, `data/reference_memo.md`, which carries that revision.
