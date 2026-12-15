# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2", "numpy>=2.0", "altair>=5.4"]
# ///

# %% [markdown]
# # Lab 2.2 · The pilot chart in two languages
#
# Day 2 · Session 2 (Annotation and emphasis) · 25 min.
#
# The pilot chart carries the memo's main claim. You choose the one message it must carry, replace the legend with
# direct labels, add one annotation where it matters, and then lay out the Arabic version with exactly the same
# numbers: Western digits, an Arabic title that states the same finding.
#
# **AI policy: AI-tutor.** Ask the tutor about your message line if you like; the chart is yours.
#
# **Reference state.** `data/pilot.csv` (5,012 randomised appointments). Nothing from Lab 2.1.
#
# **Tasks**
# - [ ] 1 · Build the pilot chart by four-week block (4')
# - [ ] 2 · Choose the one message (3')
# - [ ] 3 · Direct labels instead of a legend (5')
# - [ ] 4 · One annotation where it matters (5')
# - [ ] 5 · The Arabic version with the same numbers (6')
# - [ ] 6 · Save both and compare them side by side (2')
# - [ ] ✱ Stretch · One bilingual chart for a printed memo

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
import pandas as pd
import altair as alt
import health as U

pilot = U.csv("pilot")
BLOCKS = {"Weeks 1-4": (1, 4), "Weeks 5-8": (5, 8), "Weeks 9-12": (9, 12)}
REMIND, NONE = "#2C5F7C", "#B8C2CC"

# %% [markdown]
# ## 1 · The pilot chart by four-week block (4')
#
# ✏️ **Exercise** · Return a table with one row per block and arm: `block` (Weeks 1-4, ...), `arm` ("With a
# reminder" or "No reminder") and `rate`, the share of appointments missed in percent, one decimal.

