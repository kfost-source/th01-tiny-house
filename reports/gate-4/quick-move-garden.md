# The garden's part of leaving in about 1½ hours

> 2026-12-29, garden thread, for [DEC-094](../../decisions/DEC-094.md). **Design stage, on paper.** Sums: `python garden/quick_move.py --times`, results in `garden/quick_move.txt`. CALCULATED from ASSUMED drinking, pumps and minutes; what is SIMULATED or SOURCED says so. Every rule stays word for word, today's bans too: nobody tows, no acid aboard.

**Result: 25 L all year is out: the plants would stand dry by the next morning if the refill stopped, and the dosing machine cannot serve so little. The tanks keep today's levels, 49 to 109 L, and one button pumps them to 25 L in about 11 minutes.** The machine's holder and the lids stay on all year.

**Leaving takes longer than the 1:38 of the time table** (drawn middles, two people):

- **1:47** with the button, the measuring before it and the larger dirty tanks to run out.
- **1:57** with four things the table left out: can, plants, feed tank, eye rinse bag.
- **2:10 by today's rules,** because the plant food also goes into bottles first. A trial could take that out.

**And with acid aboard, an hour's notice works only where the closed bottle may stay behind.** Until such a place is agreed, the move waits for a trip to a collection point.

| | Before leaving, one person | After arriving, one person | Weight on the road |
| --- | --- | --- | --- |
| Tanks to 25 L by button | 4 (3 to 9): sewer open, strength and pH measured, button; then 9 to 20 alone | that evening 1 (plugs out); by next morning 8 (5 L of water into each tank) | 25 kg as today; pipes and valves about +1.4 (1 to 2.5, ASSUMED) |
| Acid out, can emptied | 11 (6 to 20) | another day, about 60 of hands, before the first feeding | 0; about -14 if the can was full |
| Plants, lids, plugs, feed tank | 10 (6 to 17) | 2 | 0; the feed tank's 25 kg go out |
| Rinse bag | 1, then 3 to 8 alone | 10, before any acid | -22.5 |
| Plant food into bottles, today's rule | 15 (10 to 25) | 10 | 0, up to 6 kg either way |

All minutes ASSUMED. The work after arriving can wait until the next day, so arriving stays at 1:46.

## 1. The tanks

**Why 25 L all year fails, in three steps:**

1. **A plain float starves the plants.** It fills the room with bare water, so none is left for plant food. After one day the sun wall is down from 2.0 to 0.9 to 1.3 mS/cm and the leaves from 1.6 to 1.0 to 1.2. In water of 2.5 meq/L, the most we allow, the sun wall's acidity goes from pH 5.8 to about 8.3. Good for a day of need, wrong for a garden.
2. **The dosing machine cannot serve such small sips.** Only 4.5 L of the sun wall's 8 and 1.5 L of the root trays' 5 lie above the pump's reach, so 6 deliveries a day are needed, 8 in July. Its program starts none before 19.4 L of room (45% of the 43 L we enter), and its smallest delivery is 6 to 12 L, whatever we enter (SOURCED, read in its unchanged program 3.11.0). SIMULATED with our level unit: at 19.5 L a delivery it feeds, at 19, 10 and 5 L it feeds none in six days (`garden/level_unit/small_batches.txt`).
3. **A stopped refill dries them by the next morning.**

| Refill stops: hours until the first tank is too low | Lamps on, normal day | July |
| --- | --- | --- |
| Tanks at 25 L | **11; 8 if it falls in the lamp hours** | **8; 6** |
| Today's levels, at the worst moment, just before a delivery | 34; 27 | 26; 20 |

**"About a day's water" on the 30-minutes page is too kind.** At 25 L no signal comes in time either: the level unit's low mark lies at 10.8 L and the lower float at 9, above the sun wall's 8 and the roots' 5, so the alarm would stand on for good. At today's levels the low mark comes after about 22 hours (16 in July) and leaves 13 (10). A pump that stops switches the lamps off by wire, and with the lamps off a tank lasts several times longer. **Wanted from controls:** lamps off as well when a tank stands at its low mark, and a low mark of its own for the root tank, 8 L: its normal low is 10.5.

