# SPDX-License-Identifier: GPL-3.0-or-later
"""Reads the limits for sleeping and towing out of the owner's handbook, which is their only place. Runs where the server's set is built, not on the server. Nothing here
is a copy: a sentence that this file no longer finds stops the build and the tests.
    read_handbook.py            shows the limits, and the lines of the handbook with a "nobody sleeps" or "do not tow" that nobody has compared with may_we.py yet
    read_handbook.py --read     says that a person has compared them. Until then both pages answer no"""
import hashlib, json, re, sys
from pathlib import Path
from limits import fits
HERE = Path(__file__).resolve().parent; N = r"(-?\d{1,3}(?:,\d{3})+(?![\d,])|-?\d+(?:\.\d+)?(?![\d,]))"; READ = HERE / "rules-read.txt"
# What the handbook itself calls unsettled. While the sentence stands there, the answer is no. When it is gone, the build stops here until somebody has read why and takes the line out.
OPEN = (("sleep", "cards/8-storm-warning", "Nobody sleeps here, naps included, while a battery is under the floor, until its gas path is proven", "The battery under the floor can let out poisonous gas, and no way out for it is proven yet", "16-anchors"),
    ("sleep", "routines/16-anchors", "Nobody sleeps in this house yet, naps included: its battery's gas has no proven way out, six places for anchors can exist, today's frame has two, and no anchor is chosen", "The anchors are still to be chosen, and today's frame has too few places for them", "16-anchors"),
    ("sleep", "guides/1-quick-start", "These are still to come: stop, nobody can tow or sleep by this page", "Window ladders, legs and the prop under the neck are still to be built", "1-quick-start"),
    ("sleep", "routines/16-anchors", "With straps on, nobody switches the house on yet, even as a pair, and so nobody sleeps here", "Nobody may switch the house on yet while the anchor straps are on", "16-anchors"),
    ("sleep", "cards/8-storm-warning", "Without a wind meter whose alarm wakes you (planned) nobody sleeps here", "The wind meter whose alarm wakes people is still to be built", "8-storm-warning"),
    ("sleep", "routines/3-every-day", "Both alarm boxes (planned), at the pillow and by the front door, show green. Else nobody sleeps here", "The two alarm boxes at the pillow and by the front door are still to be built", "4-weekly"),
    ("sleep", "guides/1-quick-start", "steps at both doors (load test ahead)", "The steps at both doors are designed on paper; building them and their load test come first", "1-arriving"),
    ("sleep", "routines/3-every-day", "Until a gas test allows it, nobody stays aboard while a unit dries", "The climate units dry the garden's air, and their gas test is still to come: until then nobody stays aboard while one dries", "3-every-day"),
    ("sleep", "routines/12-shore-power", "Main switch, meter inside and the start lock's proof (page 18) are missing. Forbidden for now", "Main switch, meter inside and the proof of the start lock are still to come: nobody plugs in or switches on", "12-shore-power"),
    ("sleep", "routines/18-starting-the-battery", "NOBODY SWITCHES ON BY THIS PAGE YET", "The way to start the battery is still on paper: nobody switches it on", "18-starting-the-battery"),
    ("sleep", "routines/20-testing-an-alarm", "THIS WAY IS STILL TO BE BUILT. Test switch and confirm button are to be drawn", "The way to test every alarm is still to be built", "20-testing-an-alarm"),
    ("sleep", "routines/16-anchors", "Rear: still to be settled, until then nobody pulls one", "Where to stand for the pull test of a rear anchor is still to be settled", "16-anchors"),
    ("sleep", "routines/19-steps-at-the-doors", "NOBODY RELIES ON THESE STEPS YET", "Load test, wet test and trials with people on the steps at the doors come first", "19-steps-at-the-doors"),
    ("sleep", "routines/23-taking-the-steps-off", "NOBODY TAKES A FLIGHT OFF OR HANGS ONE until the stand", "Nobody hangs the steps at the doors yet: the stand for them still has to pass its trials", "23-taking-the-steps-off"),
    ("sleep", "routines/19-steps-at-the-doors", "THE REAR FLIGHT STAYS OFF: the climate units outside now stand in the way of its rail and stand. Nobody hangs or loads it until the new design, DEC-097, has passed its trials: today nobody sleeps", "The rear steps are out of use: the climate units outside stand in their way, and a new design has to pass its trials first", "19-steps-at-the-doors"),
    ("cold", "cards/4-heating-lost", "Without a working wake-up alarm nobody sleeps here in frost. None is designed yet", "The alarm that wakes people on a cold night is still to be built", "4-heating-lost"),
    ("cold", "guides/1-quick-start", "37 °F (3 °C) or colder by morning, until the outdoor warm trays pass their cold test", "The warm trays outdoors still have to pass their cold test: at 37 °F (3 °C) or colder nobody stays, by day either", "5-winter"),
    ("sleep", "cards/4-heating-lost", "No night in the raised bed at all until the door that closes itself at an alarm is fitted and has been tried", "The raised bed's door that closes by itself at an alarm is still to be built", "4-heating-lost"),
    ("tow", "routines/2-before-driving-off", "NOBODY CAN TOW BY THIS PAGE YET. Coupler, chains and legs are still to be settled", "Coupler, chains and legs are still to be settled", "2-before-driving-off"),
    ("tow", "routines/2-before-driving-off", "Units mounted: stay parked until their shaking trials pass", "The outdoor climate units still have to pass their shaking trials", "2-before-driving-off"),
    ("tow", "guides/1-quick-start", "These are still to come: stop, nobody can tow or sleep by this page", "Breakaway switch and jacks are still to be settled", "1-quick-start"),
    ("tow", "routines/6-unhitching", "NOBODY CAN TOW OR UNHITCH BY THIS PAGE YET. Coupler, chains and legs are still to be settled", "The way to unhitch is still to be settled", "6-unhitching"),
    ("tow", "routines/7-hitching", "NOBODY CAN TOW BY THIS PAGE YET. Coupler, chains and legs are still to be settled", "The way to hitch is still to be settled", "7-hitching"),
    ("tow", "routines/10-moving-day-sheet", "NOBODY CAN TOW BY THIS PAGE YET. Every minute is guessed", "The plan of the moving day is guessed, and still to be tried", "10-moving-day-sheet"),
    ("tow", "routines/23-taking-the-steps-off", "Driving with steps or crates in the aisle is forbidden until straps and stops have passed a pull test", "Taking the steps off, and their straps in the aisle, still have to pass their trials", "23-taking-the-steps-off"),
    ("tow", "routines/8-packing-the-truck", "NOBODY CAN TOW BY THIS PAGE YET. Coupler, chains, legs and the tie points in the bed are still to be settled", "The tie points in the truck's bed are still to be settled", "8-packing-the-truck"),
    ("tow", "routines/9-garden-on-the-road", "So a house whose loops are filled STAYS WHERE IT IS", "Garden water has no allowed way out yet: a house with filled loops stays where it is", "9-garden-on-the-road"),
    ("tow", "routines/9-garden-on-the-road", "That the pumps can feed plants from tanks this low is still to be shown", "That the garden survives the trip is still to be shown", "9-garden-on-the-road"))
