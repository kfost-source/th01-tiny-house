# SPDX-License-Identifier: GPL-3.0-or-later
"""Tries the places of feed_tank.py in the CAD route's own 3D model of the whole house and against plumbing's newest pieces, in memory only.   python garden/feed_tank_fit.py
Needs build123d, about 2 minutes. It finds what overlaps; hands, leaks and strength are outside it. Simplified: straps in front, sleeves as blocks, elbows, the suction foot and the seals at the bolts are left out."""
import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; os.environ.setdefault("TH01_PLAN", "cad/route/plans/gooseneck-7400.yaml"); sys.path[:0] = [str(ROOT / "garden"), str(ROOT / "water/plumbing")]
import feed_tank as T                                                          # noqa: E402
import rack as R                                                               # noqa: E402
import ceiling_fit as C                                                        # noqa: E402
ROOTS = ("GRW-SHV-3001", "GRW-SHV-3002", "GRW-SHV-3003", "GRW-SHV-3007", "GRW-SHV-304", "GRW-DOS-3534", "GRW-DOS-3539", "GRW-SHV-3412", "GRW-SUN-3401", "GRW-SUN-3402", "GRW-SUN-3403", "GRW-SUN-3404")      # root tray and what lies in it: goes 3 mm to the rear as one
OLD = ("WAT-GRY-2002", "GRW-DOS-3559", "GRW-DOS-3560", "WAT-FRS-2003")          # small tank under the stairs, catch tray and hose, the water bay's old reserved block
# on purpose: feet and floor rings that stand on the tray's sheet and are screwed through it; the covers that hang before its front; the bars' straps; the top-up line through the riser's cover and its valve; the lip is one piece with the pan; the down pipe goes through the funnel of the frost drains in the bay's tray
MEANT = {"floor tray": ("GRW-SHV-3012", "GRW-SUN-3106", "WAT-FRS-2002"), "top-up": ("WAT-FRS-3601", "WAT-FRS-3611", "WAT-FRS-3643", "cold 1", "cover water bay"), "top-up valve": ("top-up line",), "hand valve HV-105": ("top-up line",), "down pipe": ("treatment tray",), "tail": ("down pipe", "tail", "last feed line"), "dry flap": ("down pipe",), "collar 1": ("standpipe",), "feed tank's lid": ("suction line",), "tie": ("tab of the tie",), "stand strut": ("tie",), "lip": ("GRW-SHV-3001",)}


def line(name, pts, d): return [(f"{name} {i + 1}", C.rod(a, b, d / 2)) for i, (a, b) in enumerate(zip(pts, pts[1:]))]


def tie():
    """Flat bar 20 x 2 on edge, from the rail's end to the sun wall."""
    (x, y, z), (_, v, w) = T.TIE; from math import atan2, degrees, hypot; from build123d import Box, Rot
    return C.Pos(x, (y + v) / 2, (z + w) / 2) * Rot(degrees(atan2(w - z, v - y)), 0, 0) * Box(2, hypot(v - y, w - z) - 14, 20)


