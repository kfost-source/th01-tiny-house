# Interface sheet: garden and Nutrient Dosing Machine

Read 2026-12-24 from the public repository `kfost-source/nutrient-dosing-machine`, version **3.11.0**. That project is separate: nothing in it was changed. It is a design on paper, never built or run on hardware, so every value is SOURCED from its documents, not MEASURED.

| Item | Recorded value |
| --- | --- |
| Envelope | 997.1 x 609.5 x 1,079.5 mm |
| Mass | 162.5 kg empty, 221.9 kg full. Leaves out a filter fan, closed top tubes and a ramp chosen in December 2026 |
| Mount | Four 125 mm locking casters. No fixed mounting points found |
| Orientation | Stands upright; tips past 19.9 degrees at worst |
| Vibration and road shock | No road load case found. Its own requirement MEC-09, rolling over a 20 mm step, is **unmet** without ramps (frame factor 1.5 to 2.8 against 3). Its shipping test SRV-12 is still open |
| Outlets | 8 crop zones, 6 in use, plus a drain |
| Flow | 7.5 L/min blended, one zone at a time, through 13 mm hose |
| Batch | 4 to 19 L mixed at three times strength; up to 57 L delivered in about 35 minutes |
| Water supply | At least 5 L/min of house water, break tank with air gap. Below that its own simulated cases fail |
| Drain | Needed. About 1 L of rinse water after an interruption, 8 L flush after three idle days, cleaning cycles |
| Stock A | Calcium nitrate 259 g and iron chelate 7.4 g per 2 L pack; tank filled to 8.9 L at most |
| Stock B | Magnesium sulfate 119 g, monopotassium phosphate 62 g, micronutrients; same tank |
| Stock C | Potassium nitrate 202 g; same tank |
| pH down | Sulfuric acid 1 N, 4 to 4.5 L keyed bottle, weighed. Hazard class **UNKNOWN**, "needs a specialist" |
| pH up | Potassium bicarbonate 100 g/L, 1 L bottle |
| EC trim | Potassium nitrate 101 g/L, 1 L bottle |
| Never mix with | Bleach or any chlorine product: poisonous gas with the acid |
| Sensors | Two pH probes and conductivity in the batch, a separate pH and conductivity check at the outlet, weight, level, leak. Range in the tank: conductivity 0 to 15, pH 2 to 10. Probe accuracy **UNKNOWN** |
| Calibration | At least every 30 days; safety test every 30 days |
| Power | 24 V DC, 21 to 30 V in. 36 W on a peak day at 40 m², 237 W peak |
| Climate limits | 5 to 40 °C. No new batch below 3 °C water or above 50 °C in the control box |
| Noise | Target 55 dBA, still to be measured |
| Data | USB serial to a screen computer; its web page answers only on the same computer (`GET /state`, text commands by `POST`). **No MQTT, Modbus or house network interface** |
| Alarms | 47 messages in the user guide |
| Power loss | Valves close, everything off within 1 s (simulated); waits for a person before restarting |
| Sensor fault | Delivery stops; broken wires read as a fault (simulated) |
| Lost screen or network | Keeps running by itself |
| Empty bottle | Acid is weighed. The two 1 L bottles are only counted, so a wrong "full" button press runs one dry unnoticed |

## Fit to TH-01

| TH-01 needs | Finding | Result |
| --- | --- | --- |
| Garden and dosing within 260 kg | 162.5 kg plus about 155 kg for the garden (ASSUMED) | Does not fit |
| 4.11 m² of beds, about 20 L/day | Sized for 40 m²; one full delivery is nearly three days of water | About ten times too large |
| Three nutrient loops: leaves and shoots, sun wall, root trays | Eight outlets | Fits |
| Bay stays dry at 3 g road shock | Fails its own much smaller load case unless ramps are used | Does not fit |
| Leak tray holds 110% of the largest bottle | Tray 28.6 L on a slope, largest tank 25 L | Fits |
| Acid and alkali apart | Separate cups, vented caps, acid under a lock | Fits |
| Hardware dose limit software cannot override | Timer stops the main pumps after 160 to 217 s. The two fine pumps have no hardware limit; the outlet check guards them. No hardware limit per day | Partly |
| Silent at night | 55 dBA target | Daytime only |
| Crop kits | Built on 30 and 55 gallon drums | Not usable here |

