# The garden on moving day

**Kurt's choice, 25 December 2026:** the storage tanks are pumped low for a move, the roots stay wet, and the pumps go on feeding the plants. This page checks that.

**Result: on paper, 25 L are enough for one day of driving with the lamps off, if three things hold.**

1. **The split is 12 L for the leaf shelves, 8 for the sun wall, 5 for the root trays,** not a third each. The first tank to run low then lasts about 27 hours on a hot bright day.
2. **Every shelf on the loop drains at both ends** ([below](#when-the-road-tips-the-shelves)). With a drain at one end only, a slope of 3% against it holds back up to 24 L, and no sensible amount in the tank makes up for that. The [garden rack](../reports/gate-3/garden-rack.md) has these gutters, on paper.
3. **The pumps always run in short pulses,** also at stops. A steady run fills shelves, gutters and pipes with about 8 L (estimate) and would need about 31 L aboard.

After a hot drive the tanks last only half an hour to 5 hours once the lamps are on. So **the lamps stay off until the garden has been fed, normally the next morning.**

**If the first measurement goes badly, 30 L are needed, 5 kg (11 lb) more:** the shelves hold twice what is assumed and no pump reaches the last 3 L of a tank. Less than 22 L never lasts a hot day. CALCULATED from ASSUMED tank floors, pumps and drinking (`python garden/moving_day.py`); no tank is drawn and no pump was tried. Two separate reviews corrected this page.

## How long the water lasts

| Hours until the tank is too low | Leaf shelves, 12 L | Sun wall, 8 L | Root trays, 5 L | If all had 8.3 L |
| --- | --- | --- | --- | --- |
| Driving, lamps off, normal day (garden drinks 4 L a day) | 90 | 60 | 60 | leaves 35 |
| **Driving, lamps off, hot bright day (9 L)** | **40** | **27** | **27** | **leaves 16** |
| **Lamps on after a hot drive,** normal day (22.5 L) | 5.0 | **0.8** | **0.8** | |
| Lamps on after a hot drive, July (30 L) | 3.8 | **0.6** | **0.6** | |

Why the leaves need more: each time their pump starts, about 4 L leave the tank and fill the channels. No pump reaches about 2 L in each tank. The 28 L in mats, clay and roots come on top and are never drained.

**Nutrients and pH: fine if the tanks start fresh.** The plants drink more water than salt, so what is left gets stronger. With one day without feeding and a hot drive, the sun wall goes from 2.0 to between 2.6 and 3.0; three days without feeding would make it 3 to 4. **5 L of plain water poured into each tank after arrival** bring it back to about 2. The pH rises by about half a step at most. Measure both before leaving and thin with plain water above 2.5.

## Can the pumps draw?

**The tank side works on paper, with a well in the middle of each tank and the tank's short side along the road.**

- **Braking at 0.4 g** tips the water by 22 degrees. In the tanks of the newest plan, 170 to 182 mm along the road, the middle still stands under 60 mm of water in the leaf tank, 49 in the sun wall tank and 36 in the root tank, with a pulse on its way. Nearly used up, 21 to 31 mm are left. With the long side along the road the middles would then fall dry.
- **When a tank is nearly used up, only the well helps.** 1.5 L feed the shelf pump for 7.5 seconds and the others for 30. A stop from 55 mph takes about 6. So the shelf well should hold 2 L (10 seconds).
- **Short pulses instead of 5 minutes in every 20.** Every 5 minutes: shelves 20 seconds (4 L), sun wall 30 seconds (1.5 L). Root trays 30 seconds (1.5 L), only at stops. **The next pulse starts only when the tank is back within 1 L of its level before the last one,** measured in the middle of the tank and averaged over 30 seconds, because 4 L are only 30 mm. Otherwise the pump waits and the cab is told. Then a tilted channel costs one pulse, not the whole tank.

### When the road tips the shelves

In the newest floor plan (7.4 m body, first version) three shelves of 1.0 x 0.54 m stand over the dosing machine and hang on the loop. (Since 25 December only two; the trapped water below is then about a third less.) **Three low shelves stand across the walkway. Their water cannot run back to the tanks, so they stay off the loop:** shoots, seedlings and one shelf of leaves on wet mats, watered by hand. CALCULATED with a 30 mm rim (ASSUMED).

| Way | What happens | Verdict |
| --- | --- | --- |
| Drain at one end, as is usual | A slope against the drain traps 8 L at 1%, **24 L at 3%**, 12 L at 6%, then runs over the rim | No |
| A small lip at the drain | Keeps water in on purpose: 3 L in all with 2 mm, 8 L with 5 mm | No; the wet mats hold the roots' water already |
| Less flow while driving | A tilted shelf fills more slowly, but just as full | Does not help alone |
| **Open gutter at both ends, an outlet in each of its corners** | Whichever way the house leans, one corner is lowest and drains | **Yes.** In the rack's weight already. 25 L stay enough |
| **Pumps only at stops** | On a hot day the leaves have half their root water left after about 24 hours, the sun wall after 12, potatoes on clay after days, sweet potatoes on film alone after about 6 | **Yes, as the fallback:** a stop every 2 hours, pumps in their pulses for 10 minutes. Nothing more to carry |

**Chosen: both.** The shelves get drains at both ends and the pumps pulse while driving. If a pulse does not come back, that loop waits for the next stop instead of pumping on. The root trays need no pump while driving at all; theirs runs at stops. So the plants never depend on the tilt of the road, and 25 L stand. Vines without a hanging mat have less than these 12 hours: about half that (ASSUMED).

**Sideways and lengthwise at once, for ten minutes on a mountain road?** It still drains, on paper: the lowest point of a flat rectangle is always one of its corners, and all four have an outlet. Along the low side a few millimetres of water stand, up to about 16 mm where roots are thick. That stays under the rim and does not grow with time (reviewer's sum). **What the drains need:**

- Outlets of 25 mm with a strainer that lifts out. A 13 mm one half blocked by leaves runs over.
- **One return pipe for each end, 32 mm inside, open to the air at the top, joined only at the tank.** Joined earlier, the high end sucks air and the lowest shelf backs up.
- At least 15% fall, no dip, entering near the tank's floor. From the high shelves (1.3 m up, 2.45 m from the tanks) there is room for three times that. From the root trays only about 24% is there at all, so their pipe needs care. A steep mountain road is 10%.

**One tank or three? Three, each with loose plates.** One shared tank would be possible for the plants: a mix of the three nutrients does no harm in a day. **But one sick root, or germs, would then reach all three loops,** one crack would empty everything, and it needs extra pipes and valves. Two upright perforated plates in each tank calm the water. They also change its rhythm, from 0.3 to 0.5 swings per second towards 1 or more, which may come near the trailer's own bouncing (1.5 to 2). **The sway study decides on them.** They must lift out for scrubbing. **No foam:** slime lives in it. The 25 L are about half a percent of the house's weight.

## What stays closed

- Tight lids on tanks and tubs. In a hard stop the water climbs to about 95 mm at the front wall, and the first wave can go twice as high.
- **Plugs in the three overflow pipes.** They end over the floor tray, and a wave could run into them. Take them out before the first refill.
- End caps and a low sill in each channel; the shelf channels level to 1 degree when parked.
- Trays: damp clay, no standing water above it.

## Power on the road

| | |
| --- | --- |
| Pumps | In the pulses above, on battery half B: under 0.1 kWh in 10 hours. This replaces "only the shelf pump" of M-19 |
| Lamps | Off. Outside screens shut if it is hot; they also cut what the plants drink |
| Air | Garden at 25 °C or less. A closed glass garden in the sun gets hotter than that, so its cooling must run or its air must move. **Still to be shown for the road** |
| Dosing machine | Off, outlets off, its can empty, **no acid aboard** ([chemicals before a move](../reports/gate-3/chemicals-on-the-road.md); [why](../reports/gate-3/acid-in-frost.md)) |
| Alarm in the cab | One flow switch for each loop and one level mark for each tank. Alarm when two pulses in a row bring no flow, or the water does not come back. **A stopped pump is the real danger instead of the 25 L** |

### If the pumps stop

**One hour without pumps harms nothing that stands on a wet mat or in clay.** All water then runs back into the tanks, where 25 L have room. How long roots stay wet by day (CALCULATED from ASSUMED mats; nobody tried it):

| | Normal warmth, 25 °C | Hot garden, 35 °C (drinking about twice as much, ASSUMED) |
| --- | --- | --- |
| Leaves on wet mats | about 24 hours | about 12 |
| Vines in the gutter with a mat | about 12 | about 6 |
| Vines without a mat, sweet potatoes on film | about 6 | **about 3** |
| Potatoes in clay | days | days |

**The heat is worse than the dry hour.** A closed garden in the sun can pass 35 °C, and then leaves wilt even on wet mats. It is still to be shown how it is cooled on the road.

**What the driver sees:** one amber lamp, "garden pump", and one short tone. No red, no siren: it is never a reason to stop on the shoulder.

**What the driver does:**

1. Drive on to the next proper stop, **within 2 hours, within 1 hour if the garden is hotter than 30 °C.**
2. Engine off, house level enough to walk in. Look for water on the floor first. If there is some: pump switch off, wipe, leave the pumps off.
3. Garden pump switch off and on once. Flow comes back: wait for two pulses, go on.
4. No flow: take a cup and pour water from each tank over its own plants, 1 L for the sun wall, 1 L for the high shelves, half a litre for the root trays. Three minutes. **Repeat every 2 hours and drive on.**
5. No fix by evening: feed by hand as on arrival, lamps off.

## The days around a move

| When | What |
| --- | --- |
| 10 days before | No new plant food packs. [Order the acid for the new place, and find out when a collection point takes the rest](../reports/gate-3/acid-in-frost.md) |
| **1 day before** | Last feeding the evening before this day, then none. Pick all that is ripe, tie the vines, cut the tall shoots |
| **Morning of the move** | Lamps off. Measure strength and pH. **Under pH 5 in a loop, or an acid alarm since the last test: no pumping, [acid in a loop](../reports/gate-3/dosing-rejects.md#acid-in-a-loop-or-on-the-gardens-floor), and the move waits.** Else let the tanks out to 12, 8 and 5 L, pumps stopped and channels drained: at most 84 L together, 24 if every delivery was due. **Loop water is forbidden in every drain of the house:** shower, basin, toilet, kitchen sink and floor funnel (SAF-46, HZ-77). It gets a [way of its own outdoors](../reports/gate-3/garden-water-out.md) to the sewer, past both dirty tanks; each loop's own pump lifts its water there, about 17 minutes with the rest at the end. The hose has lain there since arriving, before the shore plug went in, and comes off after the plug is out. **Until that way is built and tried, a house with filled loops stays where it is.** The older way, by hose into the kitchen sink, is withdrawn: sour water in old dirty water sets free a deadly gas. Only now switch the loops to "out of use"; until then their low-water alarm stays on |
| Before driving | Lids, plugs, plates. Dosing machine emptied and locked. Pulses on, flows green in the cab |
| Every stop | Pumps in pulses for 10 minutes, look: three flows, no water in the floor tray |
| **Arrival** | Plugs out. Lamps stay off, pumps go on. **As soon as there is a tap or the house tank is filled, at the latest next morning: 5 L of plain clean water into each tank by hand.** Never from the drinking water in the truck; the garden can wait. **The water goes through the filter and UV lamp first, or is boiled and cooled. If neither is possible, cook everything from the loops until three monthly tests are clean again** ([food safety](food-safety.md)) |
| **Next morning, from 08:00** | Eye rinse water first, then the acid. Tell the machine that the water is new and let it measure. Then 20 L for each loop, **sun wall first if the machine lets you choose** (still to be checked). Lamps on after all three |

**Why not let the plants drink the tanks down for three days?** The loops drink at different speeds. A leaf or sun wall tank at 21 L is dry in less than two days, the root tank still has too much after seven, and the rest becomes too salty.

**After arrival the garden needs about 130 to 160 L of water and an almost empty waste tank:** 67 L for three feedings, 27 or 54 L to measure the new water, 15 L by hand, and new eye rinse water. With two measurements this passes the dosing machine's daily limit of 110 L, so the last feeding may come a day later. Without a tap the lamps stay off.

## What a move costs in food

| | Lost in one move | Four moves a year, average |
| --- | --- | --- |
| Plants: a day without lamps, some broken leaves and dropped fruit (ASSUMED) | about 0.7 kg | 8 g/day |
| Mushrooms, all bags thrown away as planned | **9.9 kg** | 108 g/day |

**So almost the whole loss is mushrooms, not plants.** The year gives about 513 g/day with four moves, against 629 without (both **overtaken** on 25 December 2026: older power model, no loss of leaves; the new figure without mushrooms is 412 on a hookup, see [garden care](garden-care.md)). From March to October, with two moves in that time, the plants lose about 1.4 kg.

### Can the mushroom gap be made smaller?

After a move no bag bears for 6.4 weeks, because new straw first has to grow through in the dark.

| Way | Weight on the road | Gives back in one move |
| --- | --- | --- |
| **Dark bags ride in the truck, oldest first** | 3 kg a bag | 0.77 kg a bag at best |
| 4 bags | 12 kg (26 lb) | up to 3.1 kg, or 34 g/day with four moves |
| All 11 to 12 dark bags | 34 kg (75 lb) | up to 8.8 kg, or 96 g/day |
| Time the move between two harvests | none | **Nothing.** The gap comes from the dark weeks after the move, not from the day of the move |
| Buy bags that are ready to bear at the new place | none | Up to all of it, for money and only where a grower is near. Price still to be looked up |
| Fewer moves | none | 9.9 kg for each move not made |

CALCULATED: 1 kg of dry straw makes a 3 kg bag, two new bags a week. **"At best" means no bag suffers from the shaking.** That is still unknown; the grow trial can show it with one bag. A bag set back by a week loses about a seventh of what it gives back.

**It is one or the other:** take bags along and go on filling new ones until the move, or stop filling 40 days before and take none.

**Rules if bags ride along:** 10 to 25 °C, so an insulated box in the truck bed, not open air in winter or sun. A breathing patch on each bag, never airtight. On the morning, leave behind every bag with small caps or green mould: without caps there should be few or no spores, but nobody tested that. Not in the cab, not in the house. Straw stays away from the plant food salts and the acid.

**Can't take the road well:** ripe strawberries and tomatoes (pick them), tall cucumber and bean vines (tie them; some flowers drop), cut-and-come-again lettuce close to harvest (cut it). Nothing has to be thrown away because of the water.

These totals still count the ground panels every day and will change with the food study's next run.

## Who has to act

| Who | What |
| --- | --- |
| Water, plumbing | Outlets that leave 12, 8 and 5 L with pumps stopped and channels drained; wells of 2 L for the shelves and 1.5 for the others; short side along the road; plugs; **return pipes as listed above**, and the same for the long root trays. Foam and lids on the tanks add about 1.5 kg (ASSUMED, plumbing thread) |
| Layout | **The newest plan fits three tanks:** two of 170 x 780 mm side by side in the 360 x 790 mm place (leaves next to the shelves' pipe, sun wall), one of 182 x 535 mm for the root trays. 43 L stand 324 and 442 mm high of 480. The root tank's water sways at about 2 times a second, near the trailer's own bouncing: loose plates there |
| Electrical, controls | The pulses, a level sensor in the middle of each tank, "water back" before the next pulse, flow alarm in the cab, own switch for the road |
| Climate | Garden air of 25 °C or less while driving in the sun with closed screens |
| Sway, weight | 25 L in three tanks; whether the plates help or harm |

**First thing to measure:** how much water leaves the shelf tank when its pump starts, and how much stays in a channel tilted 6 degrees each way. That decides between 25 and 30 L.
