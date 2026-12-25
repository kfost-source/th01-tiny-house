# SPDX-License-Identifier: GPL-3.0-or-later
"""May we sleep here tonight? May we tow today? Advice for two pages of the screens. There are only two answers, "No" and "No reason found against it", and never a yes.
Whatever is missing, too old or not believable counts as no. Nothing here reaches the house: no lamp, no alarm, no switch. The limits come from the handbook (limits.py).
What the house cannot know a person tells it on the page. Such an answer is kept in memory only and has an age by a clock that nobody can set: a restart forgets it all."""
import math
import todo as T
NO, NONE = "No", "No reason found against it"; HOUR = 3600
FROST_C = 2.0              # forecast low that counts as a cold night: ICD-13, evening test. A frost line of 0 °C would leave no room for a forecast that is wrong by 2
WRONG_C, WRONG_MPH = 1.0, 5.0      # ASSUMED: so much colder, or windier, than the forecast says it can become, and the forecast is not believed
FULL_PCT = 90              # "both battery halves full at bedtime" on card 4; the figure is that of ICD-13
EMPTY_PCT = 2              # ASSUMED: what the level sensor of an empty tank may still say
WIND_KEEP = 3600           # the strongest wind measured in the last hour counts
# key: page, question, hours it counts (ASSUMED, but for the 14 hours of ICD-13), and for numbers the smallest, the largest, the unit
TICKS = {
    "s_storm": ("sleep", "No storm watch or warning, a solid building within 15 minutes is named, the vehicle is ready", 12),
    "s_ground": ("sleep", "Every painted loop straight; ground firm, dry and level, no rain or ice until morning", 14),
    "s_placed": ("sleep", "Unhitched, legs locked, prop under the neck, six anchors in and each pull-tested here", 168),
    "s_ways": ("sleep", "Both window ladders hang, both bed windows opened once, every way out clear", 14),
    "s_alarms": ("sleep", "Every alarm and the 30 mA sensor answered the test button", 168),
    "s_diesel": ("sleep", "Diesel heater off, and off all night. No electric heater on a 30 A post", 14),
    "s_room": ("sleep", "Cold night: the room climate unit blows warm", 14),
    "s_garden": ("sleep", "Cold night: the garden climate unit blows warm", 14),
    "s_lamps": ("sleep", "Cold night: alarm tested this evening, I see both green lamps NIGHT OK lit", 14),
    "t_storm": ("tow", "No storm watch or warning on the whole way", 3),
    "t_packed": ("tow", "Packed by the loading plan; tanks, garden and dosing machine done by the list", 24),
    "t_wheels": ("tow", "Tyre pressure and wheel nuts checked", 24),
    "t_hitched": ("tow", "Hitched by the list to its end: lift test, pull test, brakes, lamps", 4),
    "t_walk": ("tow", "Walked round: nobody and no animal inside, windows shut, I see the READY lamp lit", 4),
    "t_dry": ("tow", "Road dry, and no rain or ice on the way", 3)}
NUMBERS = {
    "s_low": ("sleep", "Lowest temperature until morning", 12, -76, 122, "°F"), "s_gust": ("sleep", "Strongest gust until morning, in mph", 12, 0, 200, "mph"),
    "t_gust": ("tow", "Strongest gust on the whole way today, in mph", 3, 0, 200, "mph"),
    "t_total": ("tow", "House on the scale, in lb", 24, 1000, 30000, "lb"), "t_hitch": ("tow", "Hitch weight on the scale, in lb", 24, 50, 10000, "lb")}
NET = {"n_low": ("", "", 6, -60, 50, "°C"), "n_gust": ("", "", 6, 0, 200, "mph")}      # from a weather service, only when the owner has added one
COLD_TICKS, SPEED_TICKS = ("s_room", "s_garden", "s_lamps"), ("t_dry",)
CARD = {"s_placed": "1-arriving", "s_ground": "1-arriving", "s_ways": "1-arriving", "s_alarms": "1-arriving", "s_diesel": T.COLD, "s_storm": T.STORM, "s_lamps": T.COLD, "t_packed": "8-packing-the-truck", "t_hitched": "7-hitching", "t_storm": T.STORM}
LEAVE, WIND = "2-before-driving-off", "10-sway-or-burst-tyre"
# alarms that are a nuisance and no reason to sleep elsewhere. Every other alarm is one, also one that nobody has thought of yet
CALM = ("waste tank", "grey tank", "garden tank low", "top up the garden water", "garden refill", "water goes to the garden", "loops low", "garden too hot", "PLANTS WITHOUT WATER", "strict saver chosen", "refrigerator switched off", "is not believed", "main meter reads low")
num = lambda x: x if type(x) in (int, float) and math.isfinite(x) else None
mph = lambda ms: ms / .44704


