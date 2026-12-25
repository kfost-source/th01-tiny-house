# SPDX-License-Identifier: GPL-3.0-or-later
"""When does the house lift a wheel, and when does it tip (SAF-30)? Shorter gooseneck, axles 5.67 m, battery behind the wheels, short-bed truck, dry road, 3D model with springs. SIMULATED.
The ball holds no roll. Added to the older runs: tyres that give. Upwards: 600 kN/m a tyre, in series with 2 Hz springs, so 1.75 Hz. Sideways: 45 mm at the moment of lifting, run as a narrower track. An offset of the centre of mass is run the same way, wind and bend toward the heavy side. All ASSUMED.
Run with the toolset loaded:  python sim/towing/tipping.py     writes results/tipping.{txt,json}; with "carts": study cases with another battery, results/tipping_carts*.{txt,json}"""
import sys
import numpy as np
import brake_turn as K, compare_cases as C, gooseneck as Q, layout_final as A, run_all as R, side_wind as S
from loads import props
NAME, AX = S.NAME, 5.67; GIVE = .045; ROOM = 2.42 - .235 - 2.02            # how much wider the track may get
HAND = lambda z, half: half / z
# name: (kg, belongings place, offset m, spring Hz with tyres, tyre give m, track wider m, centre higher m)
BASE = dict(ax=AX, kg=5373, off=.024, hz=1.75, give=GIVE, wide=0, up=0)
CASES = {"light, 4,950 kg": dict(kg=4950), "middle, 5,373 kg": {}, "heavy, 5,670 kg": dict(kg=5670), "middle, as the older runs: stiff tyres, 2 Hz, centred": dict(off=0, hz=2.0, give=0),
         "middle, battery on the sun side: 70 mm off, 50 mm higher": dict(off=.07, up=.05), "light, 70 mm off, 50 mm higher": dict(kg=4950, off=.07, up=.05), "middle, centred": dict(off=0), "middle, soft springs, 1.4 Hz with tyres": dict(hz=1.4), "middle, stiffer springs, 2.1 Hz with tyres": dict(hz=2.1),
         "middle, centre 50 mm lower": dict(up=-.05), "middle, track 100 mm wider": dict(wide=.10), f"middle, track {1000 * ROOM:.0f} mm wider, the most in 2.42 m": dict(wide=ROOM), "light, track 165 mm wider and centred": dict(kg=4950, wide=ROOM, off=0), "heavy, track 165 mm wider and centred": dict(kg=5670, wide=ROOM, off=0)}
LIGHT = ("light, 4,950 kg", "middle, 5,373 kg", "heavy, 5,670 kg", "light, 70 mm off, 50 mm higher", "light, track 165 mm wider and centred", "heavy, track 165 mm wider and centred")
AMPS = (.02, .03, .04, .05, .06, .08); DROPS = (.05, .10, .15)


PLACES = {"carts at 1.615 m": [(410, 1.615, .46, 1.0)], "carts at 1.27 m": [(410, 1.27, .46, .8)], "lead batteries behind the wheels, 300 kg": [(300, 4.160, .50, .6), (45, 4.160, .50, .6)], "lead batteries behind the wheels, 155 kg": [(155, 4.160, .50, .6), (45, 4.160, .50, .6)]}; AXLE = dict(zip(PLACES, (5.44, 5.40, 5.67, 5.60)))
FLOOR = {f"floor pack {m} kg {n}": [(m, x, .55, 1.6)] for m in (316, 412) for n, x in (("ahead of the axles", 1.90), ("over the axles", None), ("behind the wheels", 4.160))}      # one flat pack between the rails, middle 0.55 m above the road; None: at the axles. It stands in for the whole 361 kg group
NEXT = "two trays of 220 kg"; FLOOR[NEXT] = [(220, 2.9525, .50, .51), (220, 3.9995, .50, .51)]
HEAVY = "two trays of 227.5 kg, 455 kg with guard and shields"; FLOOR[HEAVY] = [(227.5, 2.9525, .50, .51), (227.5, 3.9995, .50, .51)]
TRAYS = "two trays of 210 kg, between the axles and behind them"; FLOOR[TRAYS] = [(210, 2.9525, .50, .51), (210, 3.9995, .50, .51)]                                                  # places from the battery page, 2026-12-25


