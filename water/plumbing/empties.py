# SPDX-License-Identifier: GPL-3.0-or-later
"""Does every pipe section empty by itself? How much, how fast, and is there still pressure at the taps?
  python water/plumbing/empties.py          writes results.json and results.txt
Sections are cut at every valve as it stands without power and at every check valve. Unlike water/check_system.py this looks at heights."""
import json, math, sys
from pathlib import Path
import networkx as nx, yaml
HERE = Path(__file__).parent; G = 9.81
GARDEN_TANK = 3.0      # min for the 25 L through HV-106, garden/feed_tank.py, overflow()


def load(): return yaml.safe_load((HERE / "plumbing.yaml").read_text(encoding="utf-8"))
def area(mm): return math.pi / 4 * (mm / 1000) ** 2
def pipes(d): return [dict(a=a, b=b, kind=k, bore=o, m=l, **(r[0] if r else {})) for a, b, k, o, l, *r in d["pipes"]]


def sections(d):
    """Connected pieces between cut parts. A cut part ends each pipe on its own side; pipes of one kind of water at one cut part's port belong together only if the port is the same."""
    N = d["nodes"]; g = nx.Graph()
    for q in pipes(d):
        if q.get("tank_side") or q.get("pocket"): continue
        end = [f"{n}|{'c' if q['kind'] == 'c' else q['kind']}{'>' if n in ('P-101', 'XV-102', 'XV-106') and q[('b', 'a')[n == q['b']]] in ('PO', 'VB-102', 'HC') else ''}" if N[n].get("cut") else n for n in (q["a"], q["b"])]
        g.add_edge(*end, **q)
    out = []
    for c in nx.connected_components(g):
        s = g.subgraph(c); names = {n.split("|")[0] for n in c}
        tag = next((t for t, v in {"suction": "DV-106", "pump": "DV-104", "cold": "DV-102", "heater": "DV-103", "hot": "DV-109", "coil": "DV-107", "kitchen tail": "KIT", "basin tail": "BAS", "shower tail": "SH-1"}.items() if v in names), "+".join(sorted(names)))
        out.append((tag, s))
    return sorted(out, key=lambda t: t[0])


def empties(d):
    """List of faults: no drain, a sag, too little fall, a high point without air, a bore too narrow."""
    N, R = d["nodes"], d["rules"]; z = lambda n: N[n.split("|")[0]]["z"]; bad = []; info = {}
    for tag, s in sections(d):
        f = lambda n, k: N[n.split("|")[0]].get(k)
        dr = [n for n in s if f(n, "drain")] or [n for n in s if f(n, "purge")]; tail = tag.endswith("tail")
        if tail and not dr: dr = [min(s, key=z)]                       # basin: stub of 5 cm at the mixer, listed as a pocket
        want = R["two_drains"].get(tag, [None]); have = sorted(n.split("|")[0] for n in dr)
        if len(dr) != len(want) or want[0] and have != sorted(want): bad.append((tag, f"{len(dr)} drains: {', '.join(have)}"))
        if not dr or len(dr) > len(want): continue                       # two sections have run together, or a barrier is missing
        dr.sort(key=lambda n: n.split("|")[0]); ways = [nx.shortest_path(s, x) for x in dr]      # a pipe that climbs over a door has a drain on each side; every point must fall to one of them
        rises = lambda path: sum(max(0, z(lo) - z(up)) for up, lo in zip(path[::-1], path[::-1][1:])); lvl = {n: min((w[n] for w in ways), key=rises) for n in s}
        for n, path in lvl.items():
            for up, lo in zip(path[::-1], path[::-1][1:]):
                e = s.edges[up, lo]; m = e["m"]
                if not m: continue
                fall = (z(up) - z(lo)) / m
                if z(up) < z(lo) - 1e-9: bad.append((tag, f"sag at {up}: lower than {lo}"))
                elif m > .6 and fall < R["min_fall"] - 1e-9: bad.append((tag, f"{up} to {lo} falls only {fall:.3f}"))
        for u, v, e in s.edges(data=True):                              # also the pipe between two drains, which lies on nobody's way
            if e["m"] > .6 and e["bore"] != "vessel" and abs(z(u) - z(v)) / e["m"] < R["min_fall"] - 1e-9: bad.append((tag, f"{u} to {v} is too level"))
            if e["bore"] != "vessel" and d["bores_mm"][e["bore"]] < R["bore_min_mm"]: bad.append((tag, f"bore {u}-{v}"))
        for n in s:                                                     # every top must have air, or be a short closed stub
            nb = list(s[n]); top = all(z(x) <= z(n) for x in nb)
            if not top or f(n, "air") or f(n, "tap") or n in dr: continue
            goal = [x for x in s if f(x, "air") or f(x, "tap")] or [dr[0]]; ways = []
            for g in goal:                                              # water that hangs under this closed end: height, and metres of pipe down to the lowest point on the way to air
                path = nx.shortest_path(s, n, g, weight="m"); low = min(range(len(path)), key=lambda i: z(path[i]))
                ways.append((z(n) - z(path[low]), sum(s.edges[a, b]["m"] for a, b in zip(path[:low], path[1:low + 1]))))
            if not any(h <= R["stub_max_m"] + 1e-9 and m <= R["stub_max_pipe_m"] for h, m in ways): bad.append((tag, f"no air at the top {n}: {min(ways)[0]:.2f} m of water, {min(ways)[1]:.1f} m of pipe under it"))
        litres = sum(area(d["bores_mm"][e["bore"]]) * e["m"] * 1000 for _, _, e in s.edges(data=True) if e["bore"] != "vessel") + sum(f(n, "litres") or 0 for n in s) + (0.6 if tag == "pump" else 0)     # filter bowl 0.6 L ASSUMED
        litres_v = sum({"AC-101": 1.6, "AC-102": 3.3}.get(n, 0) for n in s)       # water the vessels hold and push out themselves
        top = max(z(n) for n in s); info[tag] = dict(litres=round(litres, 2), pushed_out_by_vessel=litres_v, top_m=top, bottom_m=z(dr[0]), drain=dr[0].split("|")[0], air=sorted(n.split("|")[0] for n in s if f(n, "air")), metres=round(sum(e["m"] for *_, e in s.edges(data=True)), 2))
    return bad, info


