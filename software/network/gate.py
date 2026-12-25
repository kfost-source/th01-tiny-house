# SPDX-License-Identifier: GPL-3.0-or-later
"""Proposal for the gateway between the home server and the control bus: the word filter of software/control/logic.py plus a limit on how often.
The filter alone lets a hijacked server change the mode every second, and lets it ask for AWAY, which shuts the taps and lets the rooms fall to 10 C
around people who sleep (sim/network/hijack.py). So AWAY is set by hand on the knob when leaving, and the server may ask for three words. Runs in the gateway's own small controller, never on the server."""
WORDS = ("HOME", "SAVER", "WINTER")
GAP_S, PER_DAY = 900, 12                 # ASSUMED: a quarter of an hour between two changes, twelve in a day


class Gate:
    def __init__(self): self.last = None; self.times = []
    def __call__(self, now, message):
        """The word to put on the bus, or None. Repeating the word in force is always fine and costs nothing."""
        if not isinstance(message, dict) or set(message) != {"server_ask"} or not isinstance(message["server_ask"], str) or message["server_ask"] not in WORDS: return None
        w = message["server_ask"]
        if self.times and now < self.times[-1]: self.times = []          # the clock was set back
        self.times = [t for t in self.times if now - t < 86400]
        if w != self.last:
            if self.times and (now - self.times[-1] < GAP_S or len(self.times) >= PER_DAY): return self.last
            self.times.append(now); self.last = w
        return w
