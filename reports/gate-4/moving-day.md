# Moving day: does it fit into one day? (2026-12-25)

**Result: on paper, two people can move about 100 miles in one day, also to new ground: ready to sleep at about 17:15, or 21:30 if every step is slow, on a dry, calm, light day at normal road speed. 200 miles work only on a good day. One person alone cannot do it: the window ladders and the pull tests need two.** Every minute is ASSUMED; nobody has done any step.

| Start 07:00, ready to sleep at (all steps slow) | Two people | One, with a helper for those steps |
| --- | --- | --- |
| 100 miles, new ground | 17:19 (21:27) | 19:11 (00:22 next day) |
| 100 miles, anchors waiting in the ground | 16:57 (20:59) | 18:26 (23:24) |
| 200 miles, new ground | 19:53 (00:00 next day) | 21:45 (02:56 next day) |
| 200 miles, anchors waiting in the ground | 19:31 (23:32) | 21:00 (01:58 next day) |

[Every step and every sum](../../sim/moving/results.md). Owners' page: [Moving day on a clock](../../handbook/routines/10-moving-day-sheet.md). Rebuild: `python sim/moving/day.py`.

- **The slow day is what counts for safety.** So the page names the latest moment to stop driving, taken from the slow arrival. After it, nobody sleeps in the house. It holds only dry, calm and by daylight: with wind and rain after dark the first arrival study gave 344 minutes for two and 603 alone as the middle, with the older drive machine. So the older rule, 5 hours before sunset, comes first.
- **What makes the day long:** leaving takes two people about 4 hours, of it one hour for anchors, ladders and prop, which must stay until everybody is up. Arriving takes about 4 hours, mostly anchors.
- **What was moved to the evening before:** boxes, dosing machine, harvest, waste tanks, water heater off. Ground panels too: in the morning they are wet with dew and may not be touched.
- **Six anchors, only on firm, dry ground up to 4 degrees; on wet, soft, steeper or icy ground nobody sleeps there,** because the ten asked for there have no places on this house (strap bracket study and coordinator, 2026-12-25, provisional). A storm of 45 m/s is not shown to be held. The truck carries six. So have a second place in mind: the ground may turn out wet.
- **Heat:** above 30 °C forecast, drive in the morning, 5 hours at most, garden glass covered. Two people who start at 05:00 are on the road at about 08:30; stopped by noon, that is about 130 miles.
- **Rain, dark, wind, an anchor that fails:** not in the times. In wind or on wet ground the anchors come before anyone goes in.

## Where the minutes come from

Arrival, and 18 minutes for switching off and measuring volts, ladders off the rack and water for the garden. It counts on a battery driver that is not chosen, straps that hang on the house, and a pull test under a tripod, 13 minutes an anchor with both people there (`anchor-stand.md`, branch `gate4/anchor-stand`), so two people lose most of their advantage; with today's drive machine it takes clearly longer: `reports/gate-4/fast-setup.md` and `faster-anchors.md` (branch `gate4/anchor-rule`), garden: `garden/moving-day.md` (branch `gate3/garden-moving-day`). Leaving: our own guesses, except four steps named in the table. Road: 45 mph on average, a stop of 20 minutes every 2 hours, 10 minutes for wheel nuts (ASSUMED).

## Open

- How the weight on the hitch is read at a public scale: it needs the truck's own loaded weight from before.
- Where the empty house may stand overnight on the way. A first sum, coupled to the truck with nobody inside, exists but is not reviewed, and SAF-17 does not allow it.
- That the garden's pumps work with tanks so low.
- **A separate reviewer had 14 findings** on this, the rear axle and the ladder hooks; the worst: the latest arrival held only for dry daylight, no wind or scale limit on the sheet. All acted on, not reviewed again.
