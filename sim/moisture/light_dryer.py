# SPDX-License-Identifier: GPL-3.0-or-later
"""A 18.6 kg household dehumidifier (50 pint a day at 18.3 C and 60%, 1.8 L/kWh, 545 W) in place of the 25 kg ducted one. python sim/moisture/light_dryer.py
SIMULATED on the old body, with the garden shut and no climate unit drying, so that the dehumidifier does it all; the usual mode of the model uses one formula for both machines and cannot tell them apart. Same shape of the curve over the dew point as the ducted one, ASSUMED."""
import pandas as pd
import house as H
src = (H.HERE / "house.py").read_text(encoding="utf-8"); a = src.index("@njit(cache=True)\ndef run("); b = src.index("\nCOLS = "); body = src[a:b].replace("@njit(cache=True)", "@njit"); OLD = "clip(1.96 + 0.64 * (dp - 10.4) / 7.9, 1.0, 3.0)"; assert body.count(OLD) == 2
ns = dict(vars(H)); exec(body.replace(OLD, "(1.8 / 1.96 * " + OLD + ")"), ns); RUN = {"ducted, 25 kg": (H.run, 580.0), "household, 18.6 kg": (ns["run"], 545.0)}
H.OPT["B"] = dict(vent=0, split=0, cold=0, erv=1); rows = []
for plan in ("full", "winter"):
    for s in H.SITES:
        for opt in ("B",):
            for name, (f, w) in RUN.items():
                H.run = f; r = H.simulate(s, plan, opt, H.A | dict(hp_evap_w=5200.0, dehum_w=w), winter_base=plan == "winter"); jan = r[r.month.isin([12, 1, 2])]; rows.append(dict(plan=plan, site=s, option=opt, machine=name, dry_kwh_day=r.dry_w.mean() * .024, total_kwh_day=r.total_w.mean() * .024, garden_rh_mean=r.rh_garden.mean(), garden_over_80_pct=(r.rh_garden > .80).mean() * 100, winter_garden_over_80_pct=(jan.rh_garden > .80).mean() * 100, room_over_60_pct=(r.rh_room > .60).mean() * 100, plants_stopped_l=r.plants_stopped.sum(), hours_at_full_pct=(r.dry_w > .97 * w).mean() * 100, garden_low_c=r.t_garden.min()))
T = pd.DataFrame(rows).round(2); T.to_csv(H.HERE / "light_dryer.csv", index=False, lineterminator="\n"); pd.set_option("display.width", 260, "display.max_columns", 30); print(T.drop(columns="plan").to_string(index=False))
