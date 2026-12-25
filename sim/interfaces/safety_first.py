# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums and tables of logic for the first test procedures (interfaces/test-procedures.md): stale air, carbon monoxide, smoke, a cool bed.
python sim/interfaces/safety_first.py [--write]     (seconds, plain Python)
CALCULATED from ASSUMED inputs, before the body is known. Each zone is fully mixed, so this never replaces CONTAM or a fire model. --write renews safety_first.csv."""
import csv, itertools, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; G = 9.81
IN = dict(
    house_m3=34.0,          # params/th01.yaml air.volume, OLD bumper-pull body
    bed_m3=7.2,             # reports/gate-2/interior.md, raised bed place of the present gooseneck
    leak_per_h=0.2,         # params/th01.yaml air.leakage
    out_ppm=420.0,          # outdoors
    co2_rest=0.0104,        # L/s from two people awake at rest, reports/gate-1/dark-days-and-damp.md (branch gate1/dark-days)
    co2_asleep=0.007,       # L/s from two sleepers, reports/gate-2/interior.md
    vent_m2=0.06, vent_high_m=0.3,      # hand vent 300 x 200 mm, reports/gate-2/interior.md; standing upright, middle 1.50 m above the floor
    win_m2=0.53, win_high_m=0.68, win_above_vent_m=0.29,      # one bed window wide open, 0.78 x 0.68 m clear; glass 1,390 to 2,190 mm above the floor, interior/concepts.yaml
    wake_min=10.0)          # from the alarm to an open vent. SAF-14 allows 1 minute for the opening itself
CD = 0.6                    # flow through a sharp opening


def two(low, high, height, dk, t=295.0): return 1000 * CD * low * high / math.hypot(low, high) * math.sqrt(2 * G * height * abs(dk) / t)      # L/s through a low and a high opening
def pair(area_each, height, dk, t=295.0): return two(area_each, area_each, height, dk, t)
def single(area, height, dk, t=295.0): return 1000 * CD * area / 3 * math.sqrt(G * height * abs(dk) / t)          # L/s in and out through one opening
def curtain(gap_m2): return pair(gap_m2 / 2, 1.2, 2.0)       # bed place against room, 2 K warmer, half the gap low and half high


def step(cb, cr, dt, co2, bed_fresh, bed_room, room_fresh, mix, leak, i=IN):
    """ppm at the bed and in the rest after dt seconds. bed_fresh: outdoor air blown to the bed. bed_room: room air blown to the bed. Air leaves by way of the room."""
    o = i["out_ppm"]; vb = i["bed_m3"] * 1000; vr = (i["house_m3"] - i["bed_m3"]) * 1000
    b = co2 * 1e6 + bed_fresh * (o - cb) + (bed_room + mix) * (cr - cb); r = bed_fresh * (cb - cr) + (room_fresh + leak) * (o - cr) + (bed_room + mix) * (cb - cr)
    return cb + b * dt / vb, cr + r * dt / vr


def steady(co2, bed_fresh, bed_room, room_fresh, mix, leak, i=IN):
    """The same balance solved by hand for the end state."""
    o = i["out_ppm"]; x = bed_room + mix; q = room_fresh + leak
    cr = o + co2 * 1e6 / (q + bed_fresh); return (co2 * 1e6 + bed_fresh * o + x * cr) / (bed_fresh + x), cr


def night(co2, flows, gap, leak_share=1.0, start=None, vent=0.0, window=0.0, hours=8.0, i=IN):
    """Eight hours. vent, window: L/s of outdoor air that the opened vent brings to the room, and the opened window to the bed, from wake_min after 2,000 ppm at the pillow."""
    leak = i["leak_per_h"] * i["house_m3"] / 3.6 * leak_share; mix = curtain(gap); cb, cr = start or (i["out_ppm"],) * 2; t = {}; peak = cb; rang = None; dt = 5.0
    for k in range(int(hours * 3600 / dt)):
        for lim in (2000, 2500, 5000):
            if cb >= lim: t.setdefault(lim, k * dt / 3600)
        if cb >= 2000 and rang is None: rang = k * dt
        on = rang is not None and k * dt >= rang + i["wake_min"] * 60
        cb, cr = step(cb, cr, dt, co2, flows[0] + on * window, flows[1], flows[2] + on * vent, mix, leak, i); peak = max(peak, cb)
    return dict(end=cb, room_end=cr, peak=peak, **{f"h_to_{l}": t.get(l) for l in (2000, 2500, 5000)})


FLOWS = {  # bed from outdoors, bed from the room, room from outdoors, L/s
    "both fans, 10 of 15 L/s to the bed": (10, 0, 5), "one fan stopped, two thirds of 7.5 L/s to the bed": (5, 0, 2.5), "one fan stopped, bed fan adds 5 L/s of room air": (5, 5, 2.5),
    "one fan stopped, bed fan brings 10 L/s from outdoors": (10, 0, 0), "15 L/s to the room only, no duct": (0, 0, 15), "all fans stopped": (0, 0, 0),
    # since 2026-12-25 all fresh air enters the rooms and the bed fan moves room air, ICD-03
    **{f"{n}, all to the rooms, bed fan moves {x} L/s of room air": (0, x, q) for n, q in (("both fans", 15), ("one fan stopped", 7.5)) for x in (10, 20)},
    "both fans, all to the rooms, bed fan stopped": (0, 0, 15)}
GAPS = {"door, gap 100 cm2": 0.01, "curtain, gap 0.5 m2": 0.5}


def stale_air():
    rows = []
    for who in ("co2_asleep", "co2_rest"):
        for (n, f), (g, gap) in itertools.product(FLOWS.items(), GAPS.items()):
            s = night(IN[who], FLOWS["both fans, 10 of 15 L/s to the bed"], gap); start = (s["end"], s["room_end"])
            rows.append(dict(table="stale air", people=who[4:], case=n, bed=g, **night(IN[who], f, gap, start=start)))
        for n, (v, w) in vents().items():
            s = night(IN[who], FLOWS["both fans, 10 of 15 L/s to the bed"], .5); rows.append(dict(table="stale air", people=who[4:], case=f"all fans stopped; {n}", bed="curtain, gap 0.5 m2", **night(IN[who], (0, 0, 0), .5, start=(s["end"], s["room_end"]), vent=v, window=w)))
    return rows


def vents():
    """L/s to the room and to the bed, still air. A wide window swaps air by itself: warm out at its top, cool in at its bottom."""
    a, h, w = IN["vent_m2"], IN["vent_high_m"], IN["win_m2"]; o = {}
    for k in (2, 10):
        o[f"hand vent alone, {k} K warmer inside"] = (single(a, h, k), 0.0)
        o[f"hand vent, and a bed window open only as wide as the vent, {k} K warmer inside"] = (pair(a, IN["win_above_vent_m"], k), 0.0)
        o[f"one bed window wide open, {k} K warmer inside"] = (0.0, single(w, IN["win_high_m"], k))
    return o


# ---- carbon monoxide: one room, fully mixed ---------------------------------------------------------------------------
ALARM = {70: (60, 240), 150: (10, 50), 400: (4, 15)}     # minutes, shortest and longest a UL 2034 alarm may wait. SOURCED: US CPSC staff memo on petition CP 25-1, table 2. At 30 ppm it must stay silent for 30 days
def co_end(ml_s, fresh): return ml_s / fresh * 1000                                     # ppm in the end, L/s of fresh air
def co_source(ppm, fresh): return ppm * fresh / 1000                                    # mL/s that ends at this level
def hours_to_clear(a, b, fresh, i=IN): return i["house_m3"] * 1000 / fresh * math.log(a / b) / 3600


def carbon_monoxide():
    leak = IN["leak_per_h"] * IN["house_m3"] / 3.6; rows = []
    for n, q in (("both fans", 15 + leak), ("one fan", 7.5 + leak), ("fans stopped", leak)):
        rows.append(dict(table="carbon monoxide", case=n, fresh_l_s=q, source_for_9_ppm_ml_s=co_source(9, q), source_for_70_ppm_ml_s=co_source(70, q), h_from_400_to_9_ppm=hours_to_clear(400, 9, q), h_from_70_to_9_ppm=hours_to_clear(70, 9, q)))
    clean = dict(IN, out_ppm=0.0)
    for n, f in (("both fans", (10, 0, 5)), ("one fan", (5, 0, 2.5)), ("fans stopped", (0, 0, 0))):      # the same, with the fumes let out at the bed: how small a leak ends at 9 ppm at the pillow
        for g, gap in GAPS.items(): rows.append(dict(table="carbon monoxide", case=n + ", leak at the bed", bed=g, source_for_9_ppm_ml_s=9 / steady(1e-3, *f, curtain(gap), leak, clean)[0]))
    return rows


# ---- smoke, carbon monoxide, fans, heater: the rule of M-28 with one part failed ----------------------------------------
FAULTS = ("none", "smoke alarm 1 dead", "CO alarm 1 dead", "shared alarm battery flat", "controls dead", "all house power lost", "fan 1 dead", "smoke output stuck on", "smoke output stuck off", "fan relay stuck on",
          "back-up starter turns fan 2 on again", "CO output to the heater lost", "CO output to the fans lost", "heater board ignores stops")
# ICD-07 on 2026-12-24: smoke goes to the controls, one of each alarm counted, all on one battery (interfaces/loads.yaml), one board stops the heater
AS_DRAWN = dict(wired=False, linked=False, own_battery=False, series=False, fuel_valve=False)
# wired: contacts of the smoke alarms go to the fan relays. linked: two of each alarm, each sounds for both and has its own contacts. own_battery: one in each alarm.
# series: two relays in a row stop ALL fans that move air, one from each smoke alarm, behind the back-up starter. fuel_valve: shut by the second CO alarm
PROPOSED = dict(wired=True, linked=True, own_battery=True, series=True, fuel_valve=True)


def house(smoke, co, fault, wired, linked, own_battery, series, fuel_valve, smoke_wins=True):
    """fans: 0 off, 1 low, 2 full. Everything else that moves air, the bed's supply fan and the room unit, hangs on the same stop. No time and no memory: "off until reset" is NOT tested here."""
    heard = own_battery or fault != "shared alarm battery flat"; s = smoke and heard and (fault != "smoke alarm 1 dead" or linked); c = co and heard and (fault != "CO alarm 1 dead" or linked)
    power = fault != "all house power lost"; ctl = power and fault != "controls dead"; hold = s and (wired or ctl)
    if fault == "smoke output stuck on": hold = True
    if fault == "smoke output stuck off": hold = s and linked and wired
    if fault in ("fan relay stuck on", "back-up starter turns fan 2 on again"): hold = hold and series
    if not smoke_wins and c: hold = False
    fans = 0 if hold or not power else 2 if c and (fault != "CO output to the fans lost" or linked) else 1
    stop = (c and fault not in ("CO output to the heater lost", "heater board ignores stops")) or (fuel_valve and c)
    return dict(smoke_alarm=s, co_alarm=c, fans=fans, heater=not stop)


