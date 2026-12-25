# SPDX-License-Identifier: GPL-3.0-or-later
"""Battery in the floor like an electric car: what fits between the rails, what it weighs, what it does to the balance.
  python sim/floor-pack/pack.py      CALCULATED by hand formulas from pack.yaml. No test, no finite elements."""
import math
from pathlib import Path
import yaml
B = yaml.safe_load((Path(__file__).parent / "pack.yaml").read_text(encoding="utf-8"))
F, P, H = B["frame"], B["pack"], B["house"]


def places():
    """Free length and width of each place, room x from - to."""
    mid = F["axle"] - F["pin_to_room"] - F["tube_ahead"]; half = F["axle_apart"] / 2 - F["tube"]["size"] / 2 - B["clear"]
    return {"ahead of the axles": tuple(B["bays"]["front"]), "between the axle tubes": (mid - half, mid + half), "behind the wheels": tuple(B["bays"]["rear"])}


def width(): return 2 * (F["rail_web"] - F["rail_free"])


def strings(cell):
    c = B["cells"][cell]; n = math.ceil(P["target_kwh"] / 2 / (P["series"] * 3.2 * c["ah"] / 1000) - 1e-9); return n, n * P["series"], 2 * n * P["series"] * 3.2 * c["ah"] / 1000


