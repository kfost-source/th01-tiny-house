# SPDX-License-Identifier: GPL-3.0-or-later
"""Tries the places of garden/open_points.py in the CAD route's own 3D model, in memory only: the CAD files stay as they are.   TH01_PLAN=cad/route/plans/gooseneck-7400.yaml python garden/open_points_fit.py
Needs build123d. Two passes: the pipes as drawn today against the machine's road holder (shows the known clash), then with the new places against machine, holder, rack, garden front, lamps' rinse, drinking tank, straps and each other."""
import sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "garden"), str(ROOT / "cad/route")]
import open_points as O                                                        # noqa: E402
import spec                                                                    # noqa: E402
from build123d import Box, Location, Plane, Polygon, Pos, Rot, extrude         # noqa: E402
from models import dosing_hold, dosing_machine as DM, garden_front, garden_pipes as G, garden_rack      # noqa: E402

P = spec.load(); box = G.box; PLAN = {q["name"]: q["boxes"] for q in yaml.safe_load((ROOT / "cad/route/plans/gooseneck-7400.yaml").read_text(encoding="utf-8"))["blocks"]}


def shared(a, b): r = a.intersect(b); r = [] if r is None else r if isinstance(r, (list, tuple)) else [r]; return sum(getattr(q, "volume", 0) for q in r)
def near(a, b): return all(getattr(a.min, k) < getattr(b.max, k) and getattr(b.min, k) < getattr(a.max, k) for k in "XYZ")
def placed(m, skip=()): return [(f"{q.number[5:17]} {q.description}", l * q.shape) for q in m.parts for l in q.at if l is not None and not any(k in q.number for k in skip)]


def machine():
    b, _ = DM.block(); home = DM.origin(b); return [(q["name"], (s := DM.shape(q)).moved(home * Location(tuple(c)))) for q in DM.D["parts"] for c in q.get("copies", [[0, 0, 0]])]


def pipes(new):
    """[(name, solid)] of the garden's plumbing; new: with the places of open_points."""
    if not new: return [(f"{n} {w}", s) for n, w, s, *_ in G.shapes()]
    D, L0, at0 = G.D, G.lines, G.at; keep = dict(D["channel"]["z"]); D["channel"]["z"] = dict(O.Z); G.at = O.z

    def lines():
        L = L0(); Y, R = D["channel"]["y"], D["channel"]["y_return"]; sh = D["shelf"]; q = list(L["supply leaf"]); lx = 1935; oz, ox2, oy = sh["over"]
        q[4] = [(lx, 118, 73), (lx, 118, 408), (1992, Y, 408), (1992, Y, O.z("supply", 1992)), (O.X0, Y, O.z("supply", O.X0)), (sh["supply_x"], Y, O.z("supply", sh["supply_x"]))] + q[4][5:]; L["supply leaf"] = tuple(q)
        for n, x in (("near", sh["near"]), ("far", sh["far"])):
            q = list(L[f"return {n}"]); p = q[4]; z = O.z(n, x); mid = [(O.X1, R, O.z(n, O.X1))] if x > O.X1 + 60 else []
            if not mid: z = O.z(n, O.X1)                                       # the near one comes down so close behind that its last piece runs level with the steep one's top
            q[4] = [*p[:3], (x, R, O.Z[n] + O.STEEP * (x - O.X0) if not mid else z), *mid, (O.X0, R, O.Z[n]), (2150, R, O.z(n, 2150)), (2050, 50, O.z(n, 2050) - 2), (1950, 50, O.z(n, 1950) - 2)]; L[f"return {n}"] = tuple(q)
        q = list(L["supply root"]); q[4] = [(2095, 330, 81), (2095, 330, 500), (1648, 330, 500), (1648, 330, 684), (2160, 330, 684), (2160, 110, 684), (3060, 110, 684), (3060, 600, 684)]; L["supply root"] = tuple(q)
        for i, (n, k) in enumerate((("return root", 3534), ("return root 2", 3539))): x, y, lip = O.OUTLETS[i]; L[n] = (k, "Outlet of the root tray into the narrow tank", "outlet", 8, [(x, y, O.under(x, y) + 3 + lip), (2124, y, 455)])
        return L
    G.lines = lines
    try: out = [(f"{n} {w}", s) for n, w, s, *_ in G.shapes()]
    finally: G.lines, G.at, D["channel"]["z"] = L0, at0, keep
    return out


def root_pan():
    (x0, x1), (y0, y1), t = O.PAN["x"], O.PAN["y"], 1.27; n = Plane((x0, y1, O.PAN["low"]), x_dir=(1, 0, O.PAN["tilt"]), z_dir=(-O.PAN["tilt"], O.PAN["tilt"], 1)); l, w, h = x1 - x0, y1 - y0, O.PAN["rim"]
    shell = Pos(0, -w, 0) * (G.box((0, 0, 0), (l, w, h)) - G.box((t, t, t), (l - t, w - t, h + 1)))
    for x, y, _ in O.OUTLETS: shell -= Pos(x - x0, y - y1, -5) * G.Cylinder(16, 20, align=G.UP)
    out = [("root pan", n * shell)]
    for k in (1, 2, 3): out.append((f"rib {k} under the root pan", n * Pos(l * k / 4 - 12.7, -w + 27, -25.4) * G.box((0, 0, 0), (25.4, w - 27 - 24, 25.4))))
    return out


