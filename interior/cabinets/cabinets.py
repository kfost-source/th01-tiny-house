# SPDX-License-Identifier: GPL-3.0-or-later
"""Cut lists, weight, heat, cost and road loads of two cupboards in three boards.   python interior/cabinets/cabinets.py
Reads cabinets.yaml; writes cutlist.csv, results.json and results.txt. CALCULATED from SOURCED boards and ASSUMED fittings; nothing was built or weighed."""
import csv, json
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent; C = yaml.safe_load((HERE / "cabinets.yaml").read_text(encoding="utf-8")); G = 9.81


def size(x, q): return x if isinstance(x, (int, float)) else eval(x, {"__builtins__": {}}, dict(q["outer"]))      # only this folder's own cabinets.yaml


def parts(q):
    """Name, count, a and b in mm, kind, closed edge and glued joint in m each, fixings each, face."""
    for n, k, a, b, kind, e, j, f, face in q["parts"]: a, b = size(a, q), size(b, q); yield n, k, a, b, kind, (e[0] * a + e[1] * b) / 1000, (j[0] * a + j[1] * b) / 1000, f, face


def drawers(q):
    d, b = q["drawers"], C["drawer_box"]; w, s, ds = size(d["width"], q) / 1000, d["side"] / 1000, [(size(d["depth"], q) - x) / 1000 for x in d["short_by"]]
    side = sum(2 * (w + x) * s for x in ds); bot = sum(w * x for x in ds); return (side * b["side"] + bot * b["bottom"]) * b["glue"], side + bot


def cupboard(name, board):
    q, b = C["cupboards"][name], C["boards"][board]; r = dict(panel=0, edges=0, joints=0, fixings=0, finish=0); area = heat = usd = 0
    for n, k, x, y, kind, e, j, f, face in parts(q):
        m = k * x * y / 1e6; area += m; r["panel"] += m * b["shelf" if kind == "shelf" else "panel"]; r["edges"] += k * e * b["edge_kg_m"]; r["joints"] += k * j * b["joint_kg_m"]; r["fixings"] += k * f * b["fixing_g"] / 1000
        faces = 2 if b.get("both_sides") else (face != "in"); r["finish"] += m * faces * b["finish"] if face != "oak" else m * b["veneer"] + (m * 2 * b["finish"] if b.get("both_sides") else 0)
        heat += m * (b["heat"] + (b["finish_heat"]["veneer"] if face == "oak" else b["finish_heat"]["paint"])) + (k * (e * b["edge_kg_m"] + j * b["joint_kg_m"]) * 17 if board[0] != "a" else 0); usd += m * b["usd"]
    cut = sum(q["minus_m2"]); area -= cut; r["panel"] -= cut * b["panel"]; heat -= cut * b["heat"]; r["fittings"] = sum(q["fittings"].values()); dr = 0
    if "drawers" in q: dr, da = drawers(q); usd += da * C["drawer_box"]["usd"]; heat += dr * C["drawer_box"]["heat_kg"]
    r["drawer boxes"] = dr; board_kg = sum(r[k] for k in ("panel", "edges", "joints", "fixings", "finish"))
    return dict(kg={k: round(v, 2) for k, v in r.items()}, area=round(area, 2), board_kg=round(board_kg, 1), total=round(sum(r.values()), 1), per_m2=round(board_kg / area, 2), heat_mj=round(heat), board_usd=round(usd), hours=round(area * b["hours_m2"], 1))


def road(board):
    """Overhead cupboard on its wall bolts, its doors, and one drawer, each with one fixing open. Loads in N."""
    l, w, o = C["loads"], C["wall_bolts"], C["cupboards"]["overhead cupboard"]; W, D, H = (o["outer"][k] for k in "WDH"); m = cupboard("overhead cupboard", board)["total"] + sum(o["carries"].values()); down, side, fwd = (m * G * l[k] for k in ("down_g", "side_g", "forward_g"))
    row = w["n"] / w["rows"] - 1; pull = down * D / 2 / w["height"] / row + side / (w["n"] - 1) + fwd * D / 2 / (W * .7) / 2      # tipping off the wall, straight pull, swing along the house on the two end bolts of one side
    v = (down ** 2 + fwd ** 2) ** .5 / (w["n"] - 1); s = C["boards"][board]["screw_n"]
    dw, dh = (W / 2 - 4) / 1000, (H - 6) / 1000; b = C["boards"][board]; door = dw * dh * (b["panel"] + b["finish"]) + 2 * (dw + dh) * b["edge_kg_m"] + .25
    own = door * G * l["down_g"] * dw / 2 / (C["hinge_screws_apart"] / 1000); latch = (o["carries"]["contents"] / 2 + door) * G * l["side_g"] / 2      # one hinge open: the other plate holds the whole door; one latch open: the other holds half the contents of that side
    dr = C["cupboards"]["hob cupboard"]["carries"]["drawers"] / 3 + 2.6 + 6.7; pull_d = dr * G * l["side_g"]      # a drawer label of 6.7 kg above its even share
    return dict(mass=round(m, 1), down=round(down), side=round(side), forward=round(fwd), bolt_pull=round(pull), bolt_shear=round(v), door_kg=round(door, 2), hinge_screw_pull=round(own), hinge_reserve=round(s / own / l["factor"], 1), door_latch=round(latch), drawer_latch=round(pull_d), slide_screw=round(dr * G * l["down_g"] / 2 / 2 * 1.5))


