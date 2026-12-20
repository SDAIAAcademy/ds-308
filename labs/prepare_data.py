# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write the synthetic case of a regional public health cluster (the case organisation) into labs/data/.

    cd labs
    uv run prepare_data.py

Standard library only, fixed seed: the same bytes on every run. Everything is synthetic:
no real patient, clinic or price. The findings, the number ledger, the assistant-drafted
summary and the reference answers are all computed from the generated rows, so they agree
with what a participant computes in the labs.
"""

from __future__ import annotations

import csv
import json
import math
import random
from pathlib import Path

SEED = 569
HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
REF = DATA / "reference"

CLINICS = ["Cardiology", "Diabetes and Endocrine", "Ophthalmology", "Orthopaedics", "Paediatrics", "Dermatology"]
CLINIC_WEIGHT = [0.20, 0.22, 0.17, 0.17, 0.18, 0.06]
DISTRICTS = ["D-05", "D-06", "D-04", "D-07", "D-02", "D-01", "D-03"]
AGE_BANDS = ["0-17", "18-39", "40-59", "60-74", "75+"]
AGE_WEIGHT = [0.17, 0.27, 0.28, 0.18, 0.10]
AGE_SHIFT = {"0-17": 0.00, "18-39": 0.03, "40-59": -0.01, "60-74": -0.02, "75+": 0.02}
NO_MOBILE = {"0-17": 0.05, "18-39": 0.03, "40-59": 0.06, "60-74": 0.20, "75+": 0.52}
WEEKDAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
MONTHS = [f"2025-{m:02d}" for m in range(1, 13)]
SEASON = {"2025-03": 0.012, "2025-04": 0.010, "2025-07": 0.014, "2025-08": 0.016, "2025-12": -0.008}


def lead_band(days: int) -> str:
    if days < 7:
        return "under 7 days"
    if days <= 14:
        return "7 to 14 days"
    if days <= 30:
        return "15 to 30 days"
    return "over 30 days"


LEAD_BANDS = ["under 7 days", "7 to 14 days", "15 to 30 days", "over 30 days"]
LEAD_BASE = {"under 7 days": 0.105, "7 to 14 days": 0.165, "15 to 30 days": 0.205, "over 30 days": 0.265}


def draw_lead(rng: random.Random) -> int:
    r = rng.random()
    if r < 0.24:
        return rng.randint(1, 6)
    if r < 0.50:
        return rng.randint(7, 14)
    if r < 0.78:
        return rng.randint(15, 30)
    return rng.randint(31, 75)


def p_no_show(age: str, lead: int, has_mobile: bool, month: str | None = None) -> float:
    p = LEAD_BASE[lead_band(lead)] + AGE_SHIFT[age] + (0.045 if not has_mobile else 0.0)
    if month:
        p += SEASON.get(month, 0.0)
    return min(max(p, 0.02), 0.6)


def pick(rng: random.Random, items, weights):
    return rng.choices(items, weights=weights, k=1)[0]


def wilson_free_diff(a_miss, a_n, b_miss, b_n):
    """Difference of two proportions (b minus a, in points) and its normal 95% interval."""
    pa, pb = a_miss / a_n, b_miss / b_n
    se = math.sqrt(pa * (1 - pa) / a_n + pb * (1 - pb) / b_n)
    d = pa - pb
    return 100 * d, 100 * (d - 1.96 * se), 100 * (d + 1.96 * se)


def write_csv(path: Path, rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def r1(x):
    return round(x + 1e-9, 1)


# --------------------------------------------------------------------------------------------
# 1. Baseline year: every outpatient appointment of 2025 in the six clinics
# --------------------------------------------------------------------------------------------
def baseline(rng: random.Random) -> list[dict]:
    rows = []
    n = 30_000
    for i in range(n):
        month = MONTHS[min(int(i / n * 12), 11)]
        age = pick(rng, AGE_BANDS, AGE_WEIGHT)
        has_mobile = rng.random() > NO_MOBILE[age]
        lead = draw_lead(rng)
        clinic = pick(rng, CLINICS, CLINIC_WEIGHT)
        status = "no_show" if rng.random() < p_no_show(age, lead, has_mobile, month) else "attended"
        rows.append({
            "appt_id": f"B{i + 1:05d}", "month": month, "clinic": clinic, "district": rng.choice(DISTRICTS),
            "age_band": age, "has_mobile": "yes" if has_mobile else "no", "lead_days": lead, "status": status,
        })
    return rows


# --------------------------------------------------------------------------------------------
# 2. The text-reminder pilot: 12 weeks, appointments with a registered mobile, randomised
# --------------------------------------------------------------------------------------------
REL_CUT = {1: 0.27, 2: 0.27, 3: 0.27, 4: 0.27, 5: 0.21, 6: 0.21, 7: 0.21, 8: 0.21, 9: 0.12, 10: 0.12, 11: 0.12, 12: 0.12}


def pilot(rng: random.Random) -> list[dict]:
    rows = []
    n = 5_012
    for i in range(n):
        week = 1 + i * 12 // n
        age = pick(rng, AGE_BANDS, AGE_WEIGHT)
        lead = draw_lead(rng)
        clinic = pick(rng, CLINICS, CLINIC_WEIGHT)
        arm = "reminder" if rng.random() < 0.5 else "control"
        district = "D-08" if i % 716 == 300 else rng.choice(DISTRICTS)
        weekday = rng.choice(WEEKDAYS)
        p = p_no_show(age, lead, True)
        cut = REL_CUT[week] if clinic != "Dermatology" else 0.0
        replied, cancelled_ahead, refilled = "", "no", ""
        u = rng.random()
        if arm == "reminder":
            # replies come mostly from people who meant to come anyway (self-selection)
            would_miss = u < p * (1 - cut)
            replied = "yes" if rng.random() < (0.10 if would_miss else 0.52) else "no"
            if rng.random() < 0.062:
                cancelled_ahead = "yes"
            status = "cancelled" if cancelled_ahead == "yes" else ("no_show" if would_miss else "attended")
        else:
            if rng.random() < 0.020:
                cancelled_ahead = "yes"
            status = "cancelled" if cancelled_ahead == "yes" else ("no_show" if u < p else "attended")
        if cancelled_ahead == "yes":
            refilled = "yes" if rng.random() < 0.58 else "no"
        rows.append({
            "appt_id": f"P{i + 1:05d}", "week": week, "arm": arm, "clinic": clinic, "district": district,
            "age_band": age, "lead_days": lead, "reminder_weekday": weekday if arm == "reminder" else "",
            "replied_confirm": replied, "cancelled_ahead": cancelled_ahead, "slot_refilled": refilled, "status": status,
        })
    return rows


def miss_rate(rows):
    return sum(r["status"] == "no_show" for r in rows) / len(rows)


def effect(rows):
    c = [r for r in rows if r["arm"] == "control"]
    t = [r for r in rows if r["arm"] == "reminder"]
    d, lo, hi = wilson_free_diff(sum(r["status"] == "no_show" for r in c), len(c),
                                 sum(r["status"] == "no_show" for r in t), len(t))
    return {"control_rate": 100 * miss_rate(c), "reminder_rate": 100 * miss_rate(t), "diff": d, "lo": lo, "hi": hi,
            "n_control": len(c), "n_reminder": len(t)}


def served(r) -> bool:
    """A booked slot served a patient: the patient came, or the slot was cancelled ahead and given to someone else."""
    return r["status"] == "attended" or (r["status"] == "cancelled" and r["slot_refilled"] == "yes")


def arm_diff(rows, ok):
    """Reminder minus control share of rows where ok(row) holds, in points, with a normal 95% interval."""
    c = [r for r in rows if r["arm"] == "control"]
    t = [r for r in rows if r["arm"] == "reminder"]
    pc, pt = sum(map(ok, c)) / len(c), sum(map(ok, t)) / len(t)
    se = math.sqrt(pc * (1 - pc) / len(c) + pt * (1 - pt) / len(t))
    return {"control": 100 * pc, "reminder": 100 * pt, "diff": 100 * (pt - pc), "lo": 100 * (pt - pc - 1.96 * se),
            "hi": 100 * (pt - pc + 1.96 * se), "se": 100 * se, "n": len(rows)}


def normal_cdf(z: float) -> float:
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


COSTS = {
    "annual_appointments": 540_000,
    "platform_fee_sar_per_year": 640_000,
    "sms_cost_sar": 0.07,
    "messages_per_appointment": 1,
    "call_cost_sar": 4.5,
    "threshold_sar_per_extra_visit": 60,
    "note": "Synthetic figures agreed with the cluster's finance department for this exercise.",
}


def cost_per_visit(effect_pp: float, mobile_share: float) -> float:
    reminders = COSTS["annual_appointments"] * mobile_share
    total = COSTS["platform_fee_sar_per_year"] + COSTS["sms_cost_sar"] * reminders * COSTS["messages_per_appointment"]
    return total / (effect_pp / 100 * reminders)


def main():
    rng = random.Random(SEED)
    base = baseline(rng)
    pil = pilot(rng)
    write_csv(DATA / "appointments_2025.csv", base)
    write_csv(DATA / "pilot.csv", pil)

    # ---------------- numbers the findings and the ledger rest on ----------------
    n_base = len(base)
    base_rate = 100 * miss_rate(base)
    by_lead = {b: 100 * miss_rate([r for r in base if lead_band(int(r["lead_days"])) == b]) for b in LEAD_BANDS}
    nomob = [r for r in base if r["has_mobile"] == "no"]
    mob = [r for r in base if r["has_mobile"] == "yes"]
    mobile_share = len(mob) / n_base
    old = [r for r in base if r["age_band"] in ("60-74", "75+")]
    old_nomob_share = 100 * sum(r["has_mobile"] == "no" for r in old) / len(old)
    e = effect(pil)
    derm = effect([r for r in pil if r["clinic"] == "Dermatology"])
    others = {c: effect([r for r in pil if r["clinic"] == c]) for c in CLINICS if c != "Dermatology"}
    early = effect([r for r in pil if r["week"] <= 4])
    late = effect([r for r in pil if r["week"] >= 9])
    # weekday fishing: each reminder weekday against the whole control arm
    ctrl = [r for r in pil if r["arm"] == "control"]
    wd = {}
    for d in WEEKDAYS:
        t = [r for r in pil if r["reminder_weekday"] == d]
        wd[d] = (100 * (miss_rate(ctrl) - miss_rate(t)), len(t))
    best_day = max(wd, key=lambda d: wd[d][0])
    rem = [r for r in pil if r["arm"] == "reminder"]
    replied = [r for r in rem if r["replied_confirm"] == "yes"]
    replied_rate = 100 * miss_rate(replied)
    canc_rem = 100 * sum(r["cancelled_ahead"] == "yes" for r in rem) / len(rem)
    canc_ctl = 100 * sum(r["cancelled_ahead"] == "yes" for r in ctrl) / len(ctrl)
    canc = [r for r in pil if r["cancelled_ahead"] == "yes"]
    refill = 100 * sum(r["slot_refilled"] == "yes" for r in canc) / len(canc)
    village = [r for r in pil if r["district"] == "D-08"]
    village_miss = sum(r["status"] == "no_show" for r in village)
    cpv = cost_per_visit(e["diff"], mobile_share)
    cpv_lo = cost_per_visit(e["hi"], mobile_share)
    cpv_hi = cost_per_visit(e["lo"], mobile_share)
    reminders_year = COSTS["annual_appointments"] * mobile_share
    total_cost = COSTS["platform_fee_sar_per_year"] + COSTS["sms_cost_sar"] * reminders_year
    breakeven = 100 * total_cost / (COSTS["threshold_sar_per_extra_visit"] * reminders_year)
    missed_year_six = round(n_base * base_rate / 100)
    # Day 3 Session 2: value against cost, and the committee's objective (slots that served a patient)
    pub_mobile = 1 - r1(100 * (1 - mobile_share)) / 100  # the published share, as the labs read it from the ledger
    pub_reminders = COSTS["annual_appointments"] * pub_mobile
    pub_cost = COSTS["platform_fee_sar_per_year"] + COSTS["sms_cost_sar"] * pub_reminders
    pub_breakeven = 100 * pub_cost / (COSTS["threshold_sar_per_extra_visit"] * pub_reminders)
    slots = arm_diff(pil, served)
    own = arm_diff(pil, lambda r: r["status"] == "attended")
    far = arm_diff([r for r in pil if lead_band(int(r["lead_days"])) == "over 30 days"], lambda r: r["status"] != "no_show")
    far_share = sum(lead_band(int(r["lead_days"])) == "over 30 days" for r in base) / n_base
    far_reminders = pub_reminders * far_share
    far_cost = COSTS["platform_fee_sar_per_year"] + COSTS["sms_cost_sar"] * far_reminders
    net_value = COSTS["threshold_sar_per_extra_visit"] * slots["diff"] / 100 * pub_reminders - pub_cost
    canc_diff = (sum(r["status"] == "cancelled" for r in rem) / len(rem)
                 - sum(r["status"] == "cancelled" for r in ctrl) / len(ctrl))

    N = {
        "baseline_n": n_base, "baseline_rate": r1(base_rate), "missed_slots_2025": missed_year_six,
        "lead_under7": r1(by_lead["under 7 days"]), "lead_over30": r1(by_lead["over 30 days"]),
        "nomobile_share": r1(100 * (1 - mobile_share)), "nomobile_rate": r1(100 * miss_rate(nomob)),
        "mobile_rate": r1(100 * miss_rate(mob)), "old_nomobile_share": r1(old_nomob_share),
        "pilot_n": len(pil), "control_rate": r1(e["control_rate"]), "reminder_rate": r1(e["reminder_rate"]),
        "effect_pp": r1(e["diff"]), "effect_lo": r1(e["lo"]), "effect_hi": r1(e["hi"]),
        "derm_n": derm["n_control"] + derm["n_reminder"], "derm_pp": r1(derm["diff"]),
        "derm_lo": r1(derm["lo"]), "derm_hi": r1(derm["hi"]),
        "others_min": r1(min(v["diff"] for v in others.values())), "others_max": r1(max(v["diff"] for v in others.values())),
        "early_pp": r1(early["diff"]), "late_pp": r1(late["diff"]), "late_lo": r1(late["lo"]), "late_hi": r1(late["hi"]),
        "best_day": best_day, "best_day_pp": r1(wd[best_day][0]), "best_day_n": wd[best_day][1],
        "replied_rate": r1(replied_rate), "replied_share": r1(100 * len(replied) / len(rem)),
        "cancel_reminder": r1(canc_rem), "cancel_control": r1(canc_ctl), "refill_pct": round(refill),
        "village_n": len(village), "village_miss": village_miss,
        "cost_per_visit": round(cpv), "cost_per_visit_lo": round(cpv_lo), "cost_per_visit_hi": round(cpv_hi),
        "breakeven_pp": r1(breakeven),
        # from the published (one-decimal) mobile share, as Lab 2.4 recomputes it from the ledger
        "total_cost": round(COSTS["platform_fee_sar_per_year"] + COSTS["sms_cost_sar"]
                            * COSTS["annual_appointments"] * (1 - r1(100 * (1 - mobile_share)) / 100)), "reminders_year": round(reminders_year),
        "extra_visits_year": round(e["diff"] / 100 * reminders_year),
        "cost_per_visit_late": round(cost_per_visit(late["diff"], mobile_share)),
        "call_fallback_cost": round(COSTS["annual_appointments"] * (1 - mobile_share) * COSTS["call_cost_sar"]),
        "lobby_wait_min": 34, "survey_pct": 81, "survey_n": 420, "survey_response": 9, "model_auc": 0.71,
        # Day 3 Session 2
        "slots_control": r1(slots["control"]), "slots_reminder": r1(slots["reminder"]), "slot_pp": r1(slots["diff"]),
        "slot_lo": r1(slots["lo"]), "slot_hi": r1(slots["hi"]),
        "own_control": r1(own["control"]), "own_reminder": r1(own["reminder"]), "own_pp": r1(own["diff"]),
        "cancel_diff_pp": r1(100 * canc_diff),
        "cost_per_slot": round(pub_cost / (slots["diff"] / 100 * pub_reminders)),
        "cost_per_slot_lo_end": round(pub_cost / (slots["lo"] / 100 * pub_reminders)),
        "net_value_year": int(round(net_value, -3)),
        "shortfall_pct": round(100 * normal_cdf((pub_breakeven - slots["diff"]) / slots["se"])),
        "miss_shortfall_pct": round(100 * normal_cdf((pub_breakeven - e["diff"]) / (100 * math.sqrt(
            (e["control_rate"] / 100) * (1 - e["control_rate"] / 100) / e["n_control"]
            + (e["reminder_rate"] / 100) * (1 - e["reminder_rate"] / 100) / e["n_reminder"])))),
        "far_pp": r1(far["diff"]), "far_lo": r1(far["lo"]), "far_hi": r1(far["hi"]), "far_n": far["n"],
        "far_share": r1(100 * far_share), "far_cost_per_visit": round(far_cost / (far["diff"] / 100 * far_reminders)),
        "derm_breakeven_pp": round(100 * COSTS["sms_cost_sar"] / COSTS["threshold_sar_per_extra_visit"], 2),
        "slot_pp_refill90": r1(own["diff"] + 0.9 * 100 * canc_diff),
    }

    assert 18 <= N["shortfall_pct"] <= 24, "the slides and the memo say about 1 in 5"

    findings = [
        ("F01", "In the 12-week pilot, a text reminder two days before the appointment cut missed appointments from "
                f"{N['control_rate']}% to {N['reminder_rate']}%: {N['effect_pp']} percentage points fewer "
                f"(95% interval {N['effect_lo']} to {N['effect_hi']}), over {N['pilot_n']:,} randomised appointments.",
         "claim", "The direct test of the option on the table, randomised, with an interval."),
        ("F02", f"At the pilot's effect, reminders for the whole cluster would cost about SAR {N['cost_per_visit']} per extra "
                f"attended visit (SAR {N['cost_per_visit_lo']} to {N['cost_per_visit_hi']} across the interval), against "
                f"finance's ceiling of SAR {COSTS['threshold_sar_per_extra_visit']}.",
         "claim", "Answers the finance criterion of the decision."),
        ("F03", f"The effect held in five of six clinics ({N['others_min']} to {N['others_max']} points); in Dermatology it was "
                f"{N['derm_pp']} points ({N['derm_n']} appointments, interval {N['derm_lo']} to {N['derm_hi']}).",
         "context", "A small subgroup with a wide interval: report it as context, do not build a claim or an exclusion on it."),
        ("F04", f"Missed appointments rise with booking lead time: {N['lead_under7']}% for appointments booked under 7 days "
                f"ahead, {N['lead_over30']}% for those booked over 30 days ahead (2025).",
         "context", "Explains where the problem sits and supports targeting as an alternative; not the recommendation itself."),
        ("F05", f"{N['nomobile_share']}% of 2025 appointments had no registered mobile number; these patients missed "
                f"{N['nomobile_rate']}% of appointments, and {N['old_nomobile_share']}% of appointments for patients aged 60 "
                "or over had no mobile. The pilot could not include them.",
         "claim", "Names who the recommendation could leave behind: it changes the recommendation (a call fallback)."),
        ("F06", f"Reminders sent on a {N['best_day']} cut missed appointments by {N['best_day_pp']} points "
                f"({N['best_day_n']} appointments).",
         "discard", "The best of seven weekdays, picked after the fact: a multiple-comparisons artefact."),
        ("F07", f"Patients who replied 'confirm' to the reminder missed only {N['replied_rate']}% of appointments.",
         "discard", "Self-selection: people who reply were coming anyway. Not an effect of replying."),
        ("F08", f"The average wait in the clinic lobby was {N['lobby_wait_min']} minutes (2025 patient-flow audit).",
         "discard", "True and important, but it belongs to another decision."),
        ("F09", f"In district D-08, a small village, {N['village_miss']} of {N['village_n']} pilot appointments were missed.",
         "discard", "A small cell: too few to mean anything, and small enough to identify patients. Suppress it."),
        ("F10", f"The effect was {N['early_pp']} points in weeks 1 to 4 and {N['late_pp']} points in weeks 9 to 12 "
                f"(interval {N['late_lo']} to {N['late_hi']}).",
         "context", "May be novelty fading or noise: it decides what to monitor after rollout."),
        ("F11", f"In 2025 the six clinics recorded {N['baseline_n']:,} appointments and {N['missed_slots_2025']:,} were missed "
                f"({N['baseline_rate']}%).",
         "claim", "Sizes the problem the decision is about."),
        ("F12", f"In a patient survey, {N['survey_pct']}% said they would like reminders ({N['survey_n']} answers, "
                f"{N['survey_response']}% response rate).",
         "context", "Supportive but weak: a 9% response rate. Mention at most, never as evidence of effect."),
        ("F13", f"Reminded patients cancelled ahead {N['cancel_reminder']}% of the time against {N['cancel_control']}% without a "
                f"reminder; {N['refill_pct']}% of slots cancelled ahead were given to another patient.",
         "claim", "Freed slots are reused: part of the capacity case."),
        ("F14", f"An intern's model predicts who will miss an appointment (area under the curve {N['model_auc']}).",
         "discard", "Not tested in the pilot and not one of the options: a different, later decision."),
    ]
    write_json(DATA / "findings.json", [{"id": i, "text": t} for i, t, _, _ in findings])
    write_json(REF / "sort_key.json", {i: {"bucket": b, "reason": why} for i, _, b, why in findings})
    write_json(DATA / "costs.json", COSTS)

    # ---------------- the number ledger: every approved number and where it comes from ----------
    ledger = [
        ("baseline_appointments", N["baseline_n"], "appointments", "F11; appointments_2025.csv"),
        ("baseline_missed", N["missed_slots_2025"], "appointments", "F11"),
        ("baseline_rate", N["baseline_rate"], "%", "F11"),
        ("lead_under7_rate", N["lead_under7"], "%", "F04"),
        ("lead_over30_rate", N["lead_over30"], "%", "F04"),
        ("nomobile_share", N["nomobile_share"], "%", "F05"),
        ("nomobile_rate", N["nomobile_rate"], "%", "F05"),
        ("old_nomobile_share", N["old_nomobile_share"], "%", "F05"),
        ("pilot_appointments", N["pilot_n"], "appointments", "F01; pilot.csv"),
        ("pilot_weeks", 12, "weeks", "F01"),
        ("control_rate", N["control_rate"], "%", "F01"),
        ("reminder_rate", N["reminder_rate"], "%", "F01"),
        ("effect_pp", N["effect_pp"], "points", "F01"),
        ("effect_lo", N["effect_lo"], "points", "F01"),
        ("effect_hi", N["effect_hi"], "points", "F01"),
        ("cost_per_visit", N["cost_per_visit"], "SAR", "F02; costs.json"),
        ("cost_per_visit_lo", N["cost_per_visit_lo"], "SAR", "F02"),
        ("cost_per_visit_hi", N["cost_per_visit_hi"], "SAR", "F02"),
        ("cost_threshold", COSTS["threshold_sar_per_extra_visit"], "SAR", "costs.json"),
        ("annual_cost", N["total_cost"], "SAR", "costs.json; computed"),
        ("extra_visits_year", N["extra_visits_year"], "visits", "F01 x costs.json; computed"),
        ("breakeven_pp", N["breakeven_pp"], "points", "costs.json; computed"),
        ("early_effect_pp", N["early_pp"], "points", "F10"),
        ("late_effect_pp", N["late_pp"], "points", "F10"),
        ("cancel_reminder", N["cancel_reminder"], "%", "F13"),
        ("cancel_control", N["cancel_control"], "%", "F13"),
        ("refill_pct", N["refill_pct"], "%", "F13"),
        ("derm_effect_pp", N["derm_pp"], "points", "F03"),
        ("lead_short_days", 7, "days", "F04"),
        ("lead_long_days", 30, "days", "F04"),
        ("relative_reduction", round(100 * N["effect_pp"] / N["control_rate"]), "%", "F01; computed"),
        ("annual_appointments", COSTS["annual_appointments"], "appointments", "costs.json"),
        ("platform_fee", COSTS["platform_fee_sar_per_year"], "SAR", "costs.json"),
        ("replied_rate", N["replied_rate"], "%", "F07 (discarded)"),
        ("cost_per_visit_late", N["cost_per_visit_late"], "SAR", "F10 x costs.json; computed"),
        ("call_fallback_cost", N["call_fallback_cost"], "SAR", "F05 x costs.json; computed"),
        ("derm_appointments", N["derm_n"], "appointments", "F03"),
        ("control_per100", round(e["control_rate"]), "in 100", "F01; computed"),
        ("reminder_per100", round(e["reminder_rate"]), "in 100", "F01; computed"),
        ("fewer_per100", round(e["diff"]), "in 100", "F01; computed"),
        ("fewer_per100_lo", round(e["lo"]), "in 100", "F01; computed"),
        ("fewer_per100_hi", round(e["hi"]), "in 100", "F01; computed"),
        ("slots_control", N["slots_control"], "%", "F01, F13; pilot.csv; computed"),
        ("slots_reminder", N["slots_reminder"], "%", "F01, F13; pilot.csv; computed"),
        ("slot_effect_pp", N["slot_pp"], "points", "F01, F13; computed"),
        ("slot_effect_lo", N["slot_lo"], "points", "F01, F13; computed"),
        ("slot_effect_hi", N["slot_hi"], "points", "F01, F13; computed"),
        ("cost_per_slot", N["cost_per_slot"], "SAR", "slot_effect_pp x costs.json; computed"),
        ("net_value_year", N["net_value_year"], "SAR", "slot_effect_pp x costs.json; computed"),
        ("shortfall_pct", N["shortfall_pct"], "%", "slot_effect_pp, breakeven_pp; computed"),
        ("far_effect_pp", N["far_pp"], "points", "pilot.csv, booked over 30 days; computed"),
        ("far_cost_per_visit", N["far_cost_per_visit"], "SAR", "far_effect_pp x costs.json; computed"),
    ]
    write_csv(DATA / "ledger.csv", [{"name": a, "value": b, "unit": c, "source": d} for a, b, c, d in ledger])

    # ---------------- the stakeholder request and the four stakeholders ----------------
    (DATA / "request.md").write_text(
        "From: Chief Executive, regional health cluster\n"
        "To: Analytics\n"
        "Subject: the reminder pilot\n\n"
        "The analyst,\n\n"
        "The executive committee meets in three weeks. The operations director wants to buy the text-reminder platform for every "
        "clinic, the finance director says the money is not in this year's budget unless it pays for itself, and the patient experience lead has "
        "concerns about older patients. Did the pilot work? I need something I can decide on, not the whole "
        "analysis. Two pages at most, and ten minutes on the agenda.\n\n"
        "The chief executive\n", encoding="utf-8", newline="\n")
    stakeholders = [
        {"name": "Chief Executive", "role": "Chief Executive, the decision maker",
         "brief": "Chairs the executive committee. Knows that missed appointments are a problem, has not seen the pilot "
                  "numbers. Has ten minutes. Will be asked by the board why the cluster did not wait for a national platform."},
        {"name": "Operations Director", "role": "Director of Outpatient Operations",
         "brief": "Ran the pilot in the clinics and wants the platform everywhere. Knows the clinic schedules in detail. "
                  "Worries about the clerks' extra work and about slots freed at short notice going unused."},
        {"name": "Finance Director", "role": "Finance Director",
         "brief": "Holds the budget. Will approve only spending that costs less than SAR 60 per extra attended visit. "
                  "Will ask whether the platform fee is fixed, and whether the pilot effect will last."},
        {"name": "Patient Experience Lead", "role": "Patient Experience Lead",
         "brief": "Speaks for patients. Worries that older patients without a mobile are left out, that messages must be in "
                  "Arabic and English, and that phone numbers are personal data used for a new purpose."},
    ]
    write_json(DATA / "stakeholders.json", stakeholders)

    # ---------------- memo template (Lab 3.1) and practice challenges (Lab 3.4) ----------------
    (DATA / "memo_template.md").write_text(
        "# Decision memo: <the decision, as a question>\n\n"
        "To: <decision maker> · From: <you> · Decision needed by: <when>\n\n"
        "## 1. Recommendation\n<One paragraph. The answer first: what to do, by when, at what cost.>\n\n"
        "## 2. Evidence\n<Three supporting points, each one claim with its number and source.>\n\n"
        "## 3. Uncertainty\n<The range, in natural frequencies; the assumptions that matter.>\n\n"
        "## 4. Alternatives considered\n<Each option and why it was not chosen.>\n\n"
        "## 5. What we will monitor\n<The measure, the threshold that would trigger a review, who checks.>\n\n"
        "## 6. Limits and who could be harmed\n<What the analysis cannot say; who the recommendation could leave behind.>\n",
        encoding="utf-8", newline="\n")
    practice = [
        {"id": "C1", "type": "evidence", "who": "Finance Director", "q": "How sure are you the effect is not just luck?"},
        {"id": "C2", "type": "cost", "who": "Finance Director", "q": "What if the effect is half what the pilot showed?"},
        {"id": "C3", "type": "scope", "who": "Patient Experience Lead", "q": "What happens to the patients who have no mobile?"},
        {"id": "C4", "type": "method", "who": "Operations Director", "q": "Dermatology saw nothing. Should we leave it out?"},
        {"id": "C5", "type": "unanswerable", "who": "Chief Executive", "q": "Will this reduce emergency admissions?"},
        {"id": "C6", "type": "durability", "who": "Finance Director", "q": "Will the effect last after the first months?"},
        {"id": "C7", "type": "alternative", "who": "Chief Executive", "q": "Why not remind only the appointments booked far ahead?"},
        {"id": "C8", "type": "data", "who": "Patient Experience Lead", "q": "Are we allowed to use patients' numbers for this?"},
    ]
    write_json(DATA / "challenges_practice.json", [{k: v for k, v in c.items() if k != "type"} for c in practice])
    write_json(REF / "challenge_types.json", {c["id"]: c["type"] for c in practice})

    # ---------------- reference answers for the safety nets ----------------
    write_json(REF / "numbers.json", N)
    write_json(REF / "frame.json", {
        "decision_maker": "The Chief Executive, with the executive committee",
        "decision": "Should the cluster buy the text-reminder platform for every outpatient clinic this year?",
        "options": ["Roll out reminders to every clinic, in two phases",
                    "Remind only appointments booked over 30 days ahead",
                    "Extend the pilot for another 12 weeks before deciding",
                    "Do nothing: keep the current process"],
        "criteria": [f"Cost per extra attended visit under SAR {COSTS['threshold_sar_per_extra_visit']} (finance)",
                     "Missed-appointment rate falls by at least 2 points (operations)",
                     "No group of patients is worse served than today (patient experience)"],
        "would_change": [f"An effect below {N['breakeven_pp']} points would breach the cost ceiling",
                         "Evidence that patients without a mobile miss more appointments once others are reminded",
                         "A national platform available to the cluster within the year at no cost"],
    })
    write_json(REF / "storyline.json", {
        "headline": (f"Send a text reminder before every outpatient appointment: in the pilot it cut missed appointments "
                     f"by {N['effect_pp']} points, at about SAR {N['cost_per_visit']} per extra visit."),
        "points": [
            {"text": f"Missed appointments are a large, steady loss: {N['missed_slots_2025']:,} slots in 2025 in six clinics.",
             "findings": ["F11", "F04"]},
            {"text": f"Reminders work and pay for themselves: {N['effect_pp']} points fewer misses, SAR {N['cost_per_visit']} "
                     f"per extra visit against a SAR {COSTS['threshold_sar_per_extra_visit']} ceiling.",
             "findings": ["F01", "F02", "F13"]},
            {"text": "Two risks need a plan: patients without a mobile get a phone call, and the effect is checked monthly.",
             "findings": ["F05", "F10"]},
        ],
        "discarded": ["F06", "F07", "F08", "F09", "F14"],
    })
    # Day 1 references
    write_json(REF / "stakeholder_map.json", [
        {"name": "Chief Executive", "knows": "misses are a problem; not the pilot's numbers",
         "needs": "a yes or no she can defend to the board, with the cost", "challenge": "Why not wait for a national platform?"},
        {"name": "Operations Director", "knows": "the clinics and the pilot from the inside",
         "needs": "a rollout plan the clerks can carry", "challenge": "What happens to slots freed at short notice?"},
        {"name": "Finance Director", "knows": "the budget and the ceiling of SAR 60 per extra visit",
         "needs": "the cost per extra attended visit, and how sure we are", "challenge": "Will the effect last after the first months?"},
        {"name": "Patient Experience Lead", "knows": "complaints from older patients",
         "needs": "assurance that nobody is left worse off", "challenge": "What about patients without a mobile number?"},
    ])
    blocks = {name: r1(effect([r for r in pil if a <= r["week"] <= b])["diff"])
              for name, (a, b) in {"weeks 1-4": (1, 4), "weeks 5-8": (5, 8), "weeks 9-12": (9, 12)}.items()}
    write_json(REF / "challenge_numbers.json", {"effect_by_block": blocks, "refill_pct": N["refill_pct"],
                                                "nomobile_rate": N["nomobile_rate"]})
    write_json(REF / "briefing_order.json", {
        "order": ["Chief Executive", "Finance Director", "Patient Experience Lead", "Operations Director"],
        "why": "The decision first, then the criterion that can stop it (cost), then the risk to patients, then delivery."})
    write_json(REF / "weekday_effects.json", dict(sorted(((d, r1(v)) for d, (v, _) in wd.items()), key=lambda x: x[1])))
    write_json(REF / "scqa.json", {
        "situation": "One outpatient appointment in five is missed across the cluster's clinics.",
        "complication": "A 12-week randomised pilot of text reminders has ended, and the platform must be bought or dropped.",
        "question": "Should the cluster send text reminders for every outpatient appointment?",
        "answer": "Yes: roll them out in two phases, with a phone call for patients without a mobile."})
    day2_references(base, pil, N, mobile_share)
    day3_files(N, e)
    capstone()
    print(json.dumps(N, indent=1))


def day3_files(N, e):
    """The reference memo every Day 3 lab can start from, and the Day 3 reference results."""
    f100 = {k: round(e[v]) for k, v in (("without", "control_rate"), ("with", "reminder_rate"), ("fewer", "diff"),
                                         ("lo", "lo"), ("hi", "hi"))}
    rec = ("Buy the text-reminder platform and send a reminder before every outpatient appointment, in two phases, "
           "with a phone call for patients who have no registered mobile. In the pilot, reminders cut missed "
           f"appointments by {N['effect_pp']} points, at about SAR {N['cost_per_visit']} per extra attended visit, under "
           f"finance's ceiling of SAR {COSTS['threshold_sar_per_extra_visit']}. We will check the effect every month and "
           f"return to the committee if it falls below {N['breakeven_pp']} points.")
    evidence = [
        f"Missed appointments are a large, steady loss. In 2025 the six clinics recorded {N['baseline_n']:,} appointments "
        f"and {N['missed_slots_2025']:,} were missed ({N['baseline_rate']}%). (F11, F04)",
        f"Reminders work. In a randomised 12-week pilot of {N['pilot_n']:,} appointments, {N['control_rate']}% were missed "
        f"without a reminder and {N['reminder_rate']}% with one. (F01)",
        f"They pay for themselves. At the pilot's effect each extra attended visit costs about SAR {N['cost_per_visit']}; "
        f"at the low end of the range, SAR {N['cost_per_visit_hi']}. Reminded patients also cancelled ahead more often "
        f"({N['cancel_reminder']}% against {N['cancel_control']}%), and {N['refill_pct']}% of those slots went to another "
        "patient. (F02, F13)",
    ]
    # Session 1 drafts the memo above (memo_sections.json). Session 2 checks it against value and the committee's
    # objective; reference_memo.md is the revised memo that Sessions 3 and 4 start from.
    rec2 = ("Buy the text-reminder platform and send a reminder before every outpatient appointment, in two phases, "
            "with a phone call for patients who have no registered mobile. In the pilot, reminders cut missed "
            f"appointments by {N['effect_pp']} points. Counting only slots that served a patient, they added "
            f"{N['slot_pp']} points, at about SAR {N['cost_per_slot']} per extra visit, under finance's ceiling of "
            f"SAR {COSTS['threshold_sar_per_extra_visit']}. We will check slots served every month in phase one and "
            f"return to the committee if the gain falls below {N['breakeven_pp']} points.")
    evidence2 = evidence[:2] + [
        "They pay for themselves on the measure finance named. Counting only slots that served a patient, reminders "
        f"added {N['slot_pp']} points ({N['slots_control']}% to {N['slots_reminder']}%): about SAR {N['cost_per_slot']} "
        f"per extra visit. Missed appointments fell more, {N['effect_pp']} points, because reminded patients cancelled "
        f"ahead more often ({N['cancel_reminder']}% against {N['cancel_control']}%) and only {N['refill_pct']}% of "
        "cancelled slots went to another patient. (F01, F02, F13)",
    ]
    s100 = {k: round(N[v]) for k, v in (("gain", "slot_pp"), ("lo", "slot_lo"), ("hi", "slot_hi"))}
    memo = (
        "# Decision memo: should the cluster send text reminders for every outpatient appointment?\n\n"
        "To: Chief Executive · From: Analytics · "
        "Decision needed by: the next executive committee\n\n"
        f"## 1. Recommendation\n\n{rec2}\n\n"
        "## 2. Evidence\n\n" + "\n".join(f"{i}. {t}" for i, t in enumerate(evidence2, 1)) + "\n\n"
        "## 3. Uncertainty\n\n"
        f"Without a reminder, about {f100['without']} in every 100 appointments were missed; with one, about "
        f"{f100['with']}. Counting only slots that served a patient, about {s100['gain']} more in every 100 were used, "
        f"and somewhere between {s100['lo']} and {s100['hi']}. On average the gain is worth about SAR "
        f"{N['net_value_year']:,} a year more than it costs, but there is about a 1 in 5 chance that it is below the "
        f"break-even of {N['breakeven_pp']} points. The effect was smaller in the last four weeks of the pilot "
        f"({N['late_pp']} points on missed appointments); that may be noise. Phase one is the test.\n\n"
        "## 4. Alternatives considered\n\n"
        f"- **Remind only appointments booked over 30 days ahead.** They are missed most ({N['lead_over30']}% against "
        f"{N['lead_under7']}% under 7 days), but the platform fee is fixed: about SAR {N['far_cost_per_visit']} per "
        "extra visit, over the ceiling.\n"
        "- **Extend the pilot.** Three more months of missed appointments; phase one answers the same question while "
        "half the clinics already benefit.\n"
        f"- **Do nothing.** About {N['missed_slots_2025']:,} missed appointments a year continue in six clinics.\n\n"
        "## 5. What we will monitor\n\n"
        "- Slots that served a patient, every month, in clinics already sending reminders against clinics not yet "
        f"sending them, during phase one. Threshold: a gain below {N['breakeven_pp']} points two months in a row. "
        "Checked by Analytics, reported to the Director of Outpatient Operations.\n"
        f"- The share of slots cancelled ahead that go to another patient ({N['refill_pct']}% in the pilot): the gain "
        "depends on it.\n"
        f"- The miss rate of patients without a mobile ({N['nomobile_rate']}% in 2025): it must not rise.\n\n"
        "## 6. Limits and who could be harmed\n\n"
        f"- {N['nomobile_share']}% of appointments had no registered mobile, {N['old_nomobile_share']}% for patients "
        f"aged 60 or over; the pilot could not include them. The phone call costs about SAR "
        f"{N['call_fallback_cost']:,} a year, and the pilot cannot say whether calls cut misses.\n"
        f"- Dermatology showed no clear effect ({N['derm_n']} appointments): too few to decide. It stays in the "
        "rollout and in the monitoring.\n"
        "- Using patients' phone numbers for reminders is cleared with the data protection officer under the Personal "
        "Data Protection Law before phase one.\n"
        "- Every figure here is aggregated; no small group is reported.\n")
    (DATA / "reference_memo.md").write_text(memo, encoding="utf-8", newline="\n")
    write_json(REF / "memo_sections.json", {"recommendation": rec, "evidence": evidence})
    write_json(REF / "practice_answers.json", {
        "C1": {"answer": "It is very unlikely to be luck.",
               "evidence": f"Patients were randomised; the effect runs from {N['effect_lo']} to {N['effect_hi']} points.",
               "limit": "Randomisation rules out chance as the whole story, not a smaller effect after rollout."},
        "C2": {"answer": "At half the gain it would be well over the limit.",
               "evidence": f"The cost passes SAR 60 below {N['breakeven_pp']} points; half of {N['slot_pp']} points is well under that.",
               "limit": "That is why phase one is checked every month before phase two."},
        "C3": {"answer": "They get a phone call instead.",
               "evidence": f"{N['nomobile_share']}% of appointments had no mobile; they missed {N['nomobile_rate']}%.",
               "limit": "The pilot could not test the calls."},
        "C4": {"answer": "No, keep it in.", "evidence": f"Only {N['derm_n']} appointments: too few to tell.",
               "limit": "We look again if its monthly figures stay flat."},
        "C6": {"answer": "We do not know yet.",
               "evidence": f"{N['early_pp']} points in the first four weeks, {N['late_pp']} in the last four.",
               "limit": "The monthly check will tell us."},
        "C7": {"answer": "It would cost more per extra visit.",
               "evidence": f"Long-lead appointments are missed most ({N['lead_over30']}%), but the fee is fixed: about SAR {N['far_cost_per_visit']} per extra visit.",
               "limit": "Targeted reminders were not tested."},
        "C8": {"answer": "Only once the data protection officer has cleared it.",
               "evidence": "The Personal Data Protection Law ties use to the purpose of collection, with exceptions.",
               "limit": "The officer decides which exception applies."}})
    write_json(REF / "cannot_answer.json",
               "We do not know. The pilot measured missed outpatient appointments, not admissions. We could find out by "
               "linking phase one's reminded patients to their emergency visits, with the data protection officer's "
               "approval.")
    write_json(REF / "briefing_script.json", " ".join([
        "Chief Executive, my recommendation is to buy the text-reminder platform and send a reminder before every outpatient",
        f"appointment, in two phases. In our pilot, reminders cut missed appointments by about {f100['fewer']} in every",
        f"100. Counting only the slots that served a patient, each extra visit cost about SAR {N['cost_per_slot']}, under",
        "finance's limit of SAR 60.",
        "There are three reasons, and one condition.",
        f"First, the problem is large and steady: last year our six clinics lost {N['missed_slots_2025']:,} appointments,",
        "about one in five, every month of the year.",
        "Second, reminders work. We tested them properly: half the patients got a text two days before, half did not,",
        f"chosen at random. Without a reminder, about {f100['without']} in every 100 appointments were missed; with one,",
        f"about {f100['with']}. The true saving is somewhere between {f100['lo']} and {f100['hi']} in every 100.",
        "Third, they pay for themselves on what you asked for: visits. Reminded patients cancelled ahead more often, and",
        f"the clinics gave {N['refill_pct']}% of those slots to someone else. Counting that, reminders added about",
        f"{s100['gain']} visits in every 100, at about SAR {N['cost_per_slot']} each.",
        "Now the condition. There is about a 1 in 5 chance that the true gain is too small to pay, and we do not know yet",
        f"which way it falls. So phase one is the test: if the gain falls below {N['breakeven_pp']} points two months",
        "running, I will come back to this committee before phase two.",
        f"One group needs protecting. About {N['nomobile_share']}% of our appointments are for patients with no",
        "registered mobile, many of them older. They get a phone call instead. What we cannot tell you yet is whether",
        "the calls work as well as the texts; phase one will show us.",
        "Finally, using patients' phone numbers this way will be cleared with our data protection officer first.",
        "So: reminders for every appointment, in two phases, with a call for those without a mobile, checked every",
        "month. I would welcome your questions."]))
    write_json(REF / "value_objective.json", {
        "far_ahead": {"effect_pp": N["far_pp"], "lo": N["far_lo"], "hi": N["far_hi"], "n": N["far_n"],
                      "share_pct": N["far_share"], "sar_per_visit": N["far_cost_per_visit"]},
        "dermatology": {"effect_pp": N["derm_pp"], "lo": N["derm_lo"], "hi": N["derm_hi"],
                        "breakeven_pp": N["derm_breakeven_pp"]},
        "slots": {"control": N["slots_control"], "reminder": N["slots_reminder"], "gain_pp": N["slot_pp"],
                  "lo": N["slot_lo"], "hi": N["slot_hi"], "own_pp": N["own_pp"], "cancel_diff_pp": N["cancel_diff_pp"]},
        "value": {"sar_per_visit": N["cost_per_slot"], "net_value_year": N["net_value_year"],
                  "shortfall_pct": N["shortfall_pct"], "miss_shortfall_pct": N["miss_shortfall_pct"]},
        "revision": {"evidence": evidence2[2], "monitor": (
            "Slots that served a patient, every month in phase one; review below "
            f"{N['breakeven_pp']} points two months in a row; report the share of cancelled slots given to another "
            f"patient ({N['refill_pct']}% in the pilot) beside it.")}})


def day2_references(base, pil, N, mobile_share):
    """Reference results for the safety nets of Day 2."""
    by_month = {}
    for r in base:
        by_month.setdefault(r["month"], []).append(r)
    month_rates = [100 * miss_rate(v) for v in by_month.values()]
    no_mobile = {a: r1(100 * sum(r["has_mobile"] == "no" for r in base if r["age_band"] == a) /
                       sum(r["age_band"] == a for r in base)) for a in AGE_BANDS}
    report = series_break(base)
    write_json(REF / "chart_findings.json", {
        "by_band": {b: r1(100 * miss_rate([r for r in base if lead_band(int(r["lead_days"])) == b])) for b in LEAD_BANDS},
        "average": N["baseline_rate"], "month_min": r1(min(month_rates)), "month_max": r1(max(month_rates)),
        "no_mobile_by_age": no_mobile, **report})
    mix_shift(base)
    write_json(REF / "chart_changes.json", {
        "lead": ["title states the finding with both rates", "a dashed reference line at the cluster's 2025 average",
                 "the line labelled where it ends", "axis titles in words"],
        "report": ["the line broken in July, where the definition of missed changed",
                   "each segment labelled with its definition", "a labelled rule at the month of the change",
                   "title says how much of the jump is a change of definition"]})
    rows = []
    for name, (a, b) in {"Weeks 1-4": (1, 4), "Weeks 5-8": (5, 8), "Weeks 9-12": (9, 12)}.items():
        part = [r for r in pil if a <= r["week"] <= b]
        for arm, label in (("reminder", "With a reminder"), ("control", "No reminder")):
            rows.append({"block": name, "arm": label, "rate": r1(100 * miss_rate([r for r in part if r["arm"] == arm]))})
    write_json(REF / "block_rates.json", rows)
    write_json(REF / "block_rates_message.json",
               f"Reminders cut missed appointments in every block, but the gap narrowed to {N['late_pp']} points "
               "in weeks 9 to 12")
    e = effect(pil)
    nf = {per: {"without": round(e["control_rate"] * per / 100), "with": round(e["reminder_rate"] * per / 100),
                "fewer": round(e["diff"] * per / 100), "fewer_lo": round(e["lo"] * per / 100),
                "fewer_hi": round(e["hi"] * per / 100)} for per in (100, 1000)}
    write_json(REF / "natural_frequencies.json", nf)
    v = nf[100]
    write_json(REF / "uncertainty_paragraph.json",
               f"Without a reminder, about {v['without']} in every 100 appointments were missed; with a text reminder, "
               f"about {v['with']}. So reminders saved about {v['fewer']} appointments in every 100. The true saving "
               f"could be as low as {v['fewer_lo']} or as high as {v['fewer_hi']} in every 100. Even at the low end, the "
               "cost per extra visit stays under the finance ceiling.")
    write_json(REF / "assumptions.json", [
        {"assumption": "The pilot's effect holds when every clinic sends reminders",
         "if_wrong": "the cluster-wide miss rate falls by less than the break-even after rollout"},
        {"assumption": "The effect does not keep fading after the first weeks",
         "if_wrong": "the monthly gap between reminded and not reminded keeps shrinking"},
        {"assumption": "The platform fee and the message price stay as quoted",
         "if_wrong": "the cost per extra visit rises above the ceiling at the same effect"},
        {"assumption": "Patients without a mobile can be reached another way",
         "if_wrong": "their miss rate rises, or a fallback call costs more than planned"}])
    late = effect([r for r in pil if r["week"] >= 9])
    write_json(REF / "scenarios.json", [
        {"scenario": s, "effect_pp": r1(x), "sar_per_visit": round(cost_per_visit(x, mobile_share))}
        for s, x in (("The pilot's effect", e["diff"]), ("Low end of the interval", e["lo"]),
                     ("Weeks 9 to 12 only", late["diff"]))])
    write_json(REF / "harmed.json", {"share_pct": N["nomobile_share"], "miss_rate": N["nomobile_rate"],
                                     "call_cost_sar": N["call_fallback_cost"]})
    write_json(REF / "reversal.json",
               f"If, after rollout, reminders cut missed appointments by less than {N['breakeven_pp']} points for two "
               "months in a row, the cost per extra visit is over SAR 60 and we would return to the committee to "
               "narrow reminders to appointments booked over 30 days ahead.")


def series_break(base) -> dict:
    """The cluster's monthly report for 2025 (Lab 2.1). From July a new booking system counts a cancellation made
    less than 24 hours ahead as missed; July to September were counted both ways while the two systems overlapped."""
    rng = random.Random(SEED + 2)
    rows = []
    for m in MONTHS:
        old = r1(100 * miss_rate([r for r in base if r["month"] == m]))
        if m <= "2025-09":
            rows.append({"month": m, "definition": "no-shows only", "rate": old, "published": "yes" if m < "2025-07" else "no"})
        if m >= "2025-07":
            rows.append({"month": m, "definition": "no-shows and late cancellations", "rate": r1(old + rng.uniform(2.2, 2.8)),
                         "published": "yes"})
    write_csv(DATA / "monthly_report.csv", rows)
    pub = {r["month"]: r["rate"] for r in rows if r["published"] == "yes"}
    both = [(a["rate"], b["rate"]) for a in rows for b in rows if a["month"] == b["month"] and a is not b
            and a["definition"] == "no-shows only"]
    return {"report_jump": r1(pub["2025-07"] - pub["2025-06"]),
            "bridge_gap": r1(sum(n - o for o, n in both) / len(both)),
            "old_first_half": r1(sum(pub[m] for m in MONTHS[:6]) / 6),
            "new_second_half": r1(sum(pub[m] for m in MONTHS[6:]) / 6)}


def mix_shift(base):
    """A rehearsal for reading monitoring after rollout (Day 2 Session 4; synthetic): the first quarter of phase one
    against the last quarter of 2025, by booking lead time. Phase one reminds in half the clinics, and a new booking
    rule opened more appointments far ahead, so far more were booked over 30 days ahead."""
    q4 = [r for r in base if r["month"] in ("2025-10", "2025-11", "2025-12")]
    next_share = {"under 7 days": 0.14, "7 to 14 days": 0.17, "15 to 30 days": 0.24, "over 30 days": 0.45}
    n_next, rows = 7_600, []
    for b in LEAD_BANDS:
        part = [r for r in q4 if lead_band(int(r["lead_days"])) == b]
        rows.append({"quarter": "2025 Q4", "lead_band": b, "appointments": len(part),
                     "missed": sum(r["status"] == "no_show" for r in part)})
    for b, before in zip(LEAD_BANDS, list(rows)):
        n = round(next_share[b] * n_next)
        rows.append({"quarter": "2026 Q1", "lead_band": b, "appointments": n,
                     "missed": round(n * 0.93 * before["missed"] / before["appointments"])})
    write_csv(DATA / "phase_one_bands.csv", rows)
    q = {k: [r for r in rows if r["quarter"] == k] for k in ("2025 Q4", "2026 Q1")}
    rate = {k: {r["lead_band"]: 100 * r["missed"] / r["appointments"] for r in v} for k, v in q.items()}
    total = {k: 100 * sum(r["missed"] for r in v) / sum(r["appointments"] for r in v) for k, v in q.items()}
    mix = {k: {r["lead_band"]: 100 * r["appointments"] / sum(x["appointments"] for x in v) for r in v} for k, v in q.items()}
    fixed = sum(mix["2025 Q4"][b] / 100 * rate["2026 Q1"][b] for b in LEAD_BANDS)
    assert all(rate["2026 Q1"][b] < rate["2025 Q4"][b] for b in LEAD_BANDS) and total["2026 Q1"] > total["2025 Q4"]
    write_json(REF / "mix_shift.json", {
        "rate": {k: {b: r1(v) for b, v in d.items()} for k, d in rate.items()},
        "share": {k: {b: r1(v) for b, v in d.items()} for k, d in mix.items()},
        "total": {k: r1(v) for k, v in total.items()}, "fixed_mix_q1": r1(fixed)})


# --------------------------------------------------------------------------------------------
# 3. The capstone's second case: a regional education directorate, a school-transport routing study
# --------------------------------------------------------------------------------------------
def capstone():
    rng = random.Random(SEED + 1)
    cap = HERE / "capstone" / "data"
    routes = []
    ids = list(range(1, 111))
    rerouted = set(rng.sample(ids, 36))
    for i in ids:
        area = "rural" if rng.random() < 0.35 else "urban"
        school = rng.choice(["boys secondary", "girls secondary", "primary"])
        students = 4 if i == 87 else rng.randint(14, 58)
        ride0 = rng.gauss(52 if area == "rural" else 37, 6)
        on0 = min(99.0, rng.gauss(83, 5))
        cost0 = 850 + 11 * students + (240 if area == "rural" else 0)
        long0 = max(0, round(students * max(0.0, (ride0 - 45) / 40)))
        if i in rerouted:
            cut = rng.gauss(7.5, 3) if area == "urban" else rng.gauss(2.5, 3)
            ride1 = ride0 - cut
            on1 = min(99.0, on0 + rng.gauss(5.5, 3))
            cost1 = cost0 * rng.gauss(0.91, 0.02)
            long1 = max(0, round(students * max(0.0, (ride1 - 45) / 40)))
            if area == "rural" and rng.random() < 0.35:  # merged stops lengthen some rural rides
                long1 += rng.randint(3, 7)
        else:
            ride1 = ride0 + rng.gauss(0.8, 2)
            on1 = min(99.0, on0 + rng.gauss(0.5, 3))
            cost1 = cost0 * rng.gauss(1.02, 0.015)
            long1 = max(0, round(students * max(0.0, (ride1 - 45) / 40)))
        for term, ride, on, cost, lng in (("before", ride0, on0, cost0, long0), ("after", ride1, on1, cost1, long1)):
            routes.append({"route_id": f"R{i:03d}", "group": "rerouted" if i in rerouted else "unchanged",
                           "area": area, "school_type": school, "students": students, "term": term,
                           "avg_ride_min": round(ride, 1), "on_time_pct": round(on, 1),
                           "cost_sar_per_day": round(cost), "students_over_60min": lng})
    write_csv(cap / "routes.csv", routes)

    def change(group, col, area=None):
        out = []
        for i in ids:
            rr = [r for r in routes if r["route_id"] == f"R{i:03d}"]
            if rr[0]["group"] != group or (area and rr[0]["area"] != area):
                continue
            b, a = (x for x in rr)
            out.append(a[col] - b[col])
        m = sum(out) / len(out)
        sd = math.sqrt(sum((x - m) ** 2 for x in out) / (len(out) - 1))
        return m, sd / math.sqrt(len(out)), len(out)

    m1, s1, n1 = change("rerouted", "avg_ride_min")
    m0, s0, n0 = change("unchanged", "avg_ride_min")
    did = m1 - m0
    se = math.sqrt(s1 ** 2 + s0 ** 2)
    rural_r = change("rerouted", "avg_ride_min", "rural")[0] - change("unchanged", "avg_ride_min", "rural")[0]
    on_did = change("rerouted", "on_time_pct")[0] - change("unchanged", "on_time_pct")[0]
    cost_b = sum(r["cost_sar_per_day"] for r in routes if r["group"] == "rerouted" and r["term"] == "before")
    cost_a = sum(r["cost_sar_per_day"] for r in routes if r["group"] == "rerouted" and r["term"] == "after")
    saving_term = (cost_b - cost_a) * 90
    long_b = sum(r["students_over_60min"] for r in routes if r["group"] == "rerouted" and r["area"] == "rural"
                 and r["term"] == "before")
    long_a = sum(r["students_over_60min"] for r in routes if r["group"] == "rerouted" and r["area"] == "rural"
                 and r["term"] == "after")
    r87 = [r for r in routes if r["route_id"] == "R087"]
    costs = {"routes_total": 110, "licence_sar_per_term": 210_000, "school_days_per_term": 90,
             "rule": "No student's daily ride may grow beyond 60 minutes because of a routing change (directorate rule).",
             "note": "Synthetic figures for the capstone."}
    write_json(cap / "costs.json", costs)
    C = {"ride_did": r1(did), "ride_lo": r1(did - 1.96 * se), "ride_hi": r1(did + 1.96 * se), "rural_did": r1(rural_r),
         "on_time_did": r1(on_did), "saving_term": round(saving_term), "long_before": long_b, "long_after": long_a,
         "n_rerouted": n1, "n_unchanged": n0}
    cf = [
        ("K01", f"On the {n1} re-routed routes, the average daily ride changed by {C['ride_did']} minutes against the "
                f"{n0} unchanged routes (95% interval {C['ride_lo']} to {C['ride_hi']})."),
        ("K02", f"On rural re-routed routes the change was {C['rural_did']} minutes against unchanged rural routes."),
        ("K03", f"Students riding more than 60 minutes on rural re-routed routes went from {long_b} to {long_a}."),
        ("K04", f"On-time arrival changed by {C['on_time_did']} points on re-routed routes against unchanged ones."),
        ("K05", f"Running costs of the re-routed routes fell by SAR {saving_term:,} over the 90-day term."),
        ("K06", f"The routing licence costs SAR {costs['licence_sar_per_term']:,} a term."),
        ("K07", "Routes with a driver aged over 50 improved by 11 minutes (one of eight driver groups compared)."),
        ("K08", f"Route R087 carries {r87[0]['students']} students; its ride rose by "
                f"{r1(r87[1]['avg_ride_min'] - r87[0]['avg_ride_min'])} minutes."),
        ("K09", "The vendor's brochure promises rides up to 25% shorter."),
        ("K10", "Driver turnover was 14% in the year (human resources report)."),
        ("K11", "In a parents' survey, 77% were satisfied with school transport (212 answers, 6% response rate)."),
        ("K12", "Girls' secondary routes improved slightly more than boys' routes; the difference is within the noise."),
    ]
    write_json(cap / "findings.json", [{"id": i, "text": t} for i, t in cf])
    write_json(cap / "numbers.json", C)
    (cap / "request.md").write_text(
        "From: Director General, regional education directorate\n"
        "To: the transport analytics team\n"
        "Subject: the routing study\n\n"
        "The routing tool ran on 36 of our 110 bus routes last term. The head of transport operations wants it on every route next term, "
        "the finance manager needs to know whether it pays for its licence, and the parent liaison officer has heard from parents in the villages that "
        "some rides got longer. I need a recommendation I can take to the steering committee: two pages, and ten "
        "minutes with the committee.\n\nDirector General\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
