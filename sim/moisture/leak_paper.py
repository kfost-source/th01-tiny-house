# SPDX-License-Identifier: GPL-3.0-or-later
"""What paper can say about a refrigerant leak at the rear wall: how much gas and how fast a leak each place bears with every fan off, what stays indoors if the gas is kept outdoors, the rear landing, fans against smoke, air intakes against tank vents.
Report: reports/gate-3/rear-wall-leak.md. python sim/moisture/leak_paper.py (1 second). CALCULATED by hand formulas from mostly ASSUMED inputs, nothing measured. mm, plan axes."""
import math
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leak_tray as LT  # noqa: E402

PLAN = yaml.safe_load((ROOT / "cad/route/plans/gooseneck-7400.yaml").read_text(encoding="utf-8"))
KG, LFL, MIDDLE = LT.KG, LT.LFL, LT.MIDDLE
RCL = dict(new=74 / 1000 / LFL, old=49 / 1000 / LFL)       # breathing limit of R-454B, kg/m3 against the burnable limit: Ohio code table of 2025 (29,000 ppm) and the older print (19,000 ppm), SOURCED
FALL = {"face at the screen": .30, "lid of the garden's tank": .257, "pump and lamp": .87, "floor": 1.87}      # m under the fans' holes; face: 0.30 under the tray's underside, ASSUMED, as in the older sums
SPEED = {"whole charge in half a minute": KG / .5 * 1000, "whole charge in one minute (SAF-25)": KG * 1000, "10 kg/h, most that IEC 60335-2-40 expects in GG.11": 10000 / 60, "whole charge in four minutes": KG / 4 * 1000, "60 g/min, faster rate of the Japanese trial": 60, "10 g/min, its slower rate": 10}
LEFT = {"running, or at rest without valves: the whole charge": KG, "valves shut, gas and some liquid still indoors": .20, "valves shut after the compressor has emptied the indoor side, careful": .010, "the same, by volume": .72e-3 * LT.GAS * 2}      # kg. 0.72 L of coil and pipes, ASSUMED; 2 bar of gas, SOURCED from a pump-down manual (7 to 14 psi over the air)
UNITS_OUT = dict(lower=(1560, 2280, 340), upper=(1560, 2280, 1005)); GROUND = -845; LANDING_Y = (885, 1495); DOOR_Y = (700, 1460); PANS = ((0, 809), (1337, 2146)); FAN_BOX = ((80, 660), (1600, 2090))


def dead(fall, g_min, spread=1):
    """Average share of the burnable limit after a fall, every fan off, this many grams a minute through `spread` holes."""
    return LT.plume(fall, g_min / 1000 / spread, 1.0)


def bears(fall, limit=.25, middle=True, spread=1):
    """Fastest leak, g/min, that stays at the limit there."""
    lo, hi = 0., 2000.
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if dead(fall, m, spread) * (MIDDLE if middle else 1) < limit else (lo, m)
    return lo


def _gap():
    return LT.UNIT["length"] / 1000 * math.hypot(LT.LIP, LT.UNIT["z"] - LT.PAN_Z) / 1000 + .26 * math.hypot(LT.END, LT.UNIT["z"] - LT.PAN_Z) / 1000 + .26 * .03


def blowing(g_min, fans=4):
    """Middle of the stream under the rooms' unit with its gas fans running (first type of fan, as in leak_tray.py), room gas of the whole charge on top."""
    return (MIDDLE * g_min / 60000 / LT.flow(fans, _gap()) + KG / (LT.ROOM + LT.GARDEN)) / LFL


def uneven(g_min=KG * 1000, share=1., fans=4):
    """The same stream, average and middle, when one fan gets this share of the gas instead of its even part."""
    gas = share * g_min / 60000 / (LT.flow(fans, _gap()) / fans); room = KG / (LT.ROOM + LT.GARDEN)
    return (gas + room) / LFL, (MIDDLE * gas + room) / LFL


