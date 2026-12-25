# SPDX-License-Identifier: GPL-3.0-or-later
"""How fast a fire makes the house unlivable against how long two people need to get out, for both trailer finalists. A FIRST HAND SUM, not a fire model.
  python3 sim/fire/escape.py        writes results.txt here. Inputs, labels and sources: inputs.yaml

The house is one room with a hot smoky layer on top and clean air below (two zones, constant pressure). The plume lifts air into the layer, heat swells it, swelling pushes
clean air out through cracks near the floor. The fire grows with time squared and starves when the oxygen is used up. An open window lets hot gas out and air in.
Smoke is taken to spread along the whole ceiling at once. Many cases run side by side as numpy arrays."""
import math
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; I = yaml.safe_load((HERE / "inputs.yaml").read_text(encoding="utf-8"))
M, X, LIM = I["model"], I["escape"], I["limits"]; TA, RHO, CP, G, PER = 293.0, 1.2, 1.0, 9.81, 1.2 * 293.0      # room air; density x temperature stays constant
NEVER = 600.0      # a run ends here; "600" means: not reached
val = lambda d, k: d[k]["v"]


def geometry(house, only_fire_side=False):
    z = I["houses"][house]["zones"]; b = I["houses"][house]["bed_zone"]
    return [q for i, q in enumerate(z) if not (only_fire_side and i == b)]


def volume(zones): return sum(l * w * (c - f) for l, w, f, c in zones)


