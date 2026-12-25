# SPDX-License-Identifier: GPL-3.0-or-later
"""The chosen gooseneck, the same one 1 m shorter, and the bumper-pull with the 8.0 m body: the same frame checks at 5,670 kg and the same way of counting chassis weight. SIMULATED from ASSUMED sections and weights.
Run with the toolset loaded:  python sim/gooseneck/compare_trailers.py     writes compare.txt. House weights without chassis come from the weight study."""
import csv, copy, json, sys
import numpy as np
from scipy.stats import norm
import neck_frame as N
from frame_loads import fatigue_1g
S = N.S; Q0 = copy.deepcopy(N.Q); L_ = 2.20462; CAP = S.C["cap"]; START = N.build
E = dict(next(v for k, v in S.C["options"].items() if k.startswith("E "))); C = dict(N.OPT); WALL = 137; LINK = .5      # how far the errors of the parts go together, ASSUMED
HOUSE = {"gooseneck, 1 m shorter": 3920}       # kg without chassis for the margin, weight study, 2026-12-24; the places come from the interior's lists. The 8.4 m gooseneck was dropped that day: about even odds of passing the cap
CROSS = {"lap end": 3305, "ahead of the axles": 3890, "straps, fourth pair": 4500, "battery tube": 6129, "battery tube, front": 5061, "rear": 7100}      # middles, mm behind the pin. They leave the front dirty tank, the rear one at 4,317 to 4,917 and both battery bays free
BAYS, PACK = (5.507,), 497                                        # middle of the battery, m behind the pin, and its weight complete, kg, DEC-055
BOX = {"gooseneck, 1 m shorter": (6.745, (6370, 7120), 5.63), "bumper-pull, tongue 0.5 m longer": (8.995, (8450, 9360), 7.74), "bumper-pull, tongue as drawn": (8.495, (7950, 8860), 7.24)}      # battery box behind the wheels: its middle, the two cross-members that hold it, and the axles, behind pin or ball
CHECKS = ["shock 3 g", "braking 0.8 g, all wheels", "house brakes dead, truck stops both at 0.5 g", "side 0.5 g", "side 0.5 g and braking 0.4 g", "one wheel 100 mm up"]
TONGUE = dict(x=[330, 3580], y=[95, 750])                             # two 12 in channels from the coupler to the rail webs, as the drawn frame


def tongue(case, step=100, share=.13, shell=True, joint="clamped", **_):
    c = N.Q["cases"][case]; f = N.Frame(step); L = f.links.append; near = lambda ids, x: N.near(f, ids, x); rl = N.Q["rail"]; ax = 1000 * S.axle_for(N.DES["full"], share); gap = 1000 * S.GAP; wx = [ax - gap / 2, ax + gap / 2]; fr = lambda q, a, b: (q - a) / (b - a); t = N.Q["tongue"]; cr = N.Q["cross"]; W, R = {}, {}; yl = lambda x: np.interp(x, t["x"], t["y"])
    for s in (-1, 1):
        W[s] = f.member("tongue leg", (t["x"][0], s * t["y"][0], rl["z"]), (t["x"][1], s * t["y"][1], rl["z"]), N.sec("C12"), [fr(cr["front"], *t["x"])]); R[s] = f.member("rail", (rl["x"][0], s * rl["y"], rl["z"]), (rl["x"][1], s * rl["y"], rl["z"]), N.sec("C12"), [fr(q, *rl["x"]) for q in [*cr.values(), t["x"][1], *[x - N.Q["axle"]["arm"] for x in wx]]]); L((near(R[s], t["x"][1]), W[s][-1]))
    for n, x in cr.items():
        z = 700 - 63.5; i = f.member("cross-members", (x, -rl["y"], z), (x, rl["y"], z), N.sec("C5"), [(s * yl(x) + rl["y"]) / 2 / rl["y"] for s in (-1, 1)] if n == "front" else ()); L((near(R[-1], x), i[0])); L((near(R[1], x), i[-1]))
        if n == "front": [L((near(W[s], x), min(i, key=lambda k: abs(f.n[k][1] - s * yl(x))))) for s in (-1, 1)]
    if shell: N.box(f, (("shell", R, rl["y"], np.linspace(rl["x"][0] + 50, rl["x"][1] - 30, 14), 1),), joint)
    pin = f.node(0, 0, N.Q["ball_z"], new=True); [L((pin, W[s][0])) for s in (-1, 1)]; return N.finish(f, c, pin, W, R, rl["x"][0], wx, ax)


