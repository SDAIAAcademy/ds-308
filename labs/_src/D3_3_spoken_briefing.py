# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 3.3 · A three-minute briefing
#
# Day 3 · Session 3 (Spoken briefings) · 25 min.
#
# A briefing is not the memo read aloud. You measure how fast you speak, cut the memo to a script that fits three
# minutes at that speed, put the answer in the first 30 seconds, deliver it to two peers against a timer and record
# their feedback. The capstone briefing is ten minutes; this is the rehearsal at a third of the length.
#
# **AI policy: AI-tutor for the script; the delivery is unaided**, as it will be on the capstone day.
#
# **Reference state.** `data/reference_memo.md`, the full reference memo. Nothing from Lab 3.1 or 3.2.
#
# **Tasks**
# - [ ] 1 · Measure your speaking rate (3')
# - [ ] 2 · Cut the memo to a three-minute script (8')
# - [ ] 3 · Put the answer in the first 30 seconds (4')
# - [ ] 4 · Deliver it with a timer (6')
# - [ ] 5 · Record the peers' feedback (4')
# - [ ] ✱ Stretch · A one-minute version for a corridor conversation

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

import re
import health as U

memo = U.text("reference_memo.md")
print(memo)
print(f"The memo has {U.words(memo)} words.")

# %% [markdown]
# ## 1 · Your speaking rate (3')
#
# Read the paragraph below aloud at the pace you would use in a meeting, with a timer. Type the seconds.

# %%
passage = U.reference("uncertainty_paragraph")
print(passage, f"\n({U.words(passage)} words)")
seconds_to_read = 30  # ✏️ your time, in seconds
rate = U.words(passage) / seconds_to_read * 60
print(f"your speaking rate: {rate:.0f} words a minute; three minutes is about {3 * rate:.0f} words")
U.check(80 <= rate <= 220, "a plausible speaking rate")

# %% [markdown]
# 🔍 The memo would take about `U.words(memo) / rate` minutes read aloud. That is why a briefing is a different text.

# %% [markdown]
# ## 2 · Cut the memo to a three-minute script (8')
#
# ✏️ **Exercise** · Write the script you will say. Keep: the answer, the three points with one number each, the
# range in words, what you will monitor, who could be harmed, and one thing you do not know. Cut: the detail a
# listener cannot hold. Use signposts ("first", "second", "third") so a listener knows where they are.

# %%
def script() -> str:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return (
        "Chief Executive, my recommendation is to buy the text-reminder platform and send a reminder before every outpatient "
        "appointment, in two phases. In our pilot, reminders cut missed appointments by about 5 in every 100. Counting "
        f"only the slots that served a patient, each extra visit cost about SAR {R['cost_per_slot']}, under finance's "
        "limit of SAR 60.\n"
        "There are three reasons, and one condition.\n"
        f"First, the problem is large and steady. Last year our six clinics lost {R['missed_slots_2025']:,} "
        "appointments to patients who did not come: about one in five, every month of the year.\n"
        "Second, reminders work. We tested them properly: half the patients got a text two days before, half did not, "
        "and the patients were chosen at random. Without a reminder, about 19 in every 100 appointments were missed. "
        "With one, about 14. The true saving is somewhere between 3 and 7 in every 100.\n"
        "Third, they pay for themselves on what you asked for: visits. Reminded patients cancelled ahead more often, "
        f"and the clinics gave {R['refill_pct']}% of those slots to someone else. Counting that, reminders added about "
        f"3 visits in every 100, at about SAR {R['cost_per_slot']} each.\n"
        "Now the condition. There is about a 1 in 5 chance that the true gain is too small to pay, and we do not know "
        f"yet which way it falls. So phase one is the test: if the gain falls below {R['breakeven_pp']} points two "
        "months running, I will come back to this committee before phase two.\n"
        f"One group needs protecting. About {R['nomobile_share']}% of our appointments are for patients with no "
        "registered mobile, many of them older. They get a phone call instead. What we cannot tell you yet is whether "
        "the calls work as well as the texts; phase one will show us.\n"
        "Finally, using patients' phone numbers this way will be cleared with our data protection officer first.\n"
        "So: reminders for every appointment, in two phases, with a call for those without a mobile, checked every "
        "month. I would welcome your questions."
    )
    # END SOLUTION


