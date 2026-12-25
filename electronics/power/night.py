# SPDX-License-Identifier: GPL-3.0-or-later
"""The night lock: what each switch position lets run, what the post then carries, and when the green bed lamp may light.   python electronics/power/night.py
By wire, no software. Contactors close only with current, so a broken wire means off. It does not care which battery is behind it. Concept, nothing built."""
from itertools import combinations
SET, POST = 11.0, {"30 A": 24.0, "20 A": 16.0, "15 A": 12.0}      # A each inverter may take on a 30 A post, charging included (9.5 is the maker's least); A allowed for hours
WARMER, HEAT2 = 1.25, 10.7      # A on the post itself, past the inverters
W = {"lamps": 760, "dehumidifier": 580, "water heater": 750, "hob": 1800, "cooker socket": 700, "garden unit": 900, "room unit": 1100, "heater 1": 1000, "heater 2": 1250, "post to B": 0}
LOCKED = {"lamps", "dehumidifier", "water heater", "hob", "cooker socket"}      # what the night lock holds off
DAY = LOCKED | {"garden unit", "room unit"}
POSITIONS = {      # outlet, what may run, may people sleep
    "awake, 30 A post": ("30 A", DAY | {"post to B"}, False),
    "awake, small outlet": ("15 A", DAY, False),                             # one inverter alone, set to 12 A
    "awake, electric heaters": ("30 A", {"heater 1", "heater 2", "hob"}, False),
    "sleep, no post": (None, {"garden unit", "room unit"}, True),
    "sleep, 30 A post": ("30 A", {"garden unit", "room unit", "post to B"}, True),
}


def post_amps(pos, stuck=None):
    outlet, on, _ = POSITIONS[pos]; on = on | ({stuck} if stuck else set())
    if outlet is None: return 0.
    if outlet != "30 A": return POST[outlet]                                  # box warmer and heater 2 hang on the 30 A post only: their contactor stays open here
    return SET + SET * ("post to B" in on) + WARMER + HEAT2 * ("heater 2" in on)


def needs(pos):
    """What must be proven, each by a contact of its own in one row, before the green lamp lights."""
    outlet, on, sleep = POSITIONS[pos]
    if not sleep: return None
    n = [f"{x} open" for x in W if x not in on] + ["charge A above the night's mark", "charge B above the night's mark", "a climate unit draws current", "siren 1 armed", "siren 2 armed", "panel A on its own inverter", "panel B on its own inverter"]
    return n + (["post at inverter A", "post at inverter B"] if outlet else [])


def green(pos, truth, stuck=()):
    """truth: names that are really so. stuck: contacts that read closed whatever happens."""
    n = needs(pos); return n is not None and all(x in truth or x in stuck for x in n)


def false_greens(pos, tested):
    """Pairs of one real fault and one stuck contact that give green although something is missing. The evening test opens every contact once and must see the lamp go dark; a contact found stuck means no sleep."""
    n = needs(pos); return [(f, s) for f in n for s in n if green(pos, set(n) - {f}, () if tested else (s,))]


if __name__ == "__main__":
    print("| Position | May run | Held off by the lock | Outlet, A allowed | Post, A | Sleep |\n| --- | --- | --- | --- | --- | --- |")
    for p, (o, on, s) in POSITIONS.items(): print(f"| {p} | {', '.join(x for x in W if x in on)} | {', '.join(x for x in W if x not in on) or 'nothing'} | {f'{o}, {POST[o]:.0f}' if o else 'none'} | {post_amps(p):.1f} | {'**if green**' if s else 'no'} |")
    for p in POSITIONS:
        if needs(p): print(f"\n**Green in \"{p}\" needs all of:** " + "; ".join(needs(p)) + f".\nOne real fault and one contact stuck closed: {len(false_greens(p, False))} pairs show a wrong green without the evening test, {len(false_greens(p, True))} after it.")
    print("\nStuck contactor in \"sleep, 30 A post\": heater 2 brings the post to", round(post_amps("sleep, 30 A post", "heater 2"), 1), "A")
