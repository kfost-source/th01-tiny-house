# SPDX-License-Identifier: GPL-3.0-or-later
"""One cooling and heating unit or two? Cases on the unchanged house model of DEC-007. python sim/moisture/units.py"""
import pandas as pd
import house as H
from house import monthly, val
_s = (H.HERE / "run_all.py").read_text(encoding="utf-8"); _i = _s.index("def year("); exec(_s[_i:_s.index("\n\n\n", _i)])     # the same yearly sums as the main study, without running it
NEVER = dict(source=("f_g = clip(22.0 - tg, 0.0, 1.0); f_r = (1 - f_g) * clip(22.0 - tr, 0.0, 1.0)", "f_g = 0.0; f_r = 0.0"))      # waste heat always goes outdoors
H.OPT["F"] = dict(vent=0, split=2, cold=0, erv=1); H.OPT["G"] = dict(vent=3, split=2, cold=0, erv=1); H.OPT["B"] = dict(vent=0, split=0, cold=0, erv=1); H.OPT["Bd"] = dict(vent=3, split=0, cold=0, erv=1)
PLATE = lambda w: dict(garden_max_t=99.0, garden_wall_w_k=33.0 + w)            # no coil in the garden; a plate exchanger hands w W/K of its heat to the room
CASES = {   # name: (option with damper shut, with damper, changed inputs, waste heat outdoors only)
    "0 one outdoor unit, two coils, dehumidifier (DEC-007)": ("F", "G", {}, False),
    "1 two 115 V units and the dehumidifier": ("F", "G", dict(hp_evap_w=5200.0), False),
    "1b the same, 12% weaker": ("F", "G", dict(hp_evap_w=4600.0), False),
    "2 two 115 V units, no dehumidifier": ("F", "G", dict(hp_evap_w=5200.0), True),
    "3 one 115 V unit for the room, dehumidifier, plate 60 W/K": ("B", "Bd", dict(hp_evap_w=2600.0) | PLATE(60), False),
    "4 the same, plate 120 W/K": ("B", "Bd", dict(hp_evap_w=2600.0) | PLATE(120), False),
    "5 the same, 3.5 kW unit, plate 120 W/K": ("B", "Bd", dict(hp_evap_w=3500.0) | PLATE(120), False)}
if __name__ == "__main__":
    src = open(H.__file__, encoding="utf-8").read(); a = src.index("@njit(cache=True)\ndef run("); b = src.index("\nCOLS = "); body = src[a:b].replace("@njit(cache=True)", "@njit"); assert body.count(NEVER["source"][0]) == 1
    ns = dict(vars(H)); exec(body.replace(*NEVER["source"]), ns); normal, out_only = H.run, ns["run"]
    rows = []
    for plan in ("full", "winter"):
        for s in H.SITES:
            for name, (shut, damp, ch, out) in CASES.items():
                H.run = out_only if out else normal
                for o, lab in ((shut, "shut"), (damp, "damper")):
                    r = H.simulate(s, plan, o, H.A | ch, winter_base=plan == "winter"); y = year(r, s); rows.append(dict(plan=plan, site=s, case=name, damper=lab) | {k: y[k] for k in ("caught_l", "climate_kwh", "total_kwh", "rh_ok_pct", "rh_over60_pct", "over26_pct", "garden_over28_pct", "garden_peak_c", "plants_stopped_l")} | dict(july_over26=float((r.t_room[r.month == 7] > 26).mean() * 100), room_peak=float(r.t_max.max()), garden_over80_pct=float((r.rh_garden > .8).mean() * 100)))
    T = pd.DataFrame(rows).round(2); T.to_csv(H.HERE / "units.csv", index=False, lineterminator="\n"); pd.set_option("display.width", 250, "display.max_columns", 50, "display.max_colwidth", 60)
    print(T.groupby(["plan", "damper", "case"])[["caught_l", "climate_kwh", "total_kwh", "plants_stopped_l", "over26_pct", "garden_over28_pct"]].mean().round(2).to_string())
    print(T.groupby(["plan", "damper", "case"]).agg(worst_rh=("rh_ok_pct", "min"), garden_peak=("garden_peak_c", "max"), room_peak=("room_peak", "max"), over60=("rh_over60_pct", "max"), garden_over80=("garden_over80_pct", "max")).to_string())
