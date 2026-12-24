# Concept water system

**Question (brief 4.5, SYS-006, SYS-009):** how does water get in, get warm, get used, get out and stay safe, and what would bigger tanks buy?
**Answer:** a small 12 or 24 V pressure system, a 15 L electric heater held at 60 °C, plain holding tanks, and **an open drop through air wherever drinking water meets anything else**. The parts count fits inside the present 156 kg. A shower that reuses its own water for one person is planned as a module, but **it stays locked off until germ tests pass**; the short shower works from day one on the same water. **Keep 200 L of drinking water, about 3 days.** The next size, 300 L, gives 4.7 days for 25 kg on the road and 125 kg parked. **Hot water needs about 2.2 kWh/day, not the 0.9 budgeted.** SIMULATED and CALCULATED from many ASSUMED inputs. Nothing is built, bought or measured, and a plumber and a water specialist must review it. Decision: [DEC-023](../../decisions/DEC-023.md).

**Three things the brief asks are not met or not shown yet:** draining the whole house in one action, flushing every tap by itself, and finding any leak within 60 seconds.

Places and pipe routes are open until the new floor plan. Lengths come from floor plan B and were also run doubled.

![Water system diagram](../../water/diagram.png)

The drawing is made from `water/system.yaml`. `water/check_system.py` fails if any pipe joins drinking water to another kind of water. The test turns each such open-air drop into a pipe, one by one, and the check catches every one. That checks the drawing only, not a blocked overflow or a stuck valve; those are in the failure table below.

## Pump and pipes

| Outlets open | Pump | What comes out, wanted in brackets |
| --- | --- | --- |
| Kitchen | 5.8 L/min at 2.0 bar | 5.8 L/min (4) |
| Fresh shower head | 6.0 at 1.8 | 6.0 (5) |
| Basin and kitchen | 6.6 at 1.3 | 2.5 (2) and 4.1 (4) |
| Fresh shower head and kitchen | 7.1 at 1.1 | **3.6 (5) and 3.4 (4)** |
| Those and a tank topping up | 7.7 at 0.8 | **1.9 (5), 2.1 (4) and 3.7 (5)** |

SIMULATED in EPANET through WNTR 1.5.0 with the pump maker's own [flow table](https://180sails.com/wp-content/uploads/2024/05/94679QG.pdf) (Pentair Aqua King II, 1.9 kg, about 55 W here). A hand sum agrees within 8%. Doubling the pipe lengths changes the flows by 3% or less. **The pump is sold as 11.3 L/min, but gives only 5.7 at 2 bar.** So one outlet at a time is good, two are weak, and the controller holds top-ups while a tap runs. The last row can then not happen.

- **Pipe:** 12 mm bore from tank to manifold, 9 mm to each outlet. Each hot branch holds 0.19 to 0.31 L, so warm water comes in under 10 seconds and little stands still.
- **Pressure:** 1.4 to 2.7 bar, because the frost valve allows a pump of 2.8 bar and a system of 4.5 bar at most. A 5 L pressure tank gives 1.6 L before the pump starts, so a glass of water at night is silent.
- **Room to expand:** heating 15 L makes 0.25 L more water. The 5 L tank takes it with a rise to 3.0 bar. A relief valve opens at 4 bar, with its own visible drain. The heater's own valve, set for a 10 bar tank, is far too high for the frost valve.
- **Left out of the model:** the hot path through the heater, and a dirty filter.
- **Not shown:** the pump sheet names no drinking-water listing. Find one that has it, or another pump.

## Drinking water

Fill port, 25 mm open drop, 200 L tank, main valve, pump, meter, 5 µm filter, ultraviolet light, taps. Shore water only ever fills the tank.

