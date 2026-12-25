# SPDX-License-Identifier: GPL-3.0-or-later
"""The second version of the floor plan (cad/route/plans/gooseneck-7400.yaml on gate2/interior-short, commit af72790): kitchen, power bay and bed fires counted again. HAND SUM, same method and ranges as kitchen_fire.py, bed_fire.py and bed_door.py.
  python3 sim/fire/new_plan.py        writes new_plan.txt here. Run it alone: it changes the bed space for the whole process, so nothing else may import it"""
import math, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE)]
import bed_fire as F  # noqa: E402

# Bed space 86 mm lower. Holes of the plan are finished holes; the way through a window is 786 x 712 mm (reports/gate-2/windows-and-doors.md), set in the middle of its hole
NEW = dict(floor=1.149, mattress=1.349, sun=[.48, 1.27], far=[.73, 1.52], sill=1.434, top=2.146); OLD = dict(F.B["houses"]["gooseneck"]); F.B["houses"]["gooseneck"].update(NEW)
import bed_door as D, kitchen_fire as K  # noqa: E402

HOB, BAY = (3.926, 1.87, .9), (2.775, 1.70, 1.34)      # middle of the pan; front half of the power bay, its underside. Height where the flames start
STOOL, SEAT, COOK, COOK_FREE, BATH = (3.38, 1.04), (4.45, .93), (3.926, 1.35), (3.926, 1.20), (.90, 1.25)      # the cook stands in the middle of the 466 mm; COOK_FREE: table folded away
FRONT, REAR = [(2.6, 1.20), (1.49, 1.25), (1.49, 2.05)], [(4.60, 1.08)]      # to the front door along the aisle beside the bay; to the glass door
GAP = [(3.50, 1.35), (4.42, 1.35)]; DOWN = [(3.96, 1.10)]      # along the middle of the 466 mm between table and kitchen, clear of the table's corners; with the table dropped people keep to y 1.10
FOLD = 2.      # s to stand up from the front stool and fold it, ASSUMED. The rear seat springs up by itself
WAYS = {("stool", "front"): [STOOL, *FRONT], ("stool", "rear"): [STOOL, *GAP, *REAR], ("stool", "rear, table down"): [STOOL, *DOWN, *REAR], ("seat", "rear"): [SEAT, *REAR], ("seat", "front"): [SEAT, *GAP[::-1], *FRONT], ("seat", "front, table down"): [SEAT, *DOWN, *FRONT],
        ("cook", "rear"): [COOK, *REAR], ("cook", "front"): [COOK, GAP[0], *FRONT], ("cook, table folded", "rear"): [COOK_FREE, *REAR], ("cook, table folded", "front"): [COOK_FREE, *FRONT], ("bath", "front"): [BATH, *FRONT[1:]], ("bath", "rear"): [BATH, (2.6, 1.20), *GAP, *REAR]}