def loads(name, o, ax):
    """Loads of a trailer filled evenly to the limit: [(kg, m behind pin or ball, z, length)]. The house comes from the interior's two parts lists (branch gate2/interior-short, f6f9926, rows of the chassis left out), the chassis from this folder's parts."""
    r = [(q["item"], float(q["kg"]), float(q["room_x_mm"]) / 1000, float(q["above_road_mm"]) / 1000, max(50, float(q["length_mm"])) / 1000) for q in csv.DictReader((S.HERE / ("house_ball.csv" if name.startswith("bumper") else "house_short.csv")).open(encoding="utf-8"))]; n = o["neck"] + WALL / 1000
    box = lambda i: ("attery" in i and "diesel" not in i and "low power" not in i)
    it = [(m, BOX[name][0] if box(i) else n + x, z, l) for i, m, x, z, l in r if not (box(i) and "shorter" in name)] + ([(PACK / len(BAYS), x, .5, .56) for x in BAYS] if "shorter" in name else []); T = places(parts(), ax); out = it + [(m, x, z, 1.) for m, x, z in T.values() if x != "axle"]; run = sum(m for m, x, z in T.values() if x == "axle"); return out + [(S.C["cap"] - run - sum(i[0] for i in out), o["neck"] + o["body"] / 2, 1.2, .9 * o["body"]), (run, "axle", .4, .9)]


