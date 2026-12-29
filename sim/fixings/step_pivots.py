# SPDX-License-Identifier: GPL-3.0-or-later
"""Floor under the front step's two pivots (interior's reports/gate-2/quick-steps.md, gate2/plan-5-places 486db8f9): 9.4 kN outward and 3.0 down on the worse side, 1.6 more from the handrail, two people of 2 kN; here with 1.5 on top. Pivot at y 2,076, z -25, in a shoe glued under the floor's inner skin; slots for the step's plates and cranks cut right through (more than drawn). Two people 165 to one side: the other pivot gets a third of it. Model of garden_floor.py, SIMULATED; share of what is allowed (half of the foam's strength).
Run: python sim/fixings/step_pivots.py [mesh] [words]          about a minute each"""
import sys
import garden_floor as G

G.F.FOAM["strip"] = (3600., .3, 60., 40.)          # upright glass-fibre strip 4 thick along the door's floor edge, glued to both skins, spread over a cell of 20; 18 GPa; strengths of a sheet, for its share only, ASSUMED
EDGE = (1040, 1946, 2106, 2126)
X, Y, Z = (1160, 1826), 2076, 25; OUT, DOWN = 1.5 * (9.4 + 1.6), 1.5 * 3.0
SLOTS = [(x - 20, x + 20, 2066, 2126) for x in X]; DOOR = (1040, 1946, 2126, 2146)          # slot: step's plate 20 and crank beside it


def loads(w, y0, y1, tp, worse=0):
    """Push spread over eight points of the plate, and the couple of a pivot below the plate's middle."""
    lever = Z - 3 - tp / 2; ya, yb = y0 + 20, y1 - 20 if y1 < 2066 else 2050; up = OUT * lever / (yb - ya); mid = (2076 - ya) / (yb - ya); o = []
    for i, x in enumerate(X):
        k1 = 1 if i == worse else 1 / 3
        for dx in (-w / 2 + 18, w / 2 - 18):
            o += [((x + dx, ya + (yb - ya) * k / 3), k1 * OUT / 8, 2) for k in range(4)] + [((x + dx, yb), k1 * (up - DOWN * min(mid, 1)) / 2), ((x + dx, ya), k1 * (-up - DOWN * (1 - min(mid, 1))) / 2)]
    return o


def shoe(w, y0, y1, tp, h, firm=None, core="pvc80", glued=True, **k): return G.run(loads(w, y0, y1, tp, **k), box=(850, 2136, 1500, 2146), plates=[(x - w / 2, x + w / 2, y0, y1) for x in X], h=h, tp=tp, hole=[DOOR, *SLOTS], rail=(1798, 1848), cover=None, clamp=True, firm=firm, core=core, glued=glued)[0]


BAR = (1040, 1946, 1880, 2126)
JOBS = {"shoe 200 x 300 x 5": lambda h: shoe(200, 1806, 2106, 5., h), "shoe 200 x 240 x 5": lambda h: shoe(200, 1866, 2106, 5., h), "shoe 160 x 240 x 5, stronger foam between the pivots": lambda h: shoe(160, 1866, 2106, 5., h, BAR), "shoe 120 x 200 x 5": lambda h: shoe(120, 1906, 2106, 5., h), "shoe 160 x 240 x 5, side wall holds all": lambda h: shoe(160, 1866, 2106, 5., h, glued=False), "shoe 160 x 240 x 6, strip along the edge": lambda h: shoe(160, 1866, 2106, 6., h, EDGE, "strip"), "shoe 160 x 240 x 5, strip along the edge": lambda h: shoe(160, 1866, 2106, 5., h, EDGE, "strip"), "shoe 120 x 200 x 5, strip along the edge": lambda h: shoe(120, 1906, 2106, 5., h, EDGE, "strip"), "interior's plate 80 x 200 x 6": lambda h: shoe(80, 1900, 2100, 6., h), "shoe 160 x 240 x 6": lambda h: shoe(160, 1866, 2106, 6., h), "shoe 160 x 240 x 5": lambda h: shoe(160, 1866, 2106, 5., h), "shoe 160 x 240 x 6, rear pivot worse": lambda h: shoe(160, 1866, 2106, 6., h, worse=1), "shoe 160 x 240 x 6, stronger foam between the pivots": lambda h: shoe(160, 1866, 2106, 6., h, BAR)}
if __name__ == "__main__":
    h = float(next((a for a in sys.argv[1:] if a.isdigit()), 28)); words = [a for a in sys.argv[1:] if not a.isdigit()]
    for n, f in JOBS.items():
        if not words or any(w == n for w in words): print(f"{n}, mesh {h:.0f}: " + "; ".join(f"{k.lower()} {v[0]:.2f} at {v[1][0]:.0f}, {v[1][1]:.0f}, {v[1][2]:.0f}" for k, v in f(h).items()), flush=True)
