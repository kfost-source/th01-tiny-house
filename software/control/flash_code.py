# SPDX-License-Identifier: GPL-3.0-or-later
"""The battery box's flash code, read and kept by the alarm board (reports/gate-3/wiring-plans.md, "Reset"; wiring 0110818c).
After a trip the lamp of the maker's box flashes a number for ten minutes and then goes dark, and the number is gone. By then people stand outside. So the alarm board counts the flashes, writes the number into its lasting memory
and says who may start that half again. Until a harmless number is known, its contact in the START line stays open. It starts nothing itself.
Concept only, nothing is chosen, built or tested. What the numbers mean comes from the maker's manual, read in a machine summary; how long a flash and a pause last is not known. Limits: settings.yaml, `flash_code`."""
from pathlib import Path
import yaml
C = yaml.safe_load((Path(__file__).parent / "settings.yaml").read_text(encoding="utf-8"))["flash_code"]
START, NEVER = "start", "professional"
MEANING = {8: (START, "its stop line was open: main or red switch, service plug, heat in the bay or gas. Only when that cause is known and gone"), 5: (START, "its filling had not finished. Once more"), 4: (NEVER, "a cell is too hot or too cold"), 3: (NEVER, "its voltage is too low or too high, and nothing can charge it"),
           **dict.fromkeys((2, 6, 7, 9, 10, 11, 12, 13), (NEVER, "a fault in the battery or its box, or a blown fuse"))}


class Reader:
    """One for each half. `step` wants the lamp at least five times a second while a half is off."""
    def __init__(self, half, memory=None): self.half = half; self.nvm = memory if memory is not None else {}; self.edge = None; self.lit = None; self.n = 0; self.groups = []; self.whole = False

    def count(self, now, lamp):
        """The number, once two whole groups in a row agree. The first group may have begun before anybody looked and never counts."""
        if lamp is None: self.lit = None; self.groups = []; self.whole = False; self.n = 0; return None
        if lamp != self.lit: self.n += lamp and self.lit is not None; self.lit, self.edge = lamp, now
        elif lamp and now - self.edge > C["steady_s"]: self.n = 0; self.groups = []; self.whole = False      # steady: no code
        elif not lamp and now - self.edge > C["pause_s"]:
            if self.n and self.whole: self.groups = (self.groups + [self.n])[-2:]
            self.n = 0; self.whole = True
        return self.groups[0] if len(self.groups) == 2 and self.groups[0] == self.groups[1] and self.groups[0] in MEANING else None

    def tripped(self, now):
        """The half has dropped out and nobody has switched it off."""
        self.nvm["trips"] = [t for t in self.nvm.get("trips", []) if 0 <= now - t < C["again_s"]] + [now]; self.nvm.update(off=True, at=now, code=None); self.edge = self.lit = None; self.n = 0; self.groups = []; self.whole = False

    def step(self, now, lamp, runs, by_hand=False):
        """`runs`: the contact of our own cut-off, None for a broken wire. `by_hand`: main or red switch. Returns the contact in the START line and the words."""
        if now < self.nvm.get("clock", now): self.nvm["trips"] = [now] * len(self.nvm.get("trips", [])); self.nvm["at"] = now      # a clock that started anew: the trips count from now
        self.nvm["clock"] = now
        if runs is True: self.nvm["off"] = False; self.nvm["ran"] = True
        elif not self.nvm.get("off") and self.nvm.get("ran", True) and not by_hand: self.tripped(now)
        elif not self.nvm.get("off") and by_hand: self.nvm["ran"] = False
        if not self.nvm.get("off"): return {"start_ok": True, "text": "", "reading": False}
        if self.nvm.get("code") is None and now - self.nvm["at"] <= C["gone_s"]: self.nvm["code"] = self.count(now, lamp)
        code, H = self.nvm.get("code"), self.half.upper(); again = len(self.nvm.get("trips", [])) > 1; reading = code is None and now - self.nvm["at"] <= C["gone_s"]
        if code is None: who, why = NEVER, "its flash code is still being read" if reading else "nobody has read its flash code"
        else: who, why = MEANING[code]
        if again: who, why = NEVER, f"it has tripped {len(self.nvm['trips'])} times within a day. {why}"
        name = f"battery {H}, flash code {code if code is not None else 'unknown'}: {why}. "
        return {"start_ok": who == START, "reading": reading, "text": name + ("Nobody goes in before an hour without smoke, smell, noise or alarm. Then one try" if who == START else "NOBODY STARTS IT, a professional has to look")}
