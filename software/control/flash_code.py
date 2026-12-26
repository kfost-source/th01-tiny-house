# SPDX-License-Identifier: GPL-3.0-or-later
"""The battery box's flash code, read and kept by the alarm board (reports/gate-3/wiring-plans.md, "Reset"; wiring 0110818c).
After a trip the lamp of the maker's box flashes a number for ten minutes and then goes dark, and the number is gone. By then people stand outside. So the alarm board counts the flashes, writes the number into its lasting memory
and says who may start that half again. Until a harmless number is known, its contact in the START line stays open. It starts nothing itself.
Concept only, nothing is chosen, built or tested. What the numbers mean comes from the maker's manual, read in a machine summary; how long a flash and a pause last is not known. Limits: settings.yaml, `flash_code`."""
from pathlib import Path
import yaml
C = yaml.safe_load((Path(__file__).parent / "settings.yaml").read_text(encoding="utf-8"))["flash_code"]
START, NEVER = "start", "professional"
MEANING = {8: (START, "its stop line was open. Somebody switched it off"), 5: (START, "its filling had not finished. Once more"), 4: (NEVER, "a cell is too hot or too cold"), 3: (NEVER, "its voltage is too low or too high, and nothing can charge it"),
           **dict.fromkeys((2, 6, 7, 9, 10, 11, 12, 13), (NEVER, "a fault in the battery or its box, or a blown fuse"))}


