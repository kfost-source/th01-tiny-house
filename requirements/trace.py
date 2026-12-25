# SPDX-License-Identifier: GPL-3.0-or-later
"""One line per requirement: design, virtual test, real test, hazard. Links are read from the files that hold them; nothing is judged here.

python requirements/trace.py            check only; ends with 1 when a link points nowhere or a gap is new, closed or not listed
python requirements/trace.py --write    the same, and renews traceability.md
python requirements/trace.py --gaps     prints every gap found, to compare with trace-gaps.yaml"""
import csv
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "requirements/traceability.md"
REQ, VT, IT, DEC, HZ = r"\b(?:SYS-\d{3}|(?:SAF|LEG)-\d\d)\b", r"\bVT-\d\d\b", r"\bIT-\d\d\b", r"\bDEC-\d{3}\b", r"\bHZ-\d\d\b"
OVERVIEW = {"closing.md", "combined.md", "failure-analysis.md", "virtual-tests.md", "physical-tests.md", "clean-rebuild.md", "concept-0.1-gaps.md"}  # name many rules, design none
WALK = "IT-26"  # reading through the handbook; proves no limit
KINDS = {"test": "no test of any kind", "virtual": "no numbered virtual test", "real": "no real test", "design": "no design item", "loose": "test tied to no requirement", "decision": "decision not in this repository version"}
text = lambda p: p.read_text(encoding="utf-8")


def read():
    """Everything the table is made of, as plain data, so that a test can plant faults in it."""
    d = dict(req={}, vt={}, it={}, pt={}, hz={}, fmea={}, named={}, steps={}, dec={p.stem for p in (ROOT / "decisions").glob("DEC-*.md")})
    for f in ("system.sdoc", "safety-and-legal.sdoc"):
        for block in text(ROOT / "requirements" / f).split("\n[REQUIREMENT]\n")[1:]:
            r = dict(re.findall(r"^([A-Z_]+): (.+)$", block, re.M)); assert r["UID"] not in d["req"], r["UID"] + " appears twice"
            d["req"][r["UID"]] = r
    for num, name, state in re.findall(r"^\| \*\*(VT-\d\d)\*\* ([^|]+) \| ([^|]+) \|", text(ROOT / "reports/gate-4/virtual-tests.md"), re.M): d["vt"][num] = (name.strip(), state.replace("*", "").strip().lower())
    for num, about in re.findall(r"^\| \*\*(IT-\d\d)\*\* \| ([^|]+) \|", text(ROOT / "interfaces/test-plan.md"), re.M): d["it"][num] = about
    for r in csv.DictReader(open(ROOT / "tests/physical/tests.csv", encoding="utf-8")): d["pt"][r["id"]] = r["proves"]
    for l in text(ROOT / "safety/hazard-list.md").splitlines():
        if l.startswith("| HZ-"): c = [x.strip() for x in l.strip("| ").split("|")]; d["hz"][c[0]] = c[5]
    for r in csv.DictReader(open(ROOT / "safety/fmea.csv", encoding="utf-8")): d["fmea"][r["id"]] = r["requirement_id"]
    for p in sorted([*(ROOT / "decisions").glob("DEC-*.md"), *(ROOT / "reports").glob("gate-[1-4]/*.md")]):
        if p.name not in OVERVIEW: d["named"][p.relative_to(ROOT).as_posix()] = set(re.findall(REQ, text(p)))
    for s in yaml.safe_load(text(ROOT / "manufacturing/plan.yaml"))["steps"]: d["steps"][s["id"]] = str(s)
    d["cover"] = yaml.safe_load(text(ROOT / "interfaces/safety-coverage.yaml"))
    d["gaps"] = {k: set(v or []) for k, v in yaml.safe_load(text(ROOT / "requirements/trace-gaps.yaml")).items()}
    return d


def link(d):
    """Rows of the table, and the gaps found in them."""
    rows, gaps, used = {}, {k: set() for k in KINDS}, set()
    for i, r in d["req"].items():
        own = " ".join(v for k, v in r.items() if k != "PROOF"); c = d["cover"].get(i, {})
        dec = {x.split("/")[1][:-3] for x, ids in d["named"].items() if x.startswith("decisions") and i in ids} | set(re.findall(DEC, own))
        x = dict(standing=r["STANDING"].split(":")[0].split(".")[0].split(",")[0], owner=r["OWNER_ROLE"], title=r["TITLE"], part=c.get("part"), dec=sorted(dec),
                 study=[f for f, ids in d["named"].items() if f.startswith("reports") and i in ids], step=[s for s, t in d["steps"].items() if re.search(rf"\b{i}\b", t)],
                 vt=sorted(set(re.findall(VT, r["PROOF"]))), hz=re.findall(HZ, r.get("HAZARDS", "")), pt=[p for p, t in d["pt"].items() if i in re.findall(REQ, t)],
                 it=sorted(({n for n, t in d["it"].items() if i in re.findall(REQ, t)} | set(c.get("its", []) if c.get("test") in ("most", "some") else [])) - {WALK}))
        rows[i] = x; used |= {*x["vt"], *x["it"]}
        if not (x["vt"] or x["it"] or x["pt"]): gaps["test"].add(i)
        if not (x["vt"] or x["it"]): gaps["virtual"].add(i)
        if not x["pt"]: gaps["real"].add(i)
        if not ([n for n in x["dec"] if n in d["dec"]] or x["study"]): gaps["design"].add(i)
        gaps["decision"] |= dec - d["dec"]
    gaps["loose"] = {t for t in d["vt"] if t not in used} | {p for p, t in d["pt"].items() if not re.findall(REQ, t)} | {t for t, a in d["it"].items() if t not in used and t != WALK and not re.search(r"\bM-\d\d\b", a)}
    return rows, gaps


