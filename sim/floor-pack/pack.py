# SPDX-License-Identifier: GPL-3.0-or-later
"""Finished flat batteries in the floor, like an electric car: which fit between the rails, what the whole weighs, what it does to the balance.
  python sim/floor-pack/pack.py      CALCULATED by hand formulas from pack.yaml. No test, no finite elements."""
import math
from pathlib import Path
import yaml
B = yaml.safe_load((Path(__file__).parent / "pack.yaml").read_text(encoding="utf-8"))
F, H, C = B["frame"], B["house"], B["case"]; G = 9.81


def packs(name): return 2 * B["packs"][name]["n"] * B["packs"][name].get("layers", 1)


def width(): return 2 * (F["rail_web"] - F["rail_free"])


def between_tubes():
    mid = F["axle"] - F["pin_to_room"] - F["tube_ahead"]; half = F["axle_apart"] / 2 - F["tube"]["size"] / 2 - B["clear"]; return mid - half, mid + half


def tray(name):
    """Outside of one half's tray: long side, short side, height, mm."""
    p = B["packs"][name]; a, b, h = p["size"]
    if p.get("open"): (u, v) = B["open_frame"]["inside"]; return u + 2 * C["ends"], v, h + C["over"] + B["open_frame"]["under"]
    row = p["n"] * b + (p["n"] - 1) * C["between"]
    return tuple(sorted((a + 2 * C["ends"], row + 2 * C["sides"]), reverse=True)) + (h * p.get("layers", 1) + C["over"] + B["stack"]["below"][0][1],)


def body(name): a, b, h = tray(name); return a, b + 2 * B["air"] + 2 * B["arms"]["wide"], h      # room of one half: a cross tube and moving air ahead of it and behind it


def layouts(name):
    """Does it fit: both halves ahead of the axles, both between the tubes, one between and one behind. Long side across the house in the split."""
    long, short, _ = body(name); f0, f1 = B["bays"]["front"]; t0, t1 = between_tubes(); (m, r), two = B["places"]["split"].values(), 2 * short + 40
    return {"both ahead of the axles": min(long, two) <= f1 - f0 and max(long, two) <= width(), "both between the tubes": long <= t1 - t0 and two <= width() or two <= t1 - t0 and long <= width(),
            "one between, one behind": short <= min(m[1] - m[0], r[1] - r[0]) and F["rail_mid_y"] + long / 2 + B["rear_strip"] <= F["rail_mid_y"] + width() / 2}


def air_left(name):
    """Air ahead of the battery and behind it in the tighter bay, mm."""
    return (min(b - a for a, b in B["places"]["split"].values()) - tray(name)[1]) / 2 - B["arms"]["wide"]


def starts():
    """Front edge of each half's room."""
    return [a for a, _ in B["places"]["split"].values()]


def middles(name, layout):
    long, short, _ = body(name); f1 = B["bays"]["front"][1]
    if layout == "both ahead of the axles": return [f1 - (long if 2 * short + 40 <= width() else 2 * short + 40) / 2] * 2
    if layout == "both between the tubes": return [sum(between_tubes()) / 2] * 2
    return [a + short / 2 for a in starts()]


def lowest(name):
    """Lowest point of the guard above the road, mm."""
    s = B["stack"]; return F["floor_underside"] - sum(q[1] for q in s["above"] + s["below"]) - (B["open_frame"]["under"] - s["below"][0][1] if B["packs"][name].get("open") else 0) - B["packs"][name]["size"][2] * B["packs"][name].get("layers", 1) + B["packs"][name].get("higher", 0)


def crash(name):
    """Half behind the wheels, mm: from the battery itself to the body's rear face and to the back of the guard bar."""
    a = B["places"]["split"]["one behind the wheels"][0]; long, short, _ = body(name); end = a + short; cell = end - (short - tray(name)[1]) / 2 - ((tray(name)[1] - B["packs"][name]["size"][1]) / 2 if B["packs"][name].get("open") else C["sides"]); bar = B["duct"]["guard_bar_rear"]
    return {"battery to body": F["body_rear"] - cell, "battery to bar": bar - cell, "rear tube to bar": bar - end}