def half_case(cell, length):
    """Outer width across the house of one half that is `length` long, mm, or None."""
    c = B["cells"][cell]; w = P["wall"]["skin"] + P["wall"]["foam"]; L = length - 2 * w; n, count, _ = strings(cell)
    if c["kind"] == "block": return None
    pitch = c["d"] + P["web"][cell]; per = int((L - c["d"] - pitch / 2) // pitch + 1); rows = math.ceil(count / per)      # staggered rows across the house
    return dict(per_row=per, rows=rows, cells=count, across=(rows - 1) * pitch * math.sqrt(3) / 2 + c["d"] + 2 * w + P["bus_bay"], pitch=pitch)


def weight(cell, length, across):
    """Both halves with everything, kg."""
    c = B["cells"][cell]; n, count, kwh = strings(cell); L, W, h = length / 1000, across / 1000, .25; plate = L * W; side = 2 * (L + W) * h; bed = plate * .75
    web = max(0, plate - count * math.pi * (c["d"] / 2000) ** 2 - P["bus_bay"] / 1000 * L) * c["h"] / 1000
    one = {"cells": count * c["kg"], "fire-stopping foam between them, 300 kg/m3": web * 300, "holders, current plates, a fuse wire for each cell": count * .022, "metal floor with cooling channels, 7 kg/m2": bed * 7, "case: aluminium floor and sides, 2.5 mm": (plate + side) * 2.5 * 2.7,
           "steel lid with gas space, 1 mm": plate * 7.85 * 1.15, "board against flame under the lid, 10 mm": plate * 2.5, "foam against frost": (plate + side) * .03 * 40, "contactors, fuse, battery computer": 6., "relief disc, duct flange, seals": 2.}
    both = {k: 2 * v for k, v in one.items()}
    return both | {"two cross beams and eight mounts to the rails": 20., "guard plate against stones and grounding, 4 mm aluminium": plate * 2 * 4 * 2.7 + 3, "fire floor of the house above, 1.45 m wide": 1.45 * (L + .1) * 15.5, "gas duct to above the roof": 14., "cables to the inverters": 9., "liquid and pump": 4.}


def module_fit(name):
    """Two modules side by side, long side along the road, each in its own sealed tray: length, width, axle spacing that lets them hang between the tubes."""
    m, c = B["modules"][name]["size"], B["module_case"]; L = m[0] + 2 * c["ends"]
    return L, 2 * (m[1] + c["side"] + c["gap"]) + P["gap_halves"], L + F["tube"]["size"] + 2 * B["clear"]


def module_weight(name):
    m = B["modules"][name]; L, W, _ = module_fit(name); plate = L * W * 1e-6; side = 2 * (2 * L + W) * .27e-3
    return {"two modules": 2 * m["kg"], "trays: aluminium floor and sides, 2.5 mm": (plate + side) * 2.5 * 2.7, "steel lid with gas space, 1 mm": plate * 7.85 * 1.15, "board against flame under the lid, 10 mm": plate * 2.5, "foam against frost": (plate + side) * .02 * 40,
            "contactors, fuse, pre-charge, beyond the module's own": 10., "relief disc, duct flange, seals": 4., "two cross beams and eight mounts to the rails": 20., "guard plate against stones and grounding, 4 mm aluminium": plate * 4 * 2.7 + 3,
            "fire floor of the house above, 1.45 m wide": 1.45 * (L / 1000 + .1) * 15.5, "gas ducts to above the roof, two": 14., "cables to the inverters": 9., "liquid and pump": 4.}


def balance(kg, x, z):
    """House weight, hitch share with the axles where they are, height of the centre of mass."""
    o = H["old"]; ax = F["axle"]; g = (1 - H["hitch"]) * ax * H["kg"]; m = H["kg"] + kg - o["kg"]; cg = (g - o["kg"] * (o["x"] + F["pin_to_room"]) + kg * (x + F["pin_to_room"])) / m
    return m, 1 - cg / ax, (H["kg"] * H["cg_z"] - o["kg"] * o["z"] + kg * z) / m


def poison(cell): e = 3.2 * B["cells"][cell]["ah"] / 1000; return [e * g for g in B["gas"]["hf_g_kwh"]]


if __name__ == "__main__":
    print(f"clear width between the rails {width():.0f} mm, height {F['rail_z'][0]} to {F['floor_underside']}")
    for n, (a, b) in places().items(): print(f"{n}: x {a:.0f} to {b:.0f}, {b - a:.0f} mm")
    for name in B["modules"]:
        L, W, gap = module_fit(name); w = module_weight(name); s = sum(w.values()); print(f"\n{name}: two in trays {L:.0f} along the road x {W:.0f} of {width():.0f}; between the tubes needs axles {gap:.0f} apart, {F['axle_apart']} today; {s:.0f} kg, {2 * B['modules'][name]['kwh']:.1f} kWh")
        for n, (a, b) in places().items(): m, sh, z = balance(s, (a + b) / 2 if n != "ahead of the axles" else b - L / 2, 545); print(f"  {n}: {'fits' if L <= b - a else 'too long'}; house {m:.0f}, hitch {sh:.1%}, height of mass {z:.0f}")
        [print(f"    {k}: {v:.1f}") for k, v in w.items()]
    for cell in ("C33", "C40"):
        n, count, kwh = strings(cell); lo, hi = poison(cell); print(f"\n{cell}: 2 x 16S{n}P, {2 * count} cells, {kwh:.1f} kWh; one cell {lo:.1f} to {hi:.1f} g hydrogen fluoride, about {B['gas']['litres_per_ah'] * B['cells'][cell]['ah']:.0f} L gas")
        for name, (a, b) in places().items():
            q = half_case(cell, min(b - a, 960)); tot = 2 * q["across"] + P["gap_halves"]; w = weight(cell, min(b - a, 960), q["across"]); s = sum(w.values()); m, sh, z = balance(s, (a + b) / 2, 545)
            print(f"  {name}: {q['rows']} rows of {q['per_row']}, half {min(b-a,960):.0f} x {q['across']:.0f}, both {tot:.0f} of {width():.0f}{' FITS' if tot <= width() else ' TOO WIDE'}; {s:.0f} kg; house {m:.0f}, hitch {sh:.1%}, height of mass {z:.0f}")
        if cell == "C33": [print(f"    {k}: {v:.1f}") for k, v in weight(cell, 770, half_case(cell, 770)["across"]).items()]