| Way | Loss of food | If the refill stops, worst moment | To 25 L | Leaving | |
| --- | --- | --- | --- | --- | --- |
| A: 25 L, plain water by float | after one to two days the loops starve | 11 h | 0 | 1:38 | No |
| B: 25 L, by the machine | | | | | Impossible with the unchanged machine |
| C: 25 to 61 L, 12 L a delivery | none by sum | 11 h, July 8 | 36 L, 4 min | a few minutes under D | Too thin a reserve; about 2 deliveries a day and 5 L for the can |
| **D: today's 49 to 109 L, one button** | **none** | **34 h, July 26** | **up to 84 L, 11 min** | **1:47** | **Chosen** |

Each move sends up to 84 L down the drain, with about 170 g of plant food salts, some four days' use. The food table stays: about 0.7 kg lost in a move.

### The pipe with one button

- **Each loop's own pump lifts its water, through a change-over valve and a pipe of its own, into the shower tray,** ending in open air 50 mm over its rim. Three pipes, so a sick root stays in its loop. Sun wall 32 L at 3 L a minute: 10.7 minutes, roots 8.5, leaves 4.5 when held to 6 L a minute, so 12 L a minute at most reach the shower's drain. Pumps stop at 12, 8 and 5 L; after a rest of 2 minutes, when the shelves have run back, a second short run trims them.
- **Why the shower:** the kitchen sink, today's way, costs a scrub with soap and peroxide because food is washed there. The floor funnel behind the machine is a screwed plug and leads to the smaller tank. The shower wants a rinse. **The way of the pipes from x 1,610 to the shower is still to be found** (plumbing, interior, CAD). If there is none: one hose with a coupling, laid by hand, one loop after the other, 5 minutes of hands and 21 of pumping, for about 0.5 kg.
- **Each pipe has an air hole of its own at its highest point, above the tanks' rims (z 490), spraying back into its own tank.** The shower lies lower than the water in the tanks: without the hole they siphon on past 25 L. About 3 mm; it gives up some 1.4 L a minute, so the pumping may take a little longer. Clogged, it lets the siphon back: tried at every scrubbing.
- **Only at a sewer:** 84 L pass through the front dirty tank, whose taps rest at 75%. The button works only with the sewer valve proven open and the tank under half. It stops at 75% and at water on the garden's floor. No sewer: the tanks stay as they are, and so does the house, until the water can go.
- **Each loop has a time of its own,** worked out from its level at the start, a fifth more at most, and its lower stop is a second sensor. One stop at 20 minutes for all would let a stuck level reading run the root tank dry in 10.
- **Gas from the dirty tank, OPEN.** Loop water stands at pH 5.8 to 6.0. Sour water lets old dirty water give off more hydrogen sulfide, a deadly gas, and 12 L a minute push the tank's air out; the front tank's roof vent exists on paper only (SAF-46). It is far weaker than bottle acid, and today's way through the sink has the same gap. **A chemical safety specialist and plumbing have the word before anybody tries it on a used tank.** Until then only on paper: tank emptied and rinsed first, sewer valve open, fan on, nobody in the bath, a meter for the gas at the shower. **Better, for plumbing to look at: a branch straight into the sewer hose, past the tank.** It would save minutes too.
- **What can go wrong:** a valve stuck toward the shower while parked would pump a loop away. So each valve reports "to the plants", and without that report its pump gets no current outside the button's run. A pump that is dead: that tank goes out by hose and hand pump, about 10 minutes.
- **Water with acid in it stays out:** if a loop's pH reads under 5 or an acid alarm has come since the last test, the button is dead and the [acid page](../gate-3/dosing-rejects.md) counts.

## 2. The dosing machine

