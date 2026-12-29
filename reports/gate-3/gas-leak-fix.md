# A refrigerant leak above the dosing machine: three fixes compared

**Newer, 2026-12-28: [rear-wall-leak.md](rear-wall-leak.md)** has the breathing limit, the landing, the order of the fans and why no shut-off valves of our own are fitted.

**Newer, 2026-12-27: [climate-draft12.md](climate-draft12.md) adds** the garden's tank under one leak fan (47% in the middle with it, 67 with one fan dead), the joints' places and more points for the gas test.

**Newer on damp air, 2026-12-25: [garden-dryer.md](garden-dryer.md) wins.** The owner asked to keep looking for a dryer. The climate units and the fresh-air exchanger dry the house with a better control and full garden lamps; garden fan 60 L/s. **The units' fans then run far more often, so the leak with the fan on (table below) is everyday running and must be tested first.** The dryer section below is history. The trays stand as written.

**Newer on the fans, 2026-12-26: [drying-duct.md](drying-duct.md).** A newer fan of the same size gives 118 L/s at the garden's unit and 148 at the rooms' unit on paper, instead of 106 and 134; 110 are asked. SAF-25 stays unmet.

**Choice, PROVISIONAL: a small sloping tray with fans in it under each climate unit. It is the best way to test next; its safety is still to be shown.** It weighs about 1.5 kg more than the loose fans it replaces, its parts can be bought, it blocks no way out, and it changes neither the floor plan nor the gas. On paper, if the tray catches the gas and the leak takes a full minute, the gas is too thin to burn below it, even with one fan dead.

**Some leaks stay unsolved. SAF-25 stays UNMET.** With every fan dead the tray is somewhat worse than none (101% of the burnable limit at the pump instead of 82). It does nothing for gas that the unit's own fan blows out in front; that can come close to burning when this fan runs slowly. No unit's valve is opened before the smoke and gas tests. Nothing is built, bought or tested.

**The dryer gets no place: the garden and the space under the floor are both ruled out.** The first build goes without one, provisionally, and misses the humidity rule SYS-004 (77 to 94% of the hours).

**A separate reviewer read the first version** and found ten mistakes; the worst was a dryer box under the floor that hit the frame. All are worked in; the corrections still need a second reading.

CALCULATED by hand (`sim/moisture/leak_tray.py`), heat and damp SIMULATED (`sim/moisture/short_house.py`), inputs mostly ASSUMED. x from the front, y from the sun side, z from the floor, mm; floor plan 5 (5844de14).

## The danger, as it stands

Gas (R-454B, 0.49 kg in each unit) falls from the rooms' unit onto the person at the dosing machine's screen, the water pump and the ultraviolet lamp: 82 to 96% of the burnable limit on average, 115 to 135 in the middle, if all of it comes out in one minute. The fans drawn stand flat against the wall, 60 deep, and can neither reach the gas falling 140 ahead of them nor breathe.

