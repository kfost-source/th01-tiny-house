# SPDX-License-Identifier: GPL-3.0-or-later
"""How long do dirty tanks and garden stay above 0 C without burner and house power, and how much is ice after 24 h?  python water/plumbing/freeze.py
Dirty tanks start at 2 C, the least their heaters hold (hard case). One lump of water per tank, one lump for the house. Loss through foam and an outer film. Ice adds no insulation (hard case). Floor heat into the tanks is left out (hard case)."""
import json, math
from pathlib import Path
import empties as C
HERE = Path(__file__).parent; D = C.load(); K_FOAM, FILM, ICE = .035, 1 / 20, 334e3      # W/mK and m2K/W ASSUMED; J/kg
HOUSE = dict(ua=43.0, mj_k=1.2)            # 35 W/K shell (reports/gate-1/2-moisture-heat-water.md) and 8 of air leaks (dark-days-and-damp.md); furniture, panels and air 1.2 MJ/K ASSUMED


def under_floor(box, litres, out, foam, start=2.0, hours=24, heater=0.0):
    a, b, c = (box[1] - box[0]) / 1000, (box[3] - box[2]) / 1000, (box[5] - box[4]) / 1000
    ua = (2 * a * c + 2 * b * c + a * b) / (foam / K_FOAM + FILM) + a * b / (.10 / K_FOAM)          # sides and bottom see the outdoor air, the top the floor's own foam
    T, ice, zero, t = start, 0.0, None, 0.0; dt = 60
    while t < hours * 3600:
        q = (ua * (T - out) - heater) * dt; t += dt
        if T > 0 or q < 0: T = max(0, T - q / (litres * 4186)); zero = zero or (t if T <= 0 else None)
        elif ice < litres: ice = min(litres, ice + q / ICE)
    return dict(w_per_k=round(ua, 1), hours_to_0=round(zero / 3600, 1) if zero else None, ice_share_after_24h=round(ice / litres, 2), watts_to_hold_2_c=round(ua * (2 - out)))


def garden(litres, out, ua_tank, start=18.0, hours=24):
    """House cools; the garden tanks give their heat to the room through ua_tank (bare walls and open top about 14 W/K, 30 mm foam and a lid about 2.5)."""
    air = T = start; ice = 0.0; zero = air0 = None; dt = 30; t = 0
    while t < hours * 3600:
        q = ua_tank * (T - air); air += (q - HOUSE["ua"] * (air - out)) * dt / (HOUSE["mj_k"] * 1e6); t += dt
        if air <= 0 and air0 is None: air0 = t
        if T > 0: T = max(0, T - q * dt / (litres * 4186)); zero = zero or (t if T <= 0 else None)
        elif ice < litres: ice = min(litres, ice + q * dt / ICE)
    return dict(room_0_after_h=round(air0 / 3600, 1), hours_to_0=round(zero / 3600, 1) if zero else None, ice_share_after_24h=round(ice / litres, 2), room_after_24h=round(air, 1))


def main():
    r = {"tanks": {}, "garden": {}}
    for name, t in D["used_tanks"].items():
        full = sum(v for k, v in C.used_litres(D).items() if k.startswith(name))
        for out in (-20, -37):
            for foam in (.03, .06):
                for share in (1.0, .5, .1): r["tanks"][f"{name}, {out} C, {int(foam * 1000)} mm, {int(share * 100)}% of {full} L"] = under_floor(t["box"], full * share, out, foam)
    for out in (-20, -37):
        for l in (155, 25):
            for n, ua in (("bare", 14.0), ("30 mm foam and lids", 2.5)): r["garden"][f"{l} L, {out} C, {n}"] = garden(l, out, ua)
    r["room_for_ice"] = {f"stopped at {int(s * 100)}%": round(1 - s * 1.09, 3) for s in (.90, .95)}      # share of the tank left when all of it is ice
    (HERE / "freeze.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
    for g in r.values():
        for k, v in g.items(): print(f"{k:42} {v}")
    return r


if __name__ == "__main__": main()
