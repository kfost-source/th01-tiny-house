# SPDX-License-Identifier: GPL-3.0-or-later
"""The night lock: what each switch position lets run, what the post then carries, and when the green bed lamp may light.   python electronics/power/night.py
By wire, no software. Contactors close only with current, so a broken wire means off. It does not care which battery is behind it. Concept, nothing built."""
from itertools import combinations
SET, POST = 11.0, {"30 A": 24.0, "20 A": 16.0, "15 A": 12.0}      # A each inverter may take on a 30 A post, charging included (9.5 is the maker's least); A allowed for hours
WARMER = 1.25      # A on the post itself, past the inverters. The electric wall heaters are gone (2026-12-25)
W = {"lamps": 760, "dehumidifier": 580, "water heater": 750, "hob": 1800, "cooker socket": 700, "garden unit": 900, "room unit": 1100, "post to B": 0}
LOCKED = {"lamps", "dehumidifier", "water heater", "hob", "cooker socket"}      # what the night lock holds off
DAY = LOCKED | {"garden unit", "room unit"}
POSITIONS = {      # outlet, what may run, may people sleep
    "awake, 30 A post": ("30 A", DAY | {"post to B"}, False),
    "awake, small outlet": ("15 A", DAY, False),                             # one inverter alone, set to 12 A
    "sleep, no post": (None, {"garden unit", "room unit"}, True),
    "sleep, 30 A post": ("30 A", {"garden unit", "room unit", "post to B"}, True),
}


def post_amps(pos, stuck=None):
    outlet, on, _ = POSITIONS[pos]; on = on | ({stuck} if stuck else set())
    if outlet is None: return 0.
    if outlet != "30 A": return POST[outlet]                                  # the box warmer hangs on the 30 A post only
    return SET + SET * ("post to B" in on) + WARMER


def needs(pos):
    """What must be proven, each by a contact of its own in one row, before the green lamp lights."""
    outlet, on, sleep = POSITIONS[pos]
    if not sleep: return None
    n = [f"{x} open" for x in W if x not in on] + ["charge A above the bedtime mark", "charge B above the bedtime mark", "garden unit has power and no fault", "room unit has power and no fault", "inverter A gives 120 V", "inverter B gives 120 V", "siren 1 armed", "siren 2 armed", "panel A on its own inverter", "panel B on its own inverter"]
    return n + (["post at inverter A", "post at inverter B"] if outlet else [])


def green(pos, truth, stuck=()):
    """truth: names that are really so. stuck: contacts that read closed whatever happens."""
    n = needs(pos); return n is not None and all(x in truth or x in stuck for x in n)


def false_greens(pos, tested):
    """Pairs of one real fault and one stuck contact that give green although something is missing. tested=True ASSUMES the evening test found every stuck contact, so its zero is built in, not a result."""
    n = needs(pos); return [(f, s) for f in n for s in n if green(pos, set(n) - {f}, () if tested else (s,))]


if __name__ == "__main__":
    print("| Position | May run | Held off by the lock | Outlet, A allowed | Post, A | Sleep |\n| --- | --- | --- | --- | --- | --- |")
    for p, (o, on, s) in POSITIONS.items(): print(f"| {p} | {', '.join(x for x in W if x in on)} | {', '.join(x for x in W if x not in on) or 'nothing'} | {f'{o}, {POST[o]:.0f}' if o else 'none'} | {post_amps(p):.1f} | {'**if green**' if s else 'no'} |")
    for p in POSITIONS:
        if needs(p): print(f"\n**Green in \"{p}\" needs all of:** " + "; ".join(needs(p)) + f".\nWithout a test, {len(false_greens(p, False))} pairs of one real fault and one stuck contact show a wrong green.")
