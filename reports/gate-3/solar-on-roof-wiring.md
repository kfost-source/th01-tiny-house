# Wiring with solar panels on the roof only

> 2026-12-29. Follows the owner's decision [DEC-093](../../decisions/DEC-093.md): six panels on the roof, nothing on the ground. **On paper; an electrician still has to judge it.** Data: `electronics/power/system.yaml`, sums: `size.py`, `roof_split.py`.

## In short

1. **The ground panels are out of the power files:** both ground strings, their leads and inlet, two controllers, their guard's line, their cases in the tables.
2. **The files still counted five panels on the roof. Now all six are placed:** four on half A, two on half B, two in a row everywhere.
3. **Two small solar controllers in place of four.** The highest voltage from the roof falls from 183 to 122 V.
4. **Days without a hookup rested on a switch that no drawing holds.** With the third row of panels fixed on half A, a house without a garden needs outside power on 5 to 11 days fewer in three cities and on 6 and 9 more in Phoenix and Atlanta. With the garden's machines running it is 3 to 50 days more (section 2).
5. **Weight: about 2.2 kg less than the shared list holds,** with the small controllers; 6.2 more than it holds if the type that detects arcs is bought.

## 1. Which half gets which panels

A row is two panels; the 150 V controllers take two in a row, and three would reach 183 V. Six panels are three rows for two halves that are never joined.

SIMULATED with the household study's own count, three years hour by hour, 23.6 kWh, no garden. **Days a year on which outside power is needed:**

| Way | Denver | Minneapolis | Seattle | Phoenix | Atlanta | Parts |
| --- | --- | --- | --- | --- | --- | --- |
| Third row changes over at 6 and 14 h to the emptier half (what the count held until today) | 187 | 272 | 252 | 250 | 269 | four more contactors and a clock, drawn nowhere |
| **Third row fixed on half A: chosen** | **182** | **266** | **241** | **256** | **278** | none |
| Three panels on each half | 276 | 328 | 294 | 302 | 341 | larger controllers, 183 V |
| Third row fixed on half B | 365 | 365 | 365 | 365 | 365 | none |

- **Why half A:** it uses 9.4 to 11.1 kWh a day, half B 4.6 to 6.1. The relays, the water, the rooms' unit and the server hang on it. The files' old split, two panels on A and three on B, was the wrong way round once the ground panels are gone.
- **The price:** fewer days without any saving, 46 in place of 71 in Denver and 29 in place of 57 in Phoenix; more days in the saving mode in four cities, 9 fewer in Atlanta. And half A carries two thirds of the sun: if it is dead, half B has 0.86 kW left.
- **Turns it round:** a measured house whose half B uses as much as half A.

| | Half A | Half B |
| --- | --- | --- |
| Panels | 4, two rows joined on the roof | 2, one row |
| Power | 1,720 W | 860 W |
| Coldest voltage, normal / worst, limit 150 | 116 / 122 V | 116 / 122 V |
| Short-circuit current, limit 35 A | 21.5 A, 26.9 with a quarter on top | 10.7 A, 13.4 |
| Roof lead, 8 AWG | W07A, 40 A two-pole switch | W07B, 20 A two-pole switch |
| Controller to bus, small type | W06, 45 A, 6 AWG | the same |
| Controller set to | 34 A | 18 A |

CALCULATED. Two rows side by side can push at most 13.4 A into a damaged one; the panel takes 20, so rows need no fuses of their own. Four single leads go over the roof's edge as drawn, two for each half. **OPEN: the joint of the two rows on the roof.** It needs a branch pair for 30 A or more that takes a lead of 8 AWG or 10 mm², behind both rows' shutdown units; no part is named yet, and it is one more plug for the electrician to judge. One switch takes both rows off.

**Heat at the roof lead:** 8 AWG carries 50 A at 30 °C. At 61 to 70 °C under a panel about 32 A are left (0.58 of the 55 A for a 90 °C lead, from memory), against 26.9. The lead chosen for the roof's edge, 10 mm² and good for 120 °C, has more room. An electrician settles it.

**What becomes easier:** the earth-fault device of a half carries 27 A at most where 43 A stood. Its terminals take 6 AWG, and that question is closed with 34 A by the usual rule.

## 2. Figures that rested on ground panels