# Numbers and demands that the boxes of may_we.py repeat, because a person has to read them there. When the handbook changes one, the build stops until the box has been changed too.
ASKED = (("cards/14-acid-in-a-drain", "After step 6: no water into any drain, no toilet flush, until a plumber has looked at the tanks' roof vents"), ("routines/17-rejected-food-can", "So every drain and both dirty tanks are forbidden for it, also at pH 7. Until the garden's own way straight outdoors is built and tried: machine off, no acid aboard"), ("routines/15-water-after-a-move", "Forbidden while the shore plug is in: a broken earth at the site can put 120 V on the house"), ("routines/9-garden-on-the-road", "Until their own way straight outdoors is built and tried no loop is filled"),
    ("cards/4-heating-lost", "A half under 90% at 20:00: leave then. 22:00, hot water done, read again; short even then: into the vehicle, leave. Nobody in bed before"), ("routines/19-steps-at-the-doors", "Look: aisle empty, floor rings flat, no bar left. Before that nobody sleeps aboard"), ("routines/9-garden-on-the-road", "The thick pipe just above the steel shoe wears a plastic sleeve: whole and in its place?"), ("routines/9-garden-on-the-road", "Worn through, slipped or gone, or the mirror leaves you in doubt: garden pumps and garden lamps off, and the house stays parked until the sleeve is new"), ("routines/9-garden-on-the-road", "One has turned: stay parked, call a mechanic"),
    ("routines/1-arriving", "Steps at BOTH doors hung, locked, an adult has stepped on each, pins seen on both sides. One person at a time on them. Whoever needs help on steps sleeps elsewhere"), ("routines/1-arriving", "9¼ ft (2.8 m) clear behind the house"), ("routines/1-arriving", "no engine within 10 m (33 ft)"),
    ("guides/2-where-to-park", "No engine or generator within 10 m (33 ft), your neighbours' too"), ("guides/2-where-to-park", "To sleep there half of that, 1 degree"), ("guides/2-where-to-park", "Name a solid building within 15 minutes"), ("guides/2-where-to-park", "Under the house and 5 ft (1.5 m) round it: bare ground, gravel, short green lawn. No dry grass, leaves, mulch, wood, stored things, skirt, cloth wheel covers"), ("guides/2-where-to-park", "No hollow, ravine or shore that can flood"), ("guides/2-where-to-park", "No dead tree or branch in reach"), ("routines/5-winter", "Snow on the roof: stay off it. When it gets deep, stay elsewhere"), ("routines/13-window-ladders", "Everybody who will sleep here climbs down it once"), ("guides/2-where-to-park", "Lines unmarked: no night there"),
    ("routines/16-anchors", "Over 12 V direct or 5 V alternating: stop"), ("routines/16-anchors", "or without a working 30 mA sensor"), ("routines/12-shore-power", "Over 12 V direct or 5 V alternating: switch off inside"), ("routines/6-unhitching", "After every lift under the battery the professional looks at the fire floor above it: until then nobody stays aboard"),
    ("routines/22-water-of-an-eye-rinse", "Nobody sleeps aboard. The tub takes most of the aisle"), ("routines/21-living-with-the-steps", "No flame, smoking, grill or heater within 10 ft (3 m) of the outdoor units, landing and steps included, at any time"),
    ("guides/3-glass-and-shades", "No child sleeps or plays in that bed, guests included"), ("cards/12-first-evening", "No child in the bed over the truck"), ("cards/2-carbon-monoxide", "Nobody stays until the cause is found and put right"), ("routines/2-before-driving-off", "Slower than before? A blocked hole: clear it, or stay parked"),
    ("routines/2-before-driving-off", "Garden window fogged between its panes? No drive in strong wind or frost"), ("routines/2-before-driving-off", "Outdoor units' frame: welds whole, all cross bolts in"), ("routines/2-before-driving-off", "Tyre pressure. Wheel nuts: torque wrench"), ("routines/2-before-driving-off", "Dosing machine: can empty, holder on, both legs tight, no acid aboard, tray dry"), ("routines/7-hitching", "Over 12 V direct or 5 V alternating: stay in"), ("routines/7-hitching", "Lift test: truck in Park"), ("routines/7-hitching", "Pull test"), ("routines/7-hitching", "By day, dry, gusts forecast under 13 mph (6 m/s), everybody out"))
