# SPDX-License-Identifier: GPL-3.0-or-later
"""The six stories of the brief and three virtual tests (VT-10, VT-12, VT-23) on the digital twin.
    python sim/twin/stories.py            all, about 10 minutes on 4 cores        python sim/twin/stories.py weekday dinner       only those groups
Writes results.csv (one line per run), hand.csv (hand sums beside the runs), series/*.csv (hourly) and run.log. Questions and pass limits were written down in README.md before the runs."""
import sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import twin as T
import physics as X
H, L, I, S = X.H, T.L, X.S.I, X.S
HERE = Path(__file__).resolve().parent; SHORT = "gooseneck-short"; BOTH = (SHORT,)      # the owner chose the shorter gooseneck on 2026-12-25; add a body here to compare another
COOK = I["cooking_kwh"]; STEAM = I["people"]["steam_kg"]
LIMITS = {  # name of the figure: (lowest, highest, rule)
    "room_low_c": (18, None, "SAF-22, 18 C on the burner; 16 C in Energy saver, SYS-003"), "room_high_c": (None, 28, "SAF-21 first alarm"), "rh_ok_pct": (95, None, "SYS-004"), "bed_co2_ppm": (None, 1500, "SAF-14"), "rooms_co2_ppm": (None, 2000, "SAF-14 alarm"),
    "battery_low_a_pct": (20, None, "battery floor"), "battery_low_b_pct": (20, None, "battery floor"), "cells_low_c": (0, None, "SAF-02"), "cells_high_c": (None, 45, "SAF-02"), "tanks_low_c": (0, None, "SAF-22"), "drinking_water_high_c": (None, 25, "SAF-12"), "water_left_l": (12, None, "reserve of 12 L"), "waste_full_pct": (None, 99.9, "no overflow"),
    "meals_missed": (None, 0, "daily life"), "over_inverter_h": (None, 0, "2,200 W per inverter"), "diesel_l": (None, 25 / 1.5, "SAF-22, 25 L aboard is 1.5 times the use")}


