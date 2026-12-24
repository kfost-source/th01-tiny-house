# Concept water system

**Question (brief 4.5, SYS-006, SYS-009):** how does water get in, get warm, get used, get out and stay safe, and what would bigger tanks buy?
**Answer:** a small 12 or 24 V pressure system, a 15 L electric heater at 60 °C, a shower that reuses its own water for one person at a time, plain holding tanks, and **an open drop through air wherever drinking water meets anything else**. The parts count fits inside the present 156 kg. **Keep 200 L of drinking water for now**, 3.3 days. The next size, 300 L, gives 5.0 days for 25 kg on the road and 125 kg parked. **Hot water needs about 1.8 to 2.2 kWh/day, not the 0.9 budgeted.** SIMULATED and CALCULATED from many ASSUMED inputs. Nothing is built, bought or measured, and a plumber and a water specialist must review it. Decision: [DEC-023](../../decisions/DEC-023.md).

Places and pipe routes are open until the new floor plan. Lengths come from floor plan B and were also run doubled.

![Water system diagram](../../water/diagram.png)

The drawing is made from `water/system.yaml`. `water/check_system.py` fails if any pipe joins drinking water to another kind of water. The test turns each such open-air drop into a pipe, one by one, and the check catches every one.

## Pump and pipes

| Outlets open | Pump | What comes out, wanted in brackets |
| --- | --- | --- |
| Kitchen | 5.8 L/min at 2.0 bar | 5.8 L/min (4) |
| Fresh shower head | 6.0 at 1.8 | 6.0 (5) |
| Basin and kitchen | 6.6 at 1.3 | 2.5 (2) and 4.1 (4) |
| Fresh shower head and kitchen | 7.1 at 1.1 | **3.6 (5) and 3.4 (4)** |
| Those and a tank topping up | 7.7 at 0.8 | **1.9 (5), 2.1 (4) and 3.7 (5)** |

SIMULATED in EPANET through WNTR 1.5.0 with the pump maker's own [flow table](https://180sails.com/wp-content/uploads/2024/05/94679QG.pdf) (Pentair Aqua King II, 1.9 kg, about 55 W here). A hand sum agrees within 8%. Doubling the pipe lengths changes the flows by 3% or less. **The pump is sold as 11.3 L/min, but gives only 5.7 at 2 bar.** So one outlet at a time is good, two are weak, and the controller holds top-ups while a tap runs.

- **Pipe:** 12 mm bore from tank to manifold, 9 mm to each outlet. Each hot branch holds 0.19 to 0.31 L, so warm water comes in under 10 seconds and little stands still.
- **Pressure:** 1.4 to 2.7 bar, because the frost valve allows a pump of 2.8 bar at most. A 2 L pressure tank gives 0.6 L before the pump starts, enough for a glass of water at night.
- **Not shown:** the pump sheet names no drinking-water listing. Find one that has it, or another pump.

## Drinking water

Fill port, 25 mm open drop, 200 L tank, main valve, pump, meter, 5 µm filter, ultraviolet light, taps. Shore water only ever fills the tank.

