# SPDX-License-Identifier: GPL-3.0-or-later
"""Tries the places of garden/open_points.py in the CAD route's own 3D model, in memory only: the CAD files stay as they are.   TH01_PLAN=cad/route/plans/gooseneck-7400.yaml python garden/open_points_fit.py
Needs build123d. The pipes as drawn against machine, holder, rack, garden front, lamps' rinse, drinking tank, straps and each other."""
import sys
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "garden"), str(ROOT / "cad/route")]
import open_points as O                                                        # noqa: E402
import spec                                                                    # noqa: E402
from build123d import Location                                            # noqa: E402
from models import dosing_hold, dosing_machine as DM, garden_front, garden_pipes as G, garden_rack      # noqa: E402

P = spec.load(); box = G.box; PLAN = {q["name"]: q["boxes"] for q in yaml.safe_load((ROOT / "cad/route/plans/gooseneck-7400.yaml").read_text(encoding="utf-8"))["blocks"]}


def shared(a, b): r = a.intersect(b); r = [] if r is None else r if isinstance(r, (list, tuple)) else [r]; return sum(getattr(q, "volume", 0) for q in r)
def near(a, b): return all(getattr(a.min, k) < getattr(b.max, k) and getattr(b.min, k) < getattr(a.max, k) for k in "XYZ")
def placed(m, skip=()): return [(f"{q.number[5:17]} {q.description}", l * q.shape) for q in m.parts for l in q.at if l is not None and not any(k in q.number for k in skip)]


def machine():
    b, _ = DM.block(); home = DM.origin(b); return [(q["name"], (s := DM.shape(q)).moved(home * Location(tuple(c)))) for q in DM.D["parts"] for c in q.get("copies", [[0, 0, 0]])]


def pipes():
    """[(name, solid)] of the garden's plumbing as the CAD route draws it. Since house draft 9 it draws the places of open_points by itself; this stops when the two drift apart."""
    c = G.D["channel"]; assert c["z"] == O.Z and (c["x"], c["steep_to"], c["fall"], c["steep"]) == (O.X0, O.X1, O.FALL, O.STEEP), "cad/route/garden_pipes.yaml and garden/open_points.py differ"
    assert [tuple(q) for q in G.D["root_tray"]["outlets"]] == list(O.OUTLETS); return [(f"{n} {w}", s) for n, w, s, *_ in G.shapes()]


def fittings():
    b = lambda q: G.box(q[::2], q[1::2]); u, v = O.UPPER, O.LOWER; w = O.WELL
    assert O.z("far", 1950) - 2 - 18.3 > w["z"][0] + w["t"] and O.z("near", 1966) + 18.3 < w["z"][1]                  # both returns end inside the box
    lamps = [(f"upper rail y {y}", box((u["x"][0], y, u["z"]), (u["x"][1], y + u["wide"], u["z"] + u["wide"]))) for y in u["y"]] + [(f"lower rail y {y}", box((v["x"][0], y, v["z"]), (v["x"][1], y + v["wide"], v["z"] + v["wide"]))) for y in v["y"]]
    a = O.ARMS; arms = [(f"{k} arm x {x}", box((x - 12.7, a["y"][0], q["z"] + 20.1), (x + 12.7, a["y"][1] - .1, q["z"] + 45))) for k, q in (("upper", u), ("lower", v)) for x in a[k]]
    rods = [(f"{k} rod x {x}", G.tube("small", 8, [(x, a["y"][0] - 8, q["z"] + 45), (x, a["top"][0], a["top"][1] - 2)], True)) for k, q in (("upper", u), ("lower", v)) for x in a[k]]
    return lamps + arms + rods, [("rinse", b(O.BAG))]


def clash(title, A, B, allow=()):
    hits = []
    BB = [(n, s, s.bounding_box()) for n, s in B]
    for a, s in A:
        sb = s.bounding_box()
        for n, m, mb in BB:
            if a != n and near(sb, mb) and (v := shared(s, m)) > 1 and not any(k in a + "|" + n for k in allow): hits.append((a, n, round(v)))
    print(f"{title}: {len(hits)} overlaps"); [print("    ", *h, "mm3") for h in hits]; return hits


if __name__ == "__main__":
    M = machine(); H = placed(dosing_hold.model(P)); new = pipes(); bad = 0
    bad += len(clash("pipes and the machine's road holder", new, H)); bad += len(clash("pipes and the machine", new, M))
    rack = placed(garden_rack.model(P), ("LED-3301",)); lamps, rinse = fittings(); tray = ("SHV-3001", "SHV-3002", "SHV-3003"); pan = [r for r in rack if any(k in r[0] for k in tray)]; rack = [r for r in rack if r not in pan]      # root tray as drawn, tilted; lamps from open_points
    bad += len(clash("pipes and the rack", new, rack)); bad += len(clash("pipes and the tilted root pan", new, pan)); bad += len(clash("tilted root pan and the rack", pan, rack))
    front = placed(garden_front.model(P)); bad += len(clash("pipes and the garden front", new, front)); bad += len(clash("root pan and lamps, front and rack", pan + lamps + rinse, front + [r for r in rack if "pan" not in r[0]]))
    bad += len(clash("lamps, their arms and rods among themselves", lamps, lamps)); bad += len(clash("lamps and rinse", lamps, rinse)); bad += len(clash("pipes and catch tray's hose, lamps", new, rinse + lamps)); bad += len(clash("tilted tray and rinse, lamps", pan, rinse + lamps))
    tank = [(f"drinking tank {i}", box(q[::2], q[1::2])) for n, v in PLAN.items() if "drinking" in n for i, q in enumerate(v)]; print("drinking tank boxes:", len(tank)); bad += len(clash("pipes and pan and the drinking tank", new + pan, tank))
    L = [q for q in new if int(q[0][:4]) >= 3521 and int(q[0][:4]) not in (*range(3561, 3568), *range(3551, 3560), *range(3581, 3600))]; hits = []
    for i, (a, s) in enumerate(L):
        for b, m in L[i + 1:]:
            if near(s.bounding_box(), m.bounding_box()) and (v := shared(s, m)) > 1: hits.append((a[:40], b[:40], round(v)))
    print("pipes among themselves:", len(hits), "overlaps"); [print("    ", *h) for h in hits]; hits = [h for h in hits if not (h[0][:4], h[1][:4]) in (("3521", "3571"), ("3522", "3572"), ("3523", "3573"), ("3531", "3532"))]
    print("RESULT:", "FAIL" if bad or hits else "PASS", bad + len(hits)); sys.exit(bool(bad or hits))
