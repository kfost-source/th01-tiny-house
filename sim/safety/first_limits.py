# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand sums behind the tests IT-27 to IT-30: what the rear bar, the diesel cans, the ultraviolet lamp and the waste tank must reach.
   python sim/safety/first_limits.py [--write]     --write renews first_limits.txt

Nothing here is a proof: no bar, can, lamp or tank stop is drawn yet."""
import math, sys
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
D = yaml.safe_load((HERE / "first_limits.yaml").read_text(encoding="utf-8"))
STEEL = 7850.0  # kg/m3


def bar(b=D["bar"]):
    """Bar on two posts at the best places: spread load, plastic hinges over the posts and in the middle at the same time."""
    width = b["body_m"] - 2 * b["side_gap_m"]; over = width / (2 + math.sqrt(8))      # overhang a, span sqrt(8)*a
    moment = max(b["spread_n"] / width * over ** 2 / 2, b["point_n"] * max(0, 3 / 8 * width - (width / 2 - over)), b["point_n"] * (width - 2 * over) / 4)
    need = moment / b["yield_pa"]; h = b["tube_m"]; inner = (h ** 3 - 4 * need) ** (1 / 3)      # plastic modulus of a square tube = (h^3 - inner^3) / 4
    return dict(width=width, over=over, moment=moment, wall=(h - inner) / 2, kg=(h ** 2 - inner ** 2) * STEEL * width, mean=b["work_j"] / b["travel_m"], post=b["spread_n"] / 2)


def cans(c=D["cans"]):
    """Tray full of burning diesel in the open, seen as one point: heat = radiated share / (4 pi distance^2)."""
    area = math.prod(c["tray_m"]); wide = math.sqrt(4 * area / math.pi)
    fire = c["burn_kg_m2_s"] * (1 - math.exp(-c["small_fire_per_m"] * wide)) * c["heat_j_kg"] * area
    at = lambda m: [s * fire / (4 * math.pi * m ** 2) for s in c["radiated"]]
    return dict(tray=1.1 * c["can_l"], fire=fire, at_1m=at(1.0), at_chosen=at(c["chosen_m"]), safe=[math.sqrt(s * fire / (4 * math.pi * c["skin_w_m2"])) for s in c["radiated"]])


def tank(litres):
    """Room above the stop, and the highest stop that still leaves room for the rinse."""
    return dict(litres=litres, room=litres * (1 - D["stop_share"]), stop=1 - D["rinse_l"] / litres)


def uv(u=D["uv"]):
    """Steady light, in microwatt per cm2, that adds up to the limit in one day."""
    return {nm: mj * 1000 / (u["hours"] * 3600) for nm, mj in u["day_mj_cm2"].items()}


def report():
    b, c, l = bar(), cans(), uv()
    t = tank(yaml.safe_load((HERE.parents[1] / "params/th01.yaml").read_text(encoding="utf-8"))["water"]["tank_waste"]["value"])
    return "\n".join([
        "First sums for IT-27 to IT-30. HAND SUMS, CALCULATED from ASSUMED and SOURCED inputs. Not a proof: nothing is drawn yet.",
        f"Rear bar: {b['width']*1000:.0f} mm wide or more; two posts, best {b['over']*1000:.0f} mm in from the ends, with {b['post']/1000:.0f} kN each into the frame",
        f"Rear bar: 20 kJ within 125 mm needs {b['mean']/1000:.0f} kN on average",
        f"Rear bar: a 100 mm square steel tube needs a wall of {b['wall']*1000:.1f} mm and weighs {b['kg']:.0f} kg without posts, brackets and tape; {D['bar']['budget_kg']} kg are in the budget for all of it. Dents, buckling and crushing at the posts not counted",
        f"Rear bar: it hangs below the frame. For every 0.1 m each post bends the frame with {b['post']*0.1/1000:.1f} kNm more",
        f"Diesel cans: tray {c['tray']:.0f} L or more. If the tray burns, {c['fire']/1000:.0f} kW; {c['at_1m'][0]/1000:.1f} to {c['at_1m'][1]/1000:.1f} kW/m2 at the rule's 1 m, 2.5 allowed on a way out; that needs at least {c['safe'][0]:.1f} to {c['safe'][1]:.1f} m from the middle of the tray. At the {D['cans']['chosen_m']:.0f} m now proposed: {c['at_chosen'][0]/1000:.1f} to {c['at_chosen'][1]/1000:.1f} kW/m2. Still air, no wall, burning like kerosene; the fire engineer sets the distance",
        f"Waste tank: {t['litres']:.0f} L; a stop at 90% leaves {t['room']:.0f} L, the acid rinse needs {D['rinse_l']}. In the same tank the stop would have to come at {t['stop']*100:.0f}%, before the warning at 80%, so the rinse needs its own container or both must move",
        "Ultraviolet: limit for 8 hours, microwatt/cm2: " + ", ".join(f"{v:.2f} at {nm} nm" for nm, v in l.items()) + ". The rule's 0.2 fits a 254 nm lamp only"]) + "\n"


if __name__ == "__main__":
    print(report(), end="")
    if "--write" in sys.argv: (HERE / "first_limits.txt").write_text(report(), encoding="utf-8")
