# SPDX-License-Identifier: GPL-3.0-or-later
"""Frame version 1.1: what hangs on the frame. Steps at both doors, cross-member behind the neck, brackets for the floor's back-up bolts. mm, N. CALCULATED by hand; the rail's web and the neck SIMULATED with the frame's own models.
Steps: a test load of 2 kN on the lowest tread, lower end in the air, all of it on ONE of two holders; 1.5 on yield asked. Run with the toolset loaded and ccx on the path:  python sim/gooseneck/fittings.py [hand]     writes fittings.txt"""
import sys
import numpy as np

TEST, STEEL, ALU = 2000., 345., 240.; OUT = 957.                    # OUT: from the guard bar's middle to the middle of the lowest tread, interior/short/rear_steps.py on gate2/plan-5-ways-out
box = lambda b, h, t: ((b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 12) / (h / 2); flat = lambda b, h: b * h * h / 6


def tee(w, t, b, h): c = (w * t * t / 2 + b * h * (t + h / 2)) / (w * t + b * h); return (w * t ** 3 / 12 + w * t * (c - t / 2) ** 2 + b * h ** 3 / 12 + b * h * (t + h / 2 - c) ** 2) / (t + h - c)      # plate w x t with a rib b x h, at the rib's edge


#     # section moduli, h upright
R, kg = [], {}


def row(name, stress, fy=STEEL): R.append((name, stress, fy, fy / stress))


def rear():
    m = TEST * OUT; am = (72 - 6) * (100 - 6); row("rear: guard bar, twist, tube 100 x 72 x 6", 3 ** .5 * m / (2 * am * 6)); row("rear: guard bar, bending by 1.0 kNm", 1e6 / box(72, 100, 6))
    end = m + TEST * (7408 - 7230) + 1334 * (7408 - 7230 + 30); row("rear: one arm 12 x 100 at the rail's end, 70% of the load, one more person on the plate", .7 * end / flat(12, 100)); row("rear: the same, all on one arm", end / flat(12, 100)); row("rear: weld of the arm to the bar, 6 mm on both sides", .7 * end / (2 * flat(.7 * 6, 100)))
    pull = m / 66; row("holder: inner leg 50 x 8 beside the pin's hole of 26", pull / ((50 - 26) * 8)); row("holder: pin of 25 against the leg", pull / (25 * 8)); row("holder: pin of 25, shear", 3 ** .5 * pull / (np.pi * 156), 640.); row("holder: pin of 25, bent between the leg and the bar's flat face, 16 apart", pull * 16 / (np.pi * 25 ** 3 / 32), 640.)      # the bar's corners are round, about 12: the flat face ends 24 from its middle, the leg's middle stands at 41
    row("rear: four M16 in the last cross-member's angles, steps, against slip of 22 kN by friction", end / (4 * 132) / 22000 * STEEL); row("holder: post of two flats 50 x 8, 72 apart", m / (80 * 50 * 8)); R.append(("holder: pull at the pin, kN", pull / 1000, None, None))
    hook = m / 175; R.append(("steps: pull at one hook, hook 175 over the foot's pad, kN", hook / 1000, None, None)); row("steps: hook pin of 16 between two lugs 30 apart", hook * 30 / 8 / (np.pi * 16 ** 3 / 32)); chord = .75 * m / 110; R.append(("steps: push and pull in the two tubes of one side, 110 apart, kN", chord / 1000, None, None)); row("steps: glass-fibre tube 40 x 20 x 3, pull, against 150 allowed for good profiles, ASSUMED", chord / (40 * 20 - 34 * 14), 150.); row("steps: lock pin of 16 in an aluminium core of 14, against the core", chord / (16 * 14)); row("steps: arm 8 x 40 under the plate, 2 kN at the wall's edge", TEST * 119 / flat(8, 40))
    kg["two rear holders"] = 2 * (2 * .274 * .05 * .008 + .072 * .125 * .006 + .213 * .04 * .008) * 7850 + 1.2; kg["guard's two arm plates"] = 2 * (.265 * .272 * .012 + .142 * .1 * .012) * 7850 + 1


def front():
    y = 1371 + OUT; at = lambda q: TEST * (y - q)                     # the holder stands 158 off the wall, as at the rear
    row("front: arm 60 x 60 x 5 at the sleeve's mouth, y 960", at(960) / box(60, 60, 5)); row("front: post, two plates 90 x 6", TEST * OUT / flat(12, 90)); row("front: sleeve 75 x 75 x 6 at the base plate", at(743) / box(75, 75, 6))
    m = at(725); pull = m / 234; row("front: base plate 160 x 15, bent between sleeve and bolts, both in the web's middle", pull * (117 - 37.5) / flat(160, 15)); R.append(("front: pull on one of its M12, kN of 54", pull / 2000, None, None))
    row("front: rail's web beside the bolts, over 240 of length", .8 * pull * 29.5 / flat(240, 7.4), ALU)
    F = m / 293; a, b = 3890 - 3650, 3650 - 3305; row("front: rail's flanges bent sideways by the twist, between cross-members, floor not counted", F * a * b / (a + b) / flat(11.9, 102), ALU); R.append(("front: twist put into the rail by one holder, kNm", m / 1e6, None, None))
    kg["two front sleeves with base plates"] = 2 * ((75 ** 2 - 63 ** 2) * 217e-9 + .16 * .27 * .015) * 7850 + 1.6; kg["two front arms, ride in the truck"] = 2 * ((60 ** 2 - 50 ** 2) * 672e-9 + 2 * .09 * .243 * .006 + .06 * .04 * .006 + .213 * .04 * .008) * 7850 + .8


def neck_joint():
    ms = 6.5e6 * 1.1; t = 8.; mp = STEEL * t * t / 4; b = 102 / 226; web = mp * 102 * (1 / (2 * b) + 2 / (1 - b) ** .5 + b / (1 - b)); R.append(("neck: what the bare 8 mm web of the corner piece can take from the tube, yield lines, kNm, of 6.5; 10% on top for the storm's moment fore and aft, reviewer's estimate", web / 1e6, None, None))
    p = ms / 97; row("neck: ribs 65 x 12 behind the web, in line with the tube's top and bottom", p * (220 / 4 - 102 / 8) / tee(123, t, 12, 65))      # 123 of the web works with each rib, reviewer
    kg["tube behind the neck instead of the channel"] = 1.44 * ((102 ** 2 - 92.5 ** 2) - (102 * 4.7 + 2 * 35.3 * 7.5)) * 7850e-6; kg["its four ribs"] = 4 * .2 * .065 * .012 * 7850


BR = {"3,560 to 3,758, slotted": (198, 8, .91, .97, 51), "4,022 to 4,368, fixed": (346, 16, .50, .53, 58), "6,305 to 6,655, slotted": (350, 8, 1.30, .26, 41), "6,805 to 6,955, slotted": (150, 4, .59, .24, 41)}      # length, floor bolts, kN a bolt sideways and up in the storm with the glue gone, lever of the bolts from the web. Shell's model, 11 and 18 GPa


def brackets():
    for n, (L, k, s, u, e) in BR.items(): m = k * 1000 * (s * (700 - 664) + u * e); row(f"rail bracket {n}: angle's leg at the upper bolts", m / flat(L, 12.7), ALU); R.append((f"rail bracket {n}: pull on its upper web bolts together, kN", (k * s * (700 - 575) + k * u * e) / 89, None, None))
    R.append(("rail bracket, fixed: 16 bolts at 1.2 kN in 0.8 g braking on 8 M12, kN each", 16 * 1.2 / 8 + 16 * 1.2 * (700 - 620) / (4 * 270), None, None))
    area = lambda leg: (152 + leg - 12.7) * 12.7; kg["rail brackets, both sides"] = 2 * 2.7e-6 * (556 * area(102) + 500 * area(64)) + 2.5; kg["web plates 258 longer"] = 2 * 258 * 281 * 12.7 * 2.7e-6; kg["less the brackets counted before"] = -6.
    for n, L, k, u in (("250", 200, 6, .56), ("650", 100, 2, .88), ("1,400", 140, 4, .67)): row(f"neck bracket {n}: 10 mm plate, pull upwards, half on each side of the web", k / 2 * 1000 * u * 95 / flat(L, 10), 200.)      # 5083-H116, 200 taken
    row("neck bracket 1,400: sideways, one flange edge takes it all, plate over the edge", 4 * 1550 * 15 / flat(140, 10), 200.); kg["neck brackets, both sides"] = 2 * 2 * .28 * .01 * (.2 + .1 + .14) * 2700 + 2


def models():
    import neck_frame as N, savings as V, rail_local as RL
    V.setup(); lim = RL.LIM["holes in the flange"] / V.RIDE
    for how in (dict(joint="hinged"), {}, dict(shell=False)):
        f = RL.frame("one g", share=V.SHARES[1], **how); hx = min(float(p[0]) for k, p, *_ in RL.loads(f, 1) if k == "hanger")
        for s in (-1, 1):
            r = RL.solve(f, s, 20, floor=False, over=(V.WEB[1][0], (hx - 440, hx + 280), *V.WEB[1][2:]), ribs=[N.Q["rail"]["x"][0] - 10], **V.WEB[0]); c = r["cen"]
            for n, xs, zs in (("sleeve's bolts", ((3575, 3725), (4135, 4285)), (430, 664)), ("brackets' bolts", ((3560, 3758), (4022, 4368), (6305, 6655), (6805, 6955)), (575, 664))):
                if n[0] == "s" and s < 0: continue
                ok = np.isin(r["part"], ["WEB", "WEBP"]) & np.any([(c[:, 0] >= a) & (c[:, 0] <= b) for a, b in xs], 0) & np.any([abs(c[:, 2] - z) < 14 for z in zs], 0); i = np.argmax(np.where(ok, r["pr"], 0)); R.append((f"rail's web at the {n}, {'door' if s > 0 else 'sun'} side, {how or 'shell clamped'}: N/mm2 at 1 g at {c[i].round().tolist()}; with the holes taken off, of the wear limit with holes", float(r["pr"][i]), None, float(r["pr"][i]) / (1 - 2 * 13.5 / 281) / lim))
    o, l, _, _ = V.beams(); say = lambda q: ", ".join(q); return ["neck and corners with the tube, all load cases, lowest on yield: " + say(f"{n} {v[0]:.2f}" for n, v in sorted(o.items(), key=lambda q: q[1][0]) if v[0] < 5), "the same, use of the wear limit: " + say(f"{n} {v:.2f}" for n, v in sorted(l.items(), key=lambda q: -q[1]))]


def main():
    rear(); front(); neck_joint(); brackets(); more = [] if "hand" in sys.argv else models(); out = [f"CALCULATED by hand, sections ASSUMED, nothing built or tried. Steps: {TEST / 1000:g} kN on the lowest tread in the air, all on one holder."]
    for n, v, fy, q in R: out.append(f"  {n}: {v:.0f} N/mm2 of {fy:.0f}, {q:.2f} times{'' if q >= 1.5 else '  UNDER 1.5'}" if fy else f"  {n}: {v:.2f}" + (f", uses {q:.2f}" if q else ""))
    out += more + ["kg: " + ", ".join(f"{k} {v:.1f}" for k, v in kg.items()) + f". On the house {sum(v for k, v in kg.items() if 'truck' not in k):.0f}"]; print("\n".join(out))
    if "hand" not in sys.argv: open(__file__.replace(".py", ".txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")


if __name__ == "__main__": main()
