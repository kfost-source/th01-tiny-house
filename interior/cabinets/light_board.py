# SPDX-License-Identifier: GPL-3.0-or-later
"""Ways to get light furniture boards: weight on the cut lists of cabinets.yaml, and the joints on the road.   python interior/cabinets/light_board.py
Reads light-board.yaml and cabinets.yaml; writes light-board.json and light-board.txt. CALCULATED; nothing was built or tested."""
import importlib.util, json, math
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent; L = yaml.safe_load((HERE / "light-board.yaml").read_text(encoding="utf-8")); G = 9.81
s = importlib.util.spec_from_file_location("cabinets", HERE / "cabinets.py"); K = importlib.util.module_from_spec(s); s.loader.exec_module(K)


def nucomb(mm):
    """kg/m2 at another thickness: a straight line between the two weights the maker prints."""
    a, b = L["nucomb"]["quarter_inch"], L["nucomb"]["one_inch"]; wa, wb = (x["lb"] * .4536 / x["m2"] for x in (a, b)); return wa + (wb - wa) * (mm - a["mm"]) / (b["mm"] - a["mm"])


def way(name):
    w = dict(L["ways"][name]); b = {**K.C["boards"][w.pop("of")]}
    if "nucomb" in w: n = w.pop("nucomb"); w.update(panel=nucomb(n[0]), shelf=nucomb(n[0]), extra_wall=nucomb(n[1]) - nucomb(n[0]))
    K.C["boards"][name] = {**b, **w, "usd": w.get("usd", b["usd"]) or 0}; h = K.house(name); r = K.road(name); k = h["cupboard_kg_m2"]
    extra = K.C["boards"][name].get("extra_wall", K.C["boards"][name].get("second_wall_face", 0)) * sum(x["wall"] for x in K.C["house"].values() if isinstance(x, dict) and "wall" in x)
    seats = h["rows"]["two seats"]; lean = seats["kg"] - 6 + (.84 + .285) * k + 4.0; m2 = h["m2"] - seats["m2"] - .84 - .285      # the four steps of `lean` in cabinets.yaml, with this board
    second = 5.85 * w["usd"] if "second_wall_face" in w else 0; usd = None if w.get("usd", 1) is None else round(second + m2 * (K.C["boards"][name]["usd"] + w.get("tube_usd_m", 0) * 10))       # about 10 m of tube per m2 of board
    return dict(bare=round(K.C["boards"][name]["panel"], 2), all_in=k, walls=round(h["wall_kg_m2"] + extra / 5.85, 2), ten_blocks=round(h["kg"] + extra, 1), less_furniture=round(h["kg"] + extra - lean, 1), m2_less=round(m2, 1), plan=h["plan"], usd=usd, hours=round(m2 * K.C["boards"][name]["hours_m2"]), hinge_pull=r["hinge_screw_pull"])


def insert(core_kg_m3, core_mm):
    """Pull at which the core shears around a glued-in plug. The skin's help is left out, so this is low."""
    f = L["fixings"]; (r0, t0), (r1, t1) = f["core_shear_mpa"].items(); t = t0 * (core_kg_m3 / r0) ** (math.log(t1 / t0) / math.log(r1 / r0)); return 2 * math.pi * f["plug_radius_mm"] * core_mm * t


def joints(name):
    """One loaded cupboard at 0.8 g along the house, 3 g down and 0.5 g sideways together, factor 1.5, one fixing open. N."""
    c, l = L["cupboards_loaded"][name], K.C["loads"]; own = K.house("aluminium honeycomb")["rows"][name]["kg"]; m = own + c["inside"]; n = c["wall_bolts"]; q = l["factor"]
    along, down, side = (m * G * l[k] * q for k in ("forward_g", "down_g", "side_g")); push = c["inside"] * G * l["side_g" if c.get("turned") else "forward_g"] * q; along, side = (side, along) if c.get("turned") else (along, side)        # the things inside push on one end panel
    riv = L["rivets"]; hold = min(riv["shear_n"], riv["d_mm"] * riv["skin_mm"] * riv["bearing_mpa"]); g = L["glue"]
    floor = math.hypot(push / 2, down / 2); tip = (down * c["D"] / 2 + side * c["H"] / 2) / (c["H"] * .8); swing = along * c["D"] / 2 / (c["W"] * .7)        # everything on the floor board, which hangs on its two ends; the upper wall rail takes the tipping, one end of both rails the swing
    rail = math.hypot(tip / 2 + side / 4 + swing / 2, down / 4, along / 4); pull = tip / (n / 2 - 1) + side / (n - 1) + swing; a, b = riv["per_joint"] - 1, riv["per_rail_end"] - 1
    return dict(mass=round(m, 1), along=round(along), down=round(down), end_push=round(push), floor_joint=round(floor), floor_rivet=round(floor / a), floor_glue_holds=round(c["D"] * g["leg_mm"] * g["design_mpa"]), rail_joint=round(rail), rail_rivet=round(rail / b), rail_glue_holds=round(90 * g["leg_mm"] * g["design_mpa"]), rivet_reserve=round(hold / max(floor / a, rail / b), 1), bolt_shear=round(math.hypot(along, down) / (n - 1)), bolt_pull=round(pull))


