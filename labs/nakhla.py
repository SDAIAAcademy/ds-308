"""Helpers shared by every lab of Data Storytelling and Decision Briefings (DS-308).

The case: Al-Nakhla Health Cluster, a fictional regional health provider, its 2025 outpatient
appointments and a randomised text-reminder pilot. All data is synthetic (prepare_data.py).

    import nakhla as U
    df = U.csv("pilot")            # a DataFrame from data/pilot.csv
    U.check(cond, "what is true")  # prints a tick, or stops with what went wrong
    U.tutor(draft, "what to look at")   # AI-tutor feedback from a free hosted model, or a stand-in
"""

from __future__ import annotations

import json
import math
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
OUT = LABS / "out"
QUICK = os.getenv("NAKHLA_QUICK", "0") == "1"


def _load_env():
    env = LABS / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))
    try:  # Colab: the Secrets panel
        from google.colab import userdata  # type: ignore
        os.environ.setdefault("OPENROUTER_API_KEY", userdata.get("OPENROUTER_API_KEY") or "")
    except Exception:
        pass


_load_env()


# ------------------------------------------------------------------ data
def pick(full, quick):
    """The small value in quick mode (NAKHLA_QUICK=1), the full one otherwise."""
    return quick if QUICK else full


def csv(name: str) -> pd.DataFrame:
    return pd.read_csv(DATA / f"{name}.csv", keep_default_na=False)


def js(name: str):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def text(name: str) -> str:
    return (DATA / name).read_text(encoding="utf-8")


def findings() -> dict[str, str]:
    return {f["id"]: f["text"] for f in js("findings")}


def ledger() -> pd.DataFrame:
    """Every number the analysis approved for use, with its unit and its source."""
    led = csv("ledger")
    led["value"] = led["value"].astype(float)
    return led


def reference(name: str):
    """A reference result, so later cells run when an exercise is not done yet."""
    return json.loads((DATA / "reference" / f"{name}.json").read_text(encoding="utf-8"))


def save(name: str, content: str) -> Path:
    OUT.mkdir(exist_ok=True)
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8", newline="\n")
    print("saved", p.relative_to(LABS).as_posix())
    return p


def check(cond: bool, what: str):
    if not cond:
        raise AssertionError("not yet: " + what)
    print("✅", what)


# ------------------------------------------------------------------ the analysis, recomputed
def miss_rate(df: pd.DataFrame) -> float:
    """Share of booked appointments missed (no-show), in percent."""
    return 100 * (df["status"] == "no_show").mean()


def pilot_effect(df: pd.DataFrame) -> dict:
    """Control minus reminder miss rate, in percentage points, with a normal 95% interval."""
    c, t = df[df.arm == "control"], df[df.arm == "reminder"]
    pc, pt = miss_rate(c) / 100, miss_rate(t) / 100
    se = math.sqrt(pc * (1 - pc) / len(c) + pt * (1 - pt) / len(t))
    d = pc - pt
    return {"control": 100 * pc, "reminder": 100 * pt, "diff": 100 * d,
            "lo": 100 * (d - 1.96 * se), "hi": 100 * (d + 1.96 * se), "n": len(df)}


def bootstrap_effect(df: pd.DataFrame, reps: int, seed: int = 8) -> tuple[float, float]:
    """A percentile bootstrap interval of the pilot effect, resampling within each arm."""
    rng = np.random.default_rng(seed)
    c = (df[df.arm == "control"].status == "no_show").to_numpy()
    t = (df[df.arm == "reminder"].status == "no_show").to_numpy()
    diffs = [c[rng.integers(0, len(c), len(c))].mean() - t[rng.integers(0, len(t), len(t))].mean() for _ in range(reps)]
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    return 100 * lo, 100 * hi


def cost_per_visit(effect_pp: float, mobile_share: float | None = None) -> float:
    """SAR per extra attended visit, cluster-wide, if reminders cut misses by effect_pp points."""
    c = js("costs")
    if mobile_share is None:
        mobile_share = 1 - ledger().set_index("name").loc["nomobile_share", "value"] / 100
    reminders = c["annual_appointments"] * mobile_share
    total = c["platform_fee_sar_per_year"] + c["sms_cost_sar"] * reminders * c["messages_per_appointment"]
    return total / (effect_pp / 100 * reminders) if effect_pp > 0 else float("inf")


# ------------------------------------------------------------------ text
def words(s: str) -> int:
    return len(re.findall(r"[\w'%.,-]+", s))


def sentences(s: str) -> list[str]:
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x.strip()]


ARABIC = re.compile(r"[؀-ۿ]")


