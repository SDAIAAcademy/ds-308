# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 2.4 · Assumptions and the reversal point
#
# Day 2 · Session 4 (What would change our mind) · 25 min.
#
# A recommendation rests on assumptions. You list them, compute the effect below which the recommendation fails
# finance's test (the break-even), price three scenarios, name who could be harmed and what protecting them costs,
# and write the one sentence that says what result would make you change your recommendation.
#
# **AI policy: AI-tutor.** Ask the tutor whether your assumptions list misses one.
#
# **Reference state.** `data/pilot.csv`, `data/costs.json` and `data/ledger.csv`. Nothing from Labs 2.1 to 2.3.
#
# **Tasks**
# - [ ] 1 · List the assumptions behind the recommendation (5')
# - [ ] 2 · Compute the break-even effect (5')
# - [ ] 3 · Three scenarios: cost per extra visit (6')
# - [ ] 4 · Who could be harmed, and the fallback's cost (5')
# - [ ] 5 · Write the reversal statement (4')
# - [ ] ✱ Stretch · A chart of cost per extra visit against the effect, with the ceiling marked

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
import altair as alt
import health as U

pilot = U.csv("pilot")
costs = U.js("costs")
led = U.ledger().set_index("name")
R = U.reference("numbers")
print(costs)

# %% [markdown]
# ## 1 · The assumptions (5')
#
# ✏️ **Exercise** · At least four assumptions the recommendation "remind every appointment" rests on, each with
# what you would see if it were wrong. Think about the effect, the cost, the patients and the clinics.

# %%
def assumptions() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"assumption": "The pilot's effect holds when every clinic sends reminders",
         "if_wrong": "the cluster-wide miss rate falls by less than the break-even after rollout"},
        {"assumption": "The effect does not keep fading after the first weeks",
         "if_wrong": "the monthly gap between reminded and not reminded keeps shrinking"},
        {"assumption": "The platform fee and the message price stay as quoted",
         "if_wrong": "the cost per extra visit rises above the ceiling at the same effect"},
        {"assumption": "Patients without a mobile can be reached another way",
         "if_wrong": "their miss rate rises, or a fallback call costs more than planned"},
        {"assumption": "Slots cancelled ahead are given to other patients",
         "if_wrong": "freed slots go unused and the capacity gain shrinks"},
    ]
    # END SOLUTION


# %%
try:
    A = assumptions()
except NotImplementedError:
    A = U.reference("assumptions")
U.check(len(A) >= 4 and all(a.get("if_wrong") for a in A), "four or more assumptions, each with its warning sign")
print(pd.DataFrame(A).to_string())

# %% [markdown]
# ## 2 · The break-even effect (5')
#
# A year of reminders costs the platform fee plus one message per reminded appointment. The cluster reminds only
# appointments with a mobile. Finance's test: under SAR 60 per extra attended visit. ✏️ **Exercise** · Return
# the annual cost in SAR and the effect, in points, at which the cost per extra visit equals the ceiling.

# %%
mobile_share = 1 - led.loc["nomobile_share", "value"] / 100


def breakeven(costs: dict, mobile_share: float) -> dict:
    # BEGIN SOLUTION
    reminded = costs["annual_appointments"] * mobile_share
    annual = costs["platform_fee_sar_per_year"] + costs["sms_cost_sar"] * costs["messages_per_appointment"] * reminded
    # cost per extra visit = annual / (effect/100 * reminded) = ceiling  ->  effect = 100 * annual / (ceiling * reminded)
    return {"annual_cost": annual, "breakeven_pp": 100 * annual / (costs["threshold_sar_per_extra_visit"] * reminded)}
    # END SOLUTION


# %%
try:
    be = breakeven(costs, mobile_share)
except NotImplementedError:
    be = {"annual_cost": R["total_cost"], "breakeven_pp": R["breakeven_pp"]}
print(f"annual cost SAR {be['annual_cost']:,.0f}; break-even effect {be['breakeven_pp']:.1f} points")
U.check(round(be["breakeven_pp"], 1) == R["breakeven_pp"], "break-even matches the ledger")
U.check(abs(be["annual_cost"] - R["total_cost"]) / R["total_cost"] < 0.01, "annual cost matches the ledger")

# %% [markdown]
# 🔍 The pilot's interval runs from 2.5 to 6.6 points. Where does 2.4 sit?

# %% [markdown]
# ## 3 · Three scenarios (6')
#
# ✏️ **Exercise** · Return the cost per extra visit (SAR, whole number) in three scenarios: the pilot's effect,
# the low end of its interval, and the effect of the pilot's last four weeks alone, each computed from
# `pilot.csv` with `U.pilot_effect()`. Use `U.cost_per_visit(effect)`.

# %%
def scenarios() -> pd.DataFrame:
    # BEGIN SOLUTION
    whole, late = U.pilot_effect(pilot), U.pilot_effect(pilot[pilot.week >= 9])
    rows = [("The pilot's effect", whole["diff"]), ("Low end of the interval", whole["lo"]),
            ("Weeks 9 to 12 only", late["diff"])]
    return pd.DataFrame([{"scenario": s, "effect_pp": round(e, 1), "sar_per_visit": round(U.cost_per_visit(e))}
                         for s, e in rows])
    # END SOLUTION


# %%
try:
    S = scenarios()
