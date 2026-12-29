# Solar safety: two inverters or one all-in-one unit?

> **2026-12-29: solar panels are on the roof only ([DEC-093](../../decisions/DEC-093.md)). The ground rows here are history; the choice between controllers stands. Strings, controllers and leads of today: [solar-on-roof-wiring.md](../gate-3/solar-on-roof-wiring.md).**

> 2026-12-24. Status: Concept. Adds to [DEC-024](../../decisions/DEC-024.md) and closes its solar question as far as paper can.

**Question:** which design protects better against solar arcs and earth faults, as a whole house system, and does it fit the new bay above the dosing machine? (SYS-006, HZ-01, HZ-04)
**Answer: keep the two inverters. One all-in-one is about 20 kg lighter, but not safer.** It ties the whole house to one unit, its solar leads on the grass carry 232 V instead of 116, it may not run below 0 or above 45 °C, and it does not fit the bay.
**For the solar controllers there is a preferred type, not a final choice:** two MidNite Classic 150, which detect arcs. Four conditions must be met first (below). Until then the bay keeps room for them or for the four controllers of DEC-024.
**The solar hazard stays open.** No design here has a proven listing for arc detection: neither maker's manual names UL 1699B, the arc standard. Nothing may be built until a listing is shown or a licensed electrician accepts the design in writing.

## Side by side

CALCULATED with `electronics/power/compare_inverters.py` from makers' manuals (SOURCED) and ASSUMED small parts.

| | DEC-024 as it is | **Two inverters, two controllers with arc detection** | One all-in-one and a small spare inverter |
| --- | --- | --- | --- |
| Solar arc detection | None | **Built in.** The manual names UL 1741, not UL 1699B; resellers say it is not listed to 1699B | Built in. The manual names UL 1741, not UL 1699B; larger models of the same maker name both |
| Solar earth-fault protection | A device had to be found | Built in, but not good enough here (below). **The separate device of DEC-024 stays** | Built in. A second check, of solar insulation, is off as delivered |
| Highest solar voltage, coldest morning, normal / worst | 174 / 183 V | **116 / 122 V everywhere** | **290 / 305 V roof, 232 / 244 V on the grass** |
| One 48 V short | One half lost | **One half lost** | **Can switch off all six packs,** because one unit has one battery connection |
| The main unit fails | Half the 120 V power, all solar still works | The same | **All solar, shore charging and both mini-splits lost.** 850 to 1,000 W left |
| Neutral and earth | Switches by itself between shore and battery | The same | **Always on or always off.** Wrong at a campsite or wrong on battery, unless a relay is added |
| 120 V shore or truck outlet | Yes | Yes | Yes, at half charging power (manual 1.7.3) |
| Allowed temperature | Inverters -40 to 65 °C | Inverters the same; **controllers -40 to 40 °C** | **0 to 45 °C** |
| Inverters, controllers, truck charger, small parts | 47 kg | **51 kg** | 34 kg |
| Battery cables, 4 m to the new bay | 13.5 kg | **13.5 kg** | 10.7 kg |
| Idle draw of the inverters | 22 W | **22 W** | about 50 W on battery, up to **0.7 kWh a day more**; under 30 W with sun |
| Fits the new bay | Yes | **Yes** | **No:** needs 1,288 mm of height, 980 is there |

- **Two all-in-ones, one per half,** are the fairest rival: they keep the halves apart and lose only half when one fails. They weigh the same 51 kg, but idle at up to 100 W, keep the 0 to 45 °C limits, the fixed neutral link and the higher solar voltage, and do not fit.
- The all-in-one could use five roof panels. The two controllers need six, about 8 kg more, which also bring more crop light.
- Controllers' own use is not in the idle figures.
- A bigger all-in-one that does name UL 1699B weighs 55 kg.

## The change to the design

| | Half A | Half B |
| --- | --- | --- |
| Controller | MidNite Classic 150, 4.9 kg shipping weight | the same |
| Panels, all two in a row | 2 on the roof, 4 on the ground | 4 on the roof, 4 on the ground |
| Power | 2,580 W | 3,440 W |
| Coldest voltage, normal / worst, limit 150 V | 116 / 122 V | 116 / 122 V |
| Short-circuit current, all rows | 32 A | 43 A |
| Charging current set to | 50 A | 60 A |