def ducts(starts):
    """Length of each pipe, weight of both, gaps to what they pass under the floor, height of their end. mm, kg."""
    d = B["duct"]; r = d["pipe"]["outside"]; top = d["panel_top"] + d["end_above_panels"]; (ya, yb), (ua, ub), (xa, xb), yr = d["leave_y"], d["under_bar_y"], d["rise"]["x"], d["rise"]["y"]
    one = [xa - starts[0] + d["pass_y"] - ya + d["pass_y"] - yr + top - d["run_z"], xb - starts[1] + yb - yr + top - d["run_z"]]
    skin = lambda w: math.pi * (r - w) * w * d["pipe"]["rho"] / 1e6; t = d["things"]; up, low = d["run_z"] + r / 2, d["run_z"] - r / 2; gaps = {k: (low - v if k == "axle tubes top" else v - up) for k, v in t.items()}
    gaps |= {"arms underside": B["arms"]["z"] - B["arms"]["high"] / 2 - up, "rear guard bar, behind it": xb - r / 2 - d["jacket"]["t"] - d["guard_bar_rear"], "sun-side rail": ub - r / 2 - (F["rail_mid_y"] - F["rail_web"] + F["rail_free"])}
    return {"mm": one, "kg": (skin(d["pipe"]["wall"]) * 2 * (top - d["run_z"]) + skin(d["pipe"]["low_wall"]) * (sum(one) - 2 * (top - d["run_z"]))) / 1000 + d["brackets_kg"], "gaps": gaps, "end": top, "jacket_kg": 2 * (d["jacket"]["up_to"] - d["run_z"]) / 1000 * (math.pi * ((r / 2 + d["jacket"]["t"]) ** 2 - r * r / 4) * d["jacket"]["rho"] * 1e-6 + d["jacket"]["foil_kg_m"])}


def jacket_outside(gas, air=35):
    """Outside of the jacket in steady heat with the pipe as hot as the gas, degrees C."""
    j = B["duct"]["jacket"]; a = B["duct"]["pipe"]["outside"] / 2000; b = a + j["t"] / 1000; inner, outer = math.log(b / a) / 2 / math.pi / j["k"], 1 / (2 * math.pi * b * j["h"]); return air + (gas - air) * outer / (inner + outer)


def pipe_to_openings(at=None):
    """Shortest way in plan from the jackets to each door and window, mm."""
    d = B["duct"]; r = d["pipe"]["outside"] / 2 + d["jacket"]["t"]; pts = at or [(x, d["rise"]["y"]) for x in d["rise"]["x"]]; near = lambda v, a, b: max(min(a, b) - v, 0, v - max(a, b))
    return {k: min(math.hypot(near(x, p[0], q[0]), near(y, p[1], q[1])) for x, y in pts) - r for k, (p, q) in B["openings"].items()}


def cable_kg(): c = B["cable"]; return 2 * sum(c["way"]) / 1000 * c["kg_m"]


def rail_loads(name, missing=0):
    """What one arm gives to the rail web, kN: along the road, up and down, and across the road, where the two arms of one end carry all."""
    l, w = B["loads"], hung(name) * G / 1000 * (2 if missing else 1); return {"along": w * l["along_g"] / 4, "up": w * l["up_g"] / 4, "across": w * l["side_g"] / 2}


def arms(name, kg, missing=0):
    """A half on two tubes from rail web to rail web, hinged at both ends and loaded where the frame's ends join them. One end missing: three ends stay, the two on the diagonal carry half each. Pitching from the tubes' height over the battery's middle is added to the up load."""
    q, l = B["arms"], B["loads"]; h, w, t = q["high"], q["wide"], q["wall"]; span = 2 * F["rail_web"]; reach = (span - tray(name)[0]) / 2
    iu, iw = (w * h ** 3 - (w - 2 * t) * (h - 2 * t) ** 3) / 12, (h * w ** 3 - (h - 2 * t) * (w - 2 * t) ** 3) / 12; share = 2 if missing else 1; W = kg * G / 4 * share
    top = F["floor_underside"] - sum(v for _, v in B["stack"]["above"]); drop = q["z"] - (top - B["packs"][name]["size"][2] * B["packs"][name].get("layers", 1) / 2); pitch = kg * G * l["along_g"] * drop / (body(name)[1] - w) / 2 * share
    f = lambda i: math.sqrt(1000 * G / (kg * G / 4 * reach ** 2 * (3 * span - 4 * reach) / 6 / q["E"] / i)) / 2 / math.pi
    along, tip = W * l["along_g"] * reach * w / 2 / iw, pitch * reach * h / 2 / iu
    return {"reach": reach, "along": along + tip, "up": W * l["up_g"] * reach * h / 2 / iu, "hertz along": f(iw), "hertz up": f(iu), "kg both halves": 2 * q["n"] * (span * 2 * t * (h + w - 2 * t) * q["rho"] * 1e-9 + 2 * q["plates_kg"])}


