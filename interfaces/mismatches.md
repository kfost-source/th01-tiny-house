# Where two designs disagree

Revision B, 2026-12-24, worst first. Found by laying each design's own files side by side. Most need a decision by one owner, not new work. `python interfaces/check.py` shows which of the calculable ones are still open.

**In short:** the water system, the electrical system and the dosing machine each work on their own paper, but not together yet. Nine points touch people's safety or health. The dosing machine as designed cannot tell when this garden needs water. Decisions are in [status.md](status.md), not here. What happens when a single part fails is in the [failure analysis](../reports/gate-3/failure-analysis.md) and its rows, [safety/fmea.csv](../safety/fmea.csv). Numbers are names, not ranks: the order on the page is the rank.

## Safety and health of people

| No. | Side one | Side two | What follows | Suggested fix, owner |
| --- | --- | --- | --- | --- |
| **M-22** | Layout (DEC-022) and requirement SAF-39: inverters in a closed bay right above the dosing machine; "no stored chemicals under the bay, neither salts nor acids" | The machine holds up to 4.5 L of sulfuric acid and three tanks of up to 8.9 L, two of them with nitrate salts, dissolved | Leaks, vapour and fire next to each other. Both reports leave open whether the machine may stand there | Settle this **before** the layout is final: a fire engineer's or the maker's word, or another place for one of them. Layout and electrical |
| **M-01** | Requirement SAF-23: no hood, shower or other exhaust fan (the mushroom chamber has one too) while the backup heater runs | Hood on 120 V half B, shower fan in no load list, heater on its own 12 V battery. **Nobody has drawn a lock between them** | A fan can pull exhaust into the house | A relay held by the heater cuts both fans, wired, no software. Climate and electrical |
| **M-02** | Climate: 0.49 kg of refrigerant in the closed garden is about 39% of the amount that burns; needs a sensor, lamps off, fan on | Requirement SAF-25: 25% at most **with every fan off**. Electrical: no sensor, no fan, no wire that cuts the two lamp banks | The requirement is not met, and the answer meant to help is in no design | Less refrigerant, or a garden that cannot hold it in; otherwise change SAF-25 with a specialist and wire the chain. Climate |
| **M-27** | SAF-11: drinking water always falls through 25 mm of open air | Water: a level switch shuts the top-up valve of the garden feed tank. **But the drying coils run into the same tank and nothing stops them** | With one blocked overflow the water can rise to the drinking-water inlet, **if** the tank is closed or the inlet ends below its rim; the design does not say. Then only the shut valve XV-104 separates them. If its level switch or the valve fails too and the pressure is lost, the path to the taps is open. The salt sensor sits before the branches and would not see it | Inlet 25 mm above an **open** rim: simplest. Or a second overflow, or coils that drain away when the tank is full. Water |
| **M-28** | Controls (PROVISIONAL): on smoke both air fans stop for 30 minutes | Controls (PROVISIONAL): on carbon monoxide both fans go to full. SAF-14: never both fans off in a power mode | A fire gives both alarms at once, and no text says which wins | Write the order down, with a fire engineer's reason. Controls and climate |
| **M-16** | SAF-15: no chlorine product aboard, because acid and chlorine make a poisonous gas | Water: clean the drinking tank twice a year with chlorine, only after the waste tank is rinsed and the acid locked away | Two rules for one danger; the second depends on a person | Bring it for the day and take it away, or test the peroxide cleaner the dosing machine uses. Water |
| **M-20** | SAF-12: stored hot water at 60 °C or more against Legionella; after any time below 55 °C it is heated to 60 °C before water is drawn, saving modes included | Water, Energy saver: heater once a day; the tank falls to 42 °C in 12 hours. Electrical's strict mode: no hot water | Warm standing water, then a shower | A thermometer and a block on hot water until 60 °C is reached. Water |
| **M-23** | SAF-34: a tank that is empty or half full gets no power, also with the server off. Frost valves can empty it by themselves | Water asks for the block; electrical has a breaker and nothing else | Heater burns dry | A level or flow proof wired in the heater's supply. Water and electrical |
| **M-04** | Dosing machine feeds when its crop kits report a low tank | Garden: kits do not fit (ICD-01); no level, pH or salt sensors in any design | It feeds by the clock: **121 L/day instead of 20**. The first 43 L loop overflows after 12.5 hours, and the machine draws 134 L/day, 100 more than the coils give, from the drinking tank (SIMULATED) | Fit the kits' electronics to our tanks. Until then keep every outlet switched off between feeds. Garden |

## The systems do not work together

