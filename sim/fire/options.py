# SPDX-License-Identifier: GPL-3.0-or-later
"""What could close the gap between fire and escape, for both trailer finalists. A HAND SUM on top of escape.py, not a fire model.
  python3 sim/fire/options.py        writes options.txt here. Inputs, labels and sources: options.yaml and inputs.yaml

A door at the bed is taken as leaky, never tight. Smoke comes through its cracks by the lift of the hot layer and by the swelling of the hot gas, and through the
100 cm2 air gap until its flap has shut. "Left" counts from the alarm until the first limit of SAF-10 breaks where the head is, as in escape.py."""
import math, sys
from functools import lru_cache
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "interfaces")]
import escape as E  # noqa: E402
import safety_first as S  # noqa: E402

O = yaml.safe_load((HERE / "options.yaml").read_text(encoding="utf-8")); LV = O["levels"]; HOUSES = list(E.I["houses"]); FIRES = list(E.I["fires"])
GROWTH = list(E.I["growth"]); OUTSIDE = [f for f in FIRES if f != "bed"]; EXT = E.val(E.M, "extinction"); FREE = E.val(E.M, "free_volume")


def bed_zone(house): return E.I["houses"][house]["zones"][E.I["houses"][house]["bed_zone"]]
def growth(fire, L, slow_bed): return E.I["growth"][O["slow_bed"]["growth"] if fire == "bed" and slow_bed else GROWTH[min(GROWTH.index(E.I["fires"][fire]["growth"]) + L["faster"], len(GROWTH) - 1)]]
def height(house, fire, L): return E.fire_height(house, fire) * (1 if fire == "bed" else L["fire_height"])


def way(house, exits):
    """The near and the far way out beside the bed: the windows as drawn, or outward doors at mattress height."""
    w = E.I["houses"][house]["ways"]
    if exits is not True: return w["sun bed window"], w["far bed window"]
    m = E.I["houses"][house]["mattress_top"]; return tuple(dict(kind="window", sill=m, top=m + O["exit"]["height"], width=O["exit"]["width"], crawl=w[k]["crawl"]) for k in ("sun bed window", "far bed window"))


def head(house, L, exits):
    low = E.head_of(way(house, exits)[0]); return low + L["head"] * (E.I["houses"][house]["mattress_top"] + O["sitting"] - low)


def needed(house, L, exits):
    """Seconds from the alarm until the second person is out, and stands on the ground. exits: True, a door and a ready ladder for each, both go at once; "windows", the same through the two windows as drawn; False, one window in turn."""
    p = dict(wake=L["pre"], rouse_partner=0, crawl_speed=L["crawl"], ladder_speed=L["ladder"])
    if exits: return E.escape(way(house, exits)[1], own_window=True, ladder=False, climb_through=L["exit_climb" if exits is True else "climb"], **p)
    return E.escape(way(house, False)[0], climb_through=L["climb"], **p)


@lru_cache(None)
def room(house, fire, level, door, slow_bed):
    """The burning room on its own, every 10 s: height of the layer, C, ppm, darkness, kW. With a door, the room is only the side of the fire."""
    L = LV[level]; z = E.geometry(house)
    if door: z = [bed_zone(house)] if fire == "bed" else E.geometry(house, True)
    q = E.run(z, growth(fire, L, slow_bed), height(house, fire, L), [1.], cap=O["slow_bed"]["cap"] if fire == "bed" and slow_bed else 1e9, soot=L["soot"], trace=True, end=E.NEVER)
    r = np.array(q["rows"]); return z, float(q["alarm"][0]), r[:, 0], r[:, 1], r[:, 2], r[:, 3], np.where(r[:, 4] >= 98.9, 0, 3 / r[:, 4]), r[:, 6]


@lru_cache(None)
def open_room(house, fire, level, head_at, slow_bed=False, door=False):
    """First limit at the head, and the start of the alarm, when nothing separates people and fire. door: a bed fire behind the people's own shut door."""
    L = LV[level]; z = room(house, fire, level, door, slow_bed)[0]
    q = E.run(z, growth(fire, L, slow_bed), height(house, fire, L), [head_at], cap=O["slow_bed"]["cap"] if fire == "bed" and slow_bed else 1e9, soot=L["soot"], until="any", end=420)
    return min(q["any"][0][0], q["above"][0]) if head_at < 1.0 else q["any"][0][0], q["alarm"][0]


