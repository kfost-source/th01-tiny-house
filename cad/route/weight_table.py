# SPDX-License-Identifier: GPL-3.0-or-later
"""Weights of the drawn parts on the road, each with the line of the booked list it belongs to: python cad/route/weight_table.py OUT.csv [group ...]
A line says where a part is counted in sim/weight/chosen/items.yaml; a line may hold more than what is drawn, so its sum here is a lower bound. Nothing is booked from this table before the line's owner has looked."""
import csv, importlib, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import spec  # noqa: E402
GROUPS = "hardware undercarriage ladder_parts waterways feed_tank aisle fastenings outdoor_units air_ducts power_bay shell_points electric_places dosing_hold garden_rack outside trailer floor_battery".split()
HEAD = ["group", "part", "what it is", "pieces on the road", "kg together", "label", "line of the booked list it belongs to"]
TWICE = ("CHA-AXL-1002", "CHA-AXL-1003")      # wheels as outlines: outside.py draws them again
W={ # (group, start of the number) -> line or lines of sim/weight/chosen/items.yaml
('hardware','SHL-WIN'):"hinges, push bars, gas springs of three windows; bars, flap and brackets at the bed windows",('hardware','SHL-DOR'):"windows and rear glass door; heated covers, outside doors",
('undercarriage','CHA-JCK'):"chassis (legs)",('undercarriage','CHA-AXL'):"chassis",('undercarriage','WAT-GRY'):"chassis",('undercarriage','INT-STR'):"rinse bar with yoke, folding rinse tub, bath curtain, closed strip",
('ladder_parts','SHL-WIN'):"hard points, plates, sealant, trim",('feed_tank','GRW-'):"garden floor tray, feed tank's stand, hand pump, two cans for rinse water",
('aisle','INT-LIN'):"rinse bar with yoke, folding rinse tub, bath curtain, closed strip",('aisle','SHL-WLL'):"small plates, blocks and glued sleeves",('aisle','CHA-GRD'):"stops for the crates, straps, one stool in the aisle, glass door's stay",
('fastenings','PWR-BAT'):"battery system",('fastenings','INT-'):"other furniture, inner walls",('fastenings','BTH-'):"bathroom",('fastenings','CLI-'):"ducts, fans, air exchanger, mounts",('fastenings','SHL-WIN'):"frames round openings",('fastenings','SHL-DOR'):"frames round openings",
('power_bay','PWR-'):"inverters, controllers, converters; cables, fuses, boxes, rack; capacitors in the power bay",('shell_points','SHL-FLR'):"garden floor plates; hard points",('shell_points','SHL-'):"hard points; small plates, blocks and glued sleeves",('shell_points','PWR-'):"cables, fuses, boxes, rack, safety parts",
('electric_places','PWR-'):"cables, fuses, boxes, rack, safety parts",('electric_places','AUT-'):"cables, fuses, boxes, rack, safety parts",('dosing_hold',''):"dosing machine base, side walls, can, new parts",('garden_rack',''):"trays, shelves, lamps",('air_ducts',''):"ducts, fans, air exchanger, mounts",
('outside','PWR-'):"roof panels and mounts",('outside','CHA-GRD'):"rear guard; heated covers, small parts",('outside','CHA-AXL'):"chassis",('outside','SHL-DOR'):"heated covers, outside doors",('outside','SHL-WIN'):"windows and rear glass door",('outside','SHL-WLL'):"heated covers, small parts",
('trailer',''):"chassis",('floor_battery',''):"battery system",('','WAT-'):"tanks, pumps, pipes, filters, heater"}
N=[(r'CHA-GRD-1001','rear guard'),(r'CHA-GRD-10','chassis'),(r'CHA-AXL-10[67]','battery system'),(r'HPM-4(1|29|28)','climate units; ducts, mounts'),(r'HPM-42(0|1|2)','uprights, arms, posts and wall plates of the outdoor units'),(r'HPM-4','climate units'),
(r'INT-STR-43(03|01|02)','stops of the folded steps, two more load rings with plates; stops for the crates'),(r'INT-STR-43(11|21)','stops of the folded steps, two more load rings with plates'),(r'INT-STR-435[12]',"rear steps, ride in the aisle, with the beam of their landing rail"),(r'INT-STR-433[34]','rinse bar with yoke, folding rinse tub; garden floor tray (two cans)')]


def rows(names=GROUPS):
    p = spec.load(); out = []
    for g in names:
        T = {}
        for q in importlib.import_module("models." + g).model(p).parts:
            n = sum(a is not None for a in q.at); k = q.number[5:17]; w = (q.mass if q.mass is not None else q.shape.volume * 1e-9 * p["materials"][q.material]["density"]["value"]) * n
            if k not in TWICE: T[k] = (T.get(k, (0,))[0] + w, n, q.description, q.mass_label if q.mass is not None else "CALCULATED")
        for k, (w, n, d, l) in T.items():
            b = next((v for r, v in N if re.search(r, k) and (g in ("outdoor_units", "aisle") or k.startswith("CHA-"))), "") or next((v for (a, s), v in W.items() if a in (g, "") and k.startswith(s)), "") or ("stops for the crates, straps, one stool in the aisle, glass door's stay" if g == "aisle" else "")
            if not b: raise SystemExit(f"{g} {k}: no line in the booked list")
            out.append([g, k, d, str(n), f"{w:.3f}", l, b])
    return out


if __name__ == "__main__":
    R = rows(sys.argv[2:] or GROUPS); S = {}
    with open(sys.argv[1], "w", encoding="utf-8", newline="") as f: csv.writer(f, lineterminator="\n").writerows([HEAD] + R)
    for r in R: S[r[6]] = S.get(r[6], 0) + float(r[4])
    print(len(R), "part numbers"); [print(f"{v:8.1f} {k}") for k, v in sorted(S.items(), key=lambda x: -x[1])]