class Said:
    """What people have told the pages. `now` is always the clock that only counts up."""
    def __init__(self): self.d = {}
    def hear(self, now, words):
        """"SAY s_low -3.5", "SAY s_storm ON", "SAY s NEW". True when it was understood; nothing else changes anything."""
        p = words.split(" ")
        if len(p) != 3 or p[0] != "SAY": return False
        _, k, x = p
        if k in ("s", "t") and x == "NEW": self.forget(k); return True
        if k in TICKS and x in ("ON", "OFF"):
            if x == "ON": self.d[k] = (True, now)
            else: self.d.pop(k, None)
            return True
        if k in NUMBERS or k in NET:
            try: v = float(x)
            except ValueError: return False
            lo, hi, unit = {**NUMBERS, **NET}[k][3:6]
            if not lo <= v <= hi: self.d.pop(k, None); return False      # nonsense must not leave the older, nicer number standing
            self.d[k] = (round((v - 32) / 1.8, 3) if unit == "°F" else v, now); return True      # kept in °C
        return False
    def forget(self, page): self.d = {k: x for k, x in self.d.items() if not k.startswith(page + "_")}
    def age(self, now, k): return (now - self.d[k][1]) / HOUR if k in self.d else None
    def get(self, now, k):
        """The answer while it counts, else None."""
        a = self.age(now, k); return self.d[k][0] if a is not None and 0 <= a <= {**TICKS, **NUMBERS, **NET}[k][2] else None
    def show(self, now, k):
        """What goes back to the box or the number on the screen."""
        x = self.get(now, k); return ("ON" if x else "OFF") if k in TICKS else "None" if x is None else f"{round(x * 1.8 + 32, 1) if k == 's_low' else x:.9g}"
    def why(self, now, k): return "not told yet" if k not in self.d else f"told {self.age(now, k):.0f} hours ago, too old"


class Page:
    """Collects reasons, most pressing first."""
    def __init__(self, page, said, now): self.page, self.said, self.now, self.why, self.facts = page, said, now, [], []
    def no(self, title, do="", card=""): self.why.append({"title": title[:140], "do": do[:200], "card": card})
    def number(self, k, name, card=""):
        x = self.said.get(self.now, k)
        if x is None: self.no(f"{name}: {self.said.why(self.now, k)}", "Look it up and type it in below." if k.endswith(("low", "gust")) else "Weigh and type it in below.", card)
        return x
    def ticks(self, leave_out=()):
        for k, (page, words, *_) in TICKS.items():
            if page == self.page and k not in leave_out and not self.said.get(self.now, k): self.no(("Not told: " if k not in self.said.d else "Too old, look again: ") + words, "", CARD.get(k, LEAVE if page == "tow" else ""))
    def end(self, more=()):
        most = 9; n = len(self.why); why = self.why[:most] + ([{"title": f"{n - most} more reasons", "do": "They show when the ones above are gone.", "card": ""}] if n > most else [])
        return {"answer": NO if n else NONE, "count": n, "why": why, "facts": self.facts, "more": [] if n else list(more)}


def refuse(title, do="Believe the panel by the door and the printed cards."): return {"answer": NO, "count": 1, "why": [{"title": title, "do": do, "card": ""}], "facts": [], "more": []}


def house(p, v):
    """What the controllers report, the same for both pages."""
    if v.get("mode") in (None, "START", "EMERGENCY"): p.no("The house is in Emergency" if v.get("mode") == "EMERGENCY" else "The house does not say which mode it is in", "Read the panel by the door.")
    if v.get("emergency") or v.get("emergency") is None: p.no("Emergency on the panel" if v.get("emergency") else "Emergency lines: the house does not report them", "Page Now, then the card.")
    for a in v.get("alarms") or ():
        lv, do, card = T.rule(a)
        if lv == T.DANGER or not any(w in a for w in CALM): p.no("Alarm: " + a[:110], do, card or "")
    if v.get("alarms") is None: p.no("The house does not report its alarms", "Read the panel by the door.")


def gusts(p, v, told, measured, name):
    """The strongest gust of all sources in mph, or None after saying why. `told`: [(mph, words)], `measured`: strongest of the last hour."""
    for x, words in told: p.facts.append(f"Gusts up to {x:.0f} mph, {words}")
    if num(v.get("wind")) is None or measured is None: p.no("The wind on the roof is not measured", "Without it nobody notices a forecast that is wrong.", T.STORM); return None
    p.facts.append(f"Strongest wind on the roof in the last hour: {measured:.0f} mph")
    if not told: return None
    top = max(x for x, _ in told)
    if measured > top + WRONG_MPH: p.no(f"The forecast is wrong: it says {top:.0f} mph, the roof has had {measured:.0f} mph", "Look up a new one.", T.STORM)
    return max(top, measured)


