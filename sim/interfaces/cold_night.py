# SPDX-License-Identifier: GPL-3.0-or-later
"""How long the battery carries the house after the cold night alarm sounds. Hand sum, CALCULATED from ASSUMED values and the climate study's heat loss.
  python3 sim/interfaces/cold_night.py"""
LOSS = 1789 / 43                         # W per K, backup heat study: 1,789 W hold 18 C at -25 C, heat recovery running (sim/moisture/backup_heat.json)
HALF = 23.6 / 2                          # kWh in one battery half, one MG RS230 each (DEC-055), SOURCED; was 30.72 / 2 for six packs
COP = {-10: 2.0, -15: 1.7}               # heat for each unit of electricity, ASSUMED
OTHER = 500                              # W for fans, pumps, frost heaters, controls, ASSUMED
UNLOCKED = 1000                          # W more when garden lamps, drying and water heater are not locked off at night, ASSUMED
ROOM = 20


WALL = 23.6                              # kWh in both together, taken as usable from full to empty, ASSUMED; was 27
def full_night(out, share=1, more=0): return WALL * 1000 * share / (load(out) + more)      # h from full to empty; share: aged, one unit dead


def load(out, factor=1): return LOSS * (ROOM - out) / COP[out] * factor + OTHER
def hours(out, high, low, halves=2, factor=1, more=0): return HALF * halves * (high - low) / 100 * 1000 / (load(out, factor) + more)


AGED = .8                                # of the new capacity left, ASSUMED
SIREN_H = 4                              # hours of sound before it stops by itself, with lamps left on
CHAINS = {"alarm battery, siren 1 and second bed sounder": dict(taken=168, holds=197, ah=24, extra=3 * SIREN_H + .3 * 24),          # Wh; taken and holds from electrical (aged, 4 h of siren in it); W ASSUMED
          "bed alarm battery, siren 2 and shaker": dict(taken=34, holds=49, ah=6, extra=5 * SIREN_H * 3 / 8 + .3 * 24)}


def battery(c): need = c["taken"] + c["extra"]; return need, need * 1.25 * c["ah"] / c["holds"]      # Wh needed; Ah with a quarter to spare


# both climate units dead: two stores of heat, as in the house model (sim/moisture/house.py): what follows at once, and furniture and walls behind it
QUICK, SLOW, BETWEEN = 1.0e6, 2.5e6, 150      # J/K, J/K, W/K, ASSUMED there
INSIDE = 400                                 # W of two people and machines, ASSUMED
PILLOW = .9                                  # pillow over outdoors against room over outdoors: 16 C at the pillow with 20 in the room and -20 outside (climate study)


def cooling(out=-15, factor=1, quick=1, inside=INSIDE, walls=ROOM, minutes=400):
    """Pillow temperature each minute after both units die, C."""
    room, slow, got = ROOM, walls, []
    for _ in range(minutes * 6):
        q = BETWEEN * (slow - room); room += (q + inside - LOSS * factor * (room - out)) / (QUICK * quick) * 10; slow -= q / SLOW * 10; got.append(out + PILLOW * (room - out))
    return got[5::6]


def alarm_minute(t, warm=0):
    """15 C for 20 minutes, or 13 C at once: minutes after the units died, with a thermometer that reads too warm by so much."""
    return min(next(i for i, x in enumerate(t, 1) if x + warm <= 15) + 20, next(i for i, x in enumerate(t, 1) if x + warm <= 13))


HOUSES = {"as the house model": {}, "loses half as much again": dict(factor=1.5), "the same, and half the quick store": dict(factor=1.5, quick=.5), "the same, walls at 15 C and only 200 W inside": dict(factor=1.5, quick=.5, inside=200, walls=15)}


if __name__ == "__main__":
    print(f"-15 C: {load(-15):.0f} W")
    for high in (80, 50): print(f"  from {high} to 35 %, first unit off: new {hours(-15, high, 35):.1f} h, aged {AGED * hours(-15, high, 35):.1f}, aged and half as much heat loss again {AGED * hours(-15, high, 35, 2, 1.5):.1f}")
    for high in (80, 50): print(f"  the same with {UNLOCKED} W more: new {hours(-15, high, 35, more=UNLOCKED):.1f} h, aged and half as much heat loss again {AGED * hours(-15, high, 35, 2, 1.5, UNLOCKED):.1f}")
    for n, c in CHAINS.items(): w, ah = battery(c); print(f"{n}: {w:.0f} Wh needed, {c['holds']} there with {c['ah']} Ah; ask for {ah:.0f} Ah")
    for name, k in HOUSES.items():
        t = cooling(**k)
        for warm in (0, 2): m = alarm_minute(t, warm); print(f"both units dead at -15 C, {name}, thermometer {warm} K too warm: pillow {t[0]:.1f} C at first, alarm after {m} min at {t[m - 1]:.1f} C; 20 min later {t[m + 19]:.1f}, 2 h later {t[m + 119]:.1f} C")