def wall(board):
    b, w = C["boards"][board], C["house"]["wall_rule"]; return b["panel"] + (w["edge_m_per_m2"] + (w["ribs_m_per_m2"] if "ribs" in board else 0)) * b["edge_kg_m"] + w["joint_m_per_m2"] * b["joint_kg_m"] + w["fixings_per_m2"] * b["fixing_g"] / 1000 + 2 * b["finish"]


def house(board):
    """The plan's blocks one by one: kg in the plan, kg here, m2 of board. Blocks that are not drawn take the drawn cupboards' kg per m2 and their ratio of real cut parts to the box rule."""
    o, h = cupboard("overhead cupboard", board), cupboard("hob cupboard", board); q = C["cupboards"]["hob cupboard"]["outer"]; end = (q["H"] - 20) * (q["D"] - 20) / 1e6 - .063; ratio = (o["area"] + h["area"] + end) / (1.31 + 2.21); k = (o["board_kg"] + h["board_kg"]) / (o["area"] + h["area"]); rows = {}
    for n, x in C["house"].items():
        if n in ("wall_rule", "not_counted"): continue
        if "drawn" in x: z = cupboard(x["drawn"], board); kg, m2, bd = z["total"], z["area"], z["board_kg"]
        elif "wall" in x: m2 = x["wall"]; kg = bd = m2 * wall(board)
        else: m2 = x.get("cut", (x.get("m2", 0) - x.get("shared", 0)) * ratio); bd = m2 * k; kg = bd + x["fittings"]
        rows[n] = dict(plan=x["plan"], kg=round(kg, 1), m2=round(m2, 2), shared_saves=round(x.get("shared", 0) * k, 1))
    heat = (o["heat_mj"] + h["heat_mj"] - h["kg"]["drawer boxes"] * 17) / (o["area"] + h["area"]); w = sum(x["wall"] for x in C["house"].values() if isinstance(x, dict) and "wall" in x); m2 = sum(x["m2"] for x in rows.values()); b = C["boards"][board]
    return dict(rows=rows, plan=round(sum(x["plan"] for x in rows.values()), 1), kg=round(sum(x["kg"] for x in rows.values()), 1), m2=round(m2, 1), shared_saves=round(sum(x["shared_saves"] for x in rows.values()), 1), heat_mj=round(heat * (m2 - w) + (b["heat"] + 2 * b["finish_heat"]["paint"]) * w), cupboard_kg_m2=round(k, 2), wall_kg_m2=round(wall(board), 2), ratio=round(ratio, 2))


def main():
    out = {}; L = []; P = L.append
    for n, v in C["variants"].items(): C["boards"][n] = {**C["boards"][v["of"]], **v}
    for b in C["boards"]:
        out[b] = {n: cupboard(n, b) for n in C["cupboards"]}; out[b]["road"] = road(b); h = out[b]["house"] = house(b)
        P(f"== {b}: {h['kg']} kg for blocks that have {h['plan']} kg in the plan; {h['m2']} m2, cupboards {h['cupboard_kg_m2']} and walls {h['wall_kg_m2']} kg/m2, boards and finish burn {h['heat_mj']} MJ")
        if b in C["variants"]: continue
        for n in C["cupboards"]: z = out[b][n]; P(f"   {n:18} {z['total']:5.1f} kg, board part {z['board_kg']} on {z['area']} m2 = {z['per_m2']} kg/m2 | " + ", ".join(f"{i} {v}" for i, v in z["kg"].items()) + f" | burns {z['heat_mj']} MJ | board ${z['board_usd']} | {z['hours']} h")
        P(f"   road, one fixing open: {out[b]['road']}")
    P("\nblock by block, aluminium honeycomb: plan, here, saved by sharing a neighbour's wall"); [P(f"   {n:22} {x['plan']:5} {x['kg']:5} {x['shared_saves']:5}") for n, x in out["aluminium honeycomb"]["house"]["rows"].items()]
    s = C["shower"]; k, u = (sum(x[i] for x in s["parts"].values()) for i in (0, 1)); out["shower"] = dict(kg=round(k, 1), plan=s["plan"], saves=round(s["plan"] - k, 1), usd=u, with_sheets=round(k + 5.15 * s["sheets_instead_of_coat"], 1)); P(f"shower: {out['shower']}")
    lean = sum(C["lean"].values()); a = out["aluminium honeycomb"]["house"]; a["lean_saves"] = round(lean, 1); a["lean_kg"] = round(a["kg"] - lean, 1); P(f"less furniture saves {lean:.1f} kg: {a['lean_kg']} kg against {a['plan']} in the plan")
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8"); (HERE / "results.txt").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
    with open(HERE / "cutlist.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["cupboard", "part", "count", "length_mm", "width_mm", "board", "closed_edge_m_each", "joint_m_each", "inserts_each", "face"])
        for n, q in C["cupboards"].items(): [w.writerow([n, *p[:2], round(p[2]), round(p[3]), "10 mm" if p[4] == "shelf" else "15 mm", round(p[5], 2), round(p[6], 2), *p[7:]]) for p in parts(q)]
    return out


if __name__ == "__main__": main()
