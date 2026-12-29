# SPDX-License-Identifier: GPL-3.0-or-later
"""May we sleep here tonight? May we tow today? Advice for two pages of the screens. There are only two answers, "No" and "No reason found against it", and never a yes.
Whatever is missing, too old or not believable counts as no. Ticks and weights stay here. The three numbers of the forecast go on to the controllers (bridge.py, forecast), whose alarms count with them. The limits come from the handbook (limits.py).
What the house cannot know a person tells it on the page. Such an answer is kept in memory only and has an age by a clock that nobody can set: a restart forgets it all."""
import math
import todo as T
NO, NONE = "No", "No reason found against it"; HOUR = 3600
WRONG_C, WRONG_MPH = 1.0, 5.0      # ASSUMED: so much colder, or windier, than the forecast says it can become, and the forecast is not believed
TRAY_WIND_C, TRAY_WIND_MPH = 2, 11.18      # FORECAST line in strong wind after the cold test: wind_c (-3, real) and forecast_error_k (5) of software/control/settings.yaml, and wind_m_s
TRAY_C, TRAY_TESTED = 3, False       # reports/gate-3/meltwater.md and tray-fit.md: True only once both trays have passed their cold test, together with `trays: cold_tested` in software/control/settings.yaml
TOTAL_MIN = 11200          # ASSUMED, lb: just under the empty house of the simulation. Less is a reading of the axles alone, or in kg
MORNING, OVER = 9, ("s_low", "s_last", "s_high", "s_gust", "s_dry", "s_storm", "n_low", "n_gust")      # what is asked "until 9 in the morning" is over then, however young the answer is
LIVED_IN = ("HOME", "SAVER", "WINTER")      # with the knob on any other mode the wake-up alarms for people aboard are partly off
NIGHT_SWITCH = False       # the switch that puts water valves and water lamp off for a night on battery (SYS-006, DEC-068). True only once it is built and tried and card 4 says so
WIND_MIN = 10              # ASSUMED: minutes within the last hour that the wind must have been watched
# key: page, question, hours it counts (ASSUMED, but for the 14 hours of ICD-13), and for numbers the smallest, the largest, the unit
TICKS = {
    "s_storm": ("sleep", "No thunderstorm, storm or snowstorm forecast, no watch; solid building within 15 minutes named; vehicle, water, phone ready", 8),
    "s_ground": ("sleep", "Ground level to 1 degree and firm: no soaked, soft, slick or loose place, ice, snow, peat, fill, nothing that can flood. Straps set: every painted loop straight", 8),
    "s_around": ("sleep", "Under the house and 5 ft round it: no dry grass, leaves, mulch, wood, stored things, skirt or cloth wheel covers. Any lawn is short and green. No dead tree or branch in reach", 8),
    "s_dry": ("sleep", "The ground's surface is dry: free of dew, and no rain until 9 in the morning", 8),
    "s_straps": ("sleep", "Buried lines marked. Six straps set, on anchors pull-tested here", 168),
    "s_placed": ("sleep", "Unhitched, legs locked, prop under the neck, wheels chocked on both sides", 168),
    "s_volts": ("sleep", "Meter inside read, frame to ground, after plugging in or switching on: at most 12 V direct and at most 5 V alternating", 8),
    "s_steps": ("sleep", "Steps at both doors hung, locked, pins seen on both sides, stepped on by an adult today; 9¼ ft clear behind the house; nobody here needs help on steps", 8),
    "s_ways": ("sleep", "Ladders at both bed windows measured and tagged. Each of us has climbed down both by day, without help, somebody beside the ladder", 8),
    "s_exits": ("sleep", "Both bed windows opened once and fully shut again. Ways out and air vents clear, free of snow. No deep snow on the roof", 8),
    "s_aisle": ("sleep", "Aisle empty from the bed to both doors, floor rings lying flat", 8),
    "s_drain": ("sleep", "No drain gurgled, no sewer smell. Or it did: the fire service has measured the air, a plumber has looked at the tanks' roof vents. Just now? Everybody out, card 14", 8),
    "s_people": ("sleep", "Everybody here can climb out alone. No child sleeps or plays in the bed over the truck, guests included", 8),
    "s_hubs": ("sleep", "An hour has passed since the drive, and no wheel hub is hotter than the rest", 168),
    "s_gas": ("sleep", "Both battery gas pipes raised, locked, looked at, blown through; no battery sensor silent", 24),
    "s_alarms": ("sleep", "Every alarm, the 30 mA sensor and the heat sensors at wheels and battery answered the test", 168),
    "s_boxes": ("sleep", "Both alarm boxes, at the pillow and by the front door, show green", 8),
    "s_fans": ("sleep", "The bed fan blows. The refrigerator runs on battery half B", 8),
    "s_past": ("sleep", "All settled from before: leaking climate unit mended, cause of a carbon monoxide alarm put right, battery looked at by a professional after a lift under it, eye rinse tub empty", 8),
    "s_heater": ("sleep", "No flame, smoking, diesel or electric heater in the house or 10 ft round it, all night. No engine or generator within 33 ft, neighbours' too. The bed door stands open by itself", 8),
    "s_post": ("sleep", "Cold night: plugged into a 30 A post, road cleared, a warm building in walking distance", 8),
    "s_room": ("sleep", "Cold night: the room climate unit blows warm, on high all night; the bed fan and the mixing fans run", 8),
    "s_garden": ("sleep", "Cold night: the garden climate unit blows warm, on high all night", 8),
    "s_lamps": ("sleep", "Cold night: alarm tested this evening, I see both green lamps NIGHT OK lit", 14),
    "t_storm": ("tow", "No storm watch or warning on the whole way", 3),
    "t_ice": ("tow", "No ice and no snow on the whole way", 3),
    "t_packed": ("tow", "Packed by the loading plan, no cans with the water of an eye rinse in the truck; garden and dosing machine done by the list, the machine's holder looked at", 24),
    "t_tanks": ("tow", "Tanks rinsed and drained: house level to 1°, valves open 3 minutes and a minute after the last run, as fast as ever, then shut", 24),
    "t_pipes": ("tow", "Both battery gas pipes folded down and caught, each one looked at", 4),
    "t_truck": ("tow", "Truck and its rear axle weighed: at most the numbers on its door label", 24),
    "t_wheels": ("tow", "Tyre pressure and wheel nuts checked. Outdoor units' frame: welds whole, all cross bolts in", 24),
    "t_glass": ("tow", "Garden window clear between its panes. Or fogged, and no strong wind and no frost on the way", 4),
    "t_hitched": ("tow", "Hitched by day and dry, gusts forecast under 13 mph, by the list to its end: lift test, pull test, brakes, lamps", 4),
    "t_shoe": ("tow", "After the first drive, then once a year: sleeve on the thick pipe behind the dosing machine whole and in place, paint marks on the steel shoe's screws in line", 168),
    "t_aisle": ("tow", "Aisle empty: no steps, crates or other loose things in it on the road", 4),
    "t_walk": ("tow", "Walked round: nobody and no animal inside; windows, doors, vents, skylight shut and latched; I see the READY lamp lit", 4),
    "t_dry": ("tow", "Road dry, and no rain on the way", 3)}