@lru_cache(None)
def behind_door(house, fire, level, lag, exits=True, flap=None, leak=None, mist=False, dt=.5, trapped=None):
    """Seconds after ignition until the first limit breaks in the bed space behind the shut door, and until an alarm INSIDE it would ring by itself."""
    L = LV[level]; z, start, t_, z_, T_, co_, k_, Q_ = room(house, fire, level, True, False); d = O["door"][house]; sillh = bed_zone(house)[2]; top = min(sillh + d["height"], 2.44)
    leak = L["leak"] if leak is None else leak; flap = L["flap"] if flap is None else flap; alarm = start + lag; w = way(house, exits)[1]
    opened = alarm + L["pre"] + w["crawl"] / L["crawl"] + E.val(E.X, "open_way"); vb = E.volume([bed_zone(house)]) * FREE * L["bed_mix"]; vr = E.volume(z) * FREE
    s = c = 0.; T = E.TA; own = None; t = 0.; on = L["mist_on"] if mist else 1e9; held = None
    if trapped: t, s, c, T = trapped
    while t < O["door_lasts"]:
        zt, Th, co, k, Q = (float(np.interp(t, t_, a)) for a in (z_, T_, co_, k_, Q_))
        if t >= on and fire in O["mist_acts"].get(level, []):      # mist: fire stays at its size, smoke is stirred through the whole room. Elsewhere the nozzle does nothing but stir
            if held is None: held = (Q, Th, co, k * layer_share(z, zt))
            Q, Th = held[0], held[1]; k = held[3] + EXT * E.val(E.M, "soot_yield") * Q * (t - on) / E.val(E.M, "heat_of_combustion") / vr; co = held[2]; zt = 0.
        elif t >= on: zt = 0.
        area = leak + (O["air_gap"] if t < alarm + flap else 0); deep = max(top - max(zt, sillh), 0); lift = 2 * E.G * max(Th - 20, 0) / E.TA * deep; share = min(deep / d["height"], 1)
        q = O["flow"] * area * math.sqrt(lift) * (share if t >= opened else min(share, .5))                    # an opened window lets smoke in through every crack that lies in smoke
        q += Q * (1 - E.val(E.M, "heat_loss")) / (E.PER * E.CP) * area / (area + L["house_leak"]) * (deep > 0)
        x = min(q * dt / vb, 1); s += x * (k - s); c += x * (co - c); T += x * (Th + 273 - T); t += dt
        if own is None and s >= E.val(E.X, "alarm_extinction"): own = t
        if s >= 1 or c >= E.LIM["co_ppm"] or T - 273 >= E.LIM["temperature_c"]: return t, alarm, own
    return O["door_lasts"], alarm, own


@lru_cache(None)
def held_open(house, fire, level, lag, exits="windows", shuts=None, leak=None, mist=False, dt=.5):
    """As behind_door, but the door stands open day and night and swings shut by itself at the alarm. Smoke that is in the bed space by then is shut in with the people and mixed. Sight must last until then as well."""
    L = LV[level]; z, start, t_, z_, T_, co_, k_, Q_ = room(house, fire, level, False, False); shut = start + lag + (L["door_shuts"] if shuts is None else shuts)
    lost = open_room(house, fire, level, head(house, L, exits))[0]
    if lost <= shut: return lost, start + lag
    zt, Th, co, k = (float(np.interp(shut, t_, a)) for a in (z_, T_, co_, k_)); part = min(1., layer_share([bed_zone(house)], zt) / L["bed_mix"])
    return behind_door(house, fire, level, lag, exits, flap=-1e9, leak=leak, mist=mist, dt=dt, trapped=(shut, part * k, part * co, E.TA + part * (Th - 20)))[:2]


def layer_share(zones, z):
    a = sum(l * w * max(c - max(z, f), 0) for l, w, f, c in zones); return a / E.volume(zones)


