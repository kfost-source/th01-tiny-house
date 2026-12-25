# SPDX-License-Identifier: GPL-3.0-or-later
"""Second reading of the mended program (0281c6a): what the fix opened or left open. Each test is one line of the table in
reports/gate-3/controls-2-second-reading.md, "After the fix". SIMULATED, no expert has read this."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "sim/controls"), str(ROOT / "software/control"), str(ROOT / "tests")]
import control_house as H  # noqa: E402
from test_controls_second_reader import cold, press, ring, words  # noqa: E402
L = H.L


def test_maintenance_does_not_hide_water_in_the_battery():
    """1. Somebody works on it: no siren, but the panel says so."""
    h = cold(knob="MAINT"); h.batt_wet = True; h.run(15); assert any("battery" in a.lower() for a in words(h)) and h.act["buzzer"]


def test_turning_the_knob_ends_no_battery_alarm():
    """1. On its way to Away the knob passes Maintenance."""
    h = cold(); h.batt_wet = True; h.run(10); h.batt_wet = False; h.knob = "MAINT"; h.run(2); h.knob = "HOME"; h.run(10); assert h.nvm["PNL"]["emergency"] == ["battery"]


def test_one_stuck_road_contact_does_not_take_the_heat():
    """2. The knob stands at Home."""
    h = H.House(t_out=-10, hour=23, soc=1.0, t_room=18, sun_w=lambda now: 1500.); h.shore = True; h.obey = False; h.forecast_low = -10; h.faults = {"road_contact": True}; h.run(900, 5); assert h.out["CLM"]["hp"] == "heat" and h.out["CLM"]["garden_unit"]


def test_room_lamps_that_burn_are_not_switched_off_in_gas():
    """3. Smoke first, then battery gas: a switch makes the spark, and the way out goes darker."""
    h = ring(cold(), "smoke").run(10); lit = h.out["PNL"]["lights_on"]; ring(h, "batt_gas").run(5); assert h.out["PNL"]["lights_on"] == lit


def test_a_broken_copy_wire_of_the_stop_relays_is_no_endless_danger():
    """4. The house heats, and the panel says loudly that it does not, for ever."""
    h = cold(); h.faults["heat_stop"] = None; h.run(60); press(h); h.run(60); assert h.out["CLM"]["fan1"] and not h.act["danger"] and h.act["buzzer"]


def test_a_clock_that_was_set_counts_as_set_again():
    """5. Set back by five minutes, by a person or after a trip west: three days later the evening warning still comes at noon."""
    h = H.House(hour=12, t_out=5); h.forecast_low = 0; h.obey = False; h.run(60); h.nvm["CLM"]["clock"] += 300; h.run(3 * 86400, 60); assert not any("TONIGHT" in a for a in words(h))


def test_battery_fault_does_not_hide_a_refrigerant_leak():
    """6."""
    h = cold(); h.batt_wet = True; h.run(5); ring(h, "refr").run(5); assert any("REFRIGERANT" in a for a in words(h)) and any("BATTERY FAULT" in a for a in words(h))


def test_smoke_does_not_hide_that_the_bed_windows_may_not_open():
    """6."""
    h = H.House(hour=23, t_out=5).run(60); h.wind = 20.0; ring(h, "smoke").run(5); assert any("bed windows may not open" in a for a in words(h))


def test_the_stop_relays_come_back_stopped_when_both_feeds_were_lost():
    """8. They need power to stay closed, wherever it was lost."""
    h = cold(); h.faults = {"feed_A": "dead", "feed_B": "dead"}; h.run(120); h.faults = {}; h.run(5); assert h.fan_stop
