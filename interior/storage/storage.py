# SPDX-License-Identifier: GPL-3.0-or-later
"""Do two people's things fit?   python interior/storage/storage.py
Adds litres and kilograms by place, parked and on the road. Writes results.json."""
import json
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
S = yaml.safe_load((HERE / "storage.yaml").read_text(encoding="utf-8"))


def study():
    home, road, groups = (defaultdict(lambda: [0, 0]) for _ in range(3))
    for g, things in S["things"].items():
        for l, kg, a, b, *moved in things.values():
            for d, k, n in ((home, a, l), (road, b, (moved or [l])[0]), (groups, g, l)): d[k][0] += n; d[k][1] += kg
    e, lim = S["entrance"], S["limit"]; w, d, h = e["inside"]
    pantry = w * d * h / 1e6 * e["usable"]
    truck = sum(v[1] for k, v in road.items() if k.startswith("truck")); kg = sum(v[1] for v in groups.values())
    load = (home["food pull-out"][1] + e["moving_kg"]) * 9.81 * 1.5
    # how full each limit is, 1.0 is all of it; the largest one says how many more things fit
    full = {"all, kg": kg / lim["all"], "truck, kg": truck / lim["truck"], "house, kg": (kg - truck) / lim["house"]}
    for n, p in S["road"].items(): full |= {f"{n}, L on the road": road[n][0] / p["l"], f"{n}, kg on the road": road[n][1] / p["kg"]}
    for n, p in S["places"].items(): full |= {f"{n}, L": home[n][0] / p["l"], f"{n}, kg": home[n][1] / p["kg"]}
    full["food pull-out, L"] = home["food pull-out"][0] / pantry
    places = S["places"].values()
    return dict(
        litres=sum(v[0] for v in groups.values()), kg=kg, groups=dict(groups), parked=dict(home), road=dict(road),
        place_l=sum(p["l"] for p in places), overhead_l=sum(p["l"] for p in places if p["at"] > 2000), overhead_kg=sum(p["kg"] for p in places if p["at"] > 2000),
        lost_l=sum(S["gone"].values()), truck_kg=truck, house_kg=kg - truck, pantry_l=round(pantry), pull_n={"up or down": round(3 * load), "along the house": round(.8 * load), "across": round(.5 * load)},
        full={k: round(v, 2) for k, v in sorted(full.items(), key=lambda q: -q[1])}, too_full_at_30_more=[k for k, v in full.items() if v * S["heavier"] > 1.001])


if __name__ == "__main__":
    r = study(); (HERE / "results.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8"); print(json.dumps(r, indent=1))
