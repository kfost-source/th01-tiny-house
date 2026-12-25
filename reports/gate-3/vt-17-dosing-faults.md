# What a fault in the dosing machine can do (VT-17)

2026-12-25. SIMULATED with the dosing machine's own program and simulator, both unchanged (version 3.11.0), and with our level unit and its valves. That machine was never built and nothing here is measured. Code: `sim/interfaces/dosing_faults.cpp`, results: `sim/interfaces/dosing_faults.csv`.

**Result: on paper the plants come to little harm in three days from any single fault, as long as nobody keeps pressing OK.** At most 0.3 L of too sour water reached a loop of 21 to 43 L, no loop moved more than 0.6 in pH, and strength rose by 9% at most (13% if both salt probes read wrong as well). **VT-17 is still not passed,** for three reasons:

1. **There is no hardware limit for each dose.** SAF-15 asks for one. The machine's own pump timer allows twelve times a normal dose in one run.
2. **Some mix-ups give no alarm at all,** above all plant food packs A and C swapped.
3. **Drinking water staying clean is shown by drawing only.** No dye test.

## The four faults of the brief

59 faults (51 single, 8 pairs) and one run without a fault, each begun in 3 water types and 3 moments, 3 days long: 1,080 runs with the ones where a person presses OK.

| Fault | What the machine does | What reaches the plants |
| --- | --- | --- |
| **Overdose:** a stock or acid pump gives 1.25 to 2 times too much | Throws the batch away, alarm after 1 to 25 hours. A little too much (1.1 times) is not seen | At most 5% too strong |
| **Stuck on:** a pump runs on | Main pumps: cut after 160 to 217 s by the timer; alarm within a quarter of an hour. **The two fine pumps have no timer** | Fine acid pump: **0.25 L of sour water** before the outlet stop shuts. pH up pump: **no alarm,** loop climbs from 5.8 to 6.4 in three days |
| **Swapped bottle or pack** | Most are called out at the next batch | **Packs A and C swapped, or one of them in both tanks: no alarm.** Same strength, wrong salts, plants fail over weeks. Acid in the pH up bottle: 0.3 L of sour water, then alarm |
| **Empty bottle** | Stops and says so. The two 1 L bottles are only counted, not weighed | If somebody confirms a full bottle that is empty: 0.3 L of sour water, then alarm |

**Two faults at once.** When slime blocks the cell that holds both outlet probes, the program and the outlet stop are blind together. Then 0.9 L (acid pump stuck) to 1.8 L (pH up empty) of sour water get through.

**The person who presses OK is the worst fault.** In these runs somebody presses OK ten minutes after each stop and mends nothing. Up to 2.6 L of sour water then reach a loop with one fault, 14 L with two, and loops end nearly empty or with almost plain water. The fine acid pump alone sends the **whole litre of acid** into the waste tank.

## Acid by hand sum

1 N acid that brings a loop from pH 5.8 to 4.0, which hurts roots: 9 mL in 43 L, 4 mL in 21 L (CALCULATED). **So a day limit in litres of water can never protect a loop from acid.** Only the outlet stop does that, and a bottle of 1 L is all that can ever go in.

## A hardware limit for each day

| | **A. Timer relay on feed pump P-501** (food study) | B. Litre counter |
| --- | --- | --- |
| How | Counts 22 minutes of pump time, then cuts the pump by wire, about 110 L. No program | Water meter with pulses, counter with a contact, contactor. No program |
| Starts again | By itself at midnight | By hand only |
| Normal day | 45 L in these runs, 67 L at most, 95 L with one measurement: not touched | The same |
| Weight, price | In the food study's plan already | About 1.9 kg, about 290 USD. Counter [Kübler BVa 15](https://uk.rs-online.com/web/p/counters/2021425), meter [DAE MJ-50a](https://daecontrol.com/product/dae-mj-50a-lead-free-potable-water-meter-1-2-npt-couplings-pulse-outputgallon/) SOURCED, the rest ASSUMED |
| Weak point | Counts minutes, not litres; its clock or contact can fail unseen | More parts; somebody must reset it |

**Recommended: A, already planned, together with the wired waste tank switch.** What it does, with a person pressing OK:

| Most water to the drain in one day | No limit | 110 L relay | Relay and waste tank switch |
| --- | --- | --- | --- |
| Fine acid pump stuck on | **1,265 L** | 110 L | 95 L |
| Acid pump gives double | 1,178 L | 110 L | 68 L |
| Stock pump A gives double | 157 L | 111 L | 71 L |

**It limits water, not chemicals.** With the relay the whole litre of acid still went out. The only true limit on acid is the bottle: **never more than 1 L of 1 N aboard the machine.**

**A limit for each dose cannot be added from outside.** The pumps sit inside a machine that stays as it is. Proposed, as a wish to that project: a small measuring cup for each liquid that must empty before it fills again, or a relay timer of 20 s on the two fine pumps. Until then SAF-15 stays partly met.

## Does drinking water stay separate?

**Through the pipes, yes on paper:** seven things must fail together (open drop at the machine, its overflow and inlet valve, feed line, the feed tank's overflow, valve XV-104 or its switch, and lost pressure). No dosing fault brings that closer. **By hand, no:** one jug filled at the machine's wand, or one hose on the wrong thread, is enough. See the [failure analysis](garden-failure-analysis.md).

## What has to sit outside the machine

| Protection | Against | State |
| --- | --- | --- |
| Timer relay and waste tank switch, both by wire | Days of thrown-away batches | Planned |
| 1 L of 1 N acid at most, no other strength in the house | All acid faults | Rule, to be written on the box |
| **pH and salt probe in each loop, with its own alarm** | pH up pump, blocked outlet cell, acid in the wrong bottle | **New** |
| **No feeding permit after the second stop in 24 hours,** until somebody has named the cause | The OK presser | **New,** for controls |
| Shaped filler openings tried in real, one tank refilled at a time, a letter on each pack | Packs A and C swapped | **New,** never built |
| Different couplings on nutrient and drinking hoses | Mix-up by hand | **New,** for water |
| "No chlorine" label at the toilet too | Acid in the waste tank | **New** |

## What this does not show

- Real sensors, slime, leaks and worn tubes. Plants here do not change the pH.
- Three days only. Slow faults, such as wrong salts, take weeks.
- The simulator sees strength, not which salt it is.
- What a machine does when its computer itself fails; the late and lost deliveries were run in VT-17's first part.

**Status: VT-17 run on paper, not passed.** PT-09, the test with plain water and dye, comes next, before any acid is aboard.
