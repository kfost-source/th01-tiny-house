# SPDX-License-Identifier: GPL-3.0-or-later
"""Where is it coldest along the pipes that one frost valve empties, and does the valve feel it?  python water/plumbing/frost_grid.py   writes frost_grid.json
Level cuts through the house, heat flow in the steady state on a grid of 5 mm: outer walls, corner angle, shower sheets, valve box, linen cabinet, bath wall, cupboards. Four cuts: bath and front corner, kitchen, water bay, heater bay.
A bay's pipes are held against the valve of their own section. Every place is told as its share f: how far it lies from the room (0) toward the outdoors (1). Pipes are held as long as the frost valves' share is not smaller than theirs by more than the valves' own spread allows, at any outdoor temperature.
Air in a gap counts as a solid of its thickness over 0.18 m2K/W, or three times as much, whichever is worse; closed spaces also lose heat through the floor. ASSUMED: every heat figure but the wall, which is the shared target. Draughts, sun, wet foam, the way up and down and metal screws are left out: a trial has to measure it."""
import json
from pathlib import Path
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as la, yaml
HERE = Path(__file__).parent; P = yaml.safe_load((HERE / "plumbing.yaml").read_text(encoding="utf-8")); H = .005
WALL = .30                                          # params/th01.yaml u_opaque, films in it
WOOD, PLASTIC, FOAM, METAL, GLASSFIBRE, TOWELS = .13, .20, .033, 160.0, .35, .07
R_GAP, FILM_IN, FILM_OUT, R_FLOOR = .18, .13, .04, 3.6
OPENS, LATE = 3.0, 1.0; ALARM, SHUTS = 5.0, 7.0     # frost valve near 3 C, up to 1 C late; frost sensor; a person can shut the valve again over 7 C
BODY = 20.0                                         # W/mK, body of a valve of brass and plastic; 0.3 if it is all plastic
STREAM = 20.0                                       # W/m3K, room air through two openings of 100 cm2 into the 60 mm behind the goods: by hand 0.6 x 71 cm2 x 0.35 m/s (0.6 m high, 3 K) = 1.5 L/s = 1.8 W/K in 16 L, 109; a fifth is counted
K = P["corner_drain"]; BOX = K["box"]; V = {n: tuple(K["ways"][n][-1][:2]) for n in K["valves"]}
BATH = {"front wall behind the shower": (20, 420), "corner, both pipes": (70, 70), "corner, pipe enters from the sun wall": (120, 20), "corner, pipe enters from the front wall": (20, 120), "sun wall behind the shower": (560, 20), "sun wall behind the linen": (1000, 20), "linen strip, cold pipe": (1165, 20), "linen strip, hot pipe": (1147, 20), "linen strip, half way": (1165, 250), "old foot in the very corner": (20, 20)}


