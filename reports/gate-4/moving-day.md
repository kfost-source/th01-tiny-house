# Moving day: does it fit into one day? (2026-12-25)

**Result: on paper, two people can move about 100 miles in one day, also to new ground: ready to sleep at about 18:00, or just by 22:00 if every step is slow, on a dry, calm, light day at normal road speed. 200 miles work only on a good day. One person alone cannot do it: the window ladders and the pull tests need two.** Every minute is ASSUMED; nobody has done any step.

| Start 07:00, ready to sleep at (all steps slow) | Two people | One, with a helper for those steps |
| --- | --- | --- |
| 100 miles, ten, new ground | 17:50 (22:04) | 22:05 (04:10 next day) |
| 100 miles, six, new ground | 16:52 (20:52) | 20:08 (01:40 next day) |
| 100 miles, ten, waiting in the ground | 16:15 (20:04) | 18:54 (00:05 next day) |
| 200 miles, ten, new ground | 20:24 (00:37 next day) | 00:39 next day (06:44 next day) |
| 200 miles, six, new ground | 19:26 (23:25) | 22:42 (04:14 next day) |
| 200 miles, ten, waiting in the ground | 18:49 (22:37) | 21:28 (02:39 next day) |

[Every step and every sum](../../sim/moving/results.md). Owners' page: [Moving day on a clock](../../handbook/routines/10-moving-day-sheet.md). Rebuild: `python sim/moving/day.py`.

- **The slow day is what counts for safety.** So the page names the latest moment to stop driving, taken from the slow arrival. After it, nobody sleeps in the house. It holds only dry, calm and by daylight: with wind and rain after dark the arrival study gives 344 minutes for two and 603 alone as the middle. So the older rule, 5 hours before sunset, comes first.
- **What makes the day long:** leaving takes two people about 4 hours, of it one hour for anchors, ladders and prop, which must stay until everybody is up. Arriving takes 2 to 4 hours, nearly all anchors.
- **What was moved to the evening before:** boxes, dosing machine, harvest, waste tanks, water heater off. Ground panels too: in the morning they are wet with dew and may not be touched.
- **Six anchors only on firm, dry, level ground** (coordinator, 2026-12-25, provisional). The truck carries ten. Plan the arrival by the time for ten, because the ground may turn out wet.
- **Heat:** above 30 °C forecast, drive in the morning, 5 hours at most, garden glass covered. Two people who start at 05:00 are on the road at about 08:30; stopped by noon, that is about 130 miles.
- **Rain, dark, wind, an anchor that fails:** not in the times. In wind or on wet ground the anchors come before anyone goes in.

## Where the minutes come from

Arrival, and 10 minutes for ladders off the rack and water for the garden. New anchors with today's drive machine; waiting ones with straps already hung on the house: `reports/gate-4/fast-setup.md` and `faster-anchors.md` (branch `gate4/faster-anchors`), garden: `garden/moving-day.md` (branch `gate3/garden-moving-day`). Leaving: our own guesses, except four steps named in the table. Road: 45 mph on average, a stop of 20 minutes every 2 hours, 10 minutes for wheel nuts (ASSUMED).

## Open

- How the weight on the hitch is read at a public scale: it needs the truck's own loaded weight from before.
- Where the empty house may stand overnight on the way.
- That the garden's pumps work with tanks so low.
- **A separate reviewer had 14 findings** on this, the rear axle and the ladder hooks; the worst: the latest arrival held only for dry daylight, no wind or scale limit on the sheet. All acted on, not reviewed again.
- Whether six anchors are enough: the shell study's review.
