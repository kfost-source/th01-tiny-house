# SPDX-License-Identifier: GPL-3.0-or-later
"""Camera places for the version 4 pictures: every light is defined, and the check finds a camera that stands in a box or behind one."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "interior" / "scheme" / "version-4"))
import shots as V  # noqa: E402


def test_every_picture_is_complete():
    assert len(V.S["shots"]) == 13 and sum(s["first"] for s in V.S["shots"].values()) == 6
    for s in V.S["shots"].values():
        assert set(s["light"]) <= set(V.S["light"]) and s["shows"] and s["waits"] and 14 <= s["lens"] <= 50


def test_check_finds_a_box_around_and_before_the_camera():
    shot = V.S["shots"]["2 the long view to the front"]; x, y, z = shot["eye"]
    around = dict(name="around", boxes=[[x - 10, x + 10, y - 10, y + 10, z - 10, z + 10]])
    before = dict(name="before", boxes=[[x - 1100, x - 1000, 0, 2146, 0, 2440]])
    moved = dict(name="moved", boxes=[[0, 10, 0, 10, 0, 10]], home=[x - 5, y - 5, z - 5])
    r = V.check(dict(blocks=[around, before, moved]))["2 the long view to the front"]
    assert r["stands_in"] == ["around", "moved"] and r["meets"][1] == 0
    assert V.check(dict(blocks=[before]))["2 the long view to the front"]["meets"][0] == "before"
    assert V.check(dict(blocks=[]))["2 the long view to the front"] == dict(stands_in=[], meets=None, sees_deg=90)


def test_draft_cameras_see_what_the_page_promises():
    import views, yaml
    D = views.V; q = lambda b: dict(name=b[0], boxes=[b[1]]); shot = D["shots"]["B kitchen with garden"]
    wall = q(("wall", [2000, 2100, 0, 2146, 0, 2440])); r = views.view(dict(blocks=[wall]), shot, across=60)
    assert r["share"]["wall"] > 30 and all(len(s["eye"]) == len(s["target"]) == 3 for s in D["shots"].values())
    page = (ROOT / "reports/gate-2/first-pictures.md").read_text(encoding="utf-8")
    for s in D["shots"].values(): assert ", ".join(f"{v:,}" for v in s["eye"]) in page
    f = yaml.safe_load((ROOT / "interior/scheme/surfaces.yaml").read_text(encoding="utf-8"))["finishes"]
    for n in ("PALE", "ENAMEL", "WALL", "FLOOR", "OAK", "DARK", "MOSS", "STEEL"): assert f["FIN-QO-" + n]["hex"] in page