**Ultraviolet:** two small LED units side by side ([AquiSense Micro 12C](https://www.venditalia.com/restricted-assets/digital-profiles/01_ATTACHMENTS/VEN26/Datasheet-PAQ-Micro-v-16-69e139711ad6b.pdf.pdf), 0.16 kg and up to 14 W each). Each reaches a dose of 40 mJ/cm² up to 3.75 L/min, so the pair does up to 7.5 L/min if the flow splits evenly. They light only while water flows. A single lamp ([VIQUA S2Q](https://www.servapure.com/Viqua-S2Q-P12VDC-12-Volt-UV-System-2-GPM_p_8921.html), 2.2 kg) does 40 only up to 6 L/min and would burn 0.4 kWh/day if left on. **The LED units are certified for materials and strength only, not for killing germs.** So: fill from drinking-water sources only, clean the tank before use and twice a year, test the water. Cleaning with chlorine only when the dosing machine's acid is locked away (HZ-09).

## The shower

| | Fresh water, two people | Electricity, L of comfort | Weight | Verdict |
| --- | --- | --- | --- | --- |
| Ordinary shower, 35 L each | 70 L/day | 1.8 kWh/day, long | 0 | Tank lasts 1.9 days |
| Short shower, 12 L each at 5 L/min | 24 L/day | 0.6 kWh/day, 2.4 minutes | 0 | Works, no luxury. **Stays as the fallback** |
| **Own water around again, 12 L each** | 24 L/day | 1.1 kWh/day, 8 minutes at 8 L/min | about 10 kg | **Chosen** |

How it runs: the fixed fresh head gives 8 L. The pump then lifts it from the pan through a hair screen, fine filter, ultraviolet light and a small heater to the hand shower. The last 4 L are fresh again, to rinse. **Then everything is dumped.** The next person never gets it, and nothing is stored.

- **Reheating:** the water cools 2 to 5 °C on its way down (ASSUMED), so the loop needs 1.1 to 2.8 kW, about **1.7 kW**. That is as much electricity as warming the fresh water. Do not run it together with the 1.44 kW tank heater.
- **Loop pump:** 8 L/min at about 1.3 bar, near 70 W. The drinking pump type gives only 6.5 there, so a bigger one must be chosen. A [commercial loop shower](https://www.xylem.com/en-uk/making-waves/commercial-buildings/sustainable-flow-loop-shower-recirculates-water-with-xylems-flojet-pump/) uses 12 L/min and 15 to 25 L a shower, so **our 12 L is ambitious**.
- **Dirt sensor:** cloudy or salty water opens the dump valve. So does a power cut, or heat above 43 °C.
- **Open:** soapy water blocks ultraviolet light, so the dose in the loop is unknown. Pets, wounds, urine and hair dye do not belong in it. The heater is mains-voltage near a wet person: earthed, on a ground-fault breaker, outside the wet area, checked by an electrician.

## Hot water

| | Result |
| --- | --- |
| **15 L electric tank at 60 °C** ([Bosch ES4](https://www.afsupply.com/pub/media/catalog/product/matridtech/bosch/brochure/WH27.pdf), 1,440 W, 7.8 kg, up to 63 °C) | **Chosen.** 1.9 showers in a row, 1.6 with cold water just filled in. Reheats in 30 to 38 minutes |
| Heater without a tank | 5 L/min by 22 °C needs 7.7 kW. More than the inverter can give |
| Heat-pump heater | About a third of the electricity, but no small one is known to us and it is far heavier |
| Heat from the diesel backup heater | Only in deep cold, and it burns fuel |

| kWh/day | Water at 18 °C | Just filled, 8 °C |
| --- | --- | --- |
| Shower water, 24 L to 40 °C | 0.61 | 0.89 |
| Loop reheating, 3 °C drop | 0.45 | 0.45 |
| Warm sink water, 12 L to 38 °C | 0.28 | 0.42 |
| Heat lost by the tank, 35 W (ASSUMED), heated twice a day | 0.42 | 0.42 |
| **Sum** | **1.8** | **2.2** |

The shared number is 0.9. **I propose 1.8**, heated around noon and before showers, when the sun pays. In winter most of that heat stays in the house.

**Scalding:** the shower gets a pressure or thermostatic shower valve (type ASSE 1016) with a stop at 49 °C. The 2021 plumbing code [does not accept a mixer further back in the pipe](https://www.iccsafe.org/wp-content/uploads/2021_SigChanges_IPC_412.3.pdf). Sinks get mixers of type ASSE 1070.

**Legionella:** the [CDC](https://www.cdc.gov/control-legionella/php/toolkit/potable-water-systems-module.html) asks for storage above 60 °C, hot pipes above 49 °C, cold water below 25 °C, and weekly flushing. So the tank is heated above 60 °C daily, with 63 °C as the top of this heater's range. After 3 days without use each outlet is flushed hot, 0.5 L each. If the drinking tank stays above 25 °C for a day, as with cooling lost in summer, the screen says so and the tank is to be emptied. The empty shower loop is run at 65 °C once a week, with the door shut and nobody inside.

## Used water

| | Saves | Weight on the road | Verdict |
| --- | --- | --- | --- |
| **Holding tanks, reuse only inside the shower** | 46 L/day by the shower | none | **Chosen** |
| Small treatment plant for toilet and cleaning | 5 L/day, 0.3 days per fill | about 25 kg, or 84 kg per day gained | Bigger tanks give a day for 14 kg |
| Filtered shower water to the toilet | 3 L/day, 0.17 days | 2 to 3 kg | Later. The plumbing code asks for [treatment to NSF 350](https://www.iccsafe.org/wp-content/uploads/2018_ipc_ess_p135-36.pdf) |

A capped port stays on the grey tank. Untreated greywater may be kept for reuse only [24 hours](https://19january2025snapshot.epa.gov/waterreuse/summary-floridas-water-reuse-guideline-or-regulation-onsite-non-potable-water-reuse), so the 120 L tank is a holding tank, vented above the roof and rinsed when emptied. Kitchen and toilet go to the waste tank. Drains use [dry traps](https://cdn.shopify.com/s/files/1/0398/5411/2925/files/HepvO-US-RV-Plumbing-Applications-June-2021.pdf), which hold no water that could freeze or slosh out.

## What bigger tanks buy

| Drinking / grey / waste, L | Days, garden closed / vented | Road, tanks empty as planned | Road, drinking tank full | Parked: extra | Parked, every tank full | Filling at 10 L/min |
| --- | --- | --- | --- | --- | --- | --- |
| **200 / 120 / 80** | 3.3 / 3.0 | 5,007 kg, 11.7% | 5,177 kg | 0 | 5,507 kg | 20 min |
| 260 / 150 / 105 | 4.3 / 3.9 | +14 kg, 11.4% | 5,251 kg | +74 kg | 5,636 kg | 26 min |
| **300 / 175 / 120** | 5.0 / 4.6 | +25 kg, 11.3% | 5,302 kg | +125 kg | 5,727 kg | 30 min |
| 400 / 230 / 155 | 6.6 / 6.1 | +48 kg, 10.8% | 5,425 kg | +248 kg | 5,940 kg | 40 min |
| 500 / 285 / 190 | 8.3 / 7.6 | +72 kg, 10.4% | 5,549 kg | +372 kg | 6,154 kg | 50 min |

CALCULATED on the provisional gooseneck weight of 5,007 kg, which includes 30 L of drinking and 25 L of garden water. The cap is 5,670 kg, 10% margin is 5,103 kg. Every extra day needs 114 L of tanks, because used water needs room too, and about 14 kg on the road. "Parked: extra" compares full drinking tanks. "Every tank full" cannot come from one fill, but it can happen after a refill without emptying, so jacks and frame must carry it.

- **Recommendation:** build 200 / 120 / 80 and ask the floor plan to leave room for 300 / 175 / 120. About 95 kg is left for all systems together, and 25 of it should go to water only if nothing for safety needs it.
- **Old nutrient water** was in no sum before. At 20 L a week (ASSUMED) it takes the waste tank from 3.6 to 3.2 days, so **the waste tank then fills first**.
- **Two kinds of refill:** the table assumes the garden's water comes back. In dry air with the vent open it is the right-hand figure.

## Frost

| Without any heat | Air at -5 °C | Air at -18 °C |
| --- | --- | --- |
| A 9 mm pipe reaches 0 °C after | 21 minutes | 9 minutes |
| The full 200 L tank reaches 0 °C after | 21 hours | 9 hours |

CALCULATED for bare parts that start at 18 °C in air that is suddenly this cold, so it is the harsh side. **Pipes, not tanks, are the weak point.**

- **Lived in:** all drinking pipes run inside the insulated shell. The two tanks under the floor have heated covers (already counted).
- **Power lost:** two valves that need no power open near 3 °C ([Truma FrostControl](https://manualslib.fr/manual/14193/Truma-Frostcontrol.html?page=12) type). One empties the pipes and heater, about 17 L. The other empties the drinking tank. The main valve shuts without power, so the pipes empty first and the tank keeps its water until the tank itself gets cold. Water runs out away from the steps, because it will turn to ice.
- **Stored for winter:** one handle opens tank, pipe and heater drains and the air inlets together. 200 L runs out in 3 to 5 minutes through a 25 or 19 mm valve. The grey, waste and garden tanks must be emptied at a sewer first. **That is one action for the drinking side, not for the whole house as the brief asks.** Nobody has shown yet that the pumps, filters and LED units empty fully.
- **On the road in frost:** pipes and heater empty, 30 L in the tank inside.

## Leaks and shutoff (SYS-009)

| Leak | Found by | Shut after | Water spilled |
| --- | --- | --- | --- |
| 0.5 L/min, all taps shut | Meter shows flow, or pressure falls 0.1 to 0.2 bar in 10 seconds | 38 s | about 1 L |
| Burst pipe, 11.3 L/min | Meter and pressure, 5 s | 13 s | about 3 L |
| Any wet floor sensor | Relay without software | 8 s after it gets wet | depends on the place |

CALCULATED with an 8-second valve and three 10-second readings that agree. The limit is 60 s. **Not covered:** a small leak while a tap runs is seen only by a floor sensor or when the tap closes. Drains have no pressure, so only floor sensors find those leaks. The three nutrient loops are worse: 0.5 L/min lowers their tanks by about 1 mm in a minute. They need drip pans with a sensor at the lowest point.

- **Main valve:** closes by itself without power, at the tank. A motor valve that uses stored charge could not be confirmed, so take a spring type or test it.
- **Meter:** must read from 0.3 to 8 L/min. An ultrasonic one covers [0.06 to 20](https://www.burkert.com/en/type/8081); its drinking-water approval is not known.
- **By hand:** the main valve and each zone have a hand lever that works with the computer off (SYS-007). Only a person resets a leak.
- **Drip pans drain outdoors,** away from the battery and power bay (HZ-23).

## Keeping nutrients and dirt out of drinking water

1. Drinking water drops at least 25 mm through open air into the garden's feed tank, the flush cup, the pan and the sinks. That is the [usual rule](https://floridadep.gov/water/source-drinking-water/content/cross-connection-control-and-backflow-prevention-program): twice the pipe bore, never under 25 mm.
2. Behind it the garden has its own pump. The dosing machine then has a second open tank of its own.
3. The fresh shower head is fixed and has no hose, so it cannot hang in the used water. Kitchen and basin taps end 25 mm above the rim too, and a pull-out kitchen spray is not allowed.
4. Caught coil water, filtered and lit, goes only to the garden, never to a tap (HZ-21).
5. Overflows end in the open, larger than the inlet. A blocked overflow is the way an air gap fails, so each gets a level switch that shuts the inlet.
6. Pipes in different colors and with connectors that do not fit each other. A conductivity sensor behind the filter shuts the main valve if nutrients ever get in.

## What each mode does

| Mode | Water system |
| --- | --- |
| Travel | Main valve shut, pumps off, pipes and heater empty, 30 L in the tank |
| Arrival | Pressure test for 2 minutes before the zones open, then fill and heat. Filling takes 20 minutes, the whole time allowed by SYS-002, so it must run alongside |
| Home | All on |
| Away | Main valve shut. After 3 days, or if frost threatens, drain. The garden feed keeps running from its 25 L tank |
| Energy saver | Heater once a day, loop shower off, short shower stays |
| Winter | As Home, frost covers on |
| Maintenance | One zone shut by hand, the rest works |
| Emergency | Main valve shut, all pumps stop, heaters off. The tank can still be tapped by hand at its drain for drinking |

**If a tank reaches 95%:** grey shuts shower and basin; waste shuts kitchen, toilet and the dosing machine's cleaning. A button still gives 1 L of drinking water.

## Proposed changes for others

| For | Proposal |
| --- | --- |
| Shared numbers | `hot_water` 0.9 to 1.8 kWh/day. Loop heater 1.7 kW peak, never with the tank heater. New: old nutrient water 20 L a week. Tanks and weights stay |
| Requirements | SYS-009 can be met only for pipes under pressure with taps shut. Say so, and ask for drip pans with sensors elsewhere |
| Floor plan | Room for 300 L of drinking water. Heater within 5 m of pipe to each outlet, better 3 m. Fall of 1 in 50 to one low point. The feed tank rim and the fill inlet must be visible. Hand levers within reach |
| Chassis | Frame and jacks for every tank full |
| Dosing machine bay | Feed at 5 L/min comes from the garden's own pump, not from the house line |
| New hazards to number | Mains heater in the shower loop; germs in reused shower water; hot cleaning run of the loop with someone inside; ice under the house after a frost drain; root films dry out when a leak stops a nutrient loop |

## Checked and not checked

REVIEWLINE
- **Unproven, most important first:** cleanness of the shower loop, whether everything empties before frost, 12 L being enough, the heat drop in the shower, tank heat loss, pump and meter approvals, all pipe lengths, all weights but the heater, pump and LED units.
- NFPA 1192, the plumbing codes themselves and NSF 350 are UNREAD. The linked summaries were read, not the standards.

**Files:** `water/` (diagram, parts), `sim/water/` (inputs, model, results), `tests/test_water.py`. Run `python sim/water/water.py` and `python water/check_system.py`.
