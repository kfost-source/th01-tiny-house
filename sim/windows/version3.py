# SPDX-License-Identifier: GPL-3.0-or-later
"""Windows, doors and air flap for the third version of the plan: hole, weight, opening. Weights come from windows.py.
python sim/windows/version3.py            writes version-3.md and version-3.csv
python sim/windows/version3.py --check    says whether both are up to date"""
import csv, io, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import windows as W
HERE = Path(__file__).parent
OPENS = {"garden": "never", "bath": "out, hinges at the front edge", "bed, sun": "out, hinges at the front edge", "bed, door": "out, hinges at the front edge", "rear door": "out, hinges on the sun side"}
SILL = {"garden": "800", "bath": "860", "bed, sun": "1,390", "bed, door": "1,390", "rear door": "0"}      # mm above the lower floor, plan af72790; bath as the coordinator asked, 2026-12-25
FLAP = dict(hole="500 x 200", kg=(2, 3, 5))      # ASSUMED: frame, leaf, insect mesh, spring, motor. The climate study may ask for a smaller one
FRONT = dict(hole="906 x 2,050", kg=(31, 33, 35))      # results.md; its own line in the weight list


def rows():
    out = [dict(opening=n, hole=" x ".join(f"{v:,}" for v in W.HOLE[n]), lower_edge=SILL[n], opens=OPENS[n], low=sum(W.kg(p, 0)), likely=sum(W.kg(p)), high=sum(W.kg(p, 2)), before=W.old(n)) for n, p in W.PICK.items() if n != "kitchen"]
    return out + [dict(opening="air flap for the hood", hole=FLAP["hole"], lower_edge="1,950, to be settled", opens="out, hinges at the top", low=FLAP["kg"][0], likely=FLAP["kg"][1], high=FLAP["kg"][2], before=0)]


def total(k): return sum(r[k] for r in rows())
def mean_u(): p = [q for n, q in W.PICK.items() if n != "kitchen"]; return sum(W.u(q) * W.area(W.outer(q)) for q in p) / sum(W.area(W.outer(q)) for q in p)


def pages():
    f = io.StringIO(); w = csv.writer(f, lineterminator="\n"); w.writerow(["opening", "hole_mm", "lower_edge_mm", "opens", "kg_low", "kg_likely", "kg_high"]); r = rows()
    for x in r: w.writerow([x["opening"], x["hole"].replace(",", ""), x["lower_edge"], x["opens"], *(f"{x[k]:.0f}" for k in ("low", "likely", "high"))])
    w.writerow(["front door", FRONT["hole"].replace(",", ""), 0, "out, hinges at the front edge", *FRONT["kg"]])
    o = ["# Windows and doors for the third version of the plan", "", "Written by `python sim/windows/version3.py`. mm, kg; weights CALCULATED, those of bought frames and of the flap ASSUMED. The kitchen window is out.", "", "| Opening | Hole, width x height | Lower edge above the floor | Opens | Weight |", "| --- | --- | --- | --- | --- |"]
    o += [f"| {x['opening']} | {x['hole']} | {x['lower_edge']} | {x['opens']} | {x['likely']:.0f} ({x['low']:.0f} to {x['high']:.0f}) |" for x in r]
    o += [f"| **together** | | | | **{total('likely'):.0f}** ({total('low'):.0f} to {total('high'):.0f}) |", f"| front door, own line | {FRONT['hole']} | 0 | out, hinges at the front edge | {FRONT['kg'][1]} ({FRONT['kg'][0]} to {FRONT['kg'][2]}) |", "",
          f"Weight list for the same openings, without the kitchen window: {total('before'):.0f} kg. Average heat loss without kitchen window and flap: {mean_u():.2f} W/m²K."]
    return {"version-3.csv": f.getvalue(), "version-3.md": "\n".join(o) + "\n"}


if __name__ == "__main__":
    new = pages()
    if "--check" in sys.argv: old = [n for n, t in new.items() if (HERE / n).read_text(encoding="utf-8") != t]; print("old: " + ", ".join(old) if old else "version 3 list ok"); sys.exit(bool(old))
    for n, t in new.items(): (HERE / n).write_text(t, encoding="utf-8", newline="\n")
    print(new["version-3.md"])