RULE = re.compile(r"drive on|nobody relies|no stay|no child|no engine|no drive|nobody sleeps|nobody stays|nobody can|sleep only|sleep elsewhere|stay elsewhere|stay only|do not (even )?(tow|set off|drive|stay|unhitch)|never (tow|set off|drive)|until then|no night|everybody leaves|leave before|everybody stays out|stays? parked|stays? hitched|stop towing|sleeps? elsewhere|stays where it is|leave the plug out|is forbidden|forbidden for now", re.I)


def plain(t): return re.sub(r"\s+", " ", re.sub(r"<!--.*?-->|[*†>\\]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t), flags=re.S))
def number(x): return float(x.replace(",", ""))
def agree(what, a, b, slack):
    if abs(a - b) > slack: raise ValueError(f"{what}: the two units do not say the same: {a:.1f} and {b:.1f}")


def steps(card):
    """The wind table of card 10: [{upto, speed, bend, corner, sign}], corner: street corners, sign: so much less than the yellow sign in this wind, 0 when the line does not say, and the gust above which nobody sets off. All in mph. A line it does not understand is an error."""
    out, stop = [], None; lines = [plain(l).strip() for l in card.splitlines()]; at = [i for i, l in enumerate(lines) if l == "| Gusts | Straight, at most | Bends, at most | Street corners |"]
    if len(at) != 1: raise ValueError("card 10: the wind table is gone, has other columns, or there are two")
    def speed(x):
        m = re.match(rf"{N} mph(?: \({N} km/h\))?$", x)
        if m and m[2]: agree(f"card 10: {x}", number(m[1]) * 1.609, number(m[2]), 1.5)
        return m and number(m[1])
    for l in lines[at[0] + 2:]:
        if not l.startswith("|"): break
        gust, straight, bend, corner = [x.strip() for x in l.strip()[1:-1].split("|")]; less = re.search(rf", and {N} mph under the yellow sign$", bend); bend = bend[:less.start()] if less else bend; up, over = re.match(rf"Up to {N} mph \({N} m/s\)$", gust), re.match(rf"Over {N} mph$", gust)
        if up and speed(straight) and speed(bend) and speed(corner) and stop is None: agree(f"card 10: {gust}", number(up[1]) * .44704, number(up[2]), .6); out.append({"upto": number(up[1]), "speed": speed(straight), "bend": speed(bend), "corner": speed(corner), "sign": number(less[1]) if less else 0})
        elif over and straight == "Stay parked" and stop is None: stop = number(over[1])
        elif stop is None or not ("already on the road" in gust or over and straight.startswith("Stop towing")): raise ValueError(f"card 10, wind table: not understood: {l}")
    if not out or stop != out[-1]["upto"] or [s["upto"] for s in out] != sorted({s["upto"] for s in out}) or any(a[k] < b[k] for a, b in zip(out, out[1:]) for k in ("speed", "bend", "corner")) or any(a["sign"] > b["sign"] for a, b in zip(out, out[1:])): raise ValueError("card 10, wind table: the lines do not follow each other")
    return out, stop


def gusts(page):
    """The two wind tables of card 8 and the sentence below them: what a forecast may say (six straps or none, ground wet or dry), at which measured gust everybody leaves, and the
    gust before which everybody is out. All in mph. Until the card has them, its older table with one line for sleeping and one for leaving, both for six straps on dry ground."""
    U = rf"{N} mph \({N} m/s\)"; cell = rf"({N} mph \({N} m/s\)|[Nn]obody sleeps here)"
    def speed(x):
        m = re.fullmatch(U, x)
        if m: agree(f"card 8: {x}", number(m[1]) * .44704, number(m[2]), .6)
        return number(m[1]) if m else 0
    old = re.findall(rf"\| Over ({U}) \| Nobody sleeps here", page), re.findall(rf"\| ({U}) or more \| Everybody leaves", page)
    if [len(x) for x in old] == [1, 1] and "Forecast gusts: sleep here only up to" not in page:
        top, out = speed(old[0][0][0]), speed(old[1][0][0]); return {"straps": [0, top], "none": [0, 0]}, {"straps": out, "none": out}, out
    m = re.findall(rf"\| Forecast gusts: sleep here only up to \| Ground wet or unknown \| Ground firm and dry \| \| --- \| --- \| --- \| \| Six straps set \| {cell} \| {cell} \| \| No straps, or unsure \| {cell} \| {cell} \|", page)
    go = re.findall(rf"\| Gust measured at the house \| Leave now, awake or asleep \| \| --- \| --- \| \| Six straps set \| ({U}) \| \| No straps, or unsure \| ({U}) \|", page); out = re.findall(rf"Everybody is out before a real gust of ({U})", page)
    if [len(m), len(go), len(out)] != [1, 1, 1] or old != ([], []): raise ValueError("card 8: the wind tables are gone, have other words, or stand there twice")
    a = [speed(x) for x in m[0][::3]]; return {"straps": a[:2], "none": a[2:]}, {"straps": speed(go[0][0]), "none": speed(go[0][3])}, speed(out[0][0])


def read(book):
    raw = {k: (Path(book) / f"{k}.md").read_text(encoding="utf-8") for k in {"cards/4-heating-lost", "guides/1-quick-start", "guides/5-without-a-hookup", "cards/8-storm-warning", "cards/10-sway-or-burst-tyre", "routines/2-before-driving-off", *(o[1] for o in OPEN), *(a[0] for a in ASKED)}}; text = {k: plain(t) for k, t in raw.items()}; g = {}
    def find(page, pattern):
        m = re.findall(pattern, text[page])
        if len(m) != 1: raise ValueError(f"{page}: found {len(m)} times: {pattern}. The words have changed: read them, then correct limits.py")
        return [number(x) for x in ((m[0],) if isinstance(m[0], str) else m[0]) if re.fullmatch(N, x)]
    def cold(what, f, c): agree(what, (f - 32) / 1.8, c, .6); return c
    c4, c8, leave = "cards/4-heating-lost", "cards/8-storm-warning", "routines/2-before-driving-off"; T = rf"{N} °F \({N} °C\)"
    g["battery_c"] = cold("card 4", *find(c4, rf"On battery, on a 20 or 15 A outlet, or with only the garden unit or none: nobody sleeps here when the forecast low is under {T}"))
    x = find(c4, rf"on a 30 A post, forecast low at least: both climate units work: {T}\. Only the room unit: {T}\."); g["both_c"], g["room_c"] = cold("card 4", *x[:2]), cold("card 4", *x[2:])
    quick = "guides/1-quick-start"; x = find(quick, rf"\| High over {T} or low under {T}, any day or the day before \| Stay elsewhere \|"); g["high_c"] = cold(quick, *x[:2]); g["low_c"] = cold(quick, *x[2:])
    x = find("guides/2-where-to-park", rf"No stay with a high over {T}, or {T} or colder, on any day of it or the day before"); agree("too hot, guide 2 and the quick start", cold("guide 2", *x[:2]), g["high_c"], 0); g["tray_c"] = cold("guide 2", *x[2:])      # tests/test_may_we.py holds it against TRAY_C
    if g["low_c"] > g["both_c"]: raise ValueError("the quick start's low without a stay is warmer than card 4's line")
    five, = find("guides/5-without-a-hookup", rf"Battery at bedtime: both halves at {N}%, refrigerator on half B, water valves and water lamp off for the night\. Their switch is still to be built: until then, or with less, plug in or sleep elsewhere")
    g["battery_pct"], = find(c4, rf"No night on battery before the switch in guide 5 is built; then both halves at {N}% at bedtime"); agree("charge at bedtime, card 4 and guide 5", g["battery_pct"], five, 0); find(c4, "bed fan and mixing fans running, units on high all night"); g["shore_pct"], = find(c4, rf"Both battery halves at {N}% at bedtime"); g["bed_c"] = cold("card 4", *find(c4, rf"a unit stops, at the bed {T} for"))
    g["sleep_gust"], g["leave_gust"], g["gust_out"] = gusts(text[c8])
    g["wind"], g["gust_go"] = steps(raw["cards/10-sway-or-burst-tyre"])
    front, f_qt, rear, r_qt, fresh, gal = find(leave, rf"Left after draining, at most: {N} L \({N} qt\) in front, {N} L \({N} qt\) at the rear, {N} L \({N} gal\) in the drinking tank"); agree("left in front", front, f_qt * .946, .5); agree("left at the rear", rear, r_qt * .946, .5); agree("left in the drinking tank", fresh, gal * 3.785, .5); g["left_l"] = {"waste": min(front, rear), "grey": min(front, rear), "fresh": fresh}      # nothing says which of the two waste tanks is in front: the smaller figure for both
    find(leave, rf"Drinking tank and both waste tanks: waste tanks rinsed, house level to 1° .{{0,40}}valve open at least 3 minutes and until one minute after the last run, then shut")
    g["total_lb"], kg = find(leave, rf"Total shown: {N} lb \({N} kg\) or less"); agree("total weight", g["total_lb"] * .4536, kg, 5)
    g["hitch_pct"], g["hitch_lb"], kg, g["hitch_min_lb"], low = find(leave, rf"Hitch weight: at least {N}% of the house's weight, at most {N} lb \({N} kg\), always at least {N} lb \({N} kg\)"); agree("hitch weight", g["hitch_lb"] * .4536, kg, 5); agree("least hitch weight", g["hitch_min_lb"] * .4536, low, 5)
    low, high, *_ = find("cards/10-sway-or-burst-tyre", rf"{N} to {N} lb \({N} to {N} kg\)"); agree("least hitch weight, page 2 and card 10", g["hitch_min_lb"], low, 0); agree("hitch weight, page 2 and card 10", g["hitch_lb"], high, 0)
    if g["hitch_min_lb"] >= g["hitch_lb"]: raise ValueError("the least hitch weight is as large as the most")
    g["top"], k1, g["sign"], legal, g["bend"], k2, g["corner"], k3, g["wet"], k4, g["wet_bend"], k5 = find(leave, rf"{N} mph \({N} km/h\) at most\. Bends, ramps: {N} mph under the yellow sign; none: at least {N} under the legal limit; {N} mph \({N} km/h\) at most\. Street corner {N} mph \({N} km/h\)\. Wind: slower, card 10\. Wet road: {N} mph \({N} km/h\), {N} mph \({N} km/h\) in every bend"); [agree(f"page 2, speed {k}", g[k] * 1.609, x, 1.5) for k, x in zip(("top", "bend", "corner", "wet", "wet_bend"), (k1, k2, k3, k4, k5))]; agree("bends with and without a sign", g["sign"], legal, 0); find("cards/10-sway-or-burst-tyre", rf"at least {N} mph under the yellow sign, at a 15 mph sign 5; no sign: at least {N} mph under the legal limit")
    for page, words in ASKED:
        if text[page].count(words) != 1: raise ValueError(f"{page}: \"{words}\" has changed: read it, then correct the box in may_we.py and ASKED")
    for _, page, words, *_ in OPEN:
        if words not in text[page]: raise ValueError(f"{page} no longer says: {words}. Settled? Then take it out of OPEN in limits.py, else correct the words")
    g["open"] = [[k, title, card] for k, _, _, title, card in OPEN]
    if unread(book): g["open"] += [[k, "The handbook has a new rule that this page may not know yet", "0-which-card"] for k in ("sleep", "tow")]
    return g


def rules(book):
    """{hash: line} of every line of the handbook that forbids sleeping, staying or towing."""
    return {hashlib.sha256(l.encode()).hexdigest()[:16]: f"{f.parent.name}/{f.stem}: {l}" for f in sorted(Path(book).glob("*/*.md")) for l in (plain(x).strip() for x in f.read_text(encoding="utf-8").splitlines()) if RULE.search(l)}


def unread(book): seen = set(READ.read_text(encoding="utf-8").split()) if READ.exists() else set(); return [l for h, l in rules(book).items() if h not in seen]


def built():
    """From the handbook in the repository, with the sizes of the tanks from the project's numbers."""
    import yaml
    root = HERE.parents[1]; g = read(root / "handbook"); w = yaml.safe_load((root / "params/th01.yaml").read_text(encoding="utf-8"))["water"]; g["tanks_l"] = {k: w[f"tank_{k}"]["value"] for k in ("waste", "grey", "fresh")}; return fits(g)


if __name__ == "__main__":
    book = HERE.parents[1] / "handbook"; new = unread(book); print("\n".join(new) or "no new rules")
    if "--read" in sys.argv: READ.write_text("\n".join(sorted(rules(book))) + "\n", encoding="utf-8")
    print(json.dumps(built(), indent=1))