- **The roof needs an even number of panels: six, not five.** The new layout has room for six. The sixth adds about 8 kg and 2 to 9 points of crop light (SIMULATED), more for its weight than any ground panel. Without it one row is lost.
- Each row gets its own fuse, because three or four rows now share a controller.
- Roof and ground rows share a controller although they face the sun differently. The loss is still to be calculated.
- **Lost:** each half now has one controller, so a failed one stops that half's solar. The halves cover for each other only through the tie.
- **Still to be confirmed:** the largest solar current the controller accepts, and whether arc detection stays quiet next to the inverters. The manual says its sensitivity may need tuning, and that it can be switched off. It must not be.
- **Arc risk is also cut by hand work:** few plugs, solar cables in metal pipe on the house, none through rooms, ground leads ending at an outside inlet.

### Four conditions before these controllers are chosen

1. **Heat** (settled on paper in "Where the controllers stay cool", below). The maker states -40 to 40 °C. The bay reaches 53 °C in Phoenix, 13 over. The manual says output drops by itself in extreme heat, but gives no figure above 40.
2. **Earth faults.** The built-in protection turns charging on again by itself when the fault clears. Sharing it between two controllers runs over a data link that also shares the charging stage, so a full half could stop the other from charging. **So the link is not used, the earth jumper is taken out of both controllers and their own earth-fault function is off.** A separate device is required, and it is chosen below.
3. **Stopping.** The red switch, thermostat and voltage relays of DEC-024 must also stop these controllers. Each half gets a solar contactor, chosen below. The controller's own input is only a second way: set to "Logic Input 2", where a broken wire means stop. "Logic Input 1" would mean charge.
4. **Arc listing,** as above.

### Devices chosen from published data

Nobody was asked. Prices and stock are still to be checked.

| | **Earth-fault device: Morningstar GFPD-150V**, one per half | **Solar contactor: Gigavac GV200, 48 V coil**, two per half: plus and minus |
| --- | --- | --- |
| Why | Compares the current in solar plus and minus and **cuts both itself.** The battery stays earthed, so the frame never takes the panels' voltage | Sealed, light, one contact, works in cold and heat |
| Rating (SOURCED) | Trips at 0.3 A; 85 A, 150 V DC; -40 to 50 °C, indoors only | 350 A with 2/0 cable, 12 to 800 V DC, -55 to 85 °C |
| Our need | 43 A short-circuit on half B, 67 A with the usual 1.56 factor; 116 V on the coldest morning, 122 at the worst | the same; -34 to 53 °C |
| After a trip or loss of power | Its breaker stays off until closed by hand. **Without its own supply it does not trip** | Opens by itself, closes again when the loop is whole |
| Power | Under 1 W, 10 to 72 V | 2 W each, 8 W in all, 0.97 A for 75 ms at closing |
| Listing | "ETL Listed to UL 1741" in the maker's papers | "UL508 Recognized", but not all versions; the maker's test report says which |
| Weight | 2.0 kg each (SOURCED) | 0.38 kg each |

Sources: Morningstar's [data sheet](https://www.morningstarcorp.com/wp-content/uploads/datasheet-ground-fault-protection-device-en.pdf) and [manual](https://www.morningstarcorp.com/wp-content/uploads/operation-manual-ground-fault-protection-device-150v-en.pdf).

- **Replaced: MidNite MNDC-GFP100.** It cuts only solar plus and opens the battery's earth link. With a solar plus wire on the frame, the panels would then have held the frame about 116 V from battery minus. No contact to correct that is in its papers.
- **Open: does it work with the MidNite controllers?** The manual allows other makers' controllers; the data sheet says to ask. Nobody was asked.
- **Morningstar's own controller would avoid that question** (TriStar MPPT, 150 V, 60 A, up to 60 °C with less output above 45, [data sheet](https://morningstarcorp.com/datasheet-tristar-mppt-en-2), read only through a search). It would need no cooled box either, **but no arc detection is named for it.** Arc fires weigh more, so the MidNite stays the working choice.
- **50 °C limit:** it goes into the controllers' cooled box, not the open bay.
- **Its supply is watched:** it is fed from its half's 48 V bus through a small relay in the contactor loop. No supply, no solar. Its test button is pressed once a month; the test opens the breaker.
- **Order in each half:** row fuses, hand switches, contactors, earth-fault device, controller. The controllers' own earth jumpers come out and their own earth-fault function is off.
- **Why the minus contactor stays:** after a red switch the panels are then cut from the battery and from earth, so a damaged ground lead is less dangerous.
- **Solar minus on the frame** is caught too, but only while current flows. At night it is not seen.
- **It is not shock protection.** 0.3 A can kill. The covered plugs, an earth wire in each ground lead and a shutdown unit on the ground panels do that work (`electrical.md`, measures).
- **The contactors' coils** hang on that half's stop loop and on its cold thermostat and high-voltage relay, so any of them cuts the solar. Current direction matters: in the plus wire the panels go to the terminal the maker marks A1, in the minus wire the controller does. It opens at up to 43 A; the maker's life curve starts at 50 A.
- **No extra diode across the coil:** the maker forbids it, it slows the opening.
- **The earth-fault device does not stop truck charging.** DEC-024 asked for that. It is dropped: the truck charger is isolated and not part of the solar fault.
- **Order, one version for text and drawing: row fuses, hand switches, contactors, earth-fault device, controller.**
- **Open: wire size at the earth-fault device.** Its terminals take 6 AWG at most (SOURCED). Half B may need 67 A by the usual rule, and 6 AWG carries 65 A at 75 °C, less in a warm box. Either half B's rows are split over two devices or an electrician settles the rule.
- **After a red switch, smoke or 5% stop the solar stays off until a person presses "solar on".** The reason: a controller that lost both solar and battery for 15 seconds forgets an arc trip and could start again onto a damaged wire. The thermostat and the high-voltage relay do reset by themselves.
- **One device for each half,** so one earth fault stops only that half's solar.
- A welded contactor is not noticed unless its extra contact is wired to the controls: do that for all four.
- The panel wires up to the contactor stay live in daylight.

