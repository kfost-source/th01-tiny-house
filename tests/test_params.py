# SPDX-License-Identifier: GPL-3.0-or-later
import copy, sys
from pathlib import Path
import pytest, yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "params"))
from check_params import Strict, check, load  # noqa: E402


def test_released_file_passes():
    errors, n = check(load())
    assert not errors and n > 100


@pytest.mark.parametrize("change", [
    lambda p: p["limits"]["loaded_mass"].update(value=4600),
    lambda p: p["power"]["battery_nominal"].update(value=20),
    lambda p: p["shell"]["wall_core"].pop("owner"),
    lambda p: p["shell"]["wall_core"].pop("label"),
    lambda p: p["shell"]["wall_core"].update(label="GUESS"),
    lambda p: p["shell"].update(extra=5),
])
def test_bad_values_are_rejected(change):
    p = copy.deepcopy(load()); change(p)
    assert check(p)[0]


def test_name_typed_twice_is_rejected():
    with pytest.raises(yaml.YAMLError):
        yaml.load("a: {b: 1, b: 2}", Loader=Strict)


def test_budget_totals_match_the_brief():
    # 58 kg more than the brief: the owner chose the current dosing machine (DEC-002)
    p = load(); s = lambda k: sum(v["value"] for v in p[k].values())
    assert s("mass_budget") == 3660 + 58 and s("load_budget") == 370
    assert round(s("energy_full") * 1.09, 1) == 23.1 and round(s("energy_winter") * 1.09, 1) in (10.3, 10.4)
    assert sum(p["water"][k]["value"] for k in ("shower", "sinks", "drinking", "plants_net", "toilet", "cleaning")) == 63
