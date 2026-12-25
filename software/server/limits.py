# SPDX-License-Identifier: GPL-3.0-or-later
"""The limits for sleeping and towing, read out of the owner's handbook, which is their only place. Nothing here is a copy: a sentence that this file no longer
finds stops the build and the tests. The server gets the result as limits.json (make.py --out).
    limits.py            shows the limits, and the lines of the handbook with a "nobody sleeps" or "do not tow" that nobody has compared with may_we.py yet
    limits.py --read     says that a person has compared them. Until then both pages answer no"""
import hashlib, json, math, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; N = r"(-?\d{1,3}(?:,\d{3})+(?![\d,])|-?\d+(?:\.\d+)?(?![\d,]))"; READ = HERE / "rules-read.txt"
# What the handbook itself calls unsettled. While the sentence stands there, the answer is no. When it is gone, the build stops here until somebody has read why and takes the line out.
OPEN = (("sleep", "routines/16-anchors", "Nobody sleeps in this house yet: six places for anchors can exist, today's frame has two, and no anchor is chosen", "The anchors are not chosen and today's frame has too few places for them", "16-anchors"),
    ("sleep", "guides/1-quick-start", "These things do not exist yet, so the answer is stop: nobody can tow or sleep by this page yet", "Window ladders, legs and the prop under the neck do not exist yet", "1-quick-start"),
    ("sleep", "routines/16-anchors", "With straps on, nobody switches the house on yet, not even two people, and so nobody sleeps here", "Nobody may switch the house on yet while the anchor straps are on", "16-anchors"),
    ("cold", "cards/4-heating-lost", "Without a working wake-up alarm nobody sleeps here in frost. None is designed yet", "No alarm that wakes people on a cold night exists yet", "4-heating-lost"),
    ("tow", "routines/2-before-driving-off", "NOBODY CAN TOW BY THIS PAGE YET. Coupler, chains and legs are not settled", "Coupler, chains and legs are not settled yet", "2-before-driving-off"),
    ("tow", "routines/2-before-driving-off", "Not shown yet that the pumps can feed plants from tanks this low: until then do not tow", "Nobody has shown yet that the garden survives the trip", "9-garden-on-the-road"))
RULE = re.compile(r"nobody sleeps|nobody can|sleep only|sleep elsewhere|stay elsewhere|stay only|do not (even )?(tow|set off|drive|stay|unhitch)|never (tow|set off|drive)|until then|no night|everybody leaves|leave before", re.I)
# what each limit may be at all; outside of it a misprint is more likely than a new rule
FIT = {"battery_c": (0, 20), "both_c": (-30, 5), "room_c": (-25, 10), "bed_c": (10, 20), "gust": (15, 45), "gust_leave": (30, 60), "gust_go": (10, 35), "waste_l": (0, 20), "total_lb": (8000, 12500), "hitch_pct": (10, 25), "hitch_lb": (1500, 3500), "top": (30, 55), "sign": (5, 20), "bend": (20, 50), "wet": (15, 50), "wet_bend": (10, 45)}


