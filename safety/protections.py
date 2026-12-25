# SPDX-License-Identifier: GPL-3.0-or-later
"""The list of protections that SAF-41 asks for. `--write` renews protections.md from protections.csv. It sorts and counts; tests, intervals and minutes are judgments that stand in the CSV."""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RETIRED = {31, 32, 58, 59}      # protections of the diesel heater, which left the design (DEC-058); a number is never given out again
ROUNDS = [("Before every trip", "every trip"), ("On every arrival", "every arrival"), ("Every month, and after every move", "month"), ("Every season", "each season"),
          ("Before winter", "before winter"), ("Before summer", "before summer"), ("Twice a year", "6 months"), ("Once a year", "12 months"), ("No test possible, or not built", "")]


def rows():
    with open(HERE / "protections.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def round_of(r):
    if r["who"] == "nobody":
        return ROUNDS[-1][0]
    if r["interval"].startswith("every day"):
        return "Every month, and after every move"
    return next((name for name, key in ROUNDS if key and r["interval"].startswith(key)), ROUNDS[-1][0])


def failures():
    with open(HERE / "fmea.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def hidden(f):
    """A failure row that says a protection can be dead unnoticed: hazard HZ-55, or rule SAF-41."""
    return "HZ-55" in f["hazard_id"] or "SAF-41" in f["requirement_id"]


def page(rs):
    none, own = [r for r in rs if r["part"] == "none"], [r for r in rs if r["minutes"]]
    monthly = [r for r in own if round_of(r) == ROUNDS[2][0]]
    top = (HERE / "protections-top.md").read_text(encoding="utf-8").strip()
    out = [top.format(total=len(rs), none=len(none), monthly=len(monthly), minutes=sum(int(r["minutes"]) for r in monthly), nobody=sum(r["who"] == "nobody" for r in rs)), ""]
    for name, _ in ROUNDS:
        part = [r for r in rs if round_of(r) == name]
        if not part:
            continue
        out += [f"## {name}", "", "| No. | Protection | Against | Test | Who, minutes | How often | End date | Part | Still needed |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for r in part:
            who = r["who"] + (f", {r['minutes']}" if r["minutes"] else "")
            out.append(f"| {r['id']} | **{r['protection']}** ({r['rules']}{'; ' + r['failures'] if r['failures'] else ''}) | {r['against']} | {r['test']} | {who} | {r['interval']} | {r['end_date']} | {'**none**' if r['part'] == 'none' else r['part']} | {r['still_needed']} |")
        out.append("")
    return "\n".join(out) + (HERE / "protections-end.md").read_text(encoding="utf-8")


if __name__ == "__main__":
    text = page(rows())
    if "--write" in sys.argv:
        (HERE / "protections.md").write_text(text, encoding="utf-8", newline="\n")
    print(text)
