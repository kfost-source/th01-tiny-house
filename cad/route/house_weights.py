# SPDX-License-Identifier: GPL-3.0-or-later
"""What the drawn house weighs beside the plan's own weight list, and where the weight sits.

python cad/route/house_weights.py cad/route/plans/dummy-step.yaml [--out FILE.csv]        default: _scratch/cad/<plan>/weights.csv
Volumes come from the part script; build.py shows that FreeCAD, STEP and Blender hold the same volumes. A `space` carries the weight typed in the plan, so it proves nothing.
"""
import argparse, collections, csv, sys
from pathlib import Path
import spec, plan as PL
from models import house

SURE = 0.05                                # a budget line further off than this is named


def weigh(p, plan):
    """rows per budget line, every part with its line, kg, middle in the plan's axes and whether its weight was typed; then the balance on the road."""
    b = house.assemble(p, plan); plan = b.plan; back = b.home.inverse(); L = PL.lines(); items = []
    for q in b.parts:
        line = L["-".join(q.number.split("-")[1:3])]; kg = q.mass if q.mass is not None else q.shape.volume * 1e-9 * p["materials"][q.material]["density"]["value"]
        for a in q.at:
            if a: c = q.shape.moved(back * a).center(); items.append((line, q.number, kg, [c.X, c.Y, c.Z], q.mass is not None))
            else: items.append((line, q.number, kg, None, True))                    # only at home: counts in the list, rides somewhere else
    rest = [(line, f"{n}, share of another line", want, mid) for n, line, want, drawn, mid in b.block_kg if not drawn and want] + [(q["line"], q["item"], q["kg"], q["at"]) for q in plan["undrawn"]]
    rows = []
    for line in p["mass_budget"]:
        calc = sum(i[2] for i in items if i[0] == line and not i[4]); typed = sum(i[2] for i in items if i[0] == line and i[4]); und = sum(r[2] for r in rest if r[0] == line); want = plan["list_kg"].get(line, 0); t = calc + typed + und
        if t or want: rows.append(dict(line=line, by_volume=calc, typed=typed, not_drawn=und, together=t, plan_list=want, difference=t - want, note="" if abs(t - want) <= max(1.0, SURE * want) else "LOOK"))
    where = [(i[2], i[3]) for i in items if i[3]] + [(r[2], r[3]) for r in rest]; M = sum(k for k, _ in where); cg = [sum(k * c[j] for k, c in where) / M for j in range(3)]
    a = plan["axle"]; hitch = (sum(k * (a["x"] - c[0]) for k, c in where)) / (a["x"] - plan["coupler_x"])
    lost = [i for i in items if not i[3]]; blocks = [(n, line, want, drawn) for n, line, want, drawn, _ in b.block_kg if drawn and abs(want - drawn) > .05]
    return b, rows, dict(kg=M, cg=cg, hitch_kg=hitch, hitch_share=hitch / M, no_place_on_the_road=sum(i[2] for i in lost)), blocks


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("plan"); a.add_argument("--out", type=Path); a = a.parse_args(); p = spec.load(); b, rows, t, blocks = weigh(p, a.plan)
    out = a.out or spec.ROOT / "_scratch/cad" / b.plan["name"] / "weights.csv"; out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n"); w.writerow(rows[0]); w.writerows([f"{v:.1f}" if isinstance(v, float) else v for v in r.values()] for r in rows)
    print(out.read_text(encoding="utf-8"))
    for n, line, want, drawn in blocks: print(f"block {n}, {line}: drawn {drawn:.1f} kg, plan {want:.1f} kg")
    print(f"on the road {t['kg']:.1f} kg, middle at x {t['cg'][0]:.0f}, y {t['cg'][1]:.0f}, z {t['cg'][2]:.0f} in the plan's axes; {t['hitch_kg']:.0f} kg on the hitch, {t['hitch_share']:.1%}")
    if t["no_place_on_the_road"]: print(f"NOT IN THAT SUM: {t['no_place_on_the_road']:.1f} kg of parts that the plan places only at home; give them a place on the road")
    if b.plan.get("dummy"): print("a made-up body: these figures say nothing about TH-01")