def ago(h): return "just now" if h < 1 else f"{h:.0f} h ago"


def sleep(v, said, now, L, measured=None):
    """v: the last believed readings, not older than the bridge allows. L: limits.load()."""
    p = Page("sleep", said, now); house(p, v)
    if v.get("mode") == "TRAVEL": p.no("The knob is on Travel", "Nobody sleeps in a hitched house, or before the legs, ladders and anchors are back.", "1-arriving")
    if v.get("burner_on") is not False: p.no("The diesel heater runs" if v.get("burner_on") else "Diesel heater: the house does not say whether it runs", "Nobody sleeps while it runs: its exhaust can reach the bed.", T.COLD)
    # wind
    told = [(said.get(now, k), f"{how} {ago(said.age(now, k))}") for k, how in (("s_gust", "typed in"), ("n_gust", "from the weather service")) if said.get(now, k) is not None]; top = gusts(p, v, told, measured, "s_gust")
    if not told: p.number("s_gust", "Strongest gust until morning", T.STORM)
    if top is not None:
        if top >= L["gust_leave"]: p.no(f"Gusts of {top:.0f} mph: everybody leaves, awake or not", "Early, to a solid building, by truck alone or on foot. Never tow the house in this wind.", T.STORM)
        elif top > L["gust"]: p.no(f"Gusts of {top:.0f} mph, over {L['gust']:.0f}: nobody sleeps here", "The bed windows may no longer open. Go to a solid building.", T.STORM)
        elif top >= L["gust_anchors"]: p.no(f"Gusts of {top:.0f} mph: six anchors are too few from {L['gust_anchors']:.0f} mph", "Nobody sleeps here. Go to a solid building.", T.STORM)
    # cold
    told = [(said.get(now, k), f"{how} {ago(said.age(now, k))}") for k, how in (("s_low", "typed in"), ("n_low", "from the weather service")) if said.get(now, k) is not None]; out = num(v.get("t_out")); low = min((x for x, _ in told), default=None); shore = v.get("shore_ok")
    f = lambda c: f"{c:.0f} °C ({c * 1.8 + 32:.0f} °F)"
    for x, words in told: p.facts.append(f"Low of {f(x)}, {words}")
    if low is None: p.number("s_low", "Lowest temperature until morning", T.COLD)
    if out is None: p.no("The outdoor thermometer does not answer", "Without it nobody notices a forecast that is wrong.", T.COLD)
    else:
        p.facts.append(f"Outside now: {f(out)}")
        if low is not None and out < low - WRONG_C: p.no(f"The forecast is wrong: it is already {f(out)}, colder than its low of {f(low)}", "Look up a new one. Early in the day the low meant is that of the coming night.", T.COLD)
        low = out if low is None else min(low, out)
    if shore is None: p.no("The house does not say whether outside power is there", "Read the panel by the door.")
    frost = low is None or low <= FROST_C; soc = [num(v.get(k)) for k in ("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b")]
    if shore is not True:
        if low is not None and low < L["battery_c"]: p.no(f"On battery nobody sleeps here under {f(L['battery_c'])}", f"Tonight: {f(low)}. Plug in outside power, or sleep elsewhere.", T.COLD)
    elif frost and low is not None:
        room, garden = said.get(now, "s_room"), said.get(now, "s_garden")
        if not room: p.no("Frost, and nobody has said that the room climate unit works", "Without it nobody sleeps here in frost. The garden unit alone does not count.", T.COLD)
        else:
            line = L["both_c"] if garden else L["room_c"]
            if low < line: p.no(f"Too cold: {f(low)}, the line is {f(line)} with {'both climate units' if garden else 'the room unit only'}", "Leave before the night.", T.COLD)
    if frost:
        if None in soc or min(soc) < FULL_PCT: p.no(f"Frost, and a battery half is under {FULL_PCT}%" if None not in soc else "Frost, and a battery half does not report its charge", "It has to carry you if the outside power fails.", T.COLD)
        bed = num(v.get("t_room2"))
        if bed is None or bed <= L["bed_c"]: p.no("Frost, and the thermometer at the bed does not answer" if bed is None else f"Frost, and only {f(bed)} at the bed", "Asleep already? Get up, dress, leave now." if bed is not None else "", T.COLD)
        if not said.get(now, "s_lamps"): p.no("Frost, and nobody has told that both green lamps NIGHT OK are lit", "Do the evening test at the bed. This page never lights them and does not see them.", T.COLD)
        for k, title, card in L["open"]:
            if k == "frost": p.no(title, "The handbook says: without it nobody sleeps here in frost.", card)
    for k, title, card in L["open"]:
        if k == "sleep": p.no(title, "The handbook says: until then nobody sleeps here.", card)
    p.ticks(COLD_TICKS)
    return p.end(["Look at the ways out and at the lamps by the bed once more. An alarm in the night counts more than this page."])


