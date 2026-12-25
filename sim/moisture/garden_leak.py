# SPDX-License-Identifier: GPL-3.0-or-later
"""Refrigerant leak in the closed garden with every fan off, and what openings that never shut cost in drying. python sim/moisture/garden_leak.py
The whole charge leaks in four minutes (the usual test assumption, ASSUMED). Heavy gas flows out of a low opening while room air enters a high one."""
import math
import pandas as pd
import house as H
import unit_lost as U
KG, MIN, LFL, GAS, AIR = 0.49, 4.0, 0.303, 2.56, 1.19     # kg, minutes, kg/m3 burnable limit of R-454B (maker's sheet; R-32 0.307), kg/m3 of R-454B (62.6 g/mol) and of air near 25 C
CD, GARDEN = 0.6, 4.2                                     # discharge, m3 of garden air
ROOMS = 29.0


def leak(area, high=1.8, minutes=MIN, warm=0.0, kg=KG, still=1.0):
    """Highest share of the burnable limit in the garden. area: m2 of each of the two openings; high: metres between them; warm: garden warmer than the rooms, K, which works against the gas; still: factor on the flow."""
    m = r = 0.0; top = 0.0; dt = 0.5
    for i in range(int(3600 / dt)):
        c = m / GARDEN; cr = r / ROOMS; drive = (c - cr) / GAS * (GAS - AIR) / AIR - warm / 298.0
        q = still * CD * area * math.sqrt(9.81 * high * abs(drive))      # two equal openings in series: each takes half of the pressure
        m += dt * ((kg / minutes / 60 if i * dt < minutes * 60 else 0.0) - q * (c - cr)); r += dt * q * (c - cr); top = max(top, c)
    return top / LFL, q


def floor_layer(wide, high, minutes=MIN, kg=KG):
    """Share of the burnable limit in a layer of rich gas as deep as the low opening, if nothing mixes it higher up: the leak runs out over the floor like water over a weir (critical flow of a heavy layer, steady)."""
    return (kg / minutes / 60 / (CD * wide * (2 / 3) ** 1.5 * high ** 1.5 * math.sqrt(9.81 * (GAS - AIR) / AIR / GAS))) ** (2 / 3) / LFL


if __name__ == "__main__":
    F = pd.DataFrame([dict(low_opening=f"{w * 1000:.0f} x {h * 1000:.0f} mm", cm2=w * h * 1e4, pct_of_limit=100 * floor_layer(w, h), one_minute_leak=100 * floor_layer(w, h, 1.0), charge_0_30_kg=100 * floor_layer(w, h, kg=.30)) for w, h in ((1.0, .1), (.5, .2), (.7, .3), (.95, .3), (.95, .4), (.7, .5), (.7, 1.0))]).round(0); F.to_csv(H.HERE / "garden_leak_floor.csv", index=False, lineterminator="\n"); print(F.to_string(index=False))
    print("no openings:", round(KG / GARDEN / LFL, 2), "| spread through garden and rooms:", round(KG / (GARDEN + ROOMS) / LFL, 3)); rows = []
    for a in (.03, .05, .06, .08, .10, .12, .15):
        f = lambda **k: round(100 * leak(a, **k)[0], 1); rows.append(dict(each_opening_cm2=a * 1e4, pct_of_limit=f(), garden_2K_warmer=f(warm=2.0), garden_5K_warmer=f(warm=5.0), one_minute_leak=f(minutes=1.0), two_thirds_flow=f(still=.67), charge_0_30_kg=f(kg=.30), everyday_flow_l_s_at_2K=round(1000 * CD * a * math.sqrt(9.81 * 1.8 * 2 / 298)), at_5K=round(1000 * CD * a * math.sqrt(9.81 * 1.8 * 5 / 298))))
    T = pd.DataFrame(rows); T.to_csv(H.HERE / "garden_leak.csv", index=False, lineterminator="\n"); print(T.to_string(index=False)); rows = []
    H.run = U.patched(*U.BOTH); F = next(k for k in H.OPT if k.startswith("F"))      # what more air between garden and rooms does to the house
    for site, plan in () if "quick" in __import__("sys").argv else (("Atlanta", "full"), ("Phoenix", "full"), ("Denver", "full"), ("Minneapolis", "winter")):
        for l in (15.0, 30.0, 50.0, 80.0):
            r = H.simulate(site, plan, F, H.A | dict(garden_leak_l_s=l, hp_evap_w=2300.0), winter_base=plan == "winter"); q = H.monthly(r, site); m = 1 if plan == "winter" else 7
            rows.append(dict(site=site, plan=plan, air_l_s=l, room_rh_ok_pct=q.room_rh_ok_pct.mean(), worst_month_ok_pct=q.room_rh_ok_pct.min(), over60_month=q.rh_over60_pct[m], garden_over80=q.garden_over80_pct[m], climate_kwh_day=(q.dry_kwh + q.cool_kwh + q.heat_kwh + q.fan_kwh).mean(), climate_kwh_day_month=(q.dry_kwh + q.cool_kwh + q.heat_kwh + q.fan_kwh)[m]))
    if rows: print(pd.DataFrame(rows).round(1).to_string(index=False)); pd.DataFrame(rows).round(2).to_csv(H.HERE / "garden_open.csv", index=False, lineterminator="\n")
