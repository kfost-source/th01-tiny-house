# SPDX-License-Identifier: GPL-3.0-or-later
"""How one controller takes a new program and finds its way back. A model of its flash memory and start code, for tests; the real one must pass the same tests.
Two places for programs, A and B. The running one is never written. A new one starts on trial: unless a person confirms it after the relay test,
a restart after its tries, or an hour, goes back to the old one by itself. A program that nobody ever confirmed is never used as the way back. `cut` lets a test pull the plug after any single write."""
from release import right_image


class PowerCut(Exception): pass


class Flash:
    """Everything that survives a power cut. Each write is one step, and any step can be the last."""
    def __init__(self, slot_a, floor=0):
        self.slot = {"A": slot_a, "B": None}                        # each: {"manifest", "sig", "image"} or None, or half written
        self.good = "A"; self.trial = None; self.tries = 0          # one small record, written in one piece (two copies with a count, in the real chip)
        self.confirmed = ("A",); self.struck = ()                      # places whose program a person has confirmed; keys no longer trusted
        self.floor = floor; self.writes = 0; self.cut = None
    def _w(self):
        self.writes += 1
        if self.cut is not None and self.writes > self.cut: raise PowerCut
    def erase(self, s): self._w(); self.slot[s] = None
    def program(self, s, x):
        n = len(x["image"]); half = n // 2
        self._w(); self.slot[s] = {**x, "image": x["image"][:half]}
        self._w(); self.slot[s] = dict(x)
    def record(self, **k): self._w(); self.__dict__.update(k)


class Controller:
    TRIES, TRIAL_H = 2, 1
    def __init__(self, name, hardware, keys, flash): self.name, self.hw, self.keys, self.f = name, hardware, keys, flash; self.running = None; self.outputs = False
    def bad(self, x): return "empty" if not x else right_image(x["manifest"], x["sig"], [k for k in self.keys if k not in self.f.struck], self.name, self.hw, x["image"], self.f.floor)
    def start(self):
        """Start code, in the part of the chip that no update touches. Outputs stay off, so the relays rest at the hard-wired default, until a checked program runs."""
        f = self.f; self.running = None; self.outputs = False
        if f.trial:
            if f.tries < self.TRIES and not self.bad(f.slot[f.trial]): f.record(tries=f.tries + 1); self.running = f.trial
            else: f.record(trial=None, tries=0)
        if not self.running:
            other = "B" if f.good == "A" else "A"
            self.running = next((s for s in (f.good, other) if s in f.confirmed and not self.bad(f.slot[s])), None)       # a damaged good one: the other, if it is whole and was once confirmed
        self.outputs = self.running is not None; return self.running
    def number(self): return self.f.slot[self.running]["manifest"]["number"] if self.running else None
    def take(self, new):
        """Writes the new program beside the running one. Refuses before the first write."""
        f = self.f
        if f.trial: return "one is on trial already"
        why = self.bad(new)
        if why: return why
        if new["manifest"]["number"] == self.number(): return "already running"
        if self.running and self.running not in f.confirmed: return "the running program was never confirmed: restart first"
        if self.running and self.running != f.good: f.record(good=self.running)                  # the good one was damaged: the confirmed spare that runs takes its rank, the damaged place gets the new program
        s = "B" if f.good == "A" else "A"; f.record(confirmed=tuple(x for x in f.confirmed if x != s)); f.erase(s); f.program(s, new)
        if self.bad(f.slot[s]): return "did not arrive whole"
        f.record(trial=s, tries=0); return None
    def confirm(self, relay_test_ok, person):
        """After the start on trial: outputs drop when the watchdog is starved, and a person has seen it. Only then is the new one the good one."""
        if not self.running or self.running != self.f.trial or not (relay_test_ok and person): return False
        f = self.f; m = f.slot[self.running]["manifest"]
        f.record(good=self.running, trial=None, tries=0, confirmed=tuple({*f.confirmed, self.running}), struck=tuple({*f.struck, *map(bytes.fromhex, m.get("strike", ()))})); return True
    def clock(self, hours_on_trial):
        """An hour without a yes counts as a no: restart into the old program."""
        if self.running and self.running == self.f.trial and hours_on_trial >= self.TRIAL_H: self.f.record(trial=None, tries=0); self.start()
    def go_back(self):
        """A person's wish: the old program again, at once, by a restart. Works while it is still there and not under the floor."""
        f = self.f; s = "B" if self.running == "A" else "A"
        if f.trial and self.running == f.good: f.record(trial=None, tries=0); return None         # not started yet: just forget it
        if s not in f.confirmed: return "nobody ever confirmed the other program"
        if self.bad(f.slot[s]): return self.bad(f.slot[s])
        f.record(good=s, trial=None, tries=0); self.start(); return None
    def raise_floor(self, number):
        """Only after a dangerous fault in old releases: nothing under this number starts any more. The running, confirmed program must be at least that new."""
        if self.running != self.f.good or self.number() < number or number < self.f.floor: return False
        self.f.record(floor=number); return True