def has_arabic(s: str) -> bool:
    return bool(ARABIC.search(s))


_NUM = re.compile(
    r"(?P<sar>SAR\s*)?(?<![A-Za-z0-9_.])(?P<num>-?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)(?P<rest>(?:\s*(?:%|percentage points|points|pp|million|"
    r"appointments|visits|weeks?|days|minutes|in 100|in every 100|out of 100))?)",
    re.IGNORECASE)


def numbers_in(s: str) -> list[dict]:
    """Every number in a text, with the unit written next to it: %, points, SAR, appointments..."""
    out = []
    for m in _NUM.finditer(s):
        raw = m.group(0).strip()
        v = float(m.group("num").replace(",", ""))
        rest = (m.group("rest") or "").strip().lower()
        unit = ""
        if m.group("sar"):
            unit = "SAR"
        elif rest in ("%",):
            unit = "%"
        elif rest in ("percentage points", "points", "pp"):
            unit = "points"
        elif rest in ("in 100", "in every 100", "out of 100"):
            unit = "in 100"
        elif rest.startswith("week"):
            unit = "weeks"
        elif rest in ("appointments", "visits", "days", "minutes"):
            unit = rest
        if "million" in rest:
            v *= 1_000_000
        out.append({"raw": raw, "value": v, "unit": unit})
    return out


def in_ledger(value: float, unit: str) -> list[str]:
    """Names of ledger entries with this value (and unit, when the unit is known). Rates match to 0.05."""
    led = ledger()
    tol = 0.051 if unit in ("%", "points") else 0.5
    hit = led[(led.value - value).abs() <= tol]
    if unit in ("%", "points", "SAR", "weeks", "days"):
        hit = hit[hit.unit == unit]
    return hit.name.tolist()


def untraced(s: str) -> list[str]:
    """Numbers in a text that the ledger does not hold (years, list numbers and 'in every 100' aside)."""
    bad = []
    for n in numbers_in(s):
        if not n["unit"] and (2000 <= n["value"] <= 2099 or n["value"] in (1, 2, 3, 4, 5, 6, 100, 1000)):
            continue
        if not in_ledger(n["value"], n["unit"]):
            bad.append(n["raw"])
    return bad


def speaking_minutes(s: str, words_per_minute: float) -> float:
    return words(s) / words_per_minute


# ------------------------------------------------------------------ charts (Vega-Altair)
def exploratory(name: str):
    """One of the three exploratory charts the analysts left: the 'before' of Lab 2.1."""
    import altair as alt
    base = csv("appointments_2025")
    if name == "lead":
        bands = pd.cut(base.lead_days, [0, 6, 14, 30, 999],
                       labels=["under 7 days", "7 to 14 days", "15 to 30 days", "over 30 days"])
        d = base.assign(lead_band=bands.astype(str)).groupby("lead_band").apply(
            miss_rate, include_groups=False).rename("no_show_rate").reset_index()
        return alt.Chart(d, title="no_show_rate by lead_band").mark_bar().encode(
            x="lead_band:N", y="no_show_rate:Q", color="lead_band:N")
    if name == "monthly":
        d = base.groupby(["month", "clinic"]).apply(miss_rate, include_groups=False).rename("rate").reset_index()
        return alt.Chart(d, title="rate by month, clinic").mark_line(point=True).encode(
            x="month:N", y="rate:Q", color="clinic:N")
    if name == "mobile":
        d = base.groupby(["age_band", "has_mobile"]).size().rename("n").reset_index()
        return alt.Chart(d, title="has_mobile x age_band").mark_bar().encode(
            x="age_band:N", y="n:Q", color="has_mobile:N", xOffset="has_mobile:N")
    raise KeyError(name)


def chart_audit(chart) -> dict:
    """What a reader meets in a chart: its title, whether it has a legend, gridlines, how many colours."""
    spec = chart.to_dict()
    t = spec.get("title", "")
    title = t.get("text", "") if isinstance(t, dict) else t
    title = " ".join(title) if isinstance(title, list) else title
    sub = t.get("subtitle", "") if isinstance(t, dict) else ""
    sub = " ".join(sub) if isinstance(sub, list) else sub
    enc_all = [spec.get("encoding", {})] + [l.get("encoding", {}) for l in spec.get("layer", [])]
    colour = [e.get("color") for e in enc_all if e.get("color")]
    legend = any(c.get("legend", {}) is not None and "field" in c for c in colour)
    cfg = spec.get("config", {})
    grid = cfg.get("axis", {}).get("grid", True)
    ranges = [c.get("scale", {}).get("range") for c in colour if isinstance(c.get("scale", {}), dict)]
    n_colours = max([len(r) for r in ranges if r] + [1 if not colour else 0, 1])
    if colour and not any(ranges) and any("field" in c for c in colour):
        n_colours = 10
    axis_titles = []
    for e in enc_all:
        for ch in ("x", "y"):
            if ch in e:
                at = e[ch].get("title", e[ch].get("field", ""))
                axis_titles.append(at if at is not None else "")
    return {"title": title, "subtitle": sub, "legend": legend, "gridlines": grid, "colours": n_colours,
            "snake_case": any("_" in str(a) for a in axis_titles) or "_" in title}