| No. | Side one | Side two | What follows | Suggested fix, owner |
| --- | --- | --- | --- | --- |
| **M-05** | Water: at 95% the waste tank blocks dosing drains, 6 L of 120 left | Dosing machine: no signal input for it. After a power cut in a batch it drains **16 to 23 L** for a 20 L delivery, up to 33 L for a 29 L one (SIMULATED), once a person presses OK | Water with nutrients and acid at the open drop, inside | A level switch in the waste tank cuts feed pump P-501: then only 0.9 L drains (SIMULATED). Keep room for one batch before starting; do not cut power in a batch. Water, electrical |
| **M-06** | Electrical: main water valve on half A. "Half B shorted: water still works" | Electrical's own list: every water pump on half B | **Either** half lost means no tap water | Pump and valve on the same half, with a plug-in link to the other. Electrical |
| **M-07** | SYS-003: water never stops. Water: showers stay in Energy saver | Electrical: one row "garden and water pumps", off at 35%, last of that step | No tap water and dying plants with a third of the battery left | Split the row: drinking pump and nutrient pumps stay to the end, the rest goes at 35%. Electrical |
| **M-08** | Dosing machine 237 W at its peak; it asks for 338 W with spare. Drinking pump, its lamps and flush pump about 242 W | One 380 W supply on half B; those together 479 W, listed peaks 557 W | Voltage may fall, the machine stops in a batch, then M-05 | Work out the 24 V loads by time; a second converter, or the machine on its own. Electrical |
| **M-09** | Water: heater 1,440 W, hot again in 31 to 38 minutes | Electrical: 750 W | With 1,440 W half A needs 2,740 of 2,200 W. With 750 W it takes 59 to 73 minutes, so the second shower waits longer | Keep 750 W, correct the water report. Water |
| **M-10** | Water: soft coil water topped up with drinking water in the same tank | Dosing machine stops and waits for a person when alkalinity moves from 0.1 to 0.4 meq/L (SIMULATED) | Top-ups with ordinary tap water stop the feeding, and pressing OK sends that batch to the drain | Mix to a steady ratio, or feed one kind only. Water and garden |
| **M-11** | Feed tank 25 L; top-up waits while a tap runs. Controls: one draw at most 25 L or 5 minutes (PROVISIONAL) | One delivery takes about 22 L; a nearly empty 43 L loop asks for about 41 L | "No water" in mid batch, or a false leak alarm | Limit a delivery to 20 L by loop size; start only with a full tank. Garden, controls |
| **M-13** | Needed by water, climate and garden: lamps UV-101 and UV-501, feed pump, coil pumps, small valves, doorway fan, shower fan, garden fans, damper, refrigerant sensor, loop pump and 1.7 kW loop heater, charger for the backup heater's battery | Not named in the electrical load list | Energy, fuses and wires are too small by an unknown amount | Each owner gives watts and hours; electrical adds rows |
| **M-14** | Climate units: up to 1,100 W | Electrical: 1,000 and 900 W | On one inverter 2,250 of 2,200 W; it passed with 98% before. In the hottest bay an inverter gives 1,940 W | Electrical already says the heater must wait while the room unit runs hard. Name the relay that does it. Electrical |
| **M-26** | Controls (PROVISIONAL): with its controllers down, the voltage relay drops the lamps **and that half's 120 V loads** | Electrical: the relay drops the lamps only | With controllers down, the climate units and heater may run the battery flat, down to the relay that opens at about 5% | Relay in the 120 V supply too, or say that they run on. Electrical |
| **M-15** | Climate: drying must survive the loss of one inverter | Electrical: a switch moves the whole panel, but the load rule then keeps garden machines off | No drying after one fault | Without heater and hob, room unit and dehumidifier fit (1,980 W with sockets). Change the load rule. Electrical |
| **M-25** | Water, Away: main valve shut, garden lives on the 25 L feed tank | About 23 L/day drawn, 12 to 18 L/day caught | Tank empty in about 2.4 to 5 days; plants then live on their loops | State the longest time away, or allow a small top-up. Water and garden |
| **M-12** | Moisture and water sums: 1 L/day of dosing rinse | About 4.2 L/day with rinses and cleaning (SIMULATED and CALCULATED), 40 L on cleaning day | Waste tank full about 10% sooner; cleaning needs a nearly empty tank | Correct the sum. Water |
| **M-24** | SYS-010: 30 dBA at the pillows from 22 to 6 h | Dosing machine: 55 dBA target; no night setting found in its code, and it may start at any hour | Wakes people | Feed in the daytime only, by switching outlets or its feed pump. Garden, controls |

## Rules and small gaps

| No. | Side one | Side two | Suggested fix, owner |
| --- | --- | --- | --- |
| **M-17** | SAF-13: coil water used or drained within 24 hours | Feed tank takes about 33 hours to turn over at 18.1 L/day, longer in dry air | Drain on a timer or keep less in the tank. Water |
| **M-18** | Brief: nutrient water 18 to 22 °C | No design cools, heats or measures it | Name an owner. Garden, with climate |
| **M-19** | Water, Travel: all pumps off | Controls: a garden pump runs on the road (PROVISIONAL) | Say which pump, from which supply, with how much water on board. Garden |
| **M-03** | Climate: 15 L/s of fresh air in every mode, 7.5 with one fan stopped | Electrical: 15 W "on low" for both fans, with no flow stated. The shared fan budget is 42 W, for all fans | Confirm that 15 W gives 15 L/s. Climate |
| **M-21** | DEC-023: four water zones | `water/system.yaml` and `water/parts.yaml`: five zone valves | Correct one. Water |

## Known already, being settled elsewhere

Shared numbers of revision 11 against the reports: waste tank 120 L in the shared file, 100 L in the water report; usable battery 25.6 against 24.1 kWh, climate and power weights, five or six roof panels. Frost heating 1.4 or up to 4.0 kWh/day.

## What this list does not prove

- The dosing results come from that project's **simulator**. The machine was never built. Three loops of 43 L and 2 m² are our assumption.
- The flush pump's 157 W is a hand sum with 25% efficiency; no pump is chosen.
- Checked by a separate reviewer, 13 findings, all acted on. The corrections were tested, not reviewed again.
- M-26 to M-28 were added later from the first tests and the control thread's answers.
- The connection to the brief's 18 to 22 °C can be checked only against the brief, which is not public.
- Controls are quoted from working notes. Their report may already answer some of these.
- Only connections were compared. Errors that both sides share are not found this way.
