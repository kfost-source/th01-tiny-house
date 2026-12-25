# The garden on moving day

**Kurt's choice, 25 December 2026:** the storage tanks are pumped low for a move, the roots stay wet, and the pumps go on feeding the plants. This page checks that.

**Result: 25 L are enough for one day of driving with the lamps off, on paper, but not as 8 L in each tank.** The split has to be **12 L for the leaf shelves, 8 for the sun wall, 5 for the root trays.** The first tank to run low then lasts about 30 hours on a hot bright day. **Once the lamps are on, it lasts only 9 to 16 hours,** so the tanks are refilled the same evening. CALCULATED from ASSUMED tank floors, pumps and drinking (`python garden/moving_day.py`); no tank is drawn and no pump was tried.

**If the first measurement goes badly, 30 L are needed:** when the channels hold twice as much as assumed and no pump reaches the last 3 L of a tank. Less than 21 L never lasts a hot day.

## How long the water lasts

| Hours until the tank is too low | Leaf shelves, 12 L | Sun wall, 8 L | Root trays, 5 L | If all had 8.3 L |
| --- | --- | --- | --- | --- |
| Driving, lamps off, normal day (garden drinks 4 L a day) | 90 | 67 | 80 | leaves 35 |
| **Driving, lamps off, hot bright day (9 L)** | **40** | **30** | **36** | **leaves 16** |
| Parked, lamps on, normal day (22.5 L) | 16 | 12 | 14 | leaves 6 |
| Parked, lamps on, July (30 L) | 12 | 9 | 11 | leaves 5 |

Why the leaves need more: each time their pump starts, about 4 L leave the tank and fill the channels. No pump reaches about 2 L in each tank. The 28 L in mats, clay and roots come on top and are never drained.

**Nutrients and pH stay fine for a day.** After a hot day's drive the strength rises from 2.0 to about 2.4 in the worst loop and the pH from 5.8 to about 6.5, because the wet roots still hold 28 L that mix with the tank. The refill brings both back.

## Can the pumps draw?

**Yes, with a well in the middle of each tank and the tank's short side along the road.**

- **Braking at 0.4 g** tips the water by 22 degrees. With the short side (280 mm) along the road the middle still stands under 30 to 36 mm of water at the start. With the long side (760 mm) along the road the middle falls dry at once.
- **When a tank is nearly used up, the middle falls dry in a hard stop in any case.** A well of 1.5 L then feeds the shelf pump for 7.5 seconds and the others for 30. A stop from 55 mph takes about 6. That is little to spare for the shelf pump, so its well should hold 2 L.
- On a 10% slope all three keep water over the middle.

**One tank or three? Three, each with loose plates.** One shared tank would be possible for the plants: a mix of the three nutrients does no harm in a day. **But one sick root, or germs, would then reach all three loops,** one crack would empty everything, and it needs extra pipes and valves. Two upright perforated plates split the 760 mm across the road into three: that lifts the water's own swing from 0.3 to 0.5 per second to about three times that, further from the slow sway of a trailer. They must lift out for scrubbing. **No foam:** slime lives in it. The 25 L are about half a percent of the house's weight; whether their swing matters at all is for the sway study.

## What stays closed

- Tight lids on tanks and tubs. In a hard stop the water climbs to about 90 mm at the front wall, and the first wave can go twice as high.
- **Plugs in the three overflow pipes.** They end over the floor tray, and a wave could run into them. Take them out before the first refill.
- End caps and a low sill in each channel; the shelf channels level to 1 degree when parked.
- Trays: damp clay, no standing water above it.

## Power on the road

| | |
| --- | --- |
| Pumps | All three, 5 minutes in every 20, on battery half B: about 0.1 kWh in 10 hours. This replaces "only the shelf pump" of M-19 |
| Lamps | Off. Outside screens shut if it is hot; they also cut what the plants drink |
| Air | Garden at 25 °C or less. A closed glass garden in the sun gets hotter than that, so its cooling must run or its air must move. **Not shown for the road** |
| Dosing machine | Off, outlets off, acid locked away (food study, `reports/gate-3/chemicals-on-the-road.md`, still on its own branch) |
| Alarm in the cab | A flow switch in each loop. **A stopped pump is the real danger, not the 25 L** |

If a pump stops: leaf crops on wet mats last about a day in the dark and 8 hours in full light; in a bare channel under 2. Vines about half a day, root trays about a day (CALCULATED or ASSUMED).

## The days around a move

| When | What |
| --- | --- |
| 10 days before | No new plant food packs |
| **3 days before** | **Stop feeding the loops.** The plants drink the tanks down from about 93 to 25 L by themselves, so little or nothing goes to waste. Switch each loop to "out of use" when it gets low, or its alarm sounds |
| 2 days before | Pick all that is ripe, tie the vines, cut the tall shoots. Young shoots travel on their wet mats |
| Morning | Top up or let out to 12, 8 and 5 L. Lids, plugs, plates. Lamps off. All three pumps on their road rhythm, flow lamps green in the cab |
| Every stop | Look: three flows, no water in the floor tray |
| **Arrival, before 17:00** | Plugs out, rinse water and acid back in place, one delivery of 20 L for each loop, leaves first: about 2 hours and 67 L of water. Lamps on after the first delivery |
| Next day | The second round. Arrived too late to feed: leave the lamps off until morning |

**A sudden move:** up to about 98 L have to go. They need an empty waste tank or a sewer; three valves and three open drops, so that no loop's water touches another's.

**The refill needs about 100 L of water within a day of arrival.** Without a tap at the new place the lamps stay off.

## What a move costs in food

| | Lost in one move | Four moves a year, average |
| --- | --- | --- |
| Plants: a day without lamps, some broken leaves and dropped fruit (ASSUMED) | about 0.7 kg | 8 g/day |
| Mushrooms, all bags thrown away as planned | **9.9 kg** | 108 g/day |
| Mushrooms, if the closed bags that still grow in the dark ride along | about 1.1 kg | 12 g/day |

**So almost the whole loss is mushrooms, not plants.** With everything thrown away the year gives about 513 g/day; with the dark bags aboard about 610, against 629 without moves. From March to October, with two moves in that time, the plants lose about 1.4 kg.

**Proposed, for Kurt's weight plan to weigh:** take the dark bags of both boxes along, about 8 bags and 12 kg (ASSUMED), closed, 10 to 25 °C, in the truck bed. They bear no caps yet and so give off no spores. Bags that already bear are thrown away. How a bag stands a day of shaking is not known; the grow trial can show it with one bag.

**Can't take it well:** ripe strawberries and tomatoes (pick them), tall cucumber and bean vines (tie them; some flowers drop), cut-and-come-again lettuce close to harvest (cut it). Nothing has to be thrown away because of the water.

These totals still count the ground panels every day and will change with the food study's next run.

## Who has to act

| Who | What |
| --- | --- |
| Water, plumbing | Standpipes at about 10, 6 and 3 L, not all at 8; wells of 2 L for the shelves and 1.5 for the others; short side along the road; lift-out plates; plugs |
| Layout | Three tanks of about 280 x 760 mm floor, reached from above |
| Electrical, controls | Road rhythm for three pumps, a flow switch for each, a lamp and sound in the cab; no loop alarm for "low" on the road |
| Climate | Garden air of 25 °C or less while driving in the sun |
| Sway, weight | 25 L in three tanks, heavier on the leaf side; 12 kg of mushroom bags in the truck, if Kurt likes that |

**First thing to measure:** how many litres leave the shelf tank when its pump starts. It decides between 25 and 30 L.