def leave(d, fire, who, seen=False, later=0., upright=False, lower=0., dozing=False, slow=1., steps=True, table=0., squeeze=0., stuck=0., body=None):
    """Two people, each a (place, way). Same way: one after the other, the nearer first. table: s until the table is down. squeeze: s lost beside the table that is up. stuck: s that the glass door is blocked by the rear seat. Is each out before smoke or burn? As kitchen_fire.simulate, with a door at each end."""
    body = K.I["body"] if body is None else body; t, Q = K.heat(d); far = np.full(d["n"], K.NEVER); old = K.P["hob_top"]; K.P["hob_top"] = fire[2]
    try: q = K.layer(d, Q, far); alarm = np.argmax((q["K"] >= K.E.val(K.E.X, "alarm_extinction")) & (D.TOP - q["z"] > .05), 0) * K.DT + d["lag"] + later; q = K.layer(d, Q, alarm + K.I["bed_door_shuts"])
    finally: K.P["hob_top"] = old
    start = np.minimum(d["sees"], alarm) if seen else alarm; walk = d["walk"] / slow; go = [start + (d["dozing"] if dozing else d["react"])[i] * slow + max(FOLD * (who[i][0] == "stool"), table) for i in (0, 1)]; pts = [WAYS[w] for w in who]; at = [go[i] + F.length(pts[i]) / walk + squeeze * any(q in pts[i] for q in GAP) + stuck * (who[i][1][:4] == "rear") for i in (0, 1)]
    pace = [(d["rear_steps"] if steps else d["rear_drop"])[i] * slow for i in (0, 1)]; hand = d["rear_open"] * slow; done = [at[i] + hand + pace[i] for i in (0, 1)]
    if who[0][1][:4] == who[1][1][:4]:      # one door for both
        first = F.length(pts[0]) <= F.length(pts[1]); a = np.minimum(*at) + hand; x, y = (0, 1) if first else (1, 0); done[x] = np.maximum(a, at[x]) + pace[x]; done[y] = np.maximum(done[x], at[y]) + pace[y]
    lo, hi = K.P["upright" if upright else "door_head"]; head = lo + d["head"] * (hi - lo); z = q["z"] - lower; bad = (z < head) & ((q["K"] >= 1) | (q["T"] >= 60) | (q["c"] >= K.E.LIM["co_ppm"])) | (q["T"] >= 185); hit = lambda b: np.where(b.any(0), np.argmax(b, 0) * K.DT, K.END); ok, burnt, left = [], [], []
    for i in (0, 1):
        x, y = K.where(pts[i], go[i], walk, t); r = np.maximum(np.hypot(x - fire[0], y - fire[1]) - body, 0); fl = K.G["radiant"] * Q / (4 * math.pi * np.maximum(r, .2) ** 2)
        dose = np.cumsum(np.where(fl > 1, fl ** F.B["burn"]["n"], 0) / (F.B["burn"]["k"] * 60) * K.DT, 0); burn = hit((dose >= 1) | (r < np.sqrt(Q / F.B["flame_kw_m2"] / math.pi) + F.B["contact"])); lim = np.minimum(burn, hit(bad)); ok.append(lim >= done[i]); burnt.append(burn < done[i]); left.append(lim - alarm)
    return dict(safe=ok[0] & ok[1], each=ok, burnt=burnt[0] | burnt[1], left=np.minimum(*left), need=np.maximum(*done) - alarm)


S = lambda a, b="rear": (("stool", a), ("seat", b))
HOB_CASES = {"each by the near door: stool front, seat glass door": S("front"), "both glass door, table left up": S("rear"), "both glass door, table down after 5 s": S("rear, table down"), "both front door, table left up": S("front", "front"), "both front door, table down after 5 s": S("front", "front, table down"),
             "cook between table and hob to the glass door, the other from the stool to the front": (("stool", "front"), ("cook", "rear")), "cook between table and hob and the stool, both front": (("stool", "front"), ("cook", "front")), "cook with the table folded away to the glass door, the other to the front": (("stool", "front"), ("cook, table folded", "rear")), "one in the bath to the front, one on the seat to the glass door": (("bath", "front"), ("seat", "rear"))}
BAY_CASES = {"each by the near door: the stool passes the bay": S("front"), "both glass door, table left up": S("rear"), "both glass door, table left up, 5 s lost squeezing past": S("rear"), "both glass door, table down after 5 s": S("rear, table down"), "both front door, table left up": S("front", "front"), "one in the bath to the front, the seat to the glass door": (("bath", "front"), ("seat", "rear")), "one in the bath and the seat, both glass door": (("bath", "rear"), ("seat", "rear"))}
BAY_X = (2.30, 2.775, 3.20)      # where in the bay it burns
WHO = {"awake, bent low": {}, "upright": dict(upright=True), "alarm 10 s later, hood on": dict(later=10.), "smoke 0.2 m lower": dict(lower=.2), "half asleep": dict(dozing=True), "twice as slow": dict(slow=2.), "go when seen, hood on": dict(seen=True, later=10.), "steps missing": dict(steps=False)}


def bed(d, **k): return F.simulate("gooseneck", d=d, **k)["safe"].mean()