def tray_floor(across):
    q = B["tray_ribs"]; p = q["kpa"] / 1000; return {"sheet": p * q["pitch"] ** 2 / 2 / q["t"] ** 2, "rib": p * q["pitch"] * across ** 2 / 8 / (q["wide"] * q["high"] ** 2 / 6)}


def lid(across):
    q, p = B["lid"], B["loads"]["lid_kpa"] / 1000; return {"sheet": p * q["rib_pitch"] ** 2 / 2 / q["t"] ** 2, "rib": p * q["rib_pitch"] * across ** 2 / 8 / q["rib_z_mm3"]}


def closed(name, layout):
    """Both halves with everything, kg. All parts but the packs ASSUMED."""
    p = B["packs"][name]; long, short, h = tray(name); plate = 2 * long * short * 1e-6; side = 2 * 2 * (long + short) * h * 1e-6; split = layout == "one between, one behind"; f = B["fire_floor"]; along = (short if split else long) if p["n"] == 1 or split else long
    mid = middles(name, layout); q = B["lid"]
    return {"batteries": packs(name) * p["kg"], "trays: stainless steel, 1.2 mm": (plate + side) * B["tray_steel"]["t"] * B["tray_steel"]["rho"] / 1000, "steel lids, 1 mm": plate * 7.85 * 1.1, "ribs on the lids": 2 * round(long / q["rib_pitch"]) * short / 1000 * q["rib_kg_m"],
            "contactors, control boxes and measuring in the power bay": 1. * B["power"]["boxes"].get(name, B["power"]["contactors"]), "fuses, clamps and service plugs at the batteries": 1. * B["power"]["clamps"], "heater pads": 1. * B["power"]["pads"], "second mouths with membranes, flanges, seals": 4., "cross tubes from rail to rail": arms(name, 1)["kg both halves"], "angles on the rail webs": B["rail_angles"], "pad plates, second holds, steel angles, post heads": 1. * B["hanging_review"], "ribs under the tray floors": B["tray_ribs"]["kg"],
            "fire floor over both bays and between them": f["wide"] * sum(f["bays"]) * 1e-6 * f["kg_m2"] + f["edges"]["kg"] + f["hold_down"], "gas pipes to above the roof": ducts([m + along / 2 + B["air"] for m in mid])["kg"],
            "gas filters": B["filter_kg"], "jackets on the gas pipes": ducts([0, 0])["jacket_kg"], "cables straight up into the power bay": cable_kg()} | B["road"]["kg"]


def weight(name, layout):
    """Both halves with everything, kg. A battery marked open hangs in an open frame instead of a closed tray."""
    w = closed(name, layout)
    if B["packs"][name].get("open"):
        for k in [k for k in w if k.startswith(("trays", "steel lids", "ribs"))]: del w[k]
        w["open steel frames"] = 2. * B["open_frame"]["kg"]
    return w


GROUPS = {"batteries": ["batteries"], "hanging: cross tubes, rail angles, frames": ["cross tubes", "angles", "pad plates", "open steel", "trays", "steel lids", "ribs"], "guard with its hangers": ["guard", "posts"], "fire floor under the house": ["fire floor"], "fire shields on the rails": ["fire shields"],
          "gas pipes with second mouths": ["gas", "second"], "jackets on the pipes": ["jackets"], "cables, fuses, contactors": ["cables", "contactors", "fuses"], "heater pads": ["heater"], "warning in the cab": ["warning"]}


def grouped(name, layout):
    """The same weight in ten lines, kg."""
    w = weight(name, layout); return {g: sum(v for k, v in w.items() if k.startswith(tuple(q))) for g, q in GROUPS.items()}


def hung(name):
    """What hangs on the cross tubes of one half, guard and posts too, kg."""
    w = weight(name, "one between, one behind"); return sum(w[k] for k in w if not k.startswith(("jackets", "contactors", "cross tubes", "angles", "pad plates", "fire", "fuses", "warning", "gas", "cables"))) / 2


