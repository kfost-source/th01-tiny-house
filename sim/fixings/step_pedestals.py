# SPDX-License-Identifier: GPL-3.0-or-later
"""Floor under the pedestals of the two steps that turn over into the house (interior's form E, gate2/plan-5-places 7e4846ff): pivot 125 over the floor, two people of 2 kN, worse side, here with 1.5 on top; the other side gets a third. A plate behind the floor's inner skin, the pedestal bolted to it in two rows. Model of garden_floor.py, SIMULATED; share of what is allowed (half of the foam's strength), before the 1.12.
Front: across = x, out = y, frame rail glued at y 1,798 to 1,848. Rear: across = y, out = x, the frame's last cross-member glued at x 4,612 to 4,662.
tied: the pedestal's inner end is bolted down to the frame's bracket and its outer end stands on a strut to the frame, so the floor sees the push alone (hand sum, tie()).
Run: python sim/fixings/step_pedestals.py [mesh] [words]          about a minute each"""
import sys
import garden_floor as G
import numpy as np
HIGH = .125
FRONT = dict(at=(1243, 1851), out=2076, push=6.3, down=3.1, box=(850, 2136, 1500, 2146), door=(1040, 1946, 2126, 2146), rail=(1798, 1848))
REAR = dict(at=(893, 1386), out=4616, push=7.0, down=3.3, box=(300, 1950, 3900, 4676), door=(700, 1460, 4656, 4676), rail=(4612, 4662))


def rows(q, a, b):
    """kN up on the inner and outer row of bolts at a and b: the pivot's load down and the push at its height."""
    d, m = 1.5 * q["down"], 1.5 * q["push"] * HIGH * 1000; fb = (-d * (q["out"] - a) - m) / (b - a); return -d - fb, fb


def tie(q, a, b): return rows(q, a, b)          # kN in a bolt at a and a strut at b


def floor(q, w, inner, outer, tp, h, a, b, tied=False, firm=None):
    up = rows(q, a, b); o = []
    for i, x in enumerate(q["at"]):
        k = 1 if i == 0 else 1 / 3
        for dx in (-w / 2 + 25, w / 2 - 25):
            o += [((x + dx, a + (b - a) * j / 3), k * 1.5 * q["push"] / 8, 2) for j in range(4)] + ([] if tied else [((x + dx, a), k * up[0] / 2), ((x + dx, b), k * up[1] / 2)])
    return G.run(o, box=q["box"], plates=[(x - w / 2, x + w / 2, inner, outer) for x in q["at"]], h=h, tp=tp, hole=[q["door"]], rail=q["rail"], cover=None, clamp=True, glued=True, firm=firm, core="pvc80")[0]



def rear_beam(h, w=100, far=4180, tp=6.):
    """Rear: strut on the cross-member at x 4,640; the beam's inner end lifts a plate of w x 160 under the inner skin at far, the push goes in along the beam's last 300."""
    up = tie(REAR, far, 4640)[0]; at = (920, 1386); o = []; P = [(y - w / 2, y + w / 2, far - 80, far + 80) for y in at] + [(y - 25, y + 25, 4330, 4650) for y in at]
    for y, k in zip(at, (1, 1 / 3)): o += [((y + d, x), k * up / 4) for d in (-w / 4, w / 4) for x in (far - 40, far + 40)] + [((y, x), k * 1.5 * REAR["push"] / 4, 2) for x in (4360, 4440, 4520, 4600)]
    return G.run(o, box=REAR["box"], plates=P, h=h, tp=tp, hole=[REAR["door"]], rail=REAR["rail"], cover=None, clamp=True, glued=True)[0]