NUMBERS = {
    "s_low": ("sleep", "Lowest temperature until 9 in the morning", 8, -76, 122, "°F"), "s_last": ("sleep", "Lowest temperature last night", 8, -76, 122, "°F"), "s_high": ("sleep", "Highest temperature yesterday, today and tomorrow", 8, -76, 140, "°F"),
    "s_gust": ("sleep", "Strongest gust until 9 in the morning, in mph", 8, 0, 200, "mph"),
    "t_gust": ("tow", "Strongest gust on the whole way today, in mph", 3, 0, 200, "mph"),
    "t_total": ("tow", "Whole house on the scale, wheels and hitch together, in lb", 24, 1000, 30000, "lb"), "t_hitch": ("tow", "Hitch weight on the scale, house level, in lb", 24, 50, 10000, "lb")}
NET = {"n_low": ("", "", 6, -60, 50, "°C"), "n_gust": ("", "", 6, 0, 200, "mph")}      # from a weather service, only when the owner has added one. It can only make an answer worse: a person must still type the forecast
LAST_LOOK, BEDTIME = 20, 22      # o'clock, card 4: a half short at LAST_LOOK, leave then. The charge counts for the night from BEDTIME on: a battery read earlier proves nothing about the night, because evening and hot water still take from it (climate: a pass at 19:00 failed later on 67 of 152 frost nights, SIMULATED)
COLD_TICKS, WIND_TICKS, SPEED_TICKS = ("s_post", "s_room", "s_garden", "s_lamps"), ("s_dry", "s_straps"), ("t_dry",)
CARD = {"s_drain": "14-acid-in-a-drain", "s_gas": "1-arriving", "s_hubs": "1-arriving", "s_placed": "16-anchors", "s_straps": "16-anchors", "s_dry": "16-anchors", "s_ground": "16-anchors", "s_steps": "1-arriving", "s_around": "3-every-day", "s_volts": "13-voltage-or-moved", "s_aisle": "3-every-day", "s_people": "12-first-evening", "s_fans": "3-every-day", "s_past": "0-which-card", "s_ways": "1-arriving", "s_exits": "1-arriving", "s_alarms": "1-arriving", "s_boxes": T.GAS, "s_heater": T.COLD, "s_storm": T.STORM, "t_packed": "8-packing-the-truck", "t_hitched": "7-hitching", "t_storm": T.STORM}
LEAVE, WIND = "2-before-driving-off", "10-sway-or-burst-tyre"
# alarms that begin like this are a nuisance and no reason to sleep elsewhere. Every other alarm is one, also one that nobody has thought of yet. For towing there is no such list
CALM = ("home server and dish rest", "waste tank 80%", "waste tank full", "grey tank full", "garden tank low", "the garden's water is low", "WAIT WITH SLEEPING", "the garden refill never ends", "water goes to the garden", "loops low", "garden too hot", "PLANTS WITHOUT WATER: garden pump stopped", "main meter reads low")
FIRST, FIRM, OPEN, UNKNOWN, UNTOLD = range(5)      # the order on the screen: who has to leave comes first, what nobody has told comes last
num = lambda x: x if type(x) in (int, float) and math.isfinite(x) else None
mph = lambda ms: ms / .44704


