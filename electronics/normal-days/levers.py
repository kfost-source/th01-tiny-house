# SPDX-License-Identifier: GPL-3.0-or-later
"""Which changes turn saving and hookup days into normal ones: six roof panels, no garden, 27 kWh, five cities, 2023 to 2025. SIMULATED, one change at a time and then one on top of the other.
Uses the whole-house twin's loads, house model and day rules (sim/twin/offgrid.py, not changed). Its savings, such as the small refrigerator and the pressure cooker, are already inside "as it is".
    python electronics/normal-days/levers.py <folder electronics/power of gate2/roof-only-power>   writes levers.csv and levers.md beside it, about 3 minutes"""
import csv, functools, pathlib, sys, types
import numpy as np
from numba import njit

HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[1] / "sim/twin"))
import offgrid as O      # noqa: E402

Z = O.Z; S = list(Z.house()[0].SITES); FLAT = Z.P["power"]["solar_efficiency"]["value"] * .98 / 1000
NORMAL = dict(cool=25., garden=18.5, garden_max=27., heat=20.5, damp=.53); SAVE = dict(cool=28., garden=12., garden_max=30., heat=17., damp=.65)
FAN_W = 10.                                          # A  a ceiling or table fan while the rooms are over 25 C
PANEL = {"today": dict(w=430, tc=.0038, kg=7.3), "light glass": dict(w=540, tc=.0026, kg=16.3), "heavy glass": dict(w=485, tc=.0026, kg=24.5), "glued glass": dict(w=505, tc=.0033, kg=11.7)}      # S  Sunman SMF430F; LONGi LR7-60HVHL, 540 W class (made to 560); AIKO; ZKFN SolarPegaL-S
HEAT_K = 30.                                         # A  cell over outdoor air in full sun


@functools.cache
def model(cool, garden):
    """The house model with other set points for cooling and the garden corner; the text is changed in memory, as the twin does for its saving mode."""
    H = Z.house()[0]; t = pathlib.Path(H.__file__).read_text(encoding="utf-8")
    for a, b in (("clip(tr - 25.0, 0.0, 1.0) * qmax", f"clip(tr - {cool}, 0.0, 1.0) * qmax"), ("if tg < 18.5:", f"if tg < {garden}:"), ("clip(18.5 - tg, 0.0, 1.0)", f"clip({garden} - tg, 0.0, 1.0)")): assert t.count(a) == 1, a; t = t.replace(a, b)
    m = types.ModuleType("house_x"); m.__file__ = H.__file__; exec(compile(t.replace("@njit(cache=True)", "@njit"), "house_x", "exec"), m.__dict__); return m


@functools.cache
def loads(saving, points, use, noon, fan):
    """kW of half A, of half B and, third row, of what a changeover could move from A to B, by city. points: set points; use: kWh a day at the machine; noon: kWh a day on half A and on half B, at 120 V, moved from all day into 11 to 15 h."""
    p = dict(points); m = model(p["cool"], p["garden"]); a = dict(m.A, heat_set=p["heat"], room_rh_set=p["damp"], garden_max_t=p["garden_max"]); lines, q, rooms = O.loads(m, a, saving, None, dict(use)); out = {}
    for s in S:
        hr = WX[s].hour.values; x = q[s].copy(); lunch = np.isin(hr, (11, 12, 13, 14)); x += np.array(noon)[:, None] / .93 / .98 * (lunch / 4 - 1 / 24)
        if fan: x[0] += FAN_W / 1000 / Z.EFF["24 V"] / .98 * (rooms[s].t_room.values > 25)
        E = Z.EFF["120 V"]; room = rooms[s]; move = ((room.heat_w.values + .5 * room.cool_w.values) / 1000 / E + (lines[s]["dish and server"] + lines[s]["water valves held open"]) / 24) / .98      # on half A today: the room climate unit, dish and server, valves
        assert (move <= x[0] + 1e-9).all(); out[s] = np.vstack([x, move])
    return out