def drain_minutes(d, litres, top, bottom, bore=None, area_m2=None, tail=None):
    """Falling level through an opening. The water is spread evenly between top and bottom; the hose below adds head. Friction in the pipe is left out; the opening is by far the narrowest place."""
    D = d["drain"]; a = area(bore or D["valve_bore_mm"]) * D["cd"]; h = top - bottom; t = 0; n = 400; tail = D["tail_below_floor_m"] if tail is None else tail
    for i in range(n): y = h * (1 - (i + .5) / n); t += litres / 1000 / n / (a * math.sqrt(2 * G * (y + tail / 2)))      # half the tail counted
    return t / 60


def tank_minutes(d, bore=None):
    """The full tank through valve and hose: falling level, losses of entry, valve, bends, exit and hose wall."""
    D = d["drain"]; h = D["tank_hose"]; b = (bore or D["tank_bore_mm"]) / 1000; k = h["k"] + h["f"] * h["m"] / b; z0 = d["nodes"]["T-101"]["z"]; full = d["water_tanks"]["drinking"]["litres"] / 1000; top = z0 + full / D["tank_area_m2"]; n = 200
    return sum(full / n / (area(b * 1000) * math.sqrt(2 * G * (z0 + (top - z0) * (1 - (i + .5) / n) - h["outlet_z"]) / k)) for i in range(n)) / 60


def used_litres(d, stop=None):
    """Litres of each chamber up to its stop: foam 30 mm on sides and floor inside the outline, floor falling 4% across and 2% along (or as t["falls"] says) to a low point in the middle of the long side."""
    o = {}; at = lambda c: stop or d["tank_stops"][c]      # each chamber's own level contact, all year
    for n, t in d["used_tanks"].items():
        x0, x1, y0, y1, z0, z1 = t["box"]; w = t["wall_mm"]; fx, fy = t.get("falls", (.04, .02)); X, Y = x1 - x0 - 60 - 2 * w, y1 - y0 - 60 - 2 * w; deep = z1 - z0 - 30 - 2 * w - fx * X / 2 - fy * Y / 4; full = X * Y * deep / 1e6
        c = t.get("toilet_chamber"); toilet = (c["x"][1] - c["x"][0]) * (c["y"][1] - c["y"][0]) * deep / 1e6 if c else 0
        o |= {f"{n}, toilet": round(toilet * at(f"{n}, toilet")), f"{n}, grey": round((full - toilet) * at(f"{n}, grey"))} if c else {f"{n}, kitchen": round(full * at(f"{n}, kitchen"))}
    return o