def setup(name):
    """Set the model to one trailer. Gives the shares to test and the parts whose weight differs from the planned gooseneck: [low, likely, high]."""
    N.Q.clear(); N.Q.update(copy.deepcopy(Q0)); N.build = START; o = dict(E if name.startswith("bumper") else C); 
    more = .5 if "longer" in name else 0
    if name.startswith("bumper"): o["neck"] += more; o.update(share=.13, most=.16)
    else: o["body"] -= 1.0; o.update(share=.197, most=.225)
    N.OPT = o; N.DES = S.design(name, o); RAIL = "aluminium channel 12 in, 8.3 lb/ft"; N.DES["rail"] = (RAIL, S.section(S.C["rails"][RAIL])["kg_m"], *N.DES["rail"][2:]); ax = 1000 * S.axle_for(N.DES["full"], o["share"]); a, b = 1000 * o["neck"], 1000 * (o["neck"] + o["body"]); r = N.Q["rail"]["x"]; r[:] = [a, b - 20]; cr = N.Q["cross"]; cr["ahead of the axles"], cr["behind the axles"] = ax - 1000, ax + 710; cr["behind the waste tank"] = (ax + 710 + b) / 2; cr["rear"] = b - 50; m = N.Q["mass"]
    if "shorter" in name: m.update({"sixteen strap points for storms, 21 kN each": [16, 23, 35], "brackets inside the rails every 600 mm": [4, 6, 10], "web plates at the cross-member ahead of the axles, 300 x 280 x 12.7, longer ones behind the overlap, end plates of 6 mm in the rails' front ends": [6, 8.5, 12], "allowance: plate over the front legs for the storm case": [2, 4, 8]})
    m.update({"rear guard for 350 kN with crush tubes, beyond the 35 kg in the house list": [0, 5, 20], **({} if "shorter" in name else {"steel shield behind the tyres, 3 mm": [8, 14, 20]})})
    if name.startswith("bumper"):
        m.update({"sixteen strap points for storms, 21 kN each": [22, 32, 50], "extra for four legs of 53 kN, beyond the drawn jacks": [84, 113, 150], "web plates behind the tongue legs and ahead of the axles, end plates of 6 mm in the rails' front ends": [22, 31, 41] if more else [9, 13, 19], "brackets inside the rails every 600 mm": [7, 12, 18]}); m.pop(next(k for k in m if k.startswith("hitch beam")))
        T_ = {**TONGUE, "x": [330, 3080 + 1000 * more]}; N.build = tongue; N.Q["tongue"] = T_; N.Q["ball_z"] = 500; cr.pop("lap end"); cr["front"] = a + 45; cr["legs end"] = T_["x"][1]; cr["rear"] = b - 150; cr["between"] = 3985 + 1000 * more; kg = N.sec("C12")["kg"]; tl = 2 * np.hypot((T_["x"][1] - T_["x"][0]) / 1000, .655) * kg
        for k in ("neck beams and risers", "lower corner pieces with the overlaps", "upper corner pieces", "pin beam", "light cross-members, foot brace, diagonals", "cover plates, gussets, stiffeners, bolts", "coating of the steel", "edge beams and outriggers of the raised part", "gooseneck coupler", "two landing legs, 44 kN each"): m.pop(k)
        m.update({"tongue legs": [.96 * tl, tl, 1.22 * tl], "plates and bolts, tongue to rails and nose": [16, 28, 46], "ball coupler and brackets for the spring bars": [12, 20, 32], "tongue jack": [12, 18, 28], "small metal not listed, 5% of the frame": [6, 13, 22], "rear jacks, lights, tie-down lugs, shelf": [31, 41, 65]}); k = next(q for q in m if q.startswith("aluminium cross")); m[k] = [v * 7.6 / 6 for v in m[k]]; k = "joints of the aluminium frame"; m[k] = [v * 7 / 6 for v in m[k]]
    drawn = next((k for k in m if k.startswith("extra for two rear")), None)
    if name.startswith("bumper"): m.pop(drawn)
    ax = 1000 * BOX[name][2]; full = loads(name, o, ax / 1000); N.DES = {**N.DES, "full": full, "items": full[:-2] + full[-1:]}; p = S.props(full, ax / 1000); o["share"] = p["tongue"] / p["m"]
    cr["ahead of the axles"] = ax - 1000; cr["behind the axles"], cr["behind the waste tank"] = BOX[name][1]
    if "shorter" in name: cr.clear(); cr.update(CROSS); N.Q.pop("axle_brace", None)
    return [o["share"], o["most"]], o


WEBS = dict(web=8.0, thicker=[(2250, 3758, 12.7), (4400, 6500, 12.7)])                  # mm: plates beside the rail webs, and the thick one behind the overlap. With 8 mm there too the flange falls to 1.43 at 3 g. 3,758 instead of 3,500 since version 1.1: the holes for steps and floor brackets would wear out in the bare web, 1.14 of the limit. The second one is behind the axle hangers: with 8 mm 1.34, with 10 mm 1.61 at 0.5 g sideways


def rail_plates():
    """Web plates of 12.7 mm beyond those at the cross-members, [(from, to)] mm, and where the 6 mm end plate stands. Without them the rail falls under 1.5: the gooseneck's front end 1.26 at 3 g, the longer tongue's rail 1.24 at 3 g and 1.08 in side load."""
    cr = N.Q["cross"]; end = N.Q["rail"]["x"][0] - 10; ca = cr["ahead of the axles"]
    if "tongue" in N.Q: t = N.Q["tongue"]["x"][1]; return lambda hx: ((t - 150, t + (1550 if t > 3300 else 320)), (ca - 150, hx + 280)), end
    return lambda hx: ((2250, 3758), (hx - 440, hx + 280)), end


