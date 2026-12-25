# SPDX-License-Identifier: GPL-3.0-or-later
"""Heat under the house: the program of the small siren board at the bed. It has its own battery and hangs on no other controller and no home server.
Concept only, nothing is chosen, built or tested. Electrical owns the board, the road study the places of the sensors. All limits stand in settings.yaml under `under_house`.
Inputs: one closed loop of thermal switches for each battery half (an open loop is heat or a broken wire, both are loud), a measuring air sensor at each wheel, a measuring sensor in each hub."""
from pathlib import Path
import yaml
C = yaml.safe_load((Path(__file__).parent / "settings.yaml").read_text(encoding="utf-8"))["under_house"]
WHEELS = ("left_front", "left_rear", "right_front", "right_rear")
AWAY_FROM = {"left": "right", "right": "left"}


class Board:
    def __init__(self, memory=None): self.nvm = memory if memory is not None else {}; self.was = True      # a button that is down at the start counts as jammed

    def step(self, loops, air, hubs, button=False, test_days=0):
        """loops: {"A": closed?, "B": closed?}; air and hubs: {wheel: degC or None}. Returns what the board does."""
        why, sides, dead = [], set(), []
        for k in ("A", "B"):
            if loops.get(k) is not True: why.append(f"heat at battery {k}, or its wire is broken")
        good = {w: v for w, v in hubs.items() if v is not None and -50 < v < 400}
        for w in WHEELS:
            v = air.get(w); hub = good.get(w); rest = sorted(x for k, x in good.items() if k != w); name = w.replace("_", " ")
            if v is None or not -50 < v < 400: dead.append(f"air sensor at the {name} wheel")
            elif v > C["air_c"]: why.append(f"heat at the {name} wheel"); sides.add(w.split("_")[0])
            if hub is None: dead.append(f"sensor in the {name} hub")
            elif hub > C["hub_c"] or (rest and hub > rest[(len(rest) - 1) // 2] + C["hub_over_others_k"]): why.append(f"hot hub, {name}"); sides.add(w.split("_")[0])
        fresh = bool(button) and not self.was; self.was = bool(button)
        if why: self.nvm.update(why=sorted(set(self.nvm.get("why", [])) | set(why)), sides=sorted(set(self.nvm.get("sides", [])) | sides))
        elif fresh: self.nvm.clear()      # only a fresh press, and only when it is cool again
        why, sides = self.nvm.get("why", []), self.nvm.get("sides", [])
        light = AWAY_FROM[sides[0]] if len(sides) == 1 and not any("battery" in x for x in why) else None      # never a guess: heat at a battery, in the middle under the floor, has no side
        text = [] if not why else ["FIRE UNDER THE HOUSE, WAKE UP AND GET OUT: " + "; ".join(why) + (f". Leave on the {light} side" if light else ". SIDE NOT KNOWN: look before you climb out")]
        return {"siren": bool(why), "voice": None if not why else "under the house" if light else "under the house, side not known", "window_light": light, "shut_bed_door": bool(why), "text": text,
                "night_no": [f"no signal from the {x}" for x in dead], "night_warn": ["the monthly test under the house is overdue"] if test_days is None or test_days > C["test_every_days"] else []}