# %%
def block_rates(df: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for name, (a, b) in BLOCKS.items():
        part = df[df.week.between(a, b)]
        for arm, label in (("reminder", "With a reminder"), ("control", "No reminder")):
            rows.append({"block": name, "arm": label, "rate": round(U.miss_rate(part[part.arm == arm]), 1)})
    return pd.DataFrame(rows)
    # END SOLUTION


# %%
try:
    d = block_rates(pilot)
except NotImplementedError:
    d = pd.DataFrame(U.reference("block_rates"))
print(d.pivot(index="block", columns="arm", values="rate").loc[list(BLOCKS)])
gap = d.pivot(index="block", columns="arm", values="rate").loc[list(BLOCKS)]
gap = (gap["No reminder"] - gap["With a reminder"]).round(1)
U.check(len(d) == 6, "three blocks, two arms")
U.check(gap.iloc[-1] < gap.iloc[0], "the gap is smaller in the last block")

# %% [markdown]
# ## 2 · The one message (3')
#
# A chart carries one message. ✏️ **Exercise** · Write it in one sentence of at most 20 words, with a number. It
# becomes the title.

# %%
def message() -> str:
    # BEGIN SOLUTION
    return "Reminders cut missed appointments in every block, but the gap narrowed to 1.9 points in weeks 9 to 12"
    # END SOLUTION


# %%
try:
    msg = message()
except NotImplementedError:
    msg = U.reference("block_rates_message")
print(msg, f"({U.words(msg)} words)")
U.check(U.words(msg) <= 20, "20 words or fewer")
U.check(any(c.isdigit() for c in msg), "carries a number")

# %% [markdown]
# ## 3 · Direct labels instead of a legend (5')
#
# A legend makes the reader look away and back. ✏️ **Exercise** · Return a line chart of `rate` by `block`, one
# line per arm, the reminder line in colour and the other in grey, **no legend**, and each line labelled at its
# end with its name and last value.
#
# Start from this and replace each `...`. The colour scale carries `legend=None`; the labels are a second layer.
#
# ```python
# colour = alt.Color("arm:N", legend=None,
#                    scale=alt.Scale(domain=["With a reminder", "No reminder"], range=[REMIND, NONE]))
# x = alt.X("block:N", sort=list(BLOCKS), title=None, axis=alt.Axis(labelAngle=0))
# y = alt.Y("rate:Q", title=..., scale=alt.Scale(domain=[0, 22]))
# lines = alt.Chart(d).mark_line(point=True, strokeWidth=3).encode(x=x, y=y, color=colour)
# last = d[d.block == "Weeks 9-12"].assign(label=...)  # the arm's name and its last value, as text
# labels = alt.Chart(last).mark_text(align="left", dx=8).encode(x=x, y=y, text="label:N", color=colour)
# return alt.layer(lines, labels).properties(title=alt.Title(title, subtitle=subtitle), width=440, height=240)
# ```

# %%
def labelled(d: pd.DataFrame, title: str, subtitle: str) -> alt.LayerChart:
    # BEGIN SOLUTION
    colour = alt.Color("arm:N", scale=alt.Scale(domain=["With a reminder", "No reminder"], range=[REMIND, NONE]),
                       legend=None)
    x = alt.X("block:N", sort=list(BLOCKS), title=None, axis=alt.Axis(labelAngle=0))
    y = alt.Y("rate:Q", title="Appointments missed (%)", scale=alt.Scale(domain=[0, 22]))
    lines = alt.Chart(d).mark_line(point=True, strokeWidth=3).encode(x=x, y=y, color=colour)
    last = d[d.block == list(BLOCKS)[-1]].assign(label=lambda t: t.arm + " " + t.rate.astype(str) + "%")
    labels = alt.Chart(last).mark_text(align="left", dx=8, fontSize=13, fontWeight="bold").encode(
        x=x, y=y, text="label:N", color=colour)
    return alt.layer(lines, labels).properties(
        title=alt.Title(title, subtitle=subtitle), width=440, height=240)
    # END SOLUTION


# %%
SUB = "Share of appointments missed, by four-week block. Randomised pilot, 5,012 appointments"
try:
    chart_en = labelled(d, msg, SUB)
except NotImplementedError:
    chart_en = None
if chart_en is not None:
    a = U.chart_audit(chart_en)
    print(a)
    U.check(not a["legend"], "no legend")
    U.check(sum(l.get("mark", {}).get("type") == "text" if isinstance(l.get("mark"), dict) else l.get("mark") == "text"
                for l in chart_en.to_dict()["layer"]) >= 1, "direct labels are a text layer")
chart_en

# %% [markdown]
# ## 4 · One annotation where it matters (5')
#
# ✏️ **Exercise** · Add one annotation, at the point the message is about, that says what it means for the
# decision. One, not three: a second annotation competes with the first.
#
# An annotation is one more text layer with a one-row table. Start from this; choose where the text sits
# (`align`, `dx`, `dy`) so that it covers neither line:
#
# ```python
# note = alt.Chart(pd.DataFrame({"block": [block], "rate": [rate], "t": [text_line]})).mark_text(
#     align=..., dx=..., dy=..., color="#D9534F").encode(
#     x=alt.X("block:N", sort=list(BLOCKS)), y="rate:Q", text="t:N")
# return alt.layer(*chart.layer, note).properties(title=chart.title, width=440, height=240)
# ```

# %%
def annotate(chart: alt.LayerChart, text_line: str, block: str, rate: float) -> alt.LayerChart:
    # BEGIN SOLUTION
    note = alt.Chart(pd.DataFrame({"block": [block], "rate": [rate], "t": [text_line]})).mark_text(
        align="right", dx=-10, dy=-30, fontSize=12, fontStyle="italic", color="#D9534F").encode(
        x=alt.X("block:N", sort=list(BLOCKS)), y="rate:Q", text="t:N")
    return alt.layer(*chart.layer, note).properties(title=chart.title, width=440, height=240)
    # END SOLUTION


# %%
NOTE_EN = f"Gap {gap.iloc[-1]} points: check monthly after rollout"
try:
    chart_en = annotate(chart_en, NOTE_EN, "Weeks 9-12", float(d[(d.block == "Weeks 9-12")].rate.max()))
except (NotImplementedError, AttributeError):
    pass
if chart_en is not None:
    U.check(len(chart_en.to_dict()["layer"]) == 3, "lines, labels and exactly one annotation")
chart_en

# %% [markdown]
# ## 5 · The Arabic version, same numbers (6')
#
# ✏️ **Exercise** · The block and arm names are translated for you. Translate the title, the subtitle, the axis
# title and the annotation. Keep **Western digits** and every number unchanged. The title states the same finding
# in Arabic, and is aligned to the right (`anchor="end"` in `alt.Title`).
#
# The quickest way: copy the code of your steps 3 and 4 into this function, draw from the table `t` instead of
# `d`, and change only the words.
#
# Two traps of right-to-left text: a range written "9-12" is displayed as "12-9", so write "9 إلى 12"; and a "%"
# after a number moves to its other side. Keep the unit in the axis title and the labels as bare numbers.

# %%
def arabic_version(d: pd.DataFrame) -> alt.LayerChart:
    # given: the same table with the block and arm names in Arabic, and the order of the blocks
    blocks_ar = {"Weeks 1-4": "الأسابيع 1 إلى 4", "Weeks 5-8": "الأسابيع 5 إلى 8", "Weeks 9-12": "الأسابيع 9 إلى 12"}
    arms_ar = {"With a reminder": "مع تذكير", "No reminder": "بلا تذكير"}
    t = d.assign(block=d.block.map(blocks_ar), arm=d.arm.map(arms_ar))
    order = list(blocks_ar.values())
    # BEGIN SOLUTION
    colour = alt.Color("arm:N", scale=alt.Scale(domain=["مع تذكير", "بلا تذكير"], range=[REMIND, NONE]), legend=None)
    x = alt.X("block:N", sort=order, title=None, axis=alt.Axis(labelAngle=0))
    y = alt.Y("rate:Q", title="المواعيد الفائتة (%)", scale=alt.Scale(domain=[0, 22]))
    lines = alt.Chart(t).mark_line(point=True, strokeWidth=3).encode(x=x, y=y, color=colour)
    last = t[t.block == order[-1]].assign(label=lambda z: z.arm + " " + z.rate.astype(str))
    labels = alt.Chart(last).mark_text(align="left", dx=8, fontSize=13, fontWeight="bold").encode(
        x=x, y=y, text="label:N", color=colour)
    note = alt.Chart(pd.DataFrame({"block": [order[-1]], "rate": [float(t[t.block == order[-1]].rate.max())],
                                   "t": [f"الفرق {gap.iloc[-1]} نقطة: يُراجع شهريًا بعد التعميم"]})).mark_text(
        align="right", dx=-10, dy=-30, fontSize=12, color="#D9534F").encode(x=x, y="rate:Q", text="t:N")
    return alt.layer(lines, labels, note).properties(
        title=alt.Title(f"خفّضت الرسائل التذكيرية المواعيد الفائتة في كل فترة، لكن الفرق تقلّص إلى {gap.iloc[-1]} نقطة في الأسابيع من 9 إلى 12",
                        subtitle="نسبة المواعيد الفائتة لكل أربعة أسابيع. تجربة عشوائية على 5,012 موعدًا",
                        anchor="end"),
        width=440, height=240)
    # END SOLUTION


# %%
def numbers_of(chart) -> list[float]:
    spec = chart.to_dict()
    vals = []
    for ds in spec.get("datasets", {}).values():
        vals += [round(r["rate"], 1) for r in ds if "rate" in r and "t" not in r and "label" not in r]
    return sorted(vals)


try:
    chart_ar = arabic_version(d)
except NotImplementedError:
    chart_ar = None
if chart_ar is not None:
    a = U.chart_audit(chart_ar)
    print(a["title"])
    U.check(U.has_arabic(a["title"]), "the Arabic title is in Arabic")
    U.check(not re.search(r"[٠-٩]", str(chart_ar.to_dict())), "Western digits throughout")
    U.check(numbers_of(chart_ar) == numbers_of(chart_en), "the same numbers in both versions")
    U.check(chart_ar.to_dict()["title"].get("anchor") == "end", "the title is aligned to the right")
chart_ar

# %% [markdown]
# ## 6 · Save both and compare side by side (2')
#
# Open `out/charts/pilot_en.html` and `out/charts/pilot_ar.html` next to each other. Does a reader of either one
# get the same message from the same numbers?

# %%
if chart_en is not None:
    U.save_chart(chart_en, "pilot_en")
if chart_ar is not None:
    U.save_chart(chart_ar, "pilot_ar")

# %% [markdown]
# ## ✱ Stretch · One bilingual chart for print
#
# A printed memo may need one chart readable in both languages. Put the Arabic title above the English one, keep
# one set of numbers, and label the lines in both languages. What did you have to drop to make it fit?

# %% [markdown]
# ## Checkpoint
#
# 1. Why label the lines directly instead of keeping the legend?
#    <details><summary>Answer</summary>The reader's eye stays on the data. A legend makes them match colours,
#    which costs attention and fails for readers who do not tell the colours apart.</details>
# 2. The Arabic version shows "18.0" where the English shows "17.9". What happened?
#    <details><summary>Answer</summary>Someone retyped or re-rounded a number. Both versions must come from the
#    same table; only the words change.</details>
# 3. Why only one annotation?
#    <details><summary>Answer</summary>An annotation says "this is the point". Two annotations make the reader
#    choose.</details>
#
# **Carry forward.** `out/charts/pilot_en.html` and `pilot_ar.html`. Lab 2.3 starts from `data/pilot.csv`.
