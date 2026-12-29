# Moving day: does it fit into one day? (2026-12-25)

**Result: on paper, two people can move about 100 miles in one day, also to new ground: ready to sleep at about 18:15, or 23:05 if every step is slow, on a dry, calm day with sunset after 20:05 (six hours after the stop at 14:04), at normal road speed. 200 miles work only on a good day. One person alone cannot do it: the window ladders and the pull tests need two.** Every minute is ASSUMED; nobody has done any step.

| Start 07:00, ready to sleep at (all steps slow) | Two people | One, with a helper for those steps |
| --- | --- | --- |
| 100 miles, new ground | 18:16 (23:03) | 19:57 (01:30 next day) |
| 100 miles, anchors waiting in the ground | 17:39 (22:16) | 19:01 (00:18 next day) |
| 200 miles, new ground | 20:50 (01:36 next day) | 22:31 (04:04 next day) |
| 200 miles, anchors waiting in the ground | 20:13 (00:49 next day) | 21:35 (02:52 next day) |

[Every step and every sum](../../sim/moving/results.md). Owners' page: [Moving day on a clock](../../handbook/routines/10-moving-day-sheet.md). Rebuild: `python sim/moving/day.py`.

- **The slow day is what counts for safety.** So the page names the latest moment to stop driving, taken from the slow arrival. After it, nobody sleeps in the house. It holds only dry, calm and by daylight: rain after dark means nobody sleeps there. So the rule in hours before sunset comes first: 6 for two, 7 for one with a helper (slow arrival 341 and 417 minutes).
- **Changed on 2026-12-25:** power off and measured before anybody works outside at the house, waste tanks after it; ten minutes later for two people. Hitching only with gusts under 6 m/s in the forecast.
- **Changed again that evening:** 12 minutes to start the two battery halves (START, wait 4 to 5 minutes, BOX), with chocks in and nobody aboard. **Changed on 2026-12-28:** the steps at both doors with their landing rails (DEC-073) have minutes of their own now, 20 to take them off and 20 to hang them, by two people (10 to 35, ASSUMED). So the day is 40 minutes longer. **Still missing: the alarm tests of DEC-064, sixteen devices with ten minutes of listening each, 3 hours or more, by day.** With them nobody arrives and sleeps on the same day; the rule's owner has to say whether one listening time may cover several devices.
- **What makes the day long:** leaving takes two people about 4 hours 20, of it half an hour for straps, ladders and prop, which must stay until everybody is up. Arriving takes a little over 4 hours, mostly anchors.
- **What was moved to the evening before:** boxes, dosing machine, harvest, waste tanks, water heater off. **Changed on 2026-12-29:** the ground panels are out of the design (DEC-093) and the dosing machine's holder stays on, so the evening takes 2 hours 10 in place of 2 hours 50 (ASSUMED); the day's own clock stays as it is, without minutes for the stand that carries the steps.
- **Six anchors, only on firm, dry ground up to 1 degree; on wet, soft, steeper or icy ground nobody sleeps there,** because the ten asked for there have no places on this house (strap bracket study and coordinator, 2026-12-25, provisional). A storm of 45 m/s is still to be shown to be held. Each place keeps its own six; none ride in the truck. So have a second place in mind: the ground may turn out wet.
- **Heat:** above 30 °C forecast, drive in the morning, 5 hours at most, garden glass covered. Two people who start at 05:00 are on the road at about 09:20; stopped by noon, that is about 100 miles.
- **Rain, dark, wind, an anchor that fails:** not in the times. The anchors come before anyone goes in, at every night's stop.

## Where the minutes come from

Arrival: `reports/gate-4/faster-anchors.md` and `fast-setup.md` (branch `gate4/anchor-stand-in-plan`), with a battery driver that is still to be chosen, a pull test under a tripod and the power off first: 222 minutes for two. With one who only watches, 281: their 335 less the 54 the driver saves (CALCULATED). 30 more: 10 for ladders off the rack and water for the garden, 20 for the steps at both doors (`garden/moving-day.md`, branch `gate3/garden-moving-day`). Leaving: our own guesses, except four steps named in the table. Road: 45 mph on average, a stop of 20 minutes every 2 hours, 10 minutes for wheel nuts (ASSUMED).

## Open

- How the weight on the hitch is read at a public scale: it needs the truck's own loaded weight from before.
- Where the empty house may stand overnight on the way. A first sum, coupled to the truck with nobody inside, exists but still needs a review, and SAF-17 does not allow it.
- That the garden's pumps work with tanks so low.
- **A separate reviewer had 14 findings** on this, the rear axle and the ladder hooks; the worst: the latest arrival held only for dry daylight, no wind or scale limit on the sheet. All acted on, second review still due.
