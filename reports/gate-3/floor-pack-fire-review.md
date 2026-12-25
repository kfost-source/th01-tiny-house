# Fire reading of the floor battery page

2026-12-25, for `reports/gate-2/floor-pack.md` at 80ea6b9 (branch `gate2/floor-pack`), with the changes its author sent afterwards (pipes moved, open air gap) and `ICD-14-floor-battery.md` at 090dd17. A reading by the bed fire thread, hand sums, no test, **not reviewed by anyone else.** Nothing here says that the battery is safe or fit to sleep over; a fire engineer must judge.

**Result: the place can stay for study. The gas-tight tray cannot stand as drawn, and that puts RoyPow before EPT for fire.**

**Decided since by the project lead, provisional (05:12 UTC):** no gas-tight tray, an open frame with the pipe straight on the battery's own valves. A gas outlet is a must-have. "Nothing opens under the floor" stays, so the weak place at the tray's rear end proposed below is dropped.

## The open frame as drawn: 05:30 UTC

Read: pack page and sheet at 32eeccb, road page at e4ab36d. Sums: `sim/fire/under_floor.py`, CALCULATED, a vent rule used outside its range, review still due.

**1. Grating or plate with fire board? The slotted guard, without board.** One cell's gas (about 210 L) makes the 238 L of air round a half burnable with either; 14 L are enough. What differs is the push if it lights:

| Below the battery | Open, m² | Highest pressure, slow / fast gas, bar |
| --- | --- | --- |
| Plate with board, both side strips open | 0.45 | 0.03 / 0.23 |
| The same, one strip shut by ice or mud | 0.22 | 0.10 / **1.74** |
| **Road's slotted guard, ends open** | 1.12 | **0.01 / 0.04** |
| The same, ends shut | 0.42 | 0.03 / 0.27 |

- **So the ends matter more than the slots.** The 0.35 m² over each cross tube must stay open: no drain, cable, box, jacket or shield there. That is a condition, not a wish.
- **With the cross tubes high, as the pack now draws them,** 0.24 to 0.27 m² stay open below each tube, 0.90 to 0.96 in all: 0.05 to 0.06 bar with fast gas. Still open enough for one cell. The drains behind half A's rear tube stand in the tube's own shadow and take nothing more, but nothing of them may hang below it, and they must not be plastic that burns or drips there.
- **The pocket under the fire floor,** about 30 L between the tubes, has no way out upward. About 2 L of gas make it burnable, and it stays there. No cable joint, switch or plug in it, and nobody reaches under the house after an alarm. A gap of 20 mm over the rear tube would empty it: wished for, not a condition.
- 0.04 bar still lifts the fire floor with about 4 kN a bay, 0.1 with 11. It must be held down against that; the drawing shows only that it hangs.
- Ice, mud and snow close openings. Look before every night; a drift under the house counts as shut: nobody aboard. This is for one cell, not for sixteen.

**2. Would the board have given sleepers time?** In a grass fire of a minute, no: the battery as a whole warms from 35 to about 51 °C. In a tire or car fire, yes for the battery: without it the whole battery is near 130 °C after about 10 minutes (road study: outer cells after 14). But flames also come up the side strips and the ends, and **people must be gone in the first two minutes with or without it.** What gives them time is a siren, not a board.

**3. A burning wheel beside the parked house, people asleep: can't be shown.** Own page: `wheel-fire-sleepers.md`. Both leave by the bed window away from the fire. The battery leaves them time on paper; how soon the window over the wheels breaks is still unknown, and that decides. Without heat sensors at every wheel and a siren there is no time.

**4. Which fire part buys people the least for its weight?**

| Part | kg | What it buys people |
| --- | --- | --- |
| Heat sensors and siren | 2 | The minutes themselves. Most of all |
| Gas pipes with second mouths and jackets | 40 | Without them no way out at all |
| Fire floor, first board and steel | about 29 | 10 to 12 minutes |
| Rail shields, outside and inside | 22 | A bare rail softens in about a minute, inside the time people need; shielded 21 to 35 |
| **Fire floor, second board** | about 12 | From 10 to 12 minutes up to 35 to 39. **Least for people who can walk,** who are out in two |
| Board on the guard | 7 | Nothing they can count on: already out |

