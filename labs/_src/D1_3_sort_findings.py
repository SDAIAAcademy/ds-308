# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 1.3 · Sort fourteen findings
#
# Day 1 · Session 3 (From findings to claims) · 25 min.
#
# The analysts left fourteen findings. Some answer the decision, some explain it, and some must not reach the memo:
# a subgroup picked after the fact, a self-selected group, a cell small enough to identify patients, a result about
# another decision. You sort them into **claim** (carries the recommendation), **context** (helps the reader
# understand, carries nothing alone) and **discard**, with a one-line reason each, and test two traps in the data.
#
# **AI policy: AI-tutor.** Sort first on your own; the tutor may comment on your reasons afterwards.
#
# **Reference state.** `data/findings.json` (F01 to F14), `data/pilot.csv`, the decision in `data/reference/frame.json`.
#
# **Tasks**
# - [ ] 1 · Read the fourteen findings against the decision (4')
# - [ ] 2 · Sort each into claim, context or discard, with a reason (9')
# - [ ] 3 · Test two traps in the data: the best weekday and the repliers (5')
# - [ ] 4 · Compare with a peer, then with the key (5')
# - [ ] 5 · Save the sorted list (2')
# - [ ] ✱ Stretch · Rewrite one discarded finding so it could honestly serve as context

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
# ## 1 · The findings, against the decision (4')

# %%
F = U.findings()
print("Decision:", U.reference("frame")["decision"], "\n")
for k, v in F.items():
    print(k, v, "\n")

# %% [markdown]
# ## 2 · Sort with a reason (9')
#
# ✏️ **Exercise** · For each finding, a bucket (`claim`, `context`, `discard`) and a reason of one line. A claim must
# bear on an option or a criterion of the decision, and be sound enough to stand on in front of the committee.

# %%
def sort_findings() -> dict[str, tuple[str, str]]:
    # BEGIN SOLUTION
    return {
        "F01": ("claim", "randomised test of the option itself, with an interval"),
        "F02": ("claim", "answers finance's criterion"),
        "F03": ("context", "small subgroup, wide interval: say it, do not act on it"),
        "F04": ("context", "where misses come from; supports the targeting alternative"),
        "F05": ("claim", "who the rollout would leave out: changes the recommendation"),
        "F06": ("discard", "best of seven weekdays, picked after the fact"),
        "F07": ("discard", "self-selection: repliers were coming anyway"),
        "F08": ("discard", "another decision"),
        "F09": ("discard", "small cell: meaningless and could identify patients"),
        "F10": ("context", "possible fading: decides what to monitor"),
        "F11": ("claim", "sizes the problem"),
        "F12": ("context", "weak survey, 9% response"),
        "F13": ("claim", "freed slots are reused: capacity"),
        "F14": ("discard", "not tested, not an option on the table"),
    }
    # END SOLUTION


# %%
try:
    mine = sort_findings()
except NotImplementedError:
    mine = {k: (v["bucket"], v["reason"]) for k, v in U.reference("sort_key").items()}
U.check(set(mine) == set(F), "all fourteen findings sorted")
U.check(all(b in ("claim", "context", "discard") and len(r) > 5 for b, r in mine.values()), "a bucket and a reason each")
print(pd.Series({k: b for k, (b, _) in mine.items()}).value_counts().to_string())

# %% [markdown]
# ## 3 · Two traps, tested in the data (5')
#
# ✏️ **Exercise** · (a) F06: compute the effect for each of the seven reminder weekdays against the whole control
# arm. How far apart are the best and the worst day, and does the best day stand out from that spread? (b) F07: the
# miss rate of repliers is low. Compute the control arm's miss rate: what would you need to know to call replying a
# cause?

# %%
pilot = U.csv("pilot")


def weekday_effects() -> pd.Series:
    # BEGIN SOLUTION
    ctrl = U.miss_rate(pilot[pilot.arm == "control"])
    rem = pilot[pilot.arm == "reminder"]
    return rem.groupby("reminder_weekday").apply(lambda d: ctrl - U.miss_rate(d), include_groups=False).round(1).sort_values()
    # END SOLUTION


# %%
try:
    wd = weekday_effects()
except NotImplementedError:
    wd = pd.Series(U.reference("weekday_effects"))
print(wd.to_string())
print("spread between best and worst day:", round(wd.max() - wd.min(), 1), "points")
U.check(len(wd) == 7, "seven weekdays compared")
print("control arm miss rate:", round(U.miss_rate(pilot[pilot.arm == "control"]), 1), "%")

# %% [markdown]
# 🔍 With seven groups of about 350 appointments, a spread of several points between days is what chance alone
# produces. Picking the best one after the fact is how a misleading emphasis is born.

# %% [markdown]
# ## 4 · Compare (5')
#
# Swap lists with a peer and argue the disagreements. Then compare with the key below. A different bucket with a
# defensible reason is not wrong: be ready to defend it in the briefing.

# %%
key = U.reference("sort_key")
diff = [(k, mine[k][0], key[k]["bucket"], key[k]["reason"]) for k in F if mine[k][0] != key[k]["bucket"]]
print(f"{14 - len(diff)} of 14 match the key")
for row in diff:
    print("  ", *row)
traps = {"F06", "F07", "F09"}
U.check(all(mine[k][0] == "discard" for k in traps), "the three traps (fished weekday, self-selection, small cell) "
                                                      "stay out of the memo")

# %% [markdown]
# ## 5 · Save (2')

# %%
rows = [{"finding": k, "bucket": b, "reason": r} for k, (b, r) in mine.items()]
U.save("sorted_findings.csv", pd.DataFrame(rows).to_csv(index=False))
print(U.tutor("\n".join(f"{r['finding']} {r['bucket']}: {r['reason']}" for r in rows),
              "Is any discard reason weak, or any claim not sound enough?"))

# %% [markdown]
# ## ✱ Stretch · An honest rewrite
#
# Rewrite F06 so it could appear as context without misleading.

# %%
def honest_f06() -> str:
    # BEGIN SOLUTION
    return ("The effect varied by the weekday the reminder was sent, within the range chance alone would produce; "
            "no weekday stands out.")
    # END SOLUTION


try:
    print(honest_f06())
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. F09 is true. Why does it not belong in the memo?
#    <details><summary>Answer</summary>Two of seven means nothing statistically, and a cell that small can identify
#    patients: suppress it under the classification rules.</details>
# 2. What turns a finding into a claim?
#    <details><summary>Answer</summary>It bears on an option or a criterion of the decision, and it is sound enough
#    to act on.</details>
# 3. Why is F03 context and not a reason to exclude Dermatology?
#    <details><summary>Answer</summary>301 appointments and an interval from -8.1 to 8.8 points: it is compatible with
#    the same effect as elsewhere.</details>
#
# **Carry forward.** `out/sorted_findings.csv`. Lab 1.4 starts from the key, so it does not depend on this file.