def held_back(d, lean=.0175):
    """Most litres that stay in each tank when the house leans one degree along the tank, against its 2% fall. The cell at one end empties toward the low point, the other holds a wedge, plus what stands before it reaches the hole or tube."""
    o = {}; at = lambda c: stop or d["tank_stops"][c]      # each chamber's own level contact, all year
    for n, t in d["used_tanks"].items():
        x0, x1, y0, y1, *_ = t["box"]; walls = t["walls_y"]; w = (x1 - x0 - 60) / 1000; low = {"front": walls[0], "rear": sum(walls) / len(walls)}[n] / 1000; worst = 0
        for end in ((y0 + 30) / 1000, (y1 - 30) / 1000): L = abs(end - low); worst = max(worst, .5 * max(lean - t.get("falls", (.04, .02))[1], 0) * L * L * w * 1000)
        o[n] = round(worst, 1)
    return o


def bond_bore_mm(): return 2000 * math.sqrt(0.842 * 0.075 / 1000 / G)


def behind_mixer(d, start="TMV-4"):
    """Litres from the central mixer to each tap, and longest unflushed stub."""
    g = nx.Graph()
    for q in pipes(d):
        if q["kind"] in "mw": g.add_edge(q["a"], q["b"], l=area(d["bores_mm"][q["bore"]]) * q["m"] * 1000)
    return {t: round(nx.shortest_path_length(g, start, t, weight="l"), 2) for t in ("KIT", "BAS", "SH-1")}


CURVE = [(11.3, 0.0), (7.9, 0.69), (6.4, 1.38), (5.7, 2.07), (4.5, 2.76), (2.6, 3.45), (0.1, 4.14)]       # pump sheet, L/min and bar, from sim/water/inputs.yaml
AT8 = dict(filter=0.15, lamp=0.13, valve_meter=0.10)                                                       # bar at 8 L/min, same file
LIMITER = 0.36                                        # bar at 6 L/min in a 10 L/min flow limiter that needs 1 bar at full flow, ASSUMED
OUT = dict(KIT=(4.0, 0.6), BAS=(2.0, 0.5), **{"SH-1": (5.0, 0.6)})
def pump_bar(q):
    for (q1, p1), (q2, p2) in zip(CURVE, CURVE[1:]):
        if q <= q1 and q >= q2: return p1 + (q1 - q) / (q1 - q2) * (p2 - p1)
    return 0.0 if q > 11.3 else 4.14
def loss(q, m, mm, k):
    v = q / 60000 / area(mm); re = max(v * mm / 1000 / 0.8e-6, 1); f = 64 / re if re < 2300 else 0.316 / re ** .25; return (f * m / (mm / 1000) + k) * 500 * v * v / 1e5
def kv(q, k): return (q * .06 / k) ** 2


def at_tap(d, tap, hot=True):
    """One outlet open. All of the water is sent through the hot main (93% is), 57% of it through the heater. Returns L/min, pump bar, bar left at the outlet."""
    g = nx.Graph(); [g.add_edge(q["a"], q["b"], **q) for q in pipes(d) if q["kind"] in ("mw" if hot else "cw")]
    if hot: path = nx.shortest_path(g, "TMV-4", tap, weight="m")
    else: path = nx.shortest_path(g, "CW", tap, weight="m")
    es = [g.edges[a, b] for a, b in zip(path, path[1:])]; W, K0 = OUT[tap][0], OUT[tap][1]
    c = nx.Graph(); [c.add_edge(q["a"], q["b"], **q) for q in pipes(d) if q["kind"] == "c"]; cp = nx.shortest_path(c, "CW", "CV-101", weight="m"); cold = [c.edges[a, b] for a, b in zip(cp, cp[1:])]
    def need(q):
        s = sum(AT8.values()) * (q / 8) ** 2 + kv(q, 3.7) + loss(q, 1.5, 12.07, 12)                 # wet bay, XV-102 Cv 4.3
        if hot: s += sum(loss(q, e["m"], d["bores_mm"][e["bore"]], 1.0) for e in cold) + kv(q * .57, 1.5) + 0.05 * (q * .57 / 8) ** 2 + kv(q, 1.73) + 0.02 + kv(q, 1.5) + LIMITER * (q / 6) ** 2      # XV-105 only partly open at low pressure: Kv 1.5 of 3.6 ASSUMED; XV-106 the same; mixer Cv 2 SOURCED; check valve 0.02
        s += sum(loss(q, e["m"], d["bores_mm"][e["bore"]], 1.5) for e in es) + kv(q, 1.73)
        return s + (d["nodes"][tap]["z"] - d["nodes"]["T-101"]["z"]) * 0.0981 + K0 * (q / W) ** 2
    lo, hi = .1, 11.3
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if pump_bar(m) > need(m) else (lo, m)
    return dict(l_min=round(lo, 1), wanted=W, pump_bar=round(pump_bar(lo), 2))


