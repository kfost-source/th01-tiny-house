# SPDX-License-Identifier: GPL-3.0-or-later
"""Where may a climate unit's indoor part hang? A whole charge leaking in four minutes, every fan off or the unit's own fan on. python sim/moisture/leak_places.py
Falling plume of heavy gas: Q = 0.15 B^(1/3) z^(5/3) in the open, 0.6 of it along a wall (textbook plume, constants from memory, ASSUMED). R-32 0.307, R-454B 0.303 kg/m3 burnable limit."""
import math
import pandas as pd
import house as H
from garden_leak import AIR, GAS, KG, LFL, MIN, floor_layer, leak
BED = 7.8, 5.4      # m3, m2 of floor: bed_space.py
ROOM = 29.0


def plume(z, kg=KG, minutes=MIN, wall=.6):
    """Share of the burnable limit in the gas that arrives at the floor after falling z metres."""
    m = kg / minutes / 60; B = 9.81 * (GAS - AIR) / AIR * m / GAS; return m / (wall * .15 * B ** (1 / 3) * z ** (5 / 3) + m / GAS) / LFL


if __name__ == "__main__":
    rows = []
    for kg in (.49, .60):
        mix = lambda v: 100 * kg / v / LFL
        rows += [dict(kg=kg, place="unit inside the shut bed space", mixed_pct=mix(BED[0]), floor_pct=100 * min(GAS, kg / (BED[1] * .3)) / LFL, note="no low gap: layer 0.3 m deep over the whole floor"),
                 dict(kg=kg, place="box on the room side, 1.5 m over the floor, unit's fan on, blowing into the shut bed space", mixed_pct=mix(BED[0]), floor_pct=None, note="the fan mixes it"),
                 dict(kg=kg, place="the same box, fan off: falls into the rooms", mixed_pct=mix(ROOM), floor_pct=100 * plume(1.5, kg), note="arrives at the room floor"),
                 dict(kg=kg, place="box only 0.6 m over the floor, under the step", mixed_pct=mix(ROOM), floor_pct=100 * plume(.6, kg), note=""),
                 dict(kg=kg, place="garden unit in a box in the rooms, fan on, garden with two openings of 1,000 cm2", mixed_pct=100 * leak(.10, kg=kg)[0], floor_pct=None, note="garden 5 K warmer: %.0f" % (100 * leak(.10, kg=kg, warm=5.0)[0])),
                 dict(kg=kg, place="the same, garden closed", mixed_pct=mix(4.2), floor_pct=None, note=""),
                 dict(kg=kg, place="rooms and shut bed space, fast leak in one minute, fan off", mixed_pct=mix(ROOM), floor_pct=100 * plume(1.5, kg, 1.0), note="")]
    T = pd.DataFrame(rows).round(dict(mixed_pct=0, floor_pct=0)); T.to_csv(H.HERE / "leak_places.csv", index=False, lineterminator="\n"); print(T.to_string(index=False)); print("oxygen in the bed space, %", 20.9 * (1 - .60 / GAS / BED[0]), "most kg for 25% mixed there", .25 * LFL * BED[0])
