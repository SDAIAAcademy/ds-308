# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 2.1 · A finding title, a reference line and a labelled break
#
# Day 2 · Session 1 (Titles, reference lines and breaks) · 25 min.
#
# The analysts left two exploratory charts. One is correct but leaves the reader to judge what "high" means. The
# other is the cluster's monthly report, and it shows a jump in July that never happened to patients: the booking
# system changed what it counts as missed. You give each chart a title that states the finding, the reference line
# the decision needs, and, where the definition changed, a break in the series with a label. You keep the before and
# the after, with a note on each change.
#
# **AI policy: AI-tutor.** Build the charts yourself; ask the tutor about your titles if you like.
#
# **Reference state.** `data/appointments_2025.csv`, `data/monthly_report.csv` and the two exploratory charts in
# `health.exploratory()`. Nothing from Day 1.
#
# **Tasks**
# - [ ] 1 · Audit the two exploratory charts (4')
# - [ ] 2 · Compute the findings and the reference values (5')
# - [ ] 3 · Lead-time chart: a finding title and a reference line (6')
# - [ ] 4 · Monthly report: break the series where the definition changed (7')
# - [ ] 5 · Note each change and save before and after (3')
# - [ ] ✱ Stretch · Show the three months counted both ways, so the reader sees the size of the change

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

base = U.csv("appointments_2025")
report = U.csv("monthly_report")
R = U.reference("numbers")
INK, MUTED, REF = "#2C5F7C", "#B8C2CC", "#555555"

# %% [markdown]
# ## 1 · Audit the two exploratory charts (4')
#
# Look at each chart and its audit, then the rows of the monthly report.
#
# ✏️ **Exercise** · For each chart, write at least two things a reader with ten minutes would misread or have to
# work out alone. For the report, read the `definition` column before you write.

# %%
before = {name: U.exploratory(name) for name in ("lead", "report")}
for name, chart in before.items():
    print(name, U.chart_audit(chart))
print(report.to_string(index=False))
before["report"]


# %%
def audit_notes() -> dict:
    # BEGIN SOLUTION
    return {
        "lead": ["title names variables, not the finding",
                 "nothing says what a normal rate is: the reader cannot tell high from low"],
        "report": ["the line joins two definitions of missed as if they were one measure",
                   "the July jump reads as patients missing more, but the booking system changed",
                   "nothing on the chart marks or names the change",
                   "the axis does not start at zero, which makes the jump look larger still"],
    }
    # END SOLUTION


# %%
try:
    notes = audit_notes()
except NotImplementedError:
    notes = {"lead": ["title names variables", "no reference for high or low"],
             "report": ["two definitions joined", "the change is not marked"]}
U.check(all(len(notes.get(k, [])) >= 2 for k in before), "two or more notes per chart")

# %% [markdown]
# ## 2 · The findings and the reference values (5')
#
# A title and a reference line can only state numbers you have computed.
#
# ✏️ **Exercise** · Return the miss rate by lead-time band (in the bands' natural order), the cluster's 2025 miss
# rate (the reference line), the jump in the published report from June to July, and the average gap between the
# two definitions in the three months counted both ways. One decimal each.

# %%
BANDS = ["under 7 days", "7 to 14 days", "15 to 30 days", "over 30 days"]


def band(days: pd.Series) -> pd.Series:
    return pd.cut(days, [0, 6, 14, 30, 999], labels=BANDS).astype(str)