def case(house, fire, level, have):
    """have: set of part names. left and needed from the alarm, rule of SAF-10, and whether the 1 m rule leaves any way."""
    L = LV[level]; lag = L["lag_new" if "alarms" in have else "lag_now"]; ex = "exits" in have or ("windows" if "ladders" in have else False); door = "door" in have; out, ground = needed(house, L, ex)
    if fire == "bed":      # the way beside the bed is lost by the 1 m rule: the number is for information, never counted
        h = head(house, L, ex); t, a = open_room(house, fire, level, h, "bedding" in have, door)      # any alarm shuts the door, a bed fire too
        if "mist" in have: t = min(t, max(L["mist_on"], a)) if level != "kind" else t
        return dict(left=t - a - lag, out=out, ground=ground, need=max(180, 3 * ground), counts=False, capped=False)
    if door:
        t, a = held_open(house, fire, level, lag, ex, mist="mist" in have) if "closer" in have else behind_door(house, fire, level, lag, ex, mist="mist" in have)[:2]
        return dict(left=t - a, out=out, ground=ground, need=max(180, 3 * ground), counts=True, capped=t >= O["door_lasts"])
    t, a = open_room(house, fire, level, head(house, L, ex))
    if "mist" in have: t = min(t, max(L["mist_on"], a)) if level != "kind" else t      # source O20: once the mist sprays, sight in that room is gone
    return dict(left=t - a - lag, out=out, ground=ground, need=max(180, 3 * ground), counts=True, capped=False)


def bed_fire(house, level, slow_bed):
    """After the alarm at the bed: seconds until the flames give 2.5 kW/m2 at 0.5 and at 0.25 m, a point source that sends out 30% of its heat, and until the smoke limit. Without a bed door, or while it stands open."""
    L = LV[level]; t, a = open_room(house, "bed", level, head(house, L, "windows"), slow_bed); g = growth("bed", L, slow_bed)
    return *(math.sqrt(2.5 * 4 * math.pi * r * r / .3 / g) - a - L["lag_new"] for r in (.5, .25)), t - a - L["lag_new"]


def ok(c): return c["counts"] and c["left"] >= c["need"]
def worst(house, level, have): return min((case(house, f, level, have) for f in OUTSIDE), key=lambda c: c["left"] - c["need"])
def weigh(have, i): p = [O["parts"][k] for k in have]; return sum(q["kg"][i] for q in p), sum(q["usd"] or 0 for q in p), [k for k in have if O["parts"][k]["usd"] is None], sum(q["idle"] for q in p)


def leak_area(m3h, pa=25.): return m3h / 3600 / (O["flow"] * math.sqrt(2 * pa / E.RHO))


def stale(house, gap, flows=(0, 0, 0), who="awake", hours=8.):
    """Carbon dioxide at the pillow, ppm, from a night with both fans behind a door with its 100 cm2 open. flows as in safety_first.py."""
    i = dict(S.IN, house_m3=E.volume(E.geometry(house)), bed_m3=E.volume([bed_zone(house)])); a = S.night(O["co2"]["asleep"], (10, 0, 5), O["air_gap"], i=i)
    return a["end"], S.night(O["co2"][who], flows, gap, start=(a["end"], a["room_end"]), hours=hours, i=i)


def fan_through(gap): return 1000 * O["flow"] * gap * math.sqrt(2 * O["air"]["fan_pressure"] / E.RHO)      # L/s that a small fan can press out through the cracks
def pressure(l_s, gap): return E.RHO / 2 * (l_s / 1000 / O["flow"] / gap) ** 2
def reach_in_bed_space(house): l, w, a, b = O["bed_box"][house]; return math.hypot(l - a, w - b)          # m, the farthest any opening in the bed space can be from the mattress


