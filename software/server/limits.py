# SPDX-License-Identifier: GPL-3.0-or-later
"""The limits for sleeping and towing, read out of the owner's handbook, which is their only place. Nothing here is a copy: a sentence that this file no longer
finds stops the build and the tests, so that a changed rule is looked at by a person. The server gets the result as limits.json (make.py --out)."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; N = r"(-?[\d,.]*\d)"
# What the handbook itself calls unsettled. While the sentence stands there, the answer is no. When it is gone, the build stops here until somebody has read why and takes the line out.
OPEN = (("sleep", "routines/1-arriving", "Its stand and force are not settled: until then nobody sleeps here", "The pull test for the anchors is not settled yet", "1-arriving"),
    ("frost", "cards/4-heating-lost", "Without a working wake-up alarm nobody sleeps here in frost. None is designed yet", "No alarm that wakes people on a cold night exists yet", "4-heating-lost"),
    ("tow", "routines/2-before-driving-off", "NOBODY CAN TOW BY THIS PAGE YET. Coupler, chains and legs are not settled", "Coupler, chains and legs are not settled yet", "2-before-driving-off"),
    ("tow", "routines/2-before-driving-off", "Not shown yet that the pumps can feed plants from tanks this low: until then do not tow", "Nobody has shown yet that the garden survives the trip", "9-garden-on-the-road"))


def plain(t): return re.sub(r"\s+", " ", re.sub(r"<!--.*?-->|[*†>\\]", "", t, flags=re.S))


def steps(card):
    """The wind table of card 10: [{upto, speed, bend, bend_from}] and the gust above which nobody sets off. All in mph. A line it does not understand is an error."""
    out, stop = [], None
    lines = [plain(l).strip() for l in card.splitlines()]; at = [i for i, l in enumerate(lines) if l.startswith("| Gusts |")]
    if len(at) != 1: raise ValueError("card 10: the wind table is gone, or there are two")
    for l in lines[at[0] + 2:]:
        if not l.startswith("|"): break
        gust, do = [x.strip() for x in l.strip("| ").split("|")]; up = re.match(rf"Up to {N} mph \(\d+ m/s\)$", gust); over = re.match(rf"Over {N} mph$", gust); road = "already on the road" in gust
        a = re.match(rf"{N} mph \(\d+ km/h\)(?:; over {N} mph: {N} \(\d+ km/h\) in every bend|, bends {N})$", do)
        if up and a and stop is None: out.append({"upto": float(up[1]), "speed": int(a[1]), "bend": int(a[3] or a[4]), "bend_from": float(a[2] or 0)})
        elif over and do == "Do not set off" and stop is None: stop = float(over[1])
        elif stop is None or not (road or over and do.startswith("Do not tow")): raise ValueError(f"card 10, wind table: not understood: {l}")
    if not out or stop != out[-1]["upto"] or [s["upto"] for s in out] != sorted(s["upto"] for s in out) or any(a["speed"] < b["speed"] for a, b in zip(out, out[1:])): raise ValueError("card 10, wind table: the lines do not follow each other")
    return out, stop


def read(book):
    raw = {k: (Path(book) / f"{k}.md").read_text(encoding="utf-8") for k in ("cards/4-heating-lost", "cards/8-storm-warning", "cards/10-sway-or-burst-tyre", "routines/1-arriving", "routines/2-before-driving-off")}; text = {k: plain(t) for k, t in raw.items()}
    def find(page, pattern):
        m = re.findall(pattern, text[page])
        if len(m) != 1: raise ValueError(f"{page}: found {len(m)} times: {pattern}")
        return [float(x.replace(",", "")) for x in ((m[0],) if isinstance(m[0], str) else m[0]) if re.fullmatch(N, x)]
    cold, storm, arrive, leave = "cards/4-heating-lost", "cards/8-storm-warning", "routines/1-arriving", "routines/2-before-driving-off"; g = {}
    g["battery_c"], = find(cold, rf"On battery: nobody sleeps here when the forecast low is under \d+ °F \({N} °C\)")
    g["both_c"], g["room_c"] = find(cold, rf"On shore power: both climate units work: \d+ °F \({N} °C\)\. Only the room unit: \d+ °F \({N} °C\)\. Only the garden unit, or none: nobody sleeps in frost")
    g["frost_soc"], = find(cold, rf"Both battery halves at {N}% at bedtime, else nobody sleeps in frost")
    g["alarm_soc"], g["bed_c"] = find(cold, rf"Alarm in frost: battery at {N}%, a unit stops, or {N} °C")
    find(cold, "NOBODY SLEEPS WHILE THE DIESEL HEATER RUNS")
    g["gust"], = find(storm, rf"\| Over {N} mph \(\d+ m/s\) \| Nobody sleeps here"); g["gust_leave"], = find(storm, rf"\| {N} mph \(\d+ m/s\) or more \| Everybody leaves")
    g["gust_anchors"], = find(arrive, rf"Anchors: six, where lines are marked\. Wet, soft or icy ground, rain or gusts of {N} mph forecast: nobody sleeps here")
    g["wind"], g["gust_go"] = steps(raw["cards/10-sway-or-burst-tyre"])
    g["waste_l"], = find(leave, rf"Both waste tanks empty.{{0,60}}? {N} L \([\d.]+ gal\) at most in each"); find(leave, "Drinking tank empty")
    g["total_lb"], = find(leave, rf"Total shown: {N} lb \([\d,]+ kg\) or less")
    g["hitch_pct"], g["hitch_lb"] = find(leave, rf"Hitch weight: not under {N}% of the house's weight, not over {N} lb")
    g["top"], g["sign"], g["bend"], g["wet"], g["wet_bend"] = find(leave, rf"{N} mph \(\d+ km/h\) at most\. Bends and ramps: {N} mph under the yellow sign, never over {N} mph \(\d+ km/h\), slowed down before the bend\. Wet road: {N} mph \(\d+ km/h\), {N} mph \(\d+ km/h\) in every bend")
    for _, page, words, *_ in OPEN:
        if words not in text[page]: raise ValueError(f"{page} no longer says: {words}. Settled? Then take it out of OPEN in limits.py, else correct the words")
    g["open"] = [[k, title, card] for k, _, _, title, card in OPEN]
    return g


def load():
    """What make.py wrote beside this file, or in the repository the handbook itself. None: no rules, and then the answer is no."""
    try:
        f = HERE / "limits.json"; return json.loads(f.read_text(encoding="utf-8")) if f.exists() else built()
    except (OSError, ValueError, IndexError): return None


def built():
    """From the handbook in the repository, with the sizes of the tanks from the project's numbers."""
    import yaml
    root = HERE.parents[1]; g = read(root / "handbook"); w = yaml.safe_load((root / "params/th01.yaml").read_text(encoding="utf-8"))["water"]; g["tanks_l"] = {k: w[f"tank_{k}"]["value"] for k in ("waste", "grey")}; return g