def broken(smoke, co, o):
    bad = []
    if smoke and not o["smoke_alarm"]: bad.append("smoke and no smoke alarm")
    if co and not o["co_alarm"]: bad.append("carbon monoxide and no alarm")
    if smoke and o["fans"]: bad.append("fans feed a fire")
    if co and o["heater"]: bad.append("heater still burns")
    if co and not smoke and o["fans"] < 2: bad.append("carbon monoxide without full fans")
    if not smoke and not co and not o["fans"]: bad.append("fans off without a fire")
    return bad


def logic(design, **k): return {(s, c, f): (house(s, c, f, **design, **k), broken(s, c, house(s, c, f, **design, **k))) for s, c, f in itertools.product((False, True), (False, True), FAULTS)}
def smoke_table(): return [dict(table="smoke logic", design=n, smoke=s, co=c, fault=f, fans_on=o["fans"], heater_on=o["heater"], broken="; ".join(b)) for n, d in (("as drawn", AS_DRAWN), ("proposed", PROPOSED)) for (s, c, f), (o, b) in logic(d).items()]


# ---- one place at 35 C with 50 C outside --------------------------------------------------------------------------------
def cool_bed(out=50.0, room=53.0, bed=35.0, fresh=10.0, ua=7.4, people=150.0, mix=0.0, wall=3.0 * 2.5):
    """W of cooling at the worst moment. ua: 22 m2 of raised part at 0.29 W/m2K and 1 W/K for glass, ASSUMED, no sun counted. wall: W/K from the hot room through 3 m2 of thin wall or door at 2.5 W/m2K, ASSUMED. mix: L/s swapped with the hot room."""
    a = lambda q, dk: q * 1.1 * 1.007 * dk; return dict(people=people, shell=ua * (out - bed), from_room=wall * (room - bed), fresh_air=a(fresh, out - bed), room_air=a(mix, room - bed), total=people + ua * (out - bed) + wall * (room - bed) + a(fresh, out - bed) + a(mix, room - bed))