def tow(v, said, now, L, measured=None):
    p = Page("tow", said, now); house(p, v)
    x = said.get(now, "t_gust"); told = [] if x is None else [(x, f"typed in {ago(said.age(now, 't_gust'))}")]; net = said.get(now, "n_gust")
    if net is not None: told.append((net, f"from the weather service, for this place only, {ago(said.age(now, 'n_gust'))}"))
    if x is None: p.number("t_gust", "Strongest gust on the whole way", WIND)      # a weather service knows this place, not the way
    top = gusts(p, v, told, measured, "t_gust"); road = None
    if top is not None:
        if top > L["gust_go"]: p.no(f"Gusts of {top:.0f} mph, over {L['gust_go']:.0f}: do not set off", "Wait for a calmer day.", WIND)
        else: road = next(s for s in L["wind"] if top <= s["upto"])
    total, hitch = p.number("t_total", "Weight of the house", LEAVE), p.number("t_hitch", "Hitch weight", LEAVE)
    if total is not None and total > L["total_lb"]: p.no(f"Too heavy: {total:,.0f} lb, at most {L['total_lb']:,.0f}", "Take things out and weigh again.", LEAVE)
    if hitch is not None and hitch > L["hitch_lb"]: p.no(f"Too much on the hitch: {hitch:,.0f} lb, at most {L['hitch_lb']:,.0f}", "Move things from front to rear, never past the mark, and weigh again.", LEAVE)
    if hitch is not None and total is not None and hitch < total * L["hitch_pct"] / 100: p.no(f"Too little on the hitch: {hitch:,.0f} lb, at least {math.ceil(total * L['hitch_pct'] / 100):,}", "The house would swing. Load by the plan and weigh again.", LEAVE)
    for k, name in (("waste", "Waste tank"), ("grey", "Grey tank"), ("fresh", "Drinking tank")):
        y = num(v.get(f"level_{k}")); most = 100 * L["waste_l"] / L["tanks_l"][k] if k in L["tanks_l"] else EMPTY_PCT
        if y is None or y > most: p.no(f"{name}: {'its level is unknown' if y is None else f'still {y:.0f}% full'}", "Empty it.", LEAVE)
    miss = v.get("missing")
    if miss is None: p.no("The house does not say what is missing for the READY lamp", "", LEAVE)
    elif miss: p.no("Not ready: " + ", ".join(map(str, miss))[:120], "The READY lamp stays dark.", LEAVE)
    elif v.get("mode") != "TRAVEL": p.no("The knob is not on Travel", "", LEAVE)
    for k, title, card in L["open"]:
        if k == "tow": p.no(title, "The handbook says: until then do not tow.", card)
    p.ticks(SPEED_TICKS); more = []
    if road:
        dry = said.get(now, "t_dry"); speed = min([road["speed"], L["top"]] + ([] if dry else [L["wet"]])); bend = min([L["bend"]] + [road["bend"]] + ([] if dry else [L["wet_bend"]]))
        more = [f"At most {speed:.0f} mph. Bends at most {bend:.0f} mph, and always {L['sign']:.0f} mph under the yellow sign." + ("" if dry else " Counted as a wet road: nobody has said that it is dry."), "Bridges, high banks and passes: slower still, by the next line of card 10. Look at the wind again every hour on the road."]
    return p.end(more)


def both(v, said, now, L, measured, blind):
    """The two pages. Whatever goes wrong in here ends as a no."""
    if L is None: x = refuse("The limits from the handbook are missing on this server", "Use the printed cards."); return {"sleep": x, "tow": x}
    if blind: x = refuse("This server does not hear the house"); return {"sleep": x, "tow": x}
    out = {}
    for name, f in (("sleep", sleep), ("tow", tow)):
        try: out[name] = f(v, said, now, L, measured)
        except Exception as e: out[name] = refuse(f"This page has a fault ({type(e).__name__})", "Use the printed cards.")
    return out
