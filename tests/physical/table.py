# SPDX-License-Identifier: GPL-3.0-or-later
"""Writes the tables in reports/gate-4/physical-tests.md from tests.csv and adds up cost and time.  python tests/physical/table.py"""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
STAGES = {"A": "A. Bench and mock-up, before anything big is ordered", "B": "B. Bare trailer, before the house goes on it",
          "C": "C. Closed shell, before the interior goes in", "D": "D. Finished house, standing still, nobody sleeps in it",
          "E": "E. On the scale, the track and the road", "F": "F. Living in it, watched"}


def build():
    rows = list(csv.DictReader(open(Path(__file__).with_name("tests.csv"), encoding="utf-8"))); out = []
    usd = lambda n: f"{n:,}"; total = lambda r: [sum(int(x[k]) for x in r) for k in ("cost_low", "cost_high", "days")]
    out += ["| Stage | Tests | Days of work | Longest single test | Cost, US dollars |", "| --- | --- | --- | --- | --- |"]
    for s, name in STAGES.items():
        r = [x for x in rows if x["stage"] == s]; lo, hi, d = total(r)
        out.append(f"| {name} | {len(r)} | {d} | {max(int(x['weeks']) for x in r)} weeks | {usd(lo)} to {usd(hi)} |")
    lo, hi, d = total(rows); out += [f"| **All** | **{len(rows)}** | **{d}** | | **{usd(lo)} to {usd(hi)}** |", ""]
    for s, name in STAGES.items():
        out += [f"### {name}", "", "| Test | Proves | Passes when | Needs | Who | Work, start to end | US dollars |", "| --- | --- | --- | --- | --- | --- | --- |"]
        out += [f"| **{x['id']}** {x['test']} | {x['proves']} | {x['pass']} | {x['equipment']} | {x['who']} | {x['days']} days, {x['weeks']} weeks | {usd(int(x['cost_low']))} to {usd(int(x['cost_high']))}. {x['cost_basis']} |"
                for x in rows if x["stage"] == s] + [""]
    return "\n".join(out).replace(" 1 weeks", " 1 week").replace("| 1 days", "| 1 day")


if __name__ == "__main__":
    f = ROOT / "reports/gate-4/physical-tests.md"; t = f.read_text(encoding="utf-8"); a, b = "<!-- table -->\n", "<!-- end -->"
    f.write_text(t[:t.index(a) + len(a)] + build() + t[t.index(b):], encoding="utf-8"); print("\n".join(build().splitlines()[:9]))