class Cut:
    """Blocks painted one over the other; the last one wins. k: heat conduction, nan the room, -1 outdoors. floor: W/m3K to the outdoors through the floor of a closed space. gain: W/m3K to the room by air that streams through openings."""
    def __init__(s, x1, y1, wall=WALL): s.x0 = s.y0 = -140; n = int((x1 + 140) / 5), int((y1 + 140) / 5); s.k = np.full(n, np.nan); s.loss, s.gain = np.zeros(n), np.zeros(n); s.sx, s.sy = np.zeros(n), np.zeros(n); k = .135 / (1 / wall - .17); s.k[:, :1] = s.k[:1, :] = -1; s.block(-135, x1, -135, 0, k); s.block(-135, 0, -135, y1, k); s.angle(x1, y1)
    def i(s, x): return int(round((x + 140) / 5))
    def block(s, x0, x1, y0, y1, k, floor=0.0): q = slice(s.i(x0), s.i(x1)), slice(s.i(y0), s.i(y1)); s.k[q] = k; s.loss[q] = floor
    def sheet(s, along, at, t, lim, m=METAL):
        q = slice(s.i(lim[0]), s.i(lim[1]))
        if along == "x": s.sx[q, s.i(at)] += m * t / 1000
        else: s.sy[s.i(at), q] += m * t / 1000
    def angle(s, x1, y1):
        for a, e in (("x", x1), ("y", y1)): s.sheet(a, -5, 1.0, (0, e), GLASSFIBRE); s.sheet(a, 0, 2.0, (0, 40), GLASSFIBRE)      # inner skin of the wall, corner angle
    def solve(s):
        k = np.pad(s.k, 1, constant_values=-2); sx, sy, loss, gain = (np.pad(q, 1) for q in (s.sx, s.sy, s.loss, s.gain)); solid = k > 0; n = np.full(k.shape, -1); n[solid] = np.arange(solid.sum()); c = n[solid]; a = k[solid]; diag, rhs, A = np.zeros(len(a)), np.zeros(len(a)), []      # -2: edge of the cut, no heat passes
        for ax, m in ((0, sx), (1, sy)):
            for d in (1, -1):
                kn, nn, mn = (np.roll(q, -d, ax) for q in (k, n, m)); b = kn[solid]; g = np.zeros(len(a)); q = b > 0; g[q] = 2 / (1 / a[q] + 1 / b[q]) + np.minimum(m[solid], mn[solid])[q] / H
                room, out = np.isnan(b), b == -1; g[room] = H / (H / 2 / a[room] + FILM_IN); g[out] = H / (H / 2 / a[out] + FILM_OUT); diag += g; rhs[out] += g[out]; A.append(sp.coo_matrix((-g[q], (c[q], nn[solid][q])), (len(a),) * 2))
        fl = loss[solid] * H * H; T = np.zeros(k.shape); T[k == -1] = 1; T[solid] = la.spsolve((sp.diags(diag + fl + gain[solid] * H * H) + sum(A)).tocsc(), rhs + fl); return lambda p: float(T[s.i(p[0]) + 1, s.i(p[1]) + 1])


def bath(foam=K["foam_mm"], plate=K["plate_mm"], collar=True, towels=True, air=1.0, wall=WALL, body=BODY):
    """towels: linen cabinet packed tight and its strip shut with something lying before it. plate 0: the metal has come loose. collar: box closed against the gap behind the sheets. All as designed unless told."""
    c = Cut(1600, 900, wall); b = c.block; gap = lambda d: d / 1000 / R_GAP * air; low = 1 / R_FLOOR; lin = TOWELS if towels else gap(200)
    b(1210, 1225, 0, 745, gap(10)); b(1215, 1225, 0, 745, WOOD); b(1225, 1550, 0, 735, gap(300), low / 1.9); b(1225, 1560, 735, 750, WOOD); b(1550, 1560, 0, 750, WOOD)      # entrance cupboard behind the bath wall
    b(0, 40, 0, 845, gap(40), low / 2); b(0, 875, 0, 40, gap(40), low / 2); b(40, 45, 40, 845, PLASTIC / 3); b(40, 860, 40, 45, PLASTIC / 3)      # gap behind the shower's sheets, 1.5 mm of plastic drawn 5 thick
    b(875, 1105, 0, 500, lin, low / .43); b(875, 1105, 0, 40, gap(40), low / .43); b(875, 890, 40, 500, WOOD); b(1105, 1120, 40, 485, WOOD); b(875, 1120, 485, 500, WOOD)
    b(1120, 1180, 0, 485, gap(60), low / .43); b(1120, 1180, 485, 500, .015 / .5 if towels else WOOD); b(1180, 1210, 0, 900, WOOD)
    x1, y1 = BOX[1], BOX[3]; f = 5 * max(1, round(foam / 5)); kf = FOAM * f / foam; b(40, x1, 40, y1, gap(60)); b(x1 - f, x1, 45, y1, kf); b(45, x1, y1 - f, y1, kf)
    if collar: b(0, 40, y1 - 20, y1, FOAM); b(x1 - 20, x1, 0, 40, FOAM); b(40, 45, 40, y1, gap(60)); b(40, x1, 40, 45, gap(60))
    for p in V.values(): b(p[0] - 15, p[0] + 15, p[1] - 15, p[1] + 15, body)
    if plate: (ax, ay), (bx, by) = (V[n] for n in K["valves"]); c.sheet("x", 0, plate, (0, ax)); c.sheet("y", ax - 5, plate, (0, ay - 10)); c.sheet("y", 0, plate, (0, by)); c.sheet("x", by - 5, plate, (0, bx - 10))
    q = c.solve(); return {n: q(p) for n, p in BATH.items()}, {n: q(p) for n, p in V.items()} | {"sensor": q(K["sensor"][:2])}


