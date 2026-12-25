# SPDX-License-Identifier: GPL-3.0-or-later
"""The interface sheets name real files and real mismatches, and the check can tell an open mismatch from a closed one. A corrected design must not fail here."""
import importlib.util, re, sys
import yaml
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def own_name(name):
    """Loads interfaces/<name>.py as interfaces_<name>, because cad/route and interior have a check.py too."""
    spec = importlib.util.spec_from_file_location(f"interfaces_{name}", ROOT / f"interfaces/{name}.py"); m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m); return m


C = own_name("check")
SHEETS = [s for s in sorted((ROOT / "interfaces").glob("ICD-*.md")) if s.name[:6] != "ICD-01"]
FMEA = {l.split(",")[0] for l in (ROOT / "safety/fmea.csv").read_text(encoding="utf-8").splitlines()}
LIST = (ROOT / "interfaces/mismatches.md").read_text(encoding="utf-8")


def test_every_mark_in_a_sheet_is_in_the_list():
    listed = set(re.findall(r"^\| \*\*(M-\d\d)\*\*", LIST, re.M)); used = {m for s in SHEETS for m in re.findall(r"M-\d\d", s.read_text(encoding="utf-8"))}
    assert len(SHEETS) == 13 and used <= listed and set(C.status(C.figures())) <= listed


def test_links_in_the_index_exist():
    for link in re.findall(r"\]\(([^)]+)\)", (ROOT / "interfaces/README.md").read_text(encoding="utf-8")): assert (ROOT / "interfaces" / link).exists(), link


def test_heater_by_hand():
    """1,440 W in place of 750: room unit 1,000 + sockets 300 + 1,440 = 2,740 W."""
    row = {l["n"]: l["run"] for l in C.E["loads"]}
    assert C.figures()["half A with the water design's heater, W"] == row["Room mini-split"] + row["Room sockets"] + 1440


def test_a_corrected_heater_and_pump_close_their_mismatches(monkeypatch):
    monkeypatch.setitem(C.L["Water heater"], "run", 1440)
    for l in C.L.values():
        if "pump" in l["n"].lower(): monkeypatch.setitem(l, "half", C.L[C.ROWS["valve"]]["half"]); monkeypatch.setitem(l, "shed", 0)
    s = C.status(C.figures()); assert not (s["M-09"] or s["M-06"] or s["M-07"])


def test_the_register_and_the_list_and_the_test_plan_agree():
    reg = C.load("interfaces/mismatches.yaml"); listed = set(re.findall(r"^\| \*\*(M-\d\d)\*\*", LIST, re.M)); plan = (ROOT / "interfaces/test-plan.md").read_text(encoding="utf-8")
    tests = {t: row for row in plan.splitlines() for t in re.findall(r"^\| \*\*(IT-\d\d)\*\*", row)}
    assert set(reg) == listed and sum(m["safety"] for m in reg.values()) == 39
    for n, m in reg.items():
        assert m["status"] in ("open", "answered", "decided", "closed") and (m["status"] == "open") == (m["decision"] is None), n
        assert all(f in FMEA for f in m.get("fmea", [])), n
        assert m["proof"] and all(n in tests[t] for t in m["proof"]), n


def test_every_sheet_has_a_test():
    plan = (ROOT / "interfaces/test-plan.md").read_text(encoding="utf-8"); more = (ROOT / "interfaces/test-plan-2.md").read_text(encoding="utf-8")
    for s in SHEETS: assert f"## {s.name[:6]}" in plan or f"| {s.name[:6]}: " in more, s.name


def test_closed_but_still_there_is_reported(monkeypatch):
    real = C.load; reg = real("interfaces/mismatches.yaml")
    for m in reg.values(): m["status"] = "closed"
    monkeypatch.setattr(C, "load", lambda p: reg if p.endswith("mismatches.yaml") else real(p)); found = C.status(C.figures())
    assert {r[0] for r in C.table() if "CHECK BY HAND" in r[4]} == {n for n, o in found.items() if o}


