# SPDX-License-Identifier: GPL-3.0-or-later
"""Fire outside: the program of the small siren board for heat under and beside the house (SAF-49). It has its own battery and hangs on no other controller and no home server.
Concept only, nothing is chosen, built or tested. Electrical owns the board, the road study the places of the sensors. All limits stand in settings.yaml under `under_house`.
Inputs: one closed loop of thermal switches for each battery half (an open loop is heat or a broken wire, both are loud), a measuring air sensor at each wheel, a measuring sensor in each hub, the battery gas contact.
The board decides about the siren, the lit bed window and the words. What the siren's wires then do, the bed door and every fan, is done by relays and stands in the simulated house, not here."""
from pathlib import Path
import yaml
C = yaml.safe_load((Path(__file__).parent / "settings.yaml").read_text(encoding="utf-8"))["under_house"]
WHEELS = ("left_front", "left_rear", "right_front", "right_rear")
AWAY_FROM = {"left": "right", "right": "left"}


class Board:
    def __init__(self, memory=None): self.nvm = memory if memory is not None else {}; self.was = True; self.seen = {}      # a button that is down at the start counts as jammed

    def twice(self, key, hot):
        """Heat counts when two readings in a row say so."""
        self.seen[key] = self.seen.get(key, 0) + 1 if hot else 0; return self.seen[key] >= 2

    def step(self, loops, air, hubs, button=False, test_days=0, gas=False, air_2=None):
        """loops: {"A": closed?, "B": closed?}; air and hubs: {wheel: degC or None}. air_2: the second set of air sensors, the hotter one counts (wiring sheet E8: a set of its own for each alarm board). Returns what the board does."""
        why, sides, dead = [], set(), []
        for k in ("A", "B"):
            if self.twice(k, loops.get(k) is not True): why.append(f"heat at battery {k}, or its wire is broken")
        ok = lambda v: v is not None and -50 < v < 400; sets = [air] + ([air_2] if air_2 is not None else [])
        odd = [w for w in WHEELS if len(sets) == 2 and all(ok(x.get(w)) for x in sets) and abs(sets[0][w] - sets[1][w]) > C["air_apart_k"]]; mute = [w for w in WHEELS if any(not ok(x.get(w)) for x in sets)]
        air = {w: max((x[w] for x in sets if ok(x.get(w))), default=None) for w in WHEELS}
        good = {w: v for w, v in hubs.items() if v is not None and -50 < v < 400}
        for w in WHEELS:
            v = air.get(w); hub = good.get(w); rest = sorted(x for k, x in good.items() if k != w); name = w.replace("_", " "); known = v is not None and -50 < v < 400
            if w in mute: dead.append(f"air sensor at the {name} wheel")
            elif w in odd: dead.append(f"two air sensors at the {name} wheel that agree")
            if self.twice(f"air {w}", known and v >= C["air_c"]): why.append(f"heat at the {name} wheel"); sides.add(w.split("_")[0])
            if hub is None: dead.append(f"sensor in the {name} hub")
            if self.twice(f"hub {w}", hub is not None and (hub > C["hub_c"] or bool(rest) and hub > rest[(len(rest) - 1) // 2] + C["hub_over_others_k"])): why.append(f"hot hub, {name}"); sides.add(w.split("_")[0])
        fresh = bool(button) and not self.was; self.was = bool(button)
        if why: self.nvm.update(why=sorted(set(self.nvm.get("why", [])) | set(why)), sides=sorted(set(self.nvm.get("sides", [])) | sides), gas=bool(self.nvm.get("gas") or gas))
        elif fresh and not any(self.seen.values()): self.nvm.clear()      # only a fresh press, and only when it is cool again
        elif self.nvm.get("why") and gas: self.nvm["gas"] = True
        why, sides = self.nvm.get("why", []), self.nvm.get("sides", [])
        # which bed window lights: away from the burning wheel; the door side when only a battery loop has tripped; both blink when both sides burn or battery gas sounds as well
        blind = {x for w in WHEELS if w in mute or w in odd and air[w] < C["air_c"] or w not in good for x in ("left", "right") if w.startswith(x)}      # a side with a dead sensor is never shown as the clean one
        light = None if not why else "both" if len(sides) == 2 or self.nvm.get("gas") or (AWAY_FROM[sides[0]] in blind if sides else blind) else AWAY_FROM[sides[0]] if sides else C["door_side"]
        way = {None: "", "both": "Both bed windows blink: take the one with less glow and smoke"}.get(light, f"In bed: out by the lit window, {light} side")
        text = ["FIRE OUTSIDE, WAKE UP AND GET OUT: " + "; ".join(why) + ". " + way + ". Awake in the rooms: the front door only if no wheel burns on that side"] if why else []
        return {"siren": bool(why), "window_light": light, "text": text, "night_no": [f"no signal from the {x}" for x in dead] + ([] if test_days is not None and test_days <= C["test_every_days"] else ["the monthly test under the house is overdue"])}
