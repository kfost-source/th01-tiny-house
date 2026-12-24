# SPDX-License-Identifier: GPL-3.0-or-later
"""Equipment, furniture and panels as separate parts beside each other, ready to be placed later. Positions mean nothing.

Sizes and weights come from cad/route/equipment.yaml and the files it names. Most parts are outlines (L1) that reserve space.
Own axes of every part: origin at its low corner toward the truck and the sun side, X to the rear, Y to the far side, Z up.
"""
import yaml
from build123d import Align, Box, Location, Pos
from spec import HERE, ROOT, Model, Part
MIN = (Align.MIN,) * 3; GAP = 300; ROW = 9000
read = lambda f: yaml.safe_load((ROOT / f).read_text(encoding="utf-8"))
E = yaml.safe_load((HERE / "equipment.yaml").read_text(encoding="utf-8"))


def extent(name, lay=None):
    """Length, width, height of a box of the layout file."""
    lay = lay or read("layout/layouts.yaml"); b = lay["bath"][name[5:]] if name.startswith("bath/") else lay["plans"][E["plan"]]["boxes"][name]
    b = b["box"]; return [round(b[i + 1] - b[i], 3) for i in (0, 2, 4)]


def model(p, long=0.0):
    lay = read("layout/layouts.yaml"); parts, cur = [], [0.0, 0.0, 0.0]             # x, y, deepest item of the row

    def spot(l, w):
        if cur[0] and cur[0] + l > ROW: cur[:] = [0.0, cur[1] + cur[2] + GAP, 0.0]
        at = (cur[0], cur[1]); cur[0] += l + GAP; cur[2] = max(cur[2], w); return at

    def add(n, name, size, at, finish, points=None, shape=None, **k):
        s = shape or Box(*size, align=MIN)
        parts.append(Part(n, name, s, finish, [Location(a) for a in at], points=points or {"origin corner": (0, 0, 0), "far top corner": tuple(size)}, **k))

    for q in E["parts"]:
        size = q["size"][:] if "size" in q else extent(q["box"], lay); size[0] += long * (q is E["parts"][0]); x, y = spot(*size[:2])
        k = dict(material=q["material"], fidelity="L2") if "material" in q else dict(mass=q["kg"], mass_label=q["label"], fidelity="L1")
        add(q["n"], q["name"], size, [(x, y, 0)], q.get("finish") or f"FIN-SPACE-{q['look']}", **k)
    # battery box with walls and the six packs in it, two high and three long, the room for plugs at the rear end
    b = E["built"]["battery"]; size = extent(b["box"], lay); t = lay["plans"][E["plan"]]["boxes"][b["box"]]["wall"]; pl, pw, ph = lay["pack"]["size"]; x, y = spot(*size[:2]); inner = [c - 2 * t for c in size]
    if pl * 3 + lay["pack"]["plug"] > inner[0] or pw > inner[1] or ph * 2 > inner[2]: raise SystemExit("the packs do not fit in the battery box")
    add(b["box_n"], "Battery box, closed, wall as one block of tray, foam and barrier", size, [(x, y, 0)], "FIN-SPACE-POWER", shape=Box(*size, align=MIN) - Pos(t, t, t) * Box(*inner, align=MIN), mass=b["box_kg"], mass_label="ASSUMED", fidelity="L1")
    add(b["pack_n"], "Battery pack 5.12 kWh, EG4 LifePower4 V2", [pl, pw, ph], [(x + t + i * pl, y + t + (inner[1] - pw) / 2, t + j * ph) for j in (0, 1) for i in (0, 1, 2)], "FIN-SPACE-POWER", mass=b["pack_kg"], mass_label="SOURCED", fidelity="L1", supplier="EG4")
    # bed: the boards take what the mattress leaves of the bed's height
    b = E["built"]["bed"]; size = extent(b["box"], lay); m = b["mattress"]; h = size[2] - m[2]; x, y = spot(*size[:2])
    add(b["boards_n"], "Bed boards", [size[0], size[1], h], [(x, y, 0)], "FIN-BOARD-WHITE", material="honeycomb_board")
    add(b["mattress_n"], "Mattress", m, [(x, y + (size[1] - m[1]) / 2, h)], "FIN-MATTRESS", material="cushion_foam")
    # inverters: the electrical file gives width, height, depth; width is laid along the house here
    b = E["built"]["inverters"]; el = read(b["from"]); w, h, d = el["locker"]["inverter"]; at = [(*spot(w, d), 0) for _ in range(el["inverter"]["count"])]
    add(b["n"], "Inverter/charger 48 V, 3 kVA, 120 V", [w, d, h], at, "FIN-SPACE-POWER", mass=el["inverter"]["kg"], mass_label="SOURCED", fidelity="L1", supplier="Victron")
    # ground panels on edge as they stand in the aisle on the road
    b = E["built"]["ground_panels"]; l, w, h = lay[b["stack"]]; x, y = spot(l, w); one = w / b["count"]
    add(b["n"], "Ground solar panel 430 W with backing", [l, one, h], [(x, y + i * one, 0) for i in range(b["count"])], "FIN-SPACE-POWER", mass=b["kg"], mass_label="ASSUMED", fidelity="L1")
    return Model("equipment", parts)