def report():
    o = []; P = lambda *a: o.append(" ".join(str(x) for x in a)); num = lambda c: ("over " if c["capped"] else "") + f"{c['left']:.0f}"
    P("What could close the gap between fire and escape. HAND SUM, CALCULATED from ASSUMED and SOURCED inputs. Not a fire model, not a proof of safety. Written by sim/fire/options.py.")
    P("left: seconds from the alarm to the first SAF-10 limit at the head. ground: second person on the ground. rule: 3 x ground, at least 180. Levels kind / middle / harsh: options.yaml")
    P(f"With the bed door nothing is counted after {O['door_lasts']} s from ignition ('over'): nobody knows how long this door lasts.\n")
    P("1 CHECKS")
    for h in HOUSES:
        r = E.best(h, "kitchen", "bed"); c = case(h, "kitchen", "kind", ()); P(f"  {h}, kitchen, kind, as drawn: left {c['left']:.0f}, ground {c['ground']:.0f}; escape.py {r['left']:.0f} and {r['ground']:.0f}")
    for n, m3h, per in (("office door, no seals, 1.9 mm gap", 29, 1), ("wood door as in use, no seals", 40, 1), ("same, stop and smoke seal, threshold open", 20, 1), ("same, threshold taped too", 1.3, 1), ("tested smoke door, 200 C, whole door", 20, 0)):
        P(f"  leakage area, {n}: " + ", ".join(f"{h} {1e4 * leak_area(m3h * (2 * (O['door'][h]['width'] + O['door'][h]['height']) if per else 1)):.0f} cm2" for h in HOUSES))
    P("  farthest any opening in the bed space can be from the mattress: " + ", ".join(f"{h} {reach_in_bed_space(h):.2f} m" for h in HOUSES) + ". Our rule wants 1 m, so NO opening there survives a bed fire")
    P("\n2 GETTING OUT: second person out / on the ground, s")
    for h in HOUSES:
        for n, x in (("one window, ladder hung out", False), ("both windows, a ready ladder each", "windows"), ("an outward door and ready ladder each", True)): P(f"  {h} | {n} | " + " | ".join(f"{k} {needed(h, L, x)[0]:.0f} / {needed(h, L, x)[1]:.0f}" for k, L in LV.items()))
    P("\n3 ONE OPTION AT A TIME, worst of the five fires outside the bed: left, and change of left / change of ground")
    P("  option | house | kind | middle | harsh")
    for n, have in (("as drawn", ()), ("alarms", ("alarms",)), ("ladders, both windows", ("ladders",)), ("exits", ("exits",)), ("door", ("door",)), ("mist", ("mist",))):
        for h in HOUSES:
            q = []
            for k in LV: a, b = worst(h, k, ()), worst(h, k, have); q.append(f"{num(b)} ({b['left'] - a['left']:+.0f} / {b['ground'] - a['ground']:+.0f})")
            P(f"  {n} | {h} | " + " | ".join(q))
    for n, kw in (("mattress and bedding, bed fire, bed space open", ("bedding",)), ("the same with the bed door shut on the sleepers", ("bedding", "door")), ("the bed door alone, bed fire", ("door",)), ("as drawn, bed fire", ())):
        for h in HOUSES: P(f"  {n} | {h} | " + " | ".join(f"{case(h, 'bed', k, kw)['left']:.0f}" for k in LV) + " | NOT COUNTED, no way out by the 1 m rule")
    P("  linings, hob cut-off: 0 s in this sum. A fire that is already growing passes the limits before the walls matter")
    P("\n4 SETS: left / ground / rule for each fire. * = reaches the rule")
    P("  set | house | level | " + " | ".join(FIRES))
    for n, have in O["sets"].items():
        for h in HOUSES:
            for k in LV: P(f"  {n} | {h} | {k} | " + " | ".join((f"no way ({c['left']:.0f} / {c['ground']:.0f})" if not c["counts"] else f"{num(c)} / {c['ground']:.0f} / {c['need']:.0f}{' *' if ok(c) else ''}") for c in (case(h, f, k, have) for f in FIRES)))
    P("\n5 WEIGHT, MONEY, POWER of the sets (dollars: priced parts only)")
    for n, have in O["sets"].items():
        for i, h in enumerate(HOUSES): kg, usd, no, idle = weigh(have, i); P(f"  {n} | {h} | {kg:.1f} kg | {usd} $ | no price: {', '.join(no) or '-'} | {idle:.1f} W all day, {idle * 24:.0f} Wh")
    P("\n6 THE DOOR WHEN THINGS GO WRONG, set 4, five fires: least time left")
    fails = {"as planned": {}, "flap stuck open": dict(flap=1e9), "seal gone, 143 cm2 more": dict(leak=.0143), "leak 10 cm2": dict(leak=.001), "leak 30 cm2": dict(leak=.003), "leak 75 cm2": dict(leak=.0075)}
    for n, kw in fails.items():
        for h in HOUSES: P(f"  {n} | {h} | " + " | ".join(f"{k} {min((lambda r: r[0] - r[1])(behind_door(h, f, k, L['lag_new'], **kw)) for f in OUTSIDE):.0f}" for k, L in LV.items()))
    for h in HOUSES: P(f"  door left open | {h} | " + " | ".join(f"{k} {worst(h, k, ('alarms', 'ladders'))['left']:.0f}" for k in LV))
    for h in HOUSES:
        q = []
        for k, L in LV.items():
            v = []
            for f in OUTSIDE:
                t, a, own = behind_door(h, f, k, 1e6, leak=L["leak"]); v.append((t - own - L["lag_new"] if own else 0, own or 0))
            q.append(f"{k} {min(v)[0]:.0f}")
        P(f"  link dead, only the alarm inside the bed space rings, flap open | {h} | " + " | ".join(q))
    P("  largest crack area that still reaches the rule in all five fires, flap shut: " + ", ".join(f"{h} {k} {most_leak(h, k)} cm2" for h in HOUSES for k in LV))
    P("  harsh, but fires no faster than the first study's: " + ", ".join(f"{h} {probe(h, 'harsh', 0):.0f}" for h in HOUSES))
    P("  middle, but every fire one class faster: " + ", ".join(f"{h} {probe(h, 'middle', 1):.0f}" for h in HOUSES))
    for n, s in (("5 s", 5), ("20 s", 20), ("30 s", 30)):
        for h in HOUSES: P(f"  door that stands open and shuts itself, needs {n} | {h} | " + " | ".join(f"{k} {min((lambda r: r[0] - r[1])(held_open(h, f, k, L['lag_new'], shuts=s)) for f in OUTSIDE):.0f}" for k, L in LV.items()))
    P("\n   A FIRE IN THE BED: heat straight from the flames, half a metre and a quarter metre away. Seconds after the alarm until it passes 2.5 kW/m2, and until the smoke limit; needed: second person out")
    for h in HOUSES:
        for n, b in (("ordinary bedding", False), ("slow bedding", True)): P(f"  {h} | {n} | " + " | ".join(f"{k} {q[0]:.0f} and {q[1]:.0f}, smoke {q[2]:.0f}, needed {needed(h, L, 'windows')[0]:.0f}" for k, L in LV.items() for q in [bed_fire(h, k, b)]))
    P("\n7 AIR: two people, bed door shut, all fans stopped by the alarm. ppm at the start, minutes to 2,000 and 5,000")
    for h in HOUSES:
        for n, g in (("flap shut, 10 cm2 of cracks", .001), ("flap shut, 30 cm2", .003), ("flap shut, 75 cm2", .0075), ("flap open, 100 cm2 and 30", .013)):
            for who in ("awake", "asleep"): a, r = stale(h, g, who=who); m = lambda k: f"{60 * r[k]:.0f}" if r[k] else "never in 8 h"; P(f"  {h} | {n} | {who} | {a:.0f} | {m('h_to_2000')} | {m('h_to_5000')} | after 8 h {r['end']:.0f}")
        for n, g in (("30 cm2", .003), ("10 cm2", .001)):
            f = min(10, fan_through(g)); r = stale(h, g, (f, 0, 5), "asleep")[1]; P(f"  {h} | flap shut by false alarm or defect, {n}, bed fan from outdoors still runs and presses {f:.1f} L/s through the cracks | asleep | after 8 h {r['end']:.0f}")
    P("  idea, NOT counted: the bed's own fan keeps blowing 10 L/s of outdoor air. Pressure behind the door, Pa: " + ", ".join(f"{1e4 * g:.0f} cm2 {pressure(10, g):.0f}" for g in (.002, .003, .005, .0075)) + ". A fire presses with about 10 Pa at the top of a door (NBSIR 80-2004)")
    P("\n   BATHROOM, one person awake, alarms as in set 4, kind level: left / ground / rule (its own shut door not calculated)")
    for h in HOUSES: P(f"  {h} | " + " | ".join(f"{f} {q['left']:.0f} / {q['ground']:.0f} / {q['need']:.0f}" for f in FIRES for q in [E.best(h, f, "bath", lag=10, esc=dict(people=1))]))
    P("\n9 WHICH KIND OF BED DOOR: stands open, shut 10 s after the alarm, worst of five fires. New / worn and hot: crack area, cm2, and seconds left. mixed: smoke stays in the upper half of the bed space")
    LV["mixed"] = dict(LV["middle"], bed_mix=.5)
    for h in HOUSES:
        for n, k in O["door_kinds"].items(): a = kind_leak(h, k); P(f"  {n} | {h} | {1e4 * a[0]:.0f} / {1e4 * a[1]:.0f} cm2 | " + " | ".join(f"{v} {stands_open(h, v, a[0], 10):.0f} / {stands_open(h, v, a[1], 10):.0f}" for v in ("middle", "mixed", "harsh")))
        P(f"  no door | {h} | - | " + " | ".join(f"{v} {worst(h, v, ('alarms', 'ladders'))['left']:.0f}" for v in ("middle", "harsh")) + " | needed, second person down: " + " / ".join(f"{needed(h, LV[v], 'windows')[1]:.0f}" for v in ("middle", "harsh")))
        for v in ("middle", "mixed", "harsh"): P(f"  crack area to seconds | {h} | {v} | " + ", ".join(f"{c} cm2 {stands_open(h, v, c / 1e4, 10):.0f}" for c in (5, 10, 20, 30, 45, 60, 100, 200)))
    del LV["mixed"]
    M, H, R, T = O["mist"], O["house_pump"], O["sprinkler"], O["tested_room"]; hyd = M["flow"] / 6e4 * M["bar"] * 1e5
    P("\n8 WATER"); P(f"  mist {M['flow']} L/min at {M['bar']} bar: {hyd:.0f} W in the water, about {hyd / M['efficiency']:.0f} W from the battery, {hyd / M['efficiency'] / 24:.0f} A at 24 V, {M['flow'] * M['minutes']:.0f} L in {M['minutes']} min")
    P(f"  house pump: {H['flow'] / R['flow']:.0%} of the {R['flow']} L/min of the mobile home sprinkler; that sprinkler empties {H['tank']} L in {H['tank'] / R['flow']:.1f} min; it was tested with {R['flow'] * R['minutes']} L")
    P(f"  house pump over the tested room of {T['area']} m2: {H['flow'] / T['area']:.2f} mm/min; tested sprinkler {T['flow'] / T['area']:.2f}")
    return "\n".join(o) + "\n"