**Owner's choice (DEC-002): this machine is used as it is.** The rows marked "does not fit" are open work, not reasons to change it. For the layout: reserve 1,000 x 610 x 1,080 mm plus access, over the axles, and empty it before towing.

**Place in the house (floor plan 5, replaces DEC-013's place):** sun side, x 3,206 to 4,203 mm from the inside of the front wall. Taking it out needs a ramp or lift. Its holder stays on, road and parked: two bars, two legs, a sheet, shoes at the wall (`reports/gate-3/dosing-hold.md`, DEC-089); both are still to be built and tried.

**Three signals cut its power from outside, by a relay that latches on house power; the machine itself is not changed:**

| Signal | What it does | Coming back |
| --- | --- | --- |
| The machine's own alarm "Acid is leaving the bottle", from the scale under the bottle (garden) | 24 V feed and feed pump P-501 off. Garden fans and circulation pumps run on. The eye rinse keeps running (SAF-46) | By a person, **only after the acid is shut and its bottle taken out:** the machine forgets this alarm when it restarts, and its pump would run on |
| Refrigerant leak, from the 3% warning on (electrical, [ICD-07](ICD-07-controls.md)) | 24 V feed off |
| Voltage watch KVA: 24 V supply A is gone (DEC-068) | 24 V feed off, so that supply B can carry the house alone. The feed returns when A has been well for 30 minutes | By a person, once SAF-45 is met |

**A cut in the middle of a batch has a price (M-05):** when somebody presses OK afterwards, the machine drains 16 to 23 L, at worst 33 L (simulated). If its drain or tray is what leaks, that runs into the spill. So before anybody restores power or presses OK: drain and tray looked at and dry, the can under the machine emptied. **Since DEC-057 the drain ends in a can of 16 L with no pipe to the dirty tank:** at 13 L a float shuts the hose and cuts the 24 V, so the rest stays in the machine, dark until a person resets it. What comes out after OK, 16 to 26 L by the garden's count, is two full cans and a rest: 120 g of soda after each emptying, poured into the dirty tank only at pH 7 or more. **Lamp "Can full" counts as a stuck acid pump: first take the acid bottle out,** then empty, reset, and watch both acid pumps for two minutes (`reports/gate-3/dosing-rejects.md`). **After the cut the machine's scale and leak sensor are dead** (garden), so the floor tray under it needs a leak sensor of its own on house power. None is chosen. **No sensor finds acid on the floor. What stands in: DEC-032, never more than 1 L of acid in the machine, although its bottle holds 4 to 4.5 L; and a tray with a look into it before each OK** (project lead). Only the person who fills it keeps the one litre, nothing stops the fifth. So the tray holds the whole bottle: the garden's leak tray under the machine takes 18 L (HDPE, rim 30 mm), the machine's own 28.6 L.

**This signal goes through software:** the machine shows its alarms only on its own screen computer (`GET /state`). Lost computer or silent state: no acid alarm. So it is a help, not a guard; the guard is the person, the tray and the rinse. The garden found no free contact. **An idea from them, untried:** the red lamp and the horn are switched by the machine's controller, not by its screen computer, and a leaving bottle gives both steadily. A light sensor and a sound sensor stuck on from outside, on house power, could trip the relay. Any other alarm of that level would cut the power too, and with a dead controller there is still none. It stays a help, not a guard. What keeps a charge inside the machine is a question for its documents.

By its documents the valves then close and everything stops within 1 s, and it waits for a person before it starts again (SOURCED, simulated there). A cut in the middle of a delivery leaves an alarm to clear and an unknown part of the dose in the loop: **measure the loop before feeding again.** Nothing here is tested with the machine.

## Requests for that project (not sent)

1. Fixed mounting points and a 3 g road shock case for the 162.5 kg machine, travelling empty.
2. A read-only data feed for the house network, with a signal timeout.
3. A hardware limit on dose per day.
