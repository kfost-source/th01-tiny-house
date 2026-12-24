# SPDX-License-Identifier: GPL-3.0-or-later
"""Weights of the drawn equipment and joints beside the mass list. Uses the released parts lists that build.py wrote.

Run after both builds:  python cad/route/equipment_weights.py      writes cad/parts/equipment-weights.csv and cad/parts/joint-weights.csv
"""
import csv, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent; sys.path.insert(0, str(ROOT / "params"))
from check_params import load  # noqa: E402
read = lambda f: yaml.safe_load((ROOT / f).read_text(encoding="utf-8"))
SAV, WAT, LAY, E = read("sim/weight/savings.yaml")["parts"], read("water/parts.yaml"), read("layout/layouts.yaml"), read("cad/route/equipment.yaml")
with open(ROOT / "layout/uncounted.csv", encoding="utf-8", newline="") as h: UNC = {r["item"]: float(r["likely_kg"]) for r in csv.DictReader(h)}


def row(file, group, start):
    """Weight of the one row of the mass list that starts with these words."""
    t = {"savings": lambda: SAV[group], "water": lambda: WAT[group], "uncounted": lambda: UNC}[file](); hit = [k for k in t if str(k).startswith(start)]
    if len(hit) != 1: raise SystemExit(f"{file} / {group}: {len(hit)} rows start with '{start}'")
    return float(t[hit[0]])


def layout_kg(box):
    b = LAY["bath"][box[5:]] if box.startswith("bath/") else LAY["plans"][E["plan"]]["boxes"][box]; return b.get("kg", {})


def released(name):
    with open(ROOT / f"cad/parts/{name}.csv", encoding="utf-8", newline="") as h: return {r["number"]: r for r in csv.DictReader(h)}


def equipment(p):
    out, D = [], released("equipment"); m = p["mass_budget"]
    def add(n, want, where, note=""):
        d = D[n]; got = float(d["kg each"]) * int(d["copies"]); computed = d["material"] != "bought"
        out.append([n, d["description"], d["copies"], round(got, 2), round(want, 2), round(got - want, 2), "volume x density" if computed else "typed, " + d["mass label"], where, note])
    for q in E["parts"]:
        if "list" in q: add(q["n"], sum(row(*r) for r in q["list"]) * q.get("share", 1), "; ".join(f"{a}: {c}" for a, _, c in q["list"]), q.get("why", ""))
        elif "params" in q: add(q["n"], q["params"][1], f"params {q['params'][0]} line, its machine share", q["why"])
        elif q["box"] in ("backup heater", "heater fuel"): add(q["n"], q["kg"], "uncounted: part of the 26 kg heater row, by its text", q["why"])
        else: k = layout_kg(q["box"]); k = k.get("garden_doser", sum(k.values())); add(q["n"], k, "layouts.yaml", q["why"])
    b = E["built"]; add(b["battery"]["box_n"], m["battery"]["value"] - 6 * 45.2, "params battery line less six packs"); add(b["battery"]["pack_n"], 6 * 45.2, "params battery line")
    add(b["inverters"]["n"], sum(row(*r) for r in b["inverters"]["list"]), "savings: main and second inverter; the first figure held the solar charging too", b["inverters"]["why"])
    boards, soft = (float(D[b["bed"][k]]["kg each"]) for k in ("boards_n", "mattress_n")); want = row(*b["bed"]["list"][0]); out.append([b["bed"]["boards_n"] + " and " + b["bed"]["mattress_n"], "Bed boards and mattress", 1, round(boards + soft, 2), want, round(boards + soft - want, 2), "volume x density", "savings: bed boards and mattress", ""])
    add(b["ground_panels"]["n"], LAY["spread"]["ground panels"]["kg"], "layouts.yaml, solar line"); return out


def angle_glue(): return 1.2 * .3        # kg/m2 under a leg: 0.3 mm at 1,200 kg/m3, as sim/shell-joints/step.py


def joints(p):
    """Angles per meter beside the sum in sim/shell-joints/step.py, which counts two times the leg length at 1,900 kg/m3 and the glue."""
    sys.path.insert(0, str(ROOT / "sim/shell-joints")); import step
    w = step.weight(); D = released("joints"); out = []
    for k, a, i, legs in (("floor", "FLR-0101", "FLR-0102", step.J.F + 120), ("roof", "ROF-0101", "ROF-0102", step.J.R + 120), ("corner", "WLL-0101", "WLL-0102", step.J.W + 120), ("step", "NWL-0101", "NWL-0102", 120)):
        kg = sum(float(D[f"TH01-SHL-{x}-A"]["kg each"]) for x in (a, i)); glue = (legs + 80) / 1e3 * angle_glue(); out.append([k, round(kg, 3), round(glue, 3), round(kg + glue, 3), round(w["kg_per_m"][k], 3), round(w["metres"]["gooseneck"][k], 2), round((kg + glue) * w["metres"]["gooseneck"][k], 1), round(w["kg_per_m"][k] * w["metres"]["gooseneck"][k], 1)])
    out.append(["all four", "", "", "", "", "", round(sum(r[6] for r in out), 1), round(sum(r[7] for r in out), 1)]); return out


def save(name, head, rows):
    with open(ROOT / f"cad/parts/{name}.csv", "w", encoding="utf-8", newline="") as h: w = csv.writer(h, lineterminator="\n"); w.writerow(head); w.writerows(rows)
    print("\n".join(" | ".join(map(str, r)) for r in [head, *rows]), "\n")


if __name__ == "__main__":
    p = load(); save("equipment-weights", ["number", "part", "pieces", "drawn kg", "list kg", "difference kg", "drawn weight is", "list row", "note"], equipment(p))
    save("joint-weights", ["edge", "angles drawn kg/m", "glue not drawn kg/m", "sum kg/m", "study kg/m", "meters on the gooseneck", "drawn kg", "study kg"], joints(p))
