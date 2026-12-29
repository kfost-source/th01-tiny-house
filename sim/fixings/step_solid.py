# SPDX-License-Identifier: GPL-3.0-or-later
"""Hidden beams of the folding steps, second drawing: beam, strut and pedestal in one line right under interior's sill plates (front x 1,274 and 1,822, rear y 929 and 1,350), all of it in one solid model with the strut on the frame's own give and the pedestal as pairs of bolts. SIMULATED.
Loads as in step_pedestals.LAST: two people and 890 N at the handrail, 1.5 on top, worse side whole, other side a third; across, both sides whole.
Run: python sim/fixings/step_solid.py [mesh] [words]          1 to 3 minutes a run"""
import sys
import garden_floor as G
import step_pedestals as S
UP = S.HIGH * 1000
# give: N/mm of the frame under each strut, from floor_burned.py struts (what the frame adds to a pair of 1 kN), a tenth off at the front because the inner bolt turns the rail too
WAY = dict(front=dict(at=(1274, 1822), tie=1750, bolts=(1940, 2090), strut=(2065, 2115), beam=(1720, 2115), give=(1350, 2400), slot=(2128, 2264), box=(850, 2246, 1500, 2283), door=(1040, 1946, 2263, 2283), rail=(1798, 1848)),
           rear=dict(at=(929, 1350), tie=None, far=4180, bolts=(4492, 4642), strut=(4622, 4662), beam=(4150, 4662), give=(4400, 6300), slot=(4671, 4804), box=(300, 1950, 3900, 4823), door=(700, 1460, 4803, 4823), rail=(4612, 4662)))


def pedestal(way):
    """kN up at the inner and the outer pair of bolts, worse side."""
    q, d = S.LAST[way], WAY[way]; a, b = d["bolts"]; return S.tie(q, a, b)


def by_hand(way):
    """Strut and inner end if the floor carried nothing, kN; largest bending of the beam between them, kNm."""
    q, d = S.LAST[way], WAY[way]; a, b = d["tie"] or d["far"], sum(d["strut"]) / 2; i, o = S.tie(q, a, b); return i, -o, i * (d["bolts"][0] - a) / 1000


def solid(way, h, foot=(140, 180), firm=None, tp=5., inner=(140, 160), give=1., slots=True, person=2., sill=0):
    q, d = S.LAST[way], WAY[way]; a, b = d["bolts"]; up = pedestal(way); o, P, beams, posts, ties, F = [], [], [], [], [], []; end = d["beam"][1]
    for c, k, stiff in zip(d["at"], (1, 1 / 3), d["give"]):
        beams.append((c - 25, c + 25, *d["beam"])); posts.append(((c - 25, c + 25, *d["strut"]), stiff * give)); turn = 1.5 * S.SIDE * UP / 2 / 40          # kN in each pair 40 apart
        for t, v in ((a, up[0]), (b, up[1])): o += [((c - 20, t), k * v / 2 - turn), ((c + 20, t), k * v / 2 + turn), ((c, t), k * 1.5 * q["push"] / 2, 2), ((c, t), 1.5 * S.SIDE / 2, 1)]
        if d["tie"]: ties.append(((c, d["tie"]), 30000.))
        else: P.append((c - inner[0] / 2, c + inner[0] / 2, d["far"] - inner[1] / 2, d["far"] + inner[1] / 2))
        if foot: P.append((c - foot[0] / 2, c + foot[0] / 2, end - foot[1], end))
        if firm: F += [(c - firm[0], c + firm[0], *w) for w in firm[1]]
    if sill: F = [(d["at"][0] - sill, d["at"][1] + sill, d["rail"][0], d["slot"][1])]
    mid = sum(d["at"]) / 2; o += [((mid + x, d["box"][3] - y), -1.5 * person / 12) for x in (-125, -75, -25, 25, 75, 125) for y in (60, 100)]
    r = G.run(o, box=d["box"], plates=P, h=h, tp=tp, hole=[d["door"]] + ([(c - 15, c + 15, *d["slot"]) for c in d["at"]] if slots else []), rail=d["rail"], cover=None, clamp=True, glued=True, firm=F or None, core="pvc80", beams=beams, posts=posts, ties=ties)[0]
    return r, list(G.run.held)


BLOCK = {"front": (150, [(1798, 2264)]), "rear": (70, [(4060, 4300)])}
JOBS = {"front as drawn": lambda h: solid("front", h), "front, nobody on the sill": lambda h: solid("front", h, person=0), "front, frame half as stiff": lambda h: solid("front", h, give=.5, person=0), "front, struts without any hold on the frame": lambda h: solid("front", h, give=1e-4, person=0), "front, no foot": lambda h: solid("front", h, foot=None, person=0), "front, firm foam from rail to edge": lambda h: solid("front", h, firm=BLOCK["front"], person=0),
        "rear as drawn, firm foam at the inner plate": lambda h: solid("rear", h, foot=None, firm=BLOCK["rear"]), "rear, plain foam": lambda h: solid("rear", h, foot=None, person=0), "rear, plain foam, inner plate 140 x 260": lambda h: solid("rear", h, foot=None, person=0, inner=(140, 260))}
if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 30)); words = [a for a in sys.argv[1:] if not a.isdigit()]
    for w in WAY: i, s, m = by_hand(w); p = pedestal(w); print(f"{w} by hand, floor left out: inner end {i:.1f} up, strut {s:.1f} down, beam {m:.2f} kNm = {m * 1e6 / S.TUBE(4):.0f} MPa at wall 4, {m * 1e6 / S.TUBE(3):.0f} at 3; pedestal's bolts pull {p[0]:.1f} inside, press {-p[1]:.1f} outside")
    for n, f in JOBS.items():
        if not words or any(w in n for w in words): r, held = f(h); print(f"{n}, mesh {h:.0f}, times 1.12: " + "; ".join(f"{k.lower()} {1.12 * v[0]:.2f} at {v[1][0]:.0f}, {v[1][1]:.0f}, {v[1][2]:.0f}" for k, v in r.items() if k not in ("BEAM", "POST")) + "; struts and bolts kN " + ", ".join(f"{v:.1f}" for v in held), flush=True)
