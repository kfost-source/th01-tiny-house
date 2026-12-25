# SPDX-License-Identifier: GPL-3.0-or-later
"""ICD-08 to ICD-11 and the climate sequences: the sums hold by hand, the sheets quote them, and every N-mark is in the list once and has an owner."""
import importlib.util, re, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; I = ROOT / "interfaces"
spec = importlib.util.spec_from_file_location("more_sheets", ROOT / "sim/interfaces/more_sheets.py"); M = importlib.util.module_from_spec(spec); sys.modules["more_sheets"] = M; spec.loader.exec_module(M)
TEXT = {p.name: p.read_text(encoding="utf-8") for p in [*I.glob("ICD-0[89]*.md"), *I.glob("ICD-1*.md"), I / "climate-sequences.md"]}
LIST = (I / "disagreements-2.md").read_text(encoding="utf-8")


def test_hitch_lever_by_hand():
    """A litre at the pin lands on the hitch, one over the axles changes nothing."""
    assert M.hitch_change(100, -1000 * M.IN["room0_m"]) == pytest.approx(100)
    assert M.hitch_change(100, 1000 * (M.IN["axle_m"] - M.IN["room0_m"])) == pytest.approx(0)
    assert M.hitch_change(120, 430) == pytest.approx(120 * (5.67 - 2.867) / 5.67)


def test_wave_limits():
    """Deep water: g pi / width. Shallow water: a wave of speed sqrt(g h) crosses twice."""
    assert M.slosh_hz(1.0, 10) == pytest.approx((9.81 / 3.14159 / 4) ** .5, rel=1e-3)
    assert M.slosh_hz(1.0, .01) == pytest.approx((9.81 * .01) ** .5 / 2, rel=1e-2)
    assert M.slosh_share(1.0, .001) == pytest.approx(8 / 3.14159 ** 2, rel=1e-2)


def test_vapour_and_sound_by_hand():
    assert M.vapour(20, 1.0) == pytest.approx(17.3, abs=.1)       # g/m3, air at 20 C full of water
    assert M.left_over_db(30, 27) == pytest.approx(27, abs=.05)   # 27 and 27 make 30


def test_sheets_quote_the_sums():
    s = M.sums(); t = TEXT["ICD-11-towing-tanks.md"]; roof = TEXT["ICD-10-solar-roof.md"]
    assert f"{s['weight added with every tank full, kg']:.0f} kg heavier" in t and f"{s['hitch share with the waste tank full, %']:.1f}% on the hitch" in t
    assert f"{s['lift on a roof panel, 105 km/h + 20 m/s head wind, kN']:.1f} kN" in roof and f"{s['panel' + chr(39) + 's rated load over that lift, 105 km/h + 20 m/s head wind']:.2f}" in roof
    assert f"safety {s['safety of that bolt on its allowed load']:.2f}" in TEXT["ICD-09-shell-chassis.md"]
    assert f"{s['noise left for all others beside a 25 dBA garden, dBA']:.1f} dBA" in TEXT["ICD-08-garden-sleeping.md"]
    for r in M.tank_rows():
        if r["fill"] == "on the road" and r["tank"] in ("drinking water", "garden"): assert f"{r['wave_hz']:.2f} a second" in t


def test_marks():
    rows = re.findall(r"^\| \*\*(N-\d\d)\*\* \|(.*)\|$", LIST, re.M); names = [n for n, _ in rows]
    assert len(names) == len(set(names)) and all(len(r.split(" | ")) == 4 and r.split(" | ")[-1].strip() for _, r in rows)
    known = set(re.findall(r"^\| \*\*(M-\d\d)\*\*", (I / "mismatches.md").read_text(encoding="utf-8"), re.M))
    for name, t in {**TEXT, "list": LIST}.items(): assert set(re.findall(r"N-\d\d", t)) <= set(names) and set(re.findall(r"M-\d\d", t)) <= known, name


def test_links_exist():
    for name, t in {**TEXT, "list": LIST}.items():
        for link in re.findall(r"\]\((?!https?:)([^)#]+)\)", t): assert (I / link).exists(), (name, link)


def test_every_situation_has_what_if_it_fails():
    parts = re.split(r"^## (?=\d)", TEXT["climate-sequences.md"], flags=re.M)[1:]
    assert len(parts) == 7 and all("If it fails" in p for p in parts)