def test_split_and_renamed_rows(monkeypatch):
    """Split as proposed in M-07: nothing left to say. Renamed without telling the check: it says so and does not guess."""
    base = dict(C.L[C.ROWS["valve"]]); extra = {"Drinking pump": {**base, "n": "Drinking pump", "shed": 0}, "Nutrient pumps": {**base, "n": "Nutrient pumps", "half": "B", "shed": 0}, "Feed pump": {**base, "n": "Feed pump", "half": "B", "shed": 2}}
    monkeypatch.setattr(C, "L", {**C.L, **extra}); monkeypatch.setattr(C, "ROWS", {**C.ROWS, "drink": "Drinking pump", "nutrient": "Nutrient pumps"})
    s = C.status(C.figures()); assert s["M-06"] is False and s["M-07"] is False
    monkeypatch.setattr(C, "ROWS", {**C.ROWS, "drink": "no such row", "heater": "no such row"}); s = C.status(C.figures())
    assert s["M-06"] is None and s["M-09"] is None and any(r[4] == "cannot tell" for r in C.table())


def test_first_tests_by_hand():
    F = own_name("first_tests")
    s = F.survive(); assert s["half A lost"]["tap water"] is False and s["half B lost"]["fresh air"] is True and s["all house power lost"]["alarms"] is True
    assert (("overflow of T-501",), "T-501", ["drying coils"], "valve XV-104") in F.backflow()
    assert any(set(f) == {"overflow of T-501", "level switch T-501"} and "nothing" in left for f, _, _, left in F.backflow()) and s["half B lost"]["hot water"] is False
    fixed = {**F.VESSELS, "T-501": {**F.VESSELS["T-501"], "in": {k: v or ["coil drain valve"] for k, v in F.VESSELS["T-501"]["in"].items()}}}      # coils drained away when the tank is full
    assert not any(len(f) == 1 and v == "T-501" for f, v, *_ in F.backflow(fixed))
    same = [{**l, "half": "B", "shed": 0} if "tap water" in l["does"] else l for l in F.LOADS]; r = F.survive(same); assert r["half A lost"]["tap water"] and r["charge below 12%"]["tap water"]   # one half, never shed


def test_load_list_is_complete_or_says_so():
    F = own_name("first_tests")
    assert len({l["id"] for l in F.LOADS}) == len(F.LOADS)
    for l in F.LOADS: assert l["src"] and (l.get("gap") or None not in (l["run"], l["start"], l["h"], l["half"])), l["id"]
    for d in {tuple(x) for v in F.VESSELS.values() for x in v["drops"]}: assert any(l[0] == d[0] and l[1] == d[1] and (l[2].get("gap") or l[2].get("breaker")) for l in F.load("water/system.yaml")["links"] if len(l) > 2), d


def test_status_of_the_54_disagreements_counts_right():
    text = (ROOT / "interfaces/disagreements-status.md").read_text(encoding="utf-8")
    groups = {name: re.findall(r"^\| N-(\d\d) ", part, re.M) for name, part in re.findall(r"\| \*\*(Closed|Decided|Open)[^*]*\*\* \| \| \|\n(.*?)(?=\| \| \*\*|\n\n)", text, re.S)}
    assert {k: len(v) for k, v in groups.items()} == {"Closed": 2, "Decided": 30, "Open": 22}
    assert sorted(int(n) for v in groups.values() for n in v) == list(range(1, 55))
    reg = yaml.safe_load((ROOT / "interfaces/mismatches.yaml").read_text(encoding="utf-8"))
    still = {k for k, m in reg.items() if m["status"] == "open"}
    assert still == set(re.findall(r"M-\d\d", text.split("## The older list")[1])) and f"{len(reg)} points: {len(still)} open" in text


def test_cart_study_adds_up_and_names_real_dangers_and_rules():
    text = (ROOT / "safety/battery-place-hazards.md").read_text(encoding="utf-8"); sheet = (ROOT / "interfaces/ICD-12-battery-carts.md").read_text(encoding="utf-8")
    known = (ROOT / "safety/hazard-list.md").read_text(encoding="utf-8") + "".join(p.read_text(encoding="utf-8") for p in (ROOT / "requirements").glob("*.sdoc"))
    for mark in set(re.findall(r"\b(?:HZ-\d\d|SAF-\d\d|SYS-\d{3})\b", text + sheet)): assert mark in known, mark
    assert 272 + 14 + 124 == 410 and "| Two carts with two Discover units | 410 | +48 |" in text and 410 - 362 == 48
    assert "DECIDED since: the batteries stay on board" in text and "RECORD ONLY" in sheet and "never locks a door" in sheet


