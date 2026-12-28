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


FORECAST = {"forecast_low": (-60, 50), "forecast_high": (-60, 60), "forecast_gust": (0, 90)}      # °C and m/s, the same as in software/control/logic.py
OLD_S = 900                              # the server says it again every 15 s; after a quarter of an hour of silence the forecast counts as untold. The controllers count the same time


class Weather:
    """The forecast that a person has typed in, or a weather service has told, on its way to the controllers. It is information. A high one warns people or calls them out, a low one ends no call that stands.
    The gateway counts the age of the gust by its own clock, so that a server which has stopped cannot make an old word look young."""
    def __init__(self): self.d = {}
    def __call__(self, now, message):
        """True when it was a forecast and has been kept."""
        if not isinstance(message, dict) or len(message) != 1: return False
        (k, x), = message.items()
        if k in FORECAST and x is None: self.d.pop(k, None); return True    # the answer was taken back
        if k not in FORECAST or type(x) not in (int, float): return False
        lo, hi = FORECAST[k]
        if k == "forecast_gust" and x > hi: x = hi                          # too high to be true counts as strong
        if not lo <= x <= hi: self.d.pop(k, None); return False             # nonsense must not leave the older, nicer number standing
        self.d[k] = (float(x), now); return True
    def words(self, now):
        """What belongs on the bus now: the numbers that are young enough, and the age of the gust as long as one is known."""
        self.d = {k: (x, min(t, now)) for k, (x, t) in self.d.items()}      # the clock was set back
        out = {k: x for k, (x, t) in self.d.items() if now - t <= OLD_S}
        return {**out, **({"forecast_gust_age_s": now - self.d["forecast_gust"][1]} if "forecast_gust" in self.d else {})}
