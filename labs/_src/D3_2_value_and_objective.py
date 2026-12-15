# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 3.2 · Worth it, and on the objective
#
# Day 3 · Session 2 (Significance, value and the stated objective) · 25 min.
#
# The memo of Lab 3.1 says reminders pay for themselves. Before it goes to the committee, two checks. First: is a
# clear result also a good buy? You price two options whose statistics and value point different ways. Second: did
# the pilot measure what the committee asked for? Finance pays for visits, and a cancelled slot that nobody refills
# serves no one. You recompute the pilot on slots that served a patient, weigh the whole range by expected value,
# and revise two lines of the memo.
#
# **AI policy: AI-tutor.** Compute every number yourself; ask the tutor whether your revised lines are clear.
#
# **Reference state.** `data/pilot.csv`, `data/appointments_2025.csv`, `data/costs.json` and `data/ledger.csv`.
# Nothing from Lab 3.1.
#
# **Tasks**
# - [ ] 1 · Clear but not worth it: reminders for far-ahead bookings only (5')
# - [ ] 2 · Unclear but worth it: the extra message in Dermatology (4')
# - [ ] 3 · The objective: slots that served a patient (6')
# - [ ] 4 · Expected net value and the chance of falling short (6')
# - [ ] 5 · Revise the memo's evidence and monitoring lines (4')
# - [ ] ✱ Stretch · The gain in slots served if the clinics refilled 90% of cancelled slots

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

import math
import numpy as np
import pandas as pd
import health as U

pilot = U.csv("pilot")
base = U.csv("appointments_2025")
costs = U.js("costs")
led = U.ledger().set_index("name")
R = U.reference("numbers")
V = U.reference("value_objective")

mobile_share = 1 - led.loc["nomobile_share", "value"] / 100
reminders_all = costs["annual_appointments"] * mobile_share      # reminders a year if every clinic sends them
annual_cost = costs["platform_fee_sar_per_year"] + costs["sms_cost_sar"] * reminders_all
VALUE = costs["threshold_sar_per_extra_visit"]                  # finance values one extra visit at up to SAR 60
print(f"reminders a year {reminders_all:,.0f}; annual cost SAR {annual_cost:,.0f}; "
      f"break-even {led.loc['breakeven_pp', 'value']} points")

# %% [markdown]
# ## 1 · Clear but not worth it (5')
#
# One alternative in the decision frame is to remind only appointments booked over 30 days ahead: they are missed
# most. The platform fee is the same whatever the number of reminders.
#
# ✏️ **Exercise** · Return the pilot's effect on missed appointments for appointments booked over 30 days ahead
# (use `U.pilot_effect`, which gives the effect and its 95% interval in points), and the cost per extra visit if
# only those appointments were reminded. Their share of all appointments comes from the 2025 table.

# %%
def far_ahead() -> dict:
    # BEGIN SOLUTION
    eff = U.pilot_effect(pilot[pilot.lead_days > 30])
    share = (base.lead_days > 30).mean()
    reminders = reminders_all * share
    cost = costs["platform_fee_sar_per_year"] + costs["sms_cost_sar"] * reminders
    return {"effect_pp": round(float(eff["diff"]), 1), "lo": round(float(eff["lo"]), 1),
            "hi": round(float(eff["hi"]), 1), "sar_per_visit": round(float(cost / (eff["diff"] / 100 * reminders)))}
    # END SOLUTION


# %%
try:
    far = far_ahead()
except NotImplementedError:
    far = V["far_ahead"]
print(far)
U.check(far["lo"] > 0, "the far-ahead effect is clearly above zero: its whole interval is positive")
U.check(abs(far["sar_per_visit"] - V["far_ahead"]["sar_per_visit"]) <= 1 and far["sar_per_visit"] > VALUE,
        f"and it costs about SAR {far['sar_per_visit']} per extra visit, over the SAR {VALUE} ceiling")

# %% [markdown]
# 🔍 A statistician would call this effect significant. Finance would not buy it. The fixed fee spread over a fifth
# of the reminders makes each extra visit cost almost twice the ceiling.

# %% [markdown]
# ## 2 · Unclear but worth it (4')
#
# Once the platform is bought for every clinic, one more reminder in Dermatology costs only the message.
#
# ✏️ **Exercise** · Return Dermatology's own effect with its interval, and the smallest effect, in points, at
# which one extra message pays for itself (message price against the value of one extra visit).

# %%
def dermatology() -> dict:
    # BEGIN SOLUTION
    eff = U.pilot_effect(pilot[pilot.clinic == "Dermatology"])
    return {"effect_pp": round(float(eff["diff"]), 1), "lo": round(float(eff["lo"]), 1),
            "hi": round(float(eff["hi"]), 1), "breakeven_pp": round(100 * costs["sms_cost_sar"] / VALUE, 2)}
    # END SOLUTION


# %%
try:
    derm = dermatology()