**We do not advise dropping the second board now:** SAF-01 asks 30 minutes, it is the time for somebody who cannot get out alone and for helpers, and one board has a straight joint for hot gas. If weight forces it, that is a change of the requirement, for the owner after a fire engineer.

**How thin may the fire floor be?** Minutes until its cold side passes 75 °C at 800 / 1,000 °C, no heat leaving it, because the strips at the edges shut the air gap in a fire (CALCULATED, no test):

| Boards, mm | Whole, mm | Minutes | |
| --- | --- | --- | --- |
| 20 + 20 | 41 | 39 / 35 | **Keep** |
| 20 + 15 | 36 | 31 / 27 | On the line at 800, under it at 1,000: not advised |
| 20 + 10 | 31 | 24 / 21 | No |
| 20 | 21 | 12 / 10 | No |

For MG's missing 26 mm: straps 6, air above the fire floor from 20 to 10, air over the guard from 40 to 30. That adds up without touching the boards, if the road study accepts 30 over the guard.

**The winter cover** closes the ends: only on a parked house with nobody in it, and off before anybody charges. Agreed with the pack page.

## If the pipe does not take the gas: where does it go, and who can still get out?

What the fire engineer must see first. Times the mark for lasting harm (95 ppm for 10 minutes, scaled to 30 s, ASSUMED), all gas in 30 s, light wind straight at the opening. CALCULATED with the rule of `sim/fire/battery_spec.py`, which was made for longer distances than 1.1 m. "Nobody" means: no way out that we can show.

| Product, open frame | Where the gas goes | Who can still get out |
| --- | --- | --- |
| **RoyPow,** pipe blocked at the top, folded or slipped | Out of the second mouth at 3.6 m, if its membrane opens | Front door at the first alarm, still to be shown. Bed window on the sun side 2 to 6 times over the mark |
| **RoyPow,** low run blocked | Out of the weakest joint, **under the floor** | **Nobody.** One cell: bed windows 4 to 15 times over the mark, front door far more |
| **EPT,** no outlet found | **Under the floor,** every time | **Nobody.** The same figures. So it is out unless the maker offers an outlet |
| **Expion360,** no outlet, one small cell | **Under the floor** | Bed windows under the mark; front door 1 to 2 times over it |
| **Expion360,** the fire goes through one battery | **Under the floor** | **Nobody.** 49 to 110 g: bed windows 13 to 50 times over |

**These lines count one cell for RoyPow and EPT. The spread study says: plan for a whole module of 16.** Then even a free pipe is not enough in every case. From the high mouth, one cell a minute: about 31 to 70 ppm on average at the openings, under the mark of 95; all 16 within 30 s: 1,000 to 2,300 ppm, over the 760 that endanger life in that time (CALCULATED, all on one ASSUMED factor).

**An open frame must really be open.** The gas of one cell overfills one floor bay (spread study). Stone guard, tire shield and frost jacket each want to close it; together they would build the closed box again. The guard is a grating and not a plate, and the shield stands on the frame, 20 to 30 mm off, with moving air behind it.

Only one thing could help in the "nobody" lines: being outside and away before the gas comes. No alarm is shown to give that time. RoyPow's switch box, size not published, belongs to the product as well.

## Findings, worst first

1. **The tray is a closed box of our own, and the page does not say what happens if the gas in it lights.** ICD-14 does: 2 to 4 bar, and a duct is no protection against a blast. The page's lid is counted at 16 kPa, a tenth of that or less. It would fail upwards, against the fire floor.
   **Way out to study first:** the pipe sits straight on the battery's own valves, as ICD-14 asks, and the tray round it is open to the air: a frame with stone guard, no gas-tight box. Leaks then thin out instead of gathering. The price: what leaks past the pipe comes out under the house, so the poison sum must be made again for that. **Second way:** the closed tray with its free space filled with mineral solid (ICD-14). Less gas, less pressure, but it is still to be shown how much less.
