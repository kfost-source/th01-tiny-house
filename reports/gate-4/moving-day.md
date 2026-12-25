# Moving day: does it fit into one day? (2026-12-25)

**Result: on paper, two people can move about 100 miles in one day, also to new ground: ready to sleep at about 17:00, or 21:00 if every step is slow, on a dry, calm, light day at normal road speed. 200 miles work only on a good day. One person alone cannot do it: the window ladders and the pull tests need two.** Every minute is ASSUMED; nobody has done any step.

| Start 07:00, ready to sleep at (all steps slow) | Two people | One, with a helper for those steps |
| --- | --- | --- |
| 100 miles, ten, new ground | 16:57 (20:58) | 19:37 (01:00 next day) |
| 100 miles, six, new ground | 16:20 (20:11) | 18:39 (23:45) |
| 100 miles, ten, waiting in the ground | 16:20 (20:11) | 18:23 (23:25) |
| 200 miles, ten, new ground | 19:31 (23:31) | 22:11 (03:34 next day) |
| 200 miles, six, new ground | 18:54 (22:44) | 21:13 (02:19 next day) |
| 200 miles, ten, waiting in the ground | 18:54 (22:44) | 20:57 (01:59 next day) |

[Every step and every sum](../../sim/moving/results.md). Owners' page: [Moving day on a clock](../../handbook/routines/10-moving-day-sheet.md). Rebuild: `python sim/moving/day.py`.

- **The slow day is what counts for safety.** So the page names the latest moment to stop driving, taken from the slow arrival. After it, nobody sleeps in the house. It holds only dry, calm and by daylight: with wind and rain after dark the first arrival study gave 344 minutes for two and 603 alone as the middle, with the older drive machine. So the older rule, 5 hours before sunset, comes first.
- **What makes the day long:** leaving takes two people about 4 hours, of it one hour for anchors, ladders and prop, which must stay until everybody is up. Arriving takes 2 to 3 hours, mostly anchors.
- **What was moved to the evening before:** boxes, dosing machine, harvest, waste tanks, water heater off. Ground panels too: in the morning they are wet with dew and may not be touched.
- **Six anchors on firm, dry ground up to 4 degrees, ten on wet, soft or steeper ground, on ice nobody sleeps there** (shell study through the coordinator, 2026-12-25, provisional). A storm of 45 m/s is not shown to be held. The truck carries ten. Plan the arrival by the time for ten, because the ground may turn out wet.
- **Heat:** above 30 °C forecast, drive in the morning, 5 hours at most, garden glass covered. Two people who start at 05:00 are on the road at about 08:30; stopped by noon, that is about 130 miles.
- **Rain, dark, wind, an anchor that fails:** not in the times. In wind or on wet ground the anchors come before anyone goes in.

## Where the minutes come from

Arrival, and 10 minutes for ladders off the rack and water for the garden. It counts on a battery driver that is not chosen, straps that hang on the house and anchors tested through them; with today's drive machine ten anchors take two people about an hour more and one person almost two and a half: `reports/gate-4/fast-setup.md` and `faster-anchors.md` (branch `gate4/anchor-rule`), garden: `garden/moving-day.md` (branch `gate3/garden-moving-day`). Leaving: our own guesses, except four steps named in the table. Road: 45 mph on average, a stop of 20 minutes every 2 hours, 10 minutes for wheel nuts (ASSUMED).

## Open

- How the weight on the hitch is read at a public scale: it needs the truck's own loaded weight from before.
- Where the empty house may stand overnight on the way. A first sum, coupled to the truck with nobody inside, exists but is not reviewed, and SAF-17 does not allow it.
- That the garden's pumps work with tanks so low.
- **A separate reviewer had 14 findings** on this, the rear axle and the ladder hooks; the worst: the latest arrival held only for dry daylight, no wind or scale limit on the sheet. All acted on, not reviewed again.
