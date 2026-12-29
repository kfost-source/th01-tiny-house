# SPDX-License-Identifier: GPL-3.0-or-later
"""Hidden beams of the folding steps, third drawing (beam 80 wide, so pairs of bolts 50 apart fit in it): beam, strut and pedestal in one line right under interior's sill plates (front x 1,274 and 1,822, rear y 929 and 1,350), all of it in one solid model with the strut on the frame's own give and the pedestal as pairs of bolts. SIMULATED.
Loads as in step_pedestals.LAST: two people and 890 N at the handrail, 1.5 on top, worse side whole, other side a third; across, both sides whole.
Run: python sim/fixings/step_solid.py [mesh] [words]          1 to 3 minutes a run"""
import sys
import garden_floor as G
import step_pedestals as S
UP = S.HIGH * 1000; WIDE, APART = 40, 25          # half the beam's width, half of what lies between two bolts
I = lambda t, hole=0: (80 * 50 ** 3 - (80 - 2 * t) * (50 - 2 * t) ** 3) / 12 - 2 * hole * t * ((50 - t) / 2) ** 2          # mm4, with two holes in the top wall; its shift of the middle is left out, so stress below adds 10%
MPA = lambda m, t: 1.1 * m * 1e6 * 25 / I(t, 11)
# give: N/mm of the frame under each strut, from floor_burned.py struts (what the frame adds to a pair of 1 kN), a tenth off at the front because the inner bolt turns the rail too
S.LAST = dict(front=dict(S.LAST['front'], push=6.5 + S.RAIL, down=3.2), rear=dict(S.LAST['rear'], push=7.4 + S.RAIL, down=3.6))          # interior, 5fde5a52
WAY = dict(front=dict(at=(1274, 1822), tie=1750, bolts=(1940, 2090), strut=(2065, 2115), beam=(1735, 2115), give=(1350, 2400), slot=(2128, 2264), box=(850, 2246, 1500, 2283), door=(1040, 1946, 2263, 2283), rail=(1798, 1848)),
           rear=dict(at=(929, 1350), tie=None, far=4180, bolts=(4492, 4642), strut=(4622, 4662), beam=(4150, 4662), give=(4400, 6300), slot=(4671, 4804), box=(300, 1950, 3900, 4823), door=(700, 1460, 4803, 4823), rail=(4612, 4662)))


def pedestal(way):
    """kN up at the inner and the outer pair of bolts, worse side."""
    q, d = S.LAST[way], WAY[way]; a, b = d["bolts"]; return S.tie(q, a, b)


def by_hand(way):
    """Strut and inner end if the floor carried nothing, kN; largest bending of the beam between them, kNm."""
    q, d = S.LAST[way], WAY[way]; a, b = d["tie"] or d["far"], sum(d["strut"]) / 2; i, o = S.tie(q, a, b); return i, -o, i * (d["bolts"][0] - a) / 1000


def solid(way, h, foot=(140, 180), firm=None, tp=5., inner=(140, 160), give=1., slots=True, person=2., sill=0, spread=(300, 140), railz=True, edge=0):          # edge: depth of a plate under the inner skin along the sill, between the slots
    q, d = S.LAST[way], WAY[way]; a, b = d["bolts"]; up = pedestal(way); o, P, beams, posts, ties, F = [], [], [], [], [], []; end = d["beam"][1]
    for c, k, stiff in zip(d["at"], (1, 1 / 3), d["give"]):
        beams.append((c - WIDE, c + WIDE, *d["beam"])); posts.append(((c - 25, c + 25, *d["strut"]), stiff * give)); turn = 1.5 * S.SIDE * UP / 2 / (2 * APART)          # kN in each pair
        for t, v in ((a, up[0]), (b, up[1])): o += [((c - APART, t), k * v / 2 - turn), ((c + APART, t), k * v / 2 + turn), ((c, t), k * 1.5 * q["push"] / 2, 2), ((c, t), 1.5 * S.SIDE / 2, 1)]
        if d["tie"]: ties.append(((c, d["tie"]), 30000.))
        else: P.append((c - inner[0] / 2, c + inner[0] / 2, d["far"] - inner[1] / 2, d["far"] + inner[1] / 2))
        if foot: P.append((c - foot[0] / 2, c + foot[0] / 2, end - foot[1], end))
        if firm: F += [(c - firm[0], c + firm[0], *w) for w in firm[1]]
    if edge: P.append((d['at'][0] + 115, d['at'][1] - 115, d['door'][2] - edge, d['door'][2]))
    if sill: F = [(d["at"][0] - sill, d["at"][1] + sill, d["rail"][0], d["slot"][1])]
    mid = sum(d["at"]) / 2; o += [((mid + x, d["box"][3] - y), -1.5 * person / 12) for x in [spread[0] * (j - 2.5) / 6 for j in range(6)] for y in (80 - spread[1] / 4, 80 + spread[1] / 4)]
    r = G.run(o, box=d["box"], plates=P, h=h, tp=tp, hole=[d["door"]] + ([(c - 15, c + 15, *d["slot"]) for c in d["at"]] if slots else []), rail=d["rail"], cover=None, clamp=True, glued=True, firm=F or None, core="pvc80", beams=beams, posts=posts, ties=ties, railz=railz, beam=69000 * 12 * I(4) / (80 * 50 ** 3))[0]
    return r, list(G.run.held)


GIVES = 22.          # N/mm for each mm of the last cross-member's length: the 4,400 of one strut's place over 200, ASSUMED; half of it in "half as stiff"
def rear(h, **k): g = k.get("give", 1.); return solid("rear", h, foot=None, railz=GIVES * max(g, .5), **k)


JOBS = {}; BLOCK = dict(front=(110, [(1900, 2170)]), rear=(100, [(4530, 4730)]))          # foam of 80 kg/m3 round each strut: half its width, from and to
for w, f in (("front", lambda h, **k: solid("front", h, **k)), ("rear", rear)):
    for n, k in {"as drawn": {}, "plain foam": dict(firm=None), "person on 300 x 80": dict(spread=(300, 80)), "nobody on the sill": dict(person=0), "frame half as stiff": dict(give=.5), "struts without any hold on the frame": dict(give=1e-4)}.items(): JOBS[f"{w}, {n}"] = lambda h, f=f, k={"firm": BLOCK[w], **k}: f(h, **k)
if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 30)); words = [a for a in sys.argv[1:] if not a.isdigit()]
    for w in WAY: i, s, m = by_hand(w); p = pedestal(w); print(f"{w} by hand, floor left out: inner end {i:.1f} up, strut {s:.1f} down, beam {m:.2f} kNm = {MPA(m, 4):.0f} MPa at wall 4 with both holes in it, {MPA(m, 3):.0f} at 3; worst bolt with the sideways push in it {p[0] / 2 + 1.5 * S.SIDE * UP / 2 / (2 * APART):.1f}; pedestal's bolts pull {p[0]:.1f} inside, press {-p[1]:.1f} outside")
    for n, f in JOBS.items():
        if not words or any(w in n for w in words): r, held = f(h); print(f"{n}, mesh {h:.0f}, times 1.12: " + "; ".join(f"{k.lower()} {1.12 * v[0]:.2f} at {v[1][0]:.0f}, {v[1][1]:.0f}, {v[1][2]:.0f}" for k, v in r.items() if k not in ("BEAM", "POST")) + "; struts and bolts kN " + ", ".join(f"{v:.1f}" for v in held), flush=True)