def items(kg, battery=None, **k):
    """The house's parts. battery: a name in PLACES, whose parts (kg, m behind the front wall, m above the road, length) stand in for the 361 kg battery group; the fill keeps the total. With lead batteries the 45 kg of barrier, heating and doors stay."""
    it = A.load(kg, **k); new = [(m, x + A.PIN, z, n) for m, x, z, n in {**PLACES, **FLOOR}.get(battery, ())]; return it + [(-361, A.BATTERY, .50, .6), *new, (361 - sum(r[0] for r in new), A.MID, 1.2, A.REAR - A.F)] if new else it


def carts():
    """Study cases for another battery, everything centred, each with its own axle place: hitch, sway, then the same runs as main(). Carts with today's track and the widest."""
    A.use("short"); C.setup(C.C["trailers"][NAME]); js, out, res = [], [], {}; say = lambda s: (print(s), out.append(s)); LOADS = {"planned": {}, "belongings at the rear wall": dict(cargo_rear=1), "belongings at the front wall": dict(cargo_front=1), "half at the rear wall": dict(cargo_rear=.5), "half at the front wall": dict(cargo_front=.5)}; c = {}
    for b in PLACES:
        for a in (AXLE[b] - .05, AXLE[b], AXLE[b] + .05):
            for kg in (4950, 5373, 5670):
                for l, k in LOADS.items():
                    t = props(items(kg, b, **k), a); res[f"{b}|{a:.2f}|{kg}|{l}"] = dict(hitch=t["tongue"], share=t["frac"], z=t["z"], iz=t["iz"])
                    if a == AXLE[b]: js += A.jobs(f"{b}|{kg}|{l}", t, a)
                r = [res[f"{b}|{a:.2f}|{kg}|{l}"] for l in LOADS]; say(f"{b}, axles {a:.2f} m, {kg} kg: hitch " + "; ".join(f"{l} {q['hitch']:.0f} kg = {q['share']:.1%}" for l, q in zip(LOADS, r)))
    o = R.chrono(js); say("Swing left at 88 km/h after three cycles, limit 5%: long bed / short bed / short bed with soft springs")
    for b in PLACES:
        for kg in (4950, 5373, 5670): say(f"{b}, {kg} kg: " + "; ".join(f"{l} " + " / ".join(f"{x:.1%}" for x in res.setdefault(f"sway|{b}|{kg}|{l}", A.show(o, f"{b}|{kg}|{l}")["88"])) for l in LOADS))
    K.save("tipping_carts_sway", out, res); b = list(PLACES)
    for q, p, tracks in (("carts at 1.615 m", 0, (0, ROOM)), ("carts at 1.27 m", 1, (0,)), ("lead 300 kg", 2, (0,))):
        for w in tracks:
            for n, kg in (("light", 4950), ("heavy", 5670)): c[f"{q}, {n}" + (", track 165 mm wider" if w else "")] = dict(kg=kg, off=0, wide=w, battery=b[p], ax=AXLE[b[p]])
    main(c, tuple(c), "tipping_carts")



