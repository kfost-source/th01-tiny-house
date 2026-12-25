# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Equipment, furniture and panels as separate parts beside each other, ready to be placed later. Positions mean nothing.

Sizes and weights come from cad/route/equipment.yaml and the files it names. Most parts are outlines (L1) that reserve space.
Own axes of every part: origin at its low corner toward the truck and the sun side, X to the rear, Y to the far side, Z up.
"""
import csv
import yaml
from build123d import Align, Box, Location, Pos
from spec import HERE, ROOT, Model, Part
MIN = (Align.MIN,) * 3; GAP = 300; ROW = 9000
read = lambda f: yaml.safe_load((ROOT / f).read_text(encoding="utf-8"))
E = read("cad/route/equipment.yaml")


def blocks():
    """{name: number, size along, across and up, kg} of the chosen interior."""
    with open(ROOT / "interior/cad_blocks.csv", encoding="utf-8", newline="") as h: rows = list(csv.DictReader(h))
    return {r["block"]: dict(n=r["part"], size=[float(r[a + "1"]) - float(r[a + "0"]) for a in "xyz"], kg=float(r["kg"])) for r in rows}


def model(p):
    B = blocks(); parts, cur = [], [0.0, 0.0, 0.0]             # x, y, deepest item of the row

    def spot(l, w):
        if cur[0] and cur[0] + l > ROW: cur[:] = [0.0, cur[1] + cur[2] + GAP, 0.0]
        at = (cur[0], cur[1]); cur[0] += l + GAP; cur[2] = max(cur[2], w); return at

    def add(n, name, size, at, finish, points=None, shape=None, **k):
        s = shape or Box(*size, align=MIN)
        parts.append(Part(n, name, s, finish, [Location(a) for a in at], points=points or {"origin corner": (0, 0, 0), "far top corner": tuple(size)}, **k))

    for q in E["parts"]:
        c = B[q["block"]]; size = q.get("size", c["size"])[:]; at = [(*spot(*size[:2]), 0) for _ in range(q.get("copies", 1))]
        k = dict(material=q["material"], fidelity="L2") if "material" in q else dict(mass=q.get("kg", c["kg"]), mass_label=q.get("label", "ASSUMED"), fidelity="L1")
        add(q.get("n", c["n"]), q["name"], size, at, q.get("finish") or f"FIN-SPACE-{q['look']}", **k)
    # battery box with walls and the six packs in it, two high and three long, the room for plugs at the rear end
    pack = read("interior/concepts.yaml")["pack"]; b = E["built"]["battery"]; c = B[b["box"]]; size, t = c["size"], pack["wall"]; pl, pw, ph = pack["size"]; x, y = spot(*size[:2]); inner = [z - 2 * t for z in size]
    if pl * 3 + pack["plug"] > inner[0] or pw > inner[1] or ph * 2 > inner[2]: raise SystemExit("the packs do not fit in the battery box")
    add(c["n"], "Battery box, closed, wall as one block of tray, foam and barrier", size, [(x, y, 0)], "FIN-SPACE-POWER", shape=Box(*size, align=MIN) - Pos(t, t, t) * Box(*inner, align=MIN), mass=b["box_kg"], mass_label="ASSUMED", fidelity="L1")
    add(b["pack_n"], "Battery pack 5.12 kWh, EG4 LifePower4 V2", [pl, pw, ph], [(x + t + i * pl, y + t + (inner[1] - pw) / 2, t + j * ph) for j in (0, 1) for i in (0, 1, 2)], "FIN-SPACE-POWER", mass=b["pack_kg"], mass_label="SOURCED", fidelity="L1", supplier="EG4")
    # inverters: the electrical file gives width, height, depth; width is laid along the house here
    b = E["built"]["inverters"]; el = read(b["from"]); w, h, d = el["locker"]["inverter"]; at = [(*spot(w, d), 0) for _ in range(el["inverter"]["count"])]
    add(b["n"], "Inverter/charger 48 V, 3 kVA, 120 V", [w, d, h], at, "FIN-SPACE-POWER", mass=el["inverter"]["kg"], mass_label="SOURCED", fidelity="L1", supplier="Victron")
    # ground panels on edge as they stand in the aisle on the road
    b = E["built"]["ground_panels"]; l, w, h = read("layout/layouts.yaml")["panel_stack"]; x, y = spot(l, w); one = w / b["count"]
    add(b["n"], "Ground solar panel 430 W with backing", [l, one, h], [(x, y + i * one, 0) for i in range(b["count"])], "FIN-SPACE-POWER", mass=b["kg"], mass_label="ASSUMED", fidelity="L1")
    return Model("equipment", parts)