def parts():
    w = N.weight()[0] if "tongue" not in N.Q else None; own = {"neck beams and risers": w["neck beams and risers"], "lower corner pieces with the overlaps": w["laps on the rails"], "upper corner pieces": w["upper corner pieces"], "pin beam": w["pin beam"], "light cross-members, foot brace, diagonals": w["light cross-members"] + w["diagonals"]} if w else {}; T = {}
    for k, v in N.Q["mass"].items(): T[k] = list(v); T[k][1] = own.get(k, v[1])
    r = 2 * N.OPT["body"] * N.DES["rail"][1]; T["lower rails"] = [.985 * r, r, 1.04 * r]; return T


def tri(u, a, c, b):
    F = (c - a) / (b - a); return np.where(u < F, a + np.sqrt(u * (b - a) * (c - a)), b - np.sqrt((1 - u) * (b - a) * (b - c)))


def spread(T, link=LINK, n=100000):
    r = np.random.default_rng(2); z = r.standard_normal((n, 1)) * link ** .5 + r.standard_normal((n, len(T))) * (1 - link) ** .5; u = norm.cdf(z); return np.percentile(sum(tri(u[:, i], *v) for i, v in enumerate(T.values())), [5, 50, 95]), sum(v[1] for v in T.values())


def ends(f):
    """End forces of the cross-members at the rails: along, fore-aft, up in kN; twist, upright, flat bending in kNm. The front one of the bumper-pull is a pair, as drawn."""
    m = []
    for n, ix, k, T, q, a, b in f.el:
        if n == "cross-members":
            v = k @ T @ f.u[ix]
            for o, p in ((0, a), (6, b)):
                if abs(abs(p[1]) - N.Q["rail"]["y"]) < 1: m.append(np.abs(np.r_[v[o:o + 3] / 1e3, v[o + 3:o + 6] / 1e6]) / (2 if "tongue" in N.Q and abs(p[0] - N.Q["cross"]["front"]) < 1 else 1))
    return m


def joint(m):
    """Hand sum of one bolted cross-member end, an angle on each side of the tube: safety on yield of the bolts and of the angle's leg. Prying is counted by the leg bending double."""
    j = N.Q["joint"]; w = N.Q["sections"]["C5"]["b"]; al = N.MT["aluminium"]["fy"]; area = 84.3; V = .6 * 640 * area; bear = 1.6 * al * j["bolt"] * min(N.Q["sections"]["C5"]["t"], N.Q["sections"]["C12"]["tw"]); arm = w + 2 * j["out"]; r = np.hypot(arm / 2, j["rows"][1]); ten = m[5] * 1e6 / arm / 2 + m[4] * 1e6 / (j["rows"][1] - j["rows"][0]) / 2 + m[0] * 1e3 / 4; sh = np.hypot(m[1], m[2]) * 1e3 / 4 + m[3] * 1e6 / (4 * r)
    t = j["angle"][2]; leg = 6 * ten * (j["out"] - t / 2) / 2 / (90 * t * t); cols = [j["first"], j["first"] + j["tube_cols"][0]]; mid = sum(cols) / 2; rr = np.hypot(j["tube_rows"][1], j["tube_cols"][0] / 2); along = (m[5] * 1e6 + m[1] * 1e3 * mid) / w / 4 + m[0] * 1e3 / 8; upr = m[3] * 1e6 / w / 4 + m[2] * 1e3 / 8; turn = (m[3] * 1e6 / w * mid + m[4] * 1e6 / 2) / (4 * rr); tube = np.hypot(along, upr) + turn
    return dict(rail_bolt=1 / np.hypot(ten / (.9 * 640 * area), sh / min(V, bear)), leg=al / leg, tube_bolt=min(V, bear) / tube, slip_kN=(round(float(sh) / 1e3, 1), round(float(tube) / 1e3, 1)))


def axle_tube(P, side, wall, arm, out):
    """Hand sum at 3 g: 60% on one axle, wheel load P in N for even axles; bending over "out" mm and the twist of the trailing arm."""
    u = side - 2 * wall; W = (side ** 4 - u ** 4) / 6 / side; Wt = 2 * (side - wall) ** 2 * wall; P *= 1.2; return 345 / np.hypot(P * out / W, 3 ** .5 * P * arm / Wt)


