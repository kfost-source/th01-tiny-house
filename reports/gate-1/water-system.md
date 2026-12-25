# Concept water system

**Question (brief 4.5, SYS-006, SYS-009):** how does water get in, get warm, get used, get out and stay safe, and what would bigger tanks buy?
**Answer:** a small 12 or 24 V pressure system, a 15 L electric heater held at 60 °C, plain holding tanks, and **an open drop through air wherever drinking water meets anything else**. The parts count is 165 kg, against 156 in the shared line and 7 in small rows beside it. A shower that reuses its own water for one person is planned as a module, but **it stays locked off until germ tests pass**; the short shower works from day one on the same water. **Keep 200 L of drinking water, 2.8 days, with a waste tank in a 120 L outline.** The next size, 300 L, gives 4.2 days for 28 kg on the road and 128 kg parked. The toilet is a plain gravity one, fed from an open cup. **Hot water needs about 2.2 kWh/day instead of the 0.9 budgeted.** SIMULATED and CALCULATED from many ASSUMED inputs. Everything is still to be built, bought and measured, and a plumber and a water specialist must review it. Decision: [DEC-023](../../decisions/DEC-023.md).

**Three things the brief asks are unmet or not shown yet:** draining the whole house in one action, flushing every tap by itself, and finding any leak within 60 seconds.