def run(zones, alpha, height, heads, cap=1e9, free=None, loss=None, soot=None, open_at=None, opening=None, vent_at=None, vent_m2=0., door_gap=None, bed_m3=0., limits=None, dt=.2, end=NEVER, trace=False, swell=True, until=None):
    """Seconds until each limit is broken at each height in `heads`. Every number may be an array of cases. opening: (sill, top, width)."""
    a = np.atleast_1d(np.asarray(alpha, float)); n = max([a.size] + [np.size(q) for q in (free, loss, soot, open_at, height, *heads)]); full = lambda q: np.broadcast_to(np.asarray(q, float), (n,)).copy()
    a, h, cap = full(a), full(height), full(cap); f = full(val(M, "free_volume") if free is None else free); lam = full(val(M, "heat_loss") if loss is None else loss); ys = full(val(M, "soot_yield") if soot is None else soot)
    t_open = full(1e9 if open_at is None else open_at); t_vent = full(1e9 if vent_at is None else vent_at); heads = [full(q) for q in heads]; L = limits or dict(temperature_c=LIM["temperature_c"], extinction=val(M, "sight_constant") / LIM["sight_m"], co_ppm=LIM["co_ppm"])
    H = max(q[3] for q in zones); levels = sorted({q[2] for q in zones}, reverse=True); area = {lv: f * sum(q[0] * q[1] for q in zones if q[2] <= lv) for lv in levels}      # area just above each floor level
    total = f * volume(zones); V, m, o2, co, sm = (np.full(n, 1e-6) * q for q in (1, RHO, RHO * .232, 0, 0)); bedsoot = np.zeros(n)
    out = {k: [np.full(n, end) for _ in heads] for k in ("layer", "sight", "heat", "co", "any")}; out["above"] = np.full(n, end); out["alarm"] = np.full(n, end); out["bed_sight"] = np.full(n, end); rows = []
    hc, eo, top = val(M, "heat_of_combustion"), val(M, "o2_heat"), H
    for step in range(int(end / dt)):
        if until and step % 25 == 0 and (out["alarm"] < end).all() and (until == "alarm" or all((u < end).all() for u in out["any"])): break
        t = step * dt; z = np.full(n, 0.); left = V.copy(); ceil = H                              # height of the bottom of the layer from its volume
        for lv in levels:
            slab = area[lv] * (ceil - lv); z = np.where(left > 0, ceil - np.minimum(left, slab) / area[lv], z); left = left - slab; ceil = lv
        z = np.clip(z, 0, H); T = PER * V / m; x_o2 = o2 / m * 29 / 32
        reach = np.clip((z - h) / .3, 0, 1); good = np.clip((x_o2 - M["o2_limit"]["v"]) / (M["o2_limit"]["full"] - M["o2_limit"]["v"]), 0, 1)      # fire below the layer breathes clean air, inside it only what is left
        Q = np.minimum(a * t * t, cap) * (reach + (1 - reach) * good); zf = np.maximum(z - h, 0); me = val(M, "plume") * np.cbrt(Q) * zf ** (5 / 3)
        burnt = Q / hc; dirty = np.clip((.17 - x_o2) / .05, 0, 1) * (1 - reach); yc = M["co_yield"]["v"] + (M["co_yield"]["choked"] - M["co_yield"]["v"]) * dirty
        dV = Q * (1 - lam) / (PER * CP) * swell; low = z > .05; vo = np.where(low, 0., dV)               # swelling leaves from the clean air, or from the smoke once the house is full
        if opening is not None:
            s, w_top, wide = opening; zn = np.maximum(z, s + .45 * (w_top - s)); d = np.clip(w_top - zn, 0, None); hot = np.maximum(T - TA, 0) / TA
            vo = np.where(t >= t_open, np.maximum(vo, 2 / 3 * val(M, "opening_flow") * wide * np.sqrt(2 * G * hot) * d ** 1.5), vo)
        if vent_m2: vo = np.where(t >= t_vent, np.maximum(vo, val(M, "opening_flow") * vent_m2 * np.sqrt(2 * G * np.maximum(T - TA, 0) / TA * (H - z))), vo)
        vo = np.minimum(vo, .5 * V / dt); gone = vo / V                                                   # share of the layer that leaves per second
        ppm = co / m * 29 / 28 * 1e6; K = val(M, "extinction") * sm / V
        bad = dict(sight=K >= L["extinction"], heat=T - 273 >= L["temperature_c"], co=ppm >= L.get("co_ppm", 1e9))
        for i, q in enumerate(heads):
            inside = z < q
            for k, b in (("layer", True), *bad.items(), ("any", bad["sight"] | bad["heat"] | bad["co"])): u = out[k][i]; u[(u == end) & inside & b] = t
        u = out["above"]; u[(u == end) & (T - 273 >= LIM["heat_from_above_c"])] = t
        u = out["alarm"]; u[(u == end) & (K >= val(X, "alarm_extinction")) & (H - z > .05)] = t
        if door_gap is not None:                                                                          # smoke through the gap of a shut door, bed space well mixed
            qin = np.where(z < top - .2, .5 * val(M, "opening_flow") * door_gap * np.sqrt(2 * G * np.maximum(T - TA, 0) / TA * 1.0) + dV * door_gap / (door_gap + val(M, "house_leak")), 0)
            bedsoot += dt * qin * (sm / V - bedsoot / (bed_m3 * f)); kb = val(M, "extinction") * bedsoot / (bed_m3 * f); u = out["bed_sight"]; u[(u == end) & (kb >= L["extinction"])] = t
        if trace and step % int(10 / dt) == 0: rows.append((t, float(z[0]), float(T[0] - 273), float(ppm[0]), float(min(99, val(M, "sight_constant") / max(K[0], 1e-9))), float(x_o2[0]), float(Q[0])))
        V = np.clip(V + dt * (me / RHO + dV - vo), 1e-6, total); m = np.maximum(m + dt * (me - gone * m), 1e-9)
        o2 = np.maximum(o2 + dt * (me * .232 - gone * o2 - Q / eo), 0); co = co + dt * (yc * burnt - gone * co); sm = sm + dt * (ys * burnt - gone * sm)
    out["rows"] = rows; return out


def hand_formula(area, H, head, alpha):
    """Closed formula for the layer reaching `head` above a floor-level fire: no swelling, layer as dense as air. SOURCED S2, eq. 8.49 to 8.52."""
    k = val(M, "plume") / RHO; return ((head ** (-2 / 3) - H ** (-2 / 3)) * 3 / 2 * area / k / alpha ** (1 / 3) * 5 / 3) ** (3 / 5)


def head_of(way, up=1 / 3): return way["head"] if "head" in way else way["sill"] + up * (way["top"] - way["sill"])      # climbing out: a third up the opening, ASSUMED


