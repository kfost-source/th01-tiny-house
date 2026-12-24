# SPDX-License-Identifier: GPL-3.0-or-later
"""Rules of the CAD route that need no CAD program. Planted faults in real files are in cad/route/prove.py."""
import copy, math, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cad/route"))
import check, onshape, spec  # noqa: E402
from models.test_rig import model  # noqa: E402
P = spec.load()


def change(**k):
    m = model(P); q = m.parts[3]
    for a, v in k.items(): setattr(q, a, v)
    return spec.problems(m, P)


def test_rig_is_accepted_and_mass_agrees_with_a_hand_sum():
    m = model(P); assert spec.problems(m, P) == []
    area = .9 * .7 - .4 * .3 - 4 * math.pi / 4 * .013 ** 2; s = P["shell"]; d = P["materials"]
    for q, t, k in zip(m.parts, ("wall_skin_outside", "wall_core", "wall_skin_inside"), ("skin", "core", "skin")): assert q.shape.volume * 1e-9 * d[k]["density"]["value"] == pytest.approx(area * s[t]["value"] / 1000 * d[k]["density"]["value"], rel=1e-6)


@pytest.mark.parametrize("k, word", [
    (dict(number="TH01-CHA-XXX-0001-A"), "unknown system"), (dict(number="bracket"), "is not TH01"), (dict(number="TH01-CHA-FRM-9002-B"), "used twice"), (dict(material="unobtainium"), "not in params"),
    (dict(mass=2.0), "either a material or a mass"), (dict(material="", mass=2.0), "evidence label"), (dict(finish="FIN-CORE-RAW"), "belongs to core"), (dict(points={}), "no interface point"), (dict(at=[]), "nowhere"), (dict(states={"flying": [None, None]}), "unknown"), (dict(cg=(1, 1, 1)), "only be typed"), (dict(material="", mass=2.0, mass_label="ASSUMED", cg=(0, 0, 900)), "outside the part"), (dict(moves={"x": ("sky", [[None, None]])}), "unknown start state")])
def test_bad_parts_are_refused(k, word): assert any(word in x for x in change(**k))


def test_house_refuses_test_parts_and_private_materials():
    m = model(P); m.whole_house = True; t = " ".join(spec.problems(m, P)); assert "test parts" in t and "only use materials" in t


def test_every_assembly_has_a_budget_line():
    assert {a["line"] for s in spec.STRUCTURE.values() for a in s["assemblies"].values()} == set(P["mass_budget"])


# a made-up pair of 100 mm cubes, one part number, two copies
def box(n, x): c = [[x + i, j, k] for i in (0, 100) for j in (0, 100) for k in (0, 100)]; return dict(name=n, volume=1e6, cg=[x + 50, 50, 50], box=[x, 0, 0, x + 100, 100, 100], solids=1, closed=True, corners=c, centers=[], seam=[], props={"PartNumber": "N"}, mass_property=2.7)


I = lambda x: [[1, 0, 0, x], [0, 1, 0, 0], [0, 0, 1, 0]]
N = "TH01-CHA-FRM-0001-A"
JOB = dict(id="j", states=["travel"], whole_house=True, allow=[], parts=[dict(number=N, mass=None, density=2700, source_volume=1e6, at=[I(0), I(500)], source=[dict(cg=[x + 50, 50, 50], box=[x, 0, 0, x + 100, 100, 100]) for x in (0, 500)], system="CHA", assembly="FRM", cg_offset=[[0, 0, 0]] * 2, points={"corner": [0, 0, 0]}, props={"PartNumber": "N"}, line="chassis")])
JOB["parts"][0]["props"]["MassLabel"] = "ASSUMED"
FC = dict(tool="FreeCAD", job="j", pairs=0, clashes=[], boxes={"travel": [0, -1200, 300, 8000, 1200, 3900]}, points={f"{N}|corner": [0, 0, 0], f"{N}#2|corner": [500, 0, 0]}, parts=[box(N, 0), box(N + "#2", 500)])
for r in FC["parts"]: r["props"] = JOB["parts"][0]["props"]