def plain(t): return re.sub(r"\s+", " ", re.sub(r"<!--.*?-->|[*†>\\]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t), flags=re.S))
def number(x): return float(x.replace(",", ""))
def agree(what, a, b, slack):
    if abs(a - b) > slack: raise ValueError(f"{what}: the two units do not say the same: {a:.1f} and {b:.1f}")


def steps(card):
    """The wind table of card 10: [{upto, speed, bend}] and the gust above which nobody sets off. All in mph. A line it does not understand is an error."""
    out, stop = [], None; lines = [plain(l).strip() for l in card.splitlines()]; at = [i for i, l in enumerate(lines) if l == "| Gusts | Straight, at most | Bends, at most |"]
    if len(at) != 1: raise ValueError("card 10: the wind table is gone, has other columns, or there are two")
    def speed(x):
        m = re.match(rf"{N} mph(?: \({N} km/h\))?$", x)
        if m and m[2]: agree(f"card 10: {x}", number(m[1]) * 1.609, number(m[2]), 1.5)
        return m and number(m[1])
    for l in lines[at[0] + 2:]:
        if not l.startswith("|"): break
        gust, straight, bend = [x.strip() for x in l[1:].rstrip("|").split("|")][:3]; up, over = re.match(rf"Up to {N} mph \({N} m/s\)$", gust), re.match(rf"Over {N} mph$", gust)
        if up and speed(straight) and speed(bend) and stop is None: agree(f"card 10: {gust}", number(up[1]) * .44704, number(up[2]), .6); out.append({"upto": number(up[1]), "speed": speed(straight), "bend": speed(bend)})
        elif over and straight == "Do not set off" and stop is None: stop = number(over[1])
        elif stop is None or not ("already on the road" in gust or over and straight.startswith("Do not tow")): raise ValueError(f"card 10, wind table: not understood: {l}")
    if not out or stop != out[-1]["upto"] or [s["upto"] for s in out] != sorted({s["upto"] for s in out}) or any(a[k] < b[k] for a, b in zip(out, out[1:]) for k in ("speed", "bend")): raise ValueError("card 10, wind table: the lines do not follow each other")
    return out, stop


def read(book):
    raw = {k: (Path(book) / f"{k}.md").read_text(encoding="utf-8") for k in {"cards/4-heating-lost", "cards/8-storm-warning", "cards/10-sway-or-burst-tyre", "routines/2-before-driving-off", *(o[1] for o in OPEN)}}; text = {k: plain(t) for k, t in raw.items()}; g = {}
    def find(page, pattern):
        m = re.findall(pattern, text[page])
        if len(m) != 1: raise ValueError(f"{page}: found {len(m)} times: {pattern}. The words have changed: read them, then correct limits.py")
        return [number(x) for x in ((m[0],) if isinstance(m[0], str) else m[0]) if re.fullmatch(N, x)]
    def cold(what, f, c): agree(what, (f - 32) / 1.8, c, .6); return c
    def wind(what, m, s): agree(what, m * .44704, s, .6); return m
    c4, c8, leave = "cards/4-heating-lost", "cards/8-storm-warning", "routines/2-before-driving-off"; T = rf"{N} °F \({N} °C\)"
    g["battery_c"] = cold("card 4", *find(c4, rf"On battery, on a 20 or 15 A outlet, or with only the garden unit or none: nobody sleeps here when the forecast low is under {T}"))
    x = find(c4, rf"On a 30 A post: both climate units work: {T}\. Only the room unit: {T}\."); g["both_c"], g["room_c"] = cold("card 4", *x[:2]), cold("card 4", *x[2:])
    find(c4, "Both battery halves full at bedtime, else nobody sleeps"); g["bed_c"] = cold("card 4", *find(c4, rf"a unit stops, or at the bed {T}"))
    g["gust"] = wind("card 8", *find(c8, rf"\| Over {N} mph \({N} m/s\) \| Nobody sleeps here")); g["gust_leave"] = wind("card 8", *find(c8, rf"\| {N} mph \({N} m/s\) or more \| Everybody leaves"))
    g["wind"], g["gust_go"] = steps(raw["cards/10-sway-or-burst-tyre"])
    g["waste_l"], _ = find(leave, rf"Both waste tanks empty.{{0,60}}? {N} L \({N} gal\) at most in each"); find(leave, rf"Drinking tank and both waste tanks: waste tanks rinsed, house level to 1° .{{0,40}}valve open at least 3 minutes and until one minute after the last run, then shut")
    g["total_lb"], kg = find(leave, rf"Total shown: {N} lb \({N} kg\) or less"); agree("total weight", g["total_lb"] * .4536, kg, 5)
    g["hitch_pct"], g["hitch_lb"], kg = find(leave, rf"Hitch weight: not under {N}% of the house's weight, not over {N} lb \({N} kg\)"); agree("hitch weight", g["hitch_lb"] * .4536, kg, 5)
    g["top"], _, g["sign"], g["bend"], _, g["wet"], _, g["wet_bend"], _ = find(leave, rf"{N} mph \({N} km/h\) at most\. Bends and ramps: {N} mph under the yellow sign, never over {N} mph \({N} km/h\), slowed down before the bend\. Wet road: {N} mph \({N} km/h\), {N} mph \({N} km/h\) in every bend")
    for _, page, words, *_ in OPEN:
        if words not in text[page]: raise ValueError(f"{page} no longer says: {words}. Settled? Then take it out of OPEN in limits.py, else correct the words")
    g["open"] = [[k, title, card] for k, _, _, title, card in OPEN]
    if unread(book): g["open"] += [[k, "The handbook has a new rule that this page may not know yet", "0-which-card"] for k in ("sleep", "tow")]
    return g


def rules(book):
    """{hash: line} of every line of the handbook that forbids sleeping, staying or towing."""
    return {hashlib.sha256(l.encode()).hexdigest()[:16]: f"{f.parent.name}/{f.stem}: {l}" for f in sorted(Path(book).glob("*/*.md")) for l in (plain(x).strip() for x in f.read_text(encoding="utf-8").splitlines()) if RULE.search(l)}


def unread(book): seen = set(READ.read_text(encoding="utf-8").split()) if READ.exists() else set(); return [l for h, l in rules(book).items() if h not in seen]


def fits(g):
    """The set is whole and believable."""
    good = lambda x, lo, hi: type(x) in (int, float) and math.isfinite(x) and lo <= x <= hi
    bad = [k for k, (lo, hi) in FIT.items() if not good(g.get(k), lo, hi)] + [f"wind {s}" for s in g["wind"] if not all(good(s.get(k), 5, 60) for k in ("upto", "speed", "bend"))] + [f"tank {k}" for k in ("waste", "grey") if not good(g["tanks_l"].get(k), 10, 500)] + [f"open {o}" for o in g["open"] if len(o) != 3 or o[0] not in ("sleep", "cold", "tow")]
    if bad or not g["wind"] or not g["both_c"] < g["room_c"] < g["battery_c"] or g["gust"] >= g["gust_leave"] or g["wind"][-1]["upto"] != g["gust_go"]: raise ValueError(f"limits not believable: {bad or 'their order'}")
    return g


def load():
    """What make.py wrote beside this file, or in the repository the handbook itself. None: no rules, and then the answer is no."""
    try:
        f = HERE / "limits.json"; return fits(json.loads(f.read_text(encoding="utf-8"))) if f.exists() else built()
    except (OSError, ValueError, IndexError, KeyError, TypeError, AttributeError): return None


def built():
    """From the handbook in the repository, with the sizes of the tanks from the project's numbers."""
    import yaml
    root = HERE.parents[1]; g = read(root / "handbook"); w = yaml.safe_load((root / "params/th01.yaml").read_text(encoding="utf-8"))["water"]; g["tanks_l"] = {k: w[f"tank_{k}"]["value"] for k in ("waste", "grey")}; return fits(g)


if __name__ == "__main__":
    book = HERE.parents[1] / "handbook"; new = unread(book); print("\n".join(new) or "no new rules")
    if "--read" in sys.argv: READ.write_text("\n".join(sorted(rules(book))) + "\n", encoding="utf-8")
    print(json.dumps(built(), indent=1))
