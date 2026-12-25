# SPDX-License-Identifier: GPL-3.0-or-later
"""Should the bed door shut in a fire, stay open, or decide for itself? A HAND SUM with random mixes on top of bed_fire.py, not a fire model.
  python3 sim/fire/bed_door.py        writes bed_door.txt here. Inputs, labels and sources: bed_door.yaml, bed_fire.yaml

Two fires are run with the same people: one in the bed, one in the lower room. Each side of the door has two smoke sensors. Sensors, door and electronics may fail."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, yaml

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import bed_fire as F  # noqa: E402

E = F.E; I = yaml.safe_load((HERE / "bed_door.yaml").read_text(encoding="utf-8")); H = "gooseneck"; h = F.B["houses"][H]; DT = .5; END = 420.; NEVER = 1e9
LOW = E.I["houses"][H]["zones"][0]; A_LOW, A_BED = LOW[0] * LOW[1], h["length"] * h["width"]; TOP, DECK = h["ceiling"], h["floor"]; DOORWAY = (h["door"]["y"][1] - h["door"]["y"][0]) * (TOP - DECK)
KINDS = {"always shuts": "A", "never shuts": "B", "curtain, drawn at night": "C", "decides: first sensor wins": "D", "decides, and opens again if the bed's sensor follows": "E"}


def draw(n=None, seed=11):
    """People and bed fires as in bed_fire.py, and what this file adds. The same for every kind of door."""
    d = F.draw(n); n = d["n"]; g = np.random.default_rng(seed); u = lambda q, *m: np.exp(g.uniform(*np.log(q["r"]), (*m, n))) if q.get("log") else g.uniform(*q["r"], (*m, n)); O, S, L = I["other_fire"], I["detectors"], I["leaks"]
    return d | dict(growth=u(O["growth"]), height=u(O["height"]), mix=u(O["bed_mix"]), leak=u(L["door"]), cloth=u(L["curtain"]), lag=u(S["lag"], 4), travel=u(S["travel"]), more=u(S["behind_curtain"]), dead=g.uniform(0, 1, (4, n)), sticks=g.uniform(0, 1, n), wrong=g.uniform(0, 1, n))


def sensors(ring, d, where, curtain, fails, rooms="both"):
    """First sensor at the bed and first in the rooms, s after ignition. ring: when smoke at the ceiling of the burning side is thick enough. rooms: which kinds hang there."""
    S = I["detectors"]; t = ring + d["lag"] + np.array([0, S["scatter_later"], 0, S["scatter_later"]])[:, None]; far = d["travel"] + (d["more"] if curtain else 0); t[2:] += far if where == "bed" else 0; t[:2] += far if where == "rooms" else 0
    t = np.where(d["dead"] < fails, NEVER, t)
    if rooms != "both": t[2 if rooms == "scatter" else 3] = NEVER
    return t[:2].min(0), t[2:].min(0)


def door_shut(kind, bed, rooms, d, sticks, wrong, shuts_in):
    """When the door has shut, NEVER if it stays open."""
    D = I["door"]; first = np.minimum(bed, rooms); n = first.size
    if kind in "BC": return np.full(n, NEVER)
    shut = first + shuts_in
    if kind in "DE": lead = 0 if kind == "D" else D["together"]; stay = (bed <= rooms + lead) & (d["wrong"] >= wrong); shut = np.where(stay, NEVER, shut)
    return np.where((d["sticks"] < sticks) | (first >= NEVER), NEVER, shut)


def rooms_fire(d, alarm=None, shut=None, leak=None, end=END, push=True, trace=False, lower=0.):
    """A fire in the lower room. Until the door shuts, one layer lies under the ceiling of the whole house. Then the smoke that is in the bed space is stirred there and more leaks in.
    Without alarm: only when smoke at the ceiling is thick enough for a sensor. With it: is each sleeper out by the own window in time?"""
    n = d["n"]; free = F.FREE; far = np.full(n, NEVER); probe = alarm is None; shut = far if shut is None else shut; V = np.full(n, 1e-6); m = V * E.RHO; s = np.zeros(n); co = np.zeros(n); ring = np.full(n, NEVER)
    was = np.zeros(n, bool); bk = np.zeros(n); bc = np.zeros(n); bT = np.full(n, E.TA); vb = free * A_BED * (TOP - DECK) * d["mix"]; rows = []
    if not probe:
        ways = F.paths(h); go = [alarm + d["wake"][i] for i in (0, 1)]; at = [go[i] + F.length(ways[i][k]) / d["crawl"] + d["push_window" if push else "open_window"] for i, k in ((0, "sun"), (1, "far"))]; done = [at[i] + d["climb"][i] for i in (0, 1)]
        lost = [far.copy(), far.copy()]; opened = np.minimum(*at); mid = h["sill"] + (1 / 3 + d["head"] / 3) * (h["top"] - h["sill"])
    for i in range(int(end / DT)):
        t = i * DT; now = (t >= shut) & ~was; zone = np.where(was, 0., A_BED)
        z = level(V, zone)
        if now.any():      # the door shuts: the layer is split
            part = np.clip(TOP - np.maximum(z, DECK), 0, None) / (TOP - DECK); k0 = F.EXT * s / V; p = np.minimum(1, part / d["mix"]); keep = free * A_LOW * (TOP - z) / V
            bk, bc, bT = np.where(now, p * k0, bk), np.where(now, p * co / m * 29 / 28 * 1e6, bc), np.where(now, E.TA + p * (E.PER * V / m - E.TA), bT); keep = np.where(now, np.clip(keep, 0, 1), 1); V, m, s, co = V * keep, m * keep, s * keep, co * keep; was = was | now; zone = np.where(was, 0., A_BED); z = level(V, zone)
        T = E.PER * V / m; K = F.EXT * s / V; ppm = co / m * 29 / 28 * 1e6; ring = np.where((ring >= NEVER) & (K >= E.val(E.X, "alarm_extinction")) & (TOP - z > .05), t, ring); Q = np.minimum(d["growth"] * t * t, I["other_fire"]["cap"])
        if not probe:
            deep = np.maximum(TOP - np.maximum(z, DECK), 0); share = np.minimum(deep / (TOP - DECK), 1); q = .65 * leak * np.sqrt(2 * E.G * np.maximum(T - E.TA, 0) / E.TA * deep) * np.where(t >= opened, share, np.minimum(share, .5)) + Q * (1 - d["loss"]) / (E.PER * E.CP) * leak / (leak + .02) * (deep > 0)
            x = np.where(was, np.minimum(q * DT / vb, 1), 0); bk, bc, bT = bk + x * (K - bk), bc + x * (ppm - bc), bT + x * (T - bT)
            for j in (0, 1):
                head = np.where(t < go[j], h["mattress"] + .3, mid); bad = np.where(was, (bk >= 1) | (bT - 273 >= 60) | (bc >= E.LIM["co_ppm"]), ((z - lower < head) & ((K >= 1) | (T - 273 >= 60) | (ppm >= E.LIM["co_ppm"]))) | (T - 273 >= 185)) & (t >= alarm); lost[j] = np.where((lost[j] >= NEVER) & bad, t, lost[j])
        if trace: rows.append((t, z.copy(), K.copy(), T.copy(), bk.copy()))
        me = F.PL * np.cbrt(Q) * np.maximum(z - d["height"], 0) ** (5 / 3); dV = Q * (1 - d["loss"]) / (E.PER * E.CP); vo = np.minimum(np.where(z > .05, 0, dV), .5 * V / DT); f = vo / V; b = Q / F.HC
        V = np.clip(V + DT * (me / E.RHO + dV - vo), 1e-6, free * (A_LOW * TOP + zone * (TOP - DECK))); m = np.maximum(m + DT * (me - f * m), 1e-9); s = s + DT * (d["soot"] * b - f * s); co = co + DT * (.018 * b - f * co)
    if probe: return ring
    r = dict(safe=(lost[0] >= done[0]) & (lost[1] >= done[1]) & (alarm < NEVER), left=np.minimum(*lost) - alarm); return r | dict(rows=rows) if trace else r


def level(V, zone):
    a = F.FREE * (A_LOW + zone); slab = a * (TOP - DECK); return np.clip(np.where(V <= slab, TOP - V / a, DECK - (V - slab) / (F.FREE * A_LOW)), 0, TOP)


_ring = {}
def ring_at_bed(d, bedding, drape, grow=1.):
    """When smoke over the bed is thick enough for a sensor."""
    key = (id(d), bedding, drape is None, grow)
    if key not in _ring: f = F.B["fire"][bedding]; lr = np.log(f["growth"]); al = grow * np.exp(lr[0] + d["grow"] * (lr[1] - lr[0])); t = np.arange(0, 100, F.DT)[:, None]; far = np.full(d["n"], NEVER); q = F.smoke(h, al * t * t, d if drape is None else d | dict(drape=drape), far, far, far, far); _ring[key] = np.argmax((q["k"] >= E.val(E.X, "alarm_extinction")) & (TOP - q["z"] > .05), 0) * F.DT
    return _ring[key]


def compare(kind, d, bedding="legal, wool", push=True, fails=None, sticks=None, wrong=None, rooms="both", leak=None, grow=1., travel=1., shuts_in=None, mix=False, lower=0.):
    """Share out in time in a bed fire and in a fire elsewhere, and how often the door did the wrong thing."""
    fails = I["detectors"]["fails"] if fails is None else fails; sticks = I["door"]["sticks"] if sticks is None else sticks; wrong = I["door"]["smart_wrong"] if wrong is None else wrong; shuts_in = I["door"]["shuts_in"] if shuts_in is None else shuts_in; cloth = kind == "C"; d2 = d | dict(travel=d["travel"] * travel, growth=d["growth"] * grow); drape = d["cloth"] / DOORWAY if cloth else None
    bed, rm = sensors(ring_at_bed(d, bedding, drape, grow), d2, "bed", cloth, fails, rooms); al = np.minimum(bed, rm); shut = door_shut(kind, bed, rm, d, sticks, wrong, shuts_in); a = np.minimum(al, F.END); heard = al < NEVER
    r = F.simulate(H, bedding=bedding, push=push, d=d | (dict(drape=drape) if cloth else {}), alarm_at=a, shut_at=shut, grow=grow, mix=mix, drop=lower); in_bed = r["safe"] & heard; shut_bed = (shut < NEVER).mean()
    ring = rooms_fire(d2, end=150); bed, rm = sensors(ring, d2, "rooms", cloth, fails, rooms); al = np.minimum(bed, rm); shut = np.zeros(d["n"]) if cloth else door_shut(kind, bed, rm, d, sticks, wrong, shuts_in)
    q = rooms_fire(d2, al, shut, d["cloth"] if cloth else d["leak"] if leak is None else np.full(d["n"], leak), push=push, lower=lower); return dict(bed=in_bed.mean(), untouched=(in_bed & ~r["touched"]).mean(), rooms=q["safe"].mean(), left_bed=np.median(r["left"][heard]), left_rooms=np.median(q["left"][al < NEVER]), shut_bed=shut_bed, open_rooms=(shut >= NEVER).mean())


def both(r, w): return w * r["bed"] + (1 - w) * r["rooms"]
def even(a, b):
    """Share of bed fires at which a and b save equally many; None if one is better at every share."""
    x, y = b["rooms"] - a["rooms"], a["bed"] - b["bed"]; return x / (x + y) if x * y > 0 else None


def one(job): return compare(job[0], _d(), **job[1])
def _d():
    if not _draws: _draws.append(draw())
    return _draws[0]
_draws = []
def runs(d, jobs):
    """The cases side by side on four processors; each draws the same mixes."""
    with ProcessPoolExecutor(4) as ex: return list(ex.map(one, jobs))


def report():
    o = []; W = lambda *a: o.append(" ".join(str(x) for x in a)); d = draw(); w = I["headline_share"]; pc = lambda v: f"{v:.0%}"
    W("Which bed door in a fire? HAND SUM, CALCULATED from ASSUMED and SOURCED inputs. Not a fire model, not a proof of safety. Written by sim/fire/bed_door.py.")
    W("IN DOUBT since 2026-12-25: every share with the bed door open. A coarse simulation loses the windows 54 to 58 s after the alarm, this sum almost never. See reports/gate-3/fire-simulation-yardstick.md.")
    W(f"{d['n']} random mixes, the same for every door. Shares are shares of our guesses, NOT chances of survival. Bedding and windows as chosen in DEC-038.\n")
    W("1 CHECK against options.py, kitchen fire, middle case, door shut 10 s after the alarm, and never"); c1 = check(); W(f"  first limit behind the door {c1[0]:.0f} s after the start, options.py {c1[1]:.0f}; with the door open {c1[2]:.0f}, options.py {c1[3]:.0f}\n")
    def table(title, **k):
        W(title); W("  door | bed fire: out in time | and never touched by flames | s left, middle | door shut | fire elsewhere: out in time | s left, middle | door open | " + " | ".join(f"{q['v']:.1%} bed fires" for q in I["bed_share"].values())); r = runs(d, [(c, k) for c in KINDS.values()]); r = dict(zip(KINDS.values(), r))
        for n, c in KINDS.items(): q = r[c]; W(f"  {c} {n} | {pc(q['bed'])} | {pc(q['untouched'])} | {q['left_bed']:.0f} | {pc(q['shut_bed'])} | {pc(q['rooms'])} | {q['left_rooms']:.0f} | " + ("-" if c == "C" else pc(q["open_rooms"])) + " | " + " | ".join(f"{both(q, s['v']):.1%}" for s in I["bed_share"].values()))
        W("  bed fires must be more than this share before the second is better than the first: " + ", ".join(f"{a} to {b} " + ("no such share" if (e := even(r[a], r[b])) is None else pc(e)) for a, b in (("A", "B"), ("A", "D"), ("A", "E"), ("D", "E"))) + "\n"); return r
    table("2 NOTHING FAILS", fails=0, sticks=0, wrong=0); table("3 WITH FAILURES as in the input file")
    W(f"4 ONE THING CHANGED: bed fire / elsewhere / together at {w:.0%} bed fires"); W("  change | " + " | ".join(KINDS.values()) + " | D is better than A above this share of bed fires")
    rows = (("as in 3", {}), ("sensors fail in 19%, as battery alarms", dict(fails=.19)), ("door sticks in 3%", dict(sticks=.03)), ("door sticks in 30%", dict(sticks=.3)), ("electronics wrong in 20%", dict(wrong=.2)), ("rooms have only a light-scatter sensor", dict(rooms="scatter")), ("rooms have only an ionization sensor", dict(rooms="ion")),
                 ("smoke reaches the other side in half the time", dict(travel=.5)), ("door leaks 30 cm2", dict(leak=.003)), ("door leaks 200 cm2, no seals", dict(leak=.02)), ("ordinary bedding, windows as now", dict(bedding="legal, ordinary", push=False)), ("door needs 20 s to shut", dict(shuts_in=20)), ("hard start in the bed", dict(bedding="hard start")), ("all fires grow twice as fast", dict(grow=2.)), ("today's bedding and windows, all fires twice as fast", dict(bedding="legal, ordinary", push=False, grow=2.)), ("today's windows, hard start", dict(bedding="hard start", push=False)), ("today's bedding and windows, nothing fails", dict(bedding="legal, ordinary", push=False, fails=0, sticks=0, wrong=0)), ("smoke of a bed fire is stirred at once", dict(mix=True)), ("smoke hangs 0.2 m lower", dict(lower=.2)), ("0.2 m lower, hard start in the bed", dict(lower=.2, bedding="hard start")), ("0.2 m lower, today's bedding and windows", dict(lower=.2, bedding="legal, ordinary", push=False)), ("stirred, with today's bedding and windows", dict(mix=True, bedding="legal, ordinary", push=False)))
    res = runs(d, [(c, k) for _, k in rows for c in KINDS.values()])
    for j, (n, _) in enumerate(rows):
        r = res[5 * j:5 * j + 5]; e = even(r[0], r[3]); W(f"  {n} | " + " | ".join(f"{pc(q['bed'])} / {pc(q['rooms'])} / {both(q, w):.1%}" for q in r) + " | " + ("-" if e is None else pc(e)))
    return "\n".join(o) + "\n"


def check():
    import options as O
    L = O.LV["middle"]; one = {k: np.full(1, float(v)) for k, v in dict(loss=.75, soot=.038, growth=.01172, height=.9 * L["fire_height"], mix=1, head=0, crawl=.5, push_window=10).items()} | dict(n=1, wake=np.full((2, 1), 20.), climb=np.full((2, 1), 10.)); rows = lambda s, a: rooms_fire(one, np.full(1, a), np.full(1, s), np.full(1, L["leak"]), trace=True)["left"][0] + a
    start = rooms_fire(one, end=150)[0]; al = start + 10; return rows(al + 10, al), O.held_open(H, "kitchen", "middle", 10, "windows")[0], rows(NEVER, al), O.open_room(H, "kitchen", "middle", O.head(H, L, "windows"))[0]


if __name__ == "__main__":
    text = report(); (HERE / "bed_door.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
