# SPDX-License-Identifier: CERN-OHL-S-2.0 OR GPL-3.0-or-later
"""Loose parts that got a published size later, beside each other. Positions mean nothing. Sizes, weights and every guess: cad/route/devices.yaml.

Own axes of every part: origin at its low corner toward the truck and the sun side, X to the rear, Y to the far side, Z up.
"""
import yaml
from build123d import Align, Box, Cylinder, Location, Pos
from spec import HERE, Model, Part
from models import equipment
MIN = (Align.MIN,) * 3; FLAT = (Align.CENTER, Align.CENTER, Align.MIN); GAP, ROW = 300, 9000
D = yaml.safe_load((HERE / "devices.yaml").read_text(encoding="utf-8"))


def trough(q):
    l, w, h, t = q["length"], q["width"], q["depth"], q["wall"]; s = Box(l, w, h, align=MIN) - Pos(t, t, t) * Box(l - 2 * t, w - 2 * t, h, align=MIN)
    for i in range(q["holes"]): s = s - Pos((i + .5) * l / q["holes"], w / 2, -1) * Cylinder(q["hole"] / 2, t + 2, align=FLAT)
    return s, [l, w, h]


def anchor(q):
    r = q["helix"] / 2; a, b, c = q["head"]; s = Pos(r, r, 0) * Cylinder(q["rod"] / 2, q["length"] - c, align=FLAT) + Pos(r - a / 2, r - b / 2, q["length"] - c) * Box(a, b, c, align=MIN)
    for z in (q["first"], q["first"] + q["pitch"]): s = s + Pos(r, r, z) * Cylinder(r, q["plate"], align=FLAT)
    return s, [2 * r, 2 * r, q["length"]]


def shells(size, layers):
    """Closed boxes one inside the other: [(name, solid)], and the size left inside."""
    out, t = [], 0.0; hollow = lambda e: Pos(e, e, e) * Box(*[c - 2 * e for c in size], align=MIN)
    for n, d in layers: out.append((n, hollow(t) - hollow(t + d))); t += d
    return out, t, [c - 2 * t for c in size]


def model(p):
    parts, cur = [], [0.0, 0.0, 0.0]

    def spot(l, w):
        if cur[0] and cur[0] + l > ROW: cur[:] = [0.0, cur[1] + cur[2] + GAP, 0.0]
        at = (cur[0], cur[1]); cur[0] += l + GAP; cur[2] = max(cur[2], w); return at

    def add(n, name, s, at, look, **k): parts.append(Part(n, name, s, k.pop("finish", f"FIN-SPACE-{look}"), [Location(a) for a in at], fidelity=k.pop("fidelity", "L1"), **k))
    for q in D["parts"]:
        l, w, h = q["size"]; s = Pos(l / 2, w / 2, 0) * Cylinder(l / 2, h, align=FLAT) if q.get("shape") == "round" else Box(l, w, h, align=MIN)
        add(q["n"], q["name"], s, [(*spot(l, w), 0) for _ in range(q.get("copies", 1))], q["look"], mass=q["kg"], mass_label=q["label"])
    for k, f in (("trough", trough), ("anchor", anchor)):
        q = D["built"][k]; s, (l, w, _) = f(q); add(q["n"], q["name"], s, [(*spot(l, w), 0) for _ in range(q["copies"])], q["look"], mass=q["kg"], mass_label=q["label"])
    q = D["built"]["battery"]; size = equipment.blocks()["battery box"]["size"]; layers, t, inner = shells(size, [(n, q[n]) for n in ("tray", "foam", "barrier")]); plug = equipment.read("interior/concepts.yaml")["pack"]["plug"]; pl, pw, ph = q["pack"]
    if pl * 3 + plug > inner[0] or pw > inner[1] or ph * 2 > inner[2]: raise SystemExit("the packs do not fit in the battery box")
    x, y = spot(*size[:2])
    for i, (n, s) in enumerate(layers): add(f"{q['n']}-{101 + i:04}-A", f"Battery box, {n} {q[n]} mm", s, [(x, y, 0)], q["look"], **(dict(material="core", finish="FIN-CORE-RAW") if n == "foam" else dict(mass=q["kg"][n], mass_label="CALCULATED" if n == "tray" else "ASSUMED")), **({"points": {"corner": (q["tray"],) * 3}, "fidelity": "L2"} if n == "foam" else {}))
    add(f"{q['n']}-0104-A", "Battery pack 5.12 kWh, 483 mm wide", Box(pl, pw, ph, align=MIN), [(x + t + i * pl, y + t + (inner[1] - pw) / 2, t + j * ph) for j in (0, 1) for i in (0, 1, 2)], q["look"], mass=45.2, mass_label="SOURCED")
    return Model("devices", parts)