def fittings():
    b = lambda q: G.box(q[::2], q[1::2]); u, v = O.UPPER, O.LOWER; w = O.WELL; o = box((w["x"][0], w["y"][0], w["z"][0]), (w["x"][1], w["y"][1], w["z"][1])) - box((w["x"][0] + w["t"], w["y"][0], w["z"][0] + w["t"]), (w["x"][1], w["y"][1] - w["t"], w["z"][1] + 1))
    assert O.z("far", 1950) - 2 - 18.3 > w["z"][0] + w["t"] and O.z("near", 1966) + 18.3 < w["z"][1]                  # both returns end inside the box
    lamps = [(f"upper rail y {y}", box((u["x"][0], y, u["z"]), (u["x"][1], y + u["wide"], u["z"] + u["wide"]))) for y in u["y"]] + [(f"lower rail y {y}", box((v["x"][0], y, v["z"]), (v["x"][1], y + v["wide"], v["z"] + v["wide"]))) for y in v["y"]]
    a = O.ARMS; arms = [(f"{k} arm x {x}", box((x - 12.7, a["y"][0], q["z"] + 20.1), (x + 12.7, a["y"][1] - .1, q["z"] + 45))) for k, q in (("upper", u), ("lower", v)) for x in a[k]]
    rods = [(f"{k} rod x {x}", G.tube("small", 8, [(x, a["y"][0] - 8, q["z"] + 45), (x, a["top"][0], a["top"][1] - 2)], True)) for k, q in (("upper", u), ("lower", v)) for x in a[k]]
    hose = [("hose of the catch tray", G.tube("supply", 25, [(3090, 560, 1645), (3142, 560, 1600), (3142, 560, 60)], True))]
    return lamps + arms + rods, [("rinse", b(O.BAG)), ("catch tray under the rinse", b(O.CATCH)), *hose], [("inner box in the leaf tank", o)]


def clash(title, A, B, allow=()):
    hits = []
    BB = [(n, s, s.bounding_box()) for n, s in B]
    for a, s in A:
        sb = s.bounding_box()
        for n, m, mb in BB:
            if a != n and near(sb, mb) and (v := shared(s, m)) > 1 and not any(k in a + "|" + n for k in allow): hits.append((a, n, round(v)))
    print(f"{title}: {len(hits)} overlaps"); [print("    ", *h, "mm3") for h in hits]; return hits


if __name__ == "__main__":
    M = machine(); H = placed(dosing_hold.model(P)); old = pipes(False); new = pipes(True); bad = 0
    print("AS DRAWN TODAY"); clash("pipes and the machine's road holder", old, H)
    print("NEW PLACES"); bad += len(clash("pipes and the machine's road holder", new, H)); bad += len(clash("pipes and the machine", new, M))
    rack = placed(garden_rack.model(P), ("SHV-3001", "SHV-3002", "SHV-3003", "LED-3301")); pan = root_pan(); lamps, rinse, well = fittings()      # without the two level root pans and the old outline of lamps
    bad += len(clash("pipes and the rack", new, rack)); bad += len(clash("pipes and the tilted root pan", new, pan)); bad += len(clash("tilted root pan and the rack", pan, rack))
    front = placed(garden_front.model(P)); bad += len(clash("pipes and the garden front", new, front)); bad += len(clash("root pan and lamps, front and rack", pan + lamps + rinse, front + [r for r in rack if "pan" not in r[0]]))
    bad += len(clash("lamps, their arms and rods among themselves", lamps, lamps)); bad += len(clash("lamps and rinse", lamps, rinse)); bad += len(clash("pipes and catch tray's hose, lamps", new, rinse + lamps)); bad += len(clash("tilted tray and rinse, lamps", pan, rinse + lamps)); bad += len(clash("inner box and what else is in the leaf tank", well, new, ("3502 ", "3531", "3532")))
    tank = [(f"drinking tank {i}", box(q[::2], q[1::2])) for n, v in PLAN.items() if "drinking" in n for i, q in enumerate(v)]; print("drinking tank boxes:", len(tank)); bad += len(clash("pipes and pan and the drinking tank", new + pan, tank))
    L = [q for q in new if int(q[0][:4]) >= 3521 and int(q[0][:4]) not in (*range(3561, 3568), *range(3551, 3560), *range(3581, 3600))]; hits = []
    for i, (a, s) in enumerate(L):
        for b, m in L[i + 1:]:
            if near(s.bounding_box(), m.bounding_box()) and (v := shared(s, m)) > 1: hits.append((a[:40], b[:40], round(v)))
    print("pipes among themselves:", len(hits), "overlaps"); [print("    ", *h) for h in hits]; hits = [h for h in hits if not (h[0][:4], h[1][:4]) in (("3521", "3571"), ("3522", "3572"), ("3523", "3573"), ("3531", "3532"))]
    print("RESULT:", "FAIL" if bad or hits else "PASS", bad + len(hits)); sys.exit(bool(bad or hits))
