# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks the fault table of SAF-02: that no part, source or fault is skipped, that the logic answers known cases, and that text and report are up to date.
It cannot tell whether a real part behaves as the table says."""
import importlib.util, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent; HERE = ROOT / "sim/safety"
spec = importlib.util.spec_from_file_location("charge_faults", HERE / "charge_faults.py"); cf = importlib.util.module_from_spec(spec); spec.loader.exec_module(cf)
REPORT = (ROOT / "reports/gate-3/charge-faults.md").read_text(encoding="utf-8")
low = lambda g, *f, **k: min(r["t"] for r in cf.frost(g, f, **k))


def test_every_part_is_defined_used_and_tried():
    for g in cf.D["designs"]:
        dev, src, clamps = cf.expand(g); used = {k for s in src for st in s["stops"] for q in st.values() for k in q} | {s["machine"] for s in src} | {c for v in clamps.values() for c in v} | {"BA", "BB"}
        assert used == set(dev), g
        assert {f[0] for f in cf.singles(g)} == set(dev)
        assert len(cf.singles(g)) == sum(len(cf.KINDS[d["kind"]]) for d in dev.values())
        assert {(s["half"], "truck" in s["machine"]) for s in src} == {("A", False), ("B", False), ("A", True)}


def test_pairs_are_complete():
    for g in cf.D["designs"]:
        hid, one = set(cf.hidden(g)), cf.singles(g)
        want = {frozenset((a, b)) for a in hid for b in one if a[0] != b[0]}
        got = [frozenset(q) for q in cf.pairs(g)]
        assert set(got) == want and len(got) == len(want), g


def test_without_a_fault_nothing_charges_below_3():
    for g in cf.D["designs"]: assert low(g) == 3


def test_known_single_faults_of_todays_design():
    for g in ("S1", "S2"):
        assert low(g, ("T1A", "contact bridged")) == -5 and low(g, ("R1B", "contacts welded")) == -5
        assert low(g, ("T1A", "probe in the wrong place or fallen off")) == -2
        assert low(g, ("T1A", "contact bridged"), ("BA", "charge cut-off does not act")) == cf.COLDEST
        assert low(g, ("T1A", "contact stuck open")) == 3 and low(g, ("BA", "charge cut-off does not act")) == 3
    assert low("S1", ("roofA", "stop wire cut")) == -5          # a Victron controller without its wire is ON
    assert low("S2", ("solarA", "stop wire cut")) == 3 and low("S2", ("K1A", "welded")) == 3
    assert low("S2", ("K1A", "welded"), ("solarA", "machine ignores its stop input")) == -5


def test_proposal_passes_every_single_fault_and_needs_every_part():
    assert all(cf.all_good("P", (f,)) for f in cf.singles("P"))
    assert not any(cf.all_good(g, (f,)) for g in ("S1", "S2") for f in cf.singles(g))
    assert min(cf.needed().values()) > 0
    assert not any(r["by"] == "NOTHING" for q in cf.pairs("P") for r in cf.frost("P", q))
    assert cf.verdict(cf.frost("P", (), probe_warmer=5)) == "FAIL"      # the common cause stays open, and the report must say so


def test_tie():
    for g in ("S1", "S2"): assert cf.verdict(cf.frost(g, (), "B")) == "FAIL"
    assert cf.verdict(cf.frost("P", (), "B")) == "PASS"
    assert cf.verdict(cf.frost("P", (("Y1B", "stuck closed"), ("Y2B", "stuck closed")), "B")) == "FAIL"


def test_voltage():
    assert cf.lowest_rating() == 66 and cf.V["full"]["v"] < cf.V["relay_v"]["v"] < cf.V["packs_off"]["v"] < cf.V["clamp_v"]["v"] < cf.lowest_rating()
    solar = lambda g, *f: max((r for r in cf.overvolt(g, f) if "solar" in r["source"]), key=lambda r: r["rank"])
    assert solar("S1")["r"] == "FAIL" and "183" in solar("S1", ("roofB", "machine ignores its stop input"))["text"]
    assert "lasting" not in solar("S2", ("solarA", "machine ignores its stop input"))["text"]
    assert "lasting" in solar("S2", ("solarA", "machine ignores its stop input"), ("V1A", "contact stuck closed"))["text"]
    assert solar("P", ("C1A", "does not act"))["r"] == "PASS" and solar("P", ("C1A", "does not act"), ("C2A", "does not act"))["r"] == "FAIL"


def test_warmers_by_hand():
    b = cf.W["boxes"]["battery box"]; end, tau = cf.box(b, 20, 90)
    ua = (1.680 * 0.547 + 2 * (1.680 + 0.547) * 0.392) / (0.17 + 0.020 / 0.034); top = 1.680 * 0.547 * 0.29
    assert abs(end - (ua * 20 + top * 21 + 120) / (ua + top)) < 1e-9 and abs(tau - 3e5 / (ua + top) / 3600) < 1e-9
    assert cf.hours_to(45, 50, 60, 5) == 0 and cf.hours_to(45, 20, 45, 5) == math.inf and abs(cf.hours_to(45, 20, 70, 10) - 10 * math.log(2)) < 1e-9
    c = {(r["design"], r["stuck"]): r["ok"] for r in cf.cutout_table()}
    assert all(v for (d, _), v in c.items() if d == "proposed") and not c["today", "thermostat"] and not c["rule", "thermostat"]


def test_text_and_report_are_up_to_date():
    assert (HERE / "charge_faults.txt").read_text(encoding="utf-8") == cf.report()
    rows = {m[0]: m[1:] for m in re.findall(r"^\| (S1|S2|P) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", REPORT, re.M)}
    assert set(rows) == {"S1", "S2", "P"}
    for g, (n, bad, pairs, bad2) in rows.items():
        q = [cf.verdict(cf.frost(g, x)) for x in cf.pairs(g)]
        assert (int(n), int(bad), int(pairs), int(bad2)) == (len(cf.singles(g)), sum(cf.verdict(cf.frost(g, (f,))) != "PASS" for f in cf.singles(g)), len(q), sum(x != "PASS" for x in q)), g
    assert len(REPORT.splitlines()) <= 120