def balance(kg, xs, z=520):
    """House weight, hitch share with the axles where they are, height of the centre of mass."""
    o, ax = H["old"], F["axle"] - F["pin_to_room"]; m = H["kg"] + kg - o["kg"]; x = (H["kg"] * H["cg_x"] - o["kg"] * o["x"] + kg * sum(xs) / len(xs)) / m
    return m, (ax - x) / F["axle"], (H["kg"] * H["cg_z"] - o["kg"] * o["z"] + kg * z) / m


def centre(name, layout):
    """Middle of all battery parts along the house, room x."""
    w, m = weight(name, layout), sum(middles(name, layout)) / 2; at = lambda k: next((x for q, x in B["parts_x"].items() if k.startswith(q)), m); return sum(v * at(k) for k, v in w.items()) / sum(w.values())


def poison(name): e = 3.2 * B["packs"][name]["cell_ah"] / 1000; return [e * g for g in B["gas"]["hf_g_kwh"]]


def report():
    out = [f"clear between the rails {width():.0f} mm; between the axle tubes x {between_tubes()[0]:.0f} to {between_tubes()[1]:.0f}"]
    for n, p in B["packs"].items():
        t = tray(n); lo, hi = poison(n); out += ["", f"{n}: {packs(n)} packs, {packs(n) * p['kwh']:.1f} kWh, {packs(n) * p['kg']:.0f} kg; tray of one half {t[0]} x {t[1]} x {t[2]:.0f} mm; lowest point {lowest(n):.0f} mm above the road; one cell {lo:.1f} to {hi:.1f} g hydrogen fluoride"]
        for l, ok in layouts(n).items():
            if ok: w = sum(weight(n, l).values()); m, s, z = balance(w, [centre(n, l)]); out.append(f"  {l}: fits; {w:.0f} kg; house {m:.0f}, {m - H['cap']:+.0f} against the cap; hitch {s:.1%}; mass {z:.0f} high")
            else: out.append(f"  {l}: does not fit" + (f"; {air_left(n):.0f} mm of air ahead and behind instead of {B['air']}" if l == "one between, one behind" and tray(n)[0] + 200 < width() else ""))
    n, l = "RoyPow MBmax14.3H", "one between, one behind"; long, short, _ = tray(n); mid = middles(n, l); d, c = ducts([m + short / 2 + B["air"] for m in mid]), lid(short); out += ["", f"{n}, {l}:"] + [f"  {k}: {v:.1f}" for k, v in weight(n, l).items()]
    out += [f"  pipes {d['mm'][0]:.0f} and {d['mm'][1]:.0f} mm, end {d['end']} above the road; gaps " + ", ".join(f"{k} {v:.0f}" for k, v in d["gaps"].items())]
    out.append("  gas pipes to the nearest door or window, mm: " + ", ".join(f"{k} {v:.0f}" for k, v in pipe_to_openings().items())); out.append(f"  jacket outside at gas of 300 and 500 degrees C: {jacket_outside(300):.0f} and {jacket_outside(500):.0f} degrees C")
    out.append("  crash room behind the rear half, mm: " + ", ".join(f"{k} {v:.0f}" for k, v in crash(n).items()))
    out += ["  the same with others, kg: " + ", ".join(f"{k} {sum(weight(k, l).values()):.0f}" for k in ("EPT 48 V", "MG RS230", "Expion360 Edge")) + "; Expion360 in a closed tray"]
    for k in (n, "EPT 48 V", "MG RS230", "Expion360 Edge"):
        kg = hung(k)
        for miss in (0, 1): q = arms(k, kg, miss); out.append(f"  cross tubes, {k}, a half of {kg:.0f} kg, {'one end missing' if miss else 'all ends'}: along the road {q['along']:.0f}, up and down {q['up']:.0f} of {B['arms']['yield']} N/mm2; {q['hertz along']:.0f} and {q['hertz up']:.0f} Hz of {B['loads']['hertz']}")
    for k in ("EPT 48 V", "RoyPow MBmax14.3H", "Expion360 Edge"): a, b = rail_loads(k), rail_loads(k, 1); out.append(f"  one tube end on the rail, {k}, all ends / one missing, kN: " + ", ".join(f"{q} {a[q]:.1f} / {b[q]:.1f}" for q in a))
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    t = report(); (Path(__file__).parent / "results.txt").write_text(t, encoding="utf-8", newline="\n"); print(t)