- **Legs: yes, all year. They already do.** Since [DEC-089](../../decisions/DEC-089.md) the holder stays on, road and parked. The diagonal has gone, a sheet took its place (z 185 to 333). Checked there: walkway, screen, stop and door stay free, the can slides out under the sheet. Cleaning goes by hose into the tub on the walkway and leaves the holder on. Only rolling the machine out takes it apart, for a repair.
- **Tub empty between batches: yes, it does that by itself.** After every delivery the program rinses with 2 L and drains to under 0.25 L (SOURCED, its program). **Except after an alarm or a power cut:** then 16 to 26 L wait for a person, two cans' worth, and the house stays until they are out.
- **Acid out: 6 minutes, 4 to 12.** Goggles, shield and gloves on 1, machine off and bottle closed, coupler capped over the tray 3, into its lidded tub and out of the house 2. Then the can: pull out, stir, strip at pH 7 or more, through the floor funnel, rinse, back empty: 5. Under pH 7 it waits an hour, and so does the house.
- **A second person stays in the house meanwhile,** as the acid rule asks. In the time table that person is packing.

**Where the bottle goes decides whether an hour's notice works.** The [acid page](../gate-3/acid-in-frost.md) says: no acid travels with the house, in the truck neither; the rest goes to a collection point on a trip of its own. **Only if none is open in time** may "the site's owner agree in writing to keep the closed, labelled bottle until it is fetched". So:

| Way | Leaving within 1½ hours |
| --- | --- |
| Collection point before the move | No: open hours and a trip. The move waits |
| **The place keeps it until fetched: written yes, and written down who fetches it and by which day** | **Yes, when no collection point is open in time.** PROPOSED for a prepared place: a locked, vented box with its own tub at 3 °C or more. A chemical safety specialist judges the box |
| No bottle aboard: garden rests or shoots only | Yes |

In frost the box needs heat, or the bottle a room that the owner of the place names. No such place is found and nobody was asked.

## 3. A move at an hour's notice

**The two days without feeding fall away.** They were there so that less water had to be let out. With the button a full tank is better: it is fresher.

| Strength, mS/cm: at leaving / after a hot day's drive / with 5 L of plain water | Leaves | Sun wall | Roots |
| --- | --- | --- | --- |
| Just fed | 1.6 / 1.7 / 1.3 | 2.0 / 2.4 / 1.5 | 1.8 / 1.9 / 1.4 |
| Delivery was due | 2.1 / 2.2 / 1.7 | 2.6 / **3.1** / 2.0 | 2.4 / 2.5 / 1.9 |

- **On the road 25 L last as before:** 60 hours or more on a normal day, 27 on a hot one, lamps off, pumps in pulses. One day of driving at most.
- **Before the button, measure strength and pH as today.** Over 2.5: 5 L of plain water into that tank first, then pump. The sun wall with a delivery due goes from 2.6 to 2.2 so, and arrives at about 2.6 after a hot day.
- **After arriving:** measure again, 5 L of plain clean water into each tank by the next morning (above 2.5 at once), lamps off. That carries them 73 hours on normal days, 32 on hot ones; then 5 L again. **Lamps and feeding come back only with a new bottle of acid, a filled and tried eye rinse and the new water measured.** Each day without lamps costs about a day's harvest.
- **A delivery that has just begun needs up to 30 minutes** and is let finish, because stopping it fills two cans. Leaving then takes about 2:43. So "leave soon" is a switch of its own: it blocks new deliveries at once. One delivery a day at a fixed hour, best in the evening, keeps the rest of the day free.
- **Fruit left on the vine rides along.** Ripe and loose pieces come off, 3 minutes; the rest may drop. The big harvest of the day before is a gain when there is time, and no condition.

**Missing in the time table until now:**

1. **The 25 L feed tank in the rear corner** hangs a metre up and has to be empty: two valves and a plug, 1 minute, runs out in 3. It holds drinking water. The road weight counts 27 kg of water, all of it elsewhere.
2. **The eye rinse bag, 22.5 L,** goes empty after the acid has left the house, 1 minute, then 3 to 8 alone, when the tanks have finished, so the shower's drain has one stream at a time. It needs an outlet cock wide enough for 5 L a minute, into the shower. Only unused water: after a rinse of eyes its own page counts.
3. **The can:** inside the acid line above.
4. **The plant food tanks A, B, C.** Today's rule: before a move into closed, labelled bottles, with goggles, one tank at a time, 10 to 25 minutes, and before the acid, while the eye rinse is still full. That is the step from 1:57 to 2:10. **The cure to try: 2 L at most in each, shut-off closed and cap on, riding in the machine.** A shake and tilt trial with coloured water decides. Until it has passed, the bottles stay.