def escape(way, place="bed", people=2, helped=False, own_window=False, ladder=True, **more):
    """Seconds from the alarm until the last head is out, and until everybody stands on the ground. One after the other through one opening."""
    e = {k: more.get(k, val(X, k)) for k in ("wake", "rouse_partner", "crawl_speed", "stair_speed", "open_way", "put_ladder_out", "climb_through", "ladder_speed", "door_step", "bath_react")}
    t = (e["wake"] + e["rouse_partner"] if place == "bed" else e["bath_react"]) + (way["crawl"] / e["crawl_speed"]) * (place == "bed") + way.get("stairs", 0) / e["stair_speed"] * (place == "bed") + e["open_way"]
    if way["kind"] == "door": out = t + e["door_step"] * people * (2 if helped else 1); return out, out
    climb = e["climb_through"]; down = (way["sill"] + I["road_to_floor"]) / e["ladder_speed"]; t = t + e["put_ladder_out"] * ladder; hc, hl = (X["helped"]["climb"], X["helped"]["ladder"]) if helped else (1, 1)
    if place != "bed" or people == 1 or own_window: return t + climb * hc, t + climb * hc + down * hl
    first = t + climb * hc; last = first + down * hl + climb; return last, last + down


def fire_height(house, fire): h = I["fires"][fire]["height"]; return I["houses"][house]["mattress_top"] if isinstance(h, str) else h
def ways_left(house, fire, place): w = I["houses"][house]["ways"]; return [q for q in I["can_use"][place] if q in w and q not in I["lost"][house][fire][place]]


def best(house, fire, place, growth=None, window=False, **kw):
    """The way that leaves most time, with its numbers. window=True: the way out, once opened, also lets smoke out. Not in the base case: the climber's head is in that smoke."""
    h = I["houses"][house]; r = None; lag = kw.pop("lag", val(X, "alarm_lag")); esc = kw.pop("esc", {}); a = I["growth"][growth or I["fires"][fire]["growth"]]
    for name in ways_left(house, fire, place):
        w = h["ways"][name]; o, g = escape(w, place, **esc); z = geometry(house); hd = [head_of(w)]
        first = run(z, a, fire_height(house, fire), hd, until="alarm" if window else None, **kw); alarm = first["alarm"][0] + lag; at = alarm + (escape(w, place, **(esc | dict(climb_through=0, people=1)))[0])
        q = run(z, a, fire_height(house, fire), hd, open_at=at, opening=(w["sill"], w["top"], w["width"]), **kw) if window else first
        s = min(q["any"][0][0], q["above"][0]) if hd[0] < 1.0 else q["any"][0][0]      # crawling under the hot layer: heat from above counts too
        c = dict(way=name, alarm=alarm, layer=q["layer"][0][0], sight=q["sight"][0][0], heat=q["heat"][0][0], co=q["co"][0][0], above=q["above"][0], limit=s, left=s - alarm, out=o, ground=g, need=max(I["rule"]["times"] * g, I["rule"]["least"]), ways=len(ways_left(house, fire, place)))
        if r is None or c["left"] - c["out"] > r["left"] - r["out"]: r = c
    return r


def sensitivity(n=3000, seed=1):
    """The same fire and people for both houses, so that they are compared like with like; only the height of the head is drawn apart. Shares of runs, NOT chances of survival."""
    g = np.random.default_rng(seed); u = lambda d, k: g.uniform(*d[k]["r"], n); lg = lambda lo, hi: np.exp(g.uniform(math.log(lo), math.log(hi), n))
    p = dict(alpha=lg(I["growth"]["slow"], I["growth"]["ultrafast"]), free=u(M, "free_volume"), loss=u(M, "heat_loss"), soot=lg(*M["soot_yield"]["r"]), lag=u(X, "alarm_lag"), low=g.uniform(0, 1, n), wake=u(X, "wake"), climb=u(X, "climb_through"), ladder=u(X, "ladder_speed"), crawl=u(X, "crawl_speed")); o = {}
    head = {("kitchen", h): head_of(q["ways"]["far bed window"], g.uniform(0, 1, n)) for h, q in I["houses"].items()} | {("bed", "gooseneck"): g.uniform(1.4, 1.9, n), ("bed", "bumper"): g.uniform(.4, 1.2, n)}      # where the head is: drawn for each house on its own
    for fire, way in (("kitchen", "far bed window"), ("bed", "front door")):
        for house in I["houses"]:
            w = I["houses"][house]["ways"][way]; hd = head[fire, house]; q = run(geometry(house), p["alpha"], p["low"] * fire_height(house, fire), [hd], free=p["free"], loss=p["loss"], soot=p["soot"], dt=.2)
            lim = np.minimum(q["any"][0], q["above"]) if way == "front door" else q["any"][0]; left = lim - q["alarm"] - p["lag"]
            e = escape(w, "bed", wake=p["wake"], climb_through=p["climb"], ladder_speed=p["ladder"], crawl_speed=p["crawl"]); o[fire, house] = dict(left=left, spare=left - e[0], out=e[0], ground=e[1])
    return p, o


