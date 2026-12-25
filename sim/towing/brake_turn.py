# SPDX-License-Identifier: GPL-3.0-or-later
"""Full stop from 88 km/h in a turn, for the two finalists of compare_cases.yaml at 5,670 kg: all house brakes working, one axle's, one wheel's or all of them failed, and house wheels that may lock. SIMULATED from ASSUMED tyres, grip and brakes.
Truck: short bed, anti-lock. House brakes are set for the wheel loads at rest, as electric brakes on one controller are. Lane 3.66 m, house 2.55 m wide: hitch and rear may leave the circle by 0.55 m.
Run with the toolset loaded:  python sim/towing/brake_turn.py [margins|wet|wet_low|straight|rules|dry|dead_wheel|lock]     writes results/brake_turn, brake_margins, brake_wet or brake_straight .{txt,json}"""
import json, sys
import numpy as np
import compare_cases as C, gooseneck as Q, layout_final as A, run_all as R
RIGS = (("gooseneck 1 m shorter", 5.50), ("bumper-pull, tongue 0.5 m longer", 7.50)); GRIP = dict(dry=(.9, .8), wet=(.5, .4)); TURNS = (.18, .30); LANE = (3.66 - 2.55) / 2; START = 6.0
b = {"dry": .50, "wet": .30}                    # braking wanted, g: hard but short of the grip
CASES = {"all brakes work": ([1, 1, 1, 1], .9), "front axle failed": ([0, 0, 1, 1], .9), "rear axle failed": ([1, 1, 0, 0], .9), "one wheel failed, outside of the turn": ([0, 1, 1, 1], .9), "one wheel failed, inside of the turn": ([1, 0, 1, 1], .9), "both wheels of the inside failed": ([1, 0, 1, 0], .9), "all house brakes failed": ([0, 0, 0, 0], .9),
         "house brakes set 1.5 times too strong, anti-lock": ([1.5] * 4, .9), "house brakes set 1.5 times too strong, may lock": ([1.5] * 4, 1.0), "house wheels locked": ([9] * 4, 1.0)}


DRIVERS = (.006, .012, .02)                     # rad of steering per m of offset seen 20 m ahead, 0.2 s late: slow, middle and quick driver. ASSUMED


def look(q, rear):
    """What the stop did, in m from the circle driven before braking, + to the outside of this left turn: the hitch, and the middle of the house's rear."""
    h = np.array(q["hist"]); go = h[:, 0] >= START; P = h[:, 8:10]; T = P - rear * np.stack([np.cos(h[:, 10]), np.sin(h[:, 10])], 1); f = P[(h[:, 0] > START - 2.0) & ~go]; o = f.mean(0); f = f - o
    c = np.linalg.lstsq(np.c_[2 * f, np.ones(len(f))], (f ** 2).sum(1), rcond=None)[0]; R_ = float(np.sqrt(c[2] + c[0] ** 2 + c[1] ** 2)); c = c[:2] + o; d = lambda p: np.hypot(*(p - c).T) - R_; a, e = d(P), d(T); big = lambda x: float(x[np.argmax(abs(x))]); g = np.degrees(h[:, 1])
    r = dict(g=float(abs(h[~go][-1, 5])), radius=R_, rear_before=float(e[~go][-1]), hitch=big(a[go]), rear=big(e[go]), angle=float(abs(g[go]).max()), wheel=float(h[go, 7].min()), seconds=float(h[-1, 0] - START), metres=float(np.sum(np.hypot(*np.diff(P[go], axis=0).T))), stopped=bool(h[-1, 11] < 3.1), folded=bool(q["folded"]))
    return {**r, "ok": bool(max(abs(r["hitch"]), abs(r["rear"])) <= LANE and r["stopped"] and not r["folded"])}


def worst(rs):
    """The worst of several drivers and loads."""
    m = max(rs, key=lambda r: (r["folded"], max(abs(r["hitch"]), abs(r["rear"])))); return {**m, "hitch": max((r["hitch"] for r in rs), key=abs), "rear": max((r["rear"] for r in rs), key=abs), "angle": max(r["angle"] for r in rs), "metres": max(r["metres"] for r in rs), "wheel": min(r["wheel"] for r in rs), "folded": sum(r["folded"] for r in rs), "runs": len(rs), "ok": all(r["ok"] for r in rs)}


