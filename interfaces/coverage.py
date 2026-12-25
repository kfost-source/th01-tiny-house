# SPDX-License-Identifier: GPL-3.0-or-later
"""Which test proves which safety rule, and where test or part is missing. `--write` renews safety-coverage.md. It counts and sorts; the judgments stand in safety-coverage.yaml."""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent
SYSTEM_RULES = {"SYS-006": 5, "SYS-007": 5, "SYS-008": 4, "SYS-009": 4, "SYS-011": 5}  # rules of the whole house that protect people; harm ASSUMED here
TEST = {"most": "**main limits**", "some": "a piece", "words": "words only", "none": "**none**"}
PART = {"example": "example found", "some": "incomplete", "none": "**none**", "place": "needs none"}
WEAK = ("none", "words")


def requirements():
    out = {}
    for f in ("safety-and-legal.sdoc", "system.sdoc"):
        for block in (ROOT / "requirements" / f).read_text(encoding="utf-8").split("\n[REQUIREMENT]\n")[1:]:
            r = dict(re.findall(r"^([A-Z_]+): (.+)$", block, re.M))
            if r["UID"].startswith("SAF-") or r["UID"] in SYSTEM_RULES:
                out[r["UID"]] = r
    return out


def harms():
    rows = re.findall(r"^\| (HZ-\d\d) \|([^|]*)\|[^|]*\| (\d) \|", (ROOT / "safety/hazard-list.md").read_text(encoding="utf-8"), re.M)
    return {h: int(n) for h, _, n in rows}


def rules():
    judged = yaml.safe_load((HERE / "safety-coverage.yaml").read_text(encoding="utf-8"))
    harm = harms()
    out = {}
    for uid, r in requirements().items():
        hz = [h for h in r.get("HAZARDS", "").split(", ") if h]
        out[uid] = dict(judged[uid], title=r["TITLE"], owner=r["OWNER_ROLE"], hazards=hz, harm=SYSTEM_RULES.get(uid) or max(harm[h] for h in hz))
    assert set(judged) == set(out), "a rule is missing or unknown"
    return out


def covered(r):
    """The main limits are tested on paper and no part is missing."""
    return r["test"] == "most" and r["part"] in ("example", "place")


def ranked(rs):
    return sorted(rs, key=lambda u: (rs[u]["test"] not in WEAK, -rs[u]["harm"], rs[u]["order"]))


def page(rs):
    n = lambda f: sum(map(bool, map(f, rs.values())))
    weak, partless = n(lambda r: r["test"] in WEAK), n(lambda r: r["part"] == "none")
    both = n(lambda r: r["test"] in WEAK and r["part"] == "none")
    deadly = n(lambda r: r["test"] in WEAK and r["harm"] == 5)
    top = (HERE / "safety-coverage-top.md").read_text(encoding="utf-8").strip()
    out = [top.format(total=len(rs), weak=weak, none=n(lambda r: r["test"] == "none"), words=n(lambda r: r["test"] == "words"), partless=partless, both=both, deadly=deadly,
                      most=n(lambda r: r["test"] == "most"), some=n(lambda r: r["test"] == "some"), covered=n(covered)), ""]
    out += ["## Rules without a test, or tested in words only", "", "Sorted by harm (5 can kill several people), then by our judgment of urgency.", "",
            "| Rule | Harm | Test | Part | What is missing | First step | Owner |", "| --- | --- | --- | --- | --- | --- | --- |"]
    row = lambda u, r: f"| **{u}** {r['title']} | {r['harm']} | {TEST[r['test']]}{' (' + ', '.join(r['its']) + ')' if r['its'] else ''} | {PART[r['part']]} | {r['hole']} | {r['first']} | {r['owner']} |"
    order = ranked(rs)
    out += [row(u, rs[u]) for u in order if rs[u]["test"] in WEAK]
    out += ["", "## Rules with a test, but with a hole or a missing part", "", "| Rule | Harm | Test | Part | What is missing | First step | Owner |", "| --- | --- | --- | --- | --- | --- | --- |"]
    out += [row(u, rs[u]) for u in order if rs[u]["test"] not in WEAK]
    out += ["", "## Every safety rule and its test", "", "| Rule | Hazards | Tests of the plan | How much | Other work in the repository | Part |", "| --- | --- | --- | --- | --- | --- |"]
    out += [f"| {u} | {', '.join(r['hazards']) or 'whole house'} | {', '.join(r['its']) or 'none'} | {TEST[r['test']]} | {r['other'] or 'none found'} | {PART[r['part']]} |" for u, r in sorted(rs.items())]
    seen = {i: [u for u in sorted(rs) if i in rs[u]["its"]] for i in plan()}
    out += ["", "## Every test and the safety rules it touches", "", "| Test | Safety rules |", "| --- | --- |"]
    out += [f"| {i} | {', '.join(us) or 'none: it proves that two systems fit together'} |" for i, us in seen.items()]
    return "\n".join(out) + "\n"


def plan():
    return sorted(set(re.findall(r"^\| \*\*(IT-\d\d)\*\*", (HERE / "test-plan.md").read_text(encoding="utf-8"), re.M)))


if __name__ == "__main__":
    text = page(rules())
    if "--write" in sys.argv:
        (HERE / "safety-coverage.md").write_text(text, encoding="utf-8")
    print(text.split("\n## ")[0])
