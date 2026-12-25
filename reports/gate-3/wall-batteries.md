# Two Powerwall-style batteries: what they replace, what they break, and life off the grid

2026-12-25. For Kurt's decision of 2026-12-25: about 27 kWh of lithium in two Powerwall-style units, with or without a hookup. Study on paper: makers' manuals (SOURCED), hand sums (CALCULATED), whole-year run (SIMULATED). Nothing is bought, drawn or built. **Not reviewed yet.** Fire tests and the place on the trailer are the battery cooling thread's work.

**Recommendation: (b), two 48 V wall batteries of about 14 kWh, one for each half, behind our own two inverters.** Real Tesla Powerwalls are out: the maker writes ["Fully off-grid systems are not supported"](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/SystemDesign/en-us/GUID-3E19662A-E501-47DB-81AE-E9EC19735B8B.html).

**The largest open point of (b): whether any maker allows such a battery on a trailer.** The EG4 manual says nothing about vehicles, trailers or vibration. The warranty text was not read.

## The two ways

| | (a) Complete wall units, Tesla Powerwall 3 as the example | (b) EG4 WallMount All Weather, 48 V, behind our Victron inverters |
| --- | --- | --- |
| Energy | 13.5 kWh usable each, 27 | 14.3 each, 28.6; 22.9 if never below 20%, as the maker advises |
| Off the grid | **Not supported by the maker** | Yes |
| Hookup | Needs [120/240 V in two phases](https://energylibrary.tesla.com/docs/Public/EnergyStorage/Powerwall/3/InstallManual/BackupSwitch/en-us/GUID-EC527BC7-4750-4425-BBC4-DB8C000339B3.html). A 30 A post gives 120 V in one: a transformer would be needed, and the maker does not say if that works | Any 120 V outlet, as today |
| Roof strings | Inputs from 60 to 480 V. A pair gives 84 V, near the lower end; three in a row would suit it better | Pairs and our controllers stay |
| Two halves | Two units, but one gateway joins them: one common point can stop both | One battery, one inverter, one panel for each half, never joined |
| Shock | Solar and battery voltages of hundreds of volts inside the units; our earth-fault design would start again | As today: 122 V solar, up to 57 V battery |
| Night lock, red switch, cold alarm | Red switch only through the maker's own stop input; the rest can stay | All stay |
| Cold | Works from -20 to 50 °C, warms itself below 10 °C | Charges from 0 to 50 °C, discharges from -20 to 55 °C; heater 224 W, on at 0, off at 5 °C |
| Place | "Not in habitable locations"; 1.10 x 0.61 x 0.19 m, upright | Outdoors, IP65; 0.92 x 0.57 x 0.23 m, upright. **Indoors without ventilation only in a space of at least 80 m³, so not in this house** |
| Charge and fault by wire | Not found | **None found:** data cable only (RS485, CAN; Victron is on the list). A wired stop input exists |

## Weight, everything included

| kg | Today, six packs | (a) | (b) |
| --- | --- | --- | --- |
| Batteries | 271 | 264 with brackets (S) | 280 (S) |
| Box, or fixing to the frame | 45 | 15 | 20 |
| Gateway and transformer | 0 | 40 | 0 |
| Inverters | 38 (S) | 0 | 38 (S) |
| Everything else electrical | 169 | about 150 | 169 |
| **Sum** | **523** | **about 470** | **about 507** |

Values without (S) are ASSUMED. (b) is about 16 kg lighter than today, (a) about 50, but (a) is not allowed off the grid.

**Our own figure for all electrics without batteries is 207 kg** ([electrical power](../gate-1/electrical.md)), against 116 in the old budget. In it: inverters 38, fuses, breakers, contactors and solar shutdown 19, house wiring 18, sockets and bonding 10, rack 8, shore cord 7.5, solar controllers 7, panels and switches 6, converters 4, truck charger 2, cables, and about 60 for safety parts added later. **Part of the cables, two controllers and the ground plugs belong to ground panels. If those stay out, that weight goes too;** about 184 was the figure after all known savings.

## What (b) changes in our design

1. **One battery for each half instead of three packs.** If one fails, that half is gone, not a third of it. So each half must carry air, alarms and one source of heat alone. This was already the rule; now it is needed more often.
2. **Voltages fit:** charge at 56.2 V, hold at 54.0 V, the battery cuts off at 60 V and at 44.8 V. Our 58.5 V relay and 60.5 V clamp stay.
3. **Current fits:** 140 A for long, 200 A for 30 minutes. The inverter needs about 50 A at full power.
4. **Fuses:** a two-pole switch of 125 A is built in. The short-circuit current is not stated, so our large fuse stays right at the terminals.
5. **It works without an app or data cable,** by voltage. **The cold alarm therefore needs its own charge meter with a relay on each half.** It must never depend on the data cable.
6. **Frost:** the frost relays stay, because the battery itself refuses charge only below -5 °C. Where its heater takes its power from, and whether it runs without a charger, is not stated. In long deep cold it may take up to 5 kWh a day for each unit if it never stops (224 W; hand sum, the worst case).
7. **Case bonded to the frame** by its earth screw, as the maker asks. On the trailer that is right.
8. **It stands on feet; the wall must not carry it.** So it needs a platform on the frame, with straps for braking and a crash. 15 cm free on each side, also between the two.

**Others like it,** if the papers rule this one out: Discover DLM-16000-48V, 16 kWh, about 136 kg, IP65 (a dealer writes "not rated for excessive vibration"); EG4's indoor model of the same size is not made for outdoors. **No battery with a clear yes for trailers was found.**

## Life off the grid

Same house, same comfort in most hours; the heavy things follow the sun.

| Always | When the sun has filled the batteries | Off without a post |
| --- | --- | --- |
| Alarms, controls, air exchanger, lights, refrigerator, water, phone network, drinking pump | Hot water once a day, about 13 to 18 o'clock; cooking the main meal at noon, best in the pressure cooker; charging devices; dish 4 hours; dryer | Both electric heaters. Garden lamps, except for what the sun leaves over |
| One climate unit, with wider limits by night | Second climate unit; precooling and preheating by day | |

**The rule by charge:** above 80% everything; 80 to 50% no lamps, no dryer, hot water only in the sun; below 50% one climate unit and what always runs; **below the night's mark nobody goes to sleep in cold without a post.** The climate study sets that mark.

What always runs takes about 3.9 kWh a day; with hot water, cooking, dish and devices 6.5, before heating and cooling (today 10.6).

| No garden, two wall units, six roof panels | Denver | Minneapolis | Seattle | Phoenix | Atlanta |
| --- | --- | --- | --- | --- | --- |
| Roof brings, kWh a day | 9.9 | 7.7 | 7.3 | 11.8 | 9.1 |
| Off-grid mode uses, kWh a day | 9.5 | 11.0 | 8.6 | 11.2 | 10.1 |
| **Missing, kWh a year (days)** | 653 (131) | 1,542 (188) | 1,040 (196) | 376 (161) | 640 (193) |
| Same with a connected life and all savings, six packs | 836 (151) | 1,855 (240) | 1,307 (218) | 733 (236) | 1,042 (261) |
| **Months that need about nothing** (at most 5 kWh) | Apr, May, Jun, Jul, Aug, Sep, Oct | May, Jul | May, Jun, Jul, Aug | Mar, Apr, May | none |

- **So it works off the grid for part of the year, not in winter.** From late autumn to early spring it needs a hookup, or a warmer place. Bigger batteries do not change that: the sun is missing, not the store.
- The run keeps normal room temperatures. Wider limits save more, not counted. No garden lamps at all are in it.
- Two bad days in a row: 22.9 kWh are about 2.4 days in Denver's average, 1.8 on a January day there without any sun.

## Open

Trailer and warranty; short-circuit current; the heater's supply; distances to doors and windows (not in the manual, fire rules decide); a meter with a relay for each half; whether 280 kg fit behind or beside the wheels.
