# SPDX-License-Identifier: GPL-3.0-or-later
"""Concept truck and its gooseneck mount: published sizes, ball place, honest label, no maker's name. No CAD program is started."""
import csv, json, struct, sys
from pathlib import Path
import pytest, yaml
ROOT = Path(__file__).resolve().parent.parent; T = ROOT / "cad/truck"; sys.path[:0] = [str(T), str(ROOT / "cad/route")]
Y = yaml.safe_load((T / "r1t.yaml").read_text(encoding="utf-8")); PAR = ROOT / "cad/parity/th01-truck-concept"
real = lambda f: f.exists() and not f.read_bytes()[:20].startswith(b"version https://git")      # not only the Git LFS note


def test_inches_and_millimeters_agree():
    for k, q in Y["published"].items():
        if isinstance(q.get("mm"), int): assert q["mm"] == pytest.approx(q["in"] * 25.4, abs=1.5), k
    for k, q in Y["ratings"].items():
        if isinstance(q, dict): assert q["kg"] == pytest.approx(q["lb"] * .45359, abs=1), k


def test_todays_truck_falls_short():
    """The label is true: hitch, tow and carrying ratings are all under what the house asks."""
    r = Y["ratings"]; assert r["tow_kg"]["kg"] < 5670 and r["tongue_kg"]["kg"] < 1070 and r["gross_kg"]["kg"] - r["empty_kg"]["kg"] < 1070


def test_ball_and_mount():
    pytest.importorskip("build123d"); import hitch, hitch_sums
    P = hitch.parts(); b = next(v[0] for k, v in P.items() if k.startswith("Ball")).bounding_box(); assert (b.min.X + b.max.X) / 2 == pytest.approx(0, abs=.01) and b.max.Z == pytest.approx(1085 + 28, abs=.1)
    assert (hitch.ROAD, hitch.YARD) == (Y["ball"]["road"], Y["ball"]["yard"]) and hitch.BALL_D == Y["ball"]["d"]; assert all(v[0].is_valid and len(v[0].solids()) == 1 for v in P.values())
    assert all(s < lim for f in (hitch.ROAD, hitch.YARD) for s, lim in hitch_sums.sums(f).values())
    assert max(s / lim for f in (hitch.ROAD, hitch.YARD) for s, lim in hitch_sums.sums(f).values()) < .75          # the page says 69%
    nut = next(v[0] for k, v in P.items() if k.startswith("Nut under the ball")).bounding_box(); trolley = P["Trolley"][0].bounding_box(); assert b.min.Z < nut.min.Z and nut.max.Z < trolley.max.Z          # the ball is held, not only set in


def test_released_files():
    s = (PAR / "summary.txt").read_text(encoding="utf-8"); assert "RESULT: PASS" in s and "MAY NOT TOW THIS HOUSE" in s
    assert all(r[-1] == "PASS" for r in list(csv.reader(open(PAR / "parity.csv", encoding="utf-8")))[1:])
    step = ROOT / "cad/step/th01-truck-concept.step"
    if not real(step): pytest.skip("Git LFS files not here")
    assert b"RIVIAN" not in step.read_bytes().replace(b"TODAY'S RIVIAN", b"").replace(b"TODAY''S RIVIAN", b"")


def test_light_file():
    f = T / "web/th01-truck-concept.glb"
    if not real(f): pytest.skip("Git LFS files not here")
    b = f.read_bytes(); n = struct.unpack("<I", b[12:16])[0]; d = json.loads(b[20:20 + n]); assert b[:4] == b"glTF" and len(b) < 2.5e6; root = d["nodes"][0]; assert root["name"] == "TH01 concept truck" and "MAY NOT TOW" in root["extras"]["notice"]
    assert [d["nodes"][i]["name"] for i in root["children"]] == ["truck", "mount, fixed", "mount, moves"]


def test_page_says_it():
    t = (ROOT / "reports/gate-2/concept-truck.md").read_text(encoding="utf-8"); assert "Today's R1T may not tow this house" in t and "Ford F-350" in t
