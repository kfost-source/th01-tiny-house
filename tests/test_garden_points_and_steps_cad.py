# SPDX-License-Identifier: GPL-3.0-or-later
"""The house drawing keeps to the numbers of garden/open_points.py and sim/door-steps: same places, same folded packet. No CAD program needed."""
import importlib.util, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "cad/route"), str(ROOT / "garden")]
pytest.importorskip("build123d")
import open_points as O  # noqa: E402
import spec  # noqa: E402
from models import door_steps, garden_fittings as F, garden_pipes as G, garden_rack as R  # noqa: E402
P = spec.load()


def test_lines_run_where_the_garden_page_puts_them():
    for n in O.Z:
        for x in (1950, 2150, 3000, 3161, *(() if n.startswith("feed") else (3200, 3250, 4132))): assert G.at(n, x) == pytest.approx(O.z(n, x), abs=.01), (n, x)


def test_root_tray_box_and_lamps_are_the_pages_own():
    for D in (G.D["root_tray"], R.D["root_tray"], F.D["rack"]["root_tray"]): assert (tuple(D["x"]), tuple(D["y"]), D["low"], D["rim"], D["tilt"]) == (O.PAN["x"], O.PAN["y"], O.PAN["low"], O.PAN["rim"], O.PAN["tilt"])
    assert [tuple(q) for q in G.D["root_tray"]["outlets"]] == list(O.OUTLETS) and [tuple(q) for q in R.D["root_tray"]["outlets"]] == [q[:2] for q in O.OUTLETS]
    assert {k: tuple(v) if isinstance(v, list) else v for k, v in G.D["well"].items()} == O.WELL and tuple(G.D["catch"]["box"]) == O.CATCH
    q = F.D["lamps"]; assert tuple(q["y"]) == O.UPPER["y"] and q["z"] == {"upper": O.UPPER["z"], "lower": O.LOWER["z"]} and q["x"] == {"upper": O.UPPER["x"][0], "lower": O.LOWER["x"][0]} and {k: tuple(v) for k, v in q["arms"].items()} == {k: O.ARMS[k] for k in q["arms"]}
    for x, y in ((2123, 780), (3098, 0)): assert G.under(x, y) == pytest.approx(O.under(x, y))


def test_steps_fold_into_the_packet_of_their_study():
    s = importlib.util.spec_from_file_location("door_steps_study", ROOT / "sim/door-steps/steps.py"); S = importlib.util.module_from_spec(s); s.loader.exec_module(S); want = S.packet(); m = door_steps.model(P); B = []
    for q in m.parts:
        if q.number[13:17] in ("4301", "4302", "4303"): continue      # holders, pins and latches ride on the folded table
        for a in q.at:
            if a: b = q.shape.moved(a).bounding_box(); B.append((b.min.X, b.min.Y, b.min.Z, b.max.X, b.max.Y, b.max.Z))
    size = [max(b[i + 3] for b in B) - min(b[i] for b in B) for i in range(3)]; assert size == pytest.approx([want["length"], want["width"], want["height"]], abs=.5) and size[2] <= 200


def test_one_flight_is_the_others_mirror_picture():
    m = door_steps.model(P); by = {q.description: q for q in m.parts}; a, b = (by[f"First tread of the steps, {d} door's hand"].shape for d in ("rear", "front"))
    assert door_steps.D["hands"] == {"rear": 1, "front": -1} and a.volume == pytest.approx(b.volume) and a.center().Y == pytest.approx(-b.center().Y, abs=.01) and abs(a.center().Y) > .1
