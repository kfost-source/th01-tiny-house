# The bed door in a fire: shut, open, or let it decide?

**Result: let it shut at every smoke alarm, as adopted.** A door that decides for itself would help in a bed fire, but it loses more in all other fires, and those are far more common. At our middle guess of 12% bed fires the simple door is better in every case we ran. With today's bedding and a fast fire it gets close.

- **In doubt since 2026-12-25: the 96% with an open door.** It rests on "with the door open the windows are never lost". A coarse simulation contradicts that: windows lost 54 to 58 s after the alarm (`fire-simulation-yardstick.md`). No new share follows from it. The same holds for every 91 to 96% below in a bed fire with doors B, D and E. The run with the shut door is not out yet.
- **By our sum** the simple door gets both sleepers out in time in 90% of the mixes in a bed fire and 89% in a fire elsewhere. The deciding door: 95% and 85%.
- **The deciding door wins only if more than about half of all fires (47%) start in the bed.** In US homes that share is 2 to 27%, depending on how it is counted. In the worst cases for the simple door the limit falls to 14 to 19%.
- **What helps more than electronics:** a door that really shuts, and a fast sensor in the rooms. With only a light-scatter sensor out there the simple door falls from 89 to 65%.
- **A curtain or an open doorway is worse:** 81 and 55% in a fire elsewhere.
- **"Out in time" is not "unhurt".** In a bed fire the flames touch a sleeper in most mixes: out in time and never touched is 35% with the simple door, 37 with the deciding one, 38 with none.
- **Two conditions:** its holder has its own battery, so that an empty house battery does not shut sleepers in, and SAF-14 allows exactly this one tight door and no other: open in normal life, shut only by smoke or when its magnet lets go, 10 cm² of cracks at most (changed since; it forbade any tight door before).

This is a hand sum with 2,000 random mixes, `sim/fire/bed_door.py`, inputs and sources in `sim/fire/bed_door.yaml` (D1 to D6). No fire program, no test. **Shares are shares of our guesses, not chances of survival, and nothing here says the bed is safe.** SAF-10 stays unmet. For the shorter gooseneck with the bedding and windows of DEC-038. Choice: DEC-046.

## Five doors

Both sleepers out by their own windows before the first limit of SAF-10. With failures: each sensor fails in 6% of fires (D1), the door sticks in 15% (D2), the electronics err in 3% (ASSUMED).

| Door | Bed fire | Fire elsewhere | Together, if 2% of fires start in the bed | 12% | 27% | If nothing ever failed: bed / elsewhere |
| --- | --- | --- | --- | --- | --- | --- |
| **A. Always shuts at an alarm** | 90% | 89% | **89%** | **89%** | **89%** | 90 / 97% |
| B. Never shuts | 96% | 55% | 56% | 60% | 66% | 96 / 57% |
| C. Curtain, drawn at night | 90% | 81% | 82% | 82% | 84% | 92 / 85% |
| D. Decides: shuts unless a sensor at the bed rings first | 95% | 85% | 85% | 86% | 88% | 96 / 95% |
| E. As D, and opens again if the bed's sensor follows within 10 s | 96% | 77% | 78% | 80% | 82% | 96 / 85% |

- **Why the clever door loses:** smoke from a kitchen reaches the bed's sensors soon after those in the rooms. If the first one out there is dead or slow, the bed rings first and the door stays open in the wrong fire: 24% of the time against 16% for the simple door.
- **"Both together, so open it" is worse still.** Smoke from the rooms often reaches the bed within 10 s, so the door opens in 28% of the kitchen fires even when nothing fails.
- **The earlier study dropped the same idea** (`fire-options.md`) because nobody can be sure which alarm rings first. The numbers agree with it.

## How often does the fire start in the bed?

| Counted as | Share | Source |
| --- | --- | --- |
| Mattress or bedding, all US home fires | 1.8% | D3, 6,400 of 350,700 a year |
| Anywhere in the bedroom, all home fires | 6% | D4; the kitchen has 44% |
| Mattress or bedding, deaths in home fires | 12% | D4, D3 |
| Anywhere in the bedroom, fatal home fires | 27% | D5 |

We take 12% as the middle (ASSUMED): what counts here is a fire while people sleep. US figures for trailers name engine and wheels (26%) and the cooking area (8%), but no bed (D6). DEC-038 keeps chargers and heaters away from the bed, which should lower our share.

## What the choice hangs on