**After an arc trip** the controller must be fully off for 15 seconds, solar and battery breaker both. The battery breaker is in the bay, so it is a service job. That is accepted: the damaged wire must be found first, and the other half keeps working.

## The bay above the dosing machine

Inside 957 wide x 520 deep x 980 mm high (DEC-022, provisional).

| | Two inverters | All-in-one |
| --- | --- | --- |
| Clearance asked by the maker | 100 mm all round | 500 mm above |
| Fit | One on each side wall: needs 477 of 520 mm depth, 778 of 980 mm height. The two controllers side by side need 602 of 661 mm, with 100 mm of space ASSUMED around them. About 400 mm of height is left below them for fuses and converters | No |
| Phoenix, 48 °C outdoors, 71 L/s of air | Bay at 53 °C, inverter gives 1,940 W. The water heater pauses while the room mini-split runs hard. **The controllers are 13 °C over their stated limit** | Over its 45 °C limit |
| Minneapolis winter | Allowed | Under its 0 °C limit without heating |

**It fits only if 957 x 520 x 980 mm is free space after lining and insulation.** The depth has 43 mm to spare; a 20 mm lining on two sides would leave 3. It is still to be drawn. The bay must be insulated toward the room, and its fan and vents must open only outdoors.

**Longer cables, 4 m instead of 2.5:**

- From battery to inverter is then 5.6 m. Above 5 m the inverter's maker asks for 2/0 AWG instead of 1 AWG. **So use 2/0,** one size up from DEC-024.
- Fuses stay at 150 A for each half. Weight 13.5 kg instead of 6.7, **6.8 kg more**.
- Loss at the highest current 32 W for both halves instead of 25. In normal use it is far less.
- The 150 A fuses must stay in the battery box, so that the whole length is protected.

### Where the controllers stay cool