# %%
try:
    sc = script()
except NotImplementedError:
    sc = U.reference("briefing_script")
minutes = U.speaking_minutes(sc, rate)
print(f"{U.words(sc)} words: about {minutes:.1f} minutes at your rate")
U.check(2.5 <= minutes <= 3.3, "fits three minutes at your rate")
U.check(sum(w in sc.lower() for w in ("first", "second", "third")) >= 3, "signposts a listener can follow")
U.check(any(w in sc.lower() for w in ("do not know", "cannot tell", "we don't know", "not yet know")),
        "says what is not known")

# %% [markdown]
# ## 3 · The answer in the first 30 seconds (4')
#
# The check reads the words you will have said after 30 seconds at your rate. The recommendation and a number must be
# in them.

# %%
first_30 = " ".join(sc.split()[: int(rate / 2)])
print(first_30)
U.check(any(w in first_30.lower() for w in ("recommend", "buy", "send", "roll out")), "the recommendation is in the first 30 seconds")
U.check(bool(re.search(r"\d", first_30)), "a number is in the first 30 seconds")

# %% [markdown]
# ## 4 · Deliver it with a timer (6')
#
# Stand up. Deliver it to two peers without reading every word: glance at the script, then look at them. One peer
# keeps time. Type the time it took.

# %%
delivered_seconds = 187  # ✏️ the peer's timer, in seconds
U.check(150 <= delivered_seconds <= 200, f"delivered in {delivered_seconds // 60} min {delivered_seconds % 60} s: within 20 s of three minutes")

# %% [markdown]
# ## 5 · The peers' feedback (4')
#
# Each peer answers three questions. Type their answers; the tutor then comments on your script, not on your
# delivery.

# %%
feedback = {  # ✏️
    "What was the recommendation?": "Buy reminders for all clinics in two phases, with calls for people without phones.",
    "Which number do you remember?": "About 5 fewer missed in every 100; around 44 riyals a visit.",
    "Where did you lose the thread?": "The part about slots given to someone else was quick.",
}
U.check(all(v.strip() for v in feedback.values()), "three answers recorded")
heard = feedback["What was the recommendation?"].lower()
print("the recommendation came through" if any(w in heard for w in ("remind", "text", "sms")) else
      "the recommendation did not come through: move it earlier and say it again at the end")
print(U.tutor(sc, "Is this easy to follow when heard once, not read?"))
U.save("briefing_3min.md", f"# Three-minute briefing\n\n{sc}\n\nRate {rate:.0f} wpm; delivered in {delivered_seconds} s.\n\n" +
       "\n".join(f"- {k} {v}" for k, v in feedback.items()) + "\n")

# %% [markdown]
# ## ✱ Stretch · The one-minute version
#
# You meet the chief executive in a corridor. One minute: the answer, one reason, the condition.

# %%
def one_minute() -> str:
    # BEGIN SOLUTION
    R = U.reference("numbers")
    return ("We should buy the reminder platform for every clinic. In our pilot, texts cut missed appointments by about "
            f"5 in every 100; counting only slots that served a patient, each extra visit cost about SAR {R['cost_per_slot']}, "
            "under finance's limit. The condition: there is about a 1 in 5 chance the gain is too small, so phase one is "
            "checked monthly before we go further. Patients without a mobile get a call.")
    # END SOLUTION


try:
    om = one_minute()
    print(om, f"\n{U.speaking_minutes(om, rate):.1f} minutes")
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. The memo has about 570 words and you have three minutes. Why not read the memo faster?
#    <details><summary>Answer</summary>A listener cannot go back. Spoken numbers must be fewer, rounder and
#    repeated; signposts replace headings.</details>
# 2. Why say "we do not know yet" out loud?
#    <details><summary>Answer</summary>The panel will find the gap anyway. Saying it first, with how you will find
#    out, keeps your credibility for the rest.</details>
# 3. Your peers remembered the action but not the condition. What do you change?
#    <details><summary>Answer</summary>Give the condition its own signpost ("Now the condition") and repeat it in
#    the close.</details>
#
# **Carry forward.** `out/briefing_3min.md`. The capstone briefing is ten minutes: the same structure, with the
# charts.
