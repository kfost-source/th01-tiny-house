# SPDX-License-Identifier: GPL-3.0-or-later
"""How long the battery carries the house after the cold night alarm sounds. Hand sum, CALCULATED from ASSUMED values and the climate study's heat loss.
  python3 sim/interfaces/cold_night.py"""
LOSS = 1789 / 43                         # W per K, backup heat study: 1,789 W hold 18 C at -25 C, heat recovery running (sim/moisture/backup_heat.json)
HALF = 30.72 / 2                         # kWh in one battery half, six packs in all, SOURCED
COP = {-10: 2.0, -15: 1.7}               # heat for each unit of electricity, ASSUMED
OTHER = 500                              # W for fans, pumps, frost heaters, controls, ASSUMED
ROOM = 20


def load(out, factor=1): return LOSS * (ROOM - out) / COP[out] * factor + OTHER
def hours(out, high, low, halves=2, factor=1): return HALF * halves * (high - low) / 100 * 1000 / load(out, factor)


AGED = .8                                # of the new capacity left, ASSUMED
SIREN_H = 4                              # hours of sound before it stops by itself, with lamps left on
CHAINS = {"alarm battery, siren 1 and second bed sounder": dict(taken=168, holds=197, ah=24, extra=3 * SIREN_H + .3 * 24),          # Wh; taken and holds from electrical (aged, 4 h of siren in it); W ASSUMED
          "bed alarm battery, siren 2 and shaker": dict(taken=34, holds=49, ah=6, extra=5 * SIREN_H * 3 / 8 + .3 * 24)}


def battery(c): need = c["taken"] + c["extra"]; return need, need * 1.25 * c["ah"] / c["holds"]      # Wh needed; Ah with a quarter to spare


if __name__ == "__main__":
    for t in COP:
        print(f"{t} C: {load(t):.0f} W; from 90 to 40 % {hours(t, 90, 40):.1f} h; from 40 to 20 %, both halves and one half alone:")
        for name, k, f in (("new battery", 1, 1), ("aged", AGED, 1), ("aged, heat loss half as much again", AGED, 1.5)): print(f"  {name}: {k * hours(t, 40, 20, 2, f):.1f} h, {k * hours(t, 40, 20, 1, f):.1f} h")
    for n, c in CHAINS.items(): w, ah = battery(c); print(f"{n}: {w:.0f} Wh needed, {c['holds']} there with {c['ah']} Ah; ask for {ah:.0f} Ah")