@njit
def run(roof, hr, day, normal, saving, full, low, high, share):
    """The twin's year(), with a limit for the saving mode that may change from hour to hour. share: the room climate unit, dish and valves run from the fuller half, chosen twice a day as the third pair of panels is. Gives worst state of each day, kWh from outside, the charge of each half and the hours with outside power."""
    soc = np.array([.8 * full, .8 * full]); floor = .2 * full; pair = 0; mode = 0; state = np.zeros(day[-1] + 1, np.int64); bought = 0.; bed = np.zeros((len(roof), 2)); out = np.zeros(len(roof), np.bool_)
    for i in range(len(roof)):
        if hr[i] == 6 or hr[i] == 14: pair = 0 if soc[0] < soc[1] else 1
        m = min(soc[0], soc[1]) / full
        if m < low[i]: mode = 1
        elif m >= high[i]: mode = 0
        k = mode; load = saving if mode else normal
        for h in (0, 1):
            soc[h] = min(full, soc[h] + roof[i] * (2 / 3 if h == pair else 1 / 3) - load[h, i] + (load[2, i] * (1 if h == 0 else -1) if share and pair == 0 else 0))
            if soc[h] < floor: bought += floor - soc[h]; soc[h] = floor; k = 2
        state[day[i]] = max(state[day[i]], k); bed[i] = soc; out[i] = k == 2
        if share and pair == 0: bed[i, 0], bed[i, 1] = soc[1], soc[0]      # the night rule wants the most in the half that carries the rooms' unit
    return state, bought, bed, out


WX = {s: Z.house()[0].weather(s) for s in S}


def roof(s, kind="today"):
    w = WX[s]; p, q = PANEL[kind], PANEL["today"]; g = w.flat.values; hot = w.temp_air.values + HEAT_K * g / 1000 - 25
    return FLAT * O.ROOF * g * p["w"] / q["w"] * (1 - p["tc"] * hot) / (1 - q["tc"] * hot)      # the flat 78% holds today's heat loss; only the difference counts


def forecast(s, sun, use, miss=.25, seed=1):
    """True while the next 24 hours bring as much sun as normal living takes, as a forecast of ordinary quality would say it: wrong by `miss` (standard deviation, ASSUMED), made new at 18 h."""
    n = len(sun); u = use[:2].sum(axis=0); r = np.random.default_rng(seed); ok = np.zeros(n, bool); now = False; c, d = np.append(0, np.cumsum(sun)), np.append(0, np.cumsum(u))
    for i in range(n):
        if WX[s].hour.values[i] == 18: j = min(n, i + 24); now = (c[j] - c[i]) * max(0, 1 + miss * r.standard_normal()) >= d[j] - d[i]
        ok[i] = now
    return ok


def days(changes, old=False, germs=True):
    """[normal, saving, hookup] days a year, kWh from outside and nights allowed by the twin's draft rule, by city, for a set of changes. old: 10% less sun, battery at 80%. germs: water kept hot all day in the saving mode too, as the germ rule asks today; False: heated once a day there, as the twin counts."""
    c = {}
    for x in changes: c |= CHANGE[x]
    pts = lambda base, k: tuple(sorted((base | c.get(k, {})).items())); fan = c.get("fan", False); n = loads(False, pts(NORMAL, "points"), tuple(merged(changes, "use").items()), tuple(sum(CHANGE[x].get("noon", (0., 0.))[h] for x in changes) for h in (0, 1)), fan)
    save = merged(changes, "save")
    save |= {"hot water": merged(changes, "use").get("hot water", 1.6) - (.25 if "hot water" in save else 0.)} if germs else {}      # .25: two showers of 10 L, 21 K warmer than the tap, every second day, CALCULATED; the twin takes .4
    v = loads(True, pts(SAVE, "save_points"), tuple(save.items()), (0., 0.), False); out = []
    for s in S:
        w = WX[s]; hr = w.hour.values; d = w.day.values; day = ((d - d.min()) / np.timedelta64(1, "D")).astype(int); sun = roof(s, c.get("panel", "today")) * (.9 if old else 1.); L = c.get("limit", (.5, .65)); low, high = np.full(len(hr), L[0]), np.full(len(hr), L[1])
        if c.get("forecast"): f = forecast(s, sun, n[s]); low[f], high[f] = .35, .50
        st, kwh, bed, off = run(sun, hr, day, n[s], v[s], O.FULL * (.8 if old else 1.), low, high, c.get("share", False)); y = len(hr) / 8766; out.append([(st == k).sum() / y for k in (0, 1, 2)] + [kwh / y, O.nights(w, bed, off, aged=old)["nights_off_grid"]])
    return np.array(out)


