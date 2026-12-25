# SPDX-License-Identifier: GPL-3.0-or-later
"""Cupboards of stock aluminium tube and thin sheet: weight part by part, road loads, drumming, inner walls.   python interior/cabinets/tube_frame.py
Reads tube-frame.yaml; writes tube-frame.json and tube-frame.txt. Hand sums (CALCULATED); nothing was built or tested."""
import json, math
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent; T = yaml.safe_load((HERE / "tube-frame.yaml").read_text(encoding="utf-8")); G = 9.81


def tube(size):
    """kg per m, section modulus mm3, second moment mm4."""
    a, t = T["tubes"][size]["a"], T["tubes"][size]["t"]; b = a - 2 * t; i = (a ** 4 - b ** 4) / 12; return (a * a - b * b) * T["density"] / 1e6, i / (a / 2), i


def weigh(c, size="half"):
    W, D, H = (c[k] / 1000 for k in "WDH"); kg_m = tube(size)[0]; n = c["levels"]; wide = W > .6; shelves = max(n - 1, 0); big = size == "half" and c["W"] > T["big_span"]; cross = n * max(math.ceil(c["W"] / T["board_tubes"]) - 1, 0) * D; s = T["sheet"]["t"] * T["density"] / 1000
    m = 4 * H + 4 * W + 2 * D * (2 + shelves) + 2 * W * shelves + (2 * H if wide else 0) + (D * c["top"] if wide else 0) + cross + (4 * W + 4 * D if "drawers" in c else 0)       # uprights, top and bottom frames, shelf frames, a middle upright front and rear and a cross tube under the top when wider than 600, cross tubes under loaded boards, rails at the two drawer lines
    fronts = c.get("doors", 0) * [(W / max(c.get("doors", 0), 1) - .004, H - .006)] + c.get("drawers", 0) * [(W - .006, (H - .114) / 3)]; m += sum(2 * (w + h) + min(w, h) for w, h in fronts)       # each front is a frame with one cross tube
    front = sum(w * h for w, h in fronts); ends = (1 if c["shared"] else 2) * D * H; boards = W * D * (n + c["top"]); lining = c.get("lining", 0); area = front + ends + boards + lining
    edge = sum(2 * (w + h) for w, h in fronts) + (1 if c["shared"] else 2) * 2 * (D + H) + (n + c["top"]) * 2 * (W + D); r = T["rivet"]; corners = 8 + 4 * shelves
    kg = dict(tube=m * kg_m + (2 * W * n * (tube("three_quarter")[0] - kg_m) if big else 0), strips=(front + ends) * T["strips_kg_m2"], rails=2 * W * T["rail_kg_m"], sheet=area * s, damping=(front + ends) * T["damping"]["kg_m2"] * T["damping"]["cover"], rivets=edge / (r["every"] / 1000) * r["kg"] + corners * r["per_corner"] * r["kg"], gussets=corners * 2 * T["gusset_kg"] + 4 * len(fronts) * T["gusset_kg"], glue=edge * T["glue_kg_m"], nuts=(12 * len(fronts) + c["bolts"]) * T["nut_kg"], touch_up=area * T["touch_up"], fittings=c["fittings"] + c.get("cloth", 0))
    return dict(kg={k: round(v, 2) for k, v in kg.items()}, total=round(sum(kg.values()), 1), tube_m=round(m, 1), sheet_m2=round(area, 2), rivets=round(edge / (r["every"] / 1000) + corners * r["per_corner"]))


def road(name, size="half"):
    """All loads together, factor 1.5, one fixing open, N and MPa."""
    c = T["cupboards"][name]; l = T["loads"]; f = l["factor"]; own = weigh(c, size)["total"]; m = own + c["inside"]; W, D, H = (c[k] for k in "WDH"); _, z, i = tube(size); z *= T["holes"]
    along, down, side = (m * G * l[k] * f for k in ("forward_g", "down_g", "side_g")); part = c["inside"] * G * f
    if c.get("turned"): along, side = side, along      # `along` is along its own width, `side` pulls it off its wall
    span = W / 2 if W > 600 else W; k = c["levels"] or c["drawers"]; _, zb, ib = tube("three_quarter" if W > T["big_span"] else size); level = part * l["down_g"] / k / 2 if c["levels"] else 0; shelf = level * span / 8 / zb / T["holes"]; sag = 5 * level * span ** 3 / 384 / T["e_mpa"] / ib       # one front tube carries half a board, all of it in one bay
    q = part * l["down_g"] / k / W / D if c["levels"] else 0; b = T["board_tubes"]; plate = .5 * q * (b / T["sheet"]["t"]) ** 2; crossbar = q * b * D * D / 8 / z
    push = part * l["side_g" if c.get("turned") else "forward_g"] / k / 2; gap = H / k; upright = push * gap / 8 / z + down / 4 / (tube(size)[0] / T["density"] * 1e6)       # the things push on one end; its front upright bends between the boards and carries weight
    floor = math.hypot(part * l["forward_g"] / 2, down / 2); tip = (down * D / 2 + side * H / 2) / (H * .8); swing = along * D / 2 / (W * .7); rail = math.hypot(tip / 2 + side / 4 + swing / 2, down / 4, along / 4); r = T["rivet"]
    hold = min(r["shear_n"], r["d"] * T["sheet"]["t"] * T["sheet"]["bearing_mpa"]); a = floor / (r["per_corner"] - 1); b = rail / (r["per_rail_end"] - 1); n = c["bolts"]; bar = (tip / 2 + side / 4 + swing / 2) * T["rail"]["lever"] / T["rail"]["z_mm3"]
    door = part * l["forward_g" if c.get("turned") else "side_g"] / max(c.get("doors", 0), 1) / 2 if c.get("doors") else 0       # half goes to the latch side, on one latch
    return dict(mass=round(m, 1), shelf_mpa=round(shelf), shelf_sag=round(sag, 1), upright_mpa=round(upright), sheet_mpa=round(plate), cross_mpa=round(crossbar), rail_mpa=round(bar), tube_reserve=round(T["yield_mpa"] / max(shelf, upright, plate, crossbar), 1), corner_rivet=round(a), rail_rivet=round(b), rivet_reserve=round(hold / max(a, b), 1), bolt_pull=round(tip / (n / 2 - 1) + side / (n - 1) + swing), bolt_shear=round(math.hypot(along, down) / (n - 1)), door_latch=round(door))


