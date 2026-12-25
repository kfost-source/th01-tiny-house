# SPDX-License-Identifier: GPL-3.0-or-later
"""Pads under the front legs: hand sums against simple checks, and both reports quote the script."""
import csv, importlib.util, math
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("hold", ROOT / "sim/front-hold/hold.py"); H = importlib.util.module_from_spec(spec); spec.loader.exec_module(H)
TEXT = (ROOT / "reports/gate-4/front-hold.md").read_text(encoding="utf-8"); RULE = (ROOT / "reports/gate-4/anchors-or-not.md").read_text(encoding="utf-8"); n = lambda v: f"{v:.1f}"
STEPS = {"ribs, wet lawn, sand": 9, "ribs, wet lawn, firm clay": 9, "rubber, dry asphalt": 9, "rubber, wet asphalt": 5}


def test_weights_add_up():
    (_, wheels), (_, front) = H.loads(0.0); assert wheels + front == pytest.approx(H.KG * H.G); assert H.loads(18, 1.0)[1][0] < H.loads(18)[1][0]


def test_limit_by_hand():
    g = H.cases()["rubber, dry asphalt"][1]; push, left = H.loads(g)[1]; assert push / left == pytest.approx(0.5, abs=0.01)


def test_steps_keep_margin_and_reserve():
    for k, step in STEPS.items(): assert min(H.cases()[k][1], H.N.worst(H.KG)) >= step + H.N.margin(), k
    assert H.forecast(H.cases()["flat pad, wet lawn"][1]) == 3 and H.forecast(99) < 15


def test_reports_quote_the_script():
    c, p = H.cases(), H.pad(); small, whole = H.trial(); f = [push / left for push, left in (H.loads(18)[1], H.loads(18)[0], H.loads(22)[1], H.loads(22)[0])]
    for s in ("**{} / {}**".format(c["ribs, wet lawn, sand"][1], c["ribs, wet lawn, firm clay"][1]), f"soft clay | {c['ribs, wet lawn, soft clay'][1]} |", f"**{c['rubber, dry asphalt'][1]}** (usual {c['rubber, dry asphalt'][0]})", f"{c['rubber, wet asphalt'][1]} (usual {c['rubber, wet asphalt'][0]})", f"about {p['kg']:.0f} kg", f"presses with {p['standing_kpa']} kPa when standing,** and with {p['one_leg_kpa']}", f"bends with {p['plate_mpa']} N/mm2", f"about {n(p['leg_nm'] / 1000)} kN m", "friction of {:.2f} and the wheels for {:.2f}. At 22 it is {:.2f} and {:.2f}".format(*f), f"holds {H.pin_sand() / 1000:.1f} kN in sand", f"**{sum(H.MIN.values()):.0f}** |", "**${} to {}**".format(*small), "**${:,} to {:,}**".format(*whole)): assert s in TEXT, s
    assert "**{} / {}**".format(c["rubber, dry asphalt"][1], c["ribs, wet lawn, firm clay"][1]) in RULE and "{} / {} |".format(c["rubber, wet asphalt"][1], c["flat pad, wet lawn"][1]) in RULE


def test_results_are_fresh():
    with open(ROOT / "sim/front-hold/results.csv", encoding="utf-8") as f: assert [tuple(r) for r in list(csv.reader(f))[1:]] == [tuple(map(str, r)) for r in H.rows()]