**What can light it?** Less than we feared, but still something. In [tests with four such gases](https://www.mdpi.com/1996-1073/14/1/121) flames, matches and a wire at 740 °C did. A plug pulled under load, a light switch, brushed motors, a hair dryer, a toaster and a hot plate at 540 °C failed to light it (SOURCED). R-454B itself is still to be tested, the source tried only its two parts R-32 and R-1234yf and a near relative; relays are still to be tested. **So flames, matches and glowing wires near the units matter most.** We still cut every spark; this is a second line, and the first one stays. When this gas burns it makes a poisonous acid.

## The ways

| | **A. Tray with fans** | B. Another place for the unit | C. Gas that is non-flammable, R-410A |
| --- | --- | --- | --- |
| Below the unit, its own fan off, all gas in one minute | 25 to 31% of the limit, 41 in the middle; one fan dead 31 to 41, 56 in the middle. **Without: 82 to 96 at pump and hands, 280 at the face** | unchanged, or moved onto somebody else | non-flammable |
| Weight | **about 1.5 kg more** than the 4 kg booked for gas fans | 0 | **7 kg more** (units 77.8 instead of 71.2), gas sensors stay |
| Cost, both units | about $400 (200 to 900), ASSUMED; the fans about $30 each | 0 | [$582 each](https://hvacsupplies.com/products/cooper-hunter-9-000-btu-olivia-single-zone-wall-mount-minisplit-heat-pump-system-r410a-115v) (SOURCED) |
| Can be bought | fans yes; tray made of sheet by any metal shop | | **both sellers read today are sold out;** an earlier page found a third with stock. Only stock made before 2025 is allowed, forbidden in New York, open in Washington. Others would be unable to build the house again |
| Ways out | none touched. Underside at z 1,870 over the machine's screen: people over about 1.80 m stoop | see below | none touched, but **1.12 kg in each unit** can take the air away low down; all mixed, 11% of the limit for people in the rooms, 35 in the bed space (earlier sum) |
| Other sparks | none new; brushless fans | see below | the same, except that they no longer matter for this gas |
| Verdict | **chosen** | **no place exists** | **out,** unless the gas test fails for good |

**Why B fails.** The rear wall is 2,146 wide. Between the two units 627 are free, a unit is 729 long; 150 have to stay free above it. The only other spot is over the glass door, a way out. Changing the two about puts the same gas over the same things. Moving the pump, the lamp or the machine is ruled out by the settled floor plan, and the person at the screen would still stand there.

**Also looked at:**

| | Reason against it |
| --- | --- |
| Drain pipe from the tray to the outdoors, no fan. The only way that could meet SAF-25 as written | Half-mixed gas pulls with 1 to 7 Pa; wind of 2 to 3 m/s on the rear wall already pushes back with 2 to 4.5. An open hole in winter. Worth a second look only if the tray fails |
| Fan that blows outdoors day and night | 30 L/s cost about 900 W of heat at 25 K |
| Tray **and** a fan outdoors that starts at the sensor | **The next step if the tray alone fails its test.** Takes the gas out of the house instead of thinning it, but starts 10 to 30 s late, needs a flap, a hole and about 2 kg (ASSUMED), and fails SAF-25 as well |
| Refrigerant only outdoors, water inside | about 100 kg more, 208 to 240 V, water that freezes |
| Closed box, long trough | both rejected earlier by reviewers. **This tray is neither:** it leaves the gas unheld, the fans draw it out all the time, and the unit hangs free |

## The tray

| | Rooms' unit | Garden's unit |
| --- | --- | --- |
| Pan, sloping to the fans, lip at z 1,950, underside at 1,935 or higher | x 4,416 to 4,676, y 0 to 809 | the same x, y 1,337 to 2,146 |
| Fan box under it, underside z 1,870 | x 4,516 to 4,676, y 80 to 660 | x 4,516 to 4,676, y 1,600 to 2,090 |
| Fans, 140 mm, blowing straight down | **4** | **3** |
| Air: all running / one dead / two dead | 134 / 106 / 74 L/s | 106 / 74 / 38 L/s |
| All gas in one minute, below the fans; in brackets with the gas already in the room | 20% (25) / 25 (31) / 36 (41) | 25 (31) / 36 (41) / **70 (75)** |
| All gas in half a minute, all fans | 40% (46), 62 in the middle | 51% (56), 76 in the middle; **one fan dead 107: it can burn** |
| Weight: tray, brackets, grille, contacts and fans | 2.7 kg | 2.3 kg |

- **How it catches:** the pan's lip stands 60 ahead of the unit and 48 under it, and the pan reaches 50 past the unit's free end; at the wall end it touches the wall. The fans draw about 1.3 to 1.6 m/s of air inward through that gap. Gas sliding down the unit has to cross it. **Only smoke and gas tests show whether it does.** If a quarter of the gas gets past, it gives 35% at pump height, 48 in the middle.
- **Fan as an example:** [Noctua NF-A14 PWM](https://www.noctua.at/en/products/nf-a14-pwm/specifications), 38.9 L/s, 2.08 mm of water, 24.6 dB(A), 190 g, 1.56 W, 12 V, 15 to 90% humidity (SOURCED). No splash or fire rating shown for this use. The garden's side stands over a sink: grille and drip edge.
- **Two supplies:** every fan is fed from the 24 V rail and from the gas fans' own battery through two diodes, so that one dead supply stops none. One air switch **at each fan;** one for a group is too few: with one fan dead the group still blows.
- **One fan dead:** warning, both compressors off, hob dead, as with a dead group today. The gas is still in the unit: nobody sleeps there until it is mended, and everybody leaves if a second one dies.
- **The person at the screen** stands with their back to the fan box, in a downward draught of about 2 m/s, and in a leak in gas at 25 to 41% of the burnable limit. **So the rule stays: a service place only, climate unit off, gas fans seen running.** People over about 1.80 m stoop. The limit for breathing R-454B (ASHRAE 34) is **still to be found in a source we can read;** the reviewer remembers about 16% of the burnable limit, which these streams would pass. It has to be looked up before the test.
- **With the unit's own fan on** the gas leaves in front of the tray:

  | Unit's fan | Stream | If a third of the air returns | Middle then, with the room's gas |
  | --- | --- | --- | --- |
  | 147 L/s | 18% | 28% | 45% |
  | 111 L/s | 24% | 37% | 58% |
  | **64 L/s, slow** | **42%** | **65%** | **96%: close to burning** |

  **So the unit's fan is forbidden to run on its slow step** until the gas test has passed with it. Half a minute doubles these figures.
- **The louvre:** the house drawing (`reports/gate-2/house-draft-v7.md` on `gate2/house-draft-v7`, shape of the unit's outlet ASSUMED) shows the stream **touching the lip from 31° down**, half of it at 46°, all of it from 59°. This replaces the 39° first given here. If the outlet slot lies 80 back, it starts at 19°. Heating usually blows steeper, and the opened louvre hangs into the gap. The tray's fans also take in part of the warm or cold stream. **The unit's own drawing and the smoke test decide; this can sink the tray.**
- **Water:** the unit's own drain stays. In cooling the sheet gets cold, so 5 mm of closed foam that is hard to light goes on its underside. A 6 mm hole at the lowest corner, with a leak tape.
- **Heights:** 5 over the glass door's hole, which is little. Whoever stands at the sink has the fan box over the worktop, and only the pan above the head.
- **Noise:** about 33 dBA at 1 m for both, 7 more than the slow 200 mm fans. At the pillow about 26 instead of 19, so the quiet night comes to **about 29.5 dBA; 30 are allowed.** No room is left; measure before anybody sleeps there.
- **Power:** 11 W instead of 6, 0.12 kWh a day more.

**What is cut at the warning stays as it is** (3% of the burnable limit, about 0.35% by volume): pump P-101, lamp UV-101 and dosing machine together by KSPK1 and KSPK2, compressors, hob. **New: no candle, match, lighter or smoking within 2 m of a climate unit, ever.** The figure is ASSUMED; a placard belongs there.

## With every fan off

| | With the tray | Without |
| --- | --- | --- |
| Pump and lamp | **101%, 141 in the middle** | 82%, 115 in the middle |

The gas gathers in the pan and pours out 128 lower, so it mixes with less air. That needs two failures at once: both supplies or all fans dead, **and** a fast leak. A dead fan already switches off compressors, pump, lamp, machine and hob. **This is why SAF-25 stays unmet,** also for a leak faster than half a minute. Nobody has asked the maker or a refrigeration technician.

## The garden front's open slot: 866 cm² is enough

- **The 1,000 cm² were asked when a climate unit was to hang in the garden.** They had to let its gas out. No unit hangs there now, so that reason is gone.
- **For the air it is plenty.** The garden fan's 30 L/s need 0.2 Pa, half covered by leaves 0.8. Even 91 L/s would need only 1.8 and 7.4. **At least 430 cm² must stay free;** look weekly.
- **The floor gap stays closed,** as the interior thread drew it. That is better: heavy gas from the rooms runs along the floor, and the slot begins at 612.
- **Gas drawn in from the rooms:** if the worst floor figure (57%) stood at the slot, the garden would reach 14% in the 30 s before its fan stops, and 25% after a full minute; with 10% at the slot, 4. So on paper it holds, just. The gas test measures it.
- **The price:** with the fan off and its flap shut the slot alone moves about 2.5 L/s. If the lamps stay on, the garden then reaches 36 to 38 °C on the worst days (SIMULATED). **So the garden's lamps go off at 30 °C, by a switch of their own.** They are off at a refrigerant alarm anyway.
- The sensor at the garden's floor stays.

## The dryer: the closed garden is ruled out, and any other place is still to be found

**Overtaken by [garden-dryer.md](garden-dryer.md).**

**The place at the garden's rear end is dropped.** The clearances against fire are missing. The root trays' pipes need the same room over the drinking tank and have none to spare. It cost about 40 g of food a day, and the dryer's heat pushed the garden to 29.6 °C.

**A box under the floor was tried on paper and dropped too.** Ducted, it would be the best for the air: 97.7 to 99.96% of the hours in the band, Phoenix 94.6, garden at most 26.4 °C (SIMULATED). But:

- the dryer read ([AprilAire E050](https://images.thdstatic.com/catalog/pdfImages/65/65a50112-17d2-5204-ba9e-602d9f4dcfee.pdf)) is for indoors only by its manual (reviewer's reading), and its R-32 burns;
- the box I drew hit the web plate and floor bracket of frame 1.1, and was 6 lower inside than the dryer is high;
- 6 to 13 L of water a day would need a pump and a pipe that can freeze;
- 13 kg more than booked and 6 more on the hitch, where 3 are left;
- a fire there burns beside aluminium rails and under the entrance.

**So, PROVISIONAL: the first build has no dryer.** One climate unit dries while the other heats.

| Share of hours with 40 to 60% humidity (95 asked) | Atlanta | Denver | Minneapolis | Phoenix | Seattle |
| --- | --- | --- | --- | --- | --- |
| No dryer, garden lamps at 60% | 77.1 | 94.0 | 80.9 | 93.2 | 87.3 |
| No dryer, lamps full | 52.7 | 92.8 | 63.1 | 91.2 | 58.3 |

- **SYS-004 is missed everywhere.** The house uses 21 to 27 kWh a day, 4 to 12 more than with a dryer and the same lamps.
- **Food falls.** Lamps at 60% take up to 40% of what the lamps grow; the food thread has to count it. In dry places such as Denver and Phoenix the lamps can stay full at little cost.
- **24 kg come off** a house that was about 77 kg over; 59 with this change and the others of revision 17.
- **It needs both units working,** and with one dead, drying in frost is impossible.
- **What would bring a dryer back:** one allowed outdoors or in damp rooms, with a non-flammable gas, or a larger change of the plan. Going back into the cupboard by the front door is forbidden.

**This trades food and humidity for fire safety and weight. It is easy to undo, but the owner should hear it.**

## Number changes for the shared list (entered on 2026-12-25, revision 17)

| | From | To |
| --- | --- | --- |
| Gas fans at each unit | 110 L/s, three of 200 mm | rooms' unit four of 140 mm, 134 L/s; garden's unit three, 106 L/s |
| Gas fans, both sets, with trays | 4 kg, 6 W | 5.0 kg, 11 W; its battery of 0.5 kg as before |
| Climate standby | 22 W | 27 W |
| Unit's fan | any step | slow step forbidden until tested |
| Dryer | 24 kg, 580 W, in the entrance cupboard | none as a machine: -24 kg; climate units and exchanger dry ([garden-dryer.md](garden-dryer.md)) |
| Garden fan | 30 L/s in the plan, 80 asked on 25 December | 60 L/s ([garden-dryer.md](garden-dryer.md)) |
| Garden's lamps | no heat switch | off at 30 °C |
| Garden front's slot | 1,000 cm² | 866 cm² drawn, 430 free at least |
| SAF-25 | asks for one air contact a group | one for each fan; no flame within 2 m of a unit; stays unmet |
| HZ-18 | loose gas fans | trays; all gas caught, one minute: 41% in the middle, 56 with one fan dead; unit's slow fan 96; all fans dead 141 |

## Still open

1. **Smoke test, then gas test,** both with one fan dead, with all dead, with the unit's fan off, on and slow, and with the louvre as it blows in heating. A mock-up needs a unit's empty shell, one tray and four fans. It costs money, so the owner decides.
2. The maker's yes to a tray 48 under the unit; where its outlet slot lies; whether filter and cover still come off. A technician's look. The breathing limit of R-454B.
3. CAD: the two trays. Electrical: an air switch at each fan, two diodes, heat switch for the lamps. Food: the garden with lamps at 60%.
4. A leak faster than half a minute; both units leaking at once.
