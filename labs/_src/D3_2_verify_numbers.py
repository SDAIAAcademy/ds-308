# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 3.2 · Verify an assistant's summary
#
# Day 3 · Session 2 (Checking AI-drafted material) · 25 min.
#
# Raqim, the cluster's drafting assistant, wrote a one-page summary of the pilot. It reads well. You check every
# number in it against the ledger, find the claims that carry no number but say too much, and keep a verification
# log a reviewer can audit: each claim, what the ledger says, and the kind of error.
#
# **AI policy: AI-tutor.** The assistant drafted; you verify. The stretch asks a free hosted model for its own
# summary and checks it the same way.
#
# **Reference state.** `data/raqim_summary.md` and `data/ledger.csv`. Nothing from Lab 3.1.
#
# **Tasks**
# - [ ] 1 · Read the summary as the decision maker would (3')
# - [ ] 2 · Extract every number with its unit (6')
# - [ ] 3 · Match each number against the ledger (6')
# - [ ] 4 · Find the claims that carry no number (4')
# - [ ] 5 · Log the errors and their kinds (6')
# - [ ] ✱ Stretch · Ask a free hosted model for its own summary and check it the same way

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

summary = U.text("raqim_summary.md")
led = U.ledger()

# %% [markdown]
# ## 1 · Read it as the chief executive would (3')
#
# Read it once, quickly. Write down what you would decide from it. Then read it again as the analyst who has to sign
# it.

# %%
print(summary)

# %% [markdown]
# ## 2 · Extract every number with its unit (6')
#
# ✏️ **Exercise** · Return one row per number: the text as written (`raw`), the value and the unit. `U.numbers_in`
# does most of it; you decide what to drop (the year) and you check that it caught everything, by reading.