def merged(changes, key):
    o = {}
    for x in changes:
        for k, q in CHANGE[x].get(key, {}).items(): o[k] = min(o.get(k, 9.), q)
    return o


CHANGE = {      # points: set points of normal living; use, save: kWh a day at the machine, normal and saving; noon: kWh a day moved to 11 to 15 h
    "panels: 540 W in place of 430 on the same six places": dict(panel="light glass"),
    "panels: 505 W, thin glass glued on strips": dict(panel="glued glass"),
    "panels: 485 W, common heavy glass": dict(panel="heavy glass"),
    "saving mode starts at 35%, ends at 50%": dict(limit=(.35, .50)),
    "saving mode looks at tomorrow's sun": dict(forecast=True),
    "satellite dish 5 hours a day, phone network for the rest": dict(use={"dish and server": .20}, save={"dish and server": .20}),
    "half the warm water at the sinks": dict(use={"hot water": 1.4}),
    "half the warm sink water and showers a little shorter": dict(use={"hot water": 1.2}),
    "hot water only from about 13:00 to 17:30": dict(use={"hot water": 1.1}, noon=(1.1, 0.)),
    "in saving mode only: a shower every second day": dict(save={"hot water": .7}),
    "in saving mode only: dish off, no hot meal but soup": dict(save={"dish and server": .10, "cooking": .3}),
    "one hot meal a day": dict(use={"cooking": .5}),
    "main meal and charging of devices at noon": dict(noon=(.25, .40)),
    "rooms cooled to 26 C with a fan, not 25": dict(points=dict(cool=26.), fan=True),
    "rooms cooled to 27 C with a fan, not 25": dict(points=dict(cool=27.), fan=True),
    "air dried to 58%, not 53": dict(points=dict(damp=.58)),
    "room climate unit, dish and valves run from the fuller battery half": dict(share=True),
    "empty garden corner kept at 15 to 30 C": dict(points=dict(garden=15., garden_max=30.), save_points=dict(garden=15., garden_max=30.)),      # climate: at 12 C it drips there
    "in saving mode air dried to 53% too": dict(save_points=dict(damp=.53)),      # climate: 1 to 2 hours at noon; SYS-004 asks for under 60%
    "rooms heated to 19 C, not 20.5": dict(points=dict(heat=19.)),
}


def days_many(ch, old=False, germs=True):
    """days() with the set points of all changes joined."""
    p, v = {}, {}; [(p.update(CHANGE[x].get("points", {})), v.update(CHANGE[x].get("save_points", {}))) for x in ch]; CHANGE["_"] = dict(points=p, save_points=v); r = days([*ch, "_"], old, germs); del CHANGE["_"]; return r


SINK, DISH, SHOWER, CORNER, DRY, SHARE, ROOF, FAN = ("half the warm sink water and showers a little shorter", "satellite dish 5 hours a day, phone network for the rest", "in saving mode only: a shower every second day", "empty garden corner kept at 15 to 30 C", "in saving mode air dried to 53% too", "room climate unit, dish and valves run from the fuller battery half",
    "panels: 505 W, thin glass glued on strips", "rooms cooled to 26 C with a fan, not 25")