| Figure | Now |
| --- | --- |
| **Days on which outside power is needed, no garden** | 182 / 266 / 241 / 256 / 278 (Denver, Minneapolis, Seattle, Phoenix, Atlanta) in place of 187 / 272 / 252 / 250 / 269. Ground panels were already out; the change comes from the third row |
| The same **with the garden's pumps, dosing machine and fan** | **258 / 310 / 268 / 300 / 329** in place of 208 / 289 / 265 / 266 / 293. These machines hang on half B, and its one row falls short |
| Worn battery, no garden | 236 / 297 / 266 / 291 / 317 in place of 242 / 314 / 277 / 284 / 323 |
| **Winter:** sun from six panels in December, kWh a day | 4.7 / 2.3 / 1.7 / 6.5 / 5.1 against 14.4 to 22.2 used in the first three cities. **From December to January outside power is needed on practically every day,** as the household page says |
| Garden on the roof's sun alone | 3 to 6% of its full light in all five cities, whatever the battery (`tables.md`; older house model). The garden lives on a post |
| **Heat without a post, Phoenix, blinds shut, three days in June to August from a full battery** | today's 23.6 kWh: the rooms' unit on half A lasts through in **44% of starts, 35% with a worn battery;** the shortest run is 29 and 25 h. Moved to half B, under 1%. With the older 30.7 kWh it is 66 and 47%, and with ground panels as well 99 and 90% stood there. SIMULATED. **A heat wave without a post means leaving,** as the rules already ask |
| Charging current, half A / half B, with truck and shore | **66 A and 43 A into a half of the floor battery, 69 allowed.** For that the inverters' chargers are set to 25 A in place of 30, which is about what a 30 A post can give each half anyway |
| Voltage peak when a battery drops out in sun (SAF-09) | stays as counted: 42 A from the roof was assumed, 34 is the most one controller gives now. The guard stays |

## 3. Which controllers