XS = (.005, .01, .02, .03, .04, .05, .06)
def text(r): return f"hitch {r['hitch']:+.2f}, rear {r['rear_before']:+.2f} before, {r['rear']:+.2f} most, angle {r['angle']:.0f} deg, {r['metres']:.0f} m" + (f"; FOLDED {r['folded']} of {r['runs']}" if r["folded"] else "; in the lane" if r["ok"] else "; OUT")


class Rigs:
    """The two finalists, and the steering that gives a wanted side pull."""
    def __init__(s, loads, points):
        s.b, s.y = {}, {}
        for n, a in RIGS:
            for w in loads: ov, zh = C.setup(C.C["trailers"][n]); t = C.state(C.C["trailers"][n], a, w); s.b[n, w] = (Q.rig(t, a, A.SHORT, tk=dict(overhang=ov)), t, zh, C.C["trailers"][n]["rear"])
        o = R.chrono([s.job(f"{n}|{w}|{r}|{v}|{x}", n, w, r, v, x, dict(start=99, truck=0, trailer=0), None, T=7) for n, w in s.b for r, v in points for x in XS])
        for n, w in s.b:
            for r, v in points: y = [0] + [abs(o[f"{n}|{w}|{r}|{v}|{x}"]["hist"][-1][5]) for x in XS]; m = next((i for i in range(1, 8) if y[i] <= y[i - 1]), 8); s.y[n, w, r, v] = y[:m]

    def job(s, key, n, w, road, v, amp, brake, gain, T=40):
        g, t, zh, _ = s.b[n, w]; return {**Q.job(key, g, t, v / 3.6, hold=dict(amp=amp, ramp=2.0), brake=brake), "T": T, "zh": zh, "mu1": GRIP[road][0], "mu2": GRIP[road][1], **({"driver": dict(gain=gain, ahead=20.0)} if gain else {})}

    def amp(s, n, w, road, v, lat): y = s.y[n, w, road, v]; assert lat < y[-1], (n, road, v, lat); return float(np.interp(lat, y, (0, *XS)[:len(y)]))


HEAD = f"House at 5,670 kg, driver who steers back to the circle driven before braking; worst of three drivers (and loads). m from that circle, + outside; room {LANE:.2f} m each way. Truck with anti-lock, rear axle braked for its weaker side"
def brake(truck, house, cap): return dict(start=START, truck=truck, trailer=house, set=True, cap=cap, low=True)


def main():
    out, res, js, info = [HEAD], {}, [], {}; print(HEAD); say = lambda s: (print(s), out.append(s)); K = Rigs(("planned", "rear"), [("dry", 88), ("wet", 88)])
    for n, w in K.b:
        for road, lat in (("dry", .18), ("wet", .18), ("dry", .30)):
            for c, (s, cap) in CASES.items():
                for d in DRIVERS: m = f"{n}|{road}|{lat}|{c}|{w}|{d}"; info.setdefault(f"{n}|{road}|{lat}|{c}", []).append((m, K.b[n, w][3])); js.append(K.job(m, n, w, road, 88, K.amp(n, w, road, 88, lat), brake(b[road], [b[road] * v for v in s], cap), d))
    o = R.chrono(js); say(f"Braking wanted {b['dry']} g dry, {b['wet']} g wet, from 88 km/h")
    for k, v in info.items(): r = res[k] = worst([look(o[m], x) for m, x in v]); say(f"{k:102} {text(r)}")
    save("brake_turn", out, res)


