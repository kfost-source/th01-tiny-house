# What a fault in the dosing machine can do (VT-17)

2026-12-25, corrected after two separate reviews. SIMULATED with the dosing machine's own program and simulator, both unchanged (version 3.11.0), and with our level unit and its valves. That machine is still to be built and nothing here is measured. Code: `sim/interfaces/dosing_faults.cpp`, results: `sim/interfaces/dosing_faults.csv` and, for harder water, `dosing_faults_hard.csv`.

**Result: VT-17 is not passed.** On paper the plants come to little harm in three days from any of the 57 single faults tried, in water up to 1.5 meq/L of alkalinity (a measure of how much acid it takes), as long as nobody keeps pressing OK. At most 0.3 L of too sour water reached a loop of 21 to 43 L, no loop moved more than 0.6 in pH, and strength rose by 9% at most (13% if both salt probes read wrong as well). **In harder water 14 to 16 L of slightly too sour water (pH 4.90) get through when all pH probes, or the outlet probe alone, read 0.3 too high,** and at 3.0 meq/L the machine delivers nothing at all.

"Too sour" means below pH 4.95 at the machine's outlet, in water with plant food in it.

## Why it is not passed, and what would fix it

| # | Reason | Fix |
| --- | --- | --- |
| 1 | No hardware limit on acid for each dose or each day, as SAF-15 asks; the pump timer allows twelve doses in one run, the day relay limits water only | A measuring cup for each liquid inside the machine: a wish to that project, not possible from outside. Until then 1 L is all that is aboard |
| 2 | **The main acid pump with a shorted driver empties the whole 1 L in about 17 minutes, with nobody near.** The machine calls out at once but cannot stop it | The house cuts the machine's power on the alarm "Acid is leaving the bottle" **and keeps it off until somebody has closed the acid and taken the bottle out.** The signal for it is still to come (interface sheet ICD-01) |
| 3 | **The same pack in tank A and tank C: no alarm,** wrong salts, plants fail over weeks | Letter and shape on pack and filler, one tank refilled at a time; fillers tried in real |
| 4 | pH probes set or aged wrong: sour water in harder water, late alarm or only a warning | Look at all three in two test liquids of a second make, see below |
| 5 | Hard water stops the garden, two times in three without the machine's own alarm | Test strip at each outside fill; above 2.5 meq/L mix with rain or coil water (2.5 is chosen; nothing between 2.5 and 3.0 was run) |
| 6 | pH up pump stuck at its fastest: no alarm, loop climbs by 0.6 in three days | pH probe in each loop with its own alarm |
| 7 | Drinking water staying clean is shown by drawing only; for caught water three things in the feed tank are enough | Dye test PT-09, and the open point M-27 of the feed tank closed |

**Also still open in SAF-15, not part of these runs:** eye rinse, lock, vent, road test of the machine. No acid aboard until they are shown.

## The four faults of the brief

65 faults (57 single, 8 pairs) and one run without a fault, each begun in 3 water types and 3 moments, 3 days long: 1,188 runs with the ones where a person presses OK. Twenty-one of the faults and the run without one again at 2.0, 2.5 and 3.0 meq/L: 396 runs. "Alarm in" counts the nine runs of a fault without a helper.