# %%
def extract(text: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = [n for n in U.numbers_in(text) if not (n["unit"] == "" and 2000 <= n["value"] <= 2099)]
    return pd.DataFrame(rows)
    # END SOLUTION


# %%
try:
    nums = extract(summary)
except NotImplementedError:
    nums = pd.DataFrame([n for n in U.numbers_in(summary) if not (n["unit"] == "" and 2000 <= n["value"] <= 2099)])
print(nums.to_string(index=False))
U.check(len(nums) >= 14, f"{len(nums)} numbers extracted")

# %% [markdown]
# ## 3 · Match each number against the ledger (6')
#
# ✏️ **Exercise** · Add a column `ledger` with the names of the ledger entries the number matches (`U.in_ledger`),
# and a column `ok`. Then read every row that is not ok and find the ledger entry it should have been.

# %%
def match(nums: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    out = nums.copy()
    out["ledger"] = [", ".join(U.in_ledger(v, u)) for v, u in zip(out.value, out.unit)]
    out["ok"] = out.ledger != ""
    return out
    # END SOLUTION


# %%
try:
    m = match(nums)
except NotImplementedError:
    m = nums.assign(ledger=[", ".join(U.in_ledger(v, u)) for v, u in zip(nums.value, nums.unit)])
    m["ok"] = m.ledger != ""
print(m.to_string(index=False))
print(f"\n{(~m.ok).sum()} of {len(m)} numbers are not in the ledger")

# %% [markdown]
# 🔍 "95%" is not in the ledger, and it is not an error: it is the level of the interval. A matching tool cannot
# tell; you can. That is why a person signs the log.

# %% [markdown]
# ## 4 · Claims that carry no number (4')
#
# Assistants also overstate in words. ✏️ **Exercise** · Return the sentences that make a claim the analysis does
# not support, even though they contain no number.

# %%
def wordy_claims(text: str) -> list[str]:
    # BEGIN SOLUTION
    return [s for s in U.sentences(text.replace("\n", " ")) if "Every clinic benefited" in s]
    # END SOLUTION


# %%
try:
    wc = wordy_claims(summary)
except NotImplementedError:
    wc = ["Every clinic benefited."]
print(wc)
U.check(any("every clinic" in w.lower() for w in wc), "the overstatement about the clinics is found")

# %% [markdown]
# ## 5 · The verification log (6')
#
# ✏️ **Exercise** · One row per claim that is wrong: the claim as written, the kind of error (`altered`,
# `invented`, `wrong unit`, `overstated`) and the truth from the ledger or the findings. The log is what you
# submit with any memo an assistant helped to draft (the capstone asks for it).

# %%
def verification_log() -> pd.DataFrame:
    # BEGIN SOLUTION
    L = led.set_index("name").value
    rows = [
        ("5,200 appointments", "altered", f"{L['pilot_appointments']:,.0f} appointments (F01)"),
        ("a reduction of 46%", "wrong unit",
         f"{L['effect_pp']} percentage points; the relative reduction is {L['relative_reduction']:.0f}% (F01)"),
        ("interval 4.0 to 5.2 points", "altered", f"{L['effect_lo']} to {L['effect_hi']} points: the draft narrowed it"),
        ("Every clinic benefited", "overstated", f"Dermatology {L['derm_effect_pp']} points, interval crossing zero (F03)"),
        ("SAR 22 per extra attended visit", "altered", f"SAR {L['cost_per_visit']:.0f} (F02)"),
        ("SAR 3.2 million a year", "invented", "no saving was computed in the analysis"),
        ("21% of appointments", "altered", f"{L['nomobile_share']}% (F05)"),
    ]
    return pd.DataFrame(rows, columns=["claim", "kind", "truth"])
    # END SOLUTION


# %%
try:
    log = verification_log()
except NotImplementedError:
    log = pd.DataFrame(U.reference("verification_log")).assign(truth="see the ledger")
print(log.to_string(index=False))
planted = U.reference("raqim_errors")
found = [p for p in planted if any((p["claim"].lower() in c.lower() or c.lower() in p["claim"].lower())
                                   and p["kind"] == k for c, k in zip(log.claim, log.kind))]
U.check(len(found) == len(planted), f"{len(found)} of {len(planted)} errors logged with the right kind")
U.check(set(log.kind) <= {"altered", "invented", "wrong unit", "overstated"}, "every kind is one of the four")
U.save("verification_log.csv", log.to_csv(index=False))

# %% [markdown]
# ## ✱ Stretch · Ask a free hosted model, and check it the same way
#
# With `OPENROUTER_API_KEY` set, this asks a free hosted model to summarise the findings. Without a key, or if the
# free model is busy, it returns Raqim's draft. Run your three functions on whatever comes back.

# %%
prompt = ("Summarise these findings for a hospital chief executive in 120 words, with the key numbers:\n\n" +
          "\n".join(f"{k}: {v}" for k, v in U.findings().items()))
other = U.draft_with_model(prompt)
print(other[:800])
try:
    check2 = match(extract(other))
    print(check2[~check2.ok].to_string(index=False) if (~check2.ok).any() else "every number is in the ledger")
except NotImplementedError:
    print("functions not written yet")

# %% [markdown]
# ## Checkpoint
#
# 1. The summary said "a reduction of 46%". What happened, and why is it easy to miss?
#    <details><summary>Answer</summary>4.6 percentage points became 46%: a unit error that also moved the decimal.
#    It reads as a plausible relative reduction; only someone who knows the relative figure (25%) catches it.</details>
# 2. "SAR 3.2 million a year" is not in the ledger. Is it altered or invented?
#    <details><summary>Answer</summary>Invented: the analysis never computed a saving. There is no true value to
#    correct it to; the sentence goes.</details>
# 3. Why does the log list the kind of error?
#    <details><summary>Answer</summary>Kinds show patterns (an assistant that narrows intervals will do it again)
#    and tell the reviewer what to look for next time.</details>
#
# **Carry forward.** `out/verification_log.csv`, the model for the capstone's verification log.
