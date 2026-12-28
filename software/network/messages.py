# SPDX-License-Identifier: GPL-3.0-or-later
"""Messages from the home server to people's phones. One way only: nothing that comes back can do anything in the house.
The text is made from a fixed list, so that no name, place, address or picture can slip into a message that passes through other people's computers.
People's safety does not hang on this. The separate heat alarm has its own battery, thermometer and phone link (DEC-025)."""
TEXT = {      # key: (level, words). 3 danger, 2 needs somebody, 1 for information
    "emergency": (3, "ALARM in the house: smoke, gas, carbon monoxide, bad air or a battery fault. Do not go in."), "person": (3, "Somebody pressed the emergency button in the house. Go and look, and call for help."), "heat": (3, "Cooling lost or rooms too warm. Get people and pets out."), "cold": (3, "No heat. Somebody must come. In deep frost everybody leaves within 2 hours."), "storm": (3, "Dangerous wind at the house. Go to a solid building."),
    "leak": (2, "Leak found. Water is shut off."), "water": (2, "Do not drink from the taps. Use the sealed bottles."), "battery": (2, "Battery low. Outside power needed."), "waste": (2, "Waste tank nearly full."), "dry": (2, "Plants without water."), "silent": (2, "A controller does not answer."), "bus": (2, "The server cannot hear the controllers."),
    "mode": (1, "Mode changed."), "update": (1, "An update is ready. It is only put in by hand."), "login": (2, "A new device has signed in."), "quiet": (1, "Internet goes off as planned."), "back": (1, "Internet is back."),
    "rest": (1, "The home server and the dish rest until morning to save the battery. Until then no warning reaches your phone, and calls need a phone with its own signal. Alarm boxes and panel stay awake; an alarm that calls people out starts the server again.")}
KEEP = 200               # messages kept while there is no internet; the oldest unimportant ones go first
BEAT_S, MISSED_S, FRESH_S = 300, 1200, 10


class Outbox:
    """Kept on disk by the caller (`state` is plain data). A message leaves the box only when the service has confirmed it."""
    def __init__(self, state=None): self.box = list(state or [])
    def put(self, now, key):
        if key not in TEXT: raise KeyError(key)                                     # free text is refused on purpose
        old = next((m for m in self.box if m["key"] == key), None)
        if old: old["count"] += 1; old["last"] = now
        else: self.box.append({"key": key, "at": now, "last": now, "count": 1})
        while len(self.box) > KEEP: self.box.remove(min(self.box, key=lambda m: (TEXT[m["key"]][0], m["at"])))
    def send(self, now, deliver):
        """Danger first, then the oldest. `deliver(level, text)` returns True when the service has taken it."""
        for m in sorted(self.box, key=lambda m: (-TEXT[m["key"]][0], m["at"])):
            level, words = TEXT[m["key"]]; late = now - m["at"]
            note = f" It began {round(late / 60)} min ago; the message was held up." if late > 120 else ""
            if m["count"] > 1: note += f" {m['count']} times."
            if not deliver(level, words + note): return False
            self.box.remove(m)
        return True


def beat(now, last_status):
    """The sign of life that goes out every five minutes. None when the server itself has not heard the controllers: a server that is alive in front of a dead house must not say that all is well."""
    return {"alive": True} if last_status is not None and 0 <= now - last_status <= FRESH_S else None


def watcher(now, last_beat, quiet_until=0):
    """Runs somewhere outside the house. Silence is the alarm: `True` means tell the people."""
    return now > quiet_until + MISSED_S * (quiet_until > 0) and now - last_beat > MISSED_S