def leg(**k): return dict(tool="Onshape", job="j", parts=[{a: v for a, v in box(N, x).items() if a not in ("props", "mass_property", "seam")} for x in (500, 0)]) | k
def fails(x): return {r[0] for r in check.compare(JOB, FC, x, "cad") if not r[4]}


def test_wrong_place_in_the_master_is_caught():
    f = copy.deepcopy(FC); x = leg()
    for q in (f["parts"][0], x["parts"][1]): q["cg"] = [100, 100, 100]; q["box"] = [50, 50, 50, 150, 150, 150]          # both models agree with each other, not with the script
    assert "source to FreeCAD center, mm" in {r[0] for r in check.compare(JOB, f, x, "cad") if not r[4]}


def test_plain_and_offset_boxes_keep_their_place_in_the_job(tmp_path):
    from build123d import Box, Location, Pos
    m = model(P); q = m.parts[-1]; q.shape = Pos(0, 0, 500) * Box(100, 100, 100); q.cg = (0, 0, 480); q.at = [Location((1000, 0, 0))]
    s = spec.write_job(m, P, tmp_path)["parts"][-1]; assert s["source"][0]["cg"] == pytest.approx([1000, 0, 500]) and s["source"][0]["box"][2] == pytest.approx(450) and s["cg_offset"][0] == pytest.approx([0, 0, -20])


@pytest.mark.parametrize("mm3, copies, ok", [(100, 2, True), (100, 1, False), (50, 2, False), (150, 2, False)])
def test_planned_overlap_needs_the_right_size_and_number(mm3, copies, ok):
    j = {**JOB, "allow": [["A", "B", 2, 90, 110, "why"]]}; f = {**FC, "clashes": [dict(a="A", b=f"B#{k + 1}", state="travel", mm3=mm3) for k in range(copies)]}; assert all(r[4] for r in check.clash_rows(j, f)) == ok


def test_part_absent_on_the_road_is_not_expected_there():
    j = copy.deepcopy(JOB); j["parts"][0]["at"][1] = None; assert [n for n, *_ in spec.names(j)] == [N]


def test_lost_part_and_changed_mass_show_in_the_parts_list(tmp_path):
    j = spec.write_job(model(P), P, tmp_path); f = tmp_path / "l.csv"; assert "no released parts list" in spec.list_differences(j, f)[0]; spec.save_list(j, f); assert spec.list_differences(j, f) == []
    j["parts"][-1]["mass"] = 6.0; gone = j["parts"].pop(0)["number"]; d = spec.list_differences(j, f); assert len(d) == 2 and any(gone in x and "not in the model" in x for x in d) and any("kg each" in x for x in d)


def test_copies_without_own_names_are_paired_by_place(): assert fails(leg()) == set()


@pytest.mark.parametrize("edit, word", [
    (lambda q: q.pop(), "missing"), (lambda q: q.append(copy.deepcopy(q[0])), "extra"), (lambda q: q[0].update(volume=1.002e6), "volume"), (lambda q: q[0].update(volume=math.nan), "volume"), (lambda q: q[0].update(closed=False), "closed"),
    (lambda q: q[0]["box"].__setitem__(0, 500.2), "box"), (lambda q: q[0]["corners"].__setitem__(0, [500.1, 0, 0]), "interface point"), (lambda q: q[0].update(name="Part 1"), "missing"), (lambda q: q.clear(), "missing")])
def test_faults_are_caught(edit, word): x = leg(); edit(x["parts"]); assert any(word in f for f in fails(x))


def test_old_file_is_caught(): assert "made from the same parameters" in fails(leg(job="older"))