def report():
    o = []; P = lambda *q: o.append(" ".join(str(x) for x in q).rstrip()); names = {k: v["name"] for k, v in I["houses"].items()}; sec = lambda q: f"{q:.0f}" if q < NEVER else ">600"
    P("Fire against escape, both trailer finalists. FIRST HAND SUM, CALCULATED from ASSUMED places and SOURCED fire data. Not a fire model, not a proof of safety.\nSeconds after the fire starts to grow, unless named. Written by sim/fire/escape.py.\n")
    P("1 CROSS-CHECKS")
    for house in names:
        z = [[sum(l * w for l, w, *_ in geometry(house)), 1, 0, 2.44]]; hd = 1.68 if house == "gooseneck" else 1.19; A = z[0][0]
        P(f"  {house}, floor fire, fast, layer at {hd} m: hand formula {hand_formula(A * .8, 2.44, hd, .0469):.1f}, script without swelling {run(z, .0469, 0, [hd], swell=False, dt=.02, end=120)['layer'][0][0]:.1f}, with swelling {run(z, .0469, 0, [hd], dt=.02, end=120)['layer'][0][0]:.1f}")
    b = I["benchmark"]; q = {g_: run([[b["area"], 1, 0, b["height"]]], I["growth"][g_], .6, [b["head"]], limits=b["limits"]) for g_ in ("fast", "medium")}
    P(f"  NIST manufactured home, {b['area']} m2, their limits: measured average, flaming bedroom {sum(b['bedroom'])}, living room {sum(b['living room'])}; script, fast {q['fast']['any'][0][0]:.0f}, medium {q['medium']['any'][0][0]:.0f}")
    P(f"  Their alarms rang after {b['bedroom'][0]} (bedroom) and {b['living room'][0]}; script, fast and 20 s lag {q['fast']['alarm'][0] + 20:.0f}, medium {q['medium']['alarm'][0] + 20:.0f}\n")
    P("2 ROOMS")
    for house in names:
        z = geometry(house); up = sum(l * w * (2.44 - max(f, head_of(I['houses'][house]['ways']['far bed window']))) for l, w, f, c in z)
        P(f"  {house}: gross volume {volume(z):.1f} m3; volume above the climbing height at the bed window ({head_of(I['houses'][house]['ways']['far bed window']):.2f} m) {up:.1f} m3; bed window sill {I['houses'][house]['ways']['far bed window']['sill'] + I['road_to_floor']:.2f} m above the road")
    P("\n3 WAYS LEFT (lost: fire within 1 m of the way or of the path to it)")
    for house in names:
        for fire in I["fires"]:
            P(f"  {house} | {fire} | bed: {', '.join(ways_left(house, fire, 'bed')) or 'NONE'} | bath: {', '.join(ways_left(house, fire, 'bath')) or 'NONE'} | {I['lost'][house][fire]['why']}")
    P("\n4 TIME, base case. left = from the alarm until the first limit of SAF-10 breaks where the head is; out = last head outside; ground = both on the ground; rule = 3 x ground, at least 180")
    P("  house | fire | from | best way | alarm | layer there | 3 m sight | 60 C | 1,400 ppm | left | out | ground | rule | left minus out | meets the rule")
    for house in names:
        for fire in I["fires"]:
            for place in ("bed", "bath"):
                r = best(house, fire, place, esc=dict(people=1) if place == "bath" else {}); P("  " + " | ".join([house, fire, place, r["way"], *(sec(r[k]) for k in ("alarm", "layer", "sight", "heat", "co", "left", "out", "ground", "need")), f"{r['left'] - r['out']:.0f}", "yes" if r["left"] >= r["need"] and r["ways"] else "NO"]))
    P("\n5 ONE CHANGE AT A TIME, kitchen fire, two people from the bed by window: seconds left after the alarm")
    r = best("gooseneck", "kitchen", "bed"), best("bumper", "kitchen", "bed"); P(f"  needed until the last head is out: gooseneck {r[0]['out']:.0f}, bumper {r[1]['out']:.0f}")
    tries = {f"growth {k}": dict(growth=k) for k in I["growth"]} | {"free volume 65%": dict(free=.65), "free volume 100%": dict(free=1.), "alarm lag 10 s": dict(lag=10), "alarm lag 80 s": dict(lag=80), "heat loss 60%": dict(loss=.6), "heat loss 90%": dict(loss=.9), "soot 0.01": dict(soot=.01), "soot 0.10": dict(soot=.1)}
    for name, kw in tries.items(): q = [best(h, "kitchen", "bed", **kw)["left"] for h in names]; P(f"  {name}: gooseneck {q[0]:.0f}, bumper {q[1]:.0f}, difference {q[1] - q[0]:.0f}")
    q = [run(geometry(h), I["growth"]["medium"], .9, [hd], until="any")["any"][0][0] for h, hd in (("gooseneck", 1.45), ("bumper", 1.64))]; P(f"  worst for the bumper-pull, its climber's head at the top of the opening (1.64 m) and the gooseneck's at the sill (1.45 m): sight lost there at {q[1]:.0f}, gooseneck {q[0]:.0f}, difference {q[1] - q[0]:.0f}")
    P("\n6 ESCAPE TIME from the alarm: last head outside / on the ground")
    for house in names:
        w = I["houses"][house]["ways"]; f = lambda q: f"{q[0]:.0f} / {q[1]:.0f}"
        P(f"  {house}: one window {f(escape(w['far bed window']))}; a window each {f(escape(w['far bed window'], own_window=True))}; helping a child or an injured person {f(escape(w['far bed window'], helped=True))}; front door {f(escape(w['front door']))}; bath window, one person {f(escape(w['bath window'], 'bath', 1))}")
    P("\n7 COURSE OF ONE FIRE, kitchen, medium, all shut: s, bottom of the layer m, layer C, CO ppm, sight m, oxygen, kW")
    for house in names:
        for r in run(geometry(house), I["growth"]["medium"], .9, [1.0], trace=True, end=301)["rows"][3::3]: P(f"  {house} {r[0]:.0f} | {r[1]:.2f} | {r[2]:.0f} | {r[3]:.0f} | {r[4]:.1f} | {r[5]:.3f} | {r[6]:.0f}")
    P("\n8 WHAT HELPS: seconds left minus seconds needed (last head out), two people from the bed")
    base = {}; P("  change | gooseneck kitchen fire | bumper kitchen fire | gooseneck bed fire | bumper bed fire")
    def door(house, fire, gap, grow=None):
        z = geometry(house, True); bz = I["houses"][house]["zones"][I["houses"][house]["bed_zone"]]; q = run(z, I["growth"][grow or I["fires"][fire]["growth"]], fire_height(house, fire), [1.], door_gap=gap, bed_m3=volume([bz])); return q["bed_sight"][0] - q["alarm"][0] - val(X, "alarm_lag")
    cases = {"as drawn, one window": {}, "alarm that reacts late (80 s, not 20)": dict(lag=80), "alarm that reacts fast (10 s)": dict(lag=10), "a window and a ladder each": dict(esc=dict(own_window=True)), "no fixed ladder, 30 s to fetch and hang one": dict(esc=dict(put_ladder_out=30)),
             "the opened way also lets smoke out (do not count on it)": dict(window=True), "roof hatch of 0.5 m2 that opens at the alarm": dict(vent=.5), "roof hatch of 1.0 m2 that opens at the alarm": dict(vent=1.0), "mattress and bedding that burn slowly (slow, 525 kW at most)": dict(growth="slow", cap=525, only="bed"), "pan fire that cannot spread (111 kW at most)": dict(cap=111, only="kitchen")}
    for name, kw in cases.items():
        row = []
        for fire in ("kitchen", "bed"):
            for house in names:
                k = dict(kw); only = k.pop("only", fire); v = k.pop("vent", 0)
                if only != fire: row.append("-"); continue
                if v: k |= dict(vent_m2=v, vent_at=best(house, fire, "bed")["alarm"])
                r = best(house, fire, "bed", **k); s = r["left"] - r["out"]; base.setdefault((fire, house), s); row.append(f"{s:.0f} ({s - base[fire, house]:+.0f})")
        P("  " + " | ".join([name, *row]))
    row = []
    for house in names: r = best(house, "bed", "bed", growth="slow", cap=525, lag=10); row.append(f"{house} {r['left']:.0f} s left, rule {r['need']:.0f}")
    pack = "  bed fire, slow mattress and fast alarm together: " + ", ".join(row)
    for name, gap in (("shut door at the bed, gap 100 cm2 (what the air plan asks)", .01), ("shut door at the bed, gap closed by the smoke alarm, 10 cm2 left", .001)):
        row = []
        for house in names: s = door(house, "kitchen", gap) - escape(I["houses"][house]["ways"]["far bed window"])[0]; row.append(f"{'over ' if s > 450 else ''}{s:.0f} ({s - base['kitchen', house]:+.0f})")
        P("  " + " | ".join([name, *row, "-", "-"]))
    P(pack); row = []
    for house in names: r = best(house, "kitchen", "bed"); row.append(f"{house} {1.5 * r['limit'] - r['alarm']:.0f} s left, rule {r['need']:.0f}")
    P("  kitchen fire, all times to the limit 1.5 times longer, as the NIST tests suggest: " + ", ".join(row))
    P("\n9 SENSITIVITY, 3,000 draws, same fire and people in both houses, head height drawn for each house on its own, openings shut. Growth slow to ultrafast, volume, alarm, waking, climbing, soot, heat loss, head height, height of the flames. Shares of runs, NOT chances")
    p, s = sensitivity()
    for fire in ("kitchen", "bed"):
        a, c = s[fire, "gooseneck"], s[fire, "bumper"]; d = c["left"] - a["left"]; e = c["spare"] - a["spare"]; pc = lambda q: "/".join(f"{x:.0f}" for x in np.percentile(q, (5, 50, 95)))
        P(f"  {fire} fire: seconds left, 5/50/95%: gooseneck {pc(a['left'])}, bumper {pc(c['left'])}; bumper minus gooseneck, time left {pc(d)}, time to spare {pc(e)}")
        P(f"    bumper has more time to spare in {np.mean(e > 0):.0%}; last head out in time: gooseneck {np.mean(a['spare'] > 0):.0%}, bumper {np.mean(c['spare'] > 0):.0%}; 180 s and 3 times: gooseneck {np.mean(a['left'] >= np.maximum(180, 3 * a['ground'])):.1%}, bumper {np.mean(c['left'] >= np.maximum(180, 3 * c['ground'])):.1%}")
        if fire == "kitchen":
            rank = lambda q: np.argsort(np.argsort(q)); P("    what moves the time to spare most (rank correlation, bumper): " + ", ".join(f"{k} {np.corrcoef(rank(p[k]), rank(c['spare']))[0, 1]:+.2f}" for k in sorted(p, key=lambda k: -abs(np.corrcoef(rank(p[k]), rank(c['spare']))[0, 1]))))
    P("\n10 GAS OF ONE BATTERY PACK, no flame, all of it in the house, evenly mixed (six packs on board)")
    B = I["battery"]; t = B["test_gas_l"]; co = {"tested module, 8 of 16 cells": t["CO"], "16 cells at the same rate": 2 * t["CO"], "review, median in air": B["median_l_per_kwh"]["air"] * B["pack_kwh"] * B["co_share"], "review, median in inert gas": B["median_l_per_kwh"]["inert"] * B["pack_kwh"] * B["co_share"]}
    for house in names: v = volume(geometry(house)) * val(M, "free_volume"); P(f"  {house}: " + "; ".join(f"{k} {q:.0f} L CO = {q / v * 1000:.0f} ppm" for k, q in co.items()))
    P(f"  the tested module gave {sum(t.values()):.0f} L of gas, {t['HF']} L of it hydrogen fluoride, for which SAF-10 has no limit")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report(); (HERE / "results.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