def frost():
    """How much colder than its valve may a pipe be? Truma opens near 3 C, the ThermOmegaTech at 1.7 C. How long does a 9 mm pipe then take to freeze hard?"""
    r = {}
    for name, t in (("Truma FrostControl", 3.0), ("ThermOmegaTech HAT/FP", 1.7), ("Caleffi 108", 3.0)): r[name] = dict(opens_c=t, pipe_may_be_colder_by_k=t)
    kg = area(8.89) * 1000; ua = 8 * math.pi * .0127; r["hours_to_freeze_a_bare_9_mm_pipe_hard"] = {f"{t} C": round(kg * 334000 / (ua * -t) / 3600, 1) for t in (-1, -2, -5, -10)}
    c = 15 * 4186; tau = c / (35 / 39); r["heater_cools_65_to_C_in_h"] = {f"room {room} C": {f"{x}": round(tau * math.log((65 - room) / (x - room)) / 3600) for x in (49, 20, 4.4) if x > room} for room in (3, 1.7)}
    return r


def timeline(d, info):
    end = {}; hands = 0; run = {}
    for s in d["steps"]:
        start = max([end[x] for x in s["after"]] + [hands] + (list(run.values()) if s.get("wait") else [])); hands = start + s["act"]; end[s["id"]] = hands
        for q in s.get("run", []): run[q] = hands + info[q]["minutes"]
    return dict(hands_done_min=round(hands, 1), last_section_empty_min=round(max(run.values()), 1), hands_only_min=round(sum(s["act"] for s in d["steps"]), 1), each={k: round(v, 1) for k, v in run.items()})


def main():
    d = load(); bad, info = empties(d); D = d["drain"]
    for i in info.values(): i["minutes"] = round(drain_minutes(d, i["litres"] + i["pushed_out_by_vessel"], i["top_m"], i["bottom_m"]), 1)
    ps = pipes(d); tank = tank_minutes(d)
    r = dict(faults=bad, sections=info, tank_minutes=round(tank, 1), steps=timeline(d, info | {"tank": {"minutes": tank}, "garden tank": {"minutes": GARDEN_TANK}}), tank_minutes_frost_valve=round(drain_minutes(d, FULL := d["water_tanks"]["drinking"]["litres"], d["nodes"]["T-101"]["z"] + FULL / 1000 / D["tank_area_m2"], .08, tail=D["tail_below_floor_m"])), litres_behind_central_mixer=behind_mixer(d), taps_hot={t: at_tap(d, t) for t in OUT}, taps_cold={t: at_tap(d, t, False) for t in OUT},
             pipe_m={b: round(sum(q["m"] for q in ps if q["bore"] == b), 1) for b in "qht"}, pipe_kg=round(sum(q["m"] * d["kg_m"].get(q["bore"], 0) for q in ps), 2), used_tanks_l=used_litres(d), used_tanks_days={k: round(v / d["used_l_day"][k], 1) for k, v in used_litres(d).items()}, used_tanks_held_back_l_one_degree=held_back(d), pockets_l=round(sum(x["litres"] for x in d["pockets"]), 2), smallest_bore_mm_that_empties=round(bond_bore_mm(), 1), frost=frost())
    (HERE / "results.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
    o = [f"every section empties: {'FAIL ' + str(bad) if bad else 'pass'}, {len(info)} sections"]
    o += [f"  {t:13} {i['litres'] + i['pushed_out_by_vessel']:5.2f} L, {i['minutes']:4.1f} min through {i['drain']}, air at {', '.join(i['air']) or ('the open tap' if t.endswith('tail') else 'none, bubbles')}" for t, i in info.items()]
    o += [f"tank {d['water_tanks']['drinking']['litres']} L: {r['tank_minutes']} min by hand valve HV-101, {r['tank_minutes_frost_valve']} min by the frost valve alone", f"one person: {r['steps']}", f"litres behind the central mixer: {r['litres_behind_central_mixer']}", f"hot, one tap: {r['taps_hot']}", f"cold, one tap: {r['taps_cold']}", f"pipe: {r['pipe_m']} m, {r['pipe_kg']} kg", f"used water, L to the stop: {r['used_tanks_l']}, days: {r['used_tanks_days']}", f"smallest bore that empties: {r['smallest_bore_mm_that_empties']} mm", f"frost: {r['frost']}"]
    (HERE / "results.txt").write_text("\n".join(o) + "\n", encoding="utf-8"); print("\n".join(o)); return bool(bad)


if __name__ == "__main__": sys.exit(main())