**Added after the reviews, [below](#added-after-the-reviews):** a hot valve that opens only after 60 °C, protection of the heater against running empty or bursting, a second shut-off valve, a pressure tank for the flush, a larger waste tank, and open rims where garden water could come close to drinking water.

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
- **Still to be shown:** the pump sheet names no drinking-water listing. Find one that has it, or another pump.

## Drinking water

Fill port, 25 mm open drop, 200 L tank, main valve, pump, meter, 5 µm filter, ultraviolet light, taps. Shore water only ever fills the tank.

**Ultraviolet:** two small LED units side by side ([AquiSense Micro 12C](https://www.venditalia.com/restricted-assets/digital-profiles/01_ATTACHMENTS/VEN26/Datasheet-PAQ-Micro-v-16-69e139711ad6b.pdf.pdf), 0.16 kg and up to 14 W each). Each reaches a dose of 40 mJ/cm² up to 3.75 L/min, so the pair does up to 7.5 L/min if the flow splits evenly. They light only while water flows. A flow limiter holds 7 L/min, and a lamp fault must shut the main valve, so buy the version that reports its own light. A single lamp ([VIQUA S2Q](https://www.servapure.com/Viqua-S2Q-P12VDC-12-Volt-UV-System-2-GPM_p_8921.html), 2.2 kg) does 40 only up to 6 L/min and would burn 0.4 kWh/day if left on. **The LED units are certified for materials and strength only, not for killing germs.** So: fill from drinking-water sources only, clean the tank before use and twice a year, test the water. **Chlorine and the dosing machine's acid also meet in the waste tank.** So **no chlorine is kept aboard** (HZ-09). The tank is to be cleaned with peroxide that is listed for drinking water, kept apart from the acid. Its dose and effect are **unproven**. If a germ test fails, a service brings chlorine for one day and the acid leaves the house meanwhile.

## The shower

| | Fresh water, two people | Electricity | Weight | Score |
| --- | --- | --- | --- | --- |
| Ordinary shower, 35 L each | 70 L/day | 1.8 kWh/day | 0 | Out: the tank lasts 1.8 days |
| **Short shower, 12 L each** at 5 L/min, or 3.5 L/min with a fine head | 24 L/day | 0.6 kWh/day | 0 | **Built first.** 2.4 to 3.4 minutes. Best on weight, power, cleaning and safety |
| **Own water around again, 12 L each** | 24 L/day | 1.1 kWh/day | about 10 kg | **Module for later.** 8 minutes at 8 L/min. Better only in comfort |

Both use the same water. The loop is there because the brief asks for a long recirculating shower, and because comfort matters in daily life. Its weight stays in the count and its place in the floor plan. It is switched on only after tests.

How the loop runs: the fixed fresh head gives 8 L. A pump lifts it from the pan through a hair screen, fine filter, ultraviolet light and a small heater to the hand shower. The last 4 L are fresh again, to rinse. Then the pump stops, the dump valve opens and the loop drains from its lowest point.

- **Reheating:** the water cools 2 to 5 °C on its way down (ASSUMED), so the loop needs 1.1 to 2.8 kW, about **1.7 kW**. Do not run it together with the tank heater.
- **Burns:** 1.7 kW warms 8 L/min by 3 °C but 2 L/min by 12 °C, for example behind a clogged screen. So the heater needs a flow switch and its own cut-out at 45 °C that a person must reset, both without software.
- **Next person:** water stays behind in filter, light, heater and hose. How much is still unknown. Until the loop drains fully and tests are clean, the promise "nobody showers in someone else's water" is **still to be shown**.
- **Cleaning:** drain, dry, and a weekly cleaner without chlorine, rinsed out with fresh water. An earlier idea, running the loop at 65 °C, is dropped: the light unit allows 45 °C, and hot water could reach the hand shower.
- **Pump:** 8 L/min at about 1.3 bar, near 70 W. The drinking pump type gives only 6.5 there. A [commercial loop shower](https://www.xylem.com/en-uk/making-waves/commercial-buildings/sustainable-flow-loop-shower-recirculates-water-with-xylems-flojet-pump/) uses 12 L/min and 15 to 25 L a shower, so **our 12 L is ambitious**.
- **Open:** soapy water blocks ultraviolet light, so the dose is unknown. The heater is mains-voltage near a wet person: earthed, on a ground-fault breaker, outside the wet area, checked by an electrician.

## Hot water

| | Result |
| --- | --- |
| **15 L electric tank at 60 °C** ([Bosch ES4](https://www.afsupply.com/pub/media/catalog/product/matridtech/bosch/brochure/WH27.pdf), sold with 1,440 W, 7.8 kg, up to 63 °C) | **Chosen as the type.** A second shower straight after runs a little short: 1.9 in a row, 1.6 with cold water just filled in. Used with 750 W, which one battery half can carry, it reheats in 59 to 73 minutes; the maker's consent to that element is open. A model that reaches 70 °C would be better, because 63 leaves no room for thermostat error |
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

**Scalding:** the shower gets a pressure or thermostatic shower valve (type ASSE 1016) with a stop at 43 °C (49 before; see [below](#hot-water-that-cannot-burn-anyone-saf-18)). The 2021 plumbing code [does not accept a mixer further back in the pipe](https://www.iccsafe.org/wp-content/uploads/2021_SigChanges_IPC_412.3.pdf). Sinks get mixers of type ASSE 1070. All mixers have check valves, so hot and cold cannot cross. Many mixers need more pressure than the 1.0 to 1.8 bar here: **the lowest working pressure and flow are a condition for choosing one.**

**Legionella:** the [CDC](https://www.cdc.gov/control-legionella/php/toolkit/potable-water-systems-module.html) asks for storage above 60 °C, hot pipes above 49 °C, cold water below 25 °C, and weekly flushing. So the tank stays at 60 °C or a little more. After 3 days without use the screen asks for 0.5 L of hot water at each outlet. The brief wants that flush to be automatic; hand-operated taps cannot do it, so **this is unmet** except by draining the pipes in Away mode. If the drinking tank stays above 25 °C for a day, as with cooling lost in summer, the screen says so and the tank is to be emptied.

## Used water

| | Saves | Weight on the road | Verdict |
| --- | --- | --- | --- |
| **Holding tanks, short or looped showers** | 46 L/day against ordinary showers | none | **Chosen** |
| Small treatment plant for toilet and cleaning | 5 L/day, 0.2 days per fill | about 25 kg, or 108 kg per day gained | Bigger tanks give a day for 16 kg |
| Filtered shower water to the toilet | 8 L/day, 0.4 days | 2 to 3 kg | Later, and worth more since the gravity toilet. The plumbing code asks for [treatment to NSF 350](https://www.iccsafe.org/wp-content/uploads/2018_ipc_ess_p135-36.pdf) |

A capped port stays on the grey tank. Untreated greywater may be kept for reuse only [24 hours](https://19january2025snapshot.epa.gov/waterreuse/summary-floridas-water-reuse-guideline-or-regulation-onsite-non-potable-water-reuse), so the 120 L tank is a holding tank, vented above the roof and rinsed when emptied. Every inlet to the grey and waste tanks except the toilet has a dry trap against gas. Kitchen and toilet go to the waste tank. Drains use [dry traps](https://cdn.shopify.com/s/files/1/0398/5411/2925/files/HepvO-US-RV-Plumbing-Applications-June-2021.pdf), which hold no water that could freeze or slosh out. In humid months the coils catch more than the plants drink. That surplus runs outdoors, as from any air conditioner. Into the waste tank it would cut the stay to about 2.6 days (Atlanta, July). The rules for it are UNREAD.

## The toilet

Changed after the first version: a gravity toilet straight above the waste tank instead of a vacuum toilet. It saves about 21 kg by the weight study, **19 kg after the flush pump below**. The [Dometic 300/310/320 manual](https://cdn.shopify.com/s/files/1/1216/0450/files/Dometic_300_310_320_RV_Toilet_Owners_Manual.pdf) was read:

- **Supply:** 30 to 100 psi (2.1 to 6.9 bar), 11.4 to 18.9 L/min recommended, 9.5 at least. **Our pipes give 5.7 L/min at 2 bar, so it cannot hang on them.**
- **So:** the 3 L flush cup stays, filled through an open drop, with its own flush pump: class [Shurflo Aqua King II Premium 4.0](https://www.pentair.com/en-us/products/residential/water-supply-disposal/marine/shurflo-aqua-king-ii-premium-fresh-water-pumps.html), 24 V, 5 A at most, 3.6 kg (its 12 V twin). No flow table at 2.1 bar was found, and a smaller pump of the family loses 43% there. So an 8 L pressure tank does the work: 2.6 L between 3.6 and 2.1 bar, 14 seconds at 11.4 L/min. That keeps the rule that no pipe joins drinking water and toilet. The toilet's vacuum breaker is **not** an open drop and is not counted as one; the drop is at the cup, with an overflow into a pan. Without power, flush with a jug of 1 to 2 L.
- **Water per flush:** the manual gives **no litres**. It says 1 to 2 seconds for liquids, and for solids until the bowl is clean. At the recommended flow that is 0.2 to 0.6 L for the short one. With 10 short ones of 0.4 L and 2 long ones of 2 L, two people use **8 L/day (ASSUMED, 6 to 14 possible)** against 3 in the shared numbers.
- **Effect:** the old 80 L waste tank would be full after 2.4 days. The new one lasts 3.0, so drinking water is the limit again: 2.8 days, 2.6 with the vent open.
- **The tank as it can be built:** 5 mm wall, 14 kg, 30 mm of insulation inside the outline, 112 L. The floor falls 2% to the valve, which costs 8 L more. 104 L are left, 99 at the 95% stop.
- **Emptying:** 3 in full-way valve at the low end, inside the heated box. The pipe passes under the frame rail and ends about 300 mm above the road (the trailer work confirms). A rinse nozzle at the far end has its own vacuum breaker. **Whether a tank only 185 mm deep empties without clogging must be tried** with a clear tank and test solids. Waste first, then grey. Old nutrient water goes in just before.
- **Before towing it is emptied.** Forgotten full it holds 99 kg, about 5,259 kg for the house. The sway study counted 80 kg there.
- **Frost:** at -30 °C the tank loses about 100 W and reaches 0 °C in 3 to 4 hours without its heater.
- **Place:** it may only drop straight into a tank below it. The tank's vent must be clear.
- **Smell:** a little water on the flap keeps the gas out. If the flap leaks or dries, in frost or storage, gas comes in, so the lid, the seal and the gas alarm matter.
- **Overfull:** the 95% stop blocks the flush pump. Nothing stops urine, so the alarm must come well before, at 80%.

## What bigger tanks buy

| Drinking / grey / waste, L | Days, garden closed / vented | Road, tanks empty as planned | Road, drinking tank full | Parked: extra | Parked, every tank full | Filling at 10 L/min |
| --- | --- | --- | --- | --- | --- | --- |
| 200 / 120 / 80 (before) | 2.4 / 2.4 | 5,160 kg, 9.0% | 5,330 kg | 0 | 5,660 kg | 20 min |
| 200 / 120 / 100 | 2.8 / 2.6 | +3 kg, 8.9% | 5,333 kg | +3 kg | 5,683 kg | 20 min |
| **200 / 120 / 120** | 2.8 / 2.6 | +6 kg, 8.9% | 5,336 kg | +6 kg | 5,706 kg | 20 min |
| 260 / 150 / 120 | 3.6 / 3.4 | +17 kg, 8.7% | 5,407 kg | +77 kg | 5,807 kg | 26 min |
| **300 / 175 / 140** | 4.2 / 3.9 | +28 kg, 8.5% | 5,458 kg | +128 kg | 5,903 kg | 30 min |
| 400 / 230 / 180 | 5.4 / 5.2 | +52 kg, 8.1% | 5,582 kg | +252 kg | 6,122 kg | 40 min |
| 500 / 285 / 225 | 6.8 / 6.5 | +78 kg, 7.6% | 5,708 kg | +378 kg | 6,348 kg | 50 min |

CALCULATED on the likely gooseneck weight of 5,160 kg (DEC-020), which includes 30 L of drinking and 25 L of garden water. The cap is 5,670 kg, 10% margin is 5,103 kg. **The house already misses the 10% margin by 57 kg**, so any added water makes that worse. A full 200 L drinking tank on the road stays under the cap with 6% left; a full 500 L tank goes over it. Every extra day needs 136 L of tanks, because used water needs room too, and about 17 kg on the road. The waste sizes are outlines; the usable part is smaller, as above. The 19 kg saved by the toilet are not taken off here. "Parked: extra" compares full drinking tanks. "Every tank full" cannot come from one fill, but it can happen after a refill without emptying, so jacks and frame must carry it.

- **Recommendation:** build 200 / 120 / 120 and ask the floor plan to leave room for 300 / 175 / 140. The 28 kg should be spent only after the house is back inside its 10% margin.
- **Old nutrient water** was in no sum before. At 20 L a week (ASSUMED), thrown out and replaced, it costs 0.1 days. With the toilet's 5 L/day and the dosing machine's 4.2 L/day of rinsing (1.0 before), 200 L gives 2.8 days here and 3.3 in the moisture report.
- **Two kinds of refill:** the table assumes the garden's water comes back. In dry air with the vent open it is the right-hand figure.

## Frost

| Without any heat | Air at -5 °C | Air at -18 °C |
| --- | --- | --- |
| A 9 mm pipe reaches 0 °C after | 21 minutes | 9 minutes |
| The same from 3 °C, when a frost valve opens | 6 minutes | 2 minutes |
| The full 200 L tank reaches 0 °C after | 21 hours | 9 hours |

CALCULATED for bare parts that start at 18 °C in air that is suddenly this cold, so it is the harsh side. **Pipes, not tanks, are the weak point.**

- **Lived in:** all drinking pipes run inside the insulated shell. The two tanks under the floor have heated covers (already counted).
- **Power lost, drinking side:** valves that need no power open near 3 °C ([Truma FrostControl](https://manualslib.fr/manual/14193/Truma-Frostcontrol.html?page=12) type). For the water to run out, the design now has: air inlets at the high points, the pipe valve at the lowest point, a frost valve with air inlet on the hot branches behind the hot valve, a separate heater drain **below** the heater, and zone valves that stand open without power. The frost valves must sit at the coldest spot. The tank has its own valve, so it keeps its water until the tank itself gets cold. The heater stays blocked until it is full again.
- **Power lost, everything else:** shower pan, flush cup, feed tank, garden tanks and the two tanks under the floor have **no protection**. They must be emptied by hand. The emergency card must say so. The short pipes from the three mixers to their taps empty only when somebody opens the taps. `water/check_system.py` follows every drinking pipe to a frost valve with all valves as they stand without power.
- **Empty house:** drain it before leaving whenever frost is forecast and there is no shore power. If the backup heater stops in an empty house, the drinking side empties itself. Filter housings, lamps, flush pump and its tank, toilet valve, garden pumps and the dosing machine would be lost.

| Draining before leaving, one person | Minutes (ASSUMED) |
| --- | --- |
| 1. Grey and waste tank at a sewer point, rinse | 10 |
| 2. Water heater off, open the drain handles of tank, pipes and heater. They run by themselves | 1 |
| 3. Open kitchen, basin and shower, hot and cold | 1 |
| 4. Stop the dosing machine, let it and the three garden tanks run out | 5 |
| 5. Toilet: flush until its cup and pressure tank are empty, block the flap open | 2 |
| 6. Open the small drains of filters, lamps and the four pumps | 4 |
| 7. Shower pan: pump out, wipe dry | 2 |
| 8. Close nothing. Look at every outlet: it must have stopped running | 2 |
| **Sum** | **27, and the tank needs 3 to 5 of them beside the rest** |

A small drain cock at the low point of each filter, lamp and pump costs about 0.5 kg for ten (ASSUMED) and is added, so that these parts are saved too. Whether the dosing machine empties fully is for its own thread. The plants are lost. **27 minutes is far over the 10 that SAF-22 allows for all water:** steps 2 to 7 take about 15. Unmet.
- **Stored for winter:** one handle for tank, pipe and heater drains is planned, still to be drawn. The tank alone needs 3 to 5 minutes through a 25 or 19 mm valve. The other tanks are emptied at a sewer first. **The brief's "drain fully in one action" is unmet.**
- **Still to be shown:** that pump, filters, light units and mixers empty fully. This needs a test with real parts.
- **On the road in frost:** pipes and heater empty, 30 L in the tank inside. Drained water turns to ice, so it leaves away from the steps.

## Leaks and shutoff (SYS-009)

| Leak | Found by | Shut after, if found | Water spilled |
| --- | --- | --- | --- |
| 0.5 L/min, all taps shut | Meter shows flow while no tap switch is open | 30 s; 55 s if the quick valve sticks, 90 in hard frost | 0.3 L, plus what drains from the pipes |
| Burst pipe, all taps shut | The same, 5 s | 5 s | about 3 L, plus the same |
| The same, quick valve stuck open | The same | 30 s, 65 in hard frost | 8 L, 16 in hard frost |
| The same, main valve stuck open | The same | 5 s | 3 L |
| The same, both stuck | A person | until the hand valve is shut | 13 L a minute |
| Burst between pump and quick valve | The same | 30 s | 8 L |
| Wet floor sensor | Relay without software | under 1 s after it gets wet | depends on the place |
| Any size, while a tap runs | Floor sensor that shuts both valves by relay | under 1 s after it gets wet | depends on the place |
| 0.5 L/min behind the pressure tank, power lost | Both valves shut by themselves | 5 s; 193 s if the quick valve sticks | under 0.1 L, plus what drains from the pipes |
| The drinking tank, its fittings, or the joint before the main valve | Pan with sensor under the tank; hand valve right at the tank | **cannot be shut off by itself** | **up to 200 L** |

The times are a sum of timers, three 10-second readings and the makers' valve times, not a test. **SYS-009 is still to be shown.** It depends on switches at every tap, added after the review, because a meter alone cannot tell a small leak from a dripping tap.

- **Without power** the pressure tank would feed a small leak for 193 seconds. The second valve sits behind that tank. The piece between both valves has its own frost drain.
- **Two ways to stop:** the main valve shuts and the pump stops, each on its own.
- **Hot side:** the heater's zone valve cuts off all hot water.
- **Two valves:** a spring valve at the tank that shuts without power in up to 25 seconds, 60 in hard frost, and a quick solenoid valve behind the pump and pressure tank, 38 to 150 ms. The quick one needs 0.55 bar, so it cannot sit at the tank. It may make the pipes hammer. Sources: the parts list.
- **Meter:** must read from 0.3 to 8 L/min. An ultrasonic one covers [0.06 to 20](https://www.burkert.com/en/type/8081); its drinking-water approval is still unknown.
- **Drains and nutrient loops:** no pressure, so only sensors in drip pans find a leak. 0.5 L/min lowers the garden tanks by about 1 mm in a minute.
- **By hand:** the main valve and each zone have a lever that works with the computer off (SYS-007). Only a person resets a leak.
- **Pans drain outdoors,** away from the battery and power bay (HZ-23). The pan under the 200 L tank gets a 50 mm drain. It takes 1.3 L/s with 60 mm of water in the pan; a torn 25 mm fitting lets out 0.9 (CALCULATED). A wider crack is not covered.

## Keeping nutrients and dirt out of drinking water

1. Drinking water drops at least 25 mm through open air into the garden's feed tank, the flush cup, the pan and the sinks. That is the [usual rule](https://floridadep.gov/water/source-drinking-water/content/cross-connection-control-and-backflow-prevention-program): twice the pipe bore, never under 25 mm.
2. Behind it the garden has its own pump. The dosing machine then has a second open tank of its own.
3. The fresh shower head is fixed and has no hose, so it cannot hang in the used water. Kitchen and basin taps end 25 mm above the rim too, and a pull-out kitchen spray is not allowed.
4. Caught coil water, filtered and lit, goes only to the garden, never to a tap (HZ-21).
5. Overflows end in the open, larger than the inlet. A blocked overflow is the way an air gap fails, so each gets a level switch that shuts the inlet. The flush cup and the garden's feed tank have a top-up valve each.
6. Pipes in different colors and with connectors that do not fit each other. A conductivity sensor behind the filter shuts the main valve if nutrients ever get in.

| One fault | What happens | What still protects |
| --- | --- | --- |
| Overflow of the feed tank blocked, coils still adding water | Level rises to the open rim and spills, 25 mm below the inlet | Spill pan with its own drain outdoors; a sensor there shuts the top-up valve |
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
| Away | Main valve shut, for 2 days at most without a top-up; after that one metered top-up of 10 L a day. After 3 days, or if frost threatens, drain. The garden feed keeps running from its 25 L tank |
| Energy saver | One heating a day with its 60 minutes at 60 °C, showers after it, loop shower off |
| Strict | Hot water off, valves opened only to draw water |
| Winter | As Home, frost covers on |
| Maintenance | One zone shut by hand, the rest works |
| Emergency | Main valve shut, all pumps stop, heaters off. The tank can still be tapped by hand at its drain for drinking |

**If a tank reaches 95%:** grey shuts shower and basin; waste shuts kitchen, toilet and the dosing machine's cleaning. A button still gives 1 L of drinking water.

## Added after the reviews

**Hot water and germs.** One rule for heater, shower lamp and controls. A valve at the heater's outlet, shut without power, stops every hot tap. Two probes watch the tank, one low and one at the outlet. When the colder one stays below 55 °C for more than 2 hours, the valve shuts, and it opens again only after both have shown 60 °C for 60 minutes (SAF-12). With the heater off, 55 °C comes after about 2.7 hours and the valve shuts 2 hours later, so the saver mode has to do it every day. **The heater must be able to go above 60:** at a setting of 60 the colder probe may never show 60 for an hour, and nobody would get hot water. Set 65, in a heater that reaches 70. The Isotemp's own limit still has to be read. A normal second shower does not. The probes must agree within 5 °C. While the tank is above 50 °C and the heater is off, both must fall by at least half of what was measured when the house was first set up, so that a stuck probe is noticed. The 2 hours and 60 minutes are for a water specialist to confirm.

**The heater must not burn dry or burst.**

| Fault | Protection |
| --- | --- |
| Tank empty after a frost drain | Pressure switch and level probe, each with its own relay in series. A person resets them after a hot tap has run steady |
| Thermostat stuck | Cut-out on the element, reset by hand |
| Zone valve or second valve shut while it heats | Its own 5 L vessel, let down to 1.2 bar: 3.0 bar, limit 3.5. End switch on the zone valve cuts the power |
| All of these fail | The heater's own temperature and pressure valve, which stays, and the 4 bar valve. Each has a drain one can see |

**Dosing machine and waste tank.** After a power cut the machine drains 16 to 33 L (SIMULATED in its own project). A level switch at 95% of the waste tank cuts the garden's feed pump by wire, then only 0.9 L drains. A batch starts only if it fits: 29 L only while the tank holds less than 66 L, after about 2.0 days. When it is fuller, batches get smaller.

**Garden feed.** One batch a day empties the feed tank; water older than 24 hours drains by timer. The dosing machine wants a steady mix, so tap water is held near 45%. That can cost up to 4 L/day. With the damper open it cannot be held.

**Power.** `water/loads-water-climate.csv` lists watts, start, battery half and hours for each part. Most are ASSUMED. Pump, lamps and valves of the drinking side are on one half, so only that half can stop the taps.

**Drinking water in summer.** SAF-12 wants 25 °C or less in the tank. With the rooms held at 27 °C the tank gets there too, so in a Phoenix summer the rule would ask for 200 L to be thrown out every day, and nobody would obey. **Unmet.** Proposal: foam around the tank and a little cold air from the room unit past it. With 20 mm of foam it takes about 6 W to hold 24 °C in a 27 °C room (CALCULATED, 1.5 m²). Where that air comes from is open.

**Parts that can be bought** (parts list, provisional): frost valve Truma, so the pump's own switch must be 2.8 bar or less as well as ours; the flows above stay as they are. Mixing valve Caleffi 521342A, steady only above 2 L/min: the basin gets a tap that is either on or off, with a 2.2 L/min limiter, so that no thin stream exists. Heater of the Isotemp 750 W, 115 V type, 2.6 kg heavier than the one first counted.

## Hot water that cannot burn anyone (SAF-18)

The safety study [tap-temperature.md](../gate-3/tap-temperature.md) found that today's design fails: 60 °C water stands behind mixers that can stick, and it runs on for 15 seconds after the cold water stops. Its sums were checked by hand: 1.2 L from the heater's vessel at 4.8 L/min is 15 s, and a 49 °C setting plus 2 K of drift is 51. Both hold.

| Way | Highest at the tap after one fault | What speaks against it |
| --- | --- | --- |
| Mixers at 43 °C, one more at 45 °C for the whole hot side | 48 °C, **if** it shuts as hoped | The maker promises to shut only when hot water is 10 K warmer. Pipes at 45 °C can never be flushed hot |
| Scald guard at each tap, trips at 47 °C | 60 °C for up to 5 s, then a trickle | Children burn in 1 s at 60 °C |
| Only a lower mixer setting | 60 °C if the mixer sticks | Does not help |
| Hand-reset cut-out at 80 °C | 80 °C | Needed anyway, solves only the worst case |
| **Water over 49 °C never leaves the heater** | **49 °C** | No hot water for about 8 hours each night. SAF-12 must change |

**In the design for now, provisional: the first one,** with the cut-out, a check valve at the heater's cold inlet and tap mixers at 43 °C. SAF-18 stays **unmet**. The plumbing work (DEC-041) now owns this.

**Only a question for a water specialist, not in the design: the last one.** It would work like this:

- **By day the heater works at 46 °C.** The hot valve XV-105 is spring-shut. A thermal switch on the heater's outlet, without software, lets it open only below 49 °C, its own error included. So whatever sticks behind it, no hotter water is there.
- **Once a night, 60 °C for 60 minutes with the valve shut.** Heating takes 17 minutes, the hour, then 6 to 8 hours to cool below 49 °C. All together 7 to 9 hours (`sim/water/scald.py`, CALCULATED). Taps give only cold water then.
- **Showers:** 12 L at 40 °C take 10 L of 46 °C water; the heater gives 12 (80% usable, ASSUMED). If the tank mixes fully, the last part of a shower gets cool. The second person waits about half an hour.
- **Also needed:** mixers at 43 °C, cut-out at 80 °C with a hand reset, a check valve at the heater's cold inlet with the heater's vessel and relief valve on the heater's side.

| One thing fails | At the tap |
| --- | --- |
| Thermostat stuck on | Switch shuts the hot valve at 49 °C; cut-out at 80 |
| Mixer stuck on hot, or cold water lost | 46 °C, at most 49 |
| Hot valve or switch stuck open, at night | 60 °C reaches sound mixers: 45 °C. A warm pipe behind a shut valve gives a message |
| Check valve at the heater leaks | Up to 49 °C by day. **At night, together with a lost cold supply, 60 °C: two faults** |

**The open question is germs.** 46 °C is close to the temperatures they grow at, and SAF-12 shuts hot water when the tank is below 55 °C for 2 hours. The nightly hour is meant to make up for that. **Only a water specialist can accept it.** We found no source that does. Both rules, SAF-12 and SAF-18, stay as they are until then. No loop shower heater in either case.

## A broken growing loop (up to 41 L)

- **The garden floor holds it all.** A tray of about 2.2 by 2.3 m (ASSUMED) with 45 L stands 9 mm deep on a level house, 19 mm at the low side with 0.5° of tilt and 27 mm with 1° (CALCULATED). Towards one corner it is more. **So a 50 mm rim all round.** It works without power, in frost, and with a full waste tank. 45 kg of water on the floor.
- **One floor drain with a hand valve, normally shut, and a dry trap** leads to the waste tank. A person opens it after looking at the level. The tank stops at 99 L and holds 104, so when it is nearly full only 5 L go in; the rest is pumped out at a sewer point. Nothing goes to the ground by itself.
- **Overflow pipes of the loops end in the open above this tray,** not in the waste tank. Then no tank gas can come back through them, and no waste can rise into a growing loop. One trap instead of three.
- **A wet strip in the tray cuts P-501 and the refill valve of the 25 L feed tank** by the same relay. That valve shuts without power.

## Acid eye rinse with a full waste tank

One rinse is 22.5 L and is never cut off. Above 90% the waste tank has about 10 L of room.

| Way | Works with a full tank, no power, in frost | What speaks against it |
| --- | --- | --- |
| Stop everything else at 81 L, so that a rinse always fits | Yes, if the sensor is right | Tank full after 2.4 days instead of 3 |
| Overflow to the ground outside | Freezes; needs a heated flap | Waste on the ground. Only as a last resort |
| **Rinse runs into the garden tray, not into the waste tank** | **Yes** | 22.5 kg of water on the floor until someone opens the drain |

- **Chosen, provisional: the tray.** The rinse stands above it. 22.5 L alone is 13 mm deep, 19 at 1° of tilt. Together with a broken loop, 63.5 L, 32 mm at 1° along a side and 39 towards a corner: under a 50 mm rim (CALCULATED).
- **Standing in it:** on a raised grate, 50 mm high and not slippery, so feet stay above the water. A splash of 5 mL of 30% acid in 22.5 L gives about pH 2.8, like fruit juice. A broken bottle is another matter: the locked bay has its own tray, and nobody steps into that one.
- **Batches:** the dosing machine starts one only if all of it fits below the 90% stop.
- **Nothing may come up in the shower or toilet:** the waste tank's vent and overflow lie below the toilet and kitchen drain. The shower goes to the grey tank and has no link to it. The height is to be shown in the drawing of the house.

## Cleaning agent and the garden's acid (SAF-15)

- **No chlorine aboard, also not for a day.** The tank is cleaned with a peroxide product that is listed for drinking water, at the strength on its label. Still to be chosen, and not tested here.
- **Peroxide and strong sulfuric acid must not meet either:** strong solutions of the two react violently. Buy only the weak household strength, 3% or less, and never a concentrate.
- **Different places:** peroxide in a tray under the kitchen sink, acid in the locked bay of the dosing machine. Different cap colours. The person who cleans the tank does not open the bay that day.
- **Different drains:** the acid tray has no drain at all; a spill is taken up with a kit. Water from tank cleaning leaves through the drinking tank's own drain, outdoors, never through the waste tank, which gets the dosing machine's rinse water.
- A chemical safety specialist must confirm this.

## Proposed changes for others

| For | Proposal |
| --- | --- |
| Shared numbers | `hot_water` 0.9 to 2.2 kWh/day, 1.7 until the loop shower is used. Loop heater 1.7 kW peak, never with the tank heater. New: old nutrient water 20 L a week. `toilet` 3 to 8 L/day. Waste tank 80 to 120 L in outline, 104 usable. Water parts counted 165 kg, plus 11 for forgotten parts: 176 |
| Requirements | SYS-009 can be met only for pipes under pressure with taps shut. That needs tap switches. Say so, and ask for drip pans with sensors elsewhere |
| Floor plan | Room for 300 L of drinking water. Heater within 5 m of pipe to each outlet, better 3 m. Fall of 1 in 50 to one low point. The feed tank rim and the fill inlet must be visible. Hand levers within reach |
| Chassis | Frame and jacks for every tank full |
| Dosing machine bay | Feed at 5 L/min comes from the garden's own pump, not from the house line |
| New hazards to number | Mains heater in the shower loop; germs in reused shower water; scalding from the loop at low flow; heater switched on empty after a frost drain; heated water with no room to expand; 200 L from a cracked tank; ice under the house after a frost drain; root films dry out when a leak stops a nutrient loop |

## Checked and not checked

- A separate reviewer found 13 faults, none of them a path for other water into drinking water. The worst: a hot cleaning run that could scald, frost drains without air inlets and above the heater, a leak rule that could not tell a leak from a tap, and no room for heated water to expand. All were fixed in the design or are stated here. A second reviewer checked the toilet and the waste tank: the tank was too small, the vacuum breaker was drawn as an open drop, and the flush pump could not do the job. All three are changed. A third one looked at the whole again: hot pipes that could not drain in frost, a hot water rule weaker than SAF-12, and a drinking tank too warm in summer. The first two are changed, the third is open. A fourth look found that the frost check passed pipes without a drain or air inlet, no drain between tank and pump, and 2 L forgotten in the burst sum. Changed.
- **Handed to the plumbing work:** missing drains and air inlets, the heater's drain valve, scalding (SAF-18).
- **New and open:** the heater drain now has to open by itself in frost. The Truma valve is made for 2.8 bar and cold water; the heater reaches 3.0 bar and 65 °C. Another valve is needed. Heights, filters and lamps are still not looked at by the frost check.
- **Unproven, most important first:** cleanness of the shower loop, whether everything empties before frost, 12 L being enough, the heat drop in the shower, tank heat loss, pump and meter approvals, all pipe lengths, all weights but the heater, pump and LED units.
- NFPA 1192, the plumbing codes themselves and NSF 350 are UNREAD. The linked summaries were read, not the standards.

**Files:** `water/` (diagram, parts), `sim/water/` (inputs, model, results), `tests/test_water.py`. Run `python sim/water/water.py` and `python water/check_system.py`.
