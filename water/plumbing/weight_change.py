# SPDX-License-Identifier: GPL-3.0-or-later
"""Kilograms of the three plumbing points, and what comes out of the plumbing to pay for them.  python water/plumbing/weight_change.py   writes weight_change.json
Compared with the shared numbers up to revision 21 (house 5,747 kg in the middle, likely weights 5,664), which hold the plumbing of PR 89."""
import json, math
from pathlib import Path
import empties as C, garden_walls as GW, supports as P, tanks as T
HERE = Path(__file__).parent; D = C.load(); PIPES_BEFORE, PIPES_THEN = 3.76, 4.02      # kg; what came after 2026-12-26 is in plumbing.yaml, kg_open_points


def main():
    d = json.loads(json.dumps(D)); d["used_tanks"]["front"].pop("light_mm"); tank = round(P.shell_kg(d["used_tanks"]["front"]) - P.shell_kg(D["used_tanks"]["front"]), 1)
    q = D["water_tanks"]["drinking"]; floor = round((q["x"][1] - q["x"][0]) * (q["y_low"][1] - q["y_step"]) / 1e6 * (q["wall_mm"] - q["floor_mm"]) * T.PE, 1); drains = round(sum(u["m"] * (P.PIPE[u["size"]] - P.THIN[u["size"]]) for u in D["used"] if u.get("thin")), 1)
    plus = {"kitchen water over the aisle": sum(D["ceiling_way"]["kg"].values()), "pipes": PIPES_THEN - PIPES_BEFORE, "walls in the garden tanks": GW.main()["kg"], "water from the air": sum(D["caught_water"]["kg"].values())}
    out = sum(x["kg"] for x in D["lighter"]); r = dict(added={k: round(v, 2) for k, v in plus.items()}, added_kg=round(sum(plus.values()), 1), taken_out={x["what"]: x["kg"] for x in D["lighter"]}, taken_out_kg=round(out, 1), net_kg=round(sum(plus.values()) - out, 1), house=house(sum(plus.values()), {x["what"][:10]: x["kg"] for x in D["lighter"]}), check=dict(front_tank=tank, drinking_floor=floor, thin_drains=drains))
    (HERE / "weight_change.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


LIKELY, LIMIT, UNSEEN = 5664, 5670, 4.0      # likely sum of revision 21; UNSEEN: the shared water line took in 7 of the 11 kg the plumbing had grown by, so up to 4 kg of what goes out may never have stood in it


def house(plus, out):
    refused = out["flush pump"] + out["drain pipe"]; net = plus - sum(out.values()); r = {}
    for n, k in (("as planned", net), ("flush pump and thin pipe refused", net + refused)): r[n] = dict(net_kg=[round(k, 1), round(k + UNSEEN, 1)], likely_sum_kg=[round(LIKELY + k), round(LIKELY + k + UNSEEN)], limit=LIMIT)
    return r


if __name__ == "__main__": print(json.dumps(main(), indent=1))