def floor(only=None, name="floor_battery"):
    """A flat battery between the frame rails, 0.55 m above the road, against today's place (0.50 m, behind the wheels): the axle places the packing rule allows, sway, the lifting pull and the wind rule. Everything centred for the pull."""
    import wind_steps as W
    ov, zh = C.setup(C.C["trailers"][NAME]); A.use("short"); js, out, res, ax = [], [], {}, {}; say = lambda s: (print(s), out.append(s)); KG = (4950, 5373, 5670)
    def at(b, a, kg, **k):
        if b and FLOOR[b][0][1] is None: m = FLOOR[b][0][0]; return props(A.load(kg, **k) + [(-361, A.BATTERY, .50, .6), (m, a, .55, 1.6), (361 - m, A.MID, 1.2, A.REAR - A.F)], a)
        return props(items(kg, b, **k), a)
    for b in only or (None, *(k for k in FLOOR if k not in (NEXT, HEAVY))):
        n = b or "battery as today"; ok = [a for a in np.arange(5.2, 5.86, .01) if all(at(b, a, kg, cargo_front=.5)["tongue"] <= 1225 and at(b, a, kg, cargo_rear=.5)["frac"] >= .188 for kg in KG)]; a = ax[b] = float(round(np.mean(ok), 2)) if ok else None
        if a is None: say(f"{n}: no axle place fits the packing rule"); continue
        r = {kg: [at(b, a, kg, **k) for k in ({}, dict(cargo_rear=.5), dict(cargo_front=.5))] for kg in KG}; res[n] = dict(window=[float(ok[0]), float(ok[-1])], axle=a, hitch={kg: [t["tongue"] for t in v] for kg, v in r.items()}, z={kg: v[0]["z"] for kg, v in r.items()})
        say(f"{n}: axles {ok[0]:.2f} to {ok[-1]:.2f} m behind the pin; at {a:.2f}: " + "; ".join(f"{kg} kg hitch {v[0]['tongue']:.0f} ({v[0]['frac']:.1%}), half rear {v[1]['tongue']:.0f}, half front {v[2]['tongue']:.0f}, centre {v[0]['z']:.2f} m high" for kg, v in r.items()))
        for kg in KG:
            js += A.jobs(f"{n}|{kg}|rear", at(b, a, kg, cargo_rear=1), a) + A.jobs(f"{n}|{kg}|planned", r[kg][0], a); j = {**Q.job(f"{n}|{kg}|turn", Q.rig(r[kg][0], a, A.SHORT, tk=dict(overhang=ov)), r[kg][0], 88 / 3.6, hold=dict(amp=.16, ramp=16.0)), "zh": zh, "hz2": BASE["hz"], "T": 17}; j["track2"] -= 2 * BASE["give"]; js.append(j)
    print(len(js), "runs"); o = R.chrono(js)
    for n in res:
        q = {}
        for kg in KG: h = np.array(o[f"{n}|{kg}|turn"]["hist"]); i = np.nonzero(h[:, 7] <= .01)[0]; q[kg] = dict(sway=max(max(A.show(o, f"{n}|{kg}|{l}")["88"]) for l in ("planned", "rear")), lift=float(abs(h[i[0], 5])) if len(i) else None)
        res[n].update(run=q); say(f"{n}: swing left, worst, all belongings at the rear wall / side pull that lifts a wheel: " + "; ".join(f"{kg} kg {x['sway']:.1%} / {x['lift']:.3f} g" for kg, x in q.items()))
    K.save(name, out, res)
    if only: return
    for b, a in ax.items():
        if b and FLOOR[b][0][1] is None: W.T.FLOOR[b] = [(FLOOR[b][0][0], a - A.PIN, .55, 1.6)]
    W.rule([(b, a) for b, a in ax.items() if b and a and ("412" in b or b == TRAYS)])