def kind_leak(house, k):
    """Crack area of one door kind for our size, m2: new at room heat, and the worst counted, twice the hot figure."""
    d = O["door"][house]; w, h = d["width"], d["height"]
    if "gap_all_mm" in k: new = k["gap_all_mm"] / 1000 * 2 * (w + h)
    else: new = leak_area(k["head_jambs"] * (w + 2 * h)) + (leak_area(k["threshold"] * w) if "threshold" in k else k["gap_mm"] / 1000 * w)
    return new, 2 * new * k["hot"]


def stands_open(house, level, leak=None, shuts=None): return min((lambda r: r[0] - r[1])(held_open(house, f, level, LV[level]["lag_new"], shuts=shuts, leak=leak)) for f in OUTSIDE)


def most_leak(house, level):
    """The largest crack area, cm2, with which set 4 still reaches the rule in all five fires outside the bed. 0: not even 2 cm2 does."""
    L = LV[level]; need = max(180, 3 * needed(house, L, "windows")[1]); r = 0
    for cm2 in range(2, 62, 2):
        if min((lambda q: q[0] - q[1])(behind_door(house, f, level, L["lag_new"], leak=cm2 / 1e4)) for f in OUTSIDE) < need: break
        r = cm2
    return r


def probe(house, level, faster):
    """Set 4 at this level with other growth: least time left in the five fires."""
    name = f"{level} {faster}"; LV[name] = dict(LV[level], faster=faster); r = worst(house, name, O["sets"]["4 bed door and slow bedding"])["left"]; del LV[name]; return r


if __name__ == "__main__":
    text = report(); (HERE / "options.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
