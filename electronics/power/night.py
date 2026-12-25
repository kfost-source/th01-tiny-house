# SPDX-License-Identifier: GPL-3.0-or-later
"""The night switch: what it lets run in each position, what the post then carries, and what one stuck contactor does.   python electronics/power/night.py
A switch by hand without software. Each contact lies in the coil line of a contactor that closes only with current, so a broken wire means off. Concept, nothing built."""
V, POST = 120.0, 24.0           # V; A allowed for hours on a 30 A post
SET = 11.0                      # A each inverter may take from the post, charging included. The maker's lowest with battery support is 9.5 for 3,000 VA units
DIRECT = {"heater 2": 1250 / V + .3, "battery warmer": 150 / V}      # on the post itself, past the inverters; 10.7 A for the real 1,250 W heater
SWITCHED = ("lamps", "dehumidifier", "water heater", "garden unit", "room unit", "heater 1", "heater 2", "post to inverter B")
W = {"lamps": 760, "dehumidifier": 580, "water heater": 750, "garden unit": 900, "room unit": 1100, "heater 1": 1000, "heater 2": 1250}
MODES = {                       # what may run
    "awake": {"lamps", "dehumidifier", "water heater", "garden unit", "room unit", "post to inverter B"},
    "sleep, no post": {"garden unit", "room unit"},
    "sleep on post, climate units": {"garden unit", "room unit", "post to inverter B"},
    "sleep on post, heaters": {"heater 1", "heater 2"},
}
# awake keeps the older locks for hob, cooker socket and heater 1; heater 1 by day only through them


def post_amps(mode, stuck=None):
    """Most the post carries for hours, A. An inverter never takes more than its setting."""
    on = MODES[mode] | ({stuck} if stuck else set())
    return 0. if mode == "sleep, no post" else SET + SET * ("post to inverter B" in on) + DIRECT["battery warmer"] + DIRECT["heater 2"] * ("heater 2" in on)


def proven(mode, stuck=None):
    """The bed lamp for this position lights only if every contactor that must be open is open, by its own mirror contact."""
    return stuck is None or stuck in MODES[mode]


if __name__ == "__main__":
    print("| Night switch | May run | Kept off | Post, A of 24 |\n| --- | --- | --- | --- |")
    for m, on in MODES.items(): print(f"| {m} | {', '.join(x for x in SWITCHED if x in on)} | {', '.join(x for x in SWITCHED if x not in on)} | {post_amps(m):.1f} |")
    print("\n| One contactor stuck closed | In position | Extra W | Post, A | Bed lamp |\n| --- | --- | --- | --- | --- |")
    for m in list(MODES)[1:]:
        for s in SWITCHED:
            if s not in MODES[m] and not (m == "sleep, no post" and s in ("heater 2", "post to inverter B")): a = post_amps(m, s); print(f"| {s} | {m} | {W.get(s, 0)} | {a:.1f}{' **too much**' if a > POST else ''} | {'lit' if proven(m, s) else 'dark'} |")
