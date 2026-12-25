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
    p = B["packs"][name]; a, b, h = p["size"]; row = p["n"] * b + (p["n"] - 1) * C["between"]
    return tuple(sorted((a + 2 * C["ends"], row + 2 * C["sides"]), reverse=True)) + (h * p.get("layers", 1) + C["over"] + B["stack"]["below"][0][1],)


def body(name): a, b, h = tray(name); s = 2 * B["shield"]["t"]; return a + s, b + s, h


def layouts(name):
    """Does it fit: both halves ahead of the axles, both between the tubes, one between and one behind. Long side across the house in the split."""
    long, short, _ = body(name); f0, f1 = B["bays"]["front"]; t0, t1 = between_tubes(); (m, r), two = B["places"]["split"].values(), 2 * short + 40
    return {"both ahead of the axles": min(long, two) <= f1 - f0 and max(long, two) <= width(), "both between the tubes": long <= t1 - t0 and two <= width() or two <= t1 - t0 and long <= width(),
            "one between, one behind": short <= min(m[1] - m[0], r[1] - r[0]) and long + B["rear_strip"] <= width() and F["rail_mid_y"] - long / 2 >= B["keep_free"][1]}


def middles(name, layout):
    long, short, _ = body(name); f1 = B["bays"]["front"][1]
    if layout == "both ahead of the axles": return [f1 - (long if 2 * short + 40 <= width() else 2 * short + 40) / 2] * 2
    if layout == "both between the tubes": return [sum(between_tubes()) / 2] * 2
    return [a + short / 2 for a, _ in B["places"]["split"].values()]


def lowest(name):
    """Lowest point of the guard above the road, mm."""
    s = B["stack"]; return F["floor_underside"] - sum(q[1] for q in s["above"] + s["below"]) - B["packs"][name]["size"][2] * B["packs"][name].get("layers", 1)


def ducts(starts):
    """Length of each pipe, weight of both, gaps to what they pass under the floor, height of their end. mm, kg."""
    d = B["duct"]; r = d["pipe"]["outside"]; top = d["panel_top"] + d["end_above_panels"]; one = [d["rise"]["x"] - x + abs(y - q) + top - d["run_z"] for x, y, q in zip(starts, d["run_y"], d["rise"]["y"])]
    t = d["things"]; up, low = d["run_z"] + r / 2, d["run_z"] - r / 2
    return {"mm": one, "kg": sum(one) / 1000 * math.pi * (r - d["pipe"]["wall"]) * d["pipe"]["wall"] * d["pipe"]["rho"] / 1e6 + d["brackets_kg"], "gaps": {k: (low - v if k == "axle tubes top" else v - up) for k, v in t.items()}, "end": top}


def beams(kg):
    """Two tubes across that carry `kg`, at two points each. Stress in N/mm2, own frequency in Hz."""
    b, l = B["beams"], B["loads"]; h, w, t = b["high"], b["wide"], b["wall"]; span = width(); a = span / 2 - b["load_from_middle"]
    iu, iw = (w * h ** 3 - (w - 2 * t) * (h - 2 * t) ** 3) / 12, (h * w ** 3 - (h - 2 * t) * (w - 2 * t) ** 3) / 12; m = lambda n: n * G * kg / b["n"] / 2 * a
    k = 48 * b["E"] * iu / (a * (3 * span ** 2 - 4 * a ** 2)); area = 2 * t * (h + w - 2 * t)
    return {"up": m(l["up_g"]) * h / 2 / iu, "along": m(l["along_g"]) * w / 2 / iw, "hertz": math.sqrt(k * 1000 / (kg / b["n"])) / 2 / math.pi, "kg": b["n"] * span * area * b["rho"] * 1e-9 + b["brackets_kg"]}


def lid(across):
    q, p = B["lid"], B["loads"]["lid_kpa"] / 1000; return {"sheet": p * q["rib_pitch"] ** 2 / 2 / q["t"] ** 2, "rib": p * q["rib_pitch"] * across ** 2 / 8 / q["rib_z_mm3"]}


