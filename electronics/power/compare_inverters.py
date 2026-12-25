# SPDX-License-Identifier: GPL-3.0-or-later
"""Solar safety: two inverters or one all-in-one unit, and do they fit the bay above the dosing machine?   python electronics/power/compare_inverters.py
S = read in the maker's manual, A = ASSUMED. Links in reports/gate-1/solar-safety.md."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import size as Z

BAY = dict(w=957, d=520, h=980)                                              # interior/concepts.yaml, power bay, provisional
AIO = dict(kg=24, idle_w=50, box=(457, 688, 132), above=500, below=100, t=(0, 45), v_max=480, v_mppt=(120, 385), i_use=17, isc=25, w=6000, eff=0.93)      # S, EG4 6000XP manual 1.7.3; below: A, the drawing shows only 500 above and between units
CLASSIC = dict(kg=4.9, box=(151, 378, 102), t=(-40, 40), v_max=150, a40=80)                 # S, MidNite Classic 150; kg is the shipping weight
SPARE, TRUCK, BOND_RELAY, COMBINER = 7.4, 1.8, 1.0, 1.5                      # kg: spare inverter S, truck charger S, neutral relay A, two string-fuse boxes A
KG_M = lambda mm2: 1.4 * 2 * mm2 * 8.96e-3                                   # both ways, 40% for insulation and lugs, as in size.py
AWG40 = (107.0, 0.200, 230)                                                  # 4/0: mm2, ohm/km, A at 75 C, from memory: A


def strings():
    pv, cold, hot = Z.PV, 1 + Z.PV["tc_voc"] * (Z.C["cold_c"] - 25), 1 + Z.PV["tc_pmax"] * (Z.C["hot_cell_c"] - 25)
    row = lambda s, p: dict(panels=s * p, watts=s * p * pv["w"], v_cold=s * pv["voc"] * cold, v_cold_tol=s * pv["voc"] * cold * (1 + pv["tol"]), v_hot=s * pv["vmp"] * hot, isc=p * pv["isc"], imp=p * pv["imp"])
    return {"two controllers, half A: 2 roof + 4 ground": row(2, 3), "two controllers, half B: 4 roof + 4 ground": row(2, 4), "all-in-one, roof: 5 in a row": row(5, 1), "all-in-one, ground: 4 in a row, twice": row(4, 2)}


def weights():
    inv, now = 2 * Z.INV["kg"], sum(Z.C["mppt"][s["mppt"]]["kg"] for s in Z.C["strings"].values())
    return {"present": inv + now + TRUCK + .5, "two inverters, two controllers with arc detection": inv + 2 * CLASSIC["kg"] + TRUCK + COMBINER, "all-in-one and small spare": AIO["kg"] + SPARE + TRUCK + BOND_RELAY, "two all-in-ones, one per half": 2 * AIO["kg"] + TRUCK + BOND_RELAY}


def fit():
    g = Z.C["locker"]["gap"]; w, h, d = Z.C["locker"]["inverter"]; back = BAY["w"] - 2 * d
    return dict(inverter_on_side_wall=dict(needs_d=w + 2 * g, needs_h=h + 2 * g, ok=w + 2 * g <= BAY["d"] and h + 2 * g <= BAY["h"]), between_inverters=back,
        controllers_side_by_side=dict(needs_w=2 * CLASSIC["box"][0] + 3 * g, has_w=back, ok=2 * CLASSIC["box"][0] + 3 * g <= back), left_under_controllers_h=BAY["h"] - g - CLASSIC["box"][1] - g,
        all_in_one=dict(needs_h=AIO["box"][1] + AIO["above"] + AIO["below"], has_h=BAY["h"], ok=AIO["box"][1] + AIO["above"] + AIO["below"] <= BAY["h"]))


def cables(m=4.0):
    a = Z.C["battery"]["packs"] and next(r["amps"] for r in Z.circuits(6) if r["id"] == "W02"); one = Z.AWG
    row = lambda mm2, r, n, amps: dict(kg=n * m * KG_M(mm2), drop_v=2 * m * r / 1000 * amps, loss_w=n * 2 * m * r / 1000 * amps ** 2)
    old = dict(kg=2 * 2.5 * KG_M(one[-1][0]), loss_w=2 * 2 * 2.5 * one[-1][1] / 1000 * a ** 2); big = AIO["w"] / AIO["eff"] / Z.B["v_low"] + 2 * Z.dc_half()
    return dict(amps_half=a, before=old, awg_1_0=row(*one[-1][:2], 2, a), awg_2_0=row(*one[-2][:2], 2, a), inverter_run_m=m + .8 + .8, all_in_one=dict(amps=big, need_a=1.25 * big, **row(*AWG40[:2], 1, big)))


def heat(outdoor=48):
    """Outdoor air 5 C warmer inside; inverter 2,200 W at 40 C and 1,700 W at 65 C (S)."""
    t = outdoor + 5; loss = AIO["w"] * .34 * (1 / AIO["eff"] - 1)              # all-in-one at the 2,050 W of the usual worst case
    return dict(bay_c=t, inverter_w=2200 - (t - 40) * 20, all_in_one_ok=AIO["t"][0] <= t <= AIO["t"][1], all_in_one_heat_w=loss)


if __name__ == "__main__":
    R = dict(strings=strings(), weights=weights(), idle_w={"two inverters": 2 * Z.INV["zero_w"], "all-in-one": AIO["idle_w"], "difference_kwh_day": (AIO["idle_w"] - 2 * Z.INV["zero_w"]) * .024}, fit=fit(), cables=cables(), heat=heat())
    s = json.dumps(R, indent=1, default=lambda x: round(float(x), 3)); (Path(__file__).resolve().parent / "compare.json").write_text(s + "\n", encoding="utf-8"); print(s)