# Final places, interior's quick-steps.md of 70aa11f8: front x 1,243 and 1,853, rear y 898 and 1,381; two people and 890 N at the handrail together. Slots for the plates over the sill, 30 x 155, here cut through the whole floor
RAIL, SIDE = 1.6, .9          # kN more along the floor on one pivot, and across it on both
G.F.FOAM.setdefault("post", (18000., .3, 100., 100.))          # the strut's glass-fibre tube glued to both skins and the foam, as a full piece
LAST = dict(front=dict(FRONT, at=(1243, 1853), push=6.3 + RAIL, box=(850, 2246, 1500, 2283), door=(1040, 1946, 2263, 2283), slots=[(1259, 1289, 2128, 2264), (1807, 1837, 2128, 2264)]),
            rear=dict(REAR, at=(898, 1381), push=7. + RAIL, down=3.4, box=(300, 1950, 3900, 4823), door=(700, 1460, 4803, 4823), slots=[(914, 944, 4668, 4804), (1335, 1365, 4668, 4804)]))
STRUT = dict(front=(1733, 2090), rear=(4180, 4632)); TUBE = lambda t: (50 ** 4 - (50 - 2 * t) ** 4) / 300


def last(way, h, slots=True, share=1., person=2., kept=None, foot=None, block=None, kind="pvc80", inner=(140, 160)):
    """The hidden beam as a bar 50 wide glued under the skin: it brings the push along and across into the floor, at the rear its inner end lifts a plate of 140 x 160 (y 868 to 1,008 beside the machine's plate), and 'share' less than 1 leaves the rest of the strut's load on the floor. kept: kN that the floor keeps under the beam by place, from step_frame.py. person: kN on the middle of the sill, times 1.5."""
    q = LAST[way]; a, b = STRUT[way]; up = tie(q, a, b) if not kept else (0, 0); P, o = [], []; turn = (lambda s, t: (s, t))
    for i, c in enumerate(q["at"]):
        k = 1 if i == 0 else 1 / 3; line = np.linspace(b - 280, b - 10, 4)
        P.append((c - 25, c + 25, 1700, 2110) if way == "front" else (c - 25, c + 25, 4270, 4657)); o += [((c, t), k * 1.5 * q["push"] / 4, 2) for t in line] + [((c, t), 1.5 * SIDE / 4, 1) for t in line] + [((c + d, b), k * (1 - share) * up[1] / 2) for d in (-12, 12)]
        if way == "rear": y0 = 868 if i == 0 else c - 70; P.append((y0, y0 + inner[0], a - inner[1] / 2, a + inner[1] / 2)); o += [((c + d, t), k * up[0] / 4) for d in (-20, 20) for t in (a - 40, a + 40)]
    P += [(c - foot[0] / 2, c + foot[0] / 2, foot[1], 2110) for c in q["at"]] if foot else []
    mid = sum(q["at"]) / 2; o += [((mid + d, q["box"][3] - e), -1.5 * person / 12) for d in (-125, -75, -25, 25, 75, 125) for e in (60, 100)]          # through the door's sill plate, 300 x 80
    if kept: o += [((c + d, t), -k * v / 2) for c, k in zip(q["at"], (1, 1 / 3)) for t, v in kept.items() for d in (-12, 12)]
    return G.run(o, box=q["box"], plates=P, h=h, tp=5., hole=[q["door"]] + (q["slots"] if slots else []), rail=q["rail"], cover=None, clamp=True, glued=True, firm=block, core=kind)[0]