def places(T, ax):
    """Where every part of a chassis sits: {part: (likely kg, m behind pin or ball, z)}, "axle" for what rides on the wheels. From the drawn places in neck.yaml."""
    q = N.Q; a, b = (v / 1000 for v in q["rail"]["x"]); mid = (a + b) / 2; r = q["riser"]["x"] / 1000; n0, n1 = (v / 1000 for v in q["neck"]["x"]); ln, lr = n1 - n0 - .725, .25; nk = (ln * (n0 + n1 - .725) / 2 + lr * r) / (ln + lr); cr = [v / 1000 for v in q["cross"].values()]; f = .55; out = {}; bump = "tongue" in q; fw = 2.6 if bump else nk
    at = {"neck beams": (nk, 1.80), "lower corner": (2.36, .62), "upper corner": (1.66, 1.70), "pin beam": (0, 1.73), "light cross": (1.63, 1.4), "cover plates": (1.7, 1.2), "lower rails": (mid, f), "aluminium cross": ((sum(cr) / len(cr) + mid) / 2, .62), "joints": (mid, f), "coating": (nk, 1.3), "edge beams": (1.1, 1.85), "tank cradles": (mid, .5), "web plates": ((2.8 + ax) / 2, f), "axle hangers": (ax, .5), "gooseneck coupler": (0, 1.4), "chains": (0, 1.2), "two landing": (q["legs"]["x"] / 1000 if "legs" in q else r, .6), "rear jacks": ((a + b) / 2 if bump else b - .3, .5), "two 7000": ("axle", 0), "crossed flats": (ax, .56), "small metal": ((fw + mid) / 2, .8), "four 16": ("axle", 0), "small parts": ("axle", 0), "doubled angles": (ax, .56), "angles for the battery": (6.0, .55), "fire shield": (ax, .55), "clamps": (ax, .5), "hitch beam": (.5, 1.5), "sixteen": (mid, f), "extra for two": (b - .3, .5), "rear guard": (b, .5), "steel shield": (ax + .75, .45), "extra for four": ((q["tongue"]["x"][1] / 1000 + b) / 2 if bump else b, .5), "brackets": (mid, f), "allowance: plate": (r, .6), "tongue legs": (sum(q["tongue"]["x"]) / 2000 if bump else 0, f), "plates and bolts": (.7 * q["tongue"]["x"][1] / 1000 if bump else 0, f), "ball coupler": (.3, f), "tongue jack": (.6, .7)}
    for k, v in T.items(): out[k] = (v[1], *next(x for s, x in at.items() if k.startswith(s)))
    return out


def life():
    """Stress at 1 g, N/mm2, that lasts 80,000 km at 0.20 g rms. Weld classes ASSUMED: 50 at gussets, plate ends and welded brackets, 100 for the overlap, one piece of plate whose welds run along the stress (its curve and one-sided flanges: foot.py decides), 90 for bolted hanger plates. Hangers and axle tubes also carry 60% on one axle."""
    w, h = fatigue_1g("steel, welded cross-member on the flange", .20), fatigue_1g("aluminium, bolt holes in the flange", .20); return {"hanger": 1.125 * w / 1.2, "axle tube": .625 * w / 1.2, "neck cross-members": .625 * w, "diagonals": .625 * w, "axle brace": .625 * w, "neck": .625 * w, "neck corner": .625 * w, "riser corner": .625 * w, "riser": .625 * w, "pin beam": .79 * w, "lap corner": 1.25 * w, "lap": 1.25 * w, "tongue leg": h, "cross-members": h, "rail": h}