def hinge(name):
    """Door of the planned board. Two hinges with one open: one plate, screws 32 mm apart, holds the whole door. Three with one open: two hinges far apart do."""
    d, b, l = L["doors"][name], K.C["boards"]["aluminium honeycomb"], K.C["loads"]; w, h = d["w"] / 1000, d["h"] / 1000; kg = w * h * (b["panel"] + b["finish"]) + 2 * (w + h) * b["edge_kg_m"] + .25
    t = kg * G * l["down_g"] * l["factor"] * w / 2; far = (h - .2) / 2; return dict(kg=round(kg, 1), two=round(t / .032), three=round(t / far + kg * G * l["side_g"] * l["factor"] / 2))      # the middle hinge and one end hinge are left


def sag(mm):
    """Bending of a board mm thick: a full shelf at 3 g, and a wall that a person falls against. mm."""
    q = L["sag"]; d = q["skin_mpa"] * 1e6 * q["skin_mm"] / 1000 * ((mm - q["skin_mm"]) / 1000) ** 2 / 2; h, w = q["shelf"], q["wall"]; a, b = h["W"] / 1000, h["D"] / 1000
    return dict(shelf=round(5 * h["kg"] * G * 3 / a / b * a ** 4 / 384 / d * 1000, 1), wall=round(w["push_n"] * (w["high"] / 1000) ** 3 / 48 / d / (w["wide"] / 1000) * 1000))


def main():
    out = dict(ways={n: way(n) for n in L["ways"]}); T = []; P = T.append
    for n, v in out["ways"].items(): P(f"{n:38} bare {v['bare']} | cupboards {v['all_in']}, walls {v['walls']} kg/m2 | ten blocks {v['ten_blocks']} kg, with less furniture {v['less_furniture']} on {v['m2_less']} m2, plan {v['plan']} | board {'$' + str(v['usd']) if v['usd'] else 'price not printed'} | {v['hours']} h")
    out["hinges"] = {n: hinge(n) for n in L["doors"]}; need = out["hinges"]["clothes cupboard"]["two"]; three = out["hinges"]["clothes cupboard"]["three"]; sd = {"as planned, 15 mm": (59, 14), "NuComb-A, 12.7 mm": (59, 11.7), "NuComb-A, 12.7 mm, coarse core": (24, 11.7), "glued, 15 mm fine core": (83, 15), "glued, 20 mm coarse core": (28.8, 20)}
    out["insert"] = {n: dict(holds=round(insert(*x)), two_hinges=round(insert(*x) / need, 1), three_hinges=round(insert(*x) / three, 1)) for n, x in sd.items()}; t = L["fixings"]["tested"]; out["tested_against_formula"] = [t["n"], round(insert(t["core_kg_m3"], t["plug_depth_mm"]))]
    P(f"\nhinge screw, clothes cupboard, one hinge open: {need} N with two hinges, {three} N with three, factor inside"); [P(f"   {n:34} {v['holds']} N, {v['two_hinges']} and {v['three_hinges']} times") for n, v in out["insert"].items()]; P(f"   tested {t['n']} N, the same formula says {out['tested_against_formula'][1]}")
    out["joints"] = {n: joints(n) for n in L["cupboards_loaded"]}; [P(f"{n}: {v}") for n, v in out["joints"].items()]
    p = out["ways"]["as planned, 15 mm, 0.5 mm skins"]; out["to_count"] = round(p["less_furniture"] + L["hinge_extra_kg"] + (1.89 + 2.46) * (nucomb(19.05) - nucomb(15)), 1); P(f"to count, with third hinges and 19 mm bath and stair walls: {out['to_count']} kg against {p['plan']}")
    out["sag"] = {str(t): sag(t) for t in (10, 12.7, 15, 19.05)}; P(f"bending in mm by thickness: {out['sag']}")
    (HERE / "light-board.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8"); (HERE / "light-board.txt").write_text("\n".join(T) + "\n", encoding="utf-8"); print("\n".join(T)); return out


if __name__ == "__main__": main()