except NotImplementedError:
    derm = V["dermatology"]
print(derm)
U.check(derm["lo"] < 0 < derm["hi"], "Dermatology's own interval runs from below zero to above it: not significant")
U.check(derm["breakeven_pp"] == V["dermatology"]["breakeven_pp"], f"one message pays for itself above {derm['breakeven_pp']} points")
per_1000 = 1000 * R["effect_pp"] / 100 * VALUE
print(f"per 1,000 Dermatology reminders: SAR {1000 * costs['sms_cost_sar']:.0f} of messages; "
      f"worth SAR {per_1000:,.0f} if Dermatology behaves like the cluster ({R['effect_pp']} points)")

# %% [markdown]
# 🔍 Leaving Dermatology out would save SAR 70 per 1,000 appointments, and it pays only if the true effect there is
# below 0.12 points. "Not significant" is not "no effect": it means this sample is too small to tell.

# %% [markdown]
# ## 3 · The objective: slots that served a patient (6')
#
# The pilot's headline is missed appointments. Finance's test is cost per extra **visit**, and the operations
# director asked about clinic capacity. A slot serves a patient when the booked patient comes, or when the slot is
# cancelled ahead and given to someone else (`slot_refilled == "yes"`).
#
# ✏️ **Exercise** · Return, for a table of pilot appointments, a boolean Series: did each slot serve a patient?

# %%
def served(df: pd.DataFrame) -> pd.Series:
    # BEGIN SOLUTION
    return (df.status == "attended") | ((df.status == "cancelled") & (df.slot_refilled == "yes"))
    # END SOLUTION


# %%
def arm_gain(df: pd.DataFrame, ok: pd.Series) -> dict:
    """Reminder minus control share where ok is true, in points, with a normal 95% interval."""
    c, t = ok[df.arm == "control"].mean(), ok[df.arm == "reminder"].mean()
    se = math.sqrt(c * (1 - c) / (df.arm == "control").sum() + t * (1 - t) / (df.arm == "reminder").sum())
    return {"control": 100 * c, "reminder": 100 * t, "gain": 100 * (t - c), "lo": 100 * (t - c - 1.96 * se),
            "hi": 100 * (t - c + 1.96 * se), "se": 100 * se}


try:
    slots = arm_gain(pilot, served(pilot))
except NotImplementedError:
    s = V["slots"]
    slots = {"control": s["control"], "reminder": s["reminder"], "gain": s["gain_pp"], "lo": s["lo"], "hi": s["hi"],
             "se": (s["hi"] - s["lo"]) / 3.92}
missed = U.pilot_effect(pilot)
print(f"missed appointments: {missed['diff']:.1f} points fewer ({missed['lo']:.1f} to {missed['hi']:.1f})")
print(f"slots that served a patient: {slots['control']:.1f}% to {slots['reminder']:.1f}%, "
      f"{slots['gain']:.1f} points more ({slots['lo']:.1f} to {slots['hi']:.1f})")
U.check(abs(slots["gain"] - R["slot_pp"]) < 0.06, "the gain in slots served matches the ledger")
own = arm_gain(pilot, pilot.status == "attended")
cancelled = arm_gain(pilot, pilot.status == "cancelled")
print(f"booked patients who came: +{own['gain']:.1f} points; cancelled ahead: +{cancelled['gain']:.1f} points; "
      f"slots cancelled ahead and given to someone else: {R['refill_pct']}%")
sar_per_slot = annual_cost / (slots["gain"] / 100 * reminders_all)
print(f"priced on slots served: SAR {sar_per_slot:.0f} per extra visit (the memo of Lab 3.1 said SAR {R['cost_per_visit']})")

# %% [markdown]
# 🔍 Missed appointments fell 4.6 points, but most of that drop became cancellations, and the clinics refilled only
# some of those slots. The proxy moved more than the objective.

# %% [markdown]
# ## 4 · Expected net value and the chance of falling short (6')
#
# The interval says which gains are plausible. Value each one: SAR 60 for each extra visit, minus the annual cost.
#
# ✏️ **Exercise** · Draw `reps` plausible gains from a normal distribution with the estimate as its centre and
# the standard error as its spread (seed 4). Return the expected net value a year in SAR and the share of draws
# whose net value is below zero, in percent. The net value is a straight line in the gain, so its average over the
# draws is the net value at the estimate: use that, and keep the draws for the chance of a loss.

# %%
def expected_value(gain: float, se: float, reps: int) -> dict:
    # BEGIN SOLUTION
    rng = np.random.default_rng(4)
    g = rng.normal(gain, se, reps)
    net = VALUE * g / 100 * reminders_all - annual_cost
    return {"net_sar": VALUE * gain / 100 * reminders_all - annual_cost, "below_zero_pct": float(100 * (net < 0).mean())}
    # END SOLUTION


