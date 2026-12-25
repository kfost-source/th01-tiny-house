# SPDX-License-Identifier: GPL-3.0-or-later
"""Finished flat batteries of 51.2 V: how many make about 27 kWh in two equal halves, and what do they weigh and cover?
  python sim/battery-box/flat_packs.py      Hand sums. Sources of every size: reports/gate-2/battery-flat-packs.md"""
BAY = (2450.0, 1380.0)           # length x 800 to 3,250 and width between the rails, mm (coordinator's figures); axle tubes and a cross-member cut it in three
BAYS_MM = (1021, 770, 610)       # free lengths ahead of, between and behind the axle tubes, by the pack thread's first drawing
PACKS = {                        # length, width, height mm; kg; kWh; pieces in a half
    "RoyPow MBmax14.3H": ((800, 465, 247), 112, 14.34, 1), "EPT Svenner 48 V": ((810, 425, 250), 102, 14.3, 1), "EPT Svenner II": ((810, 425, 250), 111, 16.1, 1),
    "RoyPow S51150A-A": ((800, 360.4, 218), 65, 7.68, 2), "RoyPow S51230L": ((532, 563, 295.5), 95, 11.78, 1), "Expion360 Edge 60": ((558, 450, 105), 30.4, 3.07, 4),
    "Transfluid 51 V": ((605, 630, 281), 112, 10.7, 1), "Trophy 48V220C-1": ((810, 510, 222), 114, 11.26, 1), "AllSpark chassis mount": ((550, 300, 200), 51.3, 5.12, 3),
    "Epoch 48 V 150 Ah": ((504, 390, 250), 61, 7.68, 2), "RoyPow S51105L-Z": ((460, 334, 232), 43, 5.38, 3), "US Battery 48V105": ((443, 320, 262), 42, 5.38, 3),
    "Dakota 48 V 105 Ah": ((519.8, 275.3, 243.5), 45, 5.38, 2), "Trojan OnePack 105": ((544, 355, 234), 54, 5.38, 2), "MG RS230 Marine": ((653, 389, 288), 95, 11.8, 1), "Victron SuperPack NG 100": ((871, 198, 173), 41, 5.12, 3)}


HALF_BAY = (463, 1126, 250)      # room for the batteries of one half: along the house, across it, high; pack thread, 2026-12-25 05:04


def fits(name):
    """Most pieces of one kind in a half bay, standing as they are, turned either way: (count, layers, mm of height to spare). Bare cases only: no terminals, cables, vents or tolerances."""
    (a, b, c), *_ = PACKS[name]; x, y, z = HALF_BAY; layers = int(z // c) if name.startswith("Expion360") else int(c <= z)      # only the Edge may lie in layers by its manual's freedom of position
    return max(int(x // u) * int(y // v) for u, v in ((a, b), (b, a))) * layers, layers, z - c * max(layers, 1)


def sums(name):
    (a, b, c), kg, kwh, n = PACKS[name]; return dict(pieces=2 * n, kwh=2 * n * kwh, kg=2 * n * kg, height=c, floor_m2=2 * n * a * b / 1e6, share=2 * n * a * b / (BAY[0] * BAY[1]), kg_kwh=kg / kwh)


if __name__ == "__main__":
    for k in PACKS: s = sums(k); print(f"{k}: {s['pieces']} pieces, {s['kwh']:.1f} kWh, {s['kg']:.0f} kg, {s['height']} mm high, {s['floor_m2']:.2f} m2 = {s['share']:.0%} of the bay, {s['kg_kwh']:.1f} kg/kWh; half bay takes {fits(k)}")