2. **So RoyPow first, EPT second, Expion360 third, for fire alone.** RoyPow has the outlet and an approval that says cells do not pass it on. EPT needs the closed tray of finding 1, and the test is another version's. That its ship version passed without a duct speaks for the cells, not for our tray. Expion360: no test, and small cells joined by copper bars did pass it on in one US test (spread thread). **Draw EPT if the outside shape serves both, but call it "the shape drawn", not "the working choice".** If EPT's maker shows that the test covers the 48 V version and offers an outlet, they are level.
3. **Count both halves as one fire.** The spread thread withdrew the 25 to 30 °C to spare for the second module in still air or burning gas. The page still counts gas, heat and ways out by halves.
4. **The barrier and the gap. CORRECTED 05:20 UTC after the spread study (`battery-spread.md`, gate3/battery-spread 44ac0c5): the 20 mm of open air go above the barrier, between it and the house floor.** Our first advice, barrier tight under the floor and air below, was the weaker one. With 800 °C on the underside the cold skin has 48 °C after 30 minutes and 76 after 60 with air above, against 52 and 156 tight against the floor; and a screw or joint then heats the floor directly. CALCULATED there, no test. What stays from our side:
   - **From rail to rail, 1,450 mm,** hung on the rails or cross-members and not on the battery, no screw over the battery.
   - **No flame or gas into the upper gap,** or the bare floor has it. The tires stand exactly at the long sides where the gap is open. So its edges get steel mesh and a strip that swells shut in heat, and it is closed towards the front door. Once the strip has shut, the figures without heat loss count: 30 minutes still hold on paper (52 to 60 °C), 60 do not (156 to 207). **Against a tire fire of 60 minutes the floor is still to be shown.**
   - A second gap between barrier and battery is welcome. No blanket in either.
5. **Tires on both sides of both halves.** The shield has a weight (31 kg) but no minutes. We asked for 60, as a tire fire burns long. In a tray without a floor the shield is also the only thing between flame and case, so it has to be counted again with finding 1.
6. **The electrics box "open to outdoors" has no place.** It sparks. Not beside the pipe, its drain cap, or above or beside the tray's open edges.
7. **Pipe folded: nobody sleeps aboard,** as with a blocked one. A switch on the raised pipe, seen at the bed, is worth its weight.

## A third product with an outlet: MG RS230

By the pack thread's reading of its manual, which we have not opened: two units, 23.6 kWh, 16 cells of 230 Ah each, runs at 48 V with the maker's box, outlet for an 80 mm pipe with its own relief, "no thermal runaway propagation between cells" by IEC 62619 7.3.3, no numbers, no report seen.

- **For fire it goes level with RoyPow, and ahead once two questions are answered.** For it: made for a pipe, with written rules for one; smaller cells, 12 to 26 g of hydrogen fluoride a cell against 14 to 32. Open: **where does its own relief open if the pipe is blocked?** If under the floor, it breaks the house's rule. And how many cells were set off, and what counted as passed?
- **Lines in the table above:** the same as RoyPow. Blocked at the top: second mouth, sun-side bed window about 2 to 5 times over the mark. Low run blocked: **under the floor, nobody,** bed windows about 3 to 12 times over. Plan for all 16 cells.
- **The flooding system counts as nothing** until the maker shows a test with it. The air nozzle must not become a second opening for gas under the floor: ask what it is for.
- It has to fit: the pack page gave its height as too great for 300 mm above the road.

**The two power leads** go past the edge of the fire floor, not through it, on the door side, away from gas pipe and openings. Where they enter the house: a steel sleeve, gas-tight, with a seal that swells in heat. Plastic pipes up to the power bay would otherwise be a chimney into the rooms.

## Which way out, for the card and SAF-01

Battery under the middle of the floor burns or gives off gas. Judgment on the sums above, still to be tried, review still due.