# ---- people
def household(c):
    """What two people working from home do, clock hours. c may hold: people, guests (from, to, number), away (from, to) in hours since the start, shower and dinner times, service: hours at which tanks are filled and emptied, do: [(hour since the start, function)]."""
    todo = sorted(c.get("do", []), key=lambda x: x[0]); showers = c.get("shower", (7.25, 21.0)); minutes = c.get("shower_min", 3); flush = c.get("flush_min", .5); dinner = c.get("dinner", 18.5); state = dict(meal=None, need=0.0, got=0.0, wash=None)

    def go(h, t):
        while todo and t >= todo[0][0]: todo.pop(0)[1](h)
        hod = (h.base_hour + t) % 24; shower = showers if int((h.base_hour + t) // 24) % c.get("shower_every", 1) == 0 else (); at = lambda a, minutes: a <= hod < a + minutes / 60; gone = h.knob in ("AWAY", "TRAVEL") or any(a <= t < b for a, b in c.get("away", ())); n = 0 if gone else c.get("people", 2)
        for a, b, k in c.get("guests", ()): n = k if a <= t < b else n
        h.btn["start"] = bool(n and 7 <= hod < 23 and hod % 1 < 1 / 60 and not all(h.on.values()))      # somebody at home tries once an hour to start a flat half again; it needs sun
        h.people = n; h.awake = 7 <= hod < 23; strict = h.bus.get(h.now, "strict") is True;
        if not n:
            h.cooking = h.steam = h.steam_cook = 0.0; h.wants_hob = h.shower_fan = False; h.btn.pop("hood", None); h.win["desk"] = False; h.tap.update(bath=False, kitchen=False, toilet=False); return
        big = n / 2; meals = [("dinner", dinner, COOK["dinner"] * big)] if strict else [("breakfast", 7.75, COOK["breakfast"]), ("lunch", 12.5, COOK["lunch"]), ("dinner", dinner, COOK["dinner"] * big)]
        h.cooking = 0.0; now = None
        for name, a, kwh in meals:
            if at(a, kwh / I["hob_w"] * 6e4):
                now = (name, int(t // 24)); out = h.out["PWR"]; ok = bool(out.get("comfort_b", True) and out.get("hob_ok", True)) and h.on["b"] and not h.lv_open["b"] and not h.room_unit_on_b      # the last is the lock in hardware
                if state["meal"] != now: state.update(meal=now, need=0.0, got=0.0)
                state["need"] += h.dt; state["got"] += h.dt * ok; h.cooking = float(I["hob_w"]) * ok
        h.wants_hob = now is not None
        if now is None and state["meal"]: h.missed += state["got"] < .5 * state["need"]; state["meal"] = None      # half of the cooking time refused: no hot meal
        long = max(30, COOK["dinner"] * big / I["hob_w"] * 60); cook = at(dinner, long) and h.cooked; h.cooked = h.cooking > 0 or (h.cooked and at(dinner, long + 10))
        for key in ("hood",): h.btn[key] = at(dinner, long + 10) and not c.get("no_hood")
        h.win["desk"] = h.btn["hood"]; washing = not strict and h.t_hot > 45
        for a in shower:
            if at(a, 1) and state["wash"] != (a, int(t // 24)): state["wash"] = (a, int(t // 24)); h.cold_showers += not washing
        wet = [a for a in shower if at(a, 15) and washing]; h.steam_cook = STEAM["dinner"] * c.get("lid", 1.0) * big / (long / 60) if cook else 0.0; h.steam = (STEAM["shower"] * 4 * minutes / 3 if wet else 0) + h.steam_cook; h.shower_fan = any(at(a, 30) for a in shower) and washing
        h.tap["bath"] = any(at(a, minutes) for a in shower) and washing or at(7.5, 1) or at(21.75, 1); h.tap["kitchen"] = at(8.25, 1) or at(13.0, 1.5) or at(dinner + .75, 3 * big); h.tap["toilet"] = any(at(a, flush) for a in (7.05, 12.05, 17.05, 22.5)) or (big > 1 and any(at(dinner + k, flush) for k in (.5, 1, 1.5, 2, 3, 4)))
        if c.get("ration"): h.tap.update(bath=at(21.75, .5), kitchen=at(8.25, 1) or at(19.25, 1), toilet=at(22.5, .5))      # 8 L to drink and cook, 2 L to wash, one flush
        if h.awake and h.fuel < .35 and h.cans > 0: x = min(h.cans, (1 - h.fuel) * I["diesel"]["tank_l"]); h.cans -= x; h.fuel += x / I["diesel"]["tank_l"]
        if any(at(9.0, 1) and int(t // 24) == d for d in c.get("service", ())): h.level.update(fresh=.95, grey=.03, waste=.03)
    return go


# ---- one run and what is read from it
def run(body, site, start, days, c=None, before=1.0, dt=30, fine=None, **k):
    """before: days run first so that nothing hangs on the starting guesses. fine: (from, to, step) in hours since the start of the story."""
    c = dict(c or {}); shift = 24 * before; c["do"] = [(a + shift, f) for a, f in c.get("do", ())]; c["guests"] = [(a + shift, b + shift, n) for a, b, n in c.get("guests", ())]; c["away"] = [(a + shift, b + shift) for a, b in c.get("away", ())]; c["service"] = [d + int(before) for d in c.get("service", ())]
    h = T.Twin(body=body, site=site, start=pd.Timestamp(start) - pd.Timedelta(days=before), people_do=household(c), **k); h.missed = h.cold_showers = 0; h.cooked = False; h.level.update(fresh=.95, grey=.03, waste=.03)
    if before: h.run(before * 86400, dt)
    h.zero = {n: v for n, v in h.sum.items()}; h.t0 = h.hours(); h.missed = h.cold_showers = 0; h.over_ac = 0.0; h.peak_ac = {"a": 0.0, "b": 0.0}; h.harm.clear(); h.soc0 = dict(h.charge_of); h.cans0 = h.cans; h.fuel0 = h.fuel; h.level.update(fresh=.95, grey=.03, waste=.03)      # the story starts with full drinking water and empty waste tanks
    if c.get("soc"): h.charge_of = {"a": c["soc"], "b": c["soc"]}; h.soc0 = dict(h.charge_of)
    if fine: h.run((fine[0]) * 3600, dt); h.run((fine[1] - fine[0]) * 3600, fine[2]); h.run(days * 86400 - fine[1] * 3600, dt)
    else: h.run(days * 86400, dt)
    return h


def read(h, days):
    q = h.table(); q = q[q.h > h.t0 + 1e-6].copy(); q["t"] = q.h - h.t0; w = q.t.diff().fillna(q.t.iloc[0]); hod = (h.base_hour + q.h) % 24; bed = (hod >= 23.5) | (hod < 7); used = {k: (v - h.zero[k]) for k, v in h.sum.items()}; hourly = q.groupby((q.t - 1e-6) // 1).mean(); occ = hourly.people > .5
    band = hourly.rh_room[occ].between(.40, .60); hrs = lambda m: float(w[m].sum()); live = q[q.people > 0]
    r = dict(room_low_c=q.t_room.min(), room_high_c=q.t_room.max(), rh_ok_pct=100 * band.mean() if occ.any() else np.nan, rh_low_pct=100 * hourly.rh_room.min(), rh_high_pct=100 * hourly.rh_room.max(), garden_high_c=q.t_garden.max(), garden_low_c=q.t_garden.min(), bed_co2_ppm=q.co2_bed[bed & (q.people > 0)].max() if (bed & (q.people > 0)).any() else np.nan, rooms_co2_ppm=live.co2.max() if len(live) else np.nan,
        battery_low_a_pct=100 * q.soc_a.min(), battery_low_b_pct=100 * q.soc_b.min(), battery_under_20_h=hrs((q.soc_a < .2) | (q.soc_b < .2)), half_cut_off_h=hrs((q.soc_a <= T.C.LAST) | (q.soc_b <= T.C.LAST)), cells_low_c=q.cells_low.min(), cells_high_c=q.cells_high.max(), cells_mean_c=(q.cells_high.mean() + q.cells_low.mean()) / 2, tanks_low_c=q.t_tank.min(), drinking_water_high_c=q.t_water.max(), drinking_water_over_25_h=hrs(q.t_water > 25), water_left_l=200 * q.fresh.min(), waste_full_pct=100 * q.waste.max(), grey_full_pct=100 * q.grey.max(), garden_loops_low_pct=100 * q.garden.min(),
        over_28_h=hrs(q.t_room > 28), over_30_h=hrs(q.t_room > 30), charging_stopped_by_heat_h=hrs((q.sun > 200) & (q.charge <= 0) & (q.soc_a < .95)), under_18_h=hrs(q.t_room < 18), told_after_h=float(q.t[q.told > 0].min()) if (q.told > 0).any() else np.nan, leave_after_h=float(q.t[q.leave > 0].min()) if (q.leave > 0).any() else np.nan, meals_missed=h.missed, cold_showers=h.cold_showers, plugged_h=hrs(q.plugged > 0), over_inverter_h=h.over_ac, peak_a_w=h.peak_ac["a"], peak_b_w=h.peak_ac["b"], diesel_l=used["diesel"], cans_left_l=h.cans, burner_h=hrs(q.burner > 0))
    r |= {f"{n}_kwh_day": used[k] / days for n, k in dict(load="load", sun_used="sun", sun_wasted="wasted", sun_blocked="blocked", lamps="lamps", room_unit="room_unit", garden_side="garden_side", hot_water="hot", shore="shore", battery_warmers="warmers").items()} | dict(water_l_day=used["fresh"] / days, plant_vapour_l_day=used["vapor"] / days, caught_l_day=used["caught"] / days, plant_light_pct=100 * used["mol"] / max(1e-9, used["mol_plan"]))
    e = I["battery"]["each_way"]; stored = sum(h.charge_of[x] - h.soc0[x] for x in "ab") * T.C.E_KWH / 2 * h.health; r["energy_gap_pct"] = 100 * abs(stored - ((used["sun"] + used["shore"]) * e - used["load"] / e)) / max(1.0, used["load"])
    r["broken_control_rules"] = "; ".join(f"{k} after {(v - h.start) / 3600 - h.t0:.1f} h" for k, v in h.harm.items()); r["alarms_at_end"] = " | ".join(h.bus.d.get("alarms", ([], 0))[0])[:400]; return r, hourly, q


def breaks(r):
    out = []
    for k, (lo, hi, rule) in LIMITS.items():
        v = r.get(k)
        if v is None or np.isnan(v): continue
        if (lo is not None and v < lo - 1e-3) or (hi is not None and v > hi + 1e-3): out.append(f"{k} {v:.4g} against {lo if lo is not None and v < lo else hi} ({rule.split(',')[0]})")
    return "; ".join(out)


# ---- the cases. Every case: group, name, body, keywords of run()
CASES = []
def one_battery(h): h.joined = True
def set_charge(h, to):      # the energy check must know that a person, not the sun, filled it
    for x in "ab": h.soc0[x] += to - h.charge_of[x]; h.charge_of[x] = to
def charged(h): set_charge(h, .95)
def case(group, name, body, **k): CASES.append(dict(group=group, name=name, body=body, **k))

W = dict(site="Atlanta", start="2024-04-15", days=3, c=dict(service=(2,)))      # filled and emptied again on the third morning
for b in BOTH: case("weekday", "plain weekday, Atlanta 15 to 17 April", b, **W, series=True)
for name, k in {"battery aged to 80%": dict(health=.8), "shell loses 15% more": dict(ua=1.15), "plants drink 30% less": dict(vapor=.7), "no steam fans": dict(steam=False, c=dict(no_hood=True, service=(2,))), "eight ground panels, on dry days": dict(ground=True), "60 s steps": dict(dt=60), "10 s steps": dict(dt=10)}.items(): case("weekday", f"weekday, {name}", SHORT, **{**W, **k})

case("weekday", "weekday, if both halves were one battery", SHORT, **{**W, "c": dict(service=(2,), do=[(-24, one_battery)])})
KILL = {"home server": ["SRV"], "power": ["PWR"], "water": ["WTR"], "climate": ["CLM"], "garden": ["GDN"], "travel": ["TRV"], "panel": ["PNL"], "all seven": ["SRV", *L.CONTROLLERS]}
def kill(names, how="unplugged"): return lambda h: (h.faults.update({n: how for n in names}), names[0] == "SRV" and setattr(h, "server", False))
NIGHTS = {"Minneapolis, -19 C": dict(site="Minneapolis", start="2024-01-17", plan="winter", knob="WINTER"), "Minneapolis, -29 C, forbidden": dict(site="Minneapolis", start="2023-02-02", plan="winter", knob="WINTER"), "Phoenix, 32 C": dict(site="Phoenix", start="2023-07-20")}
for night, k in NIGHTS.items():
    for who, names in KILL.items(): case("3am", f"{who} fails at 3 a.m., {night}", SHORT, **k, days=.5, c=dict(soc=.8, do=[(3, kill(names))]), fine=(2.9, 7, 5), series=who == "all seven")
    case("3am", f"nothing fails, {night}", SHORT, **k, days=.5, c=dict(soc=.8), fine=(2.9, 7, 5))
case("3am", "all seven hang instead of losing power, Minneapolis, -19 C", SHORT, **NIGHTS["Minneapolis, -19 C"], days=.5, c=dict(soc=.8, do=[(3, kill(KILL["all seven"], "frozen"))]), fine=(2.9, 7, 5))

for night, k in NIGHTS.items(): case("3am", f"all seven fails at 3 a.m., battery as the day before left it, {night}", SHORT, **k, days=.5, c=dict(do=[(3, kill(KILL["all seven"]))]), fine=(2.9, 7, 5))

COLD = dict(site="Minneapolis", start="2023-01-28", days=7, plan="winter", knob="WINTER"); full = dict(soc=.95, service=(3, 6))
for b in BOTH: case("coldest", "coldest week, snow stays on the panels, people stay", b, **COLD, snow=True, c=full, series=b == SHORT)
case("coldest", "coldest week, panels cleared", SHORT, **COLD, c=full, series=True); case("coldest", "coldest week, panels cleared, shell loses 15% more", SHORT, **COLD, ua=1.15, c=full); case("coldest", "coldest week, panels cleared, eight ground panels on dry days", SHORT, **COLD, ground=True, c=full)
case("coldest", "coldest week, snow, 1,500 W from a post", SHORT, **COLD, snow=True, shore_w=1500, c=full, series=True); case("coldest", "coldest week, snow, battery aged to 80%", SHORT, **COLD, snow=True, health=.8, c=full); case("coldest", "coldest week, snow, Energy saver from the first hour", SHORT, **{**COLD, "knob": "SAVER"}, snow=True, c=full)
case("coldest", "coldest week, snow, nobody there, knob on Away", SHORT, **{**COLD, "knob": "AWAY"}, snow=True, people=0, c=dict(people=0, soc=.95)); case("coldest", "coldest week, snow, 60 s steps", SHORT, **COLD, snow=True, dt=60, c=full); case("coldest", "coldest week, snow, 10 s steps", SHORT, **COLD, snow=True, dt=10, c=full)
case("coldest", "Denver's coldest week, snow", SHORT, **{**COLD, "site": "Denver", "start": "2024-01-10"}, snow=True, c=full)

SIX = dict(guests=[(18, 23, 6)], dinner=18.5); WET = dict(site="Atlanta", start="2024-05-09", days=1.0)
for b in BOTH: case("dinner", "six at dinner, 22 C and wet", b, **WET, c=SIX, series=True)
case("dinner", "six at dinner, 6 C and wet", SHORT, site="Atlanta", start="2024-12-15", days=1.0, c=SIX); case("dinner", "six at dinner, 22 C and wet, no steam fans", SHORT, **WET, steam=False, c={**SIX, "no_hood": True}); case("dinner", "six at dinner, 22 C and wet, battery full at 17 h", SHORT, **WET, c={**SIX, "do": [(17, charged)]}, series=True); case("dinner", "two at dinner the same evening", SHORT, **WET, c={})
case("dinner", "six at dinner, 22 C and wet, rear window open", SHORT, **WET, c={**SIX, "do": [(18, lambda h: h.win.__setitem__("rear", True)), (23, lambda h: h.win.__setitem__("rear", False))]})

HOT = dict(site="Phoenix", start="2023-07-15", days=7, knob="AWAY", people=0); empty = dict(people=0); fault = lambda **f: lambda h: h.faults.update(f)
for b in BOTH: case("heatwave", "heat wave, nobody home, everything works", b, **HOT, c=empty, series=b == SHORT)
case("heatwave", "heat wave, room unit dies on day 3 at noon", SHORT, **HOT, c={**empty, "do": [(60, fault(heatpump="dead"))]}, series=True); case("heatwave", "heat wave, battery aged to 80%", SHORT, **HOT, health=.8, c=empty); case("heatwave", "heat wave, eight ground panels on dry days", SHORT, **HOT, ground=True, c=empty); case("heatwave", "heat wave, half A lost on day 3 at noon", SHORT, **HOT, c={**empty, "do": [(60, fault(half_a="dead"))]}); case("heatwave", "heat wave, room unit switched to half B before leaving", SHORT, **HOT, c={**empty, "do": [(-24, lambda h: setattr(h, "room_unit_on_b", True))]}); case("heatwave", "heat wave, if both halves were one battery", SHORT, **HOT, c={**empty, "do": [(-24, one_battery)]}); case("heatwave", "heat wave, two people at home", SHORT, **{**HOT, "knob": "HOME", "people": 2}, c=dict(service=(2, 4, 6)), series=True); case("heatwave", "heat wave, all of the battery's loss heats the packs", SHORT, **HOT, c={**empty, "do": [(-24, lambda h: setattr(h, "heat_share", 1.0))]}); case("heatwave", "heat wave, garden at rest", SHORT, **HOT, plan="rest", c=empty)

# the garden travels full, decided by the owner on 2026-12-25
def pack(h): h.win.update(desk=False, lounge=False, rear=False); h.level.update(fresh=.15, grey=0.0, waste=0.0); h.knob = "TRAVEL"; h.confirm = L.BY_HAND; h.truck = True
def drive(v): return lambda h: setattr(h, "km_h", v)
def arrive(h): h.km_h = 0; h.confirm = (); h.knob = "ARRIVAL"
def fill(h): h.level.update(fresh=.95)
MOVE = [(13, pack), (13.1, drive(75)), (15.1, drive(0)), (15.85, drive(75)), (17.85, arrive), (18.35, fill), (18.85, lambda h: setattr(h, "knob", "HOME"))]      # the ground panels stay packed
AW = [(13, 17.85)]
for b in BOTH: case("move", "300 km, one charging stop, set-up in the dark at 6 C", b, site="Atlanta", start="2024-12-15", days=1.5, c=dict(do=MOVE, away=AW, dinner=19.5), fine=(12.9, 20, 10), series=True)
case("move", "300 km in Denver's cold week", SHORT, site="Denver", start="2024-01-13", days=1.5, plan="winter", knob="WINTER", c=dict(do=[(a, f) if a != 18.85 else (a, lambda h: setattr(h, "knob", "WINTER")) for a, f in MOVE], away=AW, dinner=19.5), fine=(12.9, 20, 10)); case("move", "300 km on a hot Phoenix day", SHORT, site="Phoenix", start="2023-07-20", days=1.5, c=dict(do=MOVE, away=AW, dinner=19.5), fine=(12.9, 20, 10)); case("move", "300 km, no charging from the truck, battery half full", SHORT, site="Atlanta", start="2024-12-15", days=1.5, c=dict(do=[*MOVE, (13.05, lambda h: (setattr(h, "truck", False), set_charge(h, .5)))], away=AW, dinner=19.5), fine=(12.9, 20, 10))

STEAMY = dict(shower=(18.0, 18.25), dinner=18.5); FRESH = (17, charged)      # the battery is full at 17 h, so that this tests the air and not the battery
for name, k in {"22 C and rain": WET, "6 C and rain": dict(site="Atlanta", start="2024-12-15", days=1.0)}.items():
    vt = lambda label, b, c={}, do=(), **more: case("vt10", f"two showers, then dinner, {name}{label}", b, **k, c={**STEAMY, **c, "do": [FRESH, *do]}, vents=False, fine=(16.9, 21, 10), **more)
    vt("", SHORT, series=True); vt(", hood and shower fan off", SHORT, dict(no_hood=True), steam=False); vt(", shower fan only", SHORT, dict(no_hood=True)); vt(", hood only", SHORT, steam=False); vt(", dryer and garden unit broken", SHORT, do=[(17, lambda h: (setattr(h, "no_units", True), setattr(h, "no_dryer", True)))])
    vt(", plants drink 20% more", SHORT, vapor=1.2); vt(", nobody showers or cooks", SHORT, dict(shower=(), dinner=99)); case("vt10", f"two showers, then dinner, {name}, battery as the day left it", SHORT, **k, c=STEAMY, vents=False, fine=(16.9, 21, 10))

DRY = dict(shore_w=1440.0, site="Atlanta", start="2024-04-15", days=14, before=1.0)
case("vt12", "14 days, normal use, tanks never touched", SHORT, **DRY, c={}, series=True); case("vt12", "14 days, normal use, grey and waste emptied", SHORT, **DRY, c=dict(do=[(24 * d, lambda h: h.level.update(grey=.03, waste=.03)) for d in range(1, 14)]))
EMPTY = [(24 * d, lambda h: h.level.update(grey=.03, waste=.03)) for d in range(1, 14)]
for name, do in {"": [], ", dirty water emptied": EMPTY}.items(): case("vt12", f"14 days, no showers, all else as normal{name}", SHORT, **DRY, c=dict(shower=(), do=do)); case("vt12", f"14 days, 12 L a day for both together{name}", SHORT, **DRY, c=dict(shower=(), ration=True, do=do))
case("vt12", "14 days, 12 L a day, garden gives none back", SHORT, **DRY, c=dict(shower=(), ration=True, do=[(0, lambda h: setattr(h, "no_dryer", True)), *EMPTY]))
case("vt12", "14 days, normal use, dirty water emptied, no post: showers skipped for lack of hot water", SHORT, **{k: v for k, v in DRY.items() if k != "shore_w"}, c=dict(do=EMPTY)); case("vt12", "14 days in Phoenix in July, normal use", SHORT, **{**DRY, "site": "Phoenix", "start": "2023-07-10"}, c=dict(do=[(24 * d, lambda h: h.level.update(grey=.03, waste=.03)) for d in range(1, 14)]))

HEAD = {0: "south", 45: "southwest", 90: "west", 135: "northwest", 180: "north", 225: "northeast", 270: "east", 315: "southeast"}
def lost(h): h.no_units = True; h.faults["heatpump"] = "dead"
def passive(h): h.no_units = True; h.faults["heatpump"] = "runs, does nothing"; h.open_windows = True      # SYS-016: no cooling, windows and shades only; dryer and lamps run as on any day
for b in BOTH:
    for lat, site in ((33, "Atlanta"), (47, "Seattle")): case("vt23", f"SYS-016: clear 15 C day at {lat} degrees north", b, site=site, start="2024-03-21", days=1.0, before=0.0, clear=lat, hold=(15, .5), t_room=21.0, c=dict(do=[(0, passive)]), series=b == SHORT)
    for turn, name in HEAD.items():
        case("vt23", f"cooling lost at noon in Phoenix, glass to the {name}", b, site="Phoenix", start="2023-07-20", days=1.0, turn=turn, c=dict(do=[(12, lost)]))
        case("vt23", f"SYS-016 with the glass to the {name}, 33 degrees north", b, site="Atlanta", start="2024-03-21", days=1.0, before=0.0, clear=33, hold=(15, .5), turn=turn, t_room=21.0, c=dict(do=[(0, passive)]))
for b in BOTH: case("vt23", "cooling lost at noon in Phoenix, whole day 2.5 C hotter (50 C)", b, site="Phoenix", start="2023-07-20", days=1.0, wx=lambda w: w.__setitem__("temp_air", w["temp_air"] + 2.55), c=dict(do=[(12, lost)]))
case("vt23", "SYS-016: 47 degrees north, lamps off", SHORT, site="Seattle", start="2024-03-21", days=1.0, before=0.0, clear=47, hold=(15, .5), t_room=21.0, c=dict(do=[(0, passive), (0, fault(GDN={"out": {"lamps_a": 0, "lamps_b": 0}}))]))


def one(i):
    c = dict(CASES[i]); g, name, series = c.pop("group"), c.pop("name"), c.pop("series", False); t = time.time(); days = c["days"]; h = run(**c); r, hourly, q = read(h, days); r = dict(group=g, case=name, trailer=c["body"]) | r; r["breaks"] = breaks(r)
    if g == "vt10":
        end = 19.0; after = q[q.t >= end]; over = after.rh_room > .60; r["rh_peak_pct"] = 100 * q.rh_room[(q.t >= 18) & (q.t < 21)].max(); r["rh_before_pct"] = 100 * q.rh_room[(q.t >= 17) & (q.t < 18)].mean(); first = after.t[~over]; r["minutes_to_60"] = 60 * (first.iloc[0] - end) if len(first) else np.nan; r["over_60_after_an_hour"] = bool((after.rh_room[(after.t >= end + 1) & (after.t < 24)] > .60).any())
    if g == "dinner": e = q[(q.t >= 18) & (q.t < 24)]; r |= dict(evening_rh_before_pct=100 * q.rh_room[(q.t >= 17) & (q.t < 18)].mean(), evening_rh_high_pct=100 * e.rh_room.max(), evening_over_60_h=float((e.rh_room > .6).sum() * 30 / 3600), evening_room_high_c=e.t_room.max(), evening_co2_ppm=e.co2.max())
    if g == "move": a = q[q.t >= 17.85]; warm = a.t[a.t_room >= 18]; r |= dict(ready_lamp_pct_of_drive=100 * q.ready[(q.t > 13.2) & (q.t < 17.8)].mean(), room_on_arrival_c=a.t_room.iloc[0], garden_on_arrival_c=a.t_garden.iloc[0], rh_on_the_road_pct=100 * q.rh_room[(q.t > 13) & (q.t < 17.85)].max(), minutes_to_18_c=60 * (float(warm.iloc[0]) - 17.85) if len(warm) else np.nan)
    if g == "vt12": x = q.t[q.fresh * 200 < 12]; r["days_of_water"] = float(x.iloc[0]) / 24 if len(x) else np.nan; x = q.t[q.grey >= .949]; r["days_to_grey_full"] = float(x.iloc[0]) / 24 if len(x) else np.nan; x = q.t[q.waste >= .949]; r["days_to_waste_full"] = float(x.iloc[0]) / 24 if len(x) else np.nan
    if g == "vt23": m = (q.t_room + q.t_mass) / 2; r["felt_high_c"] = float(m.groupby((q.t - 1e-6) // 1).mean().max()); x = q.t[(q.t > 12) & (q.t_room >= 30)]; r["minutes_to_30c_after_noon"] = 60 * (float(x.iloc[0]) - 12) if len(x) else np.nan
    if g == "3am": a = q[q.t >= 3]; r |= dict(room_at_3_c=a.t_room.iloc[0], room_at_7_c=a.t_room[a.t <= 7].iloc[-1], room_at_noon_c=a.t_room.iloc[-1], bed_co2_3_to_7=a.co2_bed[a.t <= 7].max(), told_minutes=60 * (float(a.t[a.told > 0].min()) - 3) if (a.told > 0).any() else np.nan)
    if series: (HERE / "series").mkdir(exist_ok=True); hourly.drop(columns=["h"]).round(3).to_csv(HERE / "series" / f"{g}, {name}, {c['body']}.csv".replace(" ", "_").replace(",", "").replace(":", ""), index=False)
    r["seconds"] = time.time() - t; return i, r


def main(only):
    todo = [i for i, c in enumerate(CASES) if not only or c["group"] in only]; rows = {}; order = sorted(todo, key=lambda i: -(CASES[i]["days"] + CASES[i].get("before", 1)) * 30 / CASES[i].get("dt", 30))
    with ProcessPoolExecutor(4) as pool:
        for i, r in pool.map(one, order): rows[i] = r; print(f"{r['seconds']:5.0f} s  {r['group']:8} {r['case']} [{r['trailer']}]: {r['breaks'] or 'within every limit checked'}{'  RULES: ' + r['broken_control_rules'] if r['broken_control_rules'] else ''}", flush=True)
    new = pd.DataFrame([rows[i] for i in todo]).drop(columns="seconds"); f = HERE / "results.csv"
    if only and f.exists(): old = pd.read_csv(f); new = pd.concat([old[~old.group.isin(only)], new])
    keys = {(c["group"], c["name"], c["body"]): n for n, c in enumerate(CASES)}; new["n"] = [keys.get(k, 999) for k in zip(new.group, new.case, new.trailer)]; new[new.n < 999].sort_values("n").drop(columns="n").round(3).to_csv(f, index=False)


if __name__ == "__main__": main(sys.argv[1:])
