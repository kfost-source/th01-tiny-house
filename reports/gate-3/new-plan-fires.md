# Fires counted on the second floor plan

2026-12-25. Plan: `cad/route/plans/gooseneck-7400.yaml` on `gate2/interior-short`, commit af72790 (still to be reviewed, not in this branch). Hand sum, 2,000 random mixes, `sim/fire/new_plan.py`; method, ranges and doubts as in `kitchen-fire.md` and `bed-fire.md`. **Shares are shares of our guesses, not chances of survival. Nothing here is shown by a test; SAF-10 and SYS-011 stay unmet.** These figures replace the kitchen shares of the first plan.

## Results

1. **The cook stands trapped between table and hob when the table is up: 29%.** So the hob may only run with the table folded away (then 64%). Whoever cooks steps back at the first flame and never waits for the alarm.
2. **Fire at the hob, two people seated: nobody should pass it, layout is right.** Front stool out by the front door, rear seat by the glass door: both out in time in 77%, bent low. Passing the burning hob with the table up: 26%, and none in the bigger fires.
3. **But no door belongs to a seat.** Fire in the front or middle of the power bay: the front stool must go to the glass door (80 to 90%), its near door gives 7 to 26%. Fire at the bay's rear end, right beside the stool: neither is good (55% front, 58% rear with the table down). **The rule is: away from the fire, by the door on your side of it.**
4. **So the way between table and kitchen counts,** in every fire that is not at the hob. It is 396 mm at the hob and 466 beside the rest. A body of 0.5 m gets through only sideways. The table must drop with one push.
5. **No window behind the hob** (below).
6. **Bed: no gain to claim.** The space is 86 mm lower and the sill nearer to the floor: 93% instead of 88 with everything chosen, but 69 instead of 71 if the smoke hangs 0.2 m lower. The bed door still shuts at every alarm: 94% in a bed fire, 88 elsewhere.

## Oil burns on the hob

| Who goes where | Awake, bent low | Upright | Alarm 10 s later, hood on | Smoke 0.2 m lower | Half asleep | Going when they see it, hood on |
| --- | --- | --- | --- | --- | --- | --- |
| **Stool front door, seat glass door** | **77%** | 50% | 65% | 65% | 47% | 90% |
| Both glass door, table down after 5 s | 71% | 49% | 60% | 61% | 47% | 81% |
| Both glass door, table left up | 26% | 26% | 18% | 26% | 16% | 36% |
| Cook between table and hob, the other on the stool | 29% | 29% | 20% | 29% | 17% | 41% |
| The same, table folded away before cooking | 64% | 50% | 49% | 58% | 38% | 76% |
| One in the bath by the front door, one on the seat by the glass door | 82% | 60% | 69% | 71% | 51% | 92% |

- **Worse than the 89% of the first plan:** one of the two starts 1 m from the pan. 100% in fires up to 111 kW, 55% in bigger ones.
- The stool is counted with 2 s to stand up and fold it, the table with 5 s (interior thread, still to be tried).
- Steps missing outside: 71 instead of 77%. The plan has none at the glass door yet.
- The rear seat hangs in front of 340 of the 760 mm of the glass door. If it blocks the door for 5 s: 73%, for 10 s: 68%.

## Fire in the power bay

Same sizes of fire (ASSUMED; an electric fire may grow and smoke otherwise). Awake, bent low, by where in the bay it burns:

| Who goes where | Front end, x 2.30 m | Middle, 2.78 | Rear end, 3.20 |
| --- | --- | --- | --- |
| Each by the near door | 7% | 26% | 55% |
| Both glass door, table left up | 90% | 80% | 8% |
| The same, 5 s lost squeezing past 396 mm | 88% | 79% | 8% |
| Both glass door, table down after 5 s | 86% | 76% | 58% |
| One in the bath by the front door, one by the glass door | 78% | 90% | 90% |

## A table at the front end instead

