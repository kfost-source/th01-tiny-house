# SPDX-License-Identifier: GPL-3.0-or-later
"""Floor under the pedestals of the two steps that turn over into the house (interior's form E, gate2/plan-5-places 7e4846ff): pivot 125 over the floor, two people of 2 kN, worse side, here with 1.5 on top; the other side gets a third. A plate behind the floor's inner skin, the pedestal bolted to it in two rows. Model of garden_floor.py, SIMULATED; share of what is allowed (half of the foam's strength), before the 1.12.
Front: across = x, out = y, frame rail glued at y 1,798 to 1,848. Rear: across = y, out = x, the frame's last cross-member glued at x 4,612 to 4,662.
tied: the pedestal's inner end is bolted down to the frame's bracket and its outer end stands on a strut to the frame, so the floor sees the push alone (hand sum, tie()).
Run: python sim/fixings/step_pedestals.py [mesh] [words]          about a minute each"""
import sys
import garden_floor as G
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


JOBS = {"beam at the rear, inner plate 100 x 160": rear_beam, "beam at the rear, inner plate 140 x 160": lambda h: rear_beam(h, 140), "push alone on a bar 50 x 410, front": lambda h: floor(FRONT, 60, 1700, 2110, 5., h, 1940, 2090, True), "front 160 x 240 x 6": lambda h: floor(FRONT, 160, 1866, 2106, 6., h, 1940, 2090), "front 160 x 400 x 8": lambda h: floor(FRONT, 160, 1706, 2106, 8., h, 1940, 2090), "front 160 x 240 x 5, tied": lambda h: floor(FRONT, 160, 1866, 2106, 5., h, 1940, 2090, True), "front 120 x 200 x 5, tied": lambda h: floor(FRONT, 120, 1906, 2106, 5., h, 1940, 2090, True),
        "rear 160 x 300 x 6": lambda h: floor(REAR, 160, 4350, 4650, 6., h, 4480, 4630), "rear 160 x 500 x 8": lambda h: floor(REAR, 160, 4150, 4650, 8., h, 4480, 4630), "rear 160 x 240 x 5, tied": lambda h: floor(REAR, 160, 4410, 4650, 5., h, 4480, 4630, True)}
if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 30)); words = [a for a in sys.argv[1:] if not a.isdigit()]
    if not words: print("front, tie at y 1,733 and strut at y 2,090:", *[round(v, 1) for v in tie(FRONT, 1733, 2090)], "kN; pedestal's own rows, front and rear:", *[round(v, 1) for q, a in ((FRONT, 1940), (REAR, 4480)) for v in rows(q, a, a + 150)])
    for n, f in JOBS.items():
        if not words or any(w in n for w in words): print(f"{n}, mesh {h:.0f}: " + "; ".join(f"{k.lower()} {v[0]:.2f} at {v[1][0]:.0f}, {v[1][1]:.0f}, {v[1][2]:.0f}" for k, v in f(h).items()), flush=True)