def tracks():
    """What a wider track and the proposed 215/75R17.5 tyre bring, with the battery as two trays of 220 kg and the axles at 5.67 m; and what a drinking tank forgotten half full takes away with the owner's weight plan. The stiffer tyre is ASSUMED to give 30 mm sideways instead of 45, and to raise the sideways springing from 1.75 to 1.80 Hz."""
    import garden_water as G
    ov, zh = C.setup(C.C["trailers"][NAME]); K.RIGS = K.NEW[:1]; M = K.Rigs(("rear",), [("dry", v) for v in (88, 72)]); A.use("short"); out, res, js, gs = [], {}, [], tuple(range(8, 25)); say = lambda s: (print(s), out.append(s)); hold = dict(amp=M.amp(NAME, "rear", "dry", 72, .15), ramp=2.0)
    new = dict(give=.030, hz=1.80); W = {"track 2.02 m, tyre as today": {}, "track 2.02 m, new tyre": new, "track 2.16 m, tyre as today": dict(wide=.14), "track 2.16 m, new tyre": dict(wide=.14, **new), "track 2.185 m, new tyre": dict(wide=.165, **new)}; H = {"likely, 5,373 kg, 24 mm off": {}, "bad: 4,950 kg, 70 mm off, 50 mm higher": dict(kg=4950, off=.07, up=.05)}
    def job(k, q, t, v, g=None, **kw): j = {**Q.job(k, g or Q.rig(t, q["ax"], A.SHORT, tk=dict(overhang=ov)), t, v / 3.6, **kw), "zh": zh, "hz2": q["hz"], "T": 10}; j["track2"] += q["wide"] - 2 * (q["give"] + q["off"]); return j
    for w, o in W.items():
        for h, u in H.items():
            q = {**BASE, **o, **u}; t = props(items(q["kg"], NEXT), q["ax"]); t["z"] += q["up"]; js.append({**job(f"{w}|{h}|turn", q, t, 88, hold=dict(amp=.16, ramp=16.0)), "T": 17})
            for v in (88, 72):
                for x in gs: js.append(job(f"{w}|{h}|{v}|{x}", q, t, v, sidewind=dict(speed=x, start=6.0, rise=.5, hold=4.0, sign=-1, ahead=20, table=S.lorry, side=S.SIDE, roof=S.ROOF, height=S.PRESS), **({"hold": hold} if v == 72 else {})))
    tank = {}
    for n, w in (("tank empty", "no loose water"), ("drinking tank half full, 100 L", G.HALF)):
        _, kg, f, x, l, *z = G.WATER[w]; it = items(5373, NEXT) + ([(l, x, z[0], .6)] if kg else []); t = props(it, BASE["ax"]); tank[n] = t; g = lambda tk: G.wet(w, t, tk, tk=dict(overhang=ov))
        js.append({**job(f"{n}|turn", BASE, t, 88, g(A.SHORT), hold=dict(amp=.16, ramp=16.0)), "T": 17}); js += [job(f"{n}|{a}", BASE, t, 88, g(A.SHORT), steer=dict(amp=a, hz=.5)) for a in (.02, .03)]
        for tn, (tk, hz) in A.TR.items(): js += [{**Q.job(f"{n}|{tn}|{kn}|88", G.wet(w, t, tk), t, R.SLOW, **kw), "T": 14, "hz2": hz} for kn, (kw, _) in A.KINDS.items()]
    print(len(js), "runs"); o = R.chrono(js); low = lambda k: max(0.0, float(np.array(o[k]["hist"])[:, 7].min())); lift = lambda k: float(abs(np.array(o[k]["hist"])[np.nonzero(np.array(o[k]["hist"])[:, 7] <= .01)[0][0], 5]))
    say("Side pull that lifts a wheel / gust from 20 degrees ahead that lifts it at 88 km/h straight / at 72 km/h in a 0.15 g bend / what the wheel keeps there at 10 m/s")
    for h in H:
        for w in W: r = [lift(f"{w}|{h}|turn"), *(next((x for x in gs if low(f"{w}|{h}|{v}|{x}") <= .01), None) for v in (88, 72)), *(low(f"{w}|{h}|{v}|10") for v in (88, 72))]; res[f"{h}|{w}"] = r; say(f"{h}, {w}: {r[0]:.3f} g / {r[1]} m/s / {r[2]} m/s / {r[3]:.0%} and {r[4]:.0%}")
    for n, t in tank.items(): r = dict(kg=t["m"], hitch=t["tongue"], share=t["frac"], sway=[float(x) for x in A.show(o, n)["88"]], lift=lift(f"{n}|turn"), swerve=[low(f"{n}|{a}") for a in (.02, .03)]); res[n] = r; say(f"{n}: {r['kg']:.0f} kg, hitch {r['hitch']:.0f} kg = {r['share']:.1%}; swing left " + " / ".join(f"{x:.1%}" for x in r["sway"]) + f"; lifts at {r['lift']:.3f} g; swerves of about 0.24 and 0.34 g leave " + " / ".join(f"{x:.0%}" for x in r["swerve"]))
    K.save("tracks", out, res)

