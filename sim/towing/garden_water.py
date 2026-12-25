# SPDX-License-Identifier: GPL-3.0-or-later
"""May the garden keep its water on the road? Shorter gooseneck, axles 5.67 m, battery behind the wheels, 5,670 kg, 88 km/h. SIMULATED with the 3D model, which lets one body of water move sideways in the house.
Water: three garden tanks side by side along the house, each about 0.75 m wide across the house and 0.16 m long inside, 52 L (ASSUMED from the space in the layout), plus 24 L in the channels. A tank's first sideways wave, linear (CALCULATED); water that hits lid or wall is not covered.
Also here: a truck with 358 kg more over its rear axle, and all belongings at the front wall, for the highest hitch load.
Run with the toolset loaded:  python sim/towing/garden_water.py [sway|brake|tip|forgotten|small]     writes results/water_<name>.{txt,json}"""
import json, sys
import numpy as np
import brake_turn as K, compare_cases as C, gooseneck as Q, layout_final as A, run_all as R
from hitch_window import wave
from loads import props
NAME, AX, X = "gooseneck, battery behind the wheels", 5.67, 1.79 + A.PIN; WASTE = .43 + A.PIN


def tanks(litres, cells=1, n=3): s, f = wave(litres / n, .75, .16, cells); return s * litres, f


# name: (garden water aboard kg, swinging kg, Hz, m behind the pin, waste water aboard kg)
WATER = {"no loose water": (33, 0, 0, X, 0), "garden 33 kg (storage tanks lowered to 25 L)": (33, *tanks(25), X, 0), "garden 129 kg, as in normal use": (129, *tanks(105), X, 0), "garden 129 kg, a wall in each tank": (129, *tanks(105, 2), X, 0),
         "garden 102 kg, tanks half full": (102, *tanks(78), X, 0), "garden 179 kg, tanks brim full": (179, *tanks(155), X, 0), "garden 129 kg, ALL of it swinging at the house's own rate": (129, 129, .5, X, 0),
         "garden 33 kg and 30 kg in the drinking tank": (33, 44, .47, 4.65, 0), **{f"waste tank as first drawn, {l} L": (33, wave(l, 1.2, .62, 1)[0] * l, wave(l, 1.2, .62, 1)[1], WASTE, l - 5) for l in (60, 90, 120)},
         "waste tank as first drawn, 120 L, a wall in the middle": (33, wave(120, 1.2, .62, 2)[0] * 120, wave(120, 1.2, .62, 2)[1], WASTE, 115)}
# The tanks of the new plan (gate2/interior-short af72790): name: litres, middle behind the front wall m, length along the house m, width of the widest cell m, all cells as that one, middle above the road m
TANKS = {"front waste tank": (122, .44, .64, .562, 1.38 / .562, .585), "rear waste tank": (65, 4.0975, .675, .433, 1.223 / .433, .625), "drinking tank, no inner walls": (200, 2.725, 1.11, .70, 1, 1.165)}
OLD = {"front waste tank as in the earlier design, one wall, half full": (60, .455, .67 * 1.45 / .798, .798, 1, .585), "rear waste tank as in the earlier design, one wall, half full": (36, 3.2375, .675, .65, 2, .625)}
for n, (l, x_, ln, w_, k, z_) in TANKS.items():
    for lab, u in (("full", 1), ("half full", .5), ("a quarter full", .25), ("a sixth full", 1 / 6)): sh, hz = wave(l * u, w_, ln * k, 1); WATER[f"{n}, {lab}, {l * u:.0f} L"] = (33, sh * l * u, hz, x_ + A.PIN, l * u, z_)
for n, (l, x_, ln, w_, k, z_) in OLD.items(): sh, hz = wave(l, w_, ln * k, 1); WATER[f"{n}, {l} L"] = (33, sh * l, hz, x_ + A.PIN, l, z_)
HALF = "drinking tank, no inner walls, half full, 100 L"