| Leaving, two people | Quick / likely / slow, min | Drawn middle | 8 of 10 |
| --- | --- | --- | --- |
| Their table, garden at 25 L | 54 / 87 / 153 | 1:38 | 1:30 to 1:46 |
| Way D, the button | 62 / 95 / 165 | 1:47 | 1:39 to 1:56 |
| **With can, plants, feed tank and rinse bag** | 66 / 105 / 183 | **1:57** | 1:49 to 2:06 |
| **And plant food into bottles, today's rule** | 73 / 117 / 202 | **2:10** | 2:01 to 2:21 |
| The same, a delivery just begun | 95 / 150 / 244 | 2:43 | 2:32 to 2:54 |

**The order in these sums, by the rules:** sewer valve open, measure, button; plant food, then the acid, then the can; the rinse bag once the acid is out and the tanks have run; both dirty tanks last, and their strips are read when nothing more comes. **With an evening's notice** bottles, acid and can go the evening before, and the morning drops back toward 1:47.

## 4. Lids on for good, vines tied every week

**Lids: yes.** They keep light, dust and drips out, and slime down. Four conditions: they open without tools for the scrubbing every three weeks and the monthly float test; each latch is seen shut before a move; an air hole with a splash guard stays open, or the pumps draw a vacuum; no joint of another loop hangs above. **The plugs of the three overflow pipes still go in before a move and out after it, 1 minute each way:** with plugs in, an overfull tank has no way out. At 25 L the first wave in a hard stop reaches about 190 mm and the overflow stands at 337, so a trial with water may retire the plugs.

**Vines: yes.** Weekly tying is part of the daily work already. But a cucumber grows about 10 cm a day in summer (from memory), so **a look and a few clips stay on moving day: 3 minutes,** inside the 10 above. Shoots taller than their tray's rim are cut, and water standing on trays and mats is tipped out, 3 minutes.

## Weight

About +1.4 kg (three valves 0.75, pipes 0.45, sensors and button 0.2), ASSUMED, 1 to 2.5. Of the 36 kg free that is 4%. With the hose in place of the pipe about 0.5.

## Still to be tried

1. Pumps with dye water: litres a minute into the shower, where they stop, what runs back from the shelves.
2. The shower's drain with 12 L a minute, sewer valve open, house 1° off level, with clean water in a clean tank; a gas meter at the shower before the first used tank.
3. Air hole: pump stops, flow stops.
4. Braking and shaking at 12, 8 and 5 L with lids on, plugs in and out.
5. Plant food tanks A, B, C: shake and tilt with 2 L each.
6. Each line of the first table by the clock, goggles and all.
7. The machine's holder, tape and hoses keep their own trials (PT-76).

## For the others

- **Quick to move:** the steps and their order as in `add()` of `garden/quick_move.py`: new rows "measure" 2, 3, 7, garden 6, 10, 17, rinse bag 1 + 3 to 8, plant food 10, 15, 25; "tanks" run 9, 12, 20; "acid" 6, 11, 20; "waste" run 4, 7, 12, after all of them. "Garden starts to fill by itself" on arriving comes out: it waits for the acid. The prepared place gets the acid's keeping place, once judged.
- **Plumbing:** way of three pipes of about 16 mm to the shower, or the hose; 84 L through the front tank or a branch past it; the gas question.
- **Controls:** button with its five conditions, "leave soon" switch, lamps off at the low mark, low mark of the root tank 8 L.
- **Wiring:** three valves with end contacts, 24 V.
- **Guides, last:** pages 9 and 14, once the above is settled. Until then their two days without feeding stay.
- **Shared numbers:** SAF-15 unchanged; +1.4 kg once plumbing has agreed.

## Separate reader

One reader: **accept after mends,** nine findings, all worked in. The worst: the dirty tanks were read as empty before the rinse water had run out; the plant food was bottled with the eye rinse already draining; gas from the dirty tank was missing; the acid's keeping place had lost its words "until it is fetched"; the measuring before leaving had dropped out. The mends took the middle from 1:45 to 1:57, with bottles from 1:55 to 2:10. The reader found the claims on the machine's program and the water sums right. **The mends are read by their author only.**