def report():
    o = []; W = lambda *a: o.append(" ".join(str(x) for x in a)); pc = lambda v: "/".join(f"{x:.0f}" for x in np.percentile(v, (10, 50, 90))); d = K.draw(); big = d["peak"] > 111
    W("Fires in the second version of the floor plan (af72790). HAND SUM, CALCULATED from ASSUMED and SOURCED inputs. Not a fire model, not a proof of safety. Written by sim/fire/new_plan.py.")
    W(f"{d['n']} random mixes, the same for every case. Shares are shares of our guesses, NOT chances of survival. Seconds after the alarm, 10/50/90.")
    W("\n1 OIL BURNS ON THE HOB, two people"); W("  who goes where | left | needed | burnt on the way | fires up to 111 kW | bigger | " + " | ".join(WHO))
    for n, w in HOB_CASES.items():
        a = 5. if "down" in n else 0.; r = leave(d, HOB, w, table=a); W(f"  {n} | {pc(r['left'])} | {pc(r['need'])} | {r['burnt'].mean():.0%} | {r['safe'][~big].mean():.0%} | {r['safe'][big].mean():.0%} | " + " | ".join(f"{leave(d, HOB, w, table=a, **k)['safe'].mean():.0%}" for k in WHO.values()))
    near, rear, down = S("front"), S("rear"), S("rear, table down"); one = lambda w, **k: f"{leave(d, HOB, w, **k)['safe'].mean():.0%}"
    W(f"\n  awake, what if. Near doors: rear seat blocks the glass door for 5 s {one(near, stuck=5.)}, 10 s {one(near, stuck=10.)}, body 0.35 m {one(near, body=.35)}. Both glass door: table drops after 2 s {one(down, table=2.)}, 10 s {one(down, table=10.)}, table up and 5 s lost squeezing past {one(rear, squeeze=5.)}, table up and body 0.35 m {one(rear, body=.35)}")
    W("\n2 FIRE IN THE POWER BAY, same sizes of fire, ASSUMED; an electric fire may grow otherwise. Awake, bent low"); W("  who goes where | " + " | ".join(f"fire at x {x:.2f} m" for x in BAY_X))
    for n, w in BAY_CASES.items(): W(f"  {n} | " + " | ".join(f"{leave(d, (x, BAY[1], BAY[2]), w, table=5. if 'down' in n else 0., squeeze=5. if '5 s' in n else 0.)['safe'].mean():.0%}" for x in BAY_X))
    W("\n3 WHAT STANDS NEAR THE PAN: heat without a wall between, kW/m2, 44% as rays, a point at the pan"); W("  distance | " + " | ".join(f"{q} kW" for q in (15, 111, 300, 1000)))
    for n, r in (("0.28 m, window behind the hob", .28), ("0.50 m, window that starts 0.42 m to the side", .50), ("0.56 m, power bay wall", .56), ("0.75 m, front edge of the table", .75)): W(f"  {n} | " + " | ".join(f"{.44 * q / 4 / math.pi / r ** 2:.0f}" for q in (15, 111, 300, 1000)))
    b = F.draw(); flap = b | dict(push_window=b["push_window"] + 3); wool = dict(bedding="legal, wool", push=True); now = F.B["houses"]["gooseneck"]
    W("\n4 FIRE IN THE BED, each by the own window: first plan | second plan, bed space 86 mm lower")
    for n, k, dd in (("as adopted: ordinary bedding, windows as now", {}, b), ("the same, smoke 0.2 m lower", dict(drop=.2), b), ("wool, push windows", wool, b), ("the same with flap and reach, 3 s", wool, flap), ("the same, smoke 0.2 m lower", wool | dict(drop=.2), flap), ("the same, bed door stays open", wool | dict(door="open"), flap), ("hard start with flap", dict(bedding="hard start", push=True), flap)):
        new = bed(dd, **k); now.update(OLD); was = bed(dd, **k); now.update(NEW); W(f"  {n} | {was:.0%} | {new:.0%}")
    W("\n  bed fire, both by the bed door and the stairs, door stays open / shuts: out in time | on the road, s, middle"); base = now["to_front"]
    for n, sec in (("stairs as in the first plan", 0), ("a last step of 457 mm costs 3 s a person", 3), ("6 s", 6)): now["to_front"] = base + sec * now["walk"]; r = [F.simulate("gooseneck", d=flap, plan="door", door=q, **wool) for q in ("open", "shuts")]; W(f"  {n} | " + " / ".join(f"{x['safe'].mean():.0%}" for x in r) + " | " + " / ".join(f"{np.median(x['ground']):.0f}" for x in r))
    now["to_front"] = base
    e = D.draw(); W("\n5 BED DOOR in the second plan, wool, push windows, with failures: bed fire / fire elsewhere"); W("  " + " | ".join(f"{n} {r['bed']:.0%} / {r['rooms']:.0%}" for n, c in D.KINDS.items() if c in "ABD" for r in (D.compare(c, e),)))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    text = report()
    if "--check" in sys.argv: sys.exit(0 if (HERE / "new_plan.txt").read_text(encoding="utf-8") == text else "new_plan.txt is out of date")
    (HERE / "new_plan.txt").write_text(text, encoding="utf-8", newline="\n"); print(text)
