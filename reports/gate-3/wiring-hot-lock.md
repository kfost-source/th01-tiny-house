# Wiring: hot water waits for cold, boxes over the rear door, cables through the wall

2026-12-27, on `gate3/plumbing-open-points` with house draft 12. Answers wiring's list in [plumbing-open-points.md](plumbing-open-points.md) and the open point 1 of [draft 12](../gate-2/house-draft-v12.md). Wins over [wiring-warm-trays.md](wiring-warm-trays.md) and [wiring-night-water.md](wiring-night-water.md) where they differ. Sheets E4, E5, E8, E9 from `electronics/power/wiring.yaml`; places in `electronics/power/rear_boxes.yaml`. **Design stage: logic SIMULATED on the plan as written, places CALCULATED against the drawing, trial on real parts still to come.**

**Result:**

1. **Both hot valves now rest shut and open only once lamp, house valve and cold side are ready.** By day no single fault leaves hot water running without cold. At night on battery hot water rests altogether. **Hot water stays forbidden until a trial with a thermometer at the tap has passed; SAF-18 stays unmet.**
2. **The electric boxes move over the rear door,** between the two climate units: nothing stands beside the way out any more, and nothing in the leak fans' air. Each box has a switch that can be locked.
3. **Each cable has its own place in the wall hole of its own unit;** the tubes go.
4. **Weight: no change** (0.38 kg in, 0.39 out, ASSUMED). **But about 0.4 kg of cables to the trays may still be missing in the house's list,** see [Weight](#weight).
5. **The leads of the loose ground panels bring half a kilogram, not five.** My earlier figure was wrong.

## 1. Hot waits for cold

| Line | What | Changed |
| --- | --- | --- |
| 917 | "Water is wanted" | also by PS-103 on the hot main, left out asleep on battery; holds 55 s |
| 920 | the same, 5 s longer | new: feeds lamp, house valve and pump, so hot shuts first **at the end of an ordinary draw** |
| 921 | KZS, "house valve stands shut" | new, from end switch ZS-102 |
| 922, 923 | KHW, "hot may flow": wanted, lamp lit, PS-102 at 1.5 bar or more | new |
| 907, 908 | hot valves A and B | KHW in both; B also waits by a contact of its own until the house valve has left "shut", and rests asleep on battery as before |
| 915 | lamp | also burns by itself whenever the house valve has left "shut", with the water chain latched too. At the 3% gas warning it stays dark, as before |
| 905 | main valve at the tank | the program's "taps" contact added |
| 494 to 496 | to the program | house valve shut; hot may flow; cold is there |

**All 1,876 single faults tried,** each at rest, then a hot tap opens, by day with water in the supply and without, and in a night on battery:

| What is left | How long | Shown by |
| --- | --- | --- |
| Wire 921 broken, or the contact of KZS in 908 stuck | the moment the house valve takes to open, about 0.3 s, with the cold side still under pressure | the first: the lamp burns at rest. **The second shows nowhere:** try it twice a year. **With 921 broken the lamp's 28 W go on all night, more than a night on battery has to spare;** the program names it (494) |
| PS-102 stuck on "there", or KHW stuck, **and** no water in the supply: two faults | 30 s while the pump runs dry ("low pressure"). **With pump or main valve dead no clock ends it,** only the tap | 495, 496 |

Behind all of it stand both scald trips at 46 °C. They share nothing with the new parts but the row they sit in: a stuck helper relay leaves both trips working (tried).

- **When something stops the water in the middle of a hot draw** (leak, smoke, frost, full waste tank, "taps" off), the house valve goes first. Hot follows once it reports "shut": a fraction of a second, with the cold vessel still charged. It belongs into the trial.
- **A house valve stuck open:** lamp on by wire, the program opens "taps": pump, main valve and house valve off, message "use the canister".
- **At night on battery** the pump rests, so an empty pressure tank is an ordinary state. Hot valve B therefore rests too, and only cold taps work.
- **PS-103 stays unplugged until hot water is released.** An empty hot main, as with today's empty heater, calls for water without end: the lamp would burn all day. Later the same can come after a scald trip; "water is wanted" for 15 minutes then tells the program (480).
- **By day the two hot valves draw nothing between draws,** 16 W before. The yearly sums still count them: a small reserve.
- **To buy:** PS-102 with one change-over contact that says "there" from 1.5 bar rising and "wanted" from 1.2 falling, so that hot stays open while the pump starts at 1.7; the pressure lost in filter and lamp still has to be measured. PS-103, ZS-102, FS-102. All for milliamps. Two timers, 55 s and 5 s.
- **Leak tapes:** the row in E9 names all places now; every place in the same loop, so no new relay. **Frost sensor TS-107 of the front corner** is screwed to the metal between both valves.

