# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 2.3 · An interval in natural frequencies
#
# Day 2 · Session 3 (Uncertainty people can use) · 25 min.
#
# The pilot's result is an effect with an interval. The chief executive does not read intervals. You recompute the effect, see
# where its interval comes from with a bootstrap, rewrite it as natural frequencies ("in every 100 appointments"),
# write a paragraph without jargon, and test it: a non-specialist reads it once and restates it, against a timer.
#
# **AI policy: AI-tutor.** Write the paragraph yourself; the tutor can comment on it after the timed test.
#
# **Reference state.** `data/pilot.csv`. Nothing from Labs 2.1 or 2.2.
#
# **Tasks**
# - [ ] 1 · Recompute the effect and its interval (5')
# - [ ] 2 · Bootstrap the interval and compare (4')
# - [ ] 3 · Rewrite it as natural frequencies per 100 and per 1,000 (6')
# - [ ] 4 · Write the paragraph without jargon (5')
# - [ ] 5 · Timed test on a non-specialist (5')
# - [ ] ✱ Stretch · The same paragraph in Arabic, with the same numbers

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

import math
import re
import pandas as pd
import nakhla as U

pilot = U.csv("pilot")
R = U.reference("numbers")

# %% [markdown]
# ## 1 · The effect and its interval (5')
#
# ✏️ **Exercise** · Compute the miss rate in each arm, the difference (control minus reminder, in percentage
# points) and its 95% interval with the normal approximation: the standard error of a difference of two
# proportions is `sqrt(p1(1-p1)/n1 + p2(1-p2)/n2)`. Return points, not fractions.

# %%
def effect(df: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    c = df[df.arm == "control"].status.eq("no_show")
    t = df[df.arm == "reminder"].status.eq("no_show")
    pc, pt = c.mean(), t.mean()
    se = math.sqrt(pc * (1 - pc) / len(c) + pt * (1 - pt) / len(t))
    d = pc - pt
    return {"control": 100 * pc, "reminder": 100 * pt, "diff": 100 * d,
            "lo": 100 * (d - 1.96 * se), "hi": 100 * (d + 1.96 * se)}
    # END SOLUTION


# %%
try:
    e = effect(pilot)
except NotImplementedError:
    e = {"control": R["control_rate"], "reminder": R["reminder_rate"], "diff": R["effect_pp"],
         "lo": R["effect_lo"], "hi": R["effect_hi"]}
print({k: round(v, 1) for k, v in e.items()})
U.check(round(e["diff"], 1) == R["effect_pp"], "the effect matches F01")
U.check((round(e["lo"], 1), round(e["hi"], 1)) == (R["effect_lo"], R["effect_hi"]), "the interval matches F01")

# %% [markdown]
# ## 2 · Where the interval comes from: a bootstrap (4')
#
# Resample each arm with replacement, recompute the difference, many times; the middle 95% of those differences is
# a second estimate of the interval (DS-201 taught this). Run it and compare.

# %%
reps = U.pick(4000, 400)
b_lo, b_hi = U.bootstrap_effect(pilot, reps)
print(f"normal approximation: {e['lo']:.1f} to {e['hi']:.1f} points")
print(f"bootstrap, {reps} resamples: {b_lo:.1f} to {b_hi:.1f} points")
U.check(abs(b_lo - e["lo"]) < 0.4 and abs(b_hi - e["hi"]) < 0.4, "the two intervals agree to within 0.4 points")

# %% [markdown]
# 🔍 The two methods agree. The reader does not care which you used; they care what the range means for them.

# %% [markdown]
# ## 3 · Natural frequencies (6')
#
# "4.6 percentage points (95% CI 2.5 to 6.6)" asks the reader to do arithmetic. "About 19 in every 100
# appointments were missed without a reminder, 14 with one" does not. ✏️ **Exercise** · Return whole numbers: per
# 100 and per 1,000 appointments, missed without and with a reminder, how many fewer, and the low and high end of
# "how many fewer".

# %%
def natural_frequencies(e: dict) -> dict:
    # BEGIN SOLUTION
    out = {}
    for per in (100, 1000):
        out[per] = {"without": round(e["control"] * per / 100), "with": round(e["reminder"] * per / 100),
                    "fewer": round(e["diff"] * per / 100),
                    "fewer_lo": round(e["lo"] * per / 100), "fewer_hi": round(e["hi"] * per / 100)}
    return out
    # END SOLUTION


# %%
try:
    nf = natural_frequencies(e)
except NotImplementedError:
    nf = {int(k): v for k, v in U.reference("natural_frequencies").items()}
for per, v in nf.items():
    print(f"per {per:,}: {v['without']} missed without a reminder, {v['with']} with one: "
          f"{v['fewer']} fewer (between {v['fewer_lo']} and {v['fewer_hi']})")
U.check(nf[100]["fewer"] == 5 and nf[1000]["fewer"] == 46, "about 5 in 100, 46 in 1,000")
U.check(nf[1000]["fewer_lo"] < nf[1000]["fewer"] < nf[1000]["fewer_hi"], "the range brackets the estimate")

# %% [markdown]
# 🔍 Words such as "likely" are read very differently. In a survey of 46 people, "likely" was given numbers from 40%
# to 90%; the middle 80% of answers ran from 60% to about 85% (Session 3 slides; data: zonination/perceptions on
# GitHub). Prefer the frequency to the word.

# %% [markdown]
# ## 4 · The paragraph (5')
#
# ✏️ **Exercise** · At most 80 words for the chief executive. Use your frequencies, give the range, and avoid the words in
# `JARGON`. Say what the range means for the decision.

# %%
JARGON = ["confidence interval", "ci", "p-value", "statistically significant", "significance", "pp",
          "percentage points", "standard error", "bootstrap", "95%"]


def paragraph() -> str:
    # BEGIN SOLUTION
    v = nf[100]
    return (f"Without a reminder, about {v['without']} in every 100 appointments were missed; with a text reminder, "
            f"about {v['with']}. So reminders saved about {v['fewer']} appointments in every 100. The true saving could "
            f"be as low as {v['fewer_lo']} or as high as {v['fewer_hi']} in every 100. Even at the low end, the cost per "
            "extra visit stays under the finance ceiling.")
    # END SOLUTION


# %%
try:
    para = paragraph()
except NotImplementedError:
    para = U.reference("uncertainty_paragraph")
print(para, f"\n({U.words(para)} words)")
found = [j for j in JARGON if re.search(r"(?<![\w-])" + re.escape(j) + r"(?![\w-])", para.lower())]
U.check(U.words(para) <= 80, "80 words or fewer")
U.check(not found, "no jargon" + (f" (found: {', '.join(found)})" if found else ""))
U.check("in every 100" in para or "out of 100" in para or "in 100" in para, "uses a natural frequency")
U.check(sum(n["value"] in (nf[100]["fewer_lo"], nf[100]["fewer_hi"]) for n in U.numbers_in(para)) >= 2,
        "gives the low and the high end")

# %% [markdown]
# ## 5 · Timed test on a non-specialist (5')
#
# Find someone outside data work (a colleague from another team, or a participant playing one). They read the
# paragraph once, for 30 seconds, then say what it means without looking. Type what they said and how many seconds
# they took. The restatement passes when it keeps the saving and a range.

# %%
restated = "Reminders mean about five fewer missed appointments out of every hundred, maybe two or three, maybe seven."  # ✏️
seconds = 21  # ✏️
NUMBER_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7}
said = [n["value"] for n in U.numbers_in(restated)] + [v for w, v in NUMBER_WORDS.items() if w in restated.lower()]
kept_saving = nf[100]["fewer"] in said
kept_range = sum(x in said for x in (nf[100]["fewer_lo"], nf[100]["fewer_hi"], nf[100]["fewer_lo"] - 1)) >= 1
print({"kept the saving": kept_saving, "kept a range": kept_range, "seconds": seconds})
U.check(kept_saving and kept_range and seconds <= 60, "restated correctly within a minute")
print(U.tutor(para, "Would a chief executive restate this correctly after one reading?"))
U.save("uncertainty.md", f"# Uncertainty paragraph\n\n{para}\n\nRestated in {seconds} s: {restated}\n")