def bed_table(): return [dict(table="cool bed", case=n, **cool_bed(mix=m)) for n, m in (("closed off from the room", 0.0), ("door with 100 cm2 of gap, 18 K", pair(.005, 1.2, 18.0)), ("curtain with 0.5 m2 of gap, 18 K", pair(.25, 1.2, 18.0)))]


if __name__ == "__main__":
    rows = stale_air() + carbon_monoxide() + smoke_table() + bed_table(); keys = list(dict.fromkeys(k for r in rows for k in r)); show = lambda v: "" if v is None else f"{v:.3g}" if isinstance(v, float) and v < 100 else f"{v:.0f}" if isinstance(v, float) else v
    out = [{k: show(v) for k, v in r.items()} for r in rows]
    for r in out:
        if r["table"] != "smoke logic" or r["broken"]: print(" | ".join(f"{k}={v}" for k, v in r.items() if k != "table"))
    print({k: [round(x, 1) for x in v] for k, v in vents().items()}, "curtain", {k: round(curtain(v), 1) for k, v in GAPS.items()})
    if "--write" in sys.argv:
        with open(HERE / "safety_first.csv", "w", newline="\n", encoding="utf-8") as h: w = csv.DictWriter(h, keys, lineterminator="\n"); w.writeheader(); w.writerows(out)