def save_chart(chart, name: str) -> Path:
    OUT.mkdir(exist_ok=True)
    (OUT / "charts").mkdir(exist_ok=True)
    p = OUT / "charts" / f"{name}.html"
    chart.save(str(p))
    (OUT / "charts" / f"{name}.vl.json").write_text(json.dumps(chart.to_dict(), ensure_ascii=False, indent=1),
                                                   encoding="utf-8")
    print("saved", p.relative_to(LABS).as_posix())
    return p


# ------------------------------------------------------------------ the AI tutor
OPENROUTER = "https://openrouter.ai/api/v1/chat/completions"
# Free models change every few weeks: pick another from openrouter.ai/models?max_price=0 and set TUTOR_MODEL.
MODEL = os.getenv("TUTOR_MODEL", "google/gemma-4-31b-it:free")
FALLBACKS = [m for m in os.getenv("TUTOR_FALLBACKS", "google/gemma-4-26b-a4b-it:free,"
                                  "nvidia/nemotron-3.5-lightning:free").split(",") if m]
TUTOR_RULES = ("You are a tutor for analysts learning to brief decision makers. Give at most five short bullet "
               "points of feedback on the draft. Do not rewrite it. Never add a number that is not in the draft.")


def _standin(draft: str, focus: str, why: str = "no model key is set") -> str:
    notes = []
    lines = [l for l in draft.splitlines() if l.strip()]
    first = sentences(lines[0])[0] if lines and sentences(lines[0]) else ""
    if words(first) > 30:
        notes.append(f"Your first sentence has {words(first)} words: can the answer come in fewer?")
    if not any(n["unit"] for n in numbers_in(draft)):
        notes.append("No number with a unit: which one figure would the reader remember?")
    jargon = [w for w in ("statistically significant", "p-value", "confidence interval", "regression", "pp")
              if re.search(r"\b" + re.escape(w) + r"\b", draft.lower())]
    if jargon:
        notes.append("Words a non-specialist may not read as you mean: " + ", ".join(jargon))
    if not notes:
        notes.append("Clear on the checks this stand-in can run. Ask a peer the question in the focus line.")
    return f"[stand-in tutor ({why}): rule checks, not a model's reading]\n- " + "\n- ".join(notes) + \
        f"\nFocus you asked for: {focus}"


def tutor(draft: str, focus: str, timeout: int = 60) -> str:
    """AI-tutor feedback on a draft: a free hosted model when OPENROUTER_API_KEY is set, a rule-based stand-in
    otherwise or when the free model is busy. The feedback is advice; you decide."""
    key = os.getenv("OPENROUTER_API_KEY", "")
    if not key:
        return _standin(draft, focus)
    body = {"model": MODEL, "models": [MODEL] + [m for m in FALLBACKS if m != MODEL],
            "messages": [{"role": "system", "content": TUTOR_RULES},
                         {"role": "user", "content": f"Focus: {focus}\n\nDraft:\n{draft}"}]}
    req = urllib.request.Request(OPENROUTER, data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read())["choices"][0]["message"]["content"]
    except (urllib.error.URLError, KeyError, TimeoutError) as e:
        return _standin(draft, focus, f"the free model did not answer: {e.__class__.__name__}")


def draft_with_model(prompt: str, timeout: int = 90) -> str:
    """Ask the free hosted model to draft a text (Lab 3.2 stretch). Without a key: the supplied draft."""
    key = os.getenv("OPENROUTER_API_KEY", "")
    if key:
        body = {"model": MODEL, "models": [MODEL] + FALLBACKS, "messages": [{"role": "user", "content": prompt}]}
        req = urllib.request.Request(OPENROUTER, data=json.dumps(body).encode(), method="POST",
                                     headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())["choices"][0]["message"]["content"]
        except (urllib.error.URLError, KeyError, TimeoutError):
            pass
    print("[no model answer: using the supplied draft data/raqim_summary.md]")
    return text("raqim_summary.md")
