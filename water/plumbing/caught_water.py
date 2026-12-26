# SPDX-License-Identifier: GPL-3.0-or-later
"""Water that climate units and fresh-air exchanger take out of the air: how much, where it goes, how many days the tanks last.  python water/plumbing/caught_water.py   writes caught_water.json
Litres a day of the units and of the plants: SIMULATED by climate (reports/gate-3/drying-duct.md, sim/moisture/air_dryer.csv, chosen program on branch gate3/drying-duct ec82be3). Uses and tanks: offgrid_water.py and empties.py."""
import json, math
from pathlib import Path
import empties as C, offgrid_water as W
HERE = Path(__file__).parent; D = C.load(); L = D["caught_water"]
UNITS = dict(Denver=(2.4, 12.8), Minneapolis=(6.4, 22.7), Seattle=(7.4, 17.0), Phoenix=(6.4, 18.8), Atlanta=(11.1, 21.0))      # mean and most on one day, "from the rooms", night runs of 24 minutes an hour
PLANTS = 12.0                                      # litres a day the plants breathe out, year's mean, the same runs
HOT = 20.0                                         # on a hot bright day, garden's figure


def days(to_dirty, back, plants=PLANTS, toilet=0.0):
    """Days until the first tank ends. to_dirty: L/day that run into the rear dirty tank; back: L/day given back to the plants; toilet: L/day of the flush that are caught water."""
    use = W.USE | {"plants, not caught": max(0.0, plants - back)}; r = W.days(use, toilet); rear = C.used_litres(D)["rear, kitchen"]; r["days"]["kitchen"] = round(rear / (sum(use[k] for k in W.INTO if W.INTO[k] == "kitchen") + to_dirty), 1)
    return dict(drinking_l_day=r["litres_a_day"], days=r["days"], ends_first=min(r["days"], key=r["days"].get), lasts=min(r["days"].values()))


def ways(q, plants=PLANTS):
    """Where q litres a day may go. The can holds a day's water only if somebody empties it once a day; what it cannot take runs over into the dirty tank."""
    can = min(q, L["can_l"]); flush = min(can, W.USE["toilet"]); garden = min(can, plants)
    return {"all into the rear dirty tank": days(q, 0, plants), "can, poured into the toilet": days(q - flush, 0, plants, flush), "can, poured into the garden's feed tank after the copper test": days(q - garden, garden, plants), "all outdoors": days(0, 0, plants)}


def sat(t): p = 611.2 * math.exp(17.62 * t / (243.12 + t)); return .622 * p / (101325 - p)      # kg of water in a kg of air, full


def core(out, back, room=24.0, rh=.53, flow=45.0, heat=.70):
    """Litres an hour that stay as drops in the exchanger's core: room air cooled by `heat` of the difference, `back` of the moisture handed over, outdoor air at 90%. The preheater holds the core's inlet at 0 C."""
    w, wo = rh * sat(room), .9 * sat(out); x = w - back * (w - wo); return max(0.0, x - sat(room - heat * (room - max(out, 0)))) * flow / 1000 * 1.2 * 3600


def hose():
    """The hose along the front of the leak trays: fall of each piece."""
    o = {}
    for n, p in L["hoses"].items(): o[n] = [round((a[2] - b[2]) / math.dist(a[:2], b[:2]), 3) if math.dist(a[:2], b[:2]) > 1 else "upright" for a, b in zip(p, p[1:])]
    return o


def main():
    stop = C.used_litres(D)["rear, kitchen"]; r = dict(units=UNITS, by_city={k: ways(m) for k, (m, _) in UNITS.items()}, worst_day={k: ways(x, HOT) for k, (_, x) in UNITS.items()}, booked_before=W.days(W.USE), core_l_h={f"{t} C outdoors": {f"{int(b * 100)}% handed back": round(core(t, b), 2) for b in (.4, .5, .6)} for t in (-10, 0, 5, 10)}, core_l_h_after_a_shower={f"{t} C outdoors": {f"{int(b * 100)}% handed back": round(core(t, b, rh=.85), 2) for b in (.4, .5, .6)} for t in (0, 5, 10)},
        room_above_the_stop_l=round(stop / .9 * .1, 1), hours_from_stop_to_brim=round(stop / .9 * .1 / 2.12, 1), hose_fall=hose(), kg=round(sum(L["kg"].values()), 2), can_full_kg=L["can_l"])      # two units, 1.06 L/h each, climate
    (HERE / "caught_water.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); return r


if __name__ == "__main__":
    r = main()
    for g in ("by_city", "worst_day"):
        for c, w in r[g].items(): print(g, c, UNITS[c], {k[:34]: (v["lasts"], v["ends_first"], v["drinking_l_day"], v["days"]["kitchen"]) for k, v in w.items()})
    print({k: v for k, v in r.items() if k not in ("by_city", "worst_day")})
