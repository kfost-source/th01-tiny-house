# SPDX-License-Identifier: GPL-3.0-or-later
"""Weights of the drawn equipment and joints beside the mass list. Uses the released parts lists that build.py wrote.

Run after both builds:  python cad/route/equipment_weights.py      writes cad/parts/equipment-weights.csv and cad/parts/joint-weights.csv
"""
import csv, sys
from pathlib import Path
import yaml
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent.parent; sys.path.insert(0, str(ROOT / "params"))
from check_params import load  # noqa: E402
E = yaml.safe_load((HERE / "equipment.yaml").read_text(encoding="utf-8"))
with open(ROOT / "interior/masses.csv", encoding="utf-8", newline="") as h: LIST = [(r["budget_line"], r["item"], float(r["kg"])) for r in csv.DictReader(h) if r["concept"] == E["plan"]]


def listed(q):
    """What the mass list has for this part: (kg, rows in words)."""
    rows = [r for r in LIST if (list(r[:2]) in q["list"] if "list" in q else r[1] == q["block"])]
    if len(rows) < len(q.get("list", [1])): raise SystemExit(f"{q['block']}: not in interior/masses.csv")
    return sum(r[2] for r in rows) * q.get("share", 1) * q.get("copies", 1), "; ".join(f"{a}: {b}" for a, b, _ in rows)


def released(name):
    with open(ROOT / f"cad/parts/{name}.csv", encoding="utf-8", newline="") as h: return {r["number"]: r for r in csv.DictReader(h)}


def equipment(p):
    sys.path.insert(0, str(HERE)); from models.equipment import blocks
    out, D, B = [], released("equipment"), blocks()
    def add(n, want, where, note=""):
        d = D[n]; got = float(d["kg each"]) * int(d["copies"]); kind = "volume x density" if d["material"] != "bought" else "typed, " + d["mass label"]
        out.append([n, d["description"], d["copies"], round(got, 2), round(want, 2) if where else "", round(got - want, 2) if where else "", kind, where or "no row of its own", note])
    for q in E["parts"]: add(q.get("n", B[q["block"]]["n"]), *listed(q), q.get("why", "" if "material" in q else "weight taken from the list"))
    b = E["built"]; bat = sum(r[2] for r in LIST if r[0] == "battery"); six = 6 * b["battery"]["pack_kg"]; add(B["battery box"]["n"], bat - six, "battery line less six packs"); add(b["battery"]["pack_n"], six, "battery line", "EG4 product page")
    add(b["inverters"]["n"], 38, "part of the 85 kg power bay row, DEC-024", "maker's sheet"); add(b["ground_panels"]["n"], *listed(dict(block="ground panels")), b["ground_panels"]["why"]); return out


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