Proposal of the interior thread, counted again at 04:50 UTC without the wall heater, second seat at x 1,700: `sim/fire/table_place.py`, review still due. Both at the table by the front door:

- Hob 89%, power bay rear end 91, middle 88, refrigerator 71, garden 61 to 70.
- Power bay's front end: open 57; **behind a closed non-burning front** the fire comes out farther back, 72 to 81. Breaker panel open: 48.

**Only if** bay front and breaker panel are closed and non-burning, nobody sits under a refrigerant trough (climate), and the battery in the floor does not lie below: at x 1,690 to 2,538 it would take this door in its fire.

## Two seats at a bar by the glass door

Second proposal of the interior thread, because nobody may sit under a refrigerant trough. `sim/fire/bar_seats.py`, review still due, hob cold. Both by the glass door: power bay's rear end 73%, **refrigerator 9, dosing machine 7 to 38.** By the front door 0 to 55. **No as proposed.** Counted again only with refrigerator and dosing machine in closed non-burning cases with their own cut-off, and once the battery in the floor below is shown to stay below. No phones charging beside the glass door.

## The window behind the hob: decided, leave it out

**No window, screen or shade behind the hob.** The pan's middle is 0.28 m from it. Heat there without a wall between: about 50 kW/m² from a third of a litre of oil (111 kW), 134 from 300 kW (CALCULATED as a point, rough). Cloth and plastic light at about 10 to 20 (ASSUMED), and glass can break. Then the flames reach the outside wall and the roof panels. A metal screen stops no heat.

- **Instead:** a closed wall of non-burning board from the worktop to the ceiling, from the power bay to at least 0.4 m past the pan's middle.
- **The bay's end wall, its underside and the ceiling over the hob need the same.** The bay is 0.56 m from the pan and would get 12 to 33 kW/m². Flames may be 1.5 to 2.3 m high (reviewer's estimate), the ceiling is 1.54 m above the worktop.
- The board must also keep the foam behind it under 85 °C: still to be calculated.
- **A smaller window over the sink: still to be decided.** Even there a 111 kW fire sends about 16 kW/m². Without one the plan is simpler.
- The open window that the hood needs (SAF-23) must then be another one. To be settled with climate.

## Under the power bay: tins and jars, nothing else

Drawers right under the inverters and 0.3 m from the front door may hold **tins and glass jars only.** No flour, rice, pasta, oil, paper or plastic boxes: about 200 MJ of dry food (interior thread's estimate) would burn beside the main way out and below 85 kg of electrics. Closed metal on all sides, top too, and no air opening of the bay covered. The bay's own underside stays the fire barrier; none is proven yet. Oil stands in the kitchen row, as far from the hob as the row allows, never above it.

## Stairs with a last step of 457 mm

The bed's seconds do not change, because sleepers leave by their windows. By the stairs a last step of that height costs about 3 s a person (ASSUMED): middle 48 instead of 45 s to the road. That is no advice for it: in the dark such a step is a fall, and SAF-36 has its own limit.

## What the plan must keep

1. The hob runs only with the table folded away. The front stool folds up by itself, like the rear seat.
2. Nothing on the floor between table and kitchen. The table drops with one push and stays down.
3. Table edge 0.75 m from the pan's middle: nothing that burns easily on it while somebody cooks.
4. Both doors open with one push, 89 N at most, fixed steps, a lamp.
5. Proposed words for the card: "Go away from the fire, out by the door on your side. Bent low." Agree on a meeting place outside: two people who leave by two doors cannot see each other.

## Weak points

- Starting points and ways are read from the plan, still to be tried. The fire is a point, flames do not lean, nobody stumbles or goes back for the other. Battery place is open and not counted.
- **Reviewed** by one separate reviewer, 8 findings, all acted on. The worst: ways drawn through the table and the stool, and a cook standing inside the table, 59 instead of 29%. The corrected ways, the drawers and the stairs still need a second review.
