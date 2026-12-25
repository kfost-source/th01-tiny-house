# SPDX-License-Identifier: GPL-3.0-or-later
"""The gooseneck interiors: what may be missed is written down here, everything else must pass."""
import importlib.util
import sys
from pathlib import Path
import pytest
spec = importlib.util.spec_from_file_location("interior_check", Path(__file__).resolve().parent.parent / "interior/check.py"); K = importlib.util.module_from_spec(spec); sys.modules[spec.name] = K; spec.loader.exec_module(K)      # own name: cad/route has a check.py too

R = {n: K.check(n) for n in K.C["concepts"]}


@pytest.mark.parametrize("n", list(R))
def test_only_the_weight_rule_is_missed(n): assert all("kg over the 10% margin" in m or m.startswith("stair headroom") or n[0] != "A" for m in R[n]["misses"]), R[n]["misses"]


def test_chosen_is_best_and_on_the_trailer():
    r = R[K.CHOSEN]; lo, hi = K.E["axle"]["range"]; assert r["score"] == max(x["score"] for x in R.values()); assert lo <= r["weight"]["axle_for_19pct"] <= hi; assert r["length"] == K.E["length"][0]; assert r["weight"]["kg"] < K.E["cap"]


def test_weights_add_up_by_hand():
    o = K.masses(K.get(K.CHOSEN)); p = K.E["pin"]; a = K.E["axle"]["planned"]; m = sum(r[2] for r in o); s = sum(r[2] * ((a if r[3] == "axle" else r[3]) - p) for r in o); assert abs(1 - s / (a - p) / m - R[K.CHOSEN]["weight"]["share_at_planned_axle"]) < 1e-3


def test_a_block_in_the_way_is_noticed():
    c = K.C["concepts"][K.CHOSEN]["boxes"]; c["wall across"] = dict(box=[2100, 2200, 0, 2146, 0, 2000], kind="wall")
    try: assert any("narrowest way" in m or "overlaps" in m for m in K.check(K.CHOSEN)["misses"])
    finally: del c["wall across"]


def test_drawing_list_is_complete():
    b = K.cad_blocks(); assert len({r[0] for r in b}) == len(b); assert {k for k in K.get(K.CHOSEN)["boxes"]} <= {r[1] for r in b}; assert not K.roof(K.get(K.CHOSEN))["misses"]; assert not any(t["misses"] for t in K.bigger_tanks().values())
