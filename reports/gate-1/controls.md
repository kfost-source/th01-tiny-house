# Control system, concept

**Question (brief 4.9, 4.11, 6.4, 7.10, SYS-006 to SYS-009, VT-16, VT-18):** what runs the house, and what happens when the internet, the computer, a controller or a sensor fails?

**Answer:** three layers. Plain relays, thermostats and alarms that need no software always win. Below them six small controllers, one job each, run the house on a wired bus. The home server only shows things and may ask for four harmless modes. The logic runs today against a simulated house. @@HEAD@@

**Not met or not shown:**

- **SYS-009, any leak shut in 60 seconds:** not met for a hidden leak in the same zone as a running tap, which runs until the limit of 25 litres or 5 minutes for one draw, nor for the drinking tank itself, which nothing can shut off.
- **SYS-003, 72 hours without sun:** @@72@@
- **Wrong truck figures typed in by hand** can still light the READY lamp.
- Nothing is built, chosen or bought. All of this is SIMULATED in a simple model from ASSUMED inputs. A fire engineer, an electrician and a trailer engineer have not seen it.

Description, modes, hand controls and departure list: [software/control/README.md](../../software/control/README.md). Signals: [signals.csv](../../software/control/signals.csv). Decision: [DEC-025](../../decisions/DEC-025.md).

## How it was tested

The control logic (`software/control/logic.py`) is run step by step against a simulated house (`sim/controls/house.py`) with rooms, air, two battery halves, tanks, meters that lag 2 seconds, a pressure tank and the hard-wired parts, which can be broken too. 23 rules are checked against the true state of the house, never against its sensors. A test breaks the house once for each rule, to show that the rule can fire.

@@MATRIX@@

Faults: each controller unplugged, frozen, lying with everything on or off, restarting, or with its clock at zero; every hard-wired part dead or stuck; every sensor with a broken wire, stuck, at zero, too low, a little high or far too high. One fault at a time, each against every situation, from a leak in the night to five cold days.

## Leaks (SYS-009, VT-16)

1,280 leaks from 0.05 to 5 L/min, in six places. Time until the main valve is fully shut, for 0.5 L/min and more:

@@LEAKS@@

- **Slow leaks:** 0.1 L/min is shut in about 5 minutes after half a litre. Hidden and under 0.1 L/min: not found.
- **Meters matter.** If they are blind below 0.8 L/min, a hidden leak of 0.5 L/min is not found at all. Buy meters that show 0.1.
- **To close the gap behind a running tap:** lay the pipes in trays that lead to a floor strip. A leak that reaches a strip is shut in 33 seconds at worst, whatever the taps do.
- **Drinking tank:** pan with a strip, and its level is compared with the meters. The alarm says to drain it. A hidden leak of 0.5 L/min is announced after 12 minutes and 6 L.
- **Garden loop:** leaks there pass no house meter. Only its floor strip finds them.

## Days that test the house

@@STORIES@@

## What fails, and what is left (SYS-006)

| Failure | Lights, alarms | Fresh air | Water shut-off | Heat |
| --- | --- | --- | --- | --- |
| No internet or no server, 30 days (SYS-008) | yes | yes | yes | yes |
| Any one controller dead | yes | yes | yes, water off if it is WTR | yes |
| All six dead | yes | fan 1, fan 2 if it fails | water off | thermostats: room unit, then diesel heater at 8 °C |
| Any one controller lying | yes | yes | yes, by panel, floor relay or both | @@LIEHEAT@@ |
| One battery half or one 24 V supply | yes | the other fan | shut, or still controlled | half A lost: diesel heater |
| Both halves flat or red switch | only what has its own battery | **windows** | shut | diesel heater, its own battery |
| One fan, one relay, one road or smoke contact | yes | the other fan | yes | yes |

VT-18, failing on purpose: done in simulation only. The real test needs the real parts.

## Heat with people or pets inside

- **First alarm** when cooling is lost in the hot season or any room passes 28 °C; children, older, ill or pregnant people and pets leave. **Second, louder alarm at 30 °C;** everyone leaves, also after 30 minutes without cooling when rooms are over 26 °C or it is warmer outdoors than in (our own choice).
- The message to people who are out goes through a separate bought alarm with its own thermometer, battery and phone link. It works with every controller, the server and both battery halves dead (SIMULATED). The first full test showed that a lying panel could keep it quiet, so panel and climate controller now each have a contact to it.
- **Without phone coverage there is no message: then do not leave a pet alone in the heat.**
- **Its battery:** 12.8 V, 12 Ah is 154 Wh, about 130 usable (ASSUMED 85%). A 12 W siren for 4 hours takes 48. That leaves 82 for 96 hours of watching, so the unit may draw **at most 0.85 W on average** (CALCULATED). Many phone modules draw more when coverage is poor, so 20 Ah is asked for.
- **A false smoke alarm** used to keep the cooling off until somebody came home. Now the room unit returns once the smoke has cleared, after 10 minutes at the earliest. The fans wait for a person. A fire engineer must decide both.
- **At the bed** a separate carbon dioxide alarm with its own battery wakes people, also when fan 1 stops.
- The heat alarm needs a phone plan, which costs money every month. Not chosen, the owner decides later.

## What the reviews found

A separate reviewer looked three times.

- **First, 12 findings,** among them one contact that could stop both fans, a dead controller that stopped charging, and a burner that started again after a CO alarm.
- **Second, 8 more.** The worst was made by the first repair: a rule for small leaks that shut off the water after a few hand washes.
- **Third, 8 more.** In the strict saver the rooms fell to 1 °C at -10 °C outdoors when the diesel heater did not light, without a word. A shower thermometer could order everyone out. The buzzer sounded most of the time for small things. A long shower ended as a "leak" that stayed off.

