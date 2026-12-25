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


def items(kg, battery=None, **k):
    """The house's parts. battery: a name in PLACES, whose parts (kg, m behind the front wall, m above the road, length) stand in for the 361 kg battery group; the fill keeps the total. With lead batteries the 45 kg of barrier, heating and doors stay."""
    it = A.load(kg, **k); new = [(m, x + A.PIN, z, n) for m, x, z, n in PLACES.get(battery, ())]; return it + [(-361, A.BATTERY, .50, .6), *new, (361 - sum(r[0] for r in new), A.MID, 1.2, A.REAR - A.F)] if new else it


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


if __name__ == "__main__": carts() if "carts" in sys.argv else main()
