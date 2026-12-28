# Wiring: hot water waits for cold, boxes over the rear door, cables through the wall

2026-12-27, second state, on `gate3/climate-draft12-mended` (house draft 12 with the newest plumbing, climate and garden). A reader's findings on the first state are mended here, and the lists of plumbing and garden are wired in. Answers wiring's list in [plumbing-open-points.md](plumbing-open-points.md) and the open point 1 of [draft 12](../gate-2/house-draft-v12.md). Wins over [wiring-warm-trays.md](wiring-warm-trays.md) and [wiring-night-water.md](wiring-night-water.md) where they differ. Sheets E3, E4, E5, E8, E9 from `electronics/power/wiring.yaml`; places in `electronics/power/rear_boxes.yaml`. **Design stage: logic SIMULATED on the plan as written, places CALCULATED against the drawing, trial on real parts still to come.**

**Newer, 2026-12-28:** a second cold pressure switch, lights, one bar over both lockable switches: [wiring-last-points.md](wiring-last-points.md), section 5.

**Result:**

1. **Both hot valves now rest shut and open only once lamp, house valve, cold side and pump side are ready.** No single **electrical** fault leaves hot water running on without cold, by day, at night, or in the morning after a night on battery. A check valve or a hot valve that sticks by itself is a plumbing fault and stands outside this list; the scald trips are there for it. **Hot water stays forbidden until a trial with a thermometer at the tap has passed; SAF-18 stays unmet.**
2. **The electric boxes move over the rear door,** between the two climate units: nothing stands beside the way out any more, and nothing in the leak fans' air. The shelf that storage still books there left with floor plan 4. Each box has a switch that can be locked.
3. **Each cable has its own place in the wall hole of its own unit;** the tubes go.
4. **Weight: +1.4 kg in the house's list,** 0.4 of it tray cables that were missing. **The likely sum is then 5,670.5 of 5,670 kg, 0.5 over;** plumbing's 5 L vessel at the heater would bring it to about 5,670.0. See [Weight](#weight).
5. **The leads of the loose ground panels bring half a kilogram, not five.** My earlier figure was wrong.
6. **New by wire:** a FILL button and two rinse buttons, the garden's feed pump, its lamp and its top-up valve off at the 3% gas warning, a 4 W cord at the rear tank's overflow.

## 1. Hot waits for cold

| Line | What | Changed |
| --- | --- | --- |
| 917 | "Water is wanted" | also by PS-103 on the hot main, left out asleep on battery; holds 55 s |
| 920 | the same, 5 s longer | new: feeds lamp, house valve and pump, so hot shuts first **at the end of an ordinary draw** |
| 921 | KZS, "house valve stands shut" | new, from end switch ZS-102 |
| 922, 923 | KHW, "hot may flow": wanted, lamp lit, PS-102 at 1.3 bar or more | new |
| 907, 908 | hot valves A and B | KHW in both; B also waits by contacts of its own until the house valve has left "shut" **and until PS-101 says "the pump side has pressure"** (back at 0.5 bar, gone at 0.3), and rests asleep on battery as before |
| 915 | lamp | also burns by itself whenever the house valve has left "shut", with the water chain latched too. At the 3% gas warning it stays dark, as before |
| 905 | main valve at the tank | the program's "taps" contact added |
| 494 to 497 | to the program | house valve shut; hot may flow; cold is there; filling |

**All 1,958 single faults tried,** each at rest, then a hot tap opens, by day with water in the supply and without, in a night on battery, and **in the morning after it:** pressure tank used up, main valve still opening, pump at rest, knob before tap and tap before knob, the fault before, in or after the night. The first state left hot alone there for up to 25 s with PS-102 or KHW stuck; PS-101 closes that.

| What is left | How long | Shown by |
| --- | --- | --- |
| Wire 921 broken, or the contact of KZS in 908 stuck | the moment the house valve takes to open, about 0.3 s, with the cold side still under pressure. Held shut by a full waste tank, "taps" off, smoke or Travel, it keeps hot shut too: KHW waits for power at the house valve (KHV) | the first: the lamp burns at rest. **The second shows nowhere:** try it twice a year. **With 921 broken the lamp's 28 W go on all night, more than a night on battery has to spare;** the program names it (494) |
| PS-102 stuck on "there" or KHW stuck, **and** PS-101 stuck too, with no water in the supply: three things | until the tap shuts | 495, 496; PS-101 only by the yearly check |

Behind all of it stand both scald trips at 46 °C. They share nothing with the new parts but the row they sit in: a stuck helper relay leaves both trips working (tried).

- **When something stops the water in the middle of a hot draw** (leak, smoke, frost, full waste tank, "taps" off), the house valve goes first. Hot follows once it reports "shut": a fraction of a second, with the cold vessel still charged. It belongs into the trial.
- **A house valve stuck open,** with the lamp dark all the same: in a refrigerant leak, with one gas fan at a unit without air, after smoke, carbon monoxide, battery gas or fire outside, on "Travel", with both halves off, and with supply A gone. The pump rests then; the main valve stays open, except on "Travel" and without 24 V, and the tank lies below the taps. The pressure tank can still push up to 2 L past the dark lamp. **Rule for all of these: no tap until the reset, then run each tap for a minute.** It belongs on the panel and in the handbook.
- **In every other state a house valve stuck open** has the lamp on by wire, the program opens "taps": pump, main valve and house valve off, message "use the canister".
- **At night on battery** the pump rests, so an empty pressure tank is an ordinary state. Hot valve B therefore rests too, and only cold taps work.
- **PS-103 stays unplugged until hot water is released.** An empty hot main, as with today's empty heater, calls for water without end: the lamp would burn all day. Later the same can come after a scald trip; "water is wanted" for 15 minutes then tells the program (480).
- **By day the two hot valves draw nothing between draws,** 16 W before. The yearly sums still count them: a small reserve.
- **To buy:** PS-102 with one change-over contact, "there" from 1.3 bar rising, "wanted" from 1.0 falling; PS-103 the same marks; PS-101 with **two** contacts, 0.5 and 0.3; the pump works from 2.0 to 2.7 bar. ZS-102, the end switch on XV-102, and FS-102. All for milliamps. **XV-102 is bought only with an end switch and at most 0.05 bar lost at 6 L/min.** Two taps open together draw more than about 6.3 L/min: hot then rests until one closes, so **hot may come and go;** the trial measures it. Four timers: 55 s, 5 s, 4 and 10 minutes. Scald trips that keep tripping with the reset button held, **stay tripped through a power cut,** and have a second contact at 40 °C. The 4 and 10 minute timers start with each new press; a second press while one runs changes nothing.
- **The heater's two water guards** LS-103 and LS-104 stand in its line 503 now.
- **T49 is the mixer's outlet,** under 49 °C. The first state called it the heater's outlet, and with "the tank was at 60 °C" beside it hot water would have stayed locked for good.
- **Leak tapes:** the row in E9 names all places now; every place in the same loop, so no new relay. **Frost sensor TS-107 of the front corner** is screwed to the metal between both valves.

**Trial before anybody showers:** board with real switches, then a hot draw from rest, thermometer at the tap, ten times; the same with PS-102 bridged, with the waste switch open and wire 921 off, with the house valve unplugged and with the pump off. Passed when the tap stays under 46 °C.

### Buttons for filling and for the rinse after a scald trip

| Button | What it does by wire | What ends it |
| --- | --- | --- |
| **FILL** (924, 927) | For 4 minutes the pump runs past its low-pressure guard and hot valve B opens for cold water through the by-pass, only while both scald trips are well. For 10 minutes hot valve A stays shut, the water heater off, and the top-ups of cup and garden rest | Timers. **Shut every hot tap before the ten minutes are over,** or it turns hot by itself once the heater is warm. A jammed button gives four minutes once, and once more after each power cut; the pump then waits for the hand reset of the water chain. Leak, 15 minutes of pumping, empty tank and frost still stop the pump |
| **RINSE 1** (924) | House valve may open though trip A stands; hot valve A shut; both top-ups shut, so the meter counts this water alone | 10 minutes or a power cut. A leak only stops the water; after its reset the rinse goes on where it was. After a power cut the chain wants its own reset first, with all nine drain knobs shut |
| First half done (925) | Knob DV-107 open, 2 L run, by-pass let go for 10 s, three probes under 40 °C by wire | one probe that rises |
| **RINSE 2, held** (908) | Works only after the first half, with the knob shut: opens hot valve B for 1.5 L | letting go |
| Reset of both trips (926) | Allowed only after all of it, by-pass let go. Then hot valve A can open again | |

- **Litres and the 10 seconds are counted by the program,** as the plumbing page needs a meter for them; its two contacts rest open when it is dead, and hot water then stays off. Probes, knob, by-pass and order hold by wire.
- **All 1,958 single faults tried in both:** with both trips tripped hot valve B stays shut through the whole first half. **With trip A tripped alone** (then the coil may be hot and trip B dead) neither FILL nor a button or knob in the wrong order opens valve B; the first state let a slug of up to 1 L at 65 °C out there. What is left: a stuck contact in 908 together with a dead trip B and a wrong button. If FILL is pressed in a hot draw with cold water present, a fault can leave it an ordinary hot draw, with both trips at work. The three purge valves are opened by hand, they have no wire.
- **For the people:** everybody 2 m from the outlets under the house first, as on the [plumbing page](../gate-2/plumbing.md).
- **FILL for more than five minutes** means that the relay is stuck and nothing guards the pump against running dry: line 497 tells the program.

### The garden's water in the rear corner

Feed pump P-501 and lamp UV-501 (line 440) and the top-up valve XV-104 (910) now hang on KSPK1 and KSPK2, like drinking pump, lamp and dosing machine: off together at the 3% warning, and while one gas fan stands. The garden's leak tape and the switch of the drain valve HV-106 stop all three; the tape stops the garden's loop pumps too (438). The tank stands over the water bay, so the bay's tape stops them as well: XV-104 through the house's water chain, P-501 and UV-501 by a contact of the tapes themselves. P-501 comes back when the tape is dry, XV-104 after a wet house tape only by the hand reset. Low pressure or a full waste tank leaves the plants fed from the 25 L. A wet garden tape stops the dosing machine as well, because it opens the feed valves (425).

### Rear dirty tank's overflow

Line 320: a cord of 4 W, 0.35 m, for 48 V on half B, with a thermostat of 3 °C at the bare end and a heat fuse. It runs in frost only, so the night sum at +10 °C leaves it out. The new contacts for the garden add 0.2 W of relays all night (62.2 for the 62 counted, 3 Wh of about 80 to spare): bedtime stays 94.4% of 95. If half B is dead or saves itself, the end is cold and the tank's "full" switch is what is left.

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
- **The shelf over the rear door** (x 4,426 to 4,676, y 620 to 1,450, z 2,110 to 2,400) would overlap both boxes by 71 mm in height and break climate's rule of free air above the units. **It is out since floor plan 4** (`interior/short/plan.py`) and draft 12 rightly leaves it away; only the storage list still puts 40 L and 9 kg there. **Proposed new places,** by that list's free room: filters and a little more in the kitchen row (14 L, 2 kg), laptops and camera in the linen cabinet (17 L, 5 kg), cables under the stairs (5 L, 1.5 kg), 4 L of light things on the shelf over the bath (0.5 kg).
- **Two switches instead of one,** one in each box, each with a padlock. So the last part that both units hung on falls away, and one box burnt or wet leaves the other unit. **What stays shared: KYR's short cable between them.** Price: whoever works there has to lock both. **With one locked, the other feed still reaches KYR and the lower tray.** Label on both lids **and outdoors beside the units:** "Units and trays have TWO feeds. Lock BOTH switches, then test."
- **Glands sit in a free band between both rows,** 40 high, three on the outer and two on the inner side; the cables turn down to the wall strip beside the box.
- **Height:** the switches' middle at 1,999, a handle turned up a little higher; the usual limit is 2.0 m ([ECMag](https://www.ecmag.com/magazine/articles/article-detail/how-high-is-too-high-height-limitations-for-switches-and-circuit-breakers)). The upper row needs a step, with the door shut. An electrician judges it.
- **Aluminium sheet,** 1.0, lids 1.5, edges rounded by 6, lids screwed.

**The climate side** ([climate's answer: yes to building here, with conditions; filling waits for the heavy-gas test](climate-draft12.md)):

- **Air:** the fans blow down from z 1,871; the boxes start at 1,936. The units blow forward from z 2,007 and draw from above: 120 at the sides stay free.
- **Leaking gas:** it is heavier than air and falls into the trays, whose ends lie 70 beside the boxes. The boxes stand over no tray and hold back no gas. They were under the garden unit's tray before, beside its fans.
- **Sparks:** 5 mA switches, KYR and handles may spark. So: boxes closed with a soft seal, no vent holes. The garden unit's pipe hole is 713 away to its edge, the rooms unit's 240 to its edge; its joint sits on the far side of that hole (pressed and permanent; a screwed one is forbidden indoors, [climate-draft12.md](climate-draft12.md), section 4). **Climate says yes to the 240 mm and to the cables, on conditions:** joints at least about 400 from the boxes; each cable in one piece from box to outdoors, no splice over the trays; no gap in a box that a 1 mm wire gets through; cables flat on the wall strip, 5 over the tray's lip; smoke test and heavy-gas test with both boxes in place; gas valves shut until climate's step C5.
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
| **First state together** | **0.0** |

**This state, line by line:**

| | kg |
| --- | --- |
| Tray power and eye cables, 0.54 drawn, 0.15 booked | **+0.39** |
| Six relays more in the plan (KR1, KR2, KFL, KHV, more contacts on KR1, KSPK1 and KSPK2), CALCULATED | +0.37 |
| Timers of 4 and 10 minutes | +0.16 |
| Three buttons 0.06, switch at the by-pass handle 0.05 | +0.11 |
| Leads for PS-101, buttons, by-pass, end of the coil | +0.10 |
| Leads for the garden's tape and HV-106 | +0.05 |
| Overflow: cord, lead, thermostat, fuse | +0.20 |
| Feed pump, lamp and top-up valve: wire to the rear corner instead of the stairs, about the same length | 0.0 |
| **Together, ASSUMED where unmarked** | **+1.38** |

**Counted once now:** PS-102 and FS-102 stand here, in the 1.3 kg of [DEC-069](../../decisions/DEC-069.md); PS-103 and ZS-102 stand in plumbing's 1.81. Plumbing has taken its second count of 0.2 out already, so nothing more comes off. PS-101 and the third probe TS-109 are plumbing's.

**The sum:** 5,669.1 (draft 12 with plumbing, climate, garden) + 1.4 = **5,670.5 of 5,670 kg, 0.5 over,** before the entry steps. **Recommended: plumbing's 5 L vessel at the heater, 0.5 less (product still to be found), makes 5,670.0.** All of it is a sum of ASSUMED parts: the scale decides. The house's middle weight stays over the limit as before.

**Tray cables:** 4.0 m on the rooms' side and 2.4 on the garden's. The units' power, 0.8 kg, belongs to the 18 kg of "house wiring".

**Loose ground panels' leads (W08): the 5 kg of my earlier note hold no longer.** Cord and leads are 13.5 kg in the list, and the owner's plan already takes 13 of them out, by shorter runs and by the truck ([DEC-072](../../decisions/DEC-072.md)). **About half a kilogram is left.** Taking it costs the ground panels: new leads before they could ever be connected, which is forbidden for now anyway.

## For the others

- **CAD:** both boxes, their contents and label by `rear_boxes.yaml`; old boxes, large switch, its label and both tubes out; eight cables with clips, bushes and loops.
- **Interior:** take the shelf over the rear door out of `storage.yaml` and `light.yaml`, give its 40 L the places above or better ones.
- **Garden:** a place for the switch of HV-106 and its cable.
- **Shell:** four screws a box into plates over the door, 2 kg a box at most.
- **Plumbing:** the contacts to buy above, two at PS-101, a switch at the handle of HV-102, both contacts at DV-107; the 5 L vessel; places for the three buttons.
- **Control program:** lines 494 to 497; contacts RINA and RINB for the rinse, and `ASK.FEED` for P-501 with its lamp; "no tap until the reset" for a house valve stuck open beside a dark lamp; "taps" now also shuts the main valve; house valve not shut without a wish for water: taps off, "use the canister"; "cold is there" for minutes with the house valve shut and water flowing: taps off; KHW in at rest: hot water off, call.
- **Shared numbers:** the 1.4 kg above and plumbing's 5 L vessel; two lockable switches instead of one; tripped cut-out has its alarm; SAF-18 waits for the trial only; failure rows: KHW stuck, KZS's contact in 908 stuck, one switch locked and the other forgotten, an empty hot main that calls (all in: FM-W40, W41, P35, W42); [DEC-077](../../decisions/DEC-077.md).
- **Handbook:** twice a year: house valve unplugged, hot tap open, nothing may run. PS-101 plugged out with a hot tap open: hot has to stop. Page for filling and rinse with the buttons.

## Checks

- Start lock as walked before: same fingerprint, 8d0f484bf57d36ea. 238 relays and contactors (232). Power equipment 163.8 kg (163.4).
- **A fresh separate reader (Claude)** found nine points and stopped all three parts as first written: hot water without cold in a night on battery, an empty hot main that calls for ever, glands without room, two cables that ran into the pipes outdoors, and five smaller ones. All are worked in or named.
- **A reader of the collection** found the morning after a night on battery, the shelf and the dark lamp's states; **a second fresh reader (Claude)** read this state: nine points, the worst in the new buttons (with trip A tripped alone FILL would have sent the hot coil to the tap). All are mended or named. **These last mends are read by their author only.** A licensed electrician still has to read all of it.
- **Tests,** whole suite in parts: 3,215 passed, 9 skipped, 1 failed. The failing one, `test_release_never_clears_the_read_only_mark_itself`, needs a user without root rights, which this cloud lacks. Three others failed at first and passed on their repeat: two sums that grew with the new relays (one 24 V supply alone 428 W instead of 427, relays at night 62.2 W instead of 62.0, bound raised from 62 to 62.25) and the list of decisions.
