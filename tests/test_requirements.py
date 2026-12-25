# SPDX-License-Identifier: GPL-3.0-or-later
"""Gate 1 asks that every requirement can be tested. These checks catch a missing limit, proof, owner or link, not a bad limit."""
import csv, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "params"))
from check_params import load  # noqa: E402

VAGUE = r"\b(adequate|sufficient|appropriate|as needed|if possible|user-friendly|reasonable|good enough|excellent|minimi[sz]ed?|maximi[sz]ed?|optimi[sz]ed?|TBD|TBC)\b"
STANDING = ("Met", "Partly met", "Not met", "Unmet", "Not studied", "Not designed", "Not started", "Frame met", "Applies only")
LABELS = ("MEASURED", "SIMULATED", "CALCULATED", "SOURCED", "ASSUMED")


def reqs():
    out = {}
    for f in sorted((ROOT / "requirements").glob("*.sdoc")):
        for block in f.read_text(encoding="utf-8").split("\n[REQUIREMENT]\n")[1:]:
            r = dict(re.findall(r"^([A-Z_]+): (.+)$", block, re.M)); r["PARENTS"] = re.findall(r"^  VALUE: (\S+)$", block, re.M)
            assert r["UID"] not in out, f"{r['UID']} appears twice"
            out[r["UID"]] = r
    return out


def hazards():
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in (ROOT / "safety/hazard-list.md").read_text(encoding="utf-8").splitlines() if l.startswith("| HZ-")]
    assert len({r[0] for r in rows}) == len(rows); return {r[0]: dict(harm=int(r[3]), reqs=r[5].split(", ")) for r in rows}


def faults(q, hz):
    bad = []
    for i, r in q.items():
        for k in ("TITLE", "STATEMENT", "PASS_LIMIT", "PROOF", "BASIS", "STANDING", "OWNER_ROLE"):
            if not r.get(k): bad.append(f"{i}: no {k}")
        if " shall " not in r.get("STATEMENT", ""): bad.append(f"{i}: no 'shall'")
        if not re.search(r"\d", r.get("PASS_LIMIT", "")): bad.append(f"{i}: pass limit without a number")
        for k in ("STATEMENT", "PASS_LIMIT"):
            if re.search(VAGUE, r.get(k, ""), re.I): bad.append(f"{i}: vague word in {k}")
        if not any(x in r.get("BASIS", "") for x in LABELS): bad.append(f"{i}: no evidence label")
        if not r.get("STANDING", "").startswith(STANDING): bad.append(f"{i}: standing not stated")
        bad += [f"{i}: unknown parent {p}" for p in r["PARENTS"] if p not in q]
        if not i.startswith("SYS-") and not r["PARENTS"]: bad.append(f"{i}: no parent")
        named = [h for h in r.get("HAZARDS", "").split(", ") if h]
        if i.startswith("SAF-") and not named: bad.append(f"{i}: no hazard")
        bad += [f"{i}: {h} does not name it back" for h in named if i not in hz.get(h, {"reqs": []})["reqs"]]
    for h, x in hz.items(): bad += [f"{h}: {i} does not name it back" for i in x["reqs"] if h not in q.get(i, {}).get("HAZARDS", "").split(", ")]
    return bad


def test_every_requirement_can_be_tested_and_every_hazard_is_covered():
    q, hz = reqs(), hazards(); assert not faults(q, hz)
    assert [f"SYS-{n:03}" for n in range(1, 19)] == [i for i in q if i.startswith("SYS-")] and len(hz) == 75


def test_gaps_are_caught():
    q, hz = reqs(), hazards(); q["SAF-01"]["PASS_LIMIT"] = "Adequate."; q["SYS-006"].pop("PROOF"); hz["HZ-09"]["reqs"] = ["SAF-99"]
    text = " ".join(faults(q, hz))
    for x in ("SAF-01: pass limit without a number", "SAF-01: vague word", "SYS-006: no PROOF", "HZ-09: SAF-99", "SAF-15: HZ-09"): assert x in text


def test_weight_limit_agrees_with_the_shared_numbers():
    p = load(); s = reqs()["SYS-001"]; assert f"{p['limits']['loaded_mass']['value']:,} kg (12,500 lb)" in s["STATEMENT"]
    ready = sum(v["value"] for k in ("mass_budget", "load_budget") for v in p[k].values()); assert f"shared numbers add up to {ready:,} kg" in s["STANDING"]
    assert f"{p['chassis']['design_mass']['value']:,} kg" in reqs()["SAF-06"]["STANDING"]


def test_compliance_rows_point_to_real_requirements():
    q = reqs(); rows = list(csv.DictReader((ROOT / "requirements/compliance-matrix.csv").open(encoding="utf-8")))
    assert len({r["id"] for r in rows}) == len(rows) and all(None not in r and r["status"] in ("READ", "READ-SUMMARY", "UNREAD") for r in rows)
    assert not [r["id"] for r in rows for i in r["requirement_id"].split("; ") if i and i not in q]
    cited = {c for r in q.values() for c in re.findall(r"CM-\d+", " ".join(v for v in r.values() if isinstance(v, str)))}; assert cited and cited <= {r["id"] for r in rows}