All were acted on, except when the fans may start again after smoke, which waits for a fire engineer. A check of the repairs then found five more defects in them, the worst being that a garden refill over about 20 litres shut off all water. These are repaired and tested, but not reviewed again. The independent failure review found two faults in the bed alarm, also repaired.

Without the panel's second look: @@NOSECOND@@

## Power it needs

First list for the load table, all ASSUMED from typical small boards; no part is chosen.

| What | Half | W, start W | Hours a day |
| --- | --- | --- | --- |
| Six controllers with watchdog relays, 2 W each | A and B through diodes, either is enough | 12, 18 | 24 |
| Held relay coils | the same | 4, 4 | 24 |
| About 70 sensors and contacts, without the water meters | the same | 4, 4 | 24 |
| Gateway to the server | A | 1, 1 | 24 |
| Panel screen, lit; 0.5 W dark | the same as the controllers | 5, 8 | 1 |
| Loud sounder and chirp | the same, and its own battery | 3, 5 | 0 |
| Zone valves: open without power, 5 W each while shut | A | 0 to 20, 40 | under 1 |
| Outside screen motors, 2 x 40 W | B | 80, 160 | 0.05 on hot days |
| Server and Starlink | A | 45, 90 | 24, strict saver 2 |
| Separate heat alarm with phone link | own battery | at most 0.85 on average, 12 with siren | 24 |
| Carbon dioxide alarm at the bed | own battery | 0.3, 3 with siren | 24 |
| Charger of the alarm battery, 12.8 V and 20 Ah asked for | A, or B when A is gone | 1.5 on average, 15 when empty | 24 |

That is about **21 W all day** without the server, against 12 W in the electrical design. Electrical should check whether the last reserve still lasts.

## Follow-ups for the next version

- **Smoke alarms.** Here one smoke contact goes through relays. The interface study asks for two linked alarms with their own batteries and two relays in a row that stop the fans, bed fan included. The room unit should then wait for 30 quiet minutes with both alarms healthy; this version waits 10. **A smoke detector stuck on keeps the room unit off**: the reviewer measured under 5 °C after 29 hours at -10 °C outdoors, and over 35 °C after 9.7 hours at 40 °C, in an empty house (SIMULATED, one version earlier). The message goes out at once.
- **Carbon monoxide.** An ordinary listed alarm may stay silent at 30 ppm, while SAF-23 allows 9. A low-level meter is needed as well.
- **A last step under the strict saver** (electrical design: 186 W for heater, fans and lights, tanks drained). It must start at about 82% charge and then lasts about 80 hours with an aged battery. Both are provisional. It needs its own mode, a drain check and an early question to the people on board.
- **Diesel heater out in deep frost.** The message should say: drain the pipes, use the 1 kW heater in the bed space, leave or have help coming within 15 hours.
- **Refrigerant leak in the garden.** Garden unit and both lamp banks off, doorway fan on; fresh air, bed fan, sensor and its alarm never cut.
- **At the bed.** The alarm sounds at 2,500 ppm of carbon dioxide, SAF-14 says 2,000. No signal yet for a sleeper with hearing loss, and none for a flat alarm battery.
- **One program in six controllers** is one fault in all of them. The mode knob needs a lock.
- **Leaks:** pipe trays to a floor strip, and a nightly test that holds pressure with everything shut.

## What this cannot show

- The model is simple: one room temperature, one leak at a time, one fault at a time.
- The panel's second look uses the same sensors and the same leak rules as the water controller. It guards against a lying controller, not against a lying sensor or a mistake in the rule itself.
- The people on board, who may ignore an alarm. Filling empty pipes, frost drains, a single hot or cold room, real valve and radio behavior, the garden unit standing in for a lost room unit, and how damp the house gets in the strict saver.
- **Stopping both fans on smoke** for 30 minutes is a choice a fire engineer must confirm.
- READY allows for small sensor errors: 70 L in the tanks instead of 55, or 55 kg over the cap with a drifting cell and a wrong ticket, was still accepted in a test by the reviewer.
- The Python logic is a model of the real firmware, which must pass the same tests.

## Proposed for other documents

| Where | Proposal |
| --- | --- |
| SYS-003 | Name the strict saver, the diesel heater and enough fuel for it |
| SYS-009 | "Any leak above 0.5 L/min with the taps of that zone shut, or that reaches a floor strip". Add: a leak in the tank raises an alarm |
| HZ-14 | Control: heat alarm without software, at once when cooling is lost or at 28 °C, everyone out at 30 °C or after 30 minutes |
| HZ-60 (new) | A carbon monoxide alarm, or a failed diesel heater, leaves the house without heat below -25 °C, where the room unit stops. Control: message at once, drain the water, leave. Carbon monoxide is never overridden. **Open** |
| HZ-61 (new) | One lying panel hides warnings. Control: danger sounds from four controllers and from the separate alarms. Small warnings can still be hidden |
| Shared numbers | Nothing: the logic now takes the hitch limits (17 to 21%, 1,191 kg) from them |
| Water (DEC-023) | Order: tank, pump, pressure tank, **main valve, main meter**, filter, zones. Sixth floor strip at the toilet. Meter on the shore fill, and its valve on the floor relay |
| Electrical (DEC-024) | Voltage of each half also to the climate controller; a fault contact and a current relay on the room unit |
| Dosing machine (ICD-01) | Pause input, read-only data line, restart without a person after a pause; its fill valve drives the garden tap contact |
| Chassis | Load cells at four axle mounts and at the hitch |

## Files

`software/control/`, `sim/controls/` (`run_all.py`, `leaks.py`, results as CSV and logs), `tests/test_controls.py`.
