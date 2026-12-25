# Second reading of the controllers' safety program

Branch `gate3/controls-2`, f1f3ec2, against the rules decided on 2026-12-25 (`gate3/battery-carts` 090dd17: `owed.md`, ICD-07, ICD-14, `climate-sequences.md`). **Read first, line by line; then most sequences were tried as tests against the simulated house (SIMULATED), see the end.** Line numbers: L = `software/control/logic.py`, H = `sim/controls/control_house.py`. "Known" = the project's own lists already say it.

**Result: of the eight rules one holds in normal order (refrigerant and the garden doors), and it breaks when the panel goes silent. The other seven do not hold; of the smoke rule the half about fans does.** The three worst are not on any list yet: the climate controller forgets every alarm when the panel is silent, a jammed reset button lifts the stop relays, and the panel can tell people to open the garden doors during battery gas.

## Rule by rule

| Rule | Lines | Holds? | Shortest sequence that breaks it |
| --- | --- | --- | --- |
| **1a. Battery gas: everything off** | L187, L399 | **No** (known in part) | Gas. Only fans, both climate units, dehumidifier and hob go off by the alarm itself; garden lamps, feed pump and garden pump go off through the Emergency mode. The power controller looks at the alarm for the hob alone: water heater, charging, both inverters, sockets stay on. No output exists for preheater, electric heaters, pack warmers, or the dosing machine's supply |
| **1b. Nothing on, no lamps** | L507 `lights_on`, `bay_fan`; L372 `screens`, `screen_garden`; H238 | **No** (lamps and fan known, screens new) | Gas: room lamps and the fan at the battery are switched on at once. On a hot day the rooms then pass 28 °C and the garden screen's motor starts |
| **1c. Unknown or lost gas signal counts as gas** | L466, L490, L507 | **No** | Wire of the gas detector breaks: `None` is not `True`, so no alarm, one chirp, and the battery fan starts. No signal "gas nobody can name" exists |
| **2. Smoke cuts stay until a person resets** | L269, L371 `garden_unit`; H162, H170 | **Fans yes, heating no** (known) | One sensor alarms and is quiet for 30 minutes: both climate units may start. New: if the stop relay fails to trip, its contact says "not stopped" and the program believes it, so it heats during the smoke. **The second layer hangs on the first** |
| **3. Carbon monoxide: all fans off, only a person resets** | L319, L512, L371; H190 | **No** (direction known) | CO: both fans to full, by program and by relay; bed, shower and mushroom fan permits stay. With CO from the low meters the fans simply run on |
| 3b. Reset only under 9 ppm | L98 to 106, L468 to 470 | **No** | 40 ppm for 30 s, falls to 34: the reset is accepted at 34. With a meter dead it counts as 0 and the reset is accepted too |
| **4. Refrigerant never opens the garden doors** | L356, L371 `garden_follows_rooms` | **Yes, with the panel alive** | See A below. The panel's text is weaker: after the sensors go quiet, but before any reset, L358 can say "Open the garden doors and start the doorway fan" |
| **5. At a live post heat runs down to 12%** | L276, L186 to 187, L371 | **No** | Post connected, half A falls to 25%: stage 3 takes the room unit's relay away. It comes back only under 12 °C in the rooms, and leaves again at 12. The bed alarm wakes people at 15. `shore_ok` is not asked anywhere in this decision. The garden unit already stops at 35% in half B, or as soon as the strict saver starts |
| **6. 30 °C in any room: alarm at once** | L362 | **No** | Bed 34 °C, living room 29: `min(rooms) > 30` is false. No order to leave before the 30 minutes are over. Both thermometers dead and the bath over 30 works; all three dead: only the 30 minutes. The separate alarm would sound, but it is not designed |
| **7. Water in the battery case wakes people** | none | **No** (known: not wired) | No signal of that name in the program or in `signals.csv` |
| **8. A half that drops out wakes people** | L129, L118; `signals.csv` "shown only" | **No** (known: no contact) | Half A opens its contactor at 2 at night in June: "battery A level unknown", a chirp that "seen" silences for 12 hours. Only on a cold night does the missing charge count as 0 and wake people, with the wrong words ("nearly empty") |

## Two alarms at once

| | Sequence | What happens | Line |
| --- | --- | --- | --- |
| **B. Battery gas, then heat** | Gas on a hot day; the units stop, rooms pass 28 °C, the refrigerant sensors are healthy and quiet | The panel says "BATTERY GAS, GET OUT" **and** "Open the garden doors and start the doorway fan". The text asks only the refrigerant sensors. The relay blocks that fan, but people are sent to a switch in the gas. The same after smoke | L356, L358 |
| **C. Battery gas, smoke or CO, then no air** | Fans stopped by the alarm for 40 minutes | "NO FRESH AIR: open a window now", loud. Against "out, no airing" | L325; also L320, L497 |
| **D. CO and one smoke sensor** | Smoke clears; 30 minutes later | Heating comes back although the CO alarm still stands: CO is not in the list that stops heat. Whether CO stops the units is open with climate; smoke's 30 minutes must not decide it | L269, L511 |
| **E. Gas, then the detector burns** | Alarm stands, the wire is lost, somebody presses reset | The missing signal is not "in alarm", so the reset clears everything | L466 to 470 |
| **F. Any alarm, then CO with the new rule** | 200 ppm for half an hour, then clean air | The 8 hour average keeps the CO alarm and refuses the reset for nearly 8 hours. Harmless while CO drives the fans to full; **once CO stops them, the house has no fans all that time.** Reset should ask the reading of now (under 9 ppm), the average only for the alarm | L105, L468 |
| G. One press for all | Smoke and gas both quiet | One press clears every alarm, the stopped climate unit and the relays together | L470, L302, H161, H164 |
| H. Smoke alone | | The panel never says "smoke, everybody leaves". Its only line is "Nobody goes back in" | L494 to 501 |

