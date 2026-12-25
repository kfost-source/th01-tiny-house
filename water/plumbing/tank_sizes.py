# SPDX-License-Identifier: GPL-3.0-or-later
"""What would smaller tanks save?  python water/plumbing/tank_sizes.py   writes tank_sizes.json
Each tank keeps its width and height and gets shorter along the road; litres, plastic, tray and tank warmers follow. Weights are empty: no tank is filled on the road."""
import copy, json
from pathlib import Path
import empties as C, supports as P, tanks as T
HERE = Path(__file__).parent; D = C.load()
HOUSE, GARDEN = 51.0, 20.0                       # L a day out of the drinking tank: house and garden (71 in all, water study; the garden's share from garden/loop-hygiene.md)
WARMERS = 12.0                                   # kg, heated covers of both dirty tanks (cad/route/plans, small_items), shared by floor area; half of it does not shrink. ASSUMED
DRINK_TRAY = 11.0                                # kg, tray, legs and straps of the drinking tank at 1,110 mm (supports.json); a third does not shrink. ASSUMED


def full_size():
    """What the tank of 1,110 mm could hold to its air gap; it is stopped at 200 L. This study is a record: it counts from that tank, not from the shorter one of floor plan 5."""
    keep = T.W; T.W = copy.deepcopy(T.W); w = T.W["drinking"]; w["x"][1] = w["x"][0] + 1110; w["y_low"] = [262, 760]; w.pop("recess", None)
    try: return T.drinking(200)["litres"]
    finally: T.W = keep
TODAY_FULL = full_size()


def one(drink=1110, front=640, rear=675, drink_wall=6):
    d = copy.deepcopy(D); w = d["water_tanks"]["drinking"]; w["x"][1] = w["x"][0] + drink; w["y_low"] = [262, 760]; w["wall_mm"] = drink_wall; w.pop("recess", None)
    for n, l in (("front", front), ("rear", rear)): d["used_tanks"][n]["box"][1] = d["used_tanks"][n]["box"][0] + l
    c = d["used_tanks"]["front"]["toilet_chamber"]; c["x"][1] = d["used_tanks"]["front"]["box"][1] - 35; keep = T.W, T.D; T.W, T.D = d["water_tanks"], d
    try: big = T.drinking()
    finally: T.W, T.D = keep
    l = C.used_litres(d); full = big["litres"] / TODAY_FULL * 200; share = lambda now, was, fixed: fixed + (1 - fixed) * now / was
    kf, kr = P.shell_kg(d["used_tanks"]["front"]), P.shell_kg(d["used_tanks"]["rear"]); tf = P.slung(kf, d["used_tanks"]["front"]["box"], 5, l["front, toilet"] + l["front, grey"])["kg"]; tr = P.slung(kr, d["used_tanks"]["rear"]["box"], 4, l["rear, kitchen"])["kg"]
    area, area0 = front * 1380 + rear * 1223, 640 * 1380 + 675 * 1223
    kg = dict(drinking=big["kg"], drinking_tray=round(DRINK_TRAY * share(drink, 1110, 1 / 3), 1), front=kf, front_tray=tf, rear=kr, rear_tray=tr, warmers=round(WARMERS * share(area, area0, .5), 1))
    use = D["used_l_day"]
    return dict(litres=dict(drinking=round(full), toilet=l["front, toilet"], grey=l["front, grey"], kitchen=l["rear, kitchen"]), kg=kg, kg_total=round(sum(kg.values()), 1),
                days=dict(drinking=round(full / (HOUSE + GARDEN), 1), drinking_without_garden=round(full / HOUSE, 1), toilet=round(l["front, toilet"] / use["front, toilet"], 1), grey=round(l["front, grey"] / use["front, grey"], 1), kitchen=round(l["rear, kitchen"] / use["rear, kitchen"], 1)))


CASES = {"today": {}, "drinking tank walls 5 mm": dict(drink_wall=5), "drinking 150 L": dict(drink=845), "all about two days": dict(drink=800, front=490, rear=490), "all about one and a half days": dict(drink=600, front=390, rear=390), "one day": dict(drink=420, front=300, rear=300)}


def main():
    r = {k: one(**v) for k, v in CASES.items()}
    for v in r.values(): v["saves_kg"] = round(r["today"]["kg_total"] - v["kg_total"], 1)
    (HERE / "tank_sizes.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
    for k, v in r.items(): print(f"{k:32} saves {v['saves_kg']:5} kg of {r['today']['kg_total']}  {v['litres']}  {v['days']}\n    {v['kg']}")
    return r


if __name__ == "__main__": main()
