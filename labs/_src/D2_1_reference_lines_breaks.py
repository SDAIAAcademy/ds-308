# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 2.1 · Charts retitled as findings
#
# Day 2 · Session 1 (Charts that explain) · 25 min.
#
# The analysts left three exploratory charts: they answered the analysts' own questions. You rebuild each one in
# Vega-Altair so that its title states the finding and everything that does not serve the finding goes. You keep
# the before and the after, with a note on each change: that pair is the evidence for this outcome.
#
# **AI policy: AI-tutor.** Build the charts yourself; ask the tutor about your titles if you like.
#
# **Reference state.** `data/appointments_2025.csv` and the three exploratory charts in `nakhla.exploratory()`.
# Nothing from Day 1.
#
# **Tasks**
# - [ ] 1 · Audit the three exploratory charts (4')
# - [ ] 2 · Compute the finding each chart shows (6')
# - [ ] 3 · Rebuild the lead-time chart: title, order, one highlight (6')
# - [ ] 4 · Rebuild the other two charts (6')
# - [ ] 5 · Note each change and save before and after (3')
# - [ ] ✱ Stretch · Rebuild one of the charts in ggplot2 or a business intelligence tool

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
import altair as alt
import nakhla as U

base = U.csv("appointments_2025")
HIGHLIGHT, MUTED = "#D9534F", "#B8C2CC"  # one colour for the finding, grey for the rest

# %% [markdown]
# ## 1 · Audit the three exploratory charts (4')
#
# Look at each chart, then read its audit: what a reader meets before they meet the finding.
#
# ✏️ **Exercise** · For each chart, write at least two things that do not serve a reader who has ten minutes.

# %%
before = {name: U.exploratory(name) for name in ("lead", "monthly", "mobile")}
for name, chart in before.items():
    print(name, U.chart_audit(chart))
before["lead"]


# %%
def audit_notes() -> dict:
    # BEGIN SOLUTION
    return {
        "lead": ["title names variables, not the finding", "bands in alphabetical order, not by days",
                 "a legend repeats the axis", "four colours carry no meaning"],
        "monthly": ["six clinic lines tangle", "a legend of six colours to decode",
                    "title names variables", "the month axis is a code, not a name"],
        "mobile": ["counts, not the share without a mobile", "two colours and a legend to decode",
                   "title names variables", "snake_case axis titles"],
    }
    # END SOLUTION


# %%
try:
    notes = audit_notes()
except NotImplementedError:
    notes = {"lead": ["title names variables", "colours carry no meaning"],
             "monthly": ["six lines tangle", "a legend to decode"],
             "mobile": ["counts, not shares", "snake_case axis titles"]}
U.check(all(len(notes.get(k, [])) >= 2 for k in before), "two or more notes per chart")

# %% [markdown]
# ## 2 · The finding each chart shows (6')
#
# A title can only state a finding you have computed. ✏️ **Exercise** · Return the miss rate by lead-time band (in
# the bands' natural order), the lowest and highest monthly miss rate, and the share of appointments without a
# registered mobile by age band. One decimal each.

# %%
BANDS = ["under 7 days", "7 to 14 days", "15 to 30 days", "over 30 days"]


def band(days: pd.Series) -> pd.Series:
    return pd.cut(days, [0, 6, 14, 30, 999], labels=BANDS).astype(str)