def weight(name, layout):
    """Both halves with everything, kg. All parts but the packs ASSUMED."""
    p = B["packs"][name]; long, short, h = tray(name); a, b, _ = body(name); plate = 2 * long * short * 1e-6; side = 2 * 2 * (long + short) * h * 1e-6; split = layout == "one between, one behind"; f = B["fire_floor"]; along = (short if split else long) if p["n"] == 1 or split else long
    mid = middles(name, layout); q = B["lid"]
    return {"batteries": packs(name) * p["kg"], "trays: aluminium floor and sides, 2.5 mm": (plate + side) * 2.5 * 2.7, "steel lids, 1 mm": plate * 7.85 * 1.1, "ribs on the lids": 2 * round(long / q["rib_pitch"]) * short / 1000 * q["rib_kg_m"],
            "contactors, pre-charge, main fuse, own box outside the tray": 12., "tray membranes, duct flanges, seals": 4., "cross beams and mounts to the rails": beams(270)["kg"] * (B["beams"]["split_factor"] if split else 1),
            "guard, 2 mm strong steel with runners": plate * 1.1 * B["guard_kg_m2"], "fire floor E under the house floor": f["wide"] / 1000 * (along / 1000 + .1) * f["kg_m2"] * (2 if split else 1), "gas pipes to above the roof": ducts([m + along / 2 + B["shield"]["t"] for m in mid])["kg"],
            "gas filters": B["filter_kg"], "cables to the inverters": 9., "cooling loop (cooling thread)": 13., "mineral blanket between lid and fire floor": plate * B["fill_kg_m2"], "fire shield round sides and underside": 2 * (a * b + 2 * (a + b) * (h + B["shield"]["t"])) * 1e-6 * B["shield"]["kg_m2"]}


def balance(kg, xs, z=520):
    """House weight, hitch share with the axles where they are, height of the centre of mass."""
    o, ax = H["old"], F["axle"] - F["pin_to_room"]; m = H["kg"] + kg - o["kg"]; x = (H["kg"] * H["cg_x"] - o["kg"] * o["x"] + kg * sum(xs) / len(xs)) / m
    return m, (ax - x) / F["axle"], (H["kg"] * H["cg_z"] - o["kg"] * o["z"] + kg * z) / m


def poison(name): e = 3.2 * B["packs"][name]["cell_ah"] / 1000; return [e * g for g in B["gas"]["hf_g_kwh"]]


def report():
    out = [f"clear between the rails {width():.0f} mm; between the axle tubes x {between_tubes()[0]:.0f} to {between_tubes()[1]:.0f}"]
    for n, p in B["packs"].items():
        t = tray(n); lo, hi = poison(n); out += ["", f"{n}: {packs(n)} packs, {packs(n) * p['kwh']:.1f} kWh, {packs(n) * p['kg']:.0f} kg; tray of one half {t[0]} x {t[1]} x {t[2]:.0f} mm; lowest point {lowest(n):.0f} mm above the road; one cell {lo:.1f} to {hi:.1f} g hydrogen fluoride"]
        for l, ok in layouts(n).items():
            if ok: w = sum(weight(n, l).values()); m, s, z = balance(w, middles(n, l)); out.append(f"  {l}: fits; {w:.0f} kg; house {m:.0f}, {m - H['cap']:+.0f} against the cap; hitch {s:.1%}; mass {z:.0f} high")
            else: out.append(f"  {l}: does not fit")
    n, l = "RoyPow MBmax14.3H", "one between, one behind"; long, short, _ = tray(n); mid = middles(n, l); d, c = ducts([m + short / 2 + B["shield"]["t"] for m in mid]), lid(short); out += ["", f"{n}, {l}:"] + [f"  {k}: {v:.1f}" for k, v in weight(n, l).items()]
    out += [f"  pipes {d['mm'][0]:.0f} and {d['mm'][1]:.0f} mm, end {d['end']} above the road; gaps " + ", ".join(f"{k} {v:.0f}" for k, v in d["gaps"].items()), f"  lid at {B['loads']['lid_kpa']} kPa: sheet {c['sheet']:.0f}, rib {c['rib']:.0f} of {B['lid']['yield']} N/mm2"]
    for k, kg in (("one half", 155), ("both on two beams", 310)): b = beams(kg); out.append(f"  beams, {k}, {kg} kg: up and down {b['up']:.0f}, along the road {b['along']:.0f} of {B['beams']['yield']} N/mm2, {b['hertz']:.0f} Hz of {B['loads']['hertz']}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    t = report(); (Path(__file__).parent / "results.txt").write_text(t, encoding="utf-8", newline="\n"); print(t)
