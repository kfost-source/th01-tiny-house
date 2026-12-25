# SPDX-License-Identifier: GPL-3.0-or-later
"""The report's tables must match electronics/normal-days/levers.csv, and more sun or less use must not cost normal days."""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]; ROWS = list(csv.DictReader(open(ROOT / "electronics/normal-days/levers.csv", encoding="utf-8"))); REP = (ROOT / "reports/gate-2/more-normal-days.md").read_text(encoding="utf-8")
CITY = ("Denver", "Minneapolis", "Seattle", "Phoenix", "Atlanta")


def row(name, group): return next(r for r in ROWS if r["change"] == name and r["group"].startswith(group))
def line(start): return [x.strip().strip("*") for x in next(l for l in REP.splitlines() if l.replace("*", "").startswith("| " + start)).split("|")[1:-1]]


def test_day_table():
    for text, r in (("Today's plan", row("as it is", "start")), ("With the five habits", row("habits", "sum")), ("And the climate unit on the fuller battery half", row("habits and sharing", "sum")), ("And 505 W panels", row("all", "sum"))):
        q = line(text); assert q[6] == f"{r['normal_mean']} / {r['hookup_mean']}"; assert q[1:6] == ["/".join(r[f"{c} {k}"] for k in ("normal", "saving", "hookup")) for c in CITY]


def test_ranking():
    names = {1: "panels: 540 W", 2: "panels: 505 W", 3: "hot water only", 4: "half the warm sink water and", 5: "saving mode starts", 6: "rooms cooled to 27", 7: "satellite dish", 8: "saving mode looks", 9: "rooms cooled to 26", 10: "air dried", 11: "room climate unit", 12: "one hot meal", 13: "in saving mode only: dish", 14: "main meal", 15: "in saving mode only: a shower", 16: "rooms heated", 17: "empty garden", 18: "in saving mode air dried"}
    won = lambda x: -int(x.split()[0]) if "worse" in x else int(x)
    for k, n in names.items():
        r = next(r for r in ROWS if r["group"] == "one change alone" and r["change"].startswith(n)); q = line(f"{k}. "); assert (won(q[1]), won(q[2])) == (int(r["normal_won"]), int(r["hookup_saved"])), n


def test_package_steps():
    steps = [r for r in ROWS if r["group"].startswith("package")]; table = REP.split("## Step by step")[1].split("Old house")[0]; q = [l.split("|")[2:4] for l in table.splitlines() if re.match(r"\| (?!Step|\*\*)", l)]
    num = lambda x: -int(x.split()[0]) if "worse" in x else int(x)
    assert [(num(a), num(b)) for a, b in q] == [(int(r["normal_won"]), int(r["hookup_saved"])) for r in steps]


def test_more_sun_never_costs_normal_days():
    a, b, c = (row(n, g) for n, g in (("as it is", "start"), ("panels: 485 W, common heavy glass", "one"), ("panels: 540 W in place of 430 on the same six places", "one")))
    for k in CITY: assert int(a[k + " normal"]) <= int(b[k + " normal"]) <= int(c[k + " normal"]) and int(a[k + " hookup"]) >= int(b[k + " hookup"]) >= int(c[k + " hookup"])


def test_the_germ_rule_is_kept_unless_the_group_says_otherwise():
    a, b = row("as it is", "start"), row("as it is", "if the germ"); own = {r["city"]: r for r in csv.DictReader(open(ROOT / "sim/twin/offgrid.csv", encoding="utf-8")) if r["case"] == "six roof panels" and r["garden"] == "no garden"}
    assert int(a["hookup_mean"]) > int(b["hookup_mean"]) + 10
    for c in CITY: assert int(own[c]["normal_days"]) == int(b[c + " normal"]) and int(own[c]["hookup_days"]) == int(b[c + " hookup"]), c


def test_noon_water_agrees_with_the_twins_own_run():
    own = {r["city"]: int(r["normal_days"]) for r in csv.DictReader(open(ROOT / "sim/twin/offgrid_levers.csv", encoding="utf-8")) if r["panels"] == "six" and r["change"].startswith("water heated once a day at noon")}
    mine = row("hot water only from about 13:00 to 17:30", "one")
    for c in CITY: assert abs(own[c] - int(mine[c + " normal"])) <= 5, c      # the twin moves the water of the saving mode to noon too
