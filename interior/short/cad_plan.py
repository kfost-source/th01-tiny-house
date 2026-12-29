# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes the shorter gooseneck as a plan file for the drawing scripts (format: cad/route/plans/README.md). Nothing is typed twice: places and weights come from plan.py.
PANELS=6 is the drawn case; every hole also works with four."""
import os
os.environ.setdefault("PANELS", "6")
from collections import defaultdict  # noqa: E402
from pathlib import Path  # noqa: E402
import yaml  # noqa: E402
import plan as P  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "cad/route/plans/gooseneck-7400.yaml"
FL, W, H, D = P.E["floor"], P.K.W, P.K.H, P.K.D; COVER = (252, 175); LABEL = "ASSUMED"
CODE = P.C["cad_names"] | {"bed door, open": "INT-LIN", "deck guard": "INT-LIN", "garden glass front": "GRW-SUN", "hob block": "INT-KIT", "worktop over the fridge": "INT-KIT", "worktop at the hob": "INT-KIT", "worktop beside the sink": "INT-KIT", "fire board behind the hob": "INT-KIT", "hood": "INT-KIT", "food drawers": "INT-STR", "extinguisher": "INT-STR", "table flap": "INT-STR", "rear steps": "INT-STR", "rear guard bar": "CHA-GRD", "stay of the glass door, against the wall": "CHA-GRD", "worktop, one piece": "INT-KIT", "fire wall beside the fridge": "INT-KIT", "fire blanket": "INT-KIT", "pots pull-out": "INT-STR", "cleaning, mushrooms": "INT-STR", "side wall 1, removable end": "GRW-DOS", "eye and skin rinse": "INT-STR", "seat 1": "INT-LNG", "seat 2": "INT-LNG", "preheater": "CLI-HPM", "straight duct": "CLI-HPM", "flat duct over the stairs": "CLI-HPM", "cold duct, bend": "CLI-HPM", "cold duct, taper": "CLI-HPM", "used air duct to the outlet": "CLI-HPM", "used air to the exchanger": "CLI-HPM", "fresh air, from the exchanger": "CLI-HPM", "fresh air duct to the silencer": "CLI-HPM", "used air duct, from the exchanger": "CLI-HPM", "stop bar of the folded steps, front": "INT-STR", "stop bar of the crates, front": "INT-STR", "stop bar of the crates, rear": "INT-STR", "handrail posts and tube of the rear steps": "INT-STR", "stool, flat, on the crates": "INT-STR", "stop bar of the folded steps, rear": "INT-STR", "cold duct to the exchanger": "CLI-HPM", "folding cans for rinse water": "INT-STR", "climate units 2": "CLI-HPM", "inside main switch": "INT-STR", "phone shelf, steel": "INT-STR", "coat hooks": "INT-STR", "grab bar at the bath window": "INT-STR", "floor battery, front half": "PWR-BAT", "floor battery, rear half": "PWR-BAT", "battery gas pipes": "PWR-BAT", "tail lamp, sun side": "CHA-GRD", "tail lamp, door side": "CHA-GRD", "air exchanger": "CLI-HPM", "silencer to the bed": "CLI-HPM", "silencer for used air": "CLI-HPM", "bay panel 1": "INT-LIN", "bay panel 2": "INT-LIN", "low shelves": "GRW-SHV", "third mushroom box": "GRW-MSH", "wall heater": "CLI-HTR", "outdoor unit, rear": "CLI-HPM",
                           "trough, room unit": "CLI-HPM", "trough, garden unit": "CLI-HPM", "shelf over the rear window": "INT-STR", "fridge": "INT-KIT", "garden tanks": "WAT-FRS", "garden tanks 2": "WAT-FRS"}
CODE |= {k: "INT-STR" for k in P.b if k.startswith(("plate holder", "two crates", "rinse tub", "beam of the rear", "mat under", "third strap"))} | {"closed strip beside the linen cabinet": "INT-STR", "bar over the garden window": "INT-STR", "bath curtain": "INT-LIN"} | {k: "CHA-GRD" for k in P.b if " lamp, " in k or "reflector, " in k and "tail" not in k} | {k: "PWR-BAT" for k in P.b if k.startswith(("floor battery", "battery gas"))} | {k: "INT-STR" for k in P.b if k.startswith("strap ring")} | {"mixing fans, place kept": "CLI-HPM", "machine mount bars": "GRW-DOS", "grip at the top stairs": "INT-STP", "top plate at the glass door": "INT-STR", "kitchen frost pipe under the floor, out": "WAT-FRS", "kitchen frost pipe under the floor, forward": "WAT-FRS", "frost pipe under the floor, out": "WAT-FRS", "frost pipe under the floor, forward": "WAT-FRS", "shut-off valve of the machine": "WAT-FRS", "alarm box 1": "AUT-CTL", "gas fans, room unit": "CLI-HPM", "gas fans, garden unit": "CLI-HPM", "dryer": "CLI-HPM", "garden fan with gas-tight flap": "CLI-HPM", "number plate and lamp": "CHA-GRD", "rear marker lamps": "CHA-GRD", "drip tray, lower unit": "CLI-HPM", "drip tray, upper unit": "CLI-HPM", "table and stools, folded": "INT-LNG", "eye rinse, hose and head": "INT-STR", "alarm display": "AUT-CTL", "garden rear end, in the skylight's shaft": "GRW-SUN", "garden rail, on to the ceiling behind the skylight": "GRW-SUN", "battery lead duct, from the floor": "PWR-DST", "battery lead duct, flat": "PWR-DST", "battery lead duct, up": "PWR-DST", "24 V switch of the machine": "GRW-DOS", "outdoor unit, rear, upper": "CLI-HPM", "garden top, in the skylight's shaft": "GRW-SUN", "garden top, front": "GRW-SUN", "garden top, entrance end": "GRW-SUN", "garden rear end, above the side wall": "GRW-SUN", "can for rejected batches": "GRW-DOS", "control cabinet": "AUT-CTL", "bed door post": "INT-LIN", "bed door strip with fan slot": "INT-LIN", "cushions, lamps, shelf, tray at the bed": "INT-LNG", "stair rail, room for it": "INT-STR", "padded edge over the stairs": "INT-LIN", "front steps": "INT-STR"}
NAME = {"seat 1": "stool 1, NOT before a gas test", "seat 2": "stool 2, NOT before a gas test", "cleaning, mushrooms": "entrance cupboard", "climate units": "climate unit, room", "climate units 2": "climate unit, garden", "deck guard": "bed wall", "bed door, open": "bed door"}
# budget line of the interior's own "extras", as the drawing scripts know them
LINE = {"rear guard": "rear_guard_tape", "lining": "raised_part", "stiffer": "shell", "second ladder": "raised_part", "ladder at": "raised_part", "handrail": "raised_part", "screens": "windows_doors", "air duct": "climate", "hand vent": "windows_doors", "frame under": "interior", "patches": "shell", "escape ladder": "raised_part", "box for": "small_items"}
# weight that the list keeps in one sum and the drawing needs per block: {block: {line: kg}}, and the row it is taken from
MOVE = {"number plate and lamp": ({"rear_guard_tape": .5}, "rear guard and"), "rear marker lamps": ({"rear_guard_tape": .5}, "rear guard and"), "tail lamp, sun side": ({"rear_guard_tape": 2}, "rear guard and"), "tail lamp, door side": ({"rear_guard_tape": 2}, "rear guard and"), "rear guard bar": ({"rear_guard_tape": 30}, "rear guard and"), "side wall 1": ({"garden_doser": 8}, "Side walls of"), "breaker panel": ({"power_wiring": 8}, "wiring"), "garden glass front": ({"garden_doser": 30}, "Garden front")}
KG = {"wall heater": {"small_items": 3}, "stairs": {"raised_part": 26}, "chemical box": {"garden_doser": 17}, "garden tanks": {"water_system": 18.6}, "garden tanks 2": {"water_system": 6.4}, "water heater": {"water_system": 8}, "kitchen": {"interior": 22, "water_system": 32}}


def round_wheels(b, x0, x1):
    """The box without the part that the wheel cover takes, as one to four boxes."""
    a0, a1, y0, y1, z0, z1 = b; i, top = COVER
    if z0 >= top or a1 <= x0 or a0 >= x1 or z1 < 0 or (y0 >= i and y1 <= W - i): return [b]
    o = [[a0, x0, y0, y1, z0, z1]] if a0 < x0 else []; o += [[x1, a1, y0, y1, z0, z1]] if a1 > x1 else []; a0, a1 = max(a0, x0), min(a1, x1); m0, m1 = max(y0, i), min(y1, W - i)
    if m0 < m1: o.append([a0, a1, m0, m1, z0, z1])
    if y0 < i: o.append([a0, a1, y0, min(i, y1), top, z1])
    if y1 > W - i: o.append([a0, a1, max(W - i, y0), y1, top, z1])
    return o


def make():
    P.run(); c, b = P.c, P.b; axle = P.E["axle"]["planned"]; wheels = [axle - 900, axle + 900]; blocks, count, taken, drawn = [], defaultdict(int), defaultdict(float), set()
    num = lambda k: (count.__setitem__(CODE[k], count[CODE[k]] + 1), f"TH01-{CODE[k]}-{2000 + count[CODE[k]]}-A")[1]
    for k, q in b.items():
        if k in ("battery box", "two crates on the steps"): continue      # its place is open: it stands among the weights without a part
        kg = KG.get(k) or (MOVE[k][0] if k in MOVE else dict(q.get("kg", {}))); o = dict(name=NAME.get(k, k), kind="battery" if k == "battery box" else "space", number=num(k), boxes=round_wheels(q["box"], *wheels), kg=kg); drawn.add(k)
        if k in MOVE: taken[MOVE[k][1]] += sum(kg.values())
        if o["kind"] == "space": o["label"] = LABEL
        if isinstance(q.get("inside"), str): o["inside"] = [NAME.get(q["inside"], q["inside"])]
        if k == "table": x = q["box"]; o["boxes"] = [[*x[:4], 0, x[5] - x[4]]]; o["home"] = [0, 0, x[4]]
        if k == "rear steps": o["home"] = [2545, -110, -417]
        if k == "top plate at the glass door": o["home"] = [2326, -110, -285]
        if k.startswith("plate holder"): o["home"] = [2070, -110, -520]
        if k == "beam of the rear landing's rail": o["home"] = False
        if k == "front steps": o["home"] = [-1372, 1430, -448]
        # lies on the floor on the road
        blocks.append(o)
    CODE["roof panel"] = "PWR-SOL"; l, w = P.C["roof"]["panel"]
    for k, (x, y) in P.C["roof"]["centres"].items():
        a, e = (w, l) if "crosswise" in k else (l, w); blocks.append(dict(name=f"roof panel {k}", kind="space", number=num("roof panel"), boxes=[[x - a // 2, x + a // 2, y - e // 2, y + e // 2, H + 160, H + 195]], kg={"solar": 14}, label=LABEL))
    un = []
    for line, item, kg, x, y, z, _ in P.K.masses(c):
        if item == "battery box": item = "battery, rest of its weight"
        if item in drawn or line == "windows_doors" or item.startswith("roof panel") or item.endswith("shell") and line == "shell": continue
        line = {"water": "travel_water"}.get(line) or (next(v for k, v in LINE.items() if item.startswith(k)) if line == "trailer_extras" else line)
        kg -= next((v for k, v in taken.items() if item.startswith(k)), 0)
        if kg > .05: un.append(dict(line=line, item=item, kg=round(kg, 1), at=[round(axle if x == "axle" else x), round(y), round(z - FL)]))
    tot = defaultdict(float)
    for q in blocks:
        for a, m in q["kg"].items(): tot[a] += m
    for q in un: tot[q["line"]] += q["kg"]
    for line, item, kg, *_ in P.K.masses(c):
        if line == "windows_doors" or item.endswith("shell") and line == "shell": tot[line] += kg
    side = dict(south="sun", far="far", rear="rear"); names = {("south", 1665): ("garden window", "fixed"), ("south", 500): ("bath window", "out"), ("south", -2050): ("bed window sun side", "out"), ("rear", 700): ("rear glass door", "out"), ("far", -1800): ("bed window door side", "out")}
    op = [dict(name=names[s, u][0], kind="door" if s == "rear" else "window", side=side[s], u=[u, w_], v=[z0, z1], opens=names[s, u][1]) for s, u, w_, z0, z1 in c["glass"]]; s = c["skylight"]; h = b["power bay"]["open"]
    op += [dict(name="skylight", kind="skylight", side="roof", u=s[:2], v=s[2:], opens="fixed"), dict(name="front door", kind="door", side="far", u=c["door"], v=[0, 2050], opens="out"), dict(name="bay hatch", kind="hatch", side="far", u=h[:2], v=h[2:], opens="out")]
    op += [dict(name=k, kind="hole", side=q[0], u=q[1:3], v=q[3:]) for k, q in c["holes"].items()]
    return dict(name="gooseneck-7400", status="trial", sizes_are="finished hole", coupler_x=P.E["pin"], ends=dict(front=-2587, rear=b["outdoor unit, rear"]["box"][1] + 12),
                body=dict(length=P.L, width=W, height=H, floor_above_road=FL, deck=dict(front=P.K.F0, floor=D["floor"])), wheels=dict(x=wheels, inward=252, top=172), axle=dict(x=axle), openings=op, blocks=blocks, undrawn=un, list_kg={k: round(v, 1) for k, v in tot.items()}), sum(r[2] for r in P.K.masses(c))


def clashes(plan):
    """Blocks that share space, except where one is inside the other on purpose."""
    q = [(b["name"], x, set(b.get("inside", []))) for b in plan["blocks"] for x in b["boxes"]]
    return sorted({(m, n) for i, (m, a, s) in enumerate(q) for n, b, t in q[:i] if m != n and n not in s and m not in t and all(a[j] < b[j + 1] and b[j] < a[j + 1] for j in (0, 2, 4))})


if __name__ == "__main__":
    plan, total = make(); print("clashes", clashes(plan)); print("kg", round(sum(plan["list_kg"].values()), 1), "own list", round(total, 1)); assert abs(sum(plan["list_kg"].values()) - total) < 9, "weight lost between the lists"
    f = lambda v: yaml.safe_dump(v, default_flow_style=True, sort_keys=False, width=10000).strip(); t = ["# SPDX-License-Identifier: CERN-OHL-S-2.0", "# The shorter gooseneck, 7.4 m body. Written by interior/short/cad_plan.py from interior/short/plan.py: change it there, not here.", "# FIFTH VERSION, FROZEN 2026-12-25 for CAD. PROVISIONAL: climate units, seats, pipe holes, front tank (a frame part crosses it), weights. Open points: reports/gate-2/plan-5.md. 120 kg of belongings ride in the truck. Six roof panels.", "# Weight: the list here adds up to what plan.py says, 5,670 kg at most. The drawing tool shows more, because it takes for each budget line the largest of drawn, planned and OLD budget. The weight thread's list (gate1/weight-gooseneck) counts for the sum, this one for the balance."]
    for k, v in plan.items(): t += [f"{k}:", *("  - " + f(x) for x in v)] if isinstance(v, list) else [f"{k}: " + f(v).removesuffix("\n...")]
    OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n"); print("written")