| | Small type, counted | Type that detects arcs, preferred |
| --- | --- | --- |
| Two weigh | 2.5 kg | 10.8 kg |
| Arc in a roof lead | goes unseen by the controller; shutdown units, metal pipe and few plugs are the guard | detected by the maker's word, listing still to be shown |
| Heat | to 60 °C, full output to 40 (maker's sheet, from memory) | 40 °C by its maker; needs the cooled box |
| Place in the power bay | drawn | 378 high: still to be drawn |

**The preference for the type that detects arcs stands ([solar safety](../gate-1/solar-safety.md)), with its four conditions open.** The weight list counts the small type. **Buying the other brings 8.3 kg.** An electrician has to settle it, so it stays OPEN.

## 4. Weight, for the shared numbers

| Line | Change against the list of revision 33, kg |
| --- | --- |
| Controllers: 2.5 where 6.75 stood. The list took 2.5 of these 4.25 already, in the line "cables, fuses, boxes" | -1.75 |
| Two leads from controllers to the bus | -0.7 |
| Leads and inlet on the house | 0, already out |
| Pocket for the lid of the low power box (section 5) | +0.3 |
| **Sum** | **-2.15** |

CALCULATED from the wire schedule; the pocket is ASSUMED. The power file's own sum falls from 164.3 to 153.1 kg, because it also held 6.3 kg of ground leads that the shared list carried elsewhere.

## 5. The low power box: a lid that lies inside the wall

The house drawing found it: with its rim on the outer face, the lid of [DEC-091](../../decisions/DEC-091.md) stood 28 mm out of the side wall when shut. The page said "flush". **The lid is now a flat tray in a pocket of the wall,** with the sizes of house draft 13 (`gate2/house-draft-v13`, 5afc5c25).

| mm | |
| --- | --- |
| Pocket | 280 x 270 as before (x 205 to 485, z -440 to -170), **28 deep;** its floor falls 5° outward, so water leaves under the rim |
| Lid | plate 3 thick, rim 25 outward at the bottom edge and both sides, 2 free all round; **shut, its rim ends flush with the wall** |
| Hinge | at the lid's plate, 25 behind the wall's face, along the top edge |
| Side rims | begin 34 below the hinge, so that the opening lid clears the wall over the hatch by 5 or more |
| Seat | 12 with a seal at both sides and the bottom; opening behind it 256 x 258 |
| Open, 20° below level | reaches **about 222 over hands and plug,** 233 at the rim's tip (254 before) |
| Catches and stay | inside the tray, 22 high at most |
| Cable, 20 thick (ASSUMED) | slot 24 wide, x 400 to 424, right under the plug, **from the wall's face to 105 behind it,** through the pocket's floor and the box's underside, open to the front in the 13 of wall under the lid. The cord goes in sideways and hangs straight down; the lid stays whole. Two rubber lips meet in it, a clamp takes the pull. **For CAD to draw, then to be tried on a mock-up** |

**The lid has to shut with the cord in,** every time. The house drawing asked for the room this takes: its outline of 60 mm was the inlet alone, so a straight plug would have hit the lid. **The inlet now faces down.** The cord then hangs straight into the slot without a bend, and water runs out of the plug.

| Room behind the shut lid, mm | x | z | deep |
| --- | --- | --- | --- |
| Pocket, from the wall's face to its back | 217 to 473 behind the seat | -428 to -170 | **130** (100 in draft 13), 28 of it the lid's |
| Inlet, face down, on a carrier plate with a seal that shuts the pocket off from the box | 355 to 469 | -283 to -188 | 83, its back 5 off the pocket's back |
| Over it for terminals and wires | | -190 to -153 | |
| Plug, straight | 374 to 450 | -385 to -283 | 76 |
| Free under the plug: 38 to unplug it (40 until 2026-12-29), then the cord | 374 to 450 | -423 to -385 | 76 |
| Earth-fault switch; display | 225 to 285; 290 to 345 | as drawn | as drawn |

At least 10 stay free between plug and lid. Sizes of inlet (114 x 83 x 95) and plug (76 x 76 x 102): [SmartPlug 30 A by a shop's answer](https://www.etrailer.com/question-665272.html), SOURCED; the choice stays open, a bigger one needs this table again. **To read in the maker's drawing before anybody draws the carrier: how deep the inlet is behind its flange and how much its wires need.** Beside the plug 23 to 29 stay free: to try with a glove on. The box is 350 deep. The geometry is held by `tests/test_low_box.py`.

**The hatch and the live cord.** Shutting the lid needs a hand on the house, and from the moment the cord sits in the post its earth lies on the frame. **So the lid is shut before the cord goes into the post.** This is the order already in force in [night-and-touch.md](night-and-touch.md), section 4: house first, post last.

1. Post tested, its breaker off. Ice off the sill, lid up.
2. Main switch off. Cord into the **house**, lid down, both catches. The cord's other end still lies free, so the house is dead.
3. One person inside at the meter, the other clear of house and truck. **Only now the cord into the post.** The person inside reads the frame; then the breaker on, read again.
4. **In the evening the hatch is looked at from 1 m away,** hands off: catches across means shut, a painted line on each shows it. Is it open: shore off from inside, breaker off, cord out of the post, then shut it.
5. Leaving: breaker off, cord out of the post, then lid and house end.

The lid also falls shut by itself, and it is glass fibre; its catches and hinge are metal, so neither replaces this order.

## 6. Does the dosing machine's stop relay need a failure row?

**Yes, one row, FM-P36.** Proposed text:

- **Part:** relay KCAN, stops the dosing machine when its can is full or its leak tray is wet.
- **Failure:** the whole relay stays in, or its contacts are bridged. One welded contact alone still leaves the feed pump and the other contacts opening.
- **Effect:** machine and reject valve run on into a full can or a leaking joint; nutrient water, and after a cleaning acid water, reaches tray and floor.
- **Noticed by:** the monthly try alone, and the lamp that stays dark at a full can.
- **First control without software:** full can: the float at 9 L stops the feed pump by a contact of its own, four litres earlier. **Wet tray: none.** That belongs in the gap column.
- **Severity 3, likelihood 2, detection 4 (ASSUMED).** Alone it hurts nobody: a full can or a leak has to come on top. So it stays outside the "one failure" list.

## 7. For other threads

- **Shared numbers:** the days in section 2, -2.15 kg, FM-P36, a number for the choice in section 1 if it needs one. Failure row FM-P02 (half A dead) also loses two thirds of the sun now. FM-P14 speaks of "both halves" and truck charging: each half has its own device, and the truck charger runs on. Parts list E-04: two pieces.
- **House drawing:** the cable's slot in the hatch; two solar controllers in the power bay (`electronics/power/bay.yaml`), a free place 458 wide and 95 deep beside them; the lid of section 5; roof leads of half A joined on the roof.
- **Electrician's list:** the joint on the roof, heat at the roof lead, the type of controller, and the insulation test each morning ([electrical safety](electrical-safety.md), section 9), which holds for the roof panels and has no device yet.
- **Climate and control program:** the wake-up mark on a post stays at 80%, as wired. Climate withdrew the 70%.
- **Household study and house twin:** their counts still move the third row between the halves. `roof_split.py` gives the days with it fixed.
- **Still to be copied to Kurt's computer.**