def kitchen(air=1.0, packed=True, wall=WALL, plate=K["plate_mm"], body=BODY, stream=0.0):
    """Mirrored: x from the rear wall, y from the far wall. Sink cupboard, open at its back, its neighbour under the hob beside it. Metal on the wall behind both drops and out to both valves. packed: goods up to the rail 60 mm ahead of the wall, both openings covered; stream: openings free."""
    c = Cut(1000, 900, wall); b = c.block; gap = lambda d: d / 1000 / R_GAP * air; low = 1 / R_FLOOR / .8; m = lambda x, y: (4677 - x, 2146 - y)
    b(0, 430, 0, 560, gap(300), low); b(430, 800, 0, 560, gap(300), low)
    if packed: b(0, 415, 0, 60, gap(60), low); b(0, 30, 0, 560, gap(60), low); b(30, 415, 60, 545, .10, low)
    b(0, 800, 545, 560, WOOD); b(790, 800, 0, 560, WOOD); b(415, 430, 42, 560, WOOD); b(15, 30, 42, 560, WOOD); b(250, 345, 40, 110, gap(60), low)      # things in it end before the valves and their funnel: the splash plate
    c.gain[c.i(30):c.i(415), c.i(0):c.i(60)] = stream; v = {n: m(*p[:2]) for n, p in P["indoor_funnels"]["kitchen"]["places"].items()}
    for x, y in v.values(): b(x - 13, x + 13, y - 15, y + 15, body)
    if plate:
        c.sheet("x", 0, plate, (270, 340))
        for x, y in v.values(): c.sheet("y", x, plate, (0, y - 10))
    q = c.solve(); W = P["ceiling_way"]; return {"kitchen, cold": ({"cold drop": q(m(*W["cold_kitchen"][-1][:2]))}, {"DV-108": q(v["DV-108"])}), "kitchen, hot": ({"hot drop": q(m(*W["hot"][-1][:2]))}, {"DV-109": q(v["DV-109"])})}


def heater_bay(air=1.0, wall=WALL):
    """x from the front wall, y from the far wall. The room under the treads between heater box and small tank, stair wall toward the toilet; no heat is counted from the heater, none through the treads."""
    c = Cut(1000, 900, wall); b = c.block; gap = lambda d: d / 1000 / R_GAP * air
    b(0, 473, 0, 508, gap(200)); b(473, 490, 0, 508, WOOD); b(0, 1000, 508, 540, WOOD); q = c.solve(); m = lambda x, y: (x, 2146 - y)
    return {f"heater bay, {n}": q(m(*p)) for n, p in {"pipes enter": (20, 1660), **P["heater_bay"]["cold_and_hot"], "worst corner, kept free of pipes": (20, 2130)}.items()}, {}


BAY = {"DV-104": ("pump", {"XV-102 inlet and VB-104": (4590, 45), "AC-101": (4547, 12), "F-101": (4590, 100), "PO": (4475, 140)}), "DV-106": ("suction", {"SJ": (4500, 180), "P-101": (4475, 168), "PO": (4475, 140)}), "DV-102": ("cold", {"XV-102 outlet": (4572, 45), "FS-102, FT-101, UV-101": (4530, 45), "riser": (4400, 20), "AC-103": (4457, 10)})}