Battery gas with refrigerant, and battery gas or smoke with CO, do stop the fans. If `refrigerant_fans` is ever set to true, CO must be in the stop list first, or CO with refrigerant drives both fans.

## What restarts by itself

- **A. The climate and power controllers forget every alarm when the panel is silent. Most dangerous.** They read `emergency` only from the bus and keep nothing (L269, L185). Battery gas, then the panel loses power or locks itself out: **after 10 seconds** the program commands both fresh-air fans, bed fan, room unit, garden unit and hob permit on. If the room unit is out and the leak sensors have gone quiet, the garden doors' output too. From then on the stop relays alone hold. A dead climate controller also means fan 1 on, by design.
- **I. After a power cut** the panel remembers its alarm (good), but climate and power start with an empty list and may switch on before the panel has spoken for the first time. With a memory of their own they would start stopped.
- **J. A jammed or held reset button lifts the stop relays** as soon as the sensor is quiet: the relays look at the button's position, not the moment of pressing (H161, H164). The README says a jammed button resets nothing; that is true of the program only. With A, nothing holds any more.
- **K. Nobody has written what the stop relays do in a power cut.** The simulated house keeps their memory through a dead battery (plain variables, H158 to 175), so no run can show it. README and `controls.md` do not say. They must come back stopped.
- **L. "Smoke outside":** its start time is not thrown away when a clock starts at zero (L52, L337). After such a cut the 60 minutes never end; only 5,000 ppm still sends people out.
- **M. Cooling lost:** the 30 minutes start anew after a cut that sets the clock to zero (L52, `risk_t`).
- **N. An alarm on the road** turns Travel into Emergency: the program asks for 17 °C and for air while towing (`0 or 17`, L272). The road contacts stop fans and room unit; the garden unit has none.
- Good: the panel's list of alarms survives a restart; a button that is down at the start does not count in the program; the hob needs a hand; the night steps survive.

## Smallest changes that would close most of it

1. Climate, power and garden each keep the last alarm list in lasting memory; only an explicit empty list from the panel clears it, and a silent panel or a restart changes nothing. Without a remembered alarm a silent panel must not stop fresh air or heat.
2. One list, "stops all": battery gas, unknown gas, lost gas signal. Each controller's outputs go through it last, room lamps, screens and battery fan included.
3. CO joins the fan stop, in the relay too. Reset only with every sensor healthy, quiet and CO under 9 ppm now.
4. Reset relays by the moment of pressing. Power back means stopped.
5. While any alarm stands, texts about windows, garden doors and the doorway fan are held back.
6. `max(rooms)` at 30 °C, with a second sign against one lying thermometer that does not delay the alarm by more than a minute.
7. Room unit and garden unit: with `shore_ok` the limit is stage 4.
8. Two new wired signals: water in the case, half off for no known cause.

## The tests

`tests/test_controls_second_reader.py` on branch `gate3/controls-2-tests`, which starts from f1f3ec2 and changes nothing else. **60 tests: 53 fail against f1f3ec2, 7 pass.** That is meant: the branch is for the controls thread to take in with its fix, not for main before. The tests look at what the program asks for, because in the simulated house the stop relays hide a wrong wish. The names for the two missing battery wires are proposals and stand once at the top.

- **No test:** K, because the simulated house keeps the relays' memory through a power cut; it has to learn that first. Gas nobody can name, because no signal for it exists. G, because no rule is decided. The forecasts and the two limits under "Seen in passing".
- **Lines of today's `tests/test_controls.py` that ask for the older rules** and must change with the fix: `test_carbon_monoxide_runs_the_fans_harder_and_smoke_stops_them`; `test_one_smoke_sensor_of_three_lets_heat_return_after_30_quiet_minutes_two_do_not`; `test_room_unit_waits_until_the_smoke_has_cleared` (first line); `test_false_smoke_alarm_does_not_cook_or_freeze_the_house` (heat returns; a broken gas wire keeps the mode at Home). The house's own rule "battery gas and no bay fan" too. SAF-22 still allows the return of heat after one sensor; the project lead decided otherwise at 05:02 UTC.

## Seen in passing

- The gateway passes only the mode wish (L517 to 520), but `forecast_low`, `forecast_high` and `forecast_gust` are listed as coming from the home server. They would never arrive: the panel would say "no forecast" every evening. It errs to the safe side, but people learn to ignore it.
- The server may still ask for Away, and its last word never gets old (L475, `server_may_ask`). Decided otherwise.
- Night wind limit 18 m/s (settled: 15, provisional), full at bedtime 97% at a post (sheet: 90%).

**Not looked at:** water, departure, garden feeding, the diesel rules (switched off), the cold night alarm's own program. No expert has read any of this.
