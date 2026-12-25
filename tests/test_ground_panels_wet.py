# SPDX-License-Identifier: GPL-3.0-or-later
"""Ground panels on wet grass: volts, currents, trip time and power against hand sums."""
import importlib.util, pathlib

F = pathlib.Path(__file__).parents[1] / "electronics/ground-panels/wet.py"
s = importlib.util.spec_from_file_location("ground_wet", F); W = importlib.util.module_from_spec(s); s.loader.exec_module(W)


def test_cold_volts_fit_the_converter():
    assert abs(W.cold("today") - 49.8 * 1.1652 * 1.05) < .1 and all(W.fits(k) for k in W.P)
    assert W.cold("two") < 30 < W.cold("fold")                 # only the 24 V panels keep the project's limit
    assert W.cold("two200") < 30 and W.hot_voc("two200") < W.M["start"] < W.hot_voc("fold")


def test_trip_time_is_the_one_ul_quotes(): assert abs(W.trip_ms(240) - 28.6) < .2


def test_currents_by_hand():
    assert abs(W.both(120) - 240) < 1e-9 and abs(W.standing(120) - 120000 / 515) < .01 and abs(W.soil_end(48) - 48000 / 645) < .01


def test_power_by_hand():
    r = W.way("fold", "board"); amps = 4 * 400 * .955 / 120; loss = 30 * .0052 * amps / 120
    assert abs(r["kw"] - 8 * .4 * .955 * (1 - loss)) < 1e-6 and r["half_w"] <= 3000 / 1.5


def test_bus_by_hand(): assert abs(W.bus_after(1500) - (56.8 ** 2 + 3000) ** .5) < 1e-9


def test_table_is_fresh(): assert (F.parent / "wet.md").read_text() == W.report()