def findings_numbers(df: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    by_band = df.assign(band=band(df.lead_days)).groupby("band").apply(U.miss_rate, include_groups=False)
    by_month = df.groupby("month").apply(U.miss_rate, include_groups=False)
    no_mobile = df.groupby("age_band").apply(lambda d: 100 * (d.has_mobile == "no").mean(), include_groups=False)
    return {
        "by_band": {b: round(float(by_band[b]), 1) for b in BANDS},
        "month_min": round(float(by_month.min()), 1), "month_max": round(float(by_month.max()), 1),
        "no_mobile_by_age": {a: round(float(v), 1) for a, v in no_mobile.items()},
    }
    # END SOLUTION


# %%
try:
    F = findings_numbers(base)
except NotImplementedError:
    F = U.reference("chart_findings")
print(F)
R = U.reference("numbers")
U.check(F["by_band"]["under 7 days"] == R["lead_under7"] and F["by_band"]["over 30 days"] == R["lead_over30"],
        "lead-time rates match F04")
U.check(F["no_mobile_by_age"]["75+"] > 50, "over half of appointments for patients aged 75 or over have no mobile")

# %% [markdown]
# 🔍 Read the numbers before you write a title. Which of the three would surprise the chief executive?

# %% [markdown]
# ## 3 · Rebuild the lead-time chart (6')
#
# ✏️ **Exercise** · Return a Vega-Altair chart with: a title that states the finding with its numbers, a subtitle
# that says what is measured, the bands in order of days, one highlight colour on the band that carries the
# message and grey on the rest, no legend, axis titles in words.
#
# The grammar is DS-203; the choices are yours. Start from this and replace each `...`:
#
# ```python
# return alt.Chart(d).mark_bar().encode(
#     x=alt.X("band:N", sort=BANDS, title=..., axis=alt.Axis(labelAngle=0)),
#     y=alt.Y("rate:Q", title=...),
#     color=alt.condition(alt.datum.band == ..., alt.value(HIGHLIGHT), alt.value(MUTED)),
# ).properties(title=alt.Title(..., subtitle=...), width=420, height=240
# ).configure_axis(grid=False).configure_view(stroke=None)
# ```

# %%
lead_data = pd.DataFrame({"band": BANDS, "rate": [F["by_band"][b] for b in BANDS]})


def lead_chart(d: pd.DataFrame) -> alt.Chart:
    # BEGIN SOLUTION
    return alt.Chart(d).mark_bar().encode(
        x=alt.X("band:N", sort=BANDS, title="Booked ahead", axis=alt.Axis(labelAngle=0)),
        y=alt.Y("rate:Q", title="Appointments missed (%)"),
        color=alt.condition(alt.datum.band == "over 30 days", alt.value(HIGHLIGHT), alt.value(MUTED)),
    ).properties(
        title=alt.Title(f"Appointments booked over 30 days ahead were missed {F['by_band']['over 30 days']}% of the time",
                        subtitle=f"against {F['by_band']['under 7 days']}% when booked under 7 days ahead. "
                                 "Six clinics, 30,000 appointments, 2025"),
        width=420, height=240,
    ).configure_axis(grid=False).configure_view(stroke=None)
    # END SOLUTION


# %%
def check_explanatory(chart, name):
    a = U.chart_audit(chart)
    print(name, a)
    U.check(any(ch.isdigit() for ch in a["title"]), f"{name}: the title carries a number")
    U.check(not a["title"].lower().startswith(("rate", "no_show", "count", "has_")), f"{name}: the title states a finding")
    U.check(not a["legend"], f"{name}: no legend to decode")
    U.check(a["colours"] <= 2, f"{name}: one highlight at most")
    U.check(not a["snake_case"], f"{name}: axis titles in words")


try:
    after_lead = lead_chart(lead_data)
except NotImplementedError:
    after_lead = None
if after_lead is not None:
    check_explanatory(after_lead, "lead")
after_lead

# %% [markdown]
# ## 4 · Rebuild the other two charts (6')
#
# ✏️ **Exercise** · The monthly chart: one line for the cluster, not six; the title says what the year looked
# like. The mobile chart: the share without a mobile by age band, with the oldest band highlighted. The data for
# each is prepared for you: copy your lead-time chart and change the encodings, the title and the highlight.

# %%
def monthly_chart(df: pd.DataFrame) -> alt.Chart:
    # given: the cluster's miss rate per month, with the month's short name
    d = df.groupby("month").apply(U.miss_rate, include_groups=False).rename("rate").reset_index()
    d["month_name"] = pd.to_datetime(d.month).dt.strftime("%b")
    # BEGIN SOLUTION
    return alt.Chart(d).mark_line(point=True, color="#2C5F7C").encode(
        x=alt.X("month_name:N", sort=list(d.month_name), title=None, axis=alt.Axis(labelAngle=0)),
        y=alt.Y("rate:Q", title="Appointments missed (%)", scale=alt.Scale(domain=[0, 25])),
    ).properties(
        title=alt.Title(f"About one appointment in five was missed in every month of 2025",
                        subtitle=f"Monthly miss rate between {F['month_min']}% and {F['month_max']}%, six clinics"),
        width=420, height=220,
    ).configure_axis(grid=False).configure_view(stroke=None)
    # END SOLUTION


def mobile_chart(df: pd.DataFrame) -> alt.Chart:
    # given: the share of appointments without a mobile, per age band
    d = pd.DataFrame({"age": list(F["no_mobile_by_age"]), "share": list(F["no_mobile_by_age"].values())})
    # BEGIN SOLUTION
    return alt.Chart(d).mark_bar().encode(
        x=alt.X("age:N", sort=list(d.age), title="Patient's age", axis=alt.Axis(labelAngle=0)),
        y=alt.Y("share:Q", title="Appointments without a mobile (%)"),
        color=alt.condition(alt.datum.age == "75+", alt.value(HIGHLIGHT), alt.value(MUTED)),
    ).properties(
        title=alt.Title(f"Half the appointments of patients aged 75 or over had no mobile to remind",
                        subtitle=f"{F['no_mobile_by_age']['75+']}% for 75 or over, against "
                                 f"{F['no_mobile_by_age']['18-39']}% for 18 to 39. 2025"),
        width=420, height=220,
    ).configure_axis(grid=False).configure_view(stroke=None)
    # END SOLUTION


# %%
after = {"lead": after_lead}
for name, fn in (("monthly", monthly_chart), ("mobile", mobile_chart)):
    try:
        after[name] = fn(base)
        check_explanatory(after[name], name)
    except NotImplementedError:
        after[name] = None
        print(name, "not rebuilt yet")
after["mobile"]

# %% [markdown]
# ## 5 · Note each change and save before and after (3')
#
# ✏️ **Exercise** · One line per change, per chart: what you changed and why it serves the finding. The cell saves
# each chart before and after into `out/charts/`, and your notes into `out/chart_changes.md`.

# %%
def change_notes() -> dict:
    # BEGIN SOLUTION
    return {
        "lead": ["title states the finding with both rates", "bands in order of days", "one coral bar, the rest grey",
                 "legend removed: the axis already names the bands", "axis titles in words"],
        "monthly": ["one cluster line instead of six clinics", "title says the year was steady",
                    "y axis from zero so small wiggles look small", "months by name"],
        "mobile": ["shares instead of counts", "the 75 or over bar highlighted", "legend removed", "title states the finding"],
    }
    # END SOLUTION


# %%
try:
    changes = change_notes()
except NotImplementedError:
    print("change notes not written yet: the reference notes are saved in their place")
    changes = U.reference("chart_changes")
for name in before:
    U.save_chart(before[name], f"{name}_before")
    if after.get(name) is not None:
        U.save_chart(after[name], f"{name}_after")
U.save("chart_changes.md", "# Chart changes\n\n" + "\n\n".join(
    f"## {k}\n" + "\n".join(f"- {c}" for c in v) for k, v in changes.items()) + "\n")
U.check(all(len(changes.get(k, [])) >= 2 for k in before), "a note on each change, for each chart")

# %% [markdown]
# ## ✱ Stretch · The same chart in another tool
#
# Rebuild the lead-time chart in ggplot2 (R) or in a business intelligence tool you use at work. Write down which of
# your five changes took one click there, and which took a fight with the defaults.

# %% [markdown]
# ## Checkpoint
#
# 1. The analysts' lead-time chart was correct. Why rebuild it?
#    <details><summary>Answer</summary>It answered the analysts' question ("what does the rate look like by
#    band?"). The reader's question is "so what?": the title must say it.</details>
# 2. Why grey for three bars and colour for one?
#    <details><summary>Answer</summary>Colour says "look here". When every bar has a colour, nothing is
#    emphasised and the reader decodes a legend instead.</details>
# 3. When is a chart without a title that states a finding fine?
#    <details><summary>Answer</summary>When it is exploratory: for you, while you look for the finding.</details>
#
# **Carry forward.** `out/charts/*_after.html` and `out/chart_changes.md`. Lab 2.2 starts from `data/pilot.csv`.