**Trial before anybody showers:** board with real switches, then a hot draw from rest, thermometer at the tap, ten times; the same with PS-102 bridged, with the house valve unplugged and with the pump off. Passed when the tap stays under 46 °C.

## 2. Boxes over the rear door

| Place | Way out | Leak fans | Verdict |
| --- | --- | --- | --- |
| Beside the door, as drawn, flatter | switches for a rail need about 70 deep, so 90 is the least | jet 20 mm beside it | out |
| Under the worktop | clear | clear | beside drain and water; out |
| Sun side of the door | the same narrow strip | rooms unit's fans | out |
| In the power bay | clear | clear | works, but nobody at the units sees the lock, and both trays need long lines of their own; second choice |
| **Over the door, between the units** | **3 mm over its hole, over everybody's head** | **over 200 mm beside both fan boxes, and higher than their outlet** | **chosen** |

| mm | x | y | z |
| --- | --- | --- | --- |
| Rooms box | 4,571 to 4,676 | 879 to 975 | 1,936 to 2,181 |
| Garden box | the same | 1,137 to 1,267 | the same |

- **Free:** 120 to the body of each unit, as climate's rule asks, 162 between the boxes. Both trays stand out 260 from the wall, the boxes 105. Tried against the 2,010 other parts of draft 12: nothing else is there.
- **Two switches instead of one,** one in each box, each with a padlock. So the last part that both units hung on falls away, and one box burnt or wet leaves the other unit. **What stays shared: KYR's short cable between them.** Price: whoever works there has to lock both. **With one locked, the other feed still reaches KYR and the lower tray.** Label on both lids **and outdoors beside the units:** "Units and trays have TWO feeds. Lock BOTH switches, then test."
- **Glands sit in a free band between both rows,** 40 high, three on the outer and two on the inner side; the cables turn down to the wall strip beside the box.
- **Height:** the switches' middle at 1,999, a handle turned up a little higher; the usual limit is 2.0 m ([ECMag](https://www.ecmag.com/magazine/articles/article-detail/how-high-is-too-high-height-limitations-for-switches-and-circuit-breakers)). The upper row needs a step, with the door shut. An electrician judges it.
- **Aluminium sheet,** 1.0, lids 1.5, edges rounded by 6, lids screwed.