def findings_numbers(df: pd.DataFrame, rep: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    by_band = df.assign(band=band(df.lead_days)).groupby("band").apply(U.miss_rate, include_groups=False)
    pub = rep[rep.published == "yes"].set_index("month").rate
    both = rep[rep.month.isin(rep[rep.published == "no"].month)].pivot(index="month", columns="definition", values="rate")
    return {
        "by_band": {b: round(float(by_band[b]), 1) for b in BANDS},
        "average": round(float(U.miss_rate(df)), 1),
        "report_jump": round(float(pub["2025-07"] - pub["2025-06"]), 1),
        "bridge_gap": round(float((both["no-shows and late cancellations"] - both["no-shows only"]).mean()), 1),
    }
    # END SOLUTION


# %%
try:
    F = findings_numbers(base, report)
except NotImplementedError:
    F = U.reference("chart_findings")
print({k: F[k] for k in ("by_band", "average", "report_jump", "bridge_gap")})
U.check(F["by_band"]["under 7 days"] == R["lead_under7"] and F["by_band"]["over 30 days"] == R["lead_over30"],
        "lead-time rates match F04")
U.check(F["average"] == R["baseline_rate"], "the reference line is the cluster's 2025 rate")
U.check(F["bridge_gap"] > 2, "the new definition alone adds more than 2 points")

# %% [markdown]
# 🔍 The report jumped 4.3 points in July. How much of that is the new definition?

# %% [markdown]
# ## 3 · Lead-time chart: a finding title and a reference line (6')
#
# The bars are given. ✏️ **Exercise** · Add a dashed horizontal line at the cluster's 2025 rate, labelled on the
# chart with what it is and its value, and a title that states the finding against that reference. A
# reference line earns its place only if the decision uses it: here, "above average" is what makes far-ahead
# bookings the place to look.
#
# ```python
# rule = alt.Chart(pd.DataFrame({"y": [...]})).mark_rule(strokeDash=[6, 4], color=REF).encode(y="y:Q")
# label = alt.Chart(pd.DataFrame({"y": [...], "band": ["under 7 days"], "text": [...]})).mark_text(dy=-10)...
# return (bars + rule + label).properties(title=alt.Title(..., subtitle=...))
# ```

# %%
lead_data = pd.DataFrame({"band": BANDS, "rate": [F["by_band"][b] for b in BANDS]})
bars = alt.Chart(lead_data).mark_bar(color=MUTED).encode(
    x=alt.X("band:N", sort=BANDS, title="Booked ahead", axis=alt.Axis(labelAngle=0)),
    y=alt.Y("rate:Q", title="Appointments missed (%)"),
)


def lead_chart(bars: alt.Chart) -> alt.LayerChart:
    # BEGIN SOLUTION
    avg = F["average"]
    rule = alt.Chart(pd.DataFrame({"y": [avg]})).mark_rule(strokeDash=[6, 4], color=REF, size=1.5).encode(y="y:Q")
    label = alt.Chart(pd.DataFrame({"y": [avg], "band": ["under 7 days"], "text": [f"2025 average {avg}%"]})).mark_text(
        dy=-10, color=REF).encode(x=alt.X("band:N", sort=BANDS, title="Booked ahead"), y="y:Q", text="text:N")
    return (bars + rule + label).properties(
        title=alt.Title(f"Appointments booked over 30 days ahead were missed {F['by_band']['over 30 days']}% of the "
                        f"time, well above the {avg}% average",
                        subtitle=f"against {F['by_band']['under 7 days']}% when booked under 7 days ahead. "
                                 "Six clinics, 30,000 appointments, 2025"),
        width=420, height=240,
    ).configure_axis(grid=False).configure_view(stroke=None)
    # END SOLUTION


# %%
def marks(chart) -> list[str]:
    spec = chart.to_dict()
    layers = spec.get("layer", [spec])
    return [l["mark"]["type"] if isinstance(l.get("mark"), dict) else l.get("mark") for l in layers]


def check_title(chart, name):
    a = U.chart_audit(chart)
    U.check(any(ch.isdigit() for ch in a["title"]) or "definition" in a["title"].lower(),
            f"{name}: the title states the finding, not the variables")
    U.check(not a["title"].lower().startswith(("rate", "no_show", "missed_rate")), f"{name}: the title is not a variable list")
    U.check(not a["snake_case"], f"{name}: axis titles in words")


try:
    after_lead = lead_chart(bars)
except NotImplementedError:
    after_lead = None
if after_lead is not None:
    check_title(after_lead, "lead")
    U.check("rule" in marks(after_lead), "lead: a reference line")
    U.check("text" in marks(after_lead), "lead: the line is labelled on the chart, not in a legend")
after_lead

# %% [markdown]
# ## 4 · Monthly report: break the series where the definition changed (7')
#
# From July 2025 the new booking system counts a cancellation made less than a day ahead as missed. The published
# figures before and after July measure different things.
#
# ✏️ **Exercise** · Return a chart of the published monthly rate that
# - draws the two definitions as **separate segments** (no line from June to July),
# - labels each segment with its definition, directly on the chart,
# - marks July with a vertical rule labelled with what changed,
# - has a title that says the jump is a change of definition, with the size of the change in the subtitle.
#
# Hint: `detail="definition:N"` on the line draws one line per definition without adding a colour or a legend.

# %%
pub = report[report.published == "yes"].assign(month_name=lambda d: pd.to_datetime(d.month).dt.strftime("%b"))
MONTHS = list(pub.month_name)


def report_chart(pub: pd.DataFrame) -> alt.LayerChart:
    # BEGIN SOLUTION
    x = alt.X("month_name:N", sort=MONTHS, title=None, axis=alt.Axis(labelAngle=0))
    y = alt.Y("rate:Q", title="Published miss rate (%)", scale=alt.Scale(domain=[0, 30]))
    line = alt.Chart(pub).mark_line(point=True, color=INK).encode(x=x, y=y, detail="definition:N")
    ends = pub.groupby("definition").tail(1).assign(text=lambda d: d.definition)
    seg_label = alt.Chart(ends).mark_text(align="center", dy=-14, color=INK).encode(x=x, y=y, text="text:N")
    rule = alt.Chart(pd.DataFrame({"month_name": ["Jul"]})).mark_rule(strokeDash=[4, 4], color=REF).encode(x=x)
    note = alt.Chart(pd.DataFrame({"month_name": ["Jul"], "y": [4], "text": ["New booking system from July"]})
                     ).mark_text(align="left", dx=6, color=REF).encode(x=x, y="y:Q", text="text:N")
    return (line + seg_label + rule + note).properties(
        title=alt.Title("The July jump is a new definition of missed, not more patients missing",
                        subtitle=f"From July late cancellations count as missed: about {F['bridge_gap']} points more in "
                                 "the three months counted both ways. Six clinics, 2025"),
        width=420, height=240,
    ).configure_axis(grid=False).configure_view(stroke=None)
    # END SOLUTION


# %%
def joined(chart) -> bool:
    """True if the line layer would join the two definitions into one series."""
    spec = chart.to_dict()
    for l in spec.get("layer", [spec]):
        m = l["mark"]["type"] if isinstance(l.get("mark"), dict) else l.get("mark")
        enc = l.get("encoding", {})
        if m == "line":
            split = [enc.get(c, {}).get("field") for c in ("detail", "color", "strokeDash")]
            return "definition" not in split
    return True


try:
    after_report = report_chart(pub)
except NotImplementedError:
    after_report = None
if after_report is not None:
    check_title(after_report, "report")
    U.check(not joined(after_report), "report: the two definitions are separate segments")
    U.check(marks(after_report).count("text") >= 2, "report: each segment and the change are labelled")
    U.check("rule" in marks(after_report), "report: the month of the change is marked")
U.check(joined(before["report"]), "the analysts' chart joins them (that is the misreading)")
after_report

# %% [markdown]
# 🔍 Breaking the line is not hiding the jump: the reader still sees both segments, and the label says why they
# differ. Joining them would tell the committee that more patients missed appointments in the second half of 2025.

# %% [markdown]
# ## 5 · Note each change and save before and after (3')
#
# ✏️ **Exercise** · One line per change, per chart: what you changed and why it serves the reader. The cell saves
# each chart before and after into `out/charts/`, and your notes into `out/chart_changes.md`.

# %%
def change_notes() -> dict:
    # BEGIN SOLUTION
    return {
        "lead": ["title states the finding against the average", "a dashed reference line at the 2025 average",
                 "the line labelled where it ends, so no legend", "axis titles in words"],
        "report": ["the line broken in July, where the definition of missed changed",
                   "each segment labelled with its definition", "a labelled rule at the month of the change",
                   "title says the jump is a change of definition, not of patients", "the axis from zero"],
    }
    # END SOLUTION


# %%
try:
    changes = change_notes()
except NotImplementedError:
    print("change notes not written yet: the reference notes are saved in their place")
    changes = U.reference("chart_changes")
after = {"lead": after_lead, "report": after_report}
for name in before:
    U.save_chart(before[name], f"{name}_before")
    if after.get(name) is not None:
        U.save_chart(after[name], f"{name}_after")
U.save("chart_changes.md", "# Chart changes\n\n" + "\n\n".join(
    f"## {k}\n" + "\n".join(f"- {c}" for c in v) for k, v in changes.items()) + "\n")
U.check(all(len(changes.get(k, [])) >= 2 for k in before), "a note on each change, for each chart")

# %% [markdown]
# ## ✱ Stretch · Show the months counted both ways
#
# Add the three bridge months on the old definition (`published == "no"`) as a faint dashed segment, so a reader
# sees how much of the July jump the definition explains. Then answer: what would you report for the second half of
# the year on the old definition, and where would you say it was estimated?

# %% [markdown]
# ## Checkpoint
#
# 1. Why a reference line at the 2025 average and not at, say, 15%?
#    <details><summary>Answer</summary>A reference line must be a value the decision uses: the cluster's own
#    average tells the reader which bands are above normal. A round number nobody chose is decoration.</details>
# 2. The report's line rose from June to July. Why not draw it as one line?
#    <details><summary>Answer</summary>The two halves measure different things. A joined line says the rate rose;
#    a break with a label says the definition changed, and by how much.</details>
# 3. When would one joined line be fine?
#    <details><summary>Answer</summary>When the whole series is on one definition: for example, the old definition
#    recomputed for every month, labelled as such.</details>
#
# **Carry forward.** `out/charts/*_after.html` and `out/chart_changes.md`. Lab 2.2 starts from `data/pilot.csv`.