# %%
reps = U.pick(10_000, 2_000)
try:
    ev_slots = expected_value(slots["gain"], slots["se"], reps)
    ev_missed = expected_value(missed["diff"], (missed["hi"] - missed["lo"]) / 3.92, reps)
except NotImplementedError:
    ev_slots = {"net_sar": V["value"]["net_value_year"], "below_zero_pct": V["value"]["shortfall_pct"]}
    ev_missed = {"net_sar": float("nan"), "below_zero_pct": V["value"]["miss_shortfall_pct"]}
print(f"on missed appointments: below the break-even in {ev_missed['below_zero_pct']:.0f}% of draws")
print(f"on slots served: average net value SAR {ev_slots['net_sar']:,.0f} a year; "
      f"below the break-even in {ev_slots['below_zero_pct']:.0f}% of draws")
U.check(abs(ev_slots["net_sar"] - V["value"]["net_value_year"]) <= 500, "the expected net value is positive and matches the ledger")
U.check(abs(ev_slots["below_zero_pct"] - V["value"]["shortfall_pct"]) < 2.5, "about 1 chance in 5 of falling short")

# %% [markdown]
# 🔍 Both measures say "clearly above zero". Only one is the committee's objective, and on it the risk of a loss
# went from about 2 in 100 to about 1 in 5. The expected value is still positive: buying is the better bet, and
# phase one is the test that limits the loss.

# %% [markdown]
# ## 5 · Revise the memo's evidence and monitoring lines (4')
#
# ✏️ **Exercise** · Write the third evidence point again, on slots that served a patient, with its cost per extra
# visit and why it differs from the miss rate. Then write the monitoring line: the measure, the threshold and what
# is reported beside it. Every number must be in the ledger.

# %%
def revision() -> dict:
    # BEGIN SOLUTION
    evidence = (f"They pay for themselves on the measure finance named. Counting only slots that served a patient, "
                f"reminders added {R['slot_pp']} points ({R['slots_control']}% to {R['slots_reminder']}%): about "
                f"SAR {R['cost_per_slot']} per extra visit. Missed appointments fell more, {R['effect_pp']} points, "
                f"because reminded patients cancelled ahead more often ({R['cancel_reminder']}% against "
                f"{R['cancel_control']}%) and only {R['refill_pct']}% of cancelled slots went to another patient.")
    monitor = (f"Slots that served a patient, every month in phase one; review below {R['breakeven_pp']} points two "
               f"months in a row; report the share of cancelled slots given to another patient ({R['refill_pct']}% "
               "in the pilot) beside it.")
    return {"evidence": evidence, "monitor": monitor}
    # END SOLUTION


# %%
try:
    rev = revision()
except NotImplementedError:
    rev = V["revision"]
for k, v in rev.items():
    print(f"{k}: {v}\n")
U.check("slot" in rev["evidence"].lower() and "slot" in rev["monitor"].lower(), "both lines use the committee's measure")
U.check(not U.untraced(rev["evidence"]) and not U.untraced(rev["monitor"]), "every number is in the ledger")
U.check(str(R["breakeven_pp"]) in rev["monitor"], "the monitoring line names the threshold")
print(U.tutor(rev["evidence"] + "\n" + rev["monitor"], "Would a finance director read these two lines correctly?"))
U.save("memo_revision.md", "# Memo revision after Lab 3.2\n\n" + "\n\n".join(f"**{k}.** {v}" for k, v in rev.items()) + "\n")

# %% [markdown]
# ## ✱ Stretch · If the clinics refilled more slots
#
# The gain in slots served is the gain in booked patients who came, plus the share of the extra cancellations that
# someone else fills. Compute it for a refill rate of 90%, and the cost per extra visit at that gain.

# %%
def refill_gain(rate: float) -> float:
    # BEGIN SOLUTION
    return own["gain"] + rate * cancelled["gain"]
    # END SOLUTION


try:
    g90 = refill_gain(0.9)
    print(f"at 90% refilled: {g90:.1f} points, SAR {annual_cost / (g90 / 100 * reminders_all):.0f} per extra visit")
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. The far-ahead effect is significant. Why not recommend it?
#    <details><summary>Answer</summary>Significance says the effect is not zero. Value asks whether the gain is worth
#    the cost: with the fixed fee on a fifth of the reminders, each extra visit costs about SAR 106.</details>
# 2. Dermatology's own result is not significant. Why keep it in?
#    <details><summary>Answer</summary>With the platform bought, the next message costs SAR 0.07. It pays for itself
#    above 0.12 points, far below what the rest of the cluster showed. An unclear result can still be a good bet.</details>
# 3. Why does the memo now say SAR 44 and not SAR 31?
#    <details><summary>Answer</summary>SAR 31 priced missed appointments avoided. Finance pays for visits: counting
#    only slots that served a patient, the gain is 3.2 points, so each extra visit costs about SAR 44.</details>
#
# **Carry forward.** `out/memo_revision.md`. Lab 3.3 starts from `data/reference_memo.md`, which carries this
# revision.
