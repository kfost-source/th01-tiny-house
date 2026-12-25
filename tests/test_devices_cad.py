# SPDX-License-Identifier: GPL-3.0-or-later
"""The later loose parts say what cad/route/devices.yaml says, and every guess is named."""
import sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "cad/route")]
import spec  # noqa: E402
from models import devices, equipment  # noqa: E402
P = spec.load(); D = devices.D; M = devices.model(P); Q = {q.number: q for q in M.parts}


def test_accepted_and_no_number_used_in_the_other_model():
    assert spec.problems(M, P) == [] and not set(Q) & {q.number for q in equipment.model(P).parts}


def test_every_part_has_source_labels_and_its_guesses():
    for q in [*D["parts"], *D["built"].values()]:
        assert q["from"] and isinstance(q["assumed"], list) and q["rides"] in ("house", "truck")
        if "size_label" in q: assert q["size_label"] in spec.LABELS and q["label"] in spec.LABELS
        if q.get("label") == "ASSUMED": assert any("weight" in a or "width" in a for a in q["assumed"])
    assert all(len(x) == 2 and all(x) for x in D["not_drawn"])


def test_sizes():
    for q in D["parts"]: s = Q[q["n"]].shape.bounding_box().size; assert (s.X, s.Y, s.Z) == pytest.approx(q["size"], abs=.01) and len(Q[q["n"]].at) == q.get("copies", 1)
    a = D["built"]["anchor"]; s = Q[a["n"]].shape.bounding_box().size; assert (s.X, s.Z) == pytest.approx((101.6, 762), abs=.01) and len(Q[a["n"]].at) == 6
    t = D["built"]["trough"]; s = Q[t["n"]].shape.bounding_box().size; assert (s.X, s.Z) == pytest.approx((3000, 150)) and len(Q[t["n"]].at) == 2


def test_battery_layers_fill_the_wall_and_the_wide_packs_fit():
    """38 mm of wall as in the plan; hand sum of the layers' volume."""
    n = [Q[f"TH01-PWR-BAT-010{i}-A"] for i in (1, 2, 3)]; l, w, h = equipment.blocks()["battery box"]["size"]
    assert sum(q.shape.volume for q in n) == pytest.approx(l * w * h - (l - 76) * (w - 76) * (h - 76)) and sum(D["built"]["battery"][k] for k in ("tray", "foam", "barrier")) == 38
    foam = n[1].shape.volume * 1e-9 * P["materials"]["core"]["density"]["value"]; assert 24 + 6 + foam < 45      # the 45 kg that the mass list has for the box