def save(n, out, res): (R.OUT / f"{n}.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / f"{n}.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n"); A.use("short")


def margins():
    """How strong the house brakes may be set without a working anti-lock, and the speed for the bend that gives 0.30 g at 88 km/h."""
    out, res, js, info = [HEAD], {}, [], {}; print(HEAD); say = lambda s: (print(s), out.append(s)); H = [0, .10, .15, .20, .25, .30, .35, .40, .45, .50, .60, .70, .80]; VS = (88, 84, 80, 76, 72); US = (88, 72); K = Rigs(("rear",), [("dry", v) for v in VS] + [("wet", v) for v in US])
    def add(k, *a): info.setdefault(k, []).extend((f"{k}|{d}", K.b[a[0], "rear"][3]) for d in DRIVERS); js.extend(K.job(f"{k}|{d}", a[0], "rear", *a[1:], d) for d in DRIVERS)
    for n, _ in RIGS:
        for road, v, lat in (("dry", 88, .18), ("wet", 88, .10), ("wet", 88, .18), ("wet", 72, .18 * (72 / 88) ** 2)):
            for h in H: add(f"{n}|{road}|{v}|{lat:.2f}|{h}", n, road, v, K.amp(n, "rear", road, v, lat), brake(.9 * GRIP[road][0], [h] * 4, 1.0))
        for v in VS:
            for c in ("all brakes work", "front axle failed", "one wheel failed, outside of the turn", "all house brakes failed"): add(f"{n}|speed|{v}|{c}", n, "dry", v, K.amp(n, "rear", "dry", v, .30 * (v / 88) ** 2), brake(b["dry"], [b["dry"] * q for q in CASES[c][0]], .9))
    o = R.chrono(js); say("speed km/h, side pull g, house braking without anti-lock (force over the load at rest), truck at its anti-lock limit. Then the bend that gives 0.30 g at 88 km/h at lower speeds, anti-lock working")
    for k, v in info.items(): r = res[k] = worst([look(o[m], x) for m, x in v]); say(f"{k:90} {text(r)}")
    save("brake_margins", out, res)


def wet(grip=None, name="brake_wet"):
    """The bend that gives 0.18 g at 88 km/h, on a wet road, taken slower. Anti-lock works. Each driver on its own as well as the worst. grip: (truck, house) in place of the usual wet grip."""
    if grip: GRIP["wet"] = grip
    out, res, js, info = [HEAD], {}, [], {}; print(HEAD); say = lambda s: (print(s), out.append(s)); VS = (88, 80, 76, 72, 68, 64, 60, 56, 52, 48); K = Rigs(("planned", "rear"), [("wet", v) for v in VS])
    for n, _ in RIGS:
        for c in ("all brakes work", "front axle failed", "rear axle failed", "one wheel failed, outside of the turn", "one wheel failed, inside of the turn", "all house brakes failed"):
            for v in VS:
                for w in ("planned", "rear"):
                    for d in DRIVERS: m = f"{n}|{c}|{v}|{w}|{d}"; info.setdefault(f"{n}|{c}|{v}", []).append((m, K.b[n, w][3], d)); js.append(K.job(m, n, w, "wet", v, K.amp(n, w, "wet", v, .18 * (v / 88) ** 2), brake(b["wet"], [b["wet"] * q for q in CASES[c][0]], .9), d))
    o = R.chrono(js); say(f"The bend that gives 0.18 g at 88 km/h, wet road, grip {GRIP['wet'][1]} house and {GRIP['wet'][0]} truck, 0.3 g of braking wanted, anti-lock working. Last: furthest from the circle with the slow / middle / quick driver, m")
    for k, v in info.items(): x = [(d, look(o[m], r)) for m, r, d in v]; r = res[k] = worst([q for _, q in x]); r["drivers"] = [max(max(abs(q["hitch"]), abs(q["rear"])) for e, q in x if e == d) for d in DRIVERS]; say(f"{k:90} {text(r)}; " + " / ".join(f"{q:.2f}" for q in r["drivers"]))
    save(name, out, res)


def straight():
    """Straight wet road with the same or uneven grip under the two sides, a small swerve just as the brakes come on, and a driver who steers back to the line. Worst of both loads, both weak sides and three drivers."""
    out, res, js, info = [], {}, [], []; say = lambda s: (print(s), out.append(s)); on = 1.0; q = {}
    ways = {"anti-lock works, 0.5 g": (.5, .9), "anti-lock failed, 0.5 g": (.5, 1.0), "anti-lock failed, 0.3 g": (.3, 1.0), "anti-lock failed, 0.2 g": (.2, 1.0), "anti-lock failed, 0.15 g": (.15, 1.0), "anti-lock failed, 0.1 g": (.1, 1.0), "house brakes off": (0, .9)}
    for n, a in RIGS:
        for w in ("planned", "rear"):
            ov, zh = C.setup(C.C["trailers"][n]); t = C.state(C.C["trailers"][n], a, w); g = Q.rig(t, a, A.SHORT, tk=dict(overhang=ov)); rear = C.C["trailers"][n]["rear"]
            for low in ("rear axle braked for its weaker side", "each wheel on its own"):
                for ped, p in (("full pedal", 1.0), ("gentle pedal, 0.15 g", .3)):
                    for road, sides in (("same grip 0.4", ((1, 1),)), ("grip 0.2 and 0.4", ((.5, 1), (1, .5)))):
                        for c, (h, cap) in ways.items():
                            for u in (88, 72, 56):
                                for side in sides:
                                    for gain in (.006, .012, .02):
                                        k = f"{n}|{low}|{ped}|{road}|{u}|{c}"; m = f"{k}|{w}|{side}|{gain}"; info.append((k, m, rear)); js.append({**Q.job(m, g, t, u / 3.6, steer=dict(amp=.01, hz=.5), brake=dict(start=on, truck=.5 * p, trailer=[h * p] * 4, set=True, cap=cap, low=low.startswith("rear"))), "T": 30, "zh": zh, "mu1": GRIP["wet"][0], "mu2": GRIP["wet"][1], "side": side, "driver": dict(gain=gain, ahead=20.0)})
    q = R.chrono(js); say(f"Straight wet road, 5,670 kg, truck tyres with a quarter more grip than the house's, truck with anti-lock, steering move of 0.01 rad as the brakes come on. Worst of 2 loads, 3 drivers and both weak sides: most that hitch and rear of the house leave the line, m (room {LANE:.2f}), largest angle to the truck, longest stop, folded runs")
    for k, m, rear in info:
        o = q[m]; h = np.array(o["hist"]); e = h[:, 9] - rear * np.sin(h[:, 10]); r = res.setdefault(k, dict(runs=0, folded=0, hitch=0.0, rear=0.0, angle=0.0, metres=0.0)); r["runs"] += 1; r["folded"] += bool(o["folded"])
        r["hitch"] = max(r["hitch"], float(abs(h[:, 9]).max())); r["rear"] = max(r["rear"], float(abs(e).max())); r["angle"] = max(r["angle"], float(np.degrees(abs(h[:, 1]).max()))); r["metres"] = max(r["metres"], float(np.sum(np.hypot(*np.diff(h[h[:, 0] >= on][:, 8:10], axis=0).T))))
    for k, r in res.items(): r["ok"] = r["folded"] == 0 and max(r["hitch"], r["rear"]) <= LANE; say(f"{k:140} hitch {r['hitch']:.2f}, rear {r['rear']:.2f}, {r['angle']:.0f} deg, {r['metres']:.0f} m, folded {r['folded']} of {r['runs']}{'; kept lane' if r['ok'] else ''}")
    (R.OUT / "brake_straight.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / "brake_straight.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n"); A.use("short")


NEW = (("gooseneck, battery behind the wheels", 5.67), ("bumper-pull, battery behind the wheels", 7.74))
KINDS = {"all brakes work": ([.3] * 4, .9, .3), "one axle failed": ([.3, .3, 0, 0], .9, .3), "one outer wheel failed": ([0, .3, .3, .3], .9, .3), "one inner wheel failed": ([.3, 0, .3, .3], .9, .3), "all house brakes failed": ([0] * 4, .9, .3),
         "anti-lock failed, 0.2 g, truck brakes fully": ([.2] * 4, 1.0, .9), "anti-lock failed, 0.3 g, truck brakes fully": ([.3] * 4, 1.0, .9)}      # house brakes front right, front left, rear right, rear left, g; share of the grip where the wheel is held; truck, g


def rules():
    """The wet-road rule: bends of three radii, two grips, three speeds, belongings at the rear wall, three drivers. Battery behind the wheels. Then the two dry bends at 88 km/h."""
    global RIGS
    RIGS = NEW; out, res, js, info = [HEAD], {}, [], {}; print(HEAD); say = lambda s: (print(s), out.append(s)); usual = GRIP["wet"]
    def add(K, k, n, road, v, lat, c): h, cap, tr = KINDS[c]; f = b["dry"] / .3 if road == "dry" else 1; js.extend(K.job(f"{k}|{d}", n, "rear", road, v, K.amp(n, "rear", road, v, lat), brake(min(tr, .9) * (f if tr < .9 else 1), [x * f for x in h], cap), d) for d in DRIVERS); info[k] = [(f"{k}|{d}", K.b[n, "rear"][3]) for d in DRIVERS]
    for g in ((.5, .4), (.4375, .35)):
        GRIP["wet"] = g; K = Rigs(("rear",), [("wet", v) for v in (64, 56, 48)])
        for n, _ in RIGS:
            for v in (64, 56, 48):
                for r in (340, 180, 130):
                    for c in KINDS: add(K, f"{n}|wet {g[1]}|{v} km/h|{r} m|{c}", n, "wet", v, (v / 3.6) ** 2 / r / 9.81, c)
    GRIP["wet"] = usual; K = Rigs(("rear",), [("dry", 88)])
    for n, _ in RIGS:
        for lat in (.18, .30):
            for c in list(KINDS)[:5]: add(K, f"{n}|dry|88 km/h|{lat:.2f} g|{c}", n, "dry", 88, lat, c)
    o = R.chrono(js); say("Wet: 0.3 g wanted; dry: 0.5 g. Each house wheel held by itself short of locking, unless the anti-lock has failed. Last: furthest from the circle with the slow / middle / quick driver, m")
    for k, v in info.items(): x = [look(o[m], r) for m, r in v]; r = res[k] = worst(x); r["drivers"] = [max(abs(q["hitch"]), abs(q["rear"])) for q in x]; say(f"{k:110} {text(r)}; " + " / ".join(f"{q:.2f}" for q in r["drivers"]))
    save("brake_rules", out, res)


def dry():
    """Dry bends for the driver's rule: side pulls from 0.10 to 0.30 g at 88 to 48 km/h, gooseneck with the battery behind the wheels."""
    global RIGS
    RIGS = NEW[:1]; out, res, js, info = [HEAD], {}, [], {}; print(HEAD); say = lambda s: (print(s), out.append(s)); VS = (88, 80, 72, 64, 56, 48); K = Rigs(("rear",), [("dry", v) for v in VS]); n = RIGS[0][0]; f = b["dry"] / .3
    for v in VS:
        for lat in (.10, .15, .20, .25, .30):
            if lat >= K.y[n, "rear", "dry", v][-1]: say(f"{v} km/h, {lat} g not reached with the steering tried"); continue
            for c in list(KINDS)[:5]:
                k = f"{v} km/h|{lat:.2f} g|{(v / 3.6) ** 2 / lat / 9.81:.0f} m|{c}"; h, cap, tr = KINDS[c]; info[k] = [f"{k}|{d}" for d in DRIVERS]
                js += [K.job(f"{k}|{d}", n, "rear", "dry", v, K.amp(n, "rear", "dry", v, lat), brake(tr * f, [x * f for x in h], cap), d) for d in DRIVERS]
    o = R.chrono(js); say("Dry road, 0.5 g wanted, speed, side pull, radius of the bend on a flat road")
    for k, m in info.items(): r = res[k] = worst([look(o[q], K.b[n, "rear"][3]) for q in m]); say(f"{k:62} {text(r)}")
    save("brake_dry", out, res)


def dead_wheel():
    """What helps when one inner wheel's brake is dead: ways the brake controller could answer. Order: front right (outer), front left (inner), rear right, rear left; g. Belongings at the rear wall, three drivers."""
    global RIGS
    RIGS = NEW[:1]; n = RIGS[0][0]; out, res, js, info = [HEAD], {}, [], {}; print(HEAD); say = lambda s: (print(s), out.append(s)); PT = (("dry", 88, .18), ("dry", 88, .20), ("dry", 88, .25), ("dry", 72, .25), ("wet", 56, .137)); K = Rigs(("rear",), sorted({(r, v) for r, v, _ in PT}))
    W = {"no answer": ([1, 0, 1, 1], 1), "rear inner brake dead instead, no answer": ([1, 1, 1, 0], 1), "outer brake of the same axle let go": ([0, 0, 1, 1], 1), "same, other axle braked harder": ([0, 0, 1.4, 1.4], 1), "all wheels on, other inner wheel braked harder": ([1, 0, 1, 1.4], 1),
         "outer brake of the same axle halved, other inner wheel harder": ([.5, 0, 1, 1.4], 1), "both outer brakes let go to match the inner side": ([.3, 0, .7, 1.4], 1), "no answer, truck brakes at 70%": ([1, 0, 1, 1], .7), "all four work": ([1, 1, 1, 1], 1)}
    for r, v, lat in PT:
        for c, (h, tr) in W.items(): k = f"{r}|{v} km/h|{lat} g|{c}"; info[k] = [f"{k}|{d}" for d in DRIVERS]; js += [K.job(f"{k}|{d}", n, "rear", r, v, K.amp(n, "rear", r, v, lat), brake(b[r] * tr, [b[r] * x for x in h], .9), d) for d in DRIVERS]
    o = R.chrono(js); say("One dead inner wheel brake: 0.5 g wanted dry, 0.3 g wet, full force at once")
    for k, m in info.items(): q = res[k] = worst([look(o[x], K.b[n, "rear"][3]) for x in m]); say(f"{k:95} {text(q)}")
    save("brake_dead_wheel", out, res)


def lock():
    """House brakes without anti-lock: the setting at which the lightest house wheel starts to lock. And the straight dry stop from 20 mph. Battery behind the wheels."""
    global RIGS
    RIGS = NEW; out, res, js, info = [], {}, [], []; say = lambda s: (print(s), out.append(s)); K = Rigs(("planned",), [("dry", 88), ("wet", 88)]); H = [.10, .15, .20, .25, .30, .35, .40, .45, .50, .55, .60, .65, .70]; V20 = 20 * .44704
    for n, _ in RIGS:
        g, t, zh, _ = K.b[n, "planned"]
        for road in ("dry", "wet"):
            for lat in (0, .30):
                for h in H: j = K.job(f"{n}|{road}|{lat}|{h}", n, "planned", road, 88, K.amp(n, "planned", road, 88, lat) if lat else 0, brake(h, [h] * 4, 1.0), 0); lat or j.pop("hold", None); js.append(j)
        for h in (.30, .40, .45, .50, 0): js.append({**Q.job(f"{n}|20 mph|{h}", g, t, V20, brake=brake(.9 * GRIP["dry"][0], [h] * 4, .9)), "T": 20, "zh": zh, "mu1": GRIP["dry"][0], "mu2": GRIP["dry"][1]})
    o = R.chrono(js); say("House braking (force over the load at rest) at which the lightest house wheel has no grip left: grip x load, less what the side pull uses. Truck braking as hard as the house")
    for n, _ in RIGS:
        for road in ("dry", "wet"):
            for lat in (0, .30):
                mu = GRIP[road][1]; f = []
                for h in H: a = np.array(o[f"{n}|{road}|{lat}|{h}"]["hist"]); a = a[(a[:, 0] >= START) & (a[:, 0] < START + 1.5)]; f.append(float(min(a[:, 7])) * np.sqrt(max(mu ** 2 - lat ** 2, 0)))
                w = next((h for h, x in zip(H, f) if h > x), None); res[f"{n}|{road}|{lat}"] = dict(first_lock=w, room=f); say(f"{n:42} {road}, side pull {lat:.1f} g: locks from {w} g (tried in steps of 0.05)")
        for h in (.30, .40, .45, .50, 0):
            a = np.array(o[f"{n}|20 mph|{h}"]["hist"]); a = a[a[:, 0] >= START]; v = a[:, 11]; dec = float((v[0] - v[-1]) / (a[-1, 0] - a[0, 0])); d = float(np.sum(np.hypot(*np.diff(a[:, 8:10], axis=0).T)) + v[-1] ** 2 / 2 / dec); res[f"{n}|20 mph|{h}"] = dict(metres=d, g=dec / 9.81)
            say(f"{n:42} stop from 20 mph, dry, house brakes {h} g: {d:.1f} m, {dec / 9.81:.2f} g once the brakes hold; 12.2 m leaves {(12.2 - d) / V20:.2f} s for the brakes to build up")
    save("brake_lock", out, res)


if __name__ == "__main__": dict(margins=margins, wet=wet, wet_low=lambda: wet((.4375, .35), "brake_wet_low"), straight=straight, rules=rules, dry=dry, dead_wheel=dead_wheel, lock=lock).get("".join(sys.argv[1:]), main)()