def test_road_limits():
    assert all(r[4] for r in check.road_rows(JOB, FC, P)); wide = copy.deepcopy(FC); wide["boxes"]["travel"][4] = 1300; assert [r[0] for r in check.road_rows(JOB, wide, P) if not r[4]] == ["travel width, mm"]


def test_house_over_the_cap_fails():
    assert check.rollup(JOB, FC, P)["ok"]; j = copy.deepcopy(JOB); j["parts"][0].update(density=None, mass=4000.0); assert not check.rollup(j, FC, P)["ok"]


def test_onshape_answer_is_read():
    s = lambda c: ",".join(f"{math.floor(v)}+{round((v - math.floor(v)) * 1e6)}" for v in c); t = "TH01BODY|" + s([50, 50, 50]) + "|1000000|" + s([-.25, 0, 0]) + "|" + s([100, 100, 100]) + "|" + s([0, 0, 0]) + ";|" + s([5.5, 1, 2]) + ";|END"
    x = onshape.join("j", [dict(name=N, partId="JHD")], {"bodies": {"JHD": dict(volume=[1e-3] * 3, centroid=[.05] * 9)}}, {"result": {"value": [{"message": {"value": t}}]}})["parts"][0]
    assert x["name"] == N and x["volume"] == pytest.approx(1e6) and x["box"][0] == -.25 and x["centers"] == [[5.5, 1, 2]]


def test_onshape_without_keys_says_what_is_missing(monkeypatch, tmp_path):
    monkeypatch.delenv("ONSHAPE_ACCESS_KEY", raising=False)
    with pytest.raises(SystemExit, match="ONSHAPE_ACCESS_KEY"): onshape.Client(tmp_path / "calls.json")


# releasing: cad/ holds read-only FreeCAD and Blender files, as Git LFS leaves them in a fresh checkout
@pytest.fixture
def release(tmp_path):
    import json, os, stat
    import build
    src, dst = tmp_path / "out", tmp_path / "cad"; log = []; held = dict(ours=[], theirs=[])
    for base, text in ((src, "new"), (dst, "old")):
        for f in build.paths("m", base).values(): f.parent.mkdir(parents=True); f.write_text(text)
        (base / "parity/m").mkdir(parents=True); (base / "parity/m/summary.txt").write_text(text)
    P2 = build.paths("m", dst); [os.chmod(P2[k], stat.S_IREAD) for k in ("FC", "BL")]
    def lfs(*a):
        log.append(a)
        if a[0] == "locks": return json.dumps({k: [dict(path=x) for x in v] for k, v in held.items()})
        os.chmod(tmp_path / a[1], stat.S_IWRITE | stat.S_IREAD); return ""       # git lfs lock makes the file writable
    return lambda call=lfs: build.release("m", src, call, dst), P2, held, log, lfs


def test_release_locks_then_replaces(release):
    run, files, _, log, _ = release; run(); assert [f.read_text() for f in files.values()] == ["new"] * 3 and log[1:] == [("lock", "cad/freecad/m.FCStd"), ("lock", "cad/blender/m.blend")]


def test_release_stops_when_someone_else_holds_the_lock(release):
    run, files, held, log, _ = release; held["theirs"].append("cad/blender/m.blend")
    with pytest.raises(SystemExit, match="someone else"): run()
    assert [f.read_text() for f in files.values()] == ["old"] * 3 and len(log) == 1


def test_release_never_clears_the_read_only_mark_itself(release):
    run, files, _, _, lfs = release
    with pytest.raises(SystemExit, match="still read-only"): run(lambda *a: lfs(*a) if a[0] == "locks" else "")      # a lock that did not take
    assert [f.read_text() for f in files.values()] == ["old"] * 3


def test_release_locks_a_new_file_after_writing_it(release):
    import os, stat
    run, files, _, log, _ = release; os.chmod(files["FC"], stat.S_IWRITE); files["FC"].unlink(); run(); assert files["FC"].read_text() == "new" and ("lock", "cad/freecad/m.FCStd") == log[-1]
