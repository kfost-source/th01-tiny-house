# SPDX-License-Identifier: GPL-3.0-or-later
"""Rear guard under the loads of 49 CFR 571.223 and the clamp that holds an axle tube in its hanger. HAND SUMS, CALCULATED from ASSUMED sections; forces on the hangers from the frame model.
Run: python sim/gooseneck/guard_and_clamps.py     writes guard_and_clamps.txt"""
from math import pi
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; D = yaml.safe_load((HERE / "guard_and_clamps.yaml").read_text(encoding="utf-8")); G, C = D["guard"], D["clamp"]


def bar():
    """Box bent along the road: elastic and plastic section."""
    b, h, t = G["bar"]["high"], G["bar"]["along"], G["bar"]["wall"]; return (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / 6 / h, (b * h * h - (b - 2 * t) * (h - 2 * t) ** 2) / 4


def bending(kn):
    """Load spread evenly over the bar: moment in the middle and over an arm, kNm."""
    l, a = G["bar"]["length"] / 1000, G["arms_at"] / 1000; q = kn / l; over = q * (l / 2 - a) ** 2 / 2; return q * (2 * a) ** 2 / 8 - over, over


def crush():
    """Mean force that folds one square tube, kN: 13.06 s t^(5/3) b^(1/3), Wierzbicki and Abramowicz (from memory, to be read again)."""
    q = G["crush"]; return 13.06 * q["flow"] * q["wall"] ** (5 / 3) * (q["side"] - q["wall"]) ** (1 / 3) / 1000


def guard():
    o = []; row = lambda n, s, lim, ask=1.0: o.append((n, s, lim, lim / s, ask)); ze, zp = bar(); a = G["asked"]; fy = G["bar"]["yield"]; mid, over = bending(a["spread_kN"]); f = crush(); both = 2 * f; l = G["arms_at"] / 1000
    row("AS DRAWN, steel of 345: bar's middle under 350 kN, kNm against all of it yielding", mid, 345 * zp / 1e6); row("bar of 700, middle under 350 kN, kNm against first yield", mid, fy * ze / 1e6); row("the same against all of it yielding", mid, fy * zp / 1e6)
    row("bar over an arm, beside a weld", over, G["bar"]["seam"] * fy * ze / 1e6); row("50 kN in the middle", a["point_kN"] * l / 2, fy * ze / 1e6); row("50 kN at 850", a["point_kN"] * (a["point_at"] / 1000 - l), G["bar"]["seam"] * fy * ze / 1e6)
    row("force both tubes hold while they fold, kN, against 350 asked", a["spread_kN"], both); way = min(G["room"], G["crush"]["usable"] * G["crush"]["long"]); row(f"work in {way:.0f} mm, kJ, against 20 asked", a["work_kJ"], both * way / 1000); row("bar's middle with all the tubes hold, against all of it yielding", bending(both)[0], fy * zp / 1e6)
    peak = G["crush"]["peak"]; row("without a first fold pressed in: squash load of a tube, kN, against what the bar holds", 4 * (G["crush"]["side"] - G["crush"]["wall"]) * G["crush"]["wall"] * G["crush"]["yield"] / 1e3, 350 * zp * fy / 1e6 / mid / 2); row("first peak ASKED of a tube, 215 kN, against what the bar holds", peak, 350 * zp * fy / 1e6 / mid / 2)
    c, w, e = G["crush"], (G["crush"]["side"] - G["crush"]["wall"]) / 2, G["end_plates"]["at_rail"]; half = G["plate"]["t"] / 2; row("end plate of 20 bent by a tube's overhanging half, at the arm plate's face, kNm at the peak", (peak / 4 * (w - half) + peak / 4 * (w - half) ** 2 / 2 / w) / 1e3, e[1] * e[2] ** 2 / 4 * 355 / 1e6)
    p = G["plate"]; b = p["lap_bolts"]; z0 = sum(G["crush"]["z"]) / 2; dx, dz = (b["x"][1] - b["x"][0]) / 2, (b["z"][1] - b["z"][0]) / 2; m = peak * (z0 - sum(b["z"]) / 2); j = 4 * (dx * dx + dz * dz); worst = ((peak / 4 + m * dz / j) ** 2 + (m * dx / j) ** 2) ** .5
    row("arm plate 12 x 100, MPa, its steel to be of 355, at the peak", peak * 1000 / p["t"] / p["high"], 355.); row("one of the four bolts M16, sheared through the thread, kN against breaking, at the peak", worst, .6 * 800 * 157 / 1000); row("rail's web, aluminium of 7.4, behind a bolt, MPa against 2.5 times 262, at the peak", worst * 1000 / 16 / p["web"], 2.5 * p["web_breaks"])
    return o


def kg():
    q, t, p = G["crush"], G["crush"]["side"], G["end_plates"]; s = 7.85e-6; new = 2 * (t * t - (t - 2 * q["wall"]) ** 2) * q["long"] * s + 2 * sum(a_ * b_ * c_ for a_, b_, c_ in (p["at_rail"], p["at_bar"])) * s; old = 2 * 142 * 12 * 100 * s
    h, w = C["hanger"], C["shoes"]; low = h["root_z"] - h["z"][0]; leg = (h["wide"] - h["notch"]) / 2; before = 0.; long = h["was_z"][0] - h["z"][0]; at = lambda z: h["leg_low"] + (leg - h["leg_low"]) * (z - h["z"][0]) / low; legs = 2 * (at(h["z"][0]) + at(h["was_z"][0])) / 2 * long * h["t"] * s
    shoes = w["along_y"] * (w["t"] + 6) * (102 + 2 * 152) * w["density"]; st = C["strap"]; strap = st["size"][0] * st["size"][1] * st["size"][2] * s + 4 * .11 + 4 * 40 * 40 * 12 * s; return {"guard: crush tubes, end plates, less the plates they replace": new - old, "a hanger's longer legs": legs, "its shoes": shoes, "its strap, studs and lugs": strap, "all four clamps with the longer legs": 4 * (legs + shoes + strap), "hangers and clamps together, booked 87": C["booked"]["plates_kg"] + 4 * (legs + shoes + strap)}


def at_tube():
    """Forces moved down from the rail's middle to the tube's middle; the hangers of side +1 and -1 stand 35 inside the rail's line."""
    z = sum(C["tube"]["z"]) / 2; r = (C["at_z"] - z) / 1000; out = {}
    for n, rows in C["loads"].items(): out[n] = [dict(up=f[2], side=abs(f[1]), along=abs(f[0]), twist=abs(f[4] + r * f[0]), lean=abs(f[3] - r * f[1]) + .035 * abs(f[2]), root=abs(f[3] - (C["at_z"] - C["hanger"]["root_z"]) / 1000 * f[1]) + .035 * abs(f[2])) for f in rows]
    return out


def clamp():
    o = []; row = lambda n, s, lim, ask=1.5: o.append((n, s, lim, lim / s, ask)); q = at_tube(); every = [(n, v) for n, rows in q.items() for v in rows]; T = C["tube"]; H = C["hanger"]; high = T["z"][1] - T["z"][0]; w = C["shoes"]["along_y"]
    name, v = max(every, key=lambda t: t[1]["twist"]); push = v["twist"] * 1e3 / (2 / 3 * high); leg = (H["wide"] - H["notch"]) / 2; lever = H["root_z"] - (T["z"][0] + high / 6); s = lambda f, a: (f * lever * 1e3 + a * 0) / (H["t"] * leg ** 2 / 6)
    row(f"hanger's leg at the notch's root, twist of {v['twist']:.1f} kNm ({name})", s(push + v["along"], 0), H["yield"]); one = max(x["twist"] for x in q["one g"]); soft = s(one * 1e3 / (2 / 3 * high), 0); row("the same at 1 g for a long life, stress in the rounded corner, one leg alone; limit of the plate at its bolts", C["corner"] * soft, C["life_1g"], 1.0)
    row("the same with the strap sharing it between both legs", C["corner"] * C["strap"]["legs_share"] * s(one * 1e3 / (2 / 3 * high), 0), C["life_1g"], 1.0)
    flat = lambda x: x["root"] * 1e6 / ((H["wide"] - H["notch"]) * H["t"] ** 2 / 6)
    name, v = max(every, key=lambda t: flat(t[1])); row(f"hanger bent across its plate over the notch ({name})", flat(v), H["yield"]); row("BOTH TOGETHER at 1 g for a long life, bending across the plate added to the shared twist", C["corner"] * (C["strap"]["legs_share"] * soft + max(map(flat, q["one g"]))), C["life_1g"], 1.0)
    p = C["strap"]; row("strap bent by its studs over the tube's edge", 2 * p["pull_each_kN"] * 1e3 * (p["stud_x"] - T["x"] / 2 + 3) / (p["size"][1] * p["size"][2] ** 2 / 6), 700.); end = p["size"][0] / 2 - H["notch"] / 2 - H["leg_low"]; row(f"strap's end of {end:.0f} beyond its slot, sheared by half the push", 3 ** .5 * p["legs_share"] * push * 1e3 / (2 * end * p["size"][2]), 700.); up = max(x["up"] for _, x in every); row("tube's walls under the top shoe, 34 kN and the studs", (up + 4 * C["strap"]["pull_each_kN"]) * 1e3 / (2 * T["wall"] * w), T["yield"]); row("tube's walls under a side shoe, twist", push * 1e3 / (2 * T["wall"] * w / 2), T["yield"])
    grip = C["friction"] * 2 * 4 * C["strap"]["pull_each_kN"]; side = max(x["side"] for _, x in every); row("tube sliding sideways, kN against the studs' grip", side, grip)
    lean = max(x["lean"] for _, x in every); row("shoes and strap keep the tube from leaning, kNm against the studs' pull over 140", lean, 4 * C["strap"]["pull_each_kN"] * w / 2 / 1e3); down = max(0, -min(x["up"] for _, x in every)); row("strap and studs, wheel hanging: kN against the studs' pull", max(down, 2.6), 4 * C["strap"]["pull_each_kN"]); return o


def report():
    line = lambda r: f"  {r[0]}: {r[1]:.1f} of {r[2]:.1f}, {r[3]:.2f} times, {r[4]} asked" + ("" if r[3] >= r[4] else "   FAILS"); o = ["HAND SUMS by guard_and_clamps.py, CALCULATED from ASSUMED sections. Design stage: crash simulation, plate model and tests come next.", "", f"REAR GUARD. One tube folds at {crush():.0f} kN on average"] + [line(r) for r in guard()]
    o += ["", "CLAMP OF AXLE TUBE TO HANGER, longer legs, grooved shoes, strap below"] + [line(r) for r in clamp()] + ["", "FORCES AT THE TUBE'S MIDDLE, kN and kNm"] + [f"  {n}: " + "; ".join(", ".join(f"{k} {v:.1f}" for k, v in x.items()) for x in rows) for n, rows in at_tube().items()] + ["", "KG"] + [f"  {k}: {v:.1f}" for k, v in kg().items()]; return "\n".join(o) + "\n"


if __name__ == "__main__": t = report(); (HERE / "guard_and_clamps.txt").write_text(t, encoding="utf-8", newline="\n"); print(t)