KEPT = dict(front={1983: 1.05, 2033: 1.51, 2076: 1.22, 2087: .74}, rear={4530: .24, 4580: .56, 4616: .49, 4632: .23})          # step_frame.py, wall 4; rear with the softest frame
JOBS = {"last front, floor keeps its part": lambda h: last("front", h, kept=KEPT["front"]), "last front, floor keeps its part, no slots": lambda h: last("front", h, False, kept=KEPT["front"]), "last front, foot 140 x 180": lambda h: last("front", h, kept=KEPT["front"], foot=(140, 1930)), "last front, foot 180 x 260": lambda h: last("front", h, kept=KEPT["front"], foot=(180, 1850)), "last front, firm foam 200 x 260": lambda h: last("front", h, kept=KEPT["front"], block=(1143, 1343, 1870, 2128)), "last front, foot 140 x 180 on firm foam": lambda h: last("front", h, kept=KEPT["front"], foot=(140, 1930), block=(1143, 1343, 1870, 2128)),
        "last front, strut glued through, foot 140 x 180": lambda h: last("front", h, kept=KEPT["front"], foot=(140, 1930), block=(1218, 1268, 2064, 2114), kind="post"), "last front, strut glued through": lambda h: last("front", h, kept=KEPT["front"], block=(1218, 1268, 2064, 2114), kind="post"),
        "last front, firm foam to the rail": lambda h: last("front", h, kept=KEPT["front"], block=(1093, 1393, 1798, 2128)), "last front, firm foam to the rail, foot 140 x 180": lambda h: last("front", h, kept=KEPT["front"], foot=(140, 1930), block=(1093, 1393, 1798, 2128)),
        "last rear, floor keeps its part": lambda h: last("rear", h, kept=KEPT["rear"]), "last front": lambda h: last("front", h), "last front without slots": lambda h: last("front", h, False), "last front, nine tenths on the strut": lambda h: last("front", h, share=.9), "last rear": lambda h: last("rear", h), "last rear, inner plate 140 x 260": lambda h: last("rear", h, inner=(140, 260)), "last rear, inner plate 180 x 260": lambda h: last("rear", h, inner=(180, 260)), "last rear, inner plate 140 x 160 on firm foam": lambda h: last("rear", h, block=(868, 1008, 4060, 4300)), "last rear, inner plate 180 x 240 on firm foam": lambda h: last("rear", h, inner=(180, 240), block=(868, 1108, 4020, 4340)), "last rear without slots": lambda h: last("rear", h, False), "last rear, nine tenths on the strut": lambda h: last("rear", h, share=.9),
        "beam at the rear, inner plate 100 x 160": rear_beam, "beam at the rear, inner plate 140 x 160": lambda h: rear_beam(h, 140), "push alone on a bar 50 x 410, front": lambda h: floor(FRONT, 60, 1700, 2110, 5., h, 1940, 2090, True), "front 160 x 240 x 6": lambda h: floor(FRONT, 160, 1866, 2106, 6., h, 1940, 2090), "front 160 x 400 x 8": lambda h: floor(FRONT, 160, 1706, 2106, 8., h, 1940, 2090), "front 160 x 240 x 5, tied": lambda h: floor(FRONT, 160, 1866, 2106, 5., h, 1940, 2090, True), "front 120 x 200 x 5, tied": lambda h: floor(FRONT, 120, 1906, 2106, 5., h, 1940, 2090, True),
        "rear 160 x 300 x 6": lambda h: floor(REAR, 160, 4350, 4650, 6., h, 4480, 4630), "rear 160 x 500 x 8": lambda h: floor(REAR, 160, 4150, 4650, 8., h, 4480, 4630), "rear 160 x 240 x 5, tied": lambda h: floor(REAR, 160, 4410, 4650, 5., h, 4480, 4630, True)}
if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 30)); words = [a for a in sys.argv[1:] if not a.isdigit()]
    if not words: print("front, tie at y 1,733 and strut at y 2,090:", *[round(v, 1) for v in tie(FRONT, 1733, 2090)], "kN; pedestal's own rows, front and rear:", *[round(v, 1) for q, a in ((FRONT, 1940), (REAR, 4480)) for v in rows(q, a, a + 150)])
    if "last" in words:
        for w in LAST:
            a, b = STRUT[w]; up = tie(LAST[w], a, b); print(f"{w}, last places with the handrail: inner end {up[0]:.1f} up, strut {-up[1]:.1f} kN; tube 50 x 50 bends with", ", ".join(f"{up[0] * 1000 * (LAST[w]['out'] - a) / TUBE(t):.0f} MPa at wall {t}" for t in (3, 4)))
    for n, f in JOBS.items():
        if not words or any(w in n for w in words): print(f"{n}, mesh {h:.0f}: " + "; ".join(f"{k.lower()} {v[0]:.2f} at {v[1][0]:.0f}, {v[1][1]:.0f}, {v[1][2]:.0f}" for k, v in f(h).items()), flush=True)
