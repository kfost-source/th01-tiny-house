# SPDX-License-Identifier: GPL-3.0-or-later
"""VT-23, SYS-017: three years in five cities with the garden glass turned to eight compass headings, both finalists. Whole years need a fast model, so this uses the house model itself (sim/moisture/house.py, ideal controls, power never runs out)
with the twin's bodies and turned sun. The twin runs single days of the same question in stories.py. Ground panels always face south. Full crops all year, and again with few crops in winter. Half a minute.    python sim/twin/headings.py"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import pandas as pd, yaml
import physics as X
H = X.H; HERE = Path(__file__).resolve().parent
NAMES = ("south", "southwest", "west", "northwest", "north", "northeast", "east", "southeast"); GEOMETRY = H.geometry; CLI = X.S.I["climate"]      # the two units of DEC-029


def one(job):
    body, site = job; H.A.update(hp_evap_w=2 * CLI["cool_w"], hp_heat_w=CLI["room_heat_w"], garden_heat_w=CLI["garden_heat_w"]); H.geometry = GEOMETRY; b = X.make_body(yaml.safe_load((HERE / "bodies" / f"{body}.yaml").read_text(encoding="utf-8"))); H.geometry = lambda a=H.A: b; out = []
    for plan, n, name in [("full", n, x) for n, x in enumerate((*NAMES, "south, glass covered"))] + [("winter crops November to February", n, x) for n, x in enumerate(NAMES)]:
        X.weather_as(site, 45 * n if n < 8 else 0); mix = {m: "winter" if m in (11, 12, 1, 2) else "full" for m in range(1, 13)}; d = H.forcing(site, "full" if plan == "full" else mix)
        if n == 8: d["sun_room"] = d["sun_garden"] = 0.0      # the same light for the plants, but no heat from the sun: what the sun saves in heating
        r = H.simulate(site, d=d); cold = r.month.isin([12, 1, 2]); days = len(r) / 24; w = cold.sum() / 24
        out.append(dict(trailer=body, city=site, crops=plan, glass_faces=name, kwh_day=r.total_w.sum() / 1000 / days, in_18_27_pct=100 * r.t_room.between(18, 27).mean(), rh_ok_pct=100 * r.rh_room.between(.4, .6).mean(), over_27_h_year=(r.t_room > 27).sum() / 3, room_high_c=r.t_max.max(), lamps_kwh_day=r.lamp.sum() / 1000 / days, winter_lamps_kwh_day=r.lamp[cold].sum() / 1000 / w,
                        winter_heating_kwh_day=r.heat_w[cold].sum() / 1000 / w, winter_heat_needed_kwh_day=r.machine_heat_w[cold].sum() / 1000 / w, winter_sun_kwh_day=r.sun_w[cold].sum() / 1000 / w, solar_kwh_day=H.val("power", "solar_efficiency") * (6 * .43 * r.flat.sum() + 8 * .43 * r.tilt50.sum()) / 1000 / days))
    return out


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool: d = pd.DataFrame([x for r in pool.map(one, [(b, s) for b in ("gooseneck-short", "bumper-pull") for s in H.SITES]) for x in r])
    real = d[d.glass_faces != "south, glass covered"]; best = real.groupby(["trailer", "city", "crops"]).kwh_day.min(); d["more_than_best_kwh_day"] = [r.kwh_day - best[r.trailer, r.city, r.crops] for r in d.itertuples()]
    d.round(2).to_csv(HERE / "headings.csv", index=False); pd.set_option("display.width", 250, "display.max_columns", 30); print(d.round(2).to_string())
