# SPDX-License-Identifier: GPL-3.0-or-later
"""The cheapest fix for each failure of the first version, one at a time and then together, and the runs that were missing: SYS-003, heat stress, deep cold on shore power, months with the ground panels off in the wet.
    python sim/twin/fixes.py               all, about 5 minutes on 4 cores        python sim/twin/fixes.py heat water      only those problems
Writes fixes.csv, one line per run. A fix is a change on paper: nothing here is in the control code or in any drawing yet. SIMULATED from ASSUMED inputs."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import stories as S
import physics as X
T, H, L, HERE, SHORT = S.T, X.H, S.L, S.HERE, S.SHORT; AID = T.AID
DEW_JOINT = .72      # least temperature share of the chosen joints, the corner of two walls and floor (0.720) and the inverter bay (0.721), sim/shell-joints/joints.csv


# ---- the fixes. Each takes the house and changes it; the text says what it costs the people
def lamps_wait(h):                 # garden lamps off while the dryer is not allowed to run
    def change(h, out, say):
        if h.bus.get(h.now, f"shed_{h.garden_half}", 1) >= 2: out.update(lamps_a=0, lamps_b=0)
    h.advise("GDN", change)
def lamps_yield(h):                # half A's lamps off while the garden side draws much on half B
    def change(h, out, say):
        if h.garden_w > 500: out.update(lamps_a=0)
    h.advise("GDN", change)
def _dry(h, when):
    def change(h, out, say):
        now = when(h); h.dry_to = .45 if now else None
        if now and h.bus.get(h.now, f"shed_{h.garden_half}", 1) < 2 and h.bus.get(h.now, "strict") is not True and h.rh > .46 and h.knob not in ("TRAVEL", "EMERGENCY"): out["dehum"] = True
    h.advise("CLM", change)
def night_drying(h): _dry(h, lambda h: not 6 <= h.now / 3600 % 24 < 22)
def sun_drying(h): _dry(h, lambda h: sum(h.pv(h.now).values()) > 1500 and h.charge_of[h.garden_half] > .5)
def _follow(h):                    # controls read the battery half that feeds a machine now, not the one that did on paper
    seen = lambda h, k: {"shed_a": "shed_b" if h.room_unit_on_b else "shed_a", "shed_b": f"shed_{h.garden_half}"}.get(k, k); c = h.ctl["CLM"]; old = c.step
    c.step = lambda now, s, bus: old(now, s, T.Seen(bus, lambda k: seen(h, k)))
    def unit(h, out, say):
        if h.room_unit_on_b: hot = h.t_room > L.CFG["power"]["strict_cool_above"]; out["room_unit"] = say["shed_b"] < (4 if hot else 3)
    h.advise("PWR", unit, lambda h, k: "nobody says this" if k == "hp_hard" and h.room_unit_on_b else k)      # a hard-working room unit holds back the water heater only on its own half
def gives_power(h, x): return h.on[x] and not h.cut[x] and not {f"half_{x}", f"inverter_{x}"} & {k for k, v in h.faults.items() if v == "dead"} and bool(h.out["PWR"].get(f"inverter_{x}", True))
def _change(h, what, limit=.45, gap=.20, wait=1800, stuck=None, cook=.25):
    """Change-over switches, never two halves at once. In this order: a half without voltage is left at once and never chosen. Somebody wants the hob: the room unit goes to A at once if A is above `cook`; the hob stays
    refused until it is there. Else, at most every `wait` seconds: to the fuller half if that is `gap` ahead and above `limit`; home again when B falls 5 points under the limit and A is fuller. The unit rests 180 s at every change.
    With a garden switch the water heater waits while the garden machines are on half A. stuck: hour after which nothing moves any more."""
    _follow(h); h.lock = True; old = h.step
    def step(dt):
        soc = h.charge_of; at = "ab"[h.room_unit_on_b]; new = at, h.garden_half; live = {x: gives_power(h, x) for x in "ab"}; d = soc["b"] - soc["a"]; rich = "b" if d > 0 else "a"; may = abs(d) > gap and soc[rich] > limit and all(live.values()); waited = h.now - h.t_moved >= wait
        if "room" in what:
            if not live[at]: new = "ba"[at == "b"] if live["ba"[at == "b"]] else at, new[1]
            elif h.wants_hob: new = "a" if at == "b" and live["a"] and soc["a"] > cook else at, new[1]
            elif waited and at == "b" and soc["b"] <= limit - .05 and d < 0 and live["a"]: new = "a", new[1]
            elif waited and may and at != rich: new = rich, new[1]
        if "garden" in what and new[0] == at:
            if not live[h.garden_half] and live["ba"[h.garden_half == "b"]]: new = at, "ba"[h.garden_half == "b"]
            elif waited and h.garden_half == "a" and soc["a"] <= limit - .05 and live["b"]: new = at, "b"
            elif waited and may and h.garden_half != rich: new = at, rich
        if new != (at, h.garden_half) and not (stuck is not None and h.hours() > stuck):
            if new[0] != at: h.t_stop = h.now
            h.room_unit_on_b, h.garden_half = new[0] == "b", new[1]; h.t_moved = h.now; h.moves += 1
        old(dt)
    h.step = step
def garden_changes(h): _change(h, ("garden",))
def room_changes(h): _change(h, ("room",))
def both_change(h): _change(h, ("room", "garden"))
def gap_08(h): _change(h, ("room",), gap=.08)
def lamps_on_a(h): h.lamp_share = {"a": 1.0, "b": 0.0}
def lamps_on_b(h): h.lamp_share = {"a": 0.0, "b": 1.0}
def heater_on_b(h): h.heater_on_b = True      # waits while the hob runs
def roof_even(h): h.panels["roof"] = {"a": 3, "b": 3}
def roof_4_2(h): h.panels["roof"] = {"a": 4, "b": 2}
def pair_moves(h, gap=.05, hours=4):   # three pairs on the roof: one fixed to each half, the third goes to the emptier half, at most twice in a calendar day and `hours` apart; a dead half is left at once and never chosen
    h.panels["roof"] = {"a": 2, "b": 4}; old = h.step; state = dict(on="b", t=-1e9, day=-1, n=0); h.pair_moves = 0
    def step(dt):
        day = int((h.base_hour + h.hours()) // 24); live = {x: h.faults.get(f"half_{x}") != "dead" and not h.cut[x] for x in "ab"}; at = state["on"]; other = "ba"[at == "b"]; soc = h.charge_of
        if day != state["day"]: state.update(day=day, n=0)
        if (not live[at] and live[other]) or (live[other] and state["n"] < 2 and h.now - state["t"] >= hours * 3600 and soc[at] - soc[other] > gap):
            state.update(on=other, t=h.now, n=state["n"] + 1); h.pair_moves += 1; h.panels["roof"] = {other: 4, at: 2}
        old(dt)
    h.step = step
def savings(h): h.spared += 2300 / 24; h.tank_loss = .45      # about 2.7 kWh a day in all, as reports/gate-3/power-balance.md of the electrical design has it: valves, server, cooking, refrigerator, air exchanger, inverters 2.3 (taken evenly), a foam jacket on the hot tank the rest
def no_garden(h): h.thirst = 0.0; h.spared += 400 / 24; no_lamps(h)      # half of the pumps are the garden's
def limit_35(h): _change(h, ("room",), limit=.35)
def limit_55(h): _change(h, ("room",), limit=.55)
def wait_10(h): _change(h, ("room",), wait=600)
def wait_120(h): _change(h, ("room",), wait=7200)
def stuck_room_on_b(h): _follow(h); h.lock = h.room_unit_on_b = True      # the hob stays refused: no hot meals
def cook_10(h): _change(h, ("room",), cook=.10)
def cook_40(h): _change(h, ("room",), cook=.40)
def early(h):                      # the strict Energy saver by itself as soon as a half is under 35%, until both are over 60%
    old = h.step
    def step(dt):
        low = min(h.charge_of.values()); h.strict = low < (.60 if h.strict else .35); old(dt)
    h.step = step
def no_lamps(h): h.advise("GDN", lambda h, out, say: out.update(lamps_a=0, lamps_b=0))
def post_garden(h): post(h, .50, .65)
def post(h, low_at=.20, full_at=.80):                       # somebody plugs in at a post, 1,440 W, when a half falls under 20%, and leaves it in until both are at 80%
    old = h.step; h.calls = 0; h.shore_w = 1440.0
    def step(dt):
        low = [h.charge_of[x] for x in "ab" if h.faults.get(f"half_{x}") != "dead"]
        if not h.shore and min(low) < low_at: h.shore = True; h.calls += 1
        elif h.shore and min(low) >= full_at: h.shore = False
        old(dt)
    h.shore = False; h.step = step
def store_3(h): h.store = 3.0
def store_6(h): h.store = 6.0
def ground_follows(h):             # one of the two ground arrays goes to the charger of the emptier half: a switch between panels and chargers, at most every 30 minutes
    old = h.step
    def step(dt):
        d = h.charge_of["b"] - h.charge_of["a"]
        if h.now - h.t_plug >= 1800 and abs(d) > .05: h.panels["ground"] = {"a": 8, "b": 0} if d > .25 else {"a": 0, "b": 8} if d < -.25 else {"a": 4, "b": 4}; h.t_plug = h.now
        old(dt)
    h.step = step
def ground_by_hour(h): h.dry_ground = "dry_hour"
def strict_now(h): h.strict = True
def diesel_first(h):               # in Energy saver the diesel heater holds 17 to 18.5 C itself, instead of starting at 14.5 or 15; the room unit heats only when it cannot
    state = dict(on=False, t=-1e9); C = L.CFG["climate"]      # with the control code's own shortest run and rest
    def change(h, out, say):
        if h.knob != "SAVER" and h.bus.get(h.now, "strict") is not True: return
        ok = h.fuel > .05 and h.faults.get("backup") != "dead" and not h.co_latch and h.smoke_t0 is None
        want = ok and h.t_room < (18.5 if state["on"] else 17.0)
        if want != state["on"] and (h.now - state["t"] >= (1800 if state["on"] else 600) or not ok): state.update(on=want, t=h.now)
        if ok: out["backup"] = state["on"]; out["hp"] = "off" if out["hp"] == "heat" else out["hp"]
    h.advise("CLM", change)
def warm_tanks(h): h.tanks_by_air = True
def door_fan(h): h.door_fan = True
def no_loop(h): h.box_loop = False
def big_loop(h): h.loop_scale = 2.4
def hood_when_dry(h):              # hood stays off while the outdoor air holds more water than the air inside
    def change(h, out, say):
        if h.at("wo", h.now, True) > h.w: out["hood_ok"] = False
    h.advise("CLM", change)
def by_shore(h): h.shore_heaters = True
TEXT = {"none": "", "lamps_wait": "Fewer lamp hours on days with an empty battery", "lamps_yield": "Far fewer lamp hours, less food", "night_drying": "Dryer noise at night, more power", "sun_drying": "Nothing noticed; dryer runs more by day", "garden_changes": "One more switch box; nothing noticed", "room_changes": "One more switch box; nothing noticed", "both_change": "Two more switch boxes; nothing noticed", "lamps_on_a": "Rewiring only", "lamps_on_b": "Rewiring only", "heater_on_b": "Rewiring; hot water waits while the hob runs", "roof_even": "Rewiring; strings of three", "roof_4_2": "Rewiring only", "ground_follows": "Two switches between ground panels and chargers; nothing noticed", "ground_by_hour": "Somebody checks the ground and sets out the panels in the morning, every day",
        "strict_now": "From the first hour: no showers, no garden lamps, one hot meal a day, two hours of internet", "diesel_first": "Burns diesel instead of electricity, about 5 L a day in deep cold", "warm_tanks": "Small fan and duct; the diesel heater does the warming", "door_fan": "Two openings to the garden that never shut, fan noise when it is hot; must stay off on a refrigerant leak", "no_loop": "No loop between battery and rooms", "big_loop": "A bigger loop, 3.6 W/K", "hood_when_dry": "Smell and frying fumes stay inside on warm wet evenings", "pair_moves": "One switch for two of the six roof panels; nothing noticed", "savings": "Nothing noticed: a foam jacket on the hot tank, fewer electronics always on", "post_garden": "Somebody plugs in at a post as soon as a half is under 50%, so that the garden lamps never go off, and unplugs at 65%", "no_garden": "No garden at all", "early": "Below 35%: no showers, no garden lamps, one hot meal a day, two hours of internet", "no_lamps": "No garden lamps, only daylight crops and mushrooms", "post": "Somebody plugs in at a post as soon as a half is under 20%", "store_3": "Materials that store less", "store_6": "Materials that store more", "by_shore": "Two fixed heaters, a post with 30 A, no hot water while both run"}


# ---- the failures: group, name, run, which fixes
def dark(site, month):
    d = H.weather(site); g = d[d.month == month].groupby("hour")[["temp_air", "wo", "pressure"]].mean()
    def change(w):
        n = len(w["temp_air"]) // 24
        for c in g: w[c] = np.tile(g[c].to_numpy(), n + 1)[:len(w[c])].astype(float)
        for c in ("g_room", "g_garden", "other", "sun_mol", "mol", "flat", "tilt50", "south", "lamp", "vapor_kg"): w[c] = w[c] * 0.0
        w["shade"] = w["shade"] * 0 + 1.0
    return change
R = []
def add(problem, case, fixes, body=SHORT, cost=None, **k): R.append(dict(problem=problem, case=case, fix=" + ".join(f if isinstance(f, str) else f[0] for f in fixes) or "none", fixes=[f if isinstance(f, str) else f[1] for f in fixes], trailer=body, cost=cost, **k))
WEEK = dict(site="Atlanta", start="2024-04-15", days=3, c=dict(service=(0, 1, 2))); ALL_DAY = ("lamps_wait", "sun_drying", "room_changes")
for f in ((), ("lamps_wait",), ("lamps_yield",), ("night_drying",), ("sun_drying",), ("room_changes",), ("garden_changes",), ("both_change",), ("post",), ALL_DAY, ("store_3",), ("store_6",)): add("weekday", "plain weekday, Atlanta 15 to 17 April", f, **WEEK)
for f in ((), ALL_DAY): add("weekday", "plain weekday, Atlanta 15 to 17 April, eight ground panels on dry days", f, ground=True, **WEEK)
SNOW = {**S.COLD, "snow": True, "c": S.full}; ALL_SNOW = ("strict_now", "warm_tanks", "room_changes")
for f in ((), ("strict_now",), ("warm_tanks",), ("room_changes",), ALL_SNOW, ("post",)): add("snow", "coldest week, Minneapolis, no sun on any panel", f, **SNOW)
for f in ((), ("room_changes",), ALL_SNOW, ("post",)): add("snow", "coldest week, Minneapolis, roof swept every morning", f, **{**SNOW, "snow": False})
add("snow", "coldest week, Minneapolis, roof swept, eight ground panels on dry days", (), **{**SNOW, "snow": False, "ground": True})
HEAT = S.HOT | dict(c=dict(people=0)); HOME = {**S.HOT, "knob": "HOME", "people": 2, "c": dict(service=(2, 4, 6))}; DEAD = (60, S.fault(heatpump="dead")); ALL_HEAT = ("room_changes", "door_fan")
WHO = {"nobody home": HEAT, "two at home": HOME, "six at dinner every evening": {**HOME, "c": dict(service=range(7), guests=[(24 * d + 18, 24 * d + 23, 6) for d in range(7)])}}
def but(k, *do, **more): return {**k, **more, "c": {**k["c"], "do": [*k["c"].get("do", ()), *do]}}
for who, k in WHO.items():
    for f in ((), ("room_changes",), ("roof_4_2",), ("roof_4_2", "lamps_on_b"), ("lamps_on_b", "heater_on_b"), ("post",)): add("heat", f"heat wave, {who}", f, **k)
    if who == "six at dinner every evening": continue
    for f in ((), ("room_changes",), ("door_fan",), ALL_HEAT): add("heat", f"heat wave, {who}, room unit dies on day 3 at noon", f, **but(k, DEAD))
    for x in "ab":
        for f in ((), ("room_changes",)): add("heat", f"heat wave, {who}, half {x.upper()} dies on day 3 at noon", f, **but(k, (60, S.fault(**{f"half_{x}": "dead"}))))
    for name, m in {"battery aged to 80%": dict(health=.8), "eight ground panels on dry days": dict(ground=True)}.items():
        for f in ((), ("room_changes",)): add("heat", f"heat wave, {who}, {name}", f, **but(k, **m))

# ---- where the battery stands. air: K warmer than the weather file; share of the loss that heats the packs
def near(air, share, windy=1.0, stop=None, warmer=None):
    def do(h):
        h.box_air, h.heat_share, h.windy, h.stop_at = air, share, windy, stop
        if warmer: h.place["warmer_w"] = warmer
    return do
SPOTS = {"usual": near(3.0, .5), "hard, air 5 K warmer, all the loss as heat, little wind": near(5.0, 1.0, .7)}
for place in ("outdoor air", "open cage", "outdoor unit"):
    for name, spot in SPOTS.items():
        for who in ("nobody home", "two at home"): add("place", f"Phoenix heat wave, {who}, {place}, {name}", ("room_changes",), place=place, **but(WHO[who], (-24, spot)))
    add("place", f"Phoenix heat wave, two at home, {place}, jacket left on", ("room_changes",), place=place, jacket=True, **but(HOME, (-24, SPOTS["usual"])))
    add("place", f"Phoenix heat wave, two at home, {place}, charging stops at {'50, the maker allows it' if place == 'open cage' else '41, our own stop'}", ("room_changes",), place=place, **but(HOME, (-24, near(3.0, .5, stop=50.0 if place == "open cage" else 41.0))))
    add("place", f"Phoenix heat wave, two at home, {place}, half A dead from day 3", ("room_changes",), place=place, **but(HOME, (-24, SPOTS["usual"]), (60, S.fault(half_a="dead"))))
    for name, k in {"jacket": {}, "jacket, warmer 90 W a half" if place == "open cage" else "jacket, wind": {"w": 90} if place == "open cage" else {"wind": 1.5}, "no jacket": dict(jacket=False), "no jacket, wind": dict(jacket=False, wind=1.5)}.items():
        k = dict(k); spot = near(0.0, .5, k.pop("wind", 1.0), warmer=k.pop("w", None))
        for sky, m in {"roof swept": {}, "snow on the roof": dict(snow=True)}.items(): add("place", f"Minneapolis coldest week, {sky}, {place}, {name}", ("room_changes",), place=place, **but({**S.COLD, "c": S.full}, (-24, spot), **k, **m))
    if place != "open cage":
      for month in range(1, 13): add("place year", f"Phoenix, {month:02d}, {place}", (), place=place, site="Phoenix", start=f"2024-{month:02d}-04", days=14, dt=120, c=dict(service=tuple(range(14)), do=[(-24, near(3.0, .5))]), plan="winter" if month in (11, 12, 1, 2) else "full")
PLACES = {"Atlanta, 2 to 27 April 2024": dict(site="Atlanta", start="2024-04-02", days=26, dt=60, c=dict(service=tuple(range(26)))), "Atlanta, 5 to 25 July 2024": dict(site="Atlanta", start="2024-07-05", days=21, dt=60, c=dict(service=tuple(range(21)))), "Phoenix heat wave, two at home": HOME, "Denver, 2 to 27 January 2024": dict(site="Denver", start="2024-01-02", days=26, dt=60, plan="winter", knob="WINTER", c=dict(service=tuple(range(26))))}
for name, k in PLACES.items():
    for f in ((), ("roof_even",), ("pair_moves",), ("room_changes",), ("garden_changes",), ("both_change",), ("roof_even", "room_changes"), ("pair_moves", "room_changes"), ("pair_moves", "both_change"), ("post",), ("post", "roof_even"), ("post", "pair_moves"), ("post", "room_changes"), ("post", "roof_even", "room_changes"), ("post", "pair_moves", "room_changes")): add("halves", name, f, **k)

for name, k in PLACES.items():
    for f in ("room_changes", "limit_35", "limit_55", "wait_10", "wait_120", "gap_08", "cook_10", "cook_40", "stuck_room_on_b"): add("switch", name, (f,), cost="", **k)

def evening(problem, place, k, c, vents):
    def e(f, name="", cc={}, cost=None, body=SHORT): add(problem, place, [*f, *([(name, None)] if name else [])], body, cost, **k, vents=vents, fine=(16.9, 21, 10), c={**c, **cc})
    e(()); e(("hood_when_dry",)); e(("sun_drying",)); e(("room_changes",)); e(("store_3",)); e(("store_6",)); e((), "lids and a pressure pot", dict(lid=.4), "Cook with lids; less steam from dinner"); e((), "showers at 7 and 7:30 in the morning", dict(shower=(7.0, 7.5)), "No evening shower on a wet day")
    e(("hood_when_dry", "sun_drying", "room_changes")); e(("hood_when_dry", "sun_drying", "room_changes"), "lids and a pressure pot", dict(lid=.4), "Lids; smell stays inside on warm wet evenings"); e(("hood_when_dry", "sun_drying", "room_changes", "post"), "lids and a pressure pot", dict(lid=.4), "All of these, and a post when a half is low")
evening("damp", "two showers, then dinner, 22 C and rain, battery full at 17 h", S.WET, {**S.STEAMY, "do": [S.FRESH]}, False); evening("damp as left", "two showers, then dinner, 22 C and rain, battery as the day left it", S.WET, S.STEAMY, False); evening("six at dinner", "six at dinner, 22 C and wet", S.WET, S.SIX, True)

for name, cc, cost in (("normal", {}, ""), ("3 L less in every shower", dict(shower_min=2.25), "Water off while soaping"), ("6 L showers", dict(shower_min=1.5), "Short showers, water off while soaping"), ("a shower every second day", dict(shower_every=2), "Wash at the basin in between"), ("half flushes", dict(flush_min=.25), "A toilet that rinses with 1 L"), ("dry toilet", dict(flush_min=0), "A toilet to empty by hand"),
                       ("6 L showers every second day, half flushes", dict(shower_min=1.5, shower_every=2, flush_min=.25), "All of these"), ("no showers", dict(shower=()), "No showers at all"), ("12 L a day for both", dict(shower=(), ration=True), "Camping: drink, cook, wash hands, one flush")):
    add("water", "one filling in Atlanta in April, dirty water emptied", [(name, None)] if name != "normal" else [], cost=cost, shore_w=1440.0, site="Atlanta", start="2024-04-15", days=14 if "ration" in cc else 6, dt=5, c=dict(cc, do=S.EMPTY))
add("water", "one filling in Atlanta in April, dirty water emptied", [("normal, garden gives none back", None)], cost="", shore_w=1440.0, site="Atlanta", start="2024-04-15", days=5, dt=5, c=dict(do=[(0, lambda h: setattr(h, "no_dryer", True)), *S.EMPTY]))

ALL_DARK = ("strict_now", "diesel_first", "warm_tanks", "room_changes"); ELDER = dict(days=3, health=.8, knob="SAVER")
for site in H.SITES:
    for month in range(1, 13):
        for f in ((), ("strict_now",), ("diesel_first",), ALL_DARK): add("72 h", f"no sun for 72 h, average {pd.Timestamp(2024, month, 1):%B} day, {site}", f, site=site, start=f"2024-{month:02d}-10", plan="winter", dark=month, c=dict(service=(1, 2)), soc=1.0, t_room=19.0, before=0.0, dt=60, **ELDER)

UP = {"Phoenix": "2023-07-20", "Atlanta": "2025-07-29"}
for site, day in UP.items():
    for b in (SHORT,):
        add("people in the heat", f"two at home, everything works, {site} {day}", (), b, site=site, start=day, days=1.0, c={}); add("people in the heat", f"two at home, all cooling lost at noon, {site} {day}", (), b, site=site, start=day, days=1.0, c=dict(do=[(12, S.lost)]))
    add("people in the heat", f"two at home, both units lost at noon, no power either, {site} {day}", (), SHORT, site=site, start=day, days=1.0, c=dict(do=[(12, S.lost), (12, lambda h: h.faults.update(half_a="dead", half_b="dead"))]))
add("people in the heat", "two at home, all cooling lost at noon, Phoenix 2023-07-20 but 50 C", (), SHORT, site="Phoenix", start="2023-07-20", days=1.0, wx=lambda w: w.__setitem__("temp_air", w["temp_air"] + 2.55), c=dict(do=[(12, S.lost)]))

FROST = dict(site="Minneapolis", start="2023-02-02", days=1.5, plan="winter", knob="WINTER", shore_w=2880.0, c=dict(do=[(12, S.fault(backup="dead"))]))
for f in ((), ("by_shore",)): add("deep cold", "Minneapolis -29 C, on shore power, diesel heater dead from noon", f, **FROST)
add("deep cold", "Minneapolis -29 C, on shore power, diesel heater and room unit dead from noon", ("by_shore",), **{**FROST, "c": dict(do=[(12, S.fault(backup="dead", heatpump="dead"))])})

# ---- living alone or at a post, ten days of every month, the years 2023 to 2025 in turn. The small garden is the winter plan of the house model all year: 2.1 kWh of lamps a day, 3.2 L of vapour; full crops: 9 to 11 kWh and 19 L
HOUSE = ("room_changes",)
for site in H.SITES:
    for month in range(1, 13):
        cold = month in (11, 12, 1, 2); k = dict(site=site, start=f"{2023 + month % 3}-{month:02d}-10", days=10, dt=120, knob="WINTER" if cold else "HOME")
        for garden, plan, more in (("full crops", "full", ()), ("small garden", "winter", ()), ("no garden", "winter", ("no_garden",))):      # everybody served: a post for the lamps, showers and heat first, not when the battery is nearly empty
            kk = dict(k, knob="HOME" if plan == "full" else k["knob"], plan=plan, c=dict(service=tuple(range(10)), do=[] if cold and plan == "winter" else [(-24, lambda h: setattr(h, "winter", False))]))
            for power, f, m in (("six roof panels, nothing saved", (), {}), ("six roof panels, with the savings", ("savings",), {}), ("and eight on dry ground, with the savings", ("savings",), dict(ground=True))): add("year", f"{site}, {month:02d}, {garden}, {power}", ("post_garden", "pair_moves", *HOUSE, *f, *more), **kk, **m)
            if garden != "full crops": add("year", f"{site}, {month:02d}, {garden}, six roof panels, with the savings, never plugged in", ("pair_moves", *HOUSE, "savings", *more), **kk)

# ---- the ten days of every month against one whole year, 2024
def season(name):
    def do(h): h.knob = name; h.cans = 20.0
    return do
for site in H.SITES:
    for power, f in (("alone", ()), ("a post when low", ("post",))): add("whole year", f"{site}, 2024, small garden, six roof panels, {power}", (*f, *HOUSE), plan="winter", site=site, start="2024-01-02", days=360, dt=120, room_for=364, knob="WINTER", c=dict(service=tuple(range(360)), do=[(24 * d, season("WINTER" if pd.Timestamp(2024, 1, 2) + pd.Timedelta(days=d) < pd.Timestamp(2024, 3, 1) or pd.Timestamp(2024, 1, 2) + pd.Timedelta(days=d) >= pd.Timestamp(2024, 11, 1) else "HOME")) for d in range(0, 360, 10)]))

# ---- alone in the cold: what goes off first, when it warns, how long until people must have left
ALONE = {"Denver, 2 to 27 January 2024": dict(site="Denver", start="2024-01-02", days=26, dt=60, knob="WINTER", c=dict(service=tuple(range(26)))), "Minneapolis, 14 January to 3 February 2023": dict(site="Minneapolis", start="2023-01-14", days=21, dt=60, knob="WINTER", c=dict(service=tuple(range(21))))}
for name, k in ALONE.items():
    for garden in ("winter", "none"):
        for f in (HOUSE, (*HOUSE, "early"), (*HOUSE, "early", "diesel_first", "warm_tanks"), ("post", *HOUSE)): add("alone in the cold", f"{name}, {'small garden' if garden == 'winter' else 'no lamps at all'}", f if garden == "winter" else (*f, "no_lamps"), plan="winter", **k)


# ---- what people feel
def wet_bulb(t, rh): rh = np.clip(rh * 100, 1, 100); return t * np.arctan(.151977 * (rh + 8.313659) ** .5) + np.arctan(t + rh) - np.arctan(rh - 1.676331) + .00391838 * rh ** 1.5 * np.arctan(.023101 * rh) - 4.686035      # Stull 2011
def dew(t, rh): g = np.log(np.clip(rh, .01, 1)) + 17.62 * t / (243.12 + t); return 243.12 * g / (17.62 - g)
def bed_with_pad(q, h, eff=.75):
    """The bed space behind a curtain with 100 L/s of outdoor air through a wet pad, window at the bed shut: steady heat balance of sim/moisture/second_cooling.py on gate1/dark-days, with the twin's rooms. Sun on the bed's own window and shell taken as 100 W by day, ASSUMED."""
    k = X.H.val("sun", "u_window"); L_, W_, Z_ = 2.65, 2.146, 1.377; ua = (5.4 * .56 + (2 * L_ * Z_ + W_ * Z_ - .9) * .29) + .9 * k; opening = 4.0 * W_ * Z_; f = AID["wet_pad_l_s"] * 1.206
    to = q.t_out.to_numpy(); wo = np.array([h.at("wo", (x + 0.0) * 3600 + h.start, True) for x in q.h]); p = h.wx["pressure"][0]; sat = lambda t: np.array([H.wsat(a, p) for a in t]); wb = wet_bulb(to, wo / sat(to) * (1 + sat(to) / .622) / (1 + wo / .622)); ts = to - eff * (to - wb); w = wo + eff * (to - wb) * 1006 / 2.45e6 + .15 / 3600 / (AID["wet_pad_l_s"] * 1.2e-3)
    t = (f * ts + ua * to + 170 + 100 * (q.sun.to_numpy() > 200) + opening * q.t_room.to_numpy()) / (f + ua + opening); return t, wet_bulb(t, np.clip(w / sat(t), .01, 1.0))


KEEP = "rh_ok_pct room_low_c room_high_c battery_low_a_pct battery_low_b_pct cells_low_c cells_high_c tanks_low_c bed_co2_ppm meals_missed cold_showers over_inverter_h plugged_h shore_kwh_day battery_warmers_kwh_day cells_mean_c hot_water_kwh_day room_unit_kwh_day garden_side_kwh_day diesel_l plant_light_pct sun_used_kwh_day sun_wasted_kwh_day sun_blocked_kwh_day load_kwh_day battery_under_20_h half_cut_off_h caught_l_day plant_vapour_l_day water_l_day drinking_water_high_c energy_gap_pct broken_control_rules".split()
def one(i):
    c = dict(R[i]); head = {k: c.pop(k) for k in ("problem", "case", "fix", "trailer")}; names, cost, month = c.pop("fixes"), c.pop("cost"), c.pop("dark", None); fx = [globals()[n] for n in names if n]
    if cost is None: cost = "; ".join(TEXT[n] for n in names if n)
    if month:
        c["wx"] = dark(c["site"], month); c["people"] = 2
    away = L.CFG["modes"]["AWAY"]; was = away["cool"]; away["cool"] = c.pop("cool", was); days = c["days"]
    try: h = S.run(head["trailer"], fixes=fx, **c)
    finally: away["cool"] = was
    r, hourly, q = S.read(h, days); o = head | dict(cost=cost, battery_gain_kwh=sum(h.charge_of[x] - h.soc0[x] for x in "ab") * T.C.E_KWH / 2) | {k: r[k] for k in KEEP}; w = q.t.diff().fillna(q.t.iloc[0]); home = q[q.people > 0]; hrs = lambda m: float(w[m].sum()); first = lambda m: float(q.t[m].iloc[0]) if m.any() else np.nan
    dead = q[(q.soc_a <= T.C.LAST + 1e-3) & (q.soc_b <= T.C.LAST + 1e-3)]; o["power_gone_after_h"] = float(dead.t.iloc[0]) if len(dead) else np.nan; o["first_half_flat_after_h"] = first((q.soc_a <= T.C.LAST + 1e-3) | (q.soc_b <= T.C.LAST + 1e-3)); o["over_28_after_h"] = first(q.t_room > 28); o["over_28_h"] = hrs(q.t_room > 28); o["charging_stopped_h"] = hrs(q.hot_stop > 0); o["dryer_off_h"], o["comfort_a_off_h"], o["comfort_b_off_h"] = hrs(q.soc_b < .35), hrs(q.soc_a < .25), hrs(q.soc_b < .25); o["comfort_off_days"] = int(((q.soc_a < .25) | (q.soc_b < .25)).groupby(q.t // 24).any().sum()); o["flat_days"] = int(((q.soc_a <= .0501) | (q.soc_b <= .0501)).groupby(q.t // 24).any().sum()); o["pair_moves_day"] = getattr(h, "pair_moves", 0) / (days + c.get("before", 1.0)); o["days_without_post"] = int((q.plugged.groupby((q.t - 1e-6) // 24).max() == 0).sum()); o["bad_air_h"] = hrs((q.co2 > 2000) & (q.people > 0)); low = q[["soc_a", "soc_b"]].min(axis=1)
    for name, m in {"under_45": low < .45, "under_35": low < .35, "under_20": low < .20, "both_flat": (q.soc_a < .06) & (q.soc_b < .06), "rooms_under_18": q.t_room < 18, "rooms_under_16": q.t_room < 16, "rooms_under_12": q.t_room < 12}.items(): o[f"first_{name}_h"] = first(m)
    o["calls_for_post"] = getattr(h, "calls", np.nan); o["low_a_h"], o["low_b_h"] = hrs(q.soc_a < .2), hrs(q.soc_b < .2); o["moves_day"] = h.moves / (days + c.get("before", 1.0)); o["under_18_h"] = hrs(q.t_room < 18); o["stopped_in_sun_h"] = hrs((q.hot_stop > 0) & (q.sun > 200)); o["under_16_h"] = hrs(q.t_room < 16); o["lamps_kwh_day"] = r["lamps_kwh_day"]
    wb = wet_bulb(q.t_room, q.rh_room); o["wet_bulb_high_c"] = float(wb.max()); o["wet_bulb_over_26_h"] = hrs(wb > 26); joint = q.t_out + DEW_JOINT * (q.t_room - q.t_out); o["wet_corner_h"] = hrs(dew(q.t_room, q.rh_room) > joint)
    if head["problem"].startswith(("damp", "six")):
        end = 19.0 if head["problem"] != "six at dinner" else 20.0; a = q[(q.t >= end) & (q.t < 24)]; ok = a.t[a.rh_room <= .60]; o["minutes_to_60"] = 60 * (float(ok.iloc[0]) - end) if len(ok) else np.nan; e = q[(q.t >= 18) & (q.t < 24)]; o["evening_rh_high_pct"] = 100 * e.rh_room.max(); o["evening_over_60_h"] = float(w[e.index][e.rh_room > .6].sum())
    if head["problem"] == "water":
        x = q.t[q.fresh * 200 < 12]; left = float(x.iloc[0]) if len(x) else 24 * days; o["days_of_water"] = left / 24 if len(x) else np.nan; g = q[q.t <= left]; ww = w[g.index]; o["tank_over_25_h_while_water_lasts"] = float(ww[g.t_water > 25].sum()); o["tank_high_c_while_water_lasts"] = g.t_water.max(); o["hot_tank_low_c_while_water_lasts"] = g.t_hot[g.t > .5].min(); o["garden_loops_end_pct"] = 100 * g.garden.iloc[-1]
    if head["problem"] == "72 h": o["pass"] = bool(q.soc_a.min() >= .2 and q.soc_b.min() >= .2 and q.t_room.between(16, 28).all()); o["hours_held"] = float(min(first(q.soc_a < .2) if (q.soc_a < .2).any() else 72, first(q.soc_b < .2) if (q.soc_b < .2).any() else 72, first(~q.t_room.between(16, 28)) if (~q.t_room.between(16, 28)).any() else 72))
    if head["problem"] == "people in the heat":
        t, b = bed_with_pad(q, h); m = q.t.to_numpy() >= 12; o["bed_pad_high_c"] = float(t[m].max()); o["bed_pad_wet_bulb_c"] = float(b[m].max()); o["minutes_to_30c"] = 60 * (first((q.t >= 12) & (q.t_room >= 30)) - 12)
        x = q[(q.t >= 12) & (wb > 26)]; o["minutes_to_wet_bulb_26"] = 60 * (float(x.t.iloc[0]) - 12) if len(x) else np.nan
    return i, o


def main(only):
    todo = [i for i, r in enumerate(R) if not only or r["problem"].split()[0] in only]; order = sorted(todo, key=lambda i: -R[i]["days"] * 30 / R[i].get("dt", 30)); rows = {}
    with ProcessPoolExecutor(4) as pool:
        for i, r in pool.map(one, order): rows[i] = r
    new = pd.DataFrame([rows[i] for i in todo]).round(2); f = HERE / "fixes.csv"
    if only and f.exists(): old = pd.read_csv(f); done = set(new.problem); new = pd.concat([old[~old.problem.isin(done)], new])
    new.to_csv(f, index=False, lineterminator="\n"); print(len(todo), "runs, energy gap at most", new.energy_gap_pct.max(), "%")


if __name__ == "__main__": main(sys.argv[1:])