**The climate side** ([climate's answer: yes to building here, with conditions; filling waits for the heavy-gas test](climate-draft12.md)):

- **Air:** the fans blow down from z 1,871; the boxes start at 1,936. The units blow forward from z 2,007 and draw from above: 120 at the sides stay free.
- **Leaking gas:** it is heavier than air and falls into the trays, whose ends lie 70 beside the boxes. The boxes stand over no tray and hold back no gas. They were under the garden unit's tray before, beside its fans.
- **Sparks:** 5 mA switches, KYR and handles may spark. So: boxes closed with a soft seal, no vent holes. The garden unit's pipe hole is 750 away, the rooms unit's 240 to its edge; its joint sits on the far side of that hole (pressed and permanent; a screwed one is forbidden indoors, [climate-draft12.md](climate-draft12.md), section 4). **Climate has to say yes to the 240 mm and to the cables, which cross the free 120 and pass over the trays along the wall,** and the smoke test runs with both boxes in place.
- **Water:** no drain and no pipe joint above them.
- **A fire in a box** sits over the door. The rear door is the way out from a hob fire: smoke alarm and breakers as before, and an electrician and a fire engineer have to agree.

## 3. Cables through the wall

Boxes, side by side: feed in from above, out at the side towards the own unit. Clips on the wall in the open strip z 1,955 to 1,990, over the tray and under the unit's body, then up behind the body to the hole. No closed channel, which could hold gas. 0.45 m on the rooms' side, 0.95 on the garden's.

| Hole 80 x 80, middle y / z | Rooms | Garden |
| --- | --- | --- |
| Unit's power, 10 across | 570 / 2,127 | 1,990 / 2,097 |
| Tray's power, 7 | 585 / 2,128 | 2,005 / 2,098 |
| Tray's eyes and cut-out, 5 | 598 / 2,129 | 2,018 / 2,099 |
| Maker's cable to the indoor unit, 11 | 613 / 2,126 | 2,033 / 2,096 |

- **Each hole carries its own unit and its own tray only.** The lower tray goes with the rooms unit, the upper with the garden unit.
- **The tube of 16 inside held two cables of the four.** Now each cable lies alone in the foam with 4 between any two, and passes a rubber bush of its own in the outside plate: tighter than a tube.
- **All four lie over the pipes,** because the pipes bend away below or to the corner side right behind the wall. Tried as solids against draft 12 up to 60 below the bend: they meet only the plug they belong in, and in the garden hole two press about 1 into the pipes' soft foam.
- **Outside:** at once toward the sun side and down, a loop 40 lower than the bush so that rain drips off, then tied to the foam of that unit's refrigerant pipes. Cables for sun, water and -40 °C.
- **Needs the hollow behind the units' bodies** that wall units have for their pipes; the drawing shows full blocks. To check on the chosen unit.

## 4. The trays

- **92 W each,** as [tray-fit.md](tray-fit.md) draws them, 184 in all instead of 186. The cord has no cold start.
- **A tripped cut-out calls at once,** in summer too: line 819, a signal contact at each, a chirp and "a warm tray has switched itself off, look before the next frost". A blown heat fuse still shows by the cold tray only.

## Weight

| | kg, ASSUMED |
| --- | --- |
| Timer 0.08, relays KHW and KZS 0.12 | +0.20 |
| Leads for ZS-102, PS-103, the second contact of PS-102, two more tapes, the cut-outs | +0.18 |
| **In** | **+0.38** |
| Both feeds end over the door instead of beside the sink: 1.5 m less of wire in metal | -0.26 |
| Two small switches 0.30 instead of the large one with knob 0.39 | -0.09 |
| Boxes: larger, but sheet of 1.0 and lids of 1.5 instead of 1.2 and 2 (CALCULATED, aluminium) | -0.02 |
| Tubes in both wall holes | -0.02 |
| **Out** | **-0.39** |
| **Together** | **0.0** |

**Found while drawing the cables:** 4.0 m on the rooms' side and 2.4 on the garden's. The units' power, 0.8 kg, belongs to the 18 kg of "house wiring". Tray power and eyes weigh 0.54, and of that only about 0.15 stands in the list (wiring's round of 2026-12-26). **So about 0.4 kg may be missing, and the likely sum would then be 5,670.3, over the limit.** Plumbing's 5 L vessel at the heater, 0.5 kg less, or the panels' leads below would cover it.

Without that the likely sum stays at 5,669.9 of 5,670 kg. The switches PS-102, PS-103, ZS-102 and FS-102 themselves stand in plumbing's 1.9 kg.

**Loose ground panels' leads (W08): the 5 kg of my earlier note hold no longer.** Cord and leads are 13.5 kg in the list, and the owner's plan already takes 13 of them out, by shorter runs and by the truck ([DEC-072](../../decisions/DEC-072.md)). **About half a kilogram is left.** Taking it costs the ground panels: new leads before they could ever be connected, which is forbidden for now anyway.

## For the others

- **CAD:** both boxes, their contents and label by `rear_boxes.yaml`; old boxes, large switch, its label and both tubes out; eight cables with clips, bushes and loops.
- **Climate:** yes or no to the boxes' place, above all to 240 mm from the rooms unit's hole, and to the cables beside the units.
- **Shell:** four screws a box into plates over the door, 2 kg a box at most.
- **Plumbing:** the contacts to buy above.
- **Control program:** lines 494 to 496; "taps" now also shuts the main valve; house valve not shut without a wish for water: taps off, "use the canister"; "cold is there" for minutes with the house valve shut and water flowing: taps off; KHW in at rest: hot water off, call.
- **Shared numbers:** the 0.4 kg above, with one of its two covers; two lockable switches instead of one; tripped cut-out has its alarm; SAF-18 waits for the trial only; failure rows: KHW stuck, KZS's contact in 908 stuck, one switch locked and the other forgotten, an empty hot main that calls; [DEC-073](../../decisions/DEC-073.md).
- **Handbook:** twice a year: house valve unplugged, hot tap open, nothing may run.

## Checks

- Start lock as walked before: same fingerprint, 8d0f484bf57d36ea. 232 relays and contactors (229).
- **A fresh separate reader (Claude)** found nine points and stopped all three parts as first written: hot water without cold in a night on battery, an empty hot main that calls for ever, glands without room, two cables that ran into the pipes outdoors, and five smaller ones. All are worked in or named. **These mends are read by their author only.** A licensed electrician still has to read all of it.
- **Tests,** whole suite in parts: 3,055 passed, 9 skipped, 1 failed. The failing one, `test_release_never_clears_the_read_only_mark_itself`, needs a user without root rights, which this cloud lacks. One wiring test was reworded for the lamp's new parallel contact and passed on its repeat.