except NotImplementedError:
    S = pd.DataFrame(U.reference("scenarios"))
S["under_ceiling"] = S.sar_per_visit < costs["threshold_sar_per_extra_visit"]
print(S.to_string(index=False))
U.check(S.under_ceiling.iloc[0] and S.under_ceiling.iloc[1], "at the pilot's effect and its low end, under the ceiling")
U.check(not S.under_ceiling.iloc[2], "at the late-weeks effect, over the ceiling")

# %% [markdown]
# ## 4 · Who could be harmed, and what protecting them costs (5')
#
# The pilot could not include patients without a registered mobile. ✏️ **Exercise** · Return their share of
# appointments, their miss rate (2025), and the annual cost of a phone call in place of the text for each of their
# appointments (`call_cost_sar` in `costs.json`).

# %%
base = U.csv("appointments_2025")


def harmed(df: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    nm = df[df.has_mobile == "no"]
    share = len(nm) / len(df)
    return {"share_pct": round(100 * share, 1), "miss_rate": round(U.miss_rate(nm), 1),
            "call_cost_sar": round(costs["annual_appointments"] * share * costs["call_cost_sar"])}
    # END SOLUTION


# %%
try:
    H = harmed(base)
except NotImplementedError:
    H = U.reference("harmed")
print(H)
U.check(H["share_pct"] == R["nomobile_share"] and H["miss_rate"] == R["nomobile_rate"], "share and miss rate match F05")
print(f"with the call fallback the annual cost is SAR {be['annual_cost'] + H['call_cost_sar']:,.0f}")

# %% [markdown]
# 🔍 The call fallback is not free. Does it change the answer to finance's test? It depends whether the calls also
# cut misses: the pilot cannot say. That is a limit to state, not to hide.

# %% [markdown]
# ## 5 · The reversal statement (4')
#
# ✏️ **Exercise** · One sentence that names the measure, the threshold and what you would do. Use the break-even.

# %%
def reversal() -> str:
    # BEGIN SOLUTION
    return (f"If, after rollout, reminders cut missed appointments by less than {be['breakeven_pp']:.1f} points for two "
            "months in a row, the cost per extra visit is over SAR 60 and we would return to the committee to "
            "narrow reminders to appointments booked over 30 days ahead.")
    # END SOLUTION


# %%
try:
    rev = reversal()
except NotImplementedError:
    rev = U.reference("reversal")
print(rev)
U.check(f"{be['breakeven_pp']:.1f}" in rev, "names the break-even effect")
U.check(any(w in rev.lower() for w in ("we would", "we will", "return", "stop", "narrow")), "says what you would do")
print(U.tutor("\n".join(a["assumption"] for a in A) + "\n" + rev, "Which assumption is missing?"))
U.save("assumptions.md", "# Assumptions and reversal\n\n" +"\n".join(f"- {a['assumption']}: watch for {a['if_wrong']}" for a in A) +
       f"\n\nBreak-even effect: {be['breakeven_pp']:.1f} points.\n\n" + S.to_string(index=False) + f"\n\n{rev}\n")

# %% [markdown]
# ## ✱ Stretch · Cost per extra visit against the effect
#
# Draw the curve from 1 to 8 points with the SAR 60 ceiling as a rule and the pilot's interval shaded.

# %%
def cost_curve() -> alt.Chart:
    # BEGIN SOLUTION
    d = pd.DataFrame({"effect": [x / 10 for x in range(10, 81)]})
    d["sar"] = d.effect.map(U.cost_per_visit)
    line = alt.Chart(d).mark_line(color="#2C5F7C").encode(
        x=alt.X("effect:Q", title="Fewer missed appointments (points)"), y=alt.Y("sar:Q", title="SAR per extra visit"))
    rule = alt.Chart(pd.DataFrame({"y": [60]})).mark_rule(color="#D9534F", strokeDash=[4, 4]).encode(y="y:Q")
    band = alt.Chart(pd.DataFrame({"a": [R["effect_lo"]], "b": [R["effect_hi"]]})).mark_rect(opacity=0.15).encode(
        x="a:Q", x2="b:Q")
    return alt.layer(band, line, rule).properties(
        title=alt.Title(f"Below {be['breakeven_pp']:.1f} points, each extra visit costs more than SAR 60"),
        width=420, height=240)
    # END SOLUTION


try:
    curve = cost_curve()
    U.save_chart(curve, "cost_curve")
except NotImplementedError:
    curve = None
curve

# %% [markdown]
# ## Checkpoint
#
# 1. The interval's low end (2.5) sits just above the break-even (2.4). What does that tell finance?
#    <details><summary>Answer</summary>Even the pessimistic end of the pilot passes the test, but with almost no
#    margin: the effect after rollout must be watched.</details>
# 2. Why compute the late-weeks scenario if it may be noise?
#    <details><summary>Answer</summary>Because it is the scenario that would reverse the recommendation. Pricing it
#    shows what is at stake and justifies the monitoring.</details>
# 3. Is "patients without a mobile could be harmed" a reason not to recommend reminders?
#    <details><summary>Answer</summary>Not by itself. It is a reason to add a protection (the call) and to monitor
#    their miss rate; the memo states it.</details>
#
# **Carry forward.** `out/assumptions.md`. Day 3's memo uses the reversal statement in "What we will monitor".