def main(CASES=CASES, LIGHT=LIGHT, name="tipping"):
    ov, zh = C.setup(C.C["trailers"][NAME]); K.RIGS = K.NEW[:1]; M = K.Rigs(("rear",), [("dry", v) for v in (88, 72, 56, 48)]); A.use("short"); out, res, js, st = [], {}, [], {}; say = lambda s: (print(s), out.append(s))
    amp = lambda v, g: M.amp(NAME, "rear", "dry", v, g) if g else 0.0
    def add(k, c, v, hold=None, **kw):
        q, t = st[c]; g = Q.rig(t, q["ax"], A.SHORT, tk=dict(overhang=ov)); j = {**Q.job(k, g, t, v / 3.6, **({"hold": hold} if hold else {}), **kw), "zh": zh, "hz2": q["hz"]}; j["track2"] += q["wide"] - 2 * (q["give"] + q["off"]); return j
    for c, o in CASES.items():
        q = {**BASE, **o}; t = props(items(q["kg"], q.get("battery")), q["ax"]); t["z"] += q["up"]; st[c] = (q, t)
        js.append({**add(f"{c}|turn", c, 88, dict(amp=.16, ramp=16.0)), "T": 17})
        for x in AMPS: js.append({**add(f"{c}|swerve|{x}", c, 88, steer=dict(amp=x, hz=.5)), "T": 8})
    for c in LIGHT:
        for v, g in ((88, 0), (72, 0), (72, .15), (72, .21), (56, .15), (56, .25), (56, 0), (48, .15)):
            for d in DROPS: js.append({**add(f"{c}|drop|{v}|{g}|{d}", c, v, dict(amp=amp(v, g), ramp=2.0) if g else None, drop=dict(start=6.0, end=8.0, depth=d)), "T": 12})
            for x in (.02, .03, .04, .05): js.append({**add(f"{c}|bendswerve|{v}|{g}|{x}", c, v, dict(amp=amp(v, g), ramp=1.0) if g else None, steer=dict(amp=x, hz=.5)), "T": 8}); js[-1]["steer"]["late"] = 4.0; js[-1]["T"] = 12
            for w in (8, 10, 12, 14, 16, 18, 20): js.append({**add(f"{c}|wind|{v}|{g}|{w}", c, v, dict(amp=amp(v, g), ramp=2.0) if g else None, sidewind=dict(speed=w, start=6.0, rise=.5, hold=4.0, sign=-1, table=S.lorry, side=S.SIDE, roof=S.ROOF, height=S.PRESS)), "T": 10})
    print(len(js), "runs"); o = R.chrono(js); H = lambda k: np.array(o[k]["hist"]); low = lambda k, a=0: max(0.0, float(H(k)[H(k)[:, 0] >= a][:, 7].min())); lean = lambda k: float(np.degrees(abs(H(k)[:, 6]).max())); mark = lambda k: f"{low(k):.0%}" + (" TIPS" if lean(k) > 20 else "")
    say("Slowly tightening bend at 88 km/h: side pull where a wheel lifts / greatest side pull before the lean passes 15 degrees (tips). By hand: rigid house (half track / height), then with tyre give and offset, no springs. Swerve of one sine at 0.5 Hz: greatest side pull and what the lightest wheel keeps")
    for c, (q, t) in st.items():
        h = H(f"{c}|turn"); k = np.nonzero(h[:, 7] <= .01)[0]; k2 = np.nonzero((np.degrees(abs(h[:, 6])) > 15))[0]; half = 1.01 + q["wide"] / 2; lift = float(abs(h[k[0], 5])) if len(k) else None; tip = float(abs(h[:k2[0] + 1, 5]).max()) if len(k2) else None
        res[c] = dict(z=t["z"], lift=lift, tip=tip, hand=half / t["z"], hand_give=(half - q["give"] - q["off"]) / t["z"], swerve=[[x, float(abs(H(f"{c}|swerve|{x}")[:, 5]).max()), low(f"{c}|swerve|{x}"), lean(f"{c}|swerve|{x}")] for x in AMPS])
        say(f"{c}, centre {t['z']:.2f} m high: lifts at {lift and round(lift, 2)} g, tips at {tip and round(tip, 2)} g; by hand {half / t['z']:.2f} and {res[c]['hand_give']:.2f} g; swerves " + "; ".join(f"{g:.2f} g {w:.0%}{' TIPS' if l > 20 else ''}" for _, g, w, l in res[c]["swerve"]))
    say("What the lightest house wheel keeps of its load")
    for c in LIGHT:
        for v, g in ((88, 0), (72, 0), (72, .15), (72, .21), (56, .15), (56, .25), (56, 0), (48, .15)):
            a = f"{c}|%s|{v}|{g}|"; r = dict(drop=[f"{max(0, H(a % 'drop' + str(d))[:, -1].min()):.0%}, {lean(a % 'drop' + str(d)):.1f} deg" for d in DROPS], swerve=[mark(a % "bendswerve" + str(x)) for x in (.02, .03, .04, .05)], swerve_g=[round(float(abs(H(a % "bendswerve" + str(x))[:, 5]).max()), 2) for x in (.02, .03, .04, .05)], wind=[mark(a % "wind" + str(w)) for w in (8, 10, 12, 14, 16, 18, 20)]); res[f"{c}|{v}|{g}"] = r
            say(f"{c}, {v} km/h, bend {g} g: outer wheels drop 50/100/150 mm: what the lightest INNER wheel keeps, lean " + " / ".join(r["drop"]) + "; swerve in the bend, up to " + " / ".join(f"{q} g {w}" for q, w in zip(r["swerve_g"], r["swerve"])) + "; gust 8 to 20 m/s " + " / ".join(r["wind"]))
    K.save(name, out, res)


if __name__ == "__main__": carts() if "carts" in sys.argv else floor([HEAVY], "floor_battery_455") if "455" in sys.argv else floor() if "floor" in sys.argv else tracks() if "tracks" in sys.argv else main()