class Reader:
    """One for each half. `step` wants the lamp at least five times a second while a half is off; when it looks more slowly than `look_s`, what it has counted is thrown away, because a slow look turns one number into another."""
    def __init__(self, half, memory=None): self.half = half; self.nvm = memory if memory is not None else {}; self.down = True; self.shine = None; self.forget()

    def forget(self): self.edge = self.lit = self.last = None; self.n = 0; self.groups = []; self.whole = False

    def count(self, now, lamp):
        """The number, once two whole groups in a row agree. The first group may have begun before anybody looked and never counts."""
        if lamp is None or self.last is not None and now - self.last > C["look_s"]: self.forget()
        self.last = now
        if lamp is None: return None
        if lamp != self.lit: self.n += lamp and self.lit is not None; self.lit, self.edge = lamp, now
        elif lamp and now - self.edge > C["steady_s"]: self.n = 0; self.groups = []; self.whole = False      # steady: no code
        elif not lamp and now - self.edge > C["pause_s"]:
            if self.n and self.whole: self.groups = (self.groups + [self.n])[-2:]
            self.n = 0; self.whole = True
        return self.groups[0] if len(self.groups) == 2 and self.groups[0] == self.groups[1] and self.groups[0] in MEANING else None

    def tripped(self, t):
        """The half has dropped out and nobody has switched it off."""
        self.nvm["trips"] = [x for x in self.nvm.get("trips", []) if t - x < C["again_s"]] + [t]; self.nvm["off"] = "trip"

    def step(self, now, lamp, runs, by_hand=False, start=False, danger=False, kept=False):
        """`runs`: the contact of our own cut-off, None for a broken wire. `by_hand`: main or red switch. `start`: somebody holds START. `danger`: heat, battery gas or water at the battery sounds on the board. `kept`: an alarm box still remembers one of these that no professional has cleared, None when no box answers. Returns the contact in the START line and the words."""
        m = self.nvm; m["t"] = t = m.get("t", 0.0) + min(300.0, max(0.0, now - m.get("clock", now))); m["clock"] = now      # its own count of seconds: a clock that is set, or starts anew, makes no day pass
        pressed = start and not self.down; self.down = bool(start)
        if danger: m["hurt"] = t      # heat, gas or water: remembered through a restart
        self.shine = (self.shine if self.shine is not None else t) if lamp is True and runs is True else None      # a contact that sticks closed beside a dark or flashing lamp proves nothing
        if self.shine is None and runs is True: m.pop("up", None)
        elif runs is True: m.setdefault("up", t)
        ran = t - m["up"] if "up" in m else 0.0
        if m.get("off") and ran >= C["proven_s"]: m.update(off=False, ran=True, bad=False, cleared=t if m.get("lock") else m.get("cleared"))      # it has run for minutes: a professional has started it, or the one start allowed has worked. A contact that bounces wipes nothing
        if runs is not True:
            m.pop("up", None)
            if m.get("off") and by_hand and ran >= C["ran_s"]:      # started, ran well, and switched off by hand once more: begins anew, but what only a professional may clear stays
                m.update(at=t, tries=0, tried=None, code=m["code"] if MEANING.get(m["code"], (START,))[0] == NEVER else None); self.forget()
            elif m.get("off") and ran >= C["bounce_s"] and not by_hand:      # started, and dropped out again: a trip like any other, and the one start is used up
                self.tripped(t); m["at"] = t; m["tries"] = max(1, m["tries"]); m["tried"] = t - C["gone_s"] - 1 if m["tried"] is None else m["tried"]; self.forget()
        elif m.get("off"): return {"start_ok": False, "text": "", "reading": False}
        else: m["ran"] = True
        if runs is not True and not m.get("off"):
            m.update(at=t, code=None, tries=0, tried=None); self.forget()
            if by_hand or not m.get("ran", True): m.update(off="hand", ran=False)
            else: self.tripped(t)
        if m.get("off") and t - m.get("hurt", -1e9) < C["gone_s"]: m["bad"] = True      # in the ten minutes before the half went off, or at any time since: only a professional, whoever switched it off (SAF-45)
        if not m.get("off"): return {"start_ok": True, "text": "", "reading": False}
        # it goes on reading as long as the lamp can flash, whoever switched off, and a new number takes the place of the old one. Never the other way round: what a professional has to look at stays so until the half runs
        look = t - max(m["at"], m["tried"] or 0) <= C["gone_s"]; seen = self.count(now, lamp) if look else None
        if seen is not None and seen != m["code"] and MEANING.get(m["code"], (START,))[0] == START and (m["code"] != 8 or m["off"] == "hand" or MEANING[seen][0] == NEVER):
            m["code"] = seen
            if m["off"] == "hand" and MEANING[seen][0] == NEVER: self.tripped(t)      # somebody hit the switch, and something was wrong all the same
        code, H = m["code"], self.half.upper(); trip = m["off"] == "trip"; trips = len([x for x in m.get("trips", []) if t - x < C["again_s"] and (trip or x > (m.get("cleared") or -1))])      # for a half switched off by hand only the trips since a professional has started it
        reading = look and code is None
        who, why = MEANING[code] if code is not None else (NEVER, "its flash code is still being read" if reading else "nobody has read its flash code")
        if trip and code == 8: who, why = NEVER, "its stop line opened and nobody switched it off: heat, gas, a service plug or an empty battery"      # SAF-45: one start by the owner only after they switched it off themselves, or after a filling that had not finished
        if m.get("bad"): who, why = NEVER, f"heat, gas or water sounded at the batteries. {why}"
        if kept is not False: who, why = NEVER, ("an alarm box remembers heat, gas or water at the batteries that no professional has cleared. " if kept else "no alarm box answers, so nobody knows whether heat or gas has sounded. ") + why
        if trips > 1: who, why = NEVER, f"it has tripped {trips} times within a day. {why}"
        most = 1; spent = (m["tries"] > most or m["tries"] == most and t - m["tried"] > C["gone_s"])      # one try, SAF-45. After ten minutes everything lets go by itself
        if pressed and who == START and not spent: m.update(tries=m["tries"] + 1, tried=t); spent = m["tries"] > most
        if spent and who == START: who, why = NEVER, f"it has been tried and does not run. {why}"
        m["lock"] = who == NEVER and not reading
        name = f"battery {H}, flash code {code if code is not None else 'unknown'}: {why}. "; quiet = not trip and (who == START or reading)
        return {"start_ok": who == START, "reading": look, "text": "" if quiet else name + ("Nobody goes in before an hour without smoke, smell, noise or alarm. Then one try" if who == START else "NOBODY STARTS IT, a professional has to look")}