HABITS = [SINK, DISH, SHOWER, CORNER, DRY]; PACK = HABITS + [SHARE, ROOF]      # what can be done now, then what needs a design first. Out: 58% damp (breaks SYS-004), hot water at noon (germ rule), colder rooms, eating cold


def check_against_the_twin():
    H, A = O.house(False); H2, A2 = O.house(True); n0, v0 = O.loads(H, A, False, None)[1], O.loads(H2, A2, True, None)[1]; base = days_many([], germs=False)
    for i, s in enumerate(S):
        w = WX[s]; d = w.day.values; o = O.year(roof(s), np.zeros(len(w)), w.hour.values, ((d - d.min()) / np.timedelta64(1, "D")).astype(int), n0[s], v0[s])[0]; assert [round(x) for x in base[i, :3]] == [o["normal_days"], o["saving_days"], o["hookup_days"]], (s, base[i], o)


if __name__ == "__main__":
    check_against_the_twin(); base = days_many([]); rows = []
    def add(group, name, r, b): rows.append(dict(group=group, change=name, **{f"{c} {k}": round(r[i, j]) for i, c in enumerate(S) for j, k in enumerate(("normal", "saving", "hookup"))}, normal_mean=round(r[:, 0].mean()), hookup_mean=round(r[:, 2].mean()), normal_won=round((r - b)[:, 0].mean()), hookup_saved=round((b - r)[:, 2].mean()), outside_kwh=round(r[:, 3].mean()), **{f"{c} nights": round(r[i, 4]) for i, c in enumerate(S)}))
    add("start", "as it is", base, base)
    for x in CHANGE.copy(): add("one change alone", x, days_many([x]), base)
    last = base
    for k in range(1, len(PACK) + 1): r = days_many(PACK[:k]); add("package, one on top of the other (won: this step)", PACK[k - 1], r, last); last = r
    for n, x in (("habits", HABITS), ("habits and sharing", HABITS + [SHARE]), ("habits and panels", HABITS + [ROOF]), ("all", PACK), ("all, and rooms cooled to 26 C with a fan", PACK + [FAN])): add("sum", n, days_many(x), base)
    loose = days_many([], germs=False); add("if the germ conditions are met: in the saving mode water heated once a day", "as it is", loose, loose)
    for n, x in (("habits", HABITS), ("all", PACK)): add("if the germ conditions are met: in the saving mode water heated once a day", n, days_many(x, germs=False), loose)
    aged = days_many([], True); add("older: 10% less sun, battery at 80%", "as it is", aged, aged)
    for n, x in (("habits", HABITS), ("all", PACK)): add("older: 10% less sun, battery at 80%", n, days_many(x, True), aged)
    PANEL["glued glass"]["w"] = 455; add("doubt", "all, new panels give a tenth less than hoped", days_many(PACK), base); PANEL["glued glass"]["w"] = 505
    with open(HERE / "levers.csv", "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, rows[0], lineterminator="\n"); w.writeheader(); w.writerows(rows)
    L = ["# More normal days: results", "", "Written by `levers.py`. SIMULATED with the twin's loads and day rules. Six roof panels, no garden, 27 kWh. No snow. Water is kept hot all day, as the germ rule asks. Days a year normal/saving/hookup; won and saved are means of the five cities."]
    for g in dict.fromkeys(r["group"] for r in rows):
        L += ["", f"## {g[0].upper() + g[1:]}", "", "| Change | " + " | ".join(S) + " | normal days won | hookup days saved | kWh from outside | nights allowed |", "|---" * 10 + "|"]
        L += [f"| {r['change']} | " + " | ".join("/".join(str(r[f"{c} {k}"]) for k in ("normal", "saving", "hookup")) for c in S) + f" | {r['normal_won']} | {r['hookup_saved']} | {r['outside_kwh']} | {"/".join(str(r[f"{c} nights"]) for c in S)} |" for r in rows if r["group"] == g]
    (HERE / "levers.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