| Fault | What the machine does | Alarm in | What reaches the plants |
| --- | --- | --- | --- |
| **Overdose:** stock pump A gives 2 times | Throws the batch away | 9 of 9 | Nothing |
| Pump A gives 1.25 times | The same, up to 25 hours late | 5 of 9 | At most 5% too strong |
| Acid pump gives 1.25 or 2 times | Stops, or puts it right with less | 6 of 9 | Nothing harmful |
| All stocks 1.1 times too strong | Often not seen | 6 of 9 | At most 5% too strong |
| All stocks 1.2 times too strong, both salt probes 15% low | Mostly not seen | **2 of 9** | 13% too strong |
| **Stuck on:** a main pump, its order wrong | Timer cuts it after 160 to 217 s | 9 of 9 | Nothing; EC pump 9% too strong |
| **Main acid pump, driver shorted** | **The timer cannot help. 1 L is gone in 17 minutes** | 9 of 9 | Nothing in these runs; **where the acid goes is still to be simulated** |
| Fine acid pump, driver shorted | Outlet stop shuts; no timer on this pump | 9 of 9 | 0.25 L of sour water |
| pH up pump at its fastest | Nothing | **0 of 9** | Loop climbs from 5.8 to 6.4 in three days |
| **Pump does still to be run:** stock or main acid pump | Stops | 9 of 9 | Nothing |
| pH up pump does still to be run | Outlet stop shuts, in soft water | 6 of 9 | 0.31 L of sour water |
| EC pump or fine acid pump does still to be run | Nothing | **0 of 9** | Nothing harmful |
| **Swapped:** pack B for A or C, or the reverse | Calls it out at the next batch | 9 of 9 | Nothing |
| **Same pack in tanks A and C** | Nothing | **0 of 9** | **Same strength, wrong salts, plants fail over weeks** |
| Packs A and C each in the other tank | Nothing | 0 of 9 | No harm seen: equal amounts of both are dosed, so the mix stays the same |
| Acid in the pH up bottle | Outlet stop shuts, then alarm | 9 of 9 | 0.3 L. **With an OK presser a loop falls by 1.8, to about pH 4** |
| Acid of 2 N for 1 N | Often puts it right with less | 4 of 9 | Nothing harmful |
| pH up of double strength | Nothing | 0 of 9 | Loop up by 0.3 |
| **Empty bottle** | Stops and says so. The two 1 L bottles are only counted, still to be weighed | 9 of 9 | If somebody confirms a full pH up bottle that is empty: 0.3 L of sour water |
| **All pH probes 0.3 too high** | Doses too much acid | 6 of 9 | Up to 1.5 meq/L nothing below 4.95; harder water: see below |
| All pH probes 0.3 too low | Stops at the first batch or delivery | see table | Nothing; the loops run dry in 1 to 3 days if nobody comes |

**Two faults at once.** When slime blocks the cell that holds both outlet probes, the program and the outlet stop are blind together. Then 0.9 L (acid pump stuck) to 1.8 L (pH up empty) of sour water get through.

**The person who presses OK is the worst fault.** In these runs somebody presses OK ten minutes after each stop and mends nothing. Up to 2.6 L of sour water then reach a loop with one fault, 14 L with two, **24 L in harder water with all pH probes wrong,** and loops end nearly empty or with almost plain water. The fine acid pump then also sends the whole litre of acid into the waste tank.

## When pH probes read wrong

Two probes look at the blend, one at the outlet. The machine compares them with each other and with its own sum, and stops a batch that is more than 0.3 off. Simulated, litres below pH 4.95 in the worst of three starts, nobody pressing OK:

| Alkalinity, meq/L | No fault | All three 0.3 high | All three 0.25 high | All three 0.1 high | Only the two in the blend 0.3 high | **Only the outlet probe 0.3 high** |
| --- | --- | --- | --- | --- | --- | --- |
| 0.1 to 1.5 | 0 | 0 | 0 | 0 | 0 | 0, no alarm |
| 2.0 | 0 | **14,** alarm after up to 48 h | 0 | 0 | 0 | 0, warning after a day |
| 2.5 | 0 | **16,** alarm after up to 24 h | 4.7, warning after 1 to 2 days | 0 | 0 | **16, warning after a day, and it goes on delivering** |
| 3.0 | Delivers nothing | the same | the same | the same | the same | the same |

