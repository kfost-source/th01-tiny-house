# SPDX-License-Identifier: GPL-3.0-or-later
"""Which garden humidity keeps the cold spots of DEC-027 dry in winter, and what does it cost? python sim/moisture/garden_dry.py
Every cold spot is described by one factor f: surface = outside + f x (inside - outside), read from the shell joints report at -10 C outside and 21 C inside."""
import math
import numpy as np, pandas as pd
import house as H
import unit_lost as U
F = next(k for k in H.OPT if k.startswith("F")); fac = lambda t: (t + 10) / 31
SPOT = {"window edge": fac(15.2), "window corner": fac(14.0), "skylight edge": fac(15.4), "skylight corner": fac(12.5), "door sill": fac(13.7), "wheel cover": fac(14.7), "two walls and floor": fac(12.3), "two walls and roof": fac(14.1)}
SPARE = 0.5      # K kept above the dew point


def limit(t_out, f, t_in=22.0, spare=SPARE):     # highest garden humidity that leaves the spot dry
    p = 101325.0; return min(1.0, float(H.wsat(t_out + f * (t_in - t_out) - spare, p) / H.wsat(t_in, p)))


def follow(f, floor=0.0):   # the garden's limit follows the outdoor temperature, but is never set below the floor, which the 8 C coil cannot reach
    return (("G = ml + hum; ws = wrh(tg, grh, p)", f"G = ml + hum; ws = wrh(tg, max({floor}, min(grh, wsat(to + {f} * (tg - to) - {SPARE}, p) / wsat(tg, p))), p)"),)


if __name__ == "__main__":
    print(pd.DataFrame({t: {k: round(100 * limit(t, f)) for k, f in SPOT.items()} for t in (0, -10, -20, -30)}).to_string()); rows = []
    rules = [("70% always (now)", (), 0.70)] + [(f"{h}% always", (), h / 100) for h in (60, 55, 50, 45, 40)] + [("follows the window corner", follow(SPOT["window corner"]), 0.70), ("follows the skylight corner", follow(SPOT["skylight corner"]), 0.70), ("follows the window corner, never under 53%", follow(SPOT["window corner"], 0.53), 0.70), ("follows the skylight corner, never under 53%", follow(SPOT["skylight corner"], 0.53), 0.70)]
    for site in ("Minneapolis", "Denver"):
        for plan in ("winter", "full"):
            for name, sw, h in rules:
                H.run = U.patched(*(U.BOTH + sw)); r = H.simulate(site, plan, F, H.A | dict(hp_evap_w=U.COOL_W, hp_heat_w=U.ROOM_HEAT_W, garden_rh=h), winter_base=plan == "winter"); q = r[r.month == 1]; n = len(q) / 24
                dew = np.array([H.dewpoint(H.wrh(t, min(x, 1.0), p), p) for t, x, p in zip(q.t_garden, q.rh_garden, q.pressure)]); wet = {k: 100 * float(np.mean(q.temp_air + f * (q.t_garden - q.temp_air) < dew)) for k, f in SPOT.items() if k in ("window edge", "window corner", "skylight corner")}
                droom = np.array([H.dewpoint(H.wrh(t, x, p), p) for t, x, p in zip(q.t_room, q.rh_room, q.pressure)])
                rows.append(dict(site=site, plan=plan, rule=name, garden_rh_mean=100 * q.rh_garden.mean(), garden_rh_low=100 * q.rh_garden.min(), room_rh_mean=100 * q.rh_room.mean(), kwh_day=q.total_w.sum() / 1000 / n, climate_kwh_day=(q.dry_w + q.cool_w + q.heat_w + q.fan_w).sum() / 1000 / n, plant_vapor_l=q.vapor.sum() / n, caught_l=(q.cond_garden + q.cond_room).sum() / n)
                            | {f"wet_{k.replace(' ', '_')}_pct": v for k, v in wet.items()} | dict(room_wet_three_way_floor_pct=100 * float(np.mean(q.temp_air + SPOT["two walls and floor"] * (q.t_room - q.temp_air) < droom))))
    T = pd.DataFrame(rows).round(2); T.to_csv(H.HERE / "garden_dry.csv", index=False, lineterminator="\n"); print(T.to_string(index=False))