| | Pipe works | Pipe blocked, or gas under the floor |
| --- | --- | --- |
| **Awake downstairs** | Front door, door side, at the first alarm. If flame or smoke is there: glass door at the rear, away from the sun-side corner where the pipes stand. **Still to be shown** | The same doors, at once. **No way can be shown** |
| **Asleep in the bed** | Door-side bed window, both people, by the ladder: farthest from the pipes. If jammed or smoke there: sun-side bed window. **Still to be shown** | The same windows. **No way can be shown** |

- **One card for both columns,** because nobody can see from inside whether the pipe works.
- **Nobody sleeps aboard with this battery** until a fire engineer says otherwise. A pipe known to be blocked or folded, or a silent sensor: nobody stays aboard at all.
- **Afterwards:** walk forward past the truck and away, 40 m, upwind. Don't go back in.
- A burning wheel can change the window: then the one away from the fire, which lights up (`wheel-fire-sleepers.md`).

## The pipe blocks at night: our half of the joint answer

**Yes to B, a second mouth on the riser at 3.6 m, closed by a membrane at 4 kPa. D changed. No to C. A not now. And one thing more: a chosen last way out for the tray.**

- **B** covers ice and snow at the top, a slipped joint and a top nobody raised, for about 3 kg. It is an emergency mouth only: by our rough rule a large cell (14 to 32 g of hydrogen fluoride) is there 2 to 6 times over the mark at the sun-side bed window, 6 m away, with the wind straight at it; from the high mouth it is a seventh to a third of the mark. Hot gas rises and the roof edge stirs, neither is counted. Better than a lid that lifts beside the front door, no more.
- **D as proposed comes too late:** pressure rises only when gas is already there. Instead the evening blow test repeats itself through the night, for example every half hour: a small pump outside the gas path blows air in through a check valve, and a rise means blocked. Then the bed alarm sounds and all leave.
- **C, no:** one fault would then reach both halves.
- **A, not now:** 30 kg and more joints against what the repeated test finds as well. It comes back if a frost test shows that the low run ices up.
- **Last way out, for a blocked low run:** today the lid is the weak place, 1.1 m from the front door. Choose the place instead: a membrane in the tray's end farthest from the front door, facing the rear and down, opening between B's 4 kPa and the lid's 16, for example at 8. **That breaks "nothing opens under the floor".** With a blocked run something opens there anyway; the only choice is where. It is not harmless: from the rear edge 1.6 g in 30 s already reach the mark at the front door. With an open frame (finding 1) this point falls away, because nothing can build up.
- **It does not make sleeping above it acceptable.** The rule "nobody sleeps aboard with this pack" stays until a fire engineer says otherwise.

## Which ways out are left?

| Who | First | If that is lost | Weak point |
| --- | --- | --- | --- |
| In bed | Own bed window, 3.7 and 4.9 m from the two halves | The other bed window | Counts on the pipe: a leak under the floor can still reach the windows |
| In the front of the rooms or the bath | Front door, **at the first alarm** | Up to the bed windows. The bath window is not shown as a way out: its ladder has no proven hold, and the frame may be live (ladder thread) | The door is about 1.1 m from the front half. It is a way for the first minute, not after flame |
| At the rear, by table and garden | Forward to the front door, over both halves | The glass door, 719 mm from the jacketed pipes | They walk over the fire. The fire floor is their way out |

**Is that acceptable? Still to be shown, and not to be written as solved.** SAF-40 asks for two ways that share nothing; people at the rear do not have them. What would make it bearable enough to go on studying:

- **The glass door counts again as the second way.** The pipes now stand 719 mm from its opening, jacketed, 77 to 109 °C outside by the author's hand sum. Heat is then no reason to refuse it; a leaking joint or the emergency mouth above would be. The page's sentence "does not count as a way out" should become "not the first way".
- The steps of that door lie behind the rear half: nobody waits on them or walks round by the pipe corner.
- The battery alarm says "battery fire: everybody out now" and names no door. Nobody waits to see smoke. The spread thread's 11 to 23 minutes are the floor's foam, not time to get out; 4 to 5 if all cells go at once.
- The front door's step and landing carry nothing that burns, and nobody gathers there.