The manual gives -40 to 40 °C and 80 A from 40 °C up. We need 50 and 60 A, so current is no problem; the allowed air temperature is. At full sun the two make about 240 W of heat, taking 4% loss (ASSUMED; the maker's figure is still to be found).

| | More outdoor air through the bay | Controllers with a higher rating | **A closed box for the controllers, cooled by the room through a metal wall** |
| --- | --- | --- | --- |
| Hottest air at the controllers | **Never below the 48 °C outdoors,** however large the fan | 53 °C | **About 40 °C** with rooms at 27 and 18 W/K through the wall, CALCULATED |
| Rating | 40 °C, fails | Victron 150 V models: -30 to 60 °C, full output only up to 40, no curve found. Schneider MPPT 60 150: full power to 45 °C, less above, and not below -20 | 40 °C: just met, no margin |
| Arc detection | Kept | **Lost.** None in the Victron. The separate Schneider unit that names UL 1699B is listed as discontinued | Kept |
| Cost in energy | Larger fans | None | At most 1.5 kWh of heat a day into the rooms, about 0.5 kWh of electricity |
| Added weight, ASSUMED | 1 to 2 kg | about 0; perhaps -5 kg | **about 4 kg** |

**Recommendation: the closed box.** It is the only one of the three that keeps arc detection and stays inside the maker's temperature.

- The box stays on the bay side. Only heat crosses, by a finned plate with a small fan on each side; **no air or smoke passes to the rooms and no solar wire enters them.**
- **18 W/K is a target, not a product.** Aim for 24, which gives 37 °C with rooms at 27.
- **One box for both controllers was a fault common to both halves. So it is two boxes, one per half,** each with its own plate, two fans and thermostat, 9 to 12 W/K each. About 1 kg more, ASSUMED.
- **The controllers are 378 x 152 mm (maker's size) instead of 186 x 130 as first drawn.** The bay is now 120 mm longer in both plans. The two boxes are still to be drawn.
- **Without outside shades the rooms reach 31.5 °C, and then the box passes 40 °C and solar stops on the hottest afternoons.** One more reason for shades.
- **It works only while the rooms are cool.** If cooling is lost, a thermostat in the box warns at 38 °C and opens the solar contactors at 40 °C, the maker's limit. Solar then stops in the same event that stopped the cooling, so the "no sun" hours apply.
- **The plate pierces the fire barrier** between bay and rooms. A fire engineer must accept it, or it needs a shutter that a heat fuse link closes.
- Sun on that side, dust on the fins and the box's place are still to be studied. The interior thread must find the wall area.

**Reach.** The door is 2.3 to 3.2 m above the road, so **nothing people need in daily life or an emergency may be in it.**

| Where | What |
| --- | --- |
| Outside, low, about 1.0 to 1.6 m above the road, in one box **that the layout must place** | Red switch, start button, solar switches for roof and ground, shore inlet and main breaker, tie switch |
| At the battery box | The key switch of each half |
| Inside, at eye level | 120 V breakers, own/other switches, hand panel of the inverters, a second switch-off near the bed |
| In the bay | Inverters, controllers, their fuses, converters. Only for service, with a platform and two people: an inverter weighs 19 kg |

**Acids and salts below.** Yes, this is a problem. The inverter's maker says not to store or place flammable materials, naming chemicals, close to it. **So no stored chemicals under the bay, neither salts nor acids.** Whether the dosing machine itself may stay there needs the maker's or a fire engineer's word.

- **Fire comes first.** Dry nitrate salts feed a fire. Keep them in closed tins elsewhere. The bay floor needs the same fire barrier as its walls.
- **Corrosion.** Acid vapor rises and attacks copper. The bay floor must be one closed metal sheet with no cable holes; cables leave through the back. The bay takes air only from outdoors. Acid bottles are stored elsewhere, closed, in a tray, with their own vent outdoors; only the small working amounts are in the machine.
- **Leaks.** Liquid cannot run up into the bay. Rain or dew in the bay could run down onto the machine, so the bay needs a drain to the outside.
- **Weight up high:** about 116 kg with its box now sits 1.4 to 2.4 m above the floor. The sway study should use that height.

## Weight

| | kg |
| --- | --- |
| Power equipment in DEC-024 | 147 |
| Controllers and row fuses | +4.6 |
| Longer and thicker battery cables | +6.8 |
| Two earth-fault devices 4.0 (SOURCED), four solar contactors 1.5, their box, relays and wires 1.0, ASSUMED | +6.5 |
| Start supply for a flat battery, ASSUMED | +0.5 |
| Battery for the heat, carbon dioxide and no-air alarms, ASSUMED | +2.6 |
| Second bay fan, ASSUMED | +0.5 |
| Second 24 V supply for the dosing machine, wired locks (electrical.md) | +3.0 |
| Vent fan for the battery box, ASSUMED | +0.5 |
| Closed, room-cooled box for the controllers, ASSUMED | +4.0 |
| Toilet flush pump's own 24 V supply, ASSUMED | +1.2 |
| Contactors that drop the lesser 120 V loads, ASSUMED | +1.0 |
| Earth wire in both ground leads, ASSUMED | +1.0 |
| Battery-box heater fed straight from a campsite post, ASSUMED | +0.5 |
| Plug-in heater for the bed space, 1 kW, ASSUMED | +1.5 |
| Relays for a refrigerant leak, ASSUMED | +1.0 |
| Measures for the harmful failures (electrical.md): shutdown units on the ground panels 2.5, cooling with a dead half or dark house 1.5, exit lights 0.9, bed alarm battery 0.8, warmers 0.7, bay 0.9, inlet breaker 0.5, smoke alarms with relays 0.6, water heater 0.6, room unit's relay 0.4, second charger for the diesel heater's battery 0.5, hot valve, waste, feed pump and leak relays 0.8, lamps that show what is dead 0.3, ASSUMED | +11.0 |
| Warm ducts and fan round the tanks and battery box, proposed, ASSUMED | +3.0 |
| Frost locks 3.5 and two fixed heaters 7.5 net, [electrical safety](../gate-3/electrical-safety.md), ASSUMED | +11.0 |
| **New sum** | **207**, 91 over the 116 budgeted |
| Sixth roof panel, counted with the solar panels | about +8 |

For what the gooseneck house is then short of the 10% rule, see the newest weight study. The all-in-one, with the alarm battery, would come to about 21 kg less.

### What could come out without touching safety

Largest first. CALCULATED from the wire schedule where it says so, otherwise ASSUMED.

| Change | Saves | Price |
| --- | --- | --- |
| Count the house wiring from a real route instead of the 18 kg allowance. The schedule's house circuits come to 6 kg of cable (CALCULATED); lights, sensors and signal wires are extra | about 8 kg | Needs the real layout |
| Move the power bay 2 m closer to the battery | 6.8 kg, CALCULATED: 3.4 kg for each metre | The layout must agree |
| Leave out charging from the truck: charger 1.8, cable 4.8, fuses | about 7 kg | One way less to recover a flat battery on the road. **Not recommended** |
| Lighter rack, sharing the wall frame | about 3 kg | Structure must agree |
| Ground leads 8 m instead of 15 | about 3 kg, CALCULATED | Less freedom to place the panels in sun |
| Shorter shore cord | about 2 kg | Reach at the campsite |

**Recommended set, without the truck charger: about 23 kg, to about 173 kg.** That is still 57 over the budget. The 116 kg were set before the second inverter and the safety parts, so the budget itself needs a decision.

**Not to be touched:** earth-fault device, contactors, alarm battery, locks, second fan, fuses. A single inverter would save 19 kg, but one fault then ends cooling.

**Assumed weights that matter most:** fuses, breakers and contactors 19 kg; house wiring 18; sockets, boxes and bonding 10; rack 8; shore cord 7.5; panels and switches 6. Together 68.5 of the 207 kg. The first two should be weighed or taken from parts lists first.

## What would change the choice

- An all-in-one that keeps two batteries apart, works from -35 to 55 °C, switches its neutral link by itself and names UL 1699B.
- An electrician or the panel maker refusing the chosen controllers.
- Solar panels that work below 80 V in rows. Arc detection is understood to be asked for from 80 V (secondary sources; the code itself is UNREAD). One panel for each small booster would do it, but the booster found takes at most 9 A and 60 V, and our panel gives 10.2 A and 58 V on the coldest morning, 61 at the worst.

## Checks

- Cooling in a heat wave without sun: see [electrical.md](electrical.md).
- `electronics/power/compare_inverters.py`, `tests/test_power.py`.
- Hand sum: 2 x 49.8 V x (1 + 0.0028 x 59) = 116 V; five in a row 290 V. Cable: 4 x 2.8 x 67.4 mm² x 0.00896 = 6.8 kg for each half.
- Independent review: 7 findings, all acted on. It agreed with two inverters and rejected the two controllers as first written, which led to the four conditions. Two more reviews found the 116 V shock hazard and what its first repair lacked. The present earth-fault device, the cooled box and the weight list still need a review.

**Not covered:** price, noise, product stock, fuse curves, any test. **Next:** draw the bay with real parts, place the low switch box, then redo the diagram and wire schedule of DEC-024 with the new controllers.

## Sources

Devices, read in the maker's sheet: earth-fault device, linked above; [the one it replaced](http://midnitesolar.com/pdfs/MNDC-GFP100-Dual_manual_.pdf); [contactor, 2016 edition](https://dc-components.com/wp-content/uploads/GIGAVAC-GV200-DC-Contactor.pdf).

Read in the maker's manual: [all-in-one, 6000XP, version 1.7.3](https://eg4electronics.com/wp-content/uploads/2024/04/EG4-6000XP-Manual.pdf); [larger model, FlexBOSS21](https://eg4electronics.com/wp-content/uploads/2024/08/FlexBOSS-21-Manual.pdf); [Classic controller](https://www.midnitesolar.com/pdfs/classic_manual_Rev_1933.pdf); [inverter/charger](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/installation.html); [booster](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2689/GVB-8-PCB_Datasheet.pdf). Search summaries only: the Classic's missing UL 1699B listing ([reseller](https://www.solaris-shop.com/midnite-solar-classic-150-mppt-charge-controller/)), the 80 V rule ([Sandia, 2011](http://solarabcs.org/about/publications/meeting_presentations_minutes/2011/02/pdfs/Arc-PV_Codes-Detection-mitigation.pdf)).