def house(w, **k):
    A.use("short"); g, _, _, xw, ww, *z = WATER[w]; it = A.load(5670, **k); return props(it + [(g - 33, X, .7, .5), (ww, xw if ww else WASTE, z[0] if z else .7, .6), (33 - g - ww, A.MID, 1.2, A.REAR - A.F)], AX)


def wet(w, t, truck, **o):
    _, kg, f, x, *_ = WATER[w]; g = Q.rig(t, AX, truck, slosh=kg, slosh_x=x, **o)
    if kg: u = 2 * np.pi * f; g.update(ks=kg * u * u, cs=2 * .01 * kg * u)
    return g


def save(n, out, res): (R.OUT / f"water_{n}.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); (R.OUT / f"water_{n}.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")


def heavy(name, kg=358): q = Q.N["trucks"][name]; return dict(mass=q["mass"] + kg, front_share=q["mass"] * q["front_share"] / (q["mass"] + kg))


def sway():
    C.setup(C.C["trailers"][NAME]); out, res, js, info = [], {}, [], {}; say = lambda s: (print(s), out.append(s))
    for w in WATER:
        for lab, k in (("as planned", {}), ("belongings at the rear wall", dict(cargo_rear=1))):
            t = house(w, **k); info[w, lab] = t
            for tn, (tk, h) in A.TR.items(): js += [{**Q.job(f"{w}|{lab}|{tn}|{kn}|88", wet(w, t, tk), t, R.SLOW, **kw), "T": 14, "hz2": h} for kn, (kw, _) in A.KINDS.items()]
    for lab, k in (("as planned", {}), ("belongings at the rear wall", dict(cargo_rear=1))):
        t = house("no loose water", **k); info["truck with 358 kg more at the back", lab] = t
        for tn, (tk, h) in A.TR.items(): js += [{**Q.job(f"truck with 358 kg more at the back|{lab}|{tn}|{kn}|88", Q.rig(t, AX, tk, tk=heavy(tk)), t, R.SLOW, **kw), "T": 14, "hz2": h} for kn, (kw, _) in A.KINDS.items()]
    o = R.chrono(js); say("Swing left after three cycles, limit 5%, worst of lane change, gust and passing truck: long bed / short bed / short bed with soft springs.")
    for (w, lab), t in info.items():
        v = A.show(o, f"{w}|{lab}")["88"]
        res[f"{w}|{lab}"] = dict(hitch_kg=t["tongue"], share=t["frac"], left=v, swinging_kg=WATER[w][1] if w in WATER else 0, hz=WATER[w][2] if w in WATER else 0)
        say(f"{w} ({res[f'{w}|{lab}']['swinging_kg']:.0f} kg swing, {res[f'{w}|{lab}']['hz']:.2f} Hz), {lab}, hitch {t['tongue']:.0f} kg = {t['frac']:.1%}: " + " / ".join("UNREAD" if q != q else f"{q:.1%}" for q in v))
    save("sway", out, res)



def small():
    """More inner walls against a forgotten quarter, and how many litres left after draining are harmless. Same runs as sway(). A film on a flat floor swings slowly; a puddle in a corner may not, so the leftover water is also run with ALL of it swinging at the house's own rate (harsh bound)."""
    C.setup(C.C["trailers"][NAME]); out, res, js, info, cs = [], {}, [], {}, {}; say = lambda s: (print(s), out.append(s))
    WALLS = {"front waste tank, four walls": ("front waste tank", .355, 1.38 / .355), "rear waste tank, four walls": ("rear waste tank", .280, 1.223 / .280), "drinking tank, one wall": ("drinking tank, no inner walls", .380, .70 / .380)}
    def put(name, tank, l, w, k): _, x, ln, *_, z = TANKS[tank]; sh, hz = wave(l, w, ln * k, 1); cs[name] = (33, sh * l, hz, x + A.PIN, l, z)
    for n, (tk, w, k) in WALLS.items():
        l0, _, _, w0, k0, _ = TANKS[tk]
        for lab, l in (("a quarter", l0 / 4), ("a tenth", l0 / 10), ("5 L", 5)): put(f"{n}, {lab}, {l:.1f} L", tk, l, w, k); lab != "a quarter" and put(f"{tk}, walls as now, {lab}, {l:.1f} L", tk, l, w0, k0)
        for l in (1, 3, 5, 8):
            for hz in (.45, .5, .55): cs[f"{tk}, {l} L all swinging|{hz}"] = (33, l, hz, TANKS[tk][1] + A.PIN, l, TANKS[tk][5])
    m = {"drinking tank, no inner walls": 7.7, "front waste tank": 4.7, "rear waste tank": 2.6}; x = sum(l * TANKS[n][1] for n, l in m.items()) / 15 + A.PIN; g = WATER["garden 33 kg (storage tanks lowered to 25 L)"][1]
    for hz in (.45, .5, .55): cs[f"left in all three after draining, 15 L|{hz}"] = (33, 15, hz, x, 15, .8); cs[f"the same and the garden tanks at 25 L|{hz}"] = (33, 15 + g, hz, (15 * x + g * X) / (15 + g), 15, .8)
    # plumbing's corrected rates (step over the wheel cover, uneven walls), shares as the first wave of the widest cell
    for n, tk, l, hz in (("drinking tank with its step, no wall", "drinking tank, no inner walls", 50, .55), ("drinking tank, wall at the step", "drinking tank, no inner walls", 50, .93), ("drinking tank, wall at the step", "drinking tank, no inner walls", 20, .62), ("drinking tank, two walls", "drinking tank, no inner walls", 20, 1.2), ("rear waste tank, four walls, corrected", "rear waste tank", 16.2, .94)): cs[f"{n}, {l} L at {hz} Hz"] = (33, .8 * l, hz, TANKS[tk][1] + A.PIN, l, TANKS[tk][5])
    for n in ("front waste tank", "rear waste tank"):
        for l in (18, 40): _, x_, ln, w, k, z = TANKS[n]; put(f"believed empty, hole blocked: {n}, walls as now, {l} L", n, l, w, k); put(f"believed empty, hole blocked: {n}, four walls, {l} L", n, l, *WALLS[n + ", four walls"][1:])
    WATER.update(cs)
    for w in cs:
        for lab, k in (("as planned", {}), ("belongings at the rear wall", dict(cargo_rear=1))):
            t = house(w, **k); info[w, lab] = t
            for tn, (tk, h) in A.TR.items(): js += [{**Q.job(f"{w}|{lab}|{tn}|{kn}|88", wet(w, t, tk), t, R.SLOW, **kw), "T": 14, "hz2": h} for kn, (kw, _) in A.KINDS.items()]
    print(len(js), "runs"); o = R.chrono(js); say("Swing left after three cycles, limit 5%, worst of loads, trucks and disturbances (UNREAD: a run without a readable swing)")
    for w in cs: v = [float(q) for lab in ("as planned", "belongings at the rear wall") for q in A.show(o, f"{w}|{lab}")["88"]]; res[w] = dict(left=v, kg=cs[w][1], hz=cs[w][2])
    for w in dict.fromkeys(q.split("|")[0] for q in cs): v = [q for k in res if k.split("|")[0] == w for q in res[k]["left"]]; k = next(k for k in res if k.split("|")[0] == w); say(f"{w}" + (f" ({res[k]['kg']:.1f} kg swing, {res[k]['hz']:.2f} Hz)" if "|" not in k else " (worst of 0.45, 0.50, 0.55 Hz)") + f": {max((q for q in v if q == q), default=0):.1%}" + (" UNREAD" if any(q != q for q in v) else ""))
    save("small", out, res)


def dry():
    """Leftovers after draining together with the garden tanks at 25 L, at the lowest hitch share a wrong scale allows (18%) and at the planned one. Rear waste tank at its new place ahead of the axles (house x 2,126 to 2,460) and at the old one."""
    C.setup(C.C["trailers"][NAME]); out, res, js, info = [], {}, [], {}; say = lambda s: (print(s), out.append(s)); g = WATER["garden 33 kg (storage tanks lowered to 25 L)"][1]; xs = dict(d=2.725, f=.44)
    for lab, l in (("nothing left", (0, 0, 0)), ("2 + 1 + 1 L", (2, 1, 1)), ("4 + 3 + 2 L", (4, 3, 2)), ("8 + 5 + 3 L", (8, 5, 3))):
        for rn, xr in (("rear tank ahead of the axles", 2.293), ("rear tank at its old place", 4.0975)):
            for sh in (.18, .20):
                t = A.slid(.20, sh, 5373, a=AX)[0]; m = sum(l) + g; x = (l[0] * xs["d"] + l[1] * xs["f"] + l[2] * xr + g * (X - A.PIN)) / m + A.PIN
                for hz in (.45, .5, .55):
                    k = f"{lab}|{rn}|{sh}|{hz}"; WATER[k] = (33, m, hz, x, sum(l)); info[k] = t
                    for tn, (tk, h) in A.TR.items(): js += [{**Q.job(f"{k}|{tn}|{kn}|88", wet(k, t, tk), t, R.SLOW, **kw), "T": 14, "hz2": h} for kn, (kw, _) in A.KINDS.items()]
    print(len(js), "runs"); o = R.chrono(js); say("Swing left, limit 5%. Left in the drinking + front + rear waste tank, with the garden tanks at 25 L; ALL of it swings together at the worst of 0.45, 0.50, 0.55 Hz")
    for k in dict.fromkeys(q.rsplit("|", 1)[0] for q in info): v = [float(q) for hz in (.45, .5, .55) for q in A.show(o, f"{k}|{hz}")["88"]]; res[k] = max(v); say(f"{k.replace('|', ', ')} on the hitch: {max(v):.1%}")
    save("dry", out, res)


def brake():
    K.RIGS = K.NEW[:1]; n = NAME; PTS = [("dry", 72), ("dry", 88), ("wet", 56), ("wet", 48)]; M = K.Rigs(("rear", "front"), PTS); ov, zh = C.setup(C.C["trailers"][n]); js, info, out, res = [], {}, [K.HEAD], {}; say = lambda s: (print(s), out.append(s))
    cs = {w: ("rear", w) for w in WATER if w.startswith(("no loose", "garden 33", "garden 129 kg, as", "waste tank as first drawn, 120"))}; cs["all belongings at the front wall"] = ("front", None); cs["truck with 358 kg more at the back"] = ("rear", "truck")
    for c, (w, q) in cs.items():
        if q:
            t = house(q if q in WATER else "no loose water", cargo_rear=1); g = wet(q, t, A.SHORT, tk=dict(overhang=ov)) if q in WATER else Q.rig(t, AX, A.SHORT, tk=dict(overhang=ov, **heavy(A.SHORT))); M.b[n, c] = (g, t, zh, M.b[n, "rear"][3])
        else: M.b[n, c] = M.b[n, "front"]
        for (r, v), lat in zip(PTS, (.15, .18, .137, .137)):
            M.y[n, c, r, v] = M.y[n, w, r, v]
            for f in ("all brakes work", "one inner wheel failed", "all house brakes failed"):
                h, cap, tr = K.KINDS[f]; u = K.b["dry"] / .3 if r == "dry" else 1; k = f"{c}|{r}|{v} km/h|{lat} g|{f}"; info[k] = [f"{k}|{d}" for d in K.DRIVERS]
                js += [M.job(f"{k}|{d}", n, c, r, v, M.amp(n, c, r, v, lat), K.brake(tr * u, [x * u for x in h], cap), d) for d in K.DRIVERS]
    o = R.chrono(js); print(K.HEAD)
    for k, m in info.items(): r = res[k] = K.worst([K.look(o[q], M.b[n, "rear"][3]) for q in m]); say(f"{k:125} {K.text(r)}")
    save("brake", out, res)


def tip():
    """Tightening turn until a house wheel lifts, and a swerve of one sine at 0.5 Hz."""
    out, res, js, amps = [], {}, [], (.03, .04, .05, .06, .08); say = lambda s: (print(s), out.append(s)); C.setup(C.C["trailers"][NAME])
    for w in WATER:
        t = house(w); g = wet(w, t, A.SHORT); js += [{**Q.job(f"{w}|{x}", g, t, R.SLOW, steer=dict(amp=x, hz=.5)), "T": 8, "hz2": 2.0} for x in amps]; js.append({**Q.job(f"{w}|turn", g, t, R.SLOW, hold=dict(amp=.16, ramp=16.0)), "T": 17, "hz2": 2.0})
    o = R.chrono(js); say("Short-bed truck, dry road, 88 km/h, tyres that do not give sideways (0.06 to 0.08 g too mild, only for comparing tanks; see tipping.py): side pull at which the lightest house wheel lifts in a tightening turn; share of its load that it keeps in swerves of 0.03 to 0.08 rad")
    for w in WATER:
        h = np.array(o[f"{w}|turn"]["hist"]); k = np.nonzero(h[:, 7] <= .01)[0]; lift = float(abs(h[k[0], 5])) if len(k) else None; low = [float(np.array(o[f"{w}|{x}"]["hist"])[:, 7].min()) for x in amps]; res[w] = dict(lift=lift, lowest=low); say(f"{w}: " + (f"{lift:.2f} g" if lift else "none") + "; " + " / ".join(f"{q:.0%}" for q in low))
    save("tip", out, res)


def forgotten():
    """A tank forgotten, in the light house (4,950 kg and the water on top), 70 mm off centre and 50 mm higher, tyre give: a gust of 8 m/s from 20 degrees ahead at 55 mph, and one evasive move while it blows. The water is one mass on a spring at the height of the house's centre of mass (ASSUMED, harsh for low tanks)."""
    import side_wind as S, tipping as T
    out, res, js, amps = [], {}, [], (0, .015, .02, .03); say = lambda s: (print(s), out.append(s)); ov, zh = C.setup(C.C["trailers"][NAME]); A.use("short"); q = T.BASE; WIND = dict(start=2.0, rise=.5, hold=30, ahead=20, table=S.lorry, side=S.SIDE, roof=S.ROOF, height=S.PRESS)
    for w in ("no loose water", *[k for k in WATER if k.startswith(tuple(TANKS)) and ("half" in k or ", full" in k)]):
        ww = WATER[w][4]; z = WATER[w][5] if ww else .7; t = props(A.load(4950, cargo_rear=.5) + [(ww, WATER[w][3], z, .6)], AX); t["z"] += .05; g = wet(w, t, A.SHORT, tk=dict(overhang=ov)); res[w] = dict(kg=t["m"], share=t["frac"])
        for u in (0, 8):
            for a in amps:
                for way in (1, -1): j = {**Q.job(f"{w}|{u}|{a}|{way}", g, t, R.SLOW, steer=dict(amp=a * way, hz=.5, late=3.0)), "T": 14, "hz2": q["hz"], "zh": zh, "sidewind": dict(speed=u, sign=-1, **WIND)}; j["track2"] -= 2 * (q["give"] + .07); js.append(j)
    print(len(js), "runs"); o = R.chrono(js); say("What the lightest house wheel keeps, evasive move of 0 / 0.015 / 0.02 / 0.03 rad (up to about 0 / 0.17 / 0.24 / 0.34 g), worse way first; then the greatest lean in degrees")
    for w in res:
        for u in (0, 8):
            H = [[np.array(o[f"{w}|{u}|{a}|{k}"]["hist"]) for k in (1, -1)] for a in amps]; low = [max(0.0, min(float(h[:, 7].min()) for h in p)) for p in H]; lean = [max(float(np.degrees(abs(h[:, 6])).max()) for h in p) for p in H]; res[w][f"{u} m/s"] = dict(low=low, lean=lean)
            say(f"{w}, {res[w]['kg']:.0f} kg, gust {u} m/s: " + " / ".join(f"{x:.0%}" for x in low) + "; " + " / ".join(f"{x:.1f}" for x in lean))
    save("forgotten", out, res)


if __name__ == "__main__": dict(sway=sway, brake=brake, tip=tip, forgotten=forgotten, small=small, dry=dry).get("".join(sys.argv[1:]), sway)()