def drum(a, b):
    """First natural frequency of a sheet field a x b mm, simply held, with its damping patch. Hz."""
    t = T["sheet"]["t"] / 1000; d = T["e_mpa"] * 1e6 * t ** 3 / 12 / .91; m = t * T["density"] + T["damping"]["kg_m2"] * T["damping"]["cover"]; return math.pi / 2 * math.sqrt(d / m) * ((1000 / a) ** 2 + (1000 / b) ** 2)


def wall(kind, name, every=300):
    """Weight and what happens when a person falls against the middle; three studs share the push, thin sheet counts only beside a stud."""
    w, h = T["walls"][name]; P = T["wall_push_n"] * T["wall_factor"]; A = w * h / 1e6; M = P * h / 4
    if kind == "stock board":
        s = T["stock_board"]; t = 19.05; (x0, y0), (x1, y1) = s["bare"].items(); kg = y0 + (y1 - y0) * (t - x0) / (x1 - x0) + s["extra"]; d = t - s["skin"]; stress = M / d / s["skin"] / min(w, 900); i = s["skin"] * d * d / 2 * min(w, 900); return dict(kg=round(kg * A, 1), mpa=round(stress), reserve=round(T["sheet"]["yield_mpa"] / stress, 1), bend=round(P / T["wall_factor"] * h ** 3 / 48 / 69000 / i))
    kg_m, z, i = tube(kind); s = T["sheet"]["t"]; y = T["yield_mpa"]; a = T["tubes"][kind]["a"]; be = 1.9 * s * math.sqrt(T["e_mpa"] / y); hold = min(3, round(w / every) + 1) * y * (z + be * s * (a + s)); n = round(w / every) + 1
    m = n * h / 1000 + 2 * w / 1000; kg = m * kg_m + 2 * A * s * T["density"] / 1000 + A * (T["damping"]["kg_m2"] * T["damping"]["cover"] + .15); return dict(kg=round(kg, 1), mpa=round(y * M / hold), reserve=round(hold / M, 1), bend=round(P / T["wall_factor"] * h ** 3 / 48 / T["e_mpa"] / (min(3, n) * (i + be * s * (a + s) ** 2 / 2))))


def main():
    P = []; out = dict(cupboards={}, walls={}); p = P.append
    for size in ("half", "three_quarter"):
        x = {n: dict(**weigh(c, size), road=road(n, size)) for n, c in T["cupboards"].items()}; out["cupboards"][size] = x; p(f"== {size} inch tube: six cupboards {sum(v['total'] for v in x.values()):.1f} kg, {sum(v['tube_m'] for v in x.values()):.0f} m of tube, {sum(v['sheet_m2'] for v in x.values()):.1f} m2 of sheet, {sum(v['rivets'] for v in x.values())} rivets")
        for n, v in x.items(): p(f"   {n:20} {v['total']:5.1f} kg | " + ", ".join(f"{k} {q}" for k, q in v["kg"].items())); p(f"      {v['road']}")
    for k in ("three_quarter", "one", "stock board"): out["walls"][k] = {n: wall(k, n) for n in T["walls"]}; p(f"walls, {k}: {sum(v['kg'] for v in out['walls'][k].values()):.1f} kg {out['walls'][k]}")
    out["drum_hz"] = {f"{a} x {b}": round(drum(a, b)) for a, b in ((290, 740), (290, 370), (470, 890), (470, 445), (560, 900))}; p(f"drumming, Hz: {out['drum_hz']}")
    c, w = sum(v["total"] for v in out["cupboards"]["half"].values()) + T["paint_kg"], {k: sum(v["kg"] for v in x.values()) for k, x in out["walls"].items()}; w["ordered light board, 19 mm"] = 5.85 * 5.4; out["ten_blocks"] = {k: round(c + v + T["stools"], 1) for k, v in w.items()}; p(f"ten blocks with half-inch cupboards and stools, by kind of wall: {out['ten_blocks']}, plan 118.5")
    (HERE / "tube-frame.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8"); (HERE / "tube-frame.txt").write_text("\n".join(P) + "\n", encoding="utf-8"); print("\n".join(P)); return out


if __name__ == "__main__": main()