def faults(d):
    """What must stop a merge."""
    rows, gaps = link(d); q, bad = d["req"], []
    def known(where, found, there): bad.extend(f"{where}: {x} does not exist" for x in sorted(set(found) - set(there)))
    for i, x in rows.items():
        known(i, x["vt"], d["vt"]); known(i, x["it"], d["it"]); known(i, x["hz"], d["hz"])
    known("safety-coverage.yaml", d["cover"], q)
    for i, c in d["cover"].items(): known(f"safety-coverage.yaml {i}", c.get("its", []), d["it"])
    for source in ("it", "pt", "hz", "fmea", "steps"):
        for n, t in d[source].items(): known(n, re.findall(REQ, t), q); known(n, re.findall(VT, t), d["vt"])
    for f, ids in d["named"].items(): known(f, ids, q)
    for k in KINDS:
        listed = d["gaps"].get(k, set())
        bad += [f"{x}: {KINDS[k]}, and trace-gaps.yaml does not say so" for x in sorted(gaps[k] - listed)] + [f"{x}: listed under '{k}' in trace-gaps.yaml, but that gap is closed or unknown. Take it out" for x in sorted(listed - gaps[k])]
    if len(d["vt"]) != 25: bad.append(f"{len(d['vt'])} virtual tests read, the brief has 25")
    return bad


def page(d):
    rows, gaps = link(d); n = len(rows); up = lambda p: f"[{Path(p).stem}](../{p})"; none = "**none**"
    passed = [i for i, x in rows.items() if x["vt"] and all(d["vt"].get(v, ("", ""))[1].startswith("pass") for v in x["vt"])]
    full = [i for i in rows if not any(i in gaps[k] for k in ("virtual", "real", "design"))]
    out = ["# Which design and which test stand behind each requirement", "",
           "Made by `python requirements/trace.py --write`; do not edit. The links come from the requirement files, decisions, study reports, build plan, test lists, hazard list and failure table.", "",
           f"**Of {n} requirements, {len(full)} have all three: a design item, a numbered virtual test and a planned real test. {len(passed)} have passed their virtual test.** A link says only that a file names the requirement. It does not say that the design is good or finished, or that the test covers the whole limit. And \"none\" can also mean that the work exists but never names the requirement; then its author adds the number.", "",
           "| Gap | How many | Which |", "| --- | --- | --- |"]
    out += [f"| {KINDS[k][0].upper() + KINDS[k][1:]} | {len(gaps[k])} | {', '.join(sorted(gaps[k])) or '–'} |" for k in KINDS]
    out += ["", "**How to read it.** *Design item*: a decision (DEC) or study that names the requirement, or is named by it; steps are those of the [build plan](../manufacturing/results.md). *No part* means that the [safety coverage](../interfaces/safety-coverage.md) found none chosen. "
            "*Virtual test*: VT from the [list of 25](../reports/gate-4/virtual-tests.md) with its state, IT from the [interface test plan](../interfaces/test-plan.md). IT-26, the reading of the handbook, is left out because it proves no limit. *Real test*: PT from the [plan](../reports/gate-4/physical-tests.md); none has started. "
            "A new gap, or a link to something that does not exist, stops the merge. The gaps above are known and listed in `trace-gaps.yaml`; **listed does not mean accepted.**", ""]
    for head, start in (("House as a whole", "SYS"), ("Safety", "SAF"), ("Law", "LEG")):
        out += [f"## {head}", "", "| Requirement | Standing | Design item | Virtual test | Real test | Hazard | Owner |", "| --- | --- | --- | --- | --- | --- | --- |"]
        for i, x in rows.items():
            if not i.startswith(start): continue
            design = [f"[{v}](../decisions/{v}.md)" if v in d["dec"] else f"{v} (not here yet)" for v in x["dec"]] + [up(f) for f in x["study"]]
            cell = ", ".join(design) if i not in gaps["design"] else ", ".join([none, *design])
            cell += (f"; steps {', '.join(x['step'])}" if x["step"] else "") + ("; no part" if x["part"] == "none" else "")
            tests = ", ".join([f"{v} ({d['vt'].get(v, ('', '?'))[1]})" for v in x["vt"]] + x["it"]) or none
            out.append(f"| **{i}** {x['title']} | {x['standing']} | {cell} | {tests} | {', '.join(x['pt']) or none} | {', '.join(x['hz']) or '–'} | {x['owner']} |")
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    data = read(); found = link(data)[1]
    if "--gaps" in sys.argv: print("\n".join(f"{k}: [{', '.join(sorted(v))}]" for k, v in found.items())); sys.exit()
    problems = faults(data)
    if "--write" in sys.argv: PAGE.write_text(page(data), encoding="utf-8", newline="\n")
    elif text(PAGE) != page(data): problems.append("traceability.md is out of date: python requirements/trace.py --write")
    print("\n".join(problems) or "every link leads somewhere and every gap is listed"); sys.exit(bool(problems))