# %% [markdown]
# ## ✱ Stretch · The same paragraph in Arabic
#
# Write it for an Arabic-speaking reader with the same numbers, in Western digits. Test it on an Arabic-speaking
# colleague the same way.

# %%
def paragraph_ar() -> str:
    # BEGIN SOLUTION
    v = nf[100]
    return (f"من دون تذكير، فات نحو {v['without']} موعدًا من كل 100 موعد؛ ومع رسالة تذكير نحو {v['with']}. "
            f"أي أن التذكير أنقذ نحو {v['fewer']} مواعيد من كل 100، وقد يكون العدد الحقيقي بين {v['fewer_lo']} و{v['fewer_hi']}.")
    # END SOLUTION


try:
    ar = paragraph_ar()
    print(ar)
    U.check(U.has_arabic(ar) and not re.search(r"[٠-٩]", ar), "Arabic text, Western digits")
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why "5 in every 100" rather than "a 25% reduction"?
#    <details><summary>Answer</summary>A count of people out of a stated group is how readers think; a relative
#    percentage hides the starting point and sounds larger.</details>
# 2. Your reader restated "about five in 100" but no range. Is the paragraph done?
#    <details><summary>Answer</summary>Not yet: the range is what tells the decision maker how sure to be. Put it
#    in the same sentence, as numbers they can repeat.</details>
# 3. Why not write "the effect is likely to be real"?
#    <details><summary>Answer</summary>"Likely" means 60% to one reader and 85% to another. Give the range.</details>
#
# **Carry forward.** `out/uncertainty.md` is the core of the memo's uncertainty section on Day 3 (Lab 3.1 starts
# from the template, not from this file).
