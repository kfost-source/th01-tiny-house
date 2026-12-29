# SPDX-License-Identifier: GPL-3.0-or-later
"""Two late questions of interior (gate2/plan-5-places d06ae4a8, steps-on-and-off.md): the eye of the glass door's stay on the rear wall, 3.6 kN out and 2.9 along the wall with 1.5 in it, through-bolted to a plate behind the inner skin; and the crates landing on the floor after one strap of a cross was lost. Model of garden_floor.py. SIMULATED; share of what is allowed.
The rear wall is seen as a floor: x is y of the house, second number the height z; the eye pulls the plate toward the outer skin. Bare edge at the glass door (y 700).
Run: python sim/fixings/door_stay.py [mesh] [words]"""
import sys
import garden_floor as G
HINGE, LEAF, STAND = 700, 350, 25          # y of the glass door's hinge line; mm from it to the bar's end on the leaf; mm from the wall to the eye's middle
MOMENT = 4.160 * 340 * 350 / 488          # kN mm about the hinge, interior's 890 N on the leaf's edge with 1.5 (handling.py: 4.16 kN in a bar of 488, eye 340 from the hinge)
EYE = (420, 80); APART = 90          # y, z; the two M8 stand along y. y 420 is clear of the battery's gas pipes (to y 320) and of the frame's bar up the wall (middle y 323)


def force(y=None):
    """kN out of the wall and along it, leaf at 90 degrees, for an eye at y."""
    w = HINGE - (y or EYE[0]); long = (w**2 + LEAF**2) ** .5; f = MOMENT * long / (w * LEAF); return f * LEAF / long, f * w / long


OUT, ALONG = force()


def bolts(): t = ALONG * STAND / APART; return [((EYE[0] - APART / 2, EYE[1]), -(OUT / 2 + t)), ((EYE[0] + APART / 2, EYE[1]), -(OUT / 2 - t))], t


def wall(w, high, tp, h, block=None): return G.run(bolts()[0], box=(-137, 760, -137, 500), plates=[(EYE[0] - w / 2, EYE[0] + w / 2, EYE[1] - high / 2, EYE[1] + high / 2)], h=h, tp=tp, firm=block, core="pvc80", hole=(700, 760, 0, 500), cover=None, rail=None, clamp=True, top=.8)


def landing(kn, h, long=594, x0=3950, edge=1474, deep=274):
    """The heap comes down on one long edge; pressure falls evenly from the edge to its middle. Floor between the frame's rails (y 323 and 1,823) and the rear wall, held there."""
    n, m = 8, 4; W = [(m - j - .5) for j in range(m)]; s = sum(W) * n
    return G.run([((x0 + (i + .5) * long / n, edge - (j + .5) * deep / m), -kn * W[j] / s) for i in range(n) for j in range(m)], box=(3300, 4676, 323, 1823), plates=[], h=h, tp=0, cover=None, rail=None, clamp=True)


BLOCK = (280, 560, -40, 200)          # stronger foam of 80 kg/m3 round the plate
JOBS = {f"eye, plate {w} x {q} x {t}{', stronger foam' if b else ''}": (lambda h, w=w, q=q, t=t, b=b: wall(w, q, t, h, b)) for w, q, t, b in ((240, 160, 6, None), (240, 160, 7, None), (240, 160, 8, None), (200, 120, 5, BLOCK))}
JOBS |= {f"landing, {k} kN": (lambda h, k=k: landing(k, h)) for k in (15, 20)}

def front(w, high, tp, h, block=None, x=782, bar=4.9):
    """Front leaf's stay on the door side wall: hinge line x 1,062, doorway from x 1,040, slide 365 from the hinge. Drawn with the doorway's edge at 700 as above, so 340 is taken off x."""
    e = x - 340; a = 1062 - x; long = (a * a + 365 ** 2) ** .5; out, al = bar * 365 / long, bar * a / long; t = al * STAND / APART
    return G.run([((e - APART / 2, 80), -(out / 2 + t)), ((e + APART / 2, 80), -(out / 2 - t))], box=(-137, 760, -137, 500), plates=[(e - w / 2, e + w / 2, 80 - high / 2, 80 + high / 2)], h=h, tp=tp, firm=block, core="pvc80", hole=(700, 760, 0, 500), cover=None, rail=None, clamp=True, top=.8)


JOBS |= {"front eye, plate 240 x 160 x 6": lambda h: front(240, 160, 6., h), "front eye, plate 280 x 160 x 6": lambda h: front(280, 160, 6., h), "front eye, plate 240 x 160 x 6 at x 772": lambda h: front(240, 160, 6., h, x=772), "front eye, plate 200 x 120 x 5, stronger foam": lambda h: front(200, 120, 5., h, (302, 582, -40, 200))}

if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 20)); words = [a for a in sys.argv[1:] if not a.isdigit()]; print("the harder bolt sees", round(-bolts()[0][0][1], 2), "kN")
    for n, f in JOBS.items():
        if not words or any(w in n for w in words): print(f"{n}, mesh {h:.0f}: " + "; ".join(f"{k.lower()} {v[0]:.2f} at {v[1][0]:.0f}, {v[1][1]:.0f}, {v[1][2]:.0f}" for k, v in f(h)[0].items()), flush=True)