def landing():
    fall = {k: (v[2] - GROUND) / 1000 for k, v in UNITS_OUT.items()}; joint = {s: dead(.4, s) for s in (KG * 1000, 10000 / 60)}; pool = math.sqrt(2 * KG / (.25 * LFL * .1) / math.pi)      # joint of the garden pair at z 1,930 to 1,990, 0.4 m below it; pool: half circle against the house that holds the whole charge at 25% in a layer of 0.1 m
    return dict(joint_at_head_height=joint, pool_radius_m=pool, beside_the_units_mm=UNITS_OUT["lower"][0] - LANDING_Y[1], ground_calm={k: {n: dead(f, s) for n, s in (("one minute", KG * 1000), ("10 kg/h", 10000 / 60))} for k, f in fall.items()},
                wind={w: KG / 60 / (w * .5 * 2.0) / LFL for w in (.5, 1., 2.)}, pans_over_the_doorway_mm=(PANS[0][1] - DOOR_Y[0], DOOR_Y[1] - PANS[1][0]), between_the_pans_mm=PANS[1][0] - PANS[0][1], between_the_fan_boxes_mm=FAN_BOX[1][0] - FAN_BOX[0][1])      # wind through 0.5 m of width and 2 m of height, ASSUMED


def smoke(seconds=(10, 30, 60)):
    q = .148 + .118; return dict(l_s=1000 * q, turnover_s=LT.ROOM / q, share_of_the_rooms_air_moved={s: q * s / LT.ROOM for s in seconds})


def openings():
    return {o["name"]: o for o in PLAN["openings"]}


FACE = {"sun": -137, "far": 2283}


def intakes(vent=(4376, 104), ask=3048):
    """Level distances from the two holes that draw air in to the rear tank's vent (plumbing's newest way) and to our own outlets, m; and where on the roof the front tank's vent may stand."""
    o = openings(); out = {}
    for n in ("bed air intake", "hood air flap"):
        q = o[n]; near = lambda x, y: math.dist((x, y), (min(max(x, q["u"][0]), q["u"][1]), FACE[q["side"]])) / 1000
        out[n] = {"rear tank's vent": near(*vent)} | {k: near(sum(o[k]["u"]) / 2, FACE[o[k]["side"]]) for k in ("exchanger outlet", "hood outlet")}
        reach = lambda y: math.sqrt(max(ask ** 2 - (FACE["far"] - y) ** 2, 0)); out[n]["front tank's vent from x, at y 60 / 1,073 / 2,080"] = [math.ceil(q["u"][1] + reach(y)) for y in (60, 1073, 2080)]
    return out


if __name__ == "__main__":
    p = lambda v: f"{100 * v:.0f}%"
    print("breathing limit against the burnable one:", {k: p(v) for k, v in RCL.items()})
    for n, f in FALL.items(): print(f"every fan off, {n}: bears {bears(f, middle=False):.0f} g/min on average, {bears(f):.0f} in the middle;", "; ".join(f"{s}: {p(dead(f, g))}, middle {p(MIDDLE * dead(f, g))}" for s, g in SPEED.items()))
    for h in (.257, .287): print(f"garden tank's lid {1000 * h:.0f} under the fan, every fan off, one minute, average / middle:", {f"{n} hole(s)": (p(dead(h, KG * 1000, n)), p(MIDDLE * dead(h, KG * 1000, n))) for n in (1, 4)})
    for s in (.25, .5, 1.): print(f"fans running, one of four fans gets {s:.0%} of a one-minute leak, average / middle:", [p(v) for v in uneven(share=s)])
    print("fans running, middle, 4 / 3 fans:", {s: (p(blowing(g)), p(blowing(g, 3))) for s, g in SPEED.items()})
    for s, kg in LEFT.items(): print(f"all that is left indoors in one minute, {s}: {1000 * kg:.0f} g;", "; ".join(f"{n} {p(dead(f, 1000 * kg))}, middle {p(MIDDLE * dead(f, 1000 * kg))}" for n, f in FALL.items()))
    print("rear landing", landing()); print("smoke", smoke()); [print("air drawn in at", n, v) for n, v in intakes().items()]