class Said:
    """What people have told the pages. `now` is always the clock that only counts up."""
    def __init__(self): self.d = {}; self.out = {}      # out: {hour: (coldest, warmest)} outdoors, as the house itself has measured it. It stays when the house moves: it is the house that was cold or hot
    def seen(self, now, out, gust):
        """What the roof has just measured. An answer that this proves wrong counts no longer, also when the wind has dropped or the afternoon has cooled: d[k] gets a third entry, the worst that was measured, until somebody types a new one."""
        if out is not None: h = int(now // HOUR); a, b = self.out.get(h, (out, out)); self.out[h] = min(a, out), max(b, out); self.out = {k: x for k, x in self.out.items() if h - 48 < k <= h}
        for k, x, bad, f in (("s_low", out, lambda a, x: x < a - WRONG_C, min), ("s_high", out, lambda a, x: x > a + WRONG_C, max), ("s_gust", gust, lambda a, x: x > a + WRONG_MPH, max), ("t_gust", gust, lambda a, x: x > a + WRONG_MPH, max)):
            if k in self.d and x is not None and bad(self.d[k][0], x): self.d[k] = (*self.d[k][:2], f(x, *self.d[k][2:], x))
    def worst(self, now, k):
        """What the house has measured against an answer that it has proved wrong, for as long as the answer would have counted, else None."""
        return self.d[k][2] if len(self.d.get(k, ())) > 2 and 0 <= self.age(now, k) <= NUMBERS[k][2] else None
    def felt(self, now, hours, f):
        """The coldest (min) or warmest (max) that the house has measured outdoors in so many hours, else None."""
        return f((y for k, x in self.out.items() if k >= now // HOUR - hours for y in x), default=None)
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
    def forget(self, *pages): self.d = {k: x for k, x in self.d.items() if k[0] not in pages}
    def drop(self, *keys): self.d = {k: x for k, x in self.d.items() if k not in keys}
    def age(self, now, k): return (now - self.d[k][1]) / HOUR if k in self.d else None
    def get(self, now, k):
        """The answer while it counts, else None."""
        a = self.age(now, k); return self.d[k][0] if a is not None and len(self.d[k]) == 2 and 0 <= a <= {**TICKS, **NUMBERS, **NET}[k][2] else None
    def show(self, now, k):
        """What goes back to the box or the number on the screen."""
        x = self.get(now, k); return ("ON" if x else "OFF") if k in TICKS else "None" if x is None else f"{round(x * 1.8 + 32, 1) if {**TICKS, **NUMBERS}[k][-1] == '°F' else x:.9g}"
    def why(self, now, k): return "still to be told" if k not in self.d else f"the forecast is wrong, the house has measured {(wind if k.endswith('gust') else deg)(self.d[k][2])}" if len(self.d[k]) > 2 else f"told {self.age(now, k):.0f} hours ago, too old"


class Page:
    """Collects reasons, most pressing first."""
    def __init__(self, page, said, now): self.page, self.said, self.now, self.why, self.facts = page, said, now, [], []; self.live = self.go = False
    def no(self, rank, title, do="", card=""): self.why.append((rank, {"title": title[:200], "do": do[:200], "card": card or ""}))
    def number(self, k, name, card=""):
        x = self.said.get(self.now, k)
        if x is None: self.no(FIRM if len(self.said.d.get(k, ())) > 2 else UNTOLD, f"{name}: {self.said.why(self.now, k)}", "Look it up and type it in below." if k.endswith(("low", "last", "high", "gust")) else "Weigh and type it in below.", card)
        return x
    def ticks(self, leave_out=()):
        mine = [k for k, t in TICKS.items() if t[0] == self.page]
        for k in mine:
            if k not in leave_out and not self.said.get(self.now, k): self.no(UNTOLD, ("Still to be told: " if k not in self.said.d else "Too old, look again: ") + TICKS[k][1], "Until then nobody stays aboard, also awake." if k == "s_gas" else "", CARD.get(k, LEAVE if self.page == "tow" else ""))
        for name, ks in (("The place and the alarm test were", [k for k in mine if TICKS[k][2] > 24]), ("The other boxes were", [k for k in mine if TICKS[k][2] <= 24])):
            old = max((self.said.age(self.now, k) for k in ks if self.said.get(self.now, k)), default=0)
            if old >= 1: self.facts.append(f"{name} ticked up to {f'{old / 24:.0f} days' if old > 48 else f'{old:.0f} h'} ago")
    def open(self, L, *kinds):
        for k, title, card in L["open"]:
            if k in kinds: self.no(OPEN, title, "The handbook says: until then nobody " + ("tows." if k == "tow" else "sleeps here."), card)
    def end(self, more=()):
        most = 9; why = [{**x, "do": T.hold_back(x["do"], self.live, self.go, T.DANGER if r == FIRST else T.SOON)} for r, x in sorted(self.why, key=lambda r: r[0])]; n = len(why); why = why[:most] + ([{"title": f"{n - most} more reasons", "do": "They show when the ones above are gone.", "card": ""}] if n > most else [])      # beside a danger no reason sends people to steps, tanks or cable
        return {"answer": NO if n else NONE, "count": n, "why": why, "facts": self.facts, "more": [] if n else list(more)}


def refuse(title, do="Believe the panel by the door and the printed cards."): return {"answer": NO, "count": 1, "why": [{"title": title, "do": do, "card": ""}], "facts": [], "more": []}
def ago(h): return "just now" if h < 1 else f"{h:.0f} h ago"
def deg(c): return f"{round(c, 1):g} °C ({round(c * 1.8 + 32, 1):g} °F)"
def wind(m): return f"{math.ceil(m - .05)} mph ({m * .44704:.1f} m/s)"


def house(p, v, calm=()):
    """What the controllers report, the same for both pages."""
    if v.get("mode") in (None, "START"): p.no(UNKNOWN, "The house keeps silent about its mode", "Read the panel by the door.")
    if v.get("emergency") or v.get("mode") == "EMERGENCY": p.no(FIRST, "Emergency on the panel", "Page Now, then the card.", "0-which-card")
    if v.get("emergency") is None: p.no(UNKNOWN, "The house keeps silent about emergencies", "Read the panel by the door.")
    p.live, p.go = T.beside(v)
    for a in v.get("alarms") or ():
        lv, do, card = T.rule(a); do = T.hold_back(do, p.live, p.go, lv, a)
        if lv == T.DANGER or not a.startswith(calm or "\0"): p.no(FIRST if lv == T.DANGER else FIRM, "Alarm: " + T.title(a)[:110], do, card)
    if v.get("alarms") is None: p.no(UNKNOWN, "The house keeps silent about its alarms", "Read the panel by the door.")
    if v.get("burner_on") is None: p.no(UNKNOWN, "The house keeps silent about its burner", "Look whether the heater with a flame is off.", T.COLD)
    if v.get("burner_on"): p.no(FIRM, "A heater with a flame runs", "Nobody sleeps while it runs, and nobody tows with it.", T.COLD)


def early(p, hour, soc, need, card):
    """True, with a reason, while it is too early in the day to say yes to the battery. From LAST_LOOK on a half that is short is a plain no, for the caller to say."""
    if hour is not None and (hour >= BEDTIME or hour < MORNING or hour >= LAST_LOOK and min(soc) - .5 < need): return False
    p.no(FIRM if hour is not None else UNKNOWN, f"Not yet: the battery counts from {BEDTIME}:00 on, after the last hot water. Now {min(soc)}%, it takes more than {need:g}%", f"Look at {LAST_LOOK}:00: short then, leave. Read it again at {BEDTIME}:00, and nobody in bed before.", card); return True


def gusts(p, v, sources, measured):
    """The strongest gust of all that is known, in mph, or None. `sources`: [(key, words)]. `measured`: (strongest of the last hour, minutes it was watched). What is missing is a reason of its own and hides nothing."""
    told = [(p.said.get(p.now, k), f"{how}, {ago(p.said.age(p.now, k))}") for k, how in sources if p.said.get(p.now, k) is not None]; most, minutes = measured or (None, 0)
    for x, words in told: p.facts.append(f"Gusts up to {wind(x)}, {words}")
    if num(v.get("wind")) is None or most is None: p.no(UNKNOWN, "The wind meter on the roof is silent", "Without it nobody notices a forecast that is wrong.", T.STORM)
    elif minutes < WIND_MIN: p.no(UNKNOWN, f"The wind on the roof has been watched for {minutes} minutes only", f"Wait until it is {WIND_MIN}.", T.STORM)
    if most is not None:
        p.facts.append(f"Strongest wind on the roof in the {minutes} minutes watched: {wind(most)}")
        for x, words in told:
            if most > x + WRONG_MPH: p.no(FIRM, f"The forecast is wrong: it says {wind(x)}, the roof has had {wind(most)}", "Look up a new one.", T.STORM)
    return max([x for x, _ in told] + [x for x in (most, *(p.said.worst(p.now, k) for k, _ in sources if k in NUMBERS)) if x is not None], default=None)      # with what the roof has measured against a wrong forecast, also after the wind has dropped


def sleep(v, said, now, L, measured=None, hour=None):
    """v: the last believed readings, not older than the bridge allows. L: limits.load()."""
    p = Page("sleep", said, now); house(p, v, CALM); shore = v.get("shore_ok")
    if v.get("mode") == "TRAVEL": p.no(FIRM, "The knob is on Travel", "Nobody sleeps in a hitched house, or before the legs, ladders and anchors are back.", "1-arriving")
    elif v.get("mode") in ("AWAY", "ARRIVAL", "MAINT") or v.get("knob") not in ("AUTO", *LIVED_IN): p.no(FIRM if v.get("knob") else UNKNOWN, f"The knob is on {v['knob'].capitalize()}" if v.get("knob") and v["knob"] != "AUTO" else "The knob's place is unknown" if not v.get("knob") else "The house is in a mode for an empty house or for work on it", "Turn it to Home before anybody sleeps: in other modes some wake-up alarms are off.", "1-arriving")
    if v.get("strict") is None: p.no(UNKNOWN, "The house keeps silent about the strict saver", "Read the panel by the door.")
    elif v["strict"] and shore is not True: p.no(FIRM, "The strict saver is on without outside power", "It may stop the climate units and start another heater in the night.", T.COLD)
    top = gusts(p, v, (("s_gust", "typed in"), ("n_gust", "from the weather service")), measured); p.number("s_gust", "Strongest gust until morning", T.STORM)
    straps, dry = bool(said.get(now, "s_straps")), bool(said.get(now, "s_dry")); row = "straps" if straps else "none"; most = L["sleep_gust"][row][dry]; roof = measured[0] if measured else None      # not told counts as no straps and as wet
    lacks = lambda k, x: f"{x}, or {'too old an answer' if k in said.d else 'still to be told'}"; how = f"{'six straps set' if straps else lacks('s_straps', 'no straps set')}, ground {'firm and dry' if dry else lacks('s_dry', 'wet')}"
    if top is not None and top >= L["gust_out"] or roof is not None and roof >= L["leave_gust"][row]: p.no(FIRST, f"Gusts of {wind(top)}: everybody leaves, awake or not", "Now, to a solid building, by truck alone or on foot. Never tow the house in this wind." + ("" if straps else " Counted as a house without straps."), T.STORM)
    elif most and top is not None and top > most: p.no(FIRM, f"Gusts of {wind(top)}, over {wind(most)}: nobody sleeps here", f"Counted: {how}. Go to a solid building.", T.STORM)
    if not most: p.no(FIRM if straps and dry else UNTOLD, f"Nobody sleeps here like this: {how}", "Tick below what you have looked at yourself." if not (straps and dry) else "", "16-anchors")
    else: p.facts.append(f"Limit for tonight's gusts {wind(most)}: {how}")
    told = [(said.get(now, k), f"{how}, {ago(said.age(now, k))}") for k, how in (("s_low", "typed in"), ("n_low", "from the weather service")) if said.get(now, k) is not None]; out = num(v.get("t_out")); p.number("s_low", "Lowest temperature until morning", T.COLD)
    for x, words in told: p.facts.append(f"Low of {deg(x)}, {words}")
    if out is None: p.no(UNKNOWN, "The outdoor thermometer is silent", "Without it nobody notices a forecast that is wrong.", T.COLD)
    else:
        p.facts.append(f"Outside now: {deg(out)}")
        for x, _ in told:
            if out < x - WRONG_C: p.no(FIRM, f"The forecast is wrong: it is already {deg(out)}, colder than its low of {deg(x)}", "Look up a new one. In the morning, look for the low of the coming night.", T.COLD)
    last = p.number("s_last", "Lowest temperature last night", T.COLD); last = min((x for x in (last, said.felt(now, 24, min)) if x is not None), default=None); line = L["low_c"] if TRAY_TESTED else TRAY_C
    if last is not None and (last < line or last == line and not TRAY_TESTED): p.no(FIRM, f"Last night was too cold: {deg(last)}, the line is {deg(line)}", "It counts on the day after too. Sleep in a warm building.", T.COLD)
    high = p.number("s_high", "Highest temperature yesterday, today and tomorrow", T.HOT)
    if high is not None and out is not None and out > high + WRONG_C: p.no(FIRM, f"The forecast is wrong: it is already {deg(out)}, warmer than its high of {deg(high)}", "Look up a new one.", T.HOT)
    high = max((x for x in (high, out, said.felt(now, 36, max)) if x is not None), default=None)
    if high is not None and high > L["high_c"]: p.no(FIRM, f"Too hot: {deg(high)}, the line is {deg(L['high_c'])}", "Stay elsewhere, today and on the day before.", T.HOT)
    if shore is None: p.no(UNKNOWN, "The house keeps silent about outside power", "Read the panel by the door.")
    low = min([x for x, _ in told] + [x for x in (out, said.worst(now, "s_low")) if x is not None], default=None)
    if low is not None and low <= TRAY_C and not TRAY_TESTED: p.no(FIRM, f"Nobody stays aboard at {deg(TRAY_C)} or colder", f"Counted: {deg(low)}. The warm trays at the rear door still have to pass their cold test: thaw water could freeze on the steps. Sleep in a warm building.", T.COLD)
    if low is not None and low < L["battery_c"]:                             # a cold night, by card 4 and ICD-13
        have = lambda k: said.get(now, k); line = L["both_c"] if have("s_garden") else L["room_c"]; windy = (top is None or top >= TRAY_WIND_MPH) and line < TRAY_WIND_C; line = TRAY_WIND_C if windy else line      # in strong wind the warm trays at the rear hold less frost
        if shore is not True: p.no(FIRM, f"On battery nobody sleeps here under {deg(L['battery_c'])}", f"Tonight: {deg(low)}. Plug into a 30 A post, or sleep elsewhere.", T.COLD)
        elif not have("s_post"): p.no(UNTOLD, "Cold night, and nobody has said that this is a 30 A post with a cleared road and a warm building near", "On a 20 or 15 A outlet nobody sleeps here.", "12-shore-power")
        if not have("s_room"): p.no(UNTOLD, "Cold night, and nobody has said that the room climate unit works", "Without it nobody sleeps here. The garden unit alone is too little.", T.COLD)
        if low < line: p.no(FIRM, f"Too cold: {deg(low)}, the line is {deg(line)} with {'both climate units' if have('s_garden') else 'the room unit only'}{' in strong wind' * windy}", "Nobody stays here at all, by day either: leave now." if low < L["low_c"] else "Leave before the night.", T.COLD)
        soc = [num(v.get(k)) for k in ("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b")]; bed = num(v.get("t_room2"))
        if None in soc: p.no(UNKNOWN, "Cold night, and a battery half keeps silent about its charge", "It has to carry you if the outside power fails.", T.COLD)
        elif early(p, hour, soc, L["shore_pct"], T.COLD): pass
        elif min(soc) - .5 < L["shore_pct"]: p.no(FIRM, f"Cold night, and a battery half is too low: {min(soc)}%", ("Stay inside and touch nothing outside. Call the site's operator; too cold: the emergency number." if p.live else "Nobody goes to bed on this. Asleep already: the alarm counts, and at 80% everybody leaves." if hour is not None and hour < MORNING and min(soc) > 80.5 else f"Into the vehicle, leave now: it takes more than {L['shore_pct']:g}% in both. It has to carry you if the outside power fails."), T.COLD)
        if bed is None: p.no(UNKNOWN, "Cold night, and the thermometer at the bed is silent", "", T.COLD)
        elif bed <= L["bed_c"]: p.no(FIRST, f"Only {deg(bed)} at the bed on a cold night", "Asleep already? Dress, go to the vehicle, then pack.", T.COLD)
        if not have("s_lamps"): p.no(UNTOLD, "Cold night, and nobody has told that both green lamps NIGHT OK are lit", "Do the evening test at the bed. Only you can see them: this page is blind to them.", T.COLD)
        p.open(L, "cold")
    elif low is not None and shore is not True:                              # a mild night on battery, by card 4 and guide 5
        need = L["battery_pct"]; soc = [num(v.get(k)) for k in ("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b")]
        if None in soc: p.no(UNKNOWN, "A battery half keeps silent about its charge", "It has to carry you through the night.", "5-without-a-hookup")
        elif not NIGHT_SWITCH: p.no(FIRM, "On battery nobody sleeps here yet", "The switch that puts water valves and water lamp off for the night is still to be built. With both on, a full battery is too small for a cool night.", "5-without-a-hookup")
        if None not in soc and not early(p, hour, soc, need, "5-without-a-hookup") and min(soc) - .5 < need: p.no(FIRM, f"Too little in a battery half for the night: {min(soc)}%, it takes more than {need:g}%", "Plug in or sleep elsewhere.", "5-without-a-hookup")
    p.open(L, "sleep"); p.ticks(COLD_TICKS + WIND_TICKS)
    return p.end(["Read card 12, First evening, aloud together. One \"no\" there counts more than this page.", "Look at the ways out and at the lamps by the bed once more. An alarm in the night counts more than this page.", "People who need help to leave, and pets, always have somebody with them. Alone or too tired to climb out: nobody sleeps here."])


def tow(v, said, now, L, measured=None, hour=None):
    p = Page("tow", said, now); house(p, v)
    top = gusts(p, v, (("t_gust", "typed in"), ("n_gust", "from the weather service, for this place only")), measured); p.number("t_gust", "Strongest gust on the whole way", WIND); road = None
    if top is not None and top > L["gust_go"]: p.no(FIRM, f"Gusts of {wind(top)}, over {wind(L['gust_go'])}: nobody sets off", "Wait for a calmer day.", WIND)
    elif top is not None: road = next(s for s in L["wind"] if top <= s["upto"])
    total, hitch = p.number("t_total", "Weight of the house", LEAVE), p.number("t_hitch", "Hitch weight", LEAVE)
    if total is not None and total > L["total_lb"]: p.no(FIRM, f"Too heavy: {total:,.0f} lb, at most {L['total_lb']:,.0f}", "Take things out and weigh again.", LEAVE)
    if total is not None and total < TOTAL_MIN: p.no(FIRM, f"{total:,.0f} lb is too little for the whole house", "Wheels and hitch together, in pounds. A scale under the wheels alone leaves out the hitch.", LEAVE)
    if hitch is not None and hitch > L["hitch_lb"]: p.no(FIRM, f"Too much on the hitch: {hitch:,.0f} lb, at most {L['hitch_lb']:,.0f}", "Move things from front to rear, up to the mark at most, and weigh again.", LEAVE)
    if hitch is not None and hitch < L["hitch_min_lb"]: p.no(FIRM, f"Too little on the hitch: {hitch:,.0f} lb, always at least {L['hitch_min_lb']:,.0f}", "The house would swing. Load by the plan and weigh again.", LEAVE)
    elif hitch is not None and total is not None and hitch < total * L["hitch_pct"] / 100: p.no(FIRM, f"Too little on the hitch: {hitch:,.0f} lb, at least {math.ceil(total * L['hitch_pct'] / 100):,}", "The house would swing. Load by the plan and weigh again.", LEAVE)
    for k, name in (("waste", "Waste tank"), ("grey", "Grey tank"), ("fresh", "Drinking tank")):
        y = num(v.get(f"level_{k}")); most = 100 * L["left_l"][k] / L["tanks_l"][k]
        if y is None: p.no(UNKNOWN, f"{name}: its level is unknown", "Look, and empty it.", LEAVE)
        elif y > most: p.no(FIRM, f"{name}: still {y:.0f}% full", "Everybody out, shore plug out, then empty it. A part-full tank swings the house most, and a gauge at zero is no proof.", LEAVE)
    miss = v.get("missing")
    if miss is None: p.no(UNKNOWN, "The house keeps silent about what the READY lamp waits for", "", LEAVE)
    elif miss: p.no(FIRM, "Not ready: " + ", ".join(map(str, miss))[:120], "The READY lamp stays dark.", LEAVE)
    elif v.get("mode") != "TRAVEL": p.no(FIRM, "The knob has to stand on Travel", "", LEAVE)
    p.open(L, "tow"); p.ticks(SPEED_TICKS); more = []
    if road:
        dry = said.get(now, "t_dry"); speed = min([road["speed"], L["top"]] + ([] if dry else [L["wet"]])); bend = min([L["bend"], road["bend"]] + ([] if dry else [L["wet_bend"]])); less = max(L["sign"], road["sign"]); corner = min(L["corner"], road["corner"])
        more = [f"At most {speed:.0f} mph. Bends at most {bend:.0f} mph, and always at least {less:.0f} mph less than the yellow sign says; without a sign, at least {less:.0f} mph under the legal limit, tight ones slower still. Street corners at most {corner:.0f} mph." + ("" if dry else " Counted as a wet road: nobody has said that it is dry."), "Bridges, high banks and passes: slower still, by the next line of card 10. Ice or snow on the way: stop at the first place off the road. Look at the wind again every hour on the road."]
    return p.end(more)


def both(v, said, now, L, measured, blind, hour=None):
    """The two pages. Whatever goes wrong in here ends as a no."""
    if L is None: x = refuse("The limits from the handbook are missing on this server", "Use the printed cards."); return {"sleep": x, "tow": x}
    if blind: x = refuse("This server hears nothing from the house"); return {"sleep": x, "tow": x}
    out = {}
    for name, f in (("sleep", sleep), ("tow", tow)):
        try: out[name] = f(v, said, now, L, measured, hour)
        except Exception as e: out[name] = refuse(f"This page has a fault ({type(e).__name__})", "Use the printed cards.")
    return out