- **It is only just too sour:** pH 4.90 at the lowest (reviewer's run). The table of results stops counting at 4.95.
- **0.3 is the edge of what the machine notices.** A little less passes more quietly.
- **An even error of 0.3 needs a common cause:** both test liquids wrong the same way, or slime or age on all probes. One wrong liquid alone gives at most about 0.2 at pH 5.2, because the machine refuses worse ones at calibration (CALCULATED by the reviewer).
- The loops fell by 0.15 at most. The simulator assumes that the sour part, dissolved gas, leaves at once. If none left, a loop would reach about pH 5.3 (reviewer's run). So the harm in three days is small; what is bad is that nobody is told for a day or two.

**Five independent checks compared:**

| Check | Does it catch it? | Cost, work |
| --- | --- | --- |
| **A. Look with a second make: hold all three probes in fresh liquid of pH 4 and of pH 7, after every calibration and once a week.** More than 0.1 off the label or off each other: no feeding | **Yes, before the first feeding after a calibration, else within a week.** An error of 0.1 did no harm. Both liquids are needed: a wrong pH 7 liquid shows no error at pH 4 | About $80 a year in sachets, 15 minutes a week (ASSUMED) |
| B. Only set the outlet probe with another make than the other two | **Half.** It catches a bad liquid at the blend probes, but if the outlet's own liquid is the bad one, 16 L pass | About $30 |
| C. Limit on acid for each day | **No.** With the fault the machine used 113 to 184 mL in three days, without it 147 to 185 | Counter, contactor |
| D. pH probe in the loop | **No.** The loop moves by 0.15 at most. It is still needed for reason 6 | Planned |
| E. Colour drops in a cup of outlet water | Only gross errors; 0.3 is hard to see (ASSUMED) | About $10 |

**Chosen: A.** It leaves the machine as it is. It needs a rule: two makes of test liquid aboard, sachets used once, date checked. It is a person's routine, so it can be skipped; **the controls should hold the feeding permit back when the look is older than eight days.**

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

The simulation cuts by litres, not minutes, and assumes that somebody empties the waste tank every midnight.

**It limits water, not chemicals.** With the relay the whole litre of acid still went out. The only true limit on acid is the bottle: **never more than 1 L of 1 N aboard the machine.**

**A timer on the fine pumps does not help.** They run 140 s (acid) and 160 s (pH up) in a normal batch. A limit above that still lets enough through to sour a loop.

## Does drinking water stay separate?

- **Plant food through the pipes: yes on paper.** Seven things must fail together (open drop at the machine, its overflow and inlet valve, feed line, the feed tank's overflow, valve XV-104 or its switch, and lost pressure). No dosing fault brings that closer.
- **Caught water from feed tank T-501: only three.** Its overflow is blocked, XV-104 or its level switch sticks, and the drinking line loses its pressure (open point M-27, failure FM-W18). That water has no plant food in it, but it is still to be tested for drinking.
- **By hand: one.** One jug filled at the machine's wand, or one hose on the wrong thread. See the [failure analysis](garden-failure-analysis.md).

## What has to sit outside the machine

| Protection | Against | State |
| --- | --- | --- |
| Timer relay and waste tank switch, both by wire | Days of thrown-away batches | Planned |
| 1 L of 1 N acid at most, no other strength in the house | All acid faults | Rule, to be written on the box |
| **House cuts the machine's power on "Acid is leaving the bottle"** | Shorted acid pump: 10 to 60 mL instead of 1 L. **It must stay off until a person has taken the bottle out:** the machine forgets this alarm when it restarts, and the pump would run on | **New,** for controls; signal to be defined in ICD-01 |
| **Two makes of pH test liquid, look after each calibration and weekly** | Probes that read wrong | **New** |
| **pH and salt probe in each loop, with its own alarm** | pH up pump, blocked outlet cell, acid in the wrong bottle | **New** |
| **No feeding permit after the second stop in 24 hours,** until somebody has named the cause | The OK presser | **New,** for controls |
| Shaped filler openings tried in real, one tank refilled at a time, a letter on each pack | The same pack in tanks A and C | **New,** still to be built |
| Alkalinity strip at each outside fill | Hard water | **New** |
| Different couplings on nutrient and drinking hoses | Mix-up by hand | **New,** for water |
| "No chlorine" label at the toilet too | Acid in the waste tank | **New** |

## What this does not show

- Real sensors, slime, leaks and worn tubes. Plants here do not change the pH.
- Three days only. Slow faults, such as wrong salts, take weeks.
- The simulator sees strength, not which salt it is. It counts a dose given while no water flows as lost, so it cannot say where the acid of a shorted main pump ends.
- Lost power in the middle of a batch, stuck valves inside the machine, and a computer that fails: not in this set. Late and lost deliveries were run in VT-17's first part.

**Next: PT-09,** the test with plain water and dye, before any acid is aboard.