def test_cold_night_alarm_shows_its_sums():
    import importlib.util as U
    spec = U.spec_from_file_location("cold_night", ROOT / "sim/interfaces/cold_night.py"); N = U.module_from_spec(spec); spec.loader.exec_module(N)
    text = (ROOT / "interfaces/ICD-13-cold-night-alarm.md").read_text(encoding="utf-8"); numbers = lambda row, unit: [float(x) for x in re.findall(r"([\d.]+)\*?\*? " + unit, row)]
    for high in (80, 50):
        want = [N.hours(-15, high, 35), N.AGED * N.hours(-15, high, 35), N.AGED * N.hours(-15, high, 35, 2, 1.5)]
        assert numbers(next(r for r in text.splitlines() if r.startswith(f"| From {high}%")), "h") == [round(w, 1) for w in want]
    more = [round(N.hours(-15, h, 35, more=N.UNLOCKED), 1) for h in (50, 80)]; assert f"lasts {more[0]} hours from 50% and {more[1]} hours from 80%" in text
    assert f"still gives {N.AGED * N.hours(-15, 80, 35, 2, 1.5, N.UNLOCKED):.1f} hours from 80%" in text
    rows = text.split("| House | Alarm after")[1].splitlines()[2:6]
    for row, k in zip(rows, N.HOUSES.values()):
        t = N.cooling(**k); m = N.alarm_minute(t)
        assert [m] + [round(x, 1) for x in (t[m - 1], t[m + 19], t[m + 119])] == numbers(row, "min") + numbers(row, "°C")[-3:], row
    assert f"after {', '.join(str(N.alarm_minute(N.cooling(**k), 2)) for k in list(N.HOUSES.values())[:3])} and 26 minutes" in text
    need = [round(N.battery(c)[0]) for c in N.CHAINS.values()]; assert need == [187, 49] and "needs 187 Wh of the 197" in text and "needs 49 of 49" in text
    marks = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "requirements").glob("*.sdoc"))
    assert all(m in marks for m in re.findall(r"SAF-\d\d|SYS-\d{3}", text))


def test_every_open_point_is_sorted_once_into_the_closing_lists():
    text = (ROOT / "interfaces/disagreements-to-close.md").read_text(encoding="utf-8"); found = set(re.findall(r"\b[MN]-\d\d\b", text))
    register = yaml.safe_load((ROOT / "interfaces/mismatches.yaml").read_text(encoding="utf-8"))
    assert found == {k for k, m in register.items() if m["status"] == "open"} | {f"N-{i:02d}" for i in range(1, 55)}


def test_nights_off_the_grid_show_their_sums():
    import importlib.util as U
    spec = U.spec_from_file_location("cold_night", ROOT / "sim/interfaces/cold_night.py"); N = U.module_from_spec(spec); spec.loader.exec_module(N)
    text = (ROOT / "interfaces/disagreements-to-close.md").read_text(encoding="utf-8"); a, b, c = (f"{N.full_night(-15, s):.1f}" for s in (1, .8, .4)); d, e, f = (f"{N.full_night(-15, s, N.UNLOCKED):.1f}" for s in (1, .8, .4))
    assert f"{a} hours new, {b} aged, {c} aged with one of the two units dead" in text and f"lock {d}, {e} and {f} hours" in text and round(N.load(-15) / 100) == 14


def test_every_line_still_owed_names_its_threads_and_no_open_point_is_missing():
    text = (ROOT / "interfaces/owed.md").read_text(encoding="utf-8"); status = (ROOT / "interfaces/disagreements-status.md").read_text(encoding="utf-8")
    register = yaml.safe_load((ROOT / "interfaces/mismatches.yaml").read_text(encoding="utf-8"))
    closed = set(re.findall(r"^\| (N-\d\d) ", status.split("**Closed on paper")[1].split("**Decided")[0], re.M))
    want = {k for k, m in register.items() if m["status"] == "open"} | {f"N-{i:02d}" for i in range(1, 55)} - closed
    want |= {k for k, m in register.items() if re.search(r"TO CHECK|STILL SAID|NOT ", str(m["decision"]))}
    assert want <= set(re.findall(r"\b[MN]-\d\d\b", text)) and not closed & set(re.findall(r"\bN-\d\d\b", text))
    names = set(re.findall(r"\*\*(\w+)\*\* = ", text))
    for row in re.findall(r"^\| (?!Owes|---)([^|]+) \| ([^|]+) \|", text, re.M): assert set(", ".join(row).split(", ")) <= names, row