**Ultraviolet:** two small LED units side by side ([AquiSense Micro 12C](https://www.venditalia.com/restricted-assets/digital-profiles/01_ATTACHMENTS/VEN26/Datasheet-PAQ-Micro-v-16-69e139711ad6b.pdf.pdf), 0.16 kg and up to 14 W each). Each reaches a dose of 40 mJ/cm² up to 3.75 L/min, so the pair does up to 7.5 L/min if the flow splits evenly. They light only while water flows. A flow limiter holds 7 L/min, and a lamp fault must shut the main valve, so buy the version that reports its own light. A single lamp ([VIQUA S2Q](https://www.servapure.com/Viqua-S2Q-P12VDC-12-Volt-UV-System-2-GPM_p_8921.html), 2.2 kg) does 40 only up to 6 L/min and would burn 0.4 kWh/day if left on. **The LED units are certified for materials and strength only, not for killing germs.** So: fill from drinking-water sources only, clean the tank before use and twice a year, test the water. **Chlorine and the dosing machine's acid also meet in the waste tank.** So clean with chlorine only after that tank has been emptied and rinsed and the acid is locked away (HZ-09).

## The shower

| | Fresh water, two people | Electricity | Weight | Score |
| --- | --- | --- | --- | --- |
| Ordinary shower, 35 L each | 70 L/day | 1.8 kWh/day | 0 | Out: the tank lasts 1.8 days |
| **Short shower, 12 L each** at 5 L/min, or 3.5 L/min with a fine head | 24 L/day | 0.6 kWh/day | 0 | **Built first.** 2.4 to 3.4 minutes. Best on weight, power, cleaning and safety |
| **Own water around again, 12 L each** | 24 L/day | 1.1 kWh/day | about 10 kg | **Module for later.** 8 minutes at 8 L/min. Better only in comfort |

Both use the same water. The loop is there because the brief asks for a long recirculating shower, and because comfort matters in daily life. Its weight stays in the count and its place in the floor plan. It is switched on only after tests.

How the loop runs: the fixed fresh head gives 8 L. A pump lifts it from the pan through a hair screen, fine filter, ultraviolet light and a small heater to the hand shower. The last 4 L are fresh again, to rinse. Then the pump stops, the dump valve opens and the loop drains from its lowest point.

- **Reheating:** the water cools 2 to 5 °C on its way down (ASSUMED), so the loop needs 1.1 to 2.8 kW, about **1.7 kW**. Do not run it together with the 1.44 kW tank heater.
- **Burns:** 1.7 kW warms 8 L/min by 3 °C but 2 L/min by 12 °C, for example behind a clogged screen. So the heater needs a flow switch and its own cut-out at 45 °C that a person must reset, both without software.
- **Next person:** water stays behind in filter, light, heater and hose. How much is not known. Until the loop drains fully and tests are clean, the promise "nobody showers in someone else's water" is **not shown**.
- **Cleaning:** drain, dry, and a weekly cleaner without chlorine, rinsed out with fresh water. An earlier idea, running the loop at 65 °C, is dropped: the light unit allows 45 °C, and hot water could reach the hand shower.
- **Pump:** 8 L/min at about 1.3 bar, near 70 W. The drinking pump type gives only 6.5 there. A [commercial loop shower](https://www.xylem.com/en-uk/making-waves/commercial-buildings/sustainable-flow-loop-shower-recirculates-water-with-xylems-flojet-pump/) uses 12 L/min and 15 to 25 L a shower, so **our 12 L is ambitious**.
- **Open:** soapy water blocks ultraviolet light, so the dose is unknown. The heater is mains-voltage near a wet person: earthed, on a ground-fault breaker, outside the wet area, checked by an electrician.

## Hot water

| | Result |
| --- | --- |
| **15 L electric tank at 60 °C** ([Bosch ES4](https://www.afsupply.com/pub/media/catalog/product/matridtech/bosch/brochure/WH27.pdf), 1,440 W, 7.8 kg, up to 63 °C) | **Chosen as the type.** A second shower straight after runs a little short: 1.9 in a row, 1.6 with cold water just filled in. Reheats in 30 to 38 minutes. A model that reaches 70 °C would be better, because 63 leaves no room for thermostat error |
| Heater without a tank | 5 L/min by 22 °C needs 7.7 kW. More than the inverter can give |
| Heat-pump heater | About a third of the electricity, but no small one is known to us and it is far heavier |
| Heat from the diesel backup heater | Only in deep cold, and it burns fuel |

| kWh/day | Water at 18 °C | Just filled, 8 °C |
| --- | --- | --- |
| Shower water, 24 L to 40 °C | 0.61 | 0.89 |
| Loop reheating, 3 °C drop | 0.45 | 0.45 |
| Warm sink water, 12 L to 38 °C | 0.28 | 0.42 |
| Heat lost by the tank held at 60 °C, 35 W (ASSUMED) | 0.84 | 0.84 |
| **Sum** | **2.2** | **2.6** |
| Without the loop shower | 1.7 | 2.2 |

The shared number is 0.9. **I propose 2.2.** Switching the heater off between uses would save some, but the tank would fall to 50 °C in 6 hours and 42 °C in 12, in the range where Legionella grows. A better-insulated tank is the right way to save. In winter most of this heat stays in the house.

**Scalding:** the shower gets a pressure or thermostatic shower valve (type ASSE 1016) with a stop at 49 °C. The 2021 plumbing code [does not accept a mixer further back in the pipe](https://www.iccsafe.org/wp-content/uploads/2021_SigChanges_IPC_412.3.pdf). Sinks get mixers of type ASSE 1070. All mixers have check valves, so hot and cold cannot cross. Many mixers need more pressure than the 1.0 to 1.8 bar here: **the lowest working pressure and flow are a condition for choosing one.**

**Legionella:** the [CDC](https://www.cdc.gov/control-legionella/php/toolkit/potable-water-systems-module.html) asks for storage above 60 °C, hot pipes above 49 °C, cold water below 25 °C, and weekly flushing. So the tank stays at 60 °C or a little more. After 3 days without use the screen asks for 0.5 L of hot water at each outlet. The brief wants that flush to be automatic; hand-operated taps cannot do it, so **this is not met** except by draining the pipes in Away mode. If the drinking tank stays above 25 °C for a day, as with cooling lost in summer, the screen says so and the tank is to be emptied.

## Used water

| | Saves | Weight on the road | Verdict |
| --- | --- | --- | --- |
| **Holding tanks, short or looped showers** | 46 L/day against ordinary showers | none | **Chosen** |
| Small treatment plant for toilet and cleaning | 5 L/day, 0.3 days per fill | about 25 kg, or 90 kg per day gained | Bigger tanks give a day for 15 kg |
| Filtered shower water to the toilet | 3 L/day, 0.17 days | 2 to 3 kg | Later. The plumbing code asks for [treatment to NSF 350](https://www.iccsafe.org/wp-content/uploads/2018_ipc_ess_p135-36.pdf) |

A capped port stays on the grey tank. Untreated greywater may be kept for reuse only [24 hours](https://19january2025snapshot.epa.gov/waterreuse/summary-floridas-water-reuse-guideline-or-regulation-onsite-non-potable-water-reuse), so the 120 L tank is a holding tank, vented above the roof and rinsed when emptied. Every inlet to the grey and waste tanks has a dry trap against gas. Kitchen and toilet go to the waste tank. Drains use [dry traps](https://cdn.shopify.com/s/files/1/0398/5411/2925/files/HepvO-US-RV-Plumbing-Applications-June-2021.pdf), which hold no water that could freeze or slosh out. In humid months the coils catch more than the plants drink. That surplus runs outdoors, as from any air conditioner. Into the waste tank it would cut the stay to 2.7 days (Atlanta, July). The rules for it are UNREAD.

## What bigger tanks buy

| Drinking / grey / waste, L | Days, garden closed / vented | Road, tanks empty as planned | Road, drinking tank full | Parked: extra | Parked, every tank full | Filling at 10 L/min |
| --- | --- | --- | --- | --- | --- | --- |
| **200 / 120 / 80** | 3.2 / 2.9 | 5,160 kg, 9.0% | 5,330 kg | 0 | 5,660 kg | 20 min |
| 260 / 150 / 105 | 4.1 / 3.8 | +14 kg, 8.7% | 5,404 kg | +74 kg | 5,789 kg | 26 min |
| **300 / 175 / 120** | 4.7 / 4.4 | +25 kg, 8.6% | 5,455 kg | +125 kg | 5,880 kg | 30 min |
| 400 / 230 / 155 | 6.2 / 5.8 | +48 kg, 8.1% | 5,578 kg | +248 kg | 6,093 kg | 40 min |
| 500 / 285 / 190 | 7.6 / 7.3 | +72 kg, 7.7% | 5,702 kg | +372 kg | 6,307 kg | 50 min |

CALCULATED on the likely gooseneck weight of 5,160 kg (DEC-020), which includes 30 L of drinking and 25 L of garden water. The cap is 5,670 kg, 10% margin is 5,103 kg. **The house already misses the 10% margin by 57 kg**, so any added water makes that worse. A full 200 L drinking tank on the road stays under the cap with 6% left; a full 500 L tank goes over it. Every extra day needs 120 L of tanks, because used water needs room too, and about 15 kg on the road. "Parked: extra" compares full drinking tanks. "Every tank full" cannot come from one fill, but it can happen after a refill without emptying, so jacks and frame must carry it.

- **Recommendation:** build 200 / 120 / 80 and ask the floor plan to leave room for 300 / 175 / 120. The 25 kg should be spent only after the house is back inside its 10% margin.
- **Old nutrient water** was in no sum before. At 20 L a week (ASSUMED), thrown out and replaced, it costs 0.15 days. That is why 200 L gives 3.2 days here and 3.3 in the moisture report.
- **Two kinds of refill:** the table assumes the garden's water comes back. In dry air with the vent open it is the right-hand figure.

## Frost

| Without any heat | Air at -5 °C | Air at -18 °C |
| --- | --- | --- |
| A 9 mm pipe reaches 0 °C after | 21 minutes | 9 minutes |
| The same from 3 °C, when a frost valve opens | 6 minutes | 2 minutes |
| The full 200 L tank reaches 0 °C after | 21 hours | 9 hours |

CALCULATED for bare parts that start at 18 °C in air that is suddenly this cold, so it is the harsh side. **Pipes, not tanks, are the weak point.**

- **Lived in:** all drinking pipes run inside the insulated shell. The two tanks under the floor have heated covers (already counted).
- **Power lost, drinking side:** valves that need no power open near 3 °C ([Truma FrostControl](https://manualslib.fr/manual/14193/Truma-Frostcontrol.html?page=12) type). For the water to run out, the design now has: air inlets at the high points, the pipe valve at the lowest point, a separate heater drain **below** the heater, and zone valves that stand open without power. The frost valves must sit at the coldest spot. The tank has its own valve, so it keeps its water until the tank itself gets cold. The heater stays blocked until it is full again.
- **Power lost, everything else:** shower pan, flush cup, feed tank, garden tanks and the two tanks under the floor have **no protection**. They must be emptied by hand. The emergency card must say so.
- **Stored for winter:** one handle for tank, pipe and heater drains is planned, not drawn. The tank alone needs 3 to 5 minutes through a 25 or 19 mm valve. The other tanks are emptied at a sewer first. **The brief's "drain fully in one action" is not met.**
- **Not shown:** that pump, filters, light units and mixers empty fully. This needs a test with real parts.
- **On the road in frost:** pipes and heater empty, 30 L in the tank inside. Drained water turns to ice, so it leaves away from the steps.

## Leaks and shutoff (SYS-009)

| Leak | Found by | Shut after, if found | Water spilled |
| --- | --- | --- | --- |
| 0.5 L/min, all taps shut | Meter shows flow while no tap switch is open | 38 s | about 2 L, plus what drains from the pipes |
| Burst pipe, all taps shut | The same, 5 s | 13 s | about 4 L, plus the same |
| Wet floor sensor | Relay without software | 8 s after it gets wet | depends on the place |
| Any size, while a tap runs | Floor sensor, or a limit on time and litres per use | not known | not known |
| The drinking tank, its fittings, or the joint before the main valve | Pan with sensor under the tank; hand valve right at the tank | **cannot be shut off by itself** | **up to 200 L** |

The times are a sum of timers, three 10-second readings and an 8-second valve, not a test. **SYS-009 is not shown.** It depends on switches at every tap, added after the review, because a meter alone cannot tell a small leak from a dripping tap.

- **Two ways to stop:** the main valve shuts and the pump stops, each on its own.
- **Hot side:** the heater's zone valve cuts off all hot water.
- **Main valve:** closes without power. A motor valve that uses stored charge could not be confirmed, so take a spring type or test it.
- **Meter:** must read from 0.3 to 8 L/min. An ultrasonic one covers [0.06 to 20](https://www.burkert.com/en/type/8081); its drinking-water approval is not known.
- **Drains and nutrient loops:** no pressure, so only sensors in drip pans find a leak. 0.5 L/min lowers the garden tanks by about 1 mm in a minute.
- **By hand:** the main valve and each zone have a lever that works with the computer off (SYS-007). Only a person resets a leak.
- **Pans drain outdoors,** away from the battery and power bay (HZ-23). The pan under a 200 L tank needs a drain that keeps up with a cracked tank.

## Keeping nutrients and dirt out of drinking water

1. Drinking water drops at least 25 mm through open air into the garden's feed tank, the flush cup, the pan and the sinks. That is the [usual rule](https://floridadep.gov/water/source-drinking-water/content/cross-connection-control-and-backflow-prevention-program): twice the pipe bore, never under 25 mm.
2. Behind it the garden has its own pump. The dosing machine then has a second open tank of its own.
3. The fresh shower head is fixed and has no hose, so it cannot hang in the used water. Kitchen and basin taps end 25 mm above the rim too, and a pull-out kitchen spray is not allowed.
4. Caught coil water, filtered and lit, goes only to the garden, never to a tap (HZ-21).
5. Overflows end in the open, larger than the inlet. A blocked overflow is the way an air gap fails, so each gets a level switch that shuts the inlet. The flush cup and the garden's feed tank have a top-up valve each.
6. Pipes in different colors and with connectors that do not fit each other. A conductivity sensor behind the filter shuts the main valve if nutrients ever get in.

| One fault | What happens | What still protects |
| --- | --- | --- |
| Overflow of the feed tank blocked | Level rises toward the inlet | Level switch shuts the top-up valve. Main valve on the salt sensor |
| Top-up valve stuck open | Feed tank overflows | Overflow larger than the inlet, then the pan sensor |
| Power lost with a tap open | Suction in the pipes as they drain | Open drops at every outlet; air inlets |
| Pan drain blocked, loop pump on | Pan fills | Fresh head fixed 1.9 m above the pan; level switch stops the water |
| Grey or waste tank full | Water comes up in the lowest drain | Level at 95% shuts the zones; dry traps |
| Shore hose lies in dirty water, mains pressure drops | Suction in the hose | Open drop at the fill inlet |
| Light unit fails | Untreated water | Its own light sensor shuts the main valve |

No single fault in this list puts other water into drinking water, **as long as the overflows and level switches work**. That is a table made at a desk, not a test.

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
| Shared numbers | `hot_water` 0.9 to 2.2 kWh/day, 1.7 until the loop shower is used. Loop heater 1.7 kW peak, never with the tank heater. New: old nutrient water 20 L a week. Tanks and weights stay |
| Requirements | SYS-009 can be met only for pipes under pressure with taps shut. That needs tap switches. Say so, and ask for drip pans with sensors elsewhere |
| Floor plan | Room for 300 L of drinking water. Heater within 5 m of pipe to each outlet, better 3 m. Fall of 1 in 50 to one low point. The feed tank rim and the fill inlet must be visible. Hand levers within reach |
| Chassis | Frame and jacks for every tank full |
| Dosing machine bay | Feed at 5 L/min comes from the garden's own pump, not from the house line |
| New hazards to number | Mains heater in the shower loop; germs in reused shower water; scalding from the loop at low flow; heater switched on empty after a frost drain; heated water with no room to expand; 200 L from a cracked tank; ice under the house after a frost drain; root films dry out when a leak stops a nutrient loop |

## Checked and not checked

- A separate reviewer found 13 faults, none of them a path for other water into drinking water. The worst: a hot cleaning run that could scald, frost drains without air inlets and above the heater, a leak rule that could not tell a leak from a tap, and no room for heated water to expand. All were fixed in the design or are stated here. The changes were not reviewed again.
- **Unproven, most important first:** cleanness of the shower loop, whether everything empties before frost, 12 L being enough, the heat drop in the shower, tank heat loss, pump and meter approvals, all pipe lengths, all weights but the heater, pump and LED units.
- NFPA 1192, the plumbing codes themselves and NSF 350 are UNREAD. The linked summaries were read, not the standards.

**Files:** `water/` (diagram, parts), `sim/water/` (inputs, model, results), `tests/test_water.py`. Run `python sim/water/water.py` and `python water/check_system.py`.
