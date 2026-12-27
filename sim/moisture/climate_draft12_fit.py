# SPDX-License-Identifier: GPL-3.0-or-later
"""Tries climate's new places (cad/route/climate_draft12.yaml) against the CAD route's own 3D model of the house and the garden's newest pieces, in memory only.   python sim/moisture/climate_draft12_fit.py
Needs build123d, about 2 minutes. Pipes are tried in their foam with sharp corners, so a bend only gets easier. It finds what overlaps; hands, tools and strength are outside it."""
import math
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]; os.environ.setdefault("TH01_PLAN", "cad/route/plans/gooseneck-7400.yaml"); sys.path[:0] = [str(ROOT / "sim/moisture"), str(ROOT / "garden"), str(ROOT / "water/plumbing")]
import ceiling_fit as C  # noqa: E402
import climate_draft12 as Q  # noqa: E402
import feed_tank_fit as G  # noqa: E402

OUT = tuple(f"CLI-HPM-{n}" for n in (4281, 4282, 4283, 4284, 4285, 4286, 4287, 4288, 4292, 4293, 4294, 4297, 4262, 4263, 4264, 4301, 4302, 4304, 4305, 4226))      # what these pieces replace: pipes with foam, coil, clips, boot with cable and sleeve, foam and plates in the wall holes, nuts
MEANT = {"boot": ("CLI-HPM-4261", "CLI-HPM-4298", "CLI-HPM-4250", "CLI-HPM-4251"), "ring": ("CLI-HPM-4261",), "floor angle": ("GRW-SUN-3153",), "rooms": ("CLI-HPM-4291",), "garden from coil": ("CLI-HPM-4291",)}      # the pipe inside the boot, its clips; pipes end inside the valves' cover


def pieces():
    y, b = Q.CHANGE["ways"], C.block; out = []; r = {-1: 6.35 / 2 + 9, 1: 9.52 / 2 + 9}
    for w, q in y.items():
        for n, kind in ((-1, "liquid"), (1, "gas")):
            if w == "coil":
                (cy, cz), x = q["middle"], q["x"]; R = q["radius"] + 14 * n; far = cy - q["straight"]; k = 4; turn = lambda i: (math.cos(-math.pi / 2 * i / k), math.sin(-math.pi / 2 * i / k))
                p = [(x[0], cy + R * a, cz + R * b_) for a, b_ in map(turn, range(k + 1))] + [(x[0] + (x[1] - x[0]) * i / k / 2, far + R * a, cz + R * b_) for i in range(2 * k + 1) for a, b_ in [turn(i + k)]] + [(x[1], cy, cz + R)]
                out += [(f"coil {kind} {i}", C.rod(s, t, r[n])) for i, (s, t) in enumerate(zip(p, p[1:]))]
                continue
            p = [(px, py + n * 14 * v, pz + n * 14 * u) for (px, py, pz), (v, u) in zip(q["points"], q["beside"])]
            out += [(f"{w} {kind} {i}", C.rod(s, t, r[n])) for i, (s, t) in enumerate(zip(p, p[1:]))]
    d = Q.CHANGE["boot"]; bx, by = Q.OUTDOOR["tray"]["spout"]["upper"]; h = Q.OUTDOOR["boot"]["side"] / 2; f = Q.CHANGE["floor_gap"]
    for name, up in (("boot", 0), ("boot raised", 20)): out.append((name, b(bx - h, bx + h, by - h, by + h, d["z"][0] + up, d["z"][1] + up) - C.rod((bx, by, 200), (bx, by, 1000), 16.1)))
    out += [("sleeve", C.rod((bx, by, d["sleeve"]["from"]), (bx, by, d["z"][0]), 17.5)), ("ring", b(bx - h, bx + h, by - h, by + h, *d["ring"]["z"])), ("floor angle", b(*f["x"], *f["y"], 2, f["z"][1]))]
    return out


def itself(own):
    """Each pair against itself: every two pieces that are no neighbours on the same pipe."""
    order = [n for n, _ in own]; bad = []
    for pair, ways in (("rooms", ("rooms",)), ("garden", ("garden to coil", "coil", "garden from coil"))):
        line = {k: [i for w in ways for i, n in enumerate(order) if n.startswith(f"{w} {k}")] for k in ("liquid", "gas")}; at = [(k, j, i) for k, v in line.items() for j, i in enumerate(v)]
        for a, (k, j, i) in enumerate(at):
            for m, l, o in at[a + 1:]:
                if k == m and abs(j - l) < 2: continue
                v = C.shared(own[i][1], own[o][1]) if C.near(own[i][1].bounding_box(optimal=False), own[o][1].bounding_box(optimal=False)) else 0
                if v > 1: bad.append((order[i], order[o], round(v)))
    return bad


def main():
    house = [(f"{q.number[5:17]} {q.description}", C.Pos(-C.OFF[0], -C.OFF[1], -C.OFF[2]) * (at * q.shape)) for q in C.house_detail.model(C.spec.load()).parts for at in q.at or [] if at is not None and not q.number[5:17].startswith(OUT)]
    own = pieces(); garden = [(n, s) for n, s in G.pieces() if not n.startswith(("rim front", "floor tray, rim front"))]; box = {}; B = lambda s: box.setdefault(id(s), s.bounding_box(optimal=False)); hits, meant = itself(own), []; print("each pair of pipes against itself:", len(hits), "overlaps", flush=True)
    pipe = lambda n: n.startswith(("rooms", "garden", "coil")); group = lambda n: "rooms" if n.startswith("rooms") else "garden"
    pairs = [(a, z) for a in own for z in house + garden] + [(a, z) for i, a in enumerate(own) for z in own[i + 1:] if pipe(a[0]) != pipe(z[0]) or pipe(a[0]) and group(a[0]) != group(z[0])]
    todo = [((n, s), (m, t)) for (n, s), (m, t) in pairs if C.near(B(s), B(t))]; print(len(todo), "pairs near each other", flush=True)
    for (n, s), (m, t) in todo:
        t0 = time.time(); v = C.shared(s, t)
        if time.time() - t0 > 10: print("slow:", n, m[:60], round(time.time() - t0), "s", flush=True)
        if v > 1: (meant if any(n.startswith(k) and m.startswith(w) for k, ws in MEANT.items() for w in ws) or {n, m} <= {"boot", "boot raised", "sleeve", "ring"} else hits).append((n, m[:70], round(v)))
    print(len(house), "parts of the house,", len(garden), "of the garden's new pieces,", len(own), "of ours; on purpose:", len(meant)); [print("   ", *h, "mm3") for h in meant]
    print("RESULT:", "FAIL" if hits else "PASS", len(hits), "overlaps"); [print("   ", *h, "mm3") for h in hits]; return bool(hits)


if __name__ == "__main__": sys.exit(main())