| Change | A: bed / elsewhere | D: bed / elsewhere | D better than A above this share of bed fires |
| --- | --- | --- | --- |
| As counted | 90 / 89% | 95 / 85% | 47% |
| Sensors fail in 19%, as battery alarms do (D1) | 89 / 85% | 94 / 78% | 64% |
| Door sticks in 3% instead of 15% | 90 / **95%** | 95 / 90% | 46% |
| Door sticks in 30% | 92 / 83% | 95 / 80% | 48% |
| **Rooms have only a light-scatter sensor** | 90 / **65%** | 96 / 32% | 84% |
| Door needs 20 s to shut | 92 / 84% | 95 / 80% | 45% |
| Door without seals, 200 cm² of cracks | 90 / 84% | 95 / 80% | 42% |
| Ordinary bedding, windows as now | 82 / 87% | 94 / 83% | 28% |
| All fires grow twice as fast | 84 / 78% | 94 / 74% | 28% |
| **Hard start in the bed** (battery, spirit) | 74 / 89% | 92 / 85% | 19% |
| Bedding and windows as now, all fires twice as fast | 74 / 74% | 92 / 70% | 18% |
| Windows as now, hard start | 68 / 87% | 91 / 83% | 16% |
| Bedding and windows as now, nothing ever fails | 81 / 96% | 95 / 94% | 15% |
| **Smoke hangs 0.2 m lower,** as chosen | 76 / 89% | 84 / 85% | 33% |
| The same, hard start | 29 / 89% | 53 / 85% | 14% |
| The same, bedding and windows as now | 55 / 87% | 71 / 83% | 21% |

**So the choice holds at 2 to 12% bed fires, in a hard start with low smoke only just, and is open at 27%.** Good bedding and a bed without batteries make it firmer. No fire simulation will settle it: the owner skipped the fine runs on 2026-12-25. Decide again after a burn test.

## What to build

1. **One simple rule:** any smoke alarm lets the door go. No deciding electronics. **The holder has its own battery,** for the time the house power is off. It warns when that battery runs low, long before it lets go. Only when it is empty does the door shut.
   **The release must work without house power.** A relay on 120 V is dead when the inverter trips, and a door held by its own battery then stays open: 55 instead of 89%. So the release line hangs on the holder's battery and is watched: a broken wire or a dead relay shuts the door and warns. Test it with the house power off.
2. **Two sensors in the rooms as well,** one of each kind, as over the bed. This is new and worth more than any door logic.
3. **A door that shuts:** full travel tried every month with the alarm test, nothing in its track. Published doors failed to shut in 3 to 20% of cases (D2); ours has to be tried.
4. **It must open by hand from the bed side.** It is the second way out.

## Air and warmth behind the shut door

- **It is shut only in a fire, never as the normal night door.** The climate thread's sum, still in review: at -20 °C outside the bed holds 15 °C with its fan and falls to 8 °C without.
- **In a fire people are out within 1 to 2 minutes.** Air is no limit then.
- **After a false alarm, or if the holder lets go because its battery is empty, it is a danger:** the fans stand still and in the second case no smoke alarm wakes anybody. Two sleepers pass 2,000 ppm of carbon dioxide after about 16 minutes and 5,000 after 69, awake after 46 (`fire-options.md`, 10 cm² of cracks). By morning about 25,000, which harms. **So the door's own sounder and the carbon dioxide alarm, each on its own battery, are conditions of this choice,** and a bed window is opened within 10 minutes.

## Weak points

- **The 90 and 96% in a bed fire hang on one smooth smoke layer.** If it hangs 0.2 m lower they fall to 76 and 86%, with today's bedding to 53 and 74. By the sum the open door is never worse in a bed fire, by 1 to 31 points; a coarse simulation puts that in doubt. No simulation fine enough to test this is planned; a burn test would (PT proposal in `fire-simulation-yardstick.md`).
- **People awake in the rooms are left out of the count.** For them a shut bed door is worse, because the rooms fill faster (`kitchen-fire.md`).
- **The time smoke takes to the other side,** 5 to 45 s, is ASSUMED around one set of tests with another kind of doorway.
- Fire elsewhere is one kind of fire with random size and place, not five. Smoke that leaks in is stirred at once. Heat on the door is left out of the count.
- Four sensors fail independently here. One dead cable that silences both on a side changes little in the reviewer's run: 90 / 89% for A, 95 / 85% for D.
- The curtain is a guess. A cloth one can burn.
- Smouldering fires are not in this sum. There the carbon monoxide alarm at the pillow counts, not the door.
- **Check:** for a kitchen fire our sum gives 143 s behind the door and 70 s without, the fire options study 144 and 69.
- **Sources:** the 15% for doors that stick comes from industrial doors, sliding and hinged.
- **Reviewed** by one separate reviewer together with `kitchen-fire.md` and the corrections of `bed-fire.md`. The choice held; power loss, SAF-14, the touched sleepers and the close cases are added because of it. These corrections still need a second review.

## Cloth near the bed (asked by the interior scheme)

Our judgment, not a sum. **Bed curtain:** wool or other cloth only if that very cloth passed NFPA 701, clear of the door's track; it is no smoke barrier. **Wool felt on walls:** Class A as glued on, 1 m or more from hob, breaker panel, charging shelf and battery area. **No open or hanging cloth shelf at the bed:** clothes there sit behind closed fronts.