def water_bay(air=1.0, wall=WALL, plate=K["plate_mm"], body=BODY):
    """x from the rear wall, y from the sun wall. The cabinet of the water treatment, every pipe against the valve of its own section. Metal lies on both walls from their corner and runs out to each valve; its real height is 70 mm, here it counts all the way up."""
    c = Cut(800, 700, wall); b = c.block; gap = lambda d: d / 1000 / R_GAP * air; b(0, 300, 0, 235, gap(200), 1 / R_FLOOR); b(0, 300, 220, 235, WOOD); b(285, 300, 0, 235, WOOD); m = lambda x, y: (4677 - x, y); v = {n: m(*P["places"]["water_bay"][n][:2]) for n in BAY}
    for x, y in v.values(): b(x - 15, x + 15, y - 15, y + 15, body)
    if plate:
        x, y = v["DV-102"]; c.sheet("x", 0, plate, (0, x)); c.sheet("y", x, plate, (0, y - 10)); c.sheet("y", 0, plate, (0, v["DV-106"][1]))
        for n in ("DV-104", "DV-106"): x, y = v[n]; c.sheet("x", y - 5, plate, (0, x - 10))
    q = c.solve(); return {f"water bay, {k}": ({n: q(m(*p)) for n, p in o.items()}, {d: q(v[d])}) for d, (k, o) in BAY.items()}


def room_when(t, f, out): return (t - f * out) / (1 - f)
def place(room, f, out): return room - f * (room - out)


CASES = {"as designed, all packed, openings covered": {}, "openings of the sink cupboard free": dict(stream=STREAM), "cupboards empty": dict(towels=False, packed=False), "air turns over in the gaps": dict(air=3), "air stands still, half the heat": dict(air=.5), "walls lose a third more": dict(wall=.40), "walls lose a third more, air turns over": dict(wall=.40, air=3), "bodies of the valves all plastic": dict(body=.3), "metal at the valves come loose": dict(plate=0), "box open to the gap": dict(collar=False), "metal loose and air stands still": dict(plate=0, air=.5), "metal loose and bodies all plastic": dict(plate=0, body=.3), "as drawn in house draft 11": dict(foam=15, plate=0, collar=False)}
FAULTS_IN_PAIRS = ("metal loose and air stands still", "metal loose and bodies all plastic")
OLD, FREE = "old foot in the very corner", "heater bay, worst corner, kept free of pipes"


def main():
    r = dict(opens_c=OPENS, late_c=LATE, cases={})
    for n, w in CASES.items():
        pick = lambda *a: {k: x for k, x in w.items() if k in a}; q = pick("air", "wall"); o = r["cases"][n] = {}; (p, v), hb = bath(**pick("foam", "plate", "collar", "towels", "air", "wall", "body")), heater_bay(**q)[0]; p |= hb
        for group, (pipes, valves) in {"front": (p, v), **kitchen(**pick("packed", "air", "wall", "plate", "body", "stream")), **water_bay(**pick("air", "wall", "plate", "body"))}.items():
            least = min(x for k, x in valves.items() if k != "sensor"); use = {k: x for k, x in pipes.items() if k not in ((FREE, "corner, both pipes") if n == "as drawn in house draft 11" else (FREE, OLD))}; g = o[group] = dict(shares={k: round(x, 3) for k, x in (pipes | valves).items()})
            for out in (-10, -20, -37):
                room = room_when(OPENS - LATE, least, out); t = {k: place(room, x, out) for k, x in use.items()}; k = min(t, key=t.get); d = g[f"{out} C outdoors"] = dict(coldest_pipe_c=round(t[k], 1), where=k, room_when_it_opens_on_time_c=round(room_when(OPENS, least, out), 1), room_to_shut_it_again_c=round(room_when(SHUTS, max(valves.values()), out), 1), room_at_the_alarm_c=round(room_when(ALARM, valves.get("sensor", max(valves.values())), out), 1))
                if group == "front": d["other_places_may_be_colder_than_the_bath_by_k"] = round(min(place(room, x, out) / (1 - x) for k, x in use.items() if not k.startswith(("corner", "old"))), 1)
    (HERE / "frost_grid.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__":
    for n, o in main()["cases"].items():
        print(f"\n{n}")
        for g, x in o.items(): print(" ", g, x["shares"]); print(*(f"     {k}: {v}" for k, v in x.items() if "outdoors" in k), sep="\n")