def pieces():
    b = C.block; t = T.TRAY; (x0, x1), (y0, y1) = t["x"], t["y"]; fx0, fx1, fy = t["front"]; wx, wy = t["wheel"]; r = t["rim"]
    z = T.TANK["box"][5]; a0, a1, c0, c1, e0, _ = T.TANK["box"]; w = T.TANK["wall"]; drill = lambda s, r: s - C.rod((*T.HOLES[0], 900), (*T.HOLES[0], 960), r) - C.rod((*T.HOLES[1], 900), (*T.HOLES[1], 960), 8)      # tank and pan hollow, with their two holes
    hollow = drill(b(*T.TANK["box"]) - b(a0 + w, a1 - w, c0 + w, c1 - w, e0 + w, z), 11.1); p0, p1, q0, q1, g0, g1 = T.PAN; pan = drill(b(*T.PAN) - b(p0 + 1, p1 - 1, q0 + 1, q1 - 1, g0 + 1, g1), 11.1)
    o = [("feed tank", hollow), ("feed tank's lid", b(4421, 4635, 10, 230, z, z + 3)), ("spill pan", pan)] + [(f"collar {i + 1}", C.rod((x, y, e0 + w + .1), (x, y, e0 + w + 6), T.COLLAR)) for i, (x, y) in enumerate(T.HOLES)] + line("standpipe", T.OVER, 22) + [("its basket", C.rod((*T.HOLES[0], T.OVER[0][2] + .1), (*T.HOLES[0], T.OVER[0][2] + 25), 20))] + [(f"tube under the pan {i + 1}", b(*q)) for i, q in enumerate(T.CROSS)] + [("stand rail", b(*T.RAIL)), ("stand plate on the rear wall", b(*T.PLATE)), ("stand strut", b(*T.STRUT)), ("tie", tie())] + [(f"ledge {i + 1}", b(*q)) for i, q in enumerate(T.LEDGE)] + [("tab of the tie", b(*T.TAB)), ("dry flap", b(*T.FLAP)), ("valve HV-106", b(*T.DRAIN)), ("valve HV-107", b(*T.FEEDDRAIN))] + [(f"switch {i + 1}", b(*q)) for i, q in enumerate(T.SWITCH)] + [q for i, w in enumerate(T.TAILS) for q in line(f"tail {i + 1}", w, 15)] + [(n, b(*q)) for n, q in T.FEED.items()]
    o += line("down pipe", T.DOWN, 22) + line("suction line", T.LINES["suction"], 13) + line("feed line", T.LINES["feed"], 16) + line("link", T.LINES["link"], 16) + line("last feed line", T.LINES["last piece"], 16) + line("top-up line", T.LINES["top-up"], 13)
    o += [(f"frost valve {i + 1}", C.rod((x, y, 40), (x, y, 90), 12)) for i, (x, y) in enumerate(T.FROST)]
    o += [(f"bolt head of the tie {i + 1}", b(4421, 4433, 3, 7, z - 6, z + 6)) for i, z in enumerate((1225, 1275))] + [(f"strap behind the tank {i + 1}", b(4423, 4633, 1, 5, z - 10, z + 10)) for i, z in enumerate(T.STRAPS)]
    # the sheet: over the floor's inside angle along the sun wall, flat behind it, up at every edge, returns at both ends of the front strip
    o += [(f"floor tray, {n}", b(*q)) for n, q in {"over the floor's angle": (x0, wx, y0, 42, 2.1, 3), "floor front part": (x0, wx, 42, y1, 0, 1), "floor rear part": (wx, x1, wy, y1, 0, 1), "front strip": (fx0, fx1, y1, fy, 0, 1), "rim front": (fx0, fx1, fy - 1.8, fy, 1, r), "rim post side": (x0, fx0, y1 - 1, y1, 1, r), "rim rear post": (fx1, x1, y1 - 1, y1, 1, r),
          "return front": (fx0, fx0 + 1, y1, fy, 1, r), "return rear": (fx1 - 1, fx1, y1, fy, 1, r), "rim sun wall": (x0, wx, y0, y0 + 1, 3, r), "rim front end": (x0, x0 + 1, y0, y1, 3, r), "rim rear end": (x1 - 1, x1, wy, y1, 1, r), "rim at the wheel cover": (wx, x1, wy, wy + 1, 1, r), "rim beside the wheel cover": (wx - 1, wx, y0, wy, 3, r)}.items()]
    o += [(f"sleeve {i + 1}", b(x - q, x + q, y - q, y + q, 1, r)) for i, (x, y, q) in enumerate(T.SLEEVES)] + [("catch tray", b(*T.CATCH))] + line("catch tray's hose", T.HOSE["way"], 19) + [("lip folded down", b(*T.LIP["x"], *T.LIP["y"], *T.LIP["z"]))]
    x, (lo, hi) = R.REAR_X, R.BOLTS; o += [("rack's lower wall bolt, block", b(x - 12.5, x + 12.5, 0, R.STAND_OFF, lo - 60, lo + 60)), ("rack's upper wall bolt, tube", C.rod((x, 0, hi), (x, R.STAND_OFF, hi), 10))] + [(f"rack's wall bolt, head and key {i + 1}", C.rod((x, 65.4, z), (x, 170, z), 8)) for i, z in enumerate(R.BOLTS)]
    return o


def main():
    house, roots = [], []
    for q in C.house_detail.model(C.spec.load()).parts:
        n = q.number[5:17]
        for at in q.at or []:
            if at is None or n.startswith(OLD) or n.startswith(C.OWN): continue
            s = C.Pos(-C.OFF[0], -C.OFF[1], -C.OFF[2]) * (at * q.shape); (roots if n.startswith(ROOTS) else house).append((f"{n} {q.description}", s))
    roots = [(n + ", moved", C.Pos(T.SHIFT, 0, 0) * s) for n, s in roots]; plumbing = [(n, s) for n, s in C.new() if not n.startswith("stairs tank")]; own = pieces(); hits, meant = [], []
    box = {}; B = lambda k, s: box.setdefault(k, s.bounding_box())
    def meet(A, Z, same=False):
        for i, (n, s) in enumerate(A):
            for j, (m, t) in enumerate(Z):
                if same and (j <= i or n.rsplit(" ", 1)[0] == m.rsplit(" ", 1)[0] or n.split(",")[0] == m.split(",")[0]): continue
                if C.near(B((id(s)), s), B((id(t)), t)) and (v := C.shared(s, t)) > 1: (meant if any(n.startswith(k) and m.startswith(w) for k, ws in MEANT.items() for w in ws) else hits).append((n, m[:64], round(v)))
    meet(own, house + plumbing + roots); meet(own, own, True); before = [(n, s) for n, s in house if any(k in n for k in ("GRW", "WAT-FRS-2002"))]; meet(roots, before)
    free = [(n, C.block(*q)) for n, q in T.FREE.items()]; shut = []; gone = hits[:]; hits.clear(); meet(free, own); meet([q for q in free if q[0].startswith("hand")], house + plumbing); shut = hits[:]; hits[:] = gone      # what has to stay free for hands, against the garden's own pieces, the two hands against everything
    print(len(house) + len(roots), "parts of the house,", len(plumbing), "pieces of plumbing,", len(own), "new pieces,", len(roots), "parts of the root tray 3 mm to the rear"); print("on purpose:"); [print("   ", *h, "mm3") for h in meant]
    print("ways kept free:", len(free), "FAIL" if shut else "PASS"); [print("   ", *h, "mm3") for h in shut]; print("RESULT:", "FAIL" if hits else "PASS", len(hits), "overlaps"); [print("   ", *h, "mm3") for h in hits]; return bool(hits or shut)


if __name__ == "__main__": sys.exit(main())