def main():
    out = []; say = lambda s: (print(s, flush=True), out.append(s))
    for name, house in HOUSE.items():
        if len(sys.argv) > 1 and sys.argv[1] not in name: continue
        shares, o = setup(name); T = parts(); (lo, md, hi), li = spread(T); say(f"\n{name}: body {o['body']:.2f} m, overall {o['neck'] + o['nose'] + o['body'] + (.1 if o['kind'] == 'ball' else 0):.2f} m, rails {N.DES['rail'][0]}")
        say(f"  chassis kg: low {lo:.0f}, likely {md:.0f} (middle of the draws), high {hi:.0f}, sum of the single likely values {li:.0f}; house {house + md:.0f} ({house + lo:.0f} to {house + hi:.0f}), margin {1 - (house + md) / CAP:.1%} ({1 - (house + hi) / CAP:.1%} to {1 - (house + lo) / CAP:.1%}), room under 10% {.9 * CAP - house - md:+.0f}, under 7% {.93 * CAP - house - md:+.0f}")
        it = N.DES["items"]; b = sum(q[0] for q in it); [say(f"  own list, {lab} {sum(q[0] for q in g):.0f} kg, {s:.0%} on the hitch: axles {S.axle_for(g, s):.2f} m, centre of mass {p['x']:.2f} m behind the hitch, {p['z']:.2f} m up, hitch {p['tongue']:.0f} kg") for lab, g in (("likely", it), ("limit", N.DES["full"])) for s in [shares[0] - .02, *shares] for p in [S.props(g, S.axle_for(g, s))]]
        JE = []
        for how, k in (("frame alone", dict(shell=False)), ("shell clamped", {}), ("shell hinged", dict(joint="hinged"))):
            for c in CHECKS:
                worst = {}; tw = {}; je = []
                for s in shares:
                    f, st, P, sup, bal = N.run(c, share=s, step=150, **k); assert abs(bal) < 1e-3; je += ends(f); top = max(sup)
                    for n, v in st.items(): worst[n] = min(worst.get(n, 99), v[1] / v[0])
                    for n, v in f.twist.items(): tw[n] = max(tw.get(n, 0), float(v))
                g = sorted(worst.items(), key=lambda q: q[1])[:3]; say(f"  {how}, {c}: " + ", ".join(f"{n} {v:.2f}{'' if v >= 1.5 else ' UNDER 1.5'}" for n, v in g) + (f"; twist kNm {', '.join(f'{n} {v:.1f}' for n, v in tw.items())}" if tw else "")); JE += je
                if how == "frame alone" and c == CHECKS[0]: a = N.Q["axle"]; say("  axle tube by hand at 3 g, 60% on one axle, with the arm's twist: " + ", ".join(f"{s} mm square {axle_tube(1000 * top, s, a['wall'], a['arm'], N.Q['wheel']['y'] - a['y']):.2f}" for s in (89, a["side"])))
        w = min(JE, key=lambda m: min(v for v in joint(m).values() if not isinstance(v, tuple))); q = joint(w); say("  worst cross-member end " + ", ".join(f"{n} {v:.1f}" for n, v in zip(("along kN", "fore-aft", "up", "twist kNm", "upright", "flat"), w)) + f": safety of rail bolts {q['rail_bolt']:.2f}, angle leg {q['leg']:.2f}, tube bolts {q['tube_bolt']:.2f}; shear on a bolt at the rail and the tube {q['slip_kN']} kN, grip {N.Q['joint']['grip_kN']}")
        N.Q["cases"]["one g"] = {"up": 1}; say("  life, 1 g against what lasts 80,000 km at 0.20 g rms, worst of frame alone, clamped and hinged, over 1 misses: " + "; ".join(f"{s:.1%} on the hitch: " + ", ".join(f"{n} {max(N.run('one g', share=s, step=150, **k)[1][n][0] for k in (dict(shell=False), {}, dict(joint='hinged'))) / l:.2f}" for n, l in life().items() if n in worst) for s in shares))
        for k, v in T.items(): say(f"    {k}: {v[0]:.0f}, {v[1]:.0f}, {v[2]:.0f}")
    if len(sys.argv) == 1: (S.HERE / "compare.txt").write_text("\n".join(out).strip() + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__": main()
