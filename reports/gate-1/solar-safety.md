# Solar safety: two inverters or one all-in-one unit?

> 2026-12-24. Status: Concept. Adds to [DEC-024](../../decisions/DEC-024.md) and closes its solar question as far as paper can.

**Question:** which design protects better against solar arcs and earth faults, as a whole house system, and does it fit the new bay above the dosing machine? (SYS-006, HZ-01, HZ-04)
**Answer: keep the two inverters. One all-in-one is about 20 kg lighter, but not safer.** It ties the whole house to one unit, its solar leads on the grass carry 232 V instead of 116, it may not run below 0 or above 45 °C, and it does not fit the bay.
**For the solar controllers there is a preferred type, not a final choice:** two MidNite Classic 150, which detect arcs. Four conditions must be met first (below). Until then the bay keeps room for them or for the four controllers of DEC-024.
**The solar hazard stays open.** No design here has a proven listing for arc detection: neither maker's manual names UL 1699B, the arc standard. Nothing may be built until a listing is shown or a licensed electrician accepts the design in writing.

## Side by side

CALCULATED with `electronics/power/compare.py` from makers' manuals (SOURCED) and ASSUMED small parts.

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
- Roof and ground rows share a controller although they face the sun differently. The loss is not calculated.
- **Lost:** each half now has one controller, so a failed one stops that half's solar. The halves cover for each other only through the tie.
- **Not confirmed:** the largest solar current the controller accepts, and whether arc detection stays quiet next to the inverters. The manual says its sensitivity may need tuning, and that it can be switched off. It must not be.
- **Arc risk is also cut by hand work:** few plugs, solar cables in metal pipe on the house, none through rooms, ground leads ending at an outside inlet.

### Four conditions before these controllers are chosen

1. **Heat.** The maker states -40 to 40 °C. The bay reaches 53 °C in Phoenix, 13 over. The manual says output drops by itself in extreme heat, but gives no figure above 40. Needed: the maker's written rating at 55 °C, or other controllers.
2. **Earth faults.** The built-in protection turns charging on again by itself when the fault clears. Sharing it between two controllers runs over a data link that also shares the charging stage, so a full half could stop the other from charging. **So the link is not used, the earth jumper is taken out of both controllers and their own earth-fault function is off.** The separate device of DEC-024 is required: it must stay off after a trip and stop both halves and the truck charger. It is not chosen yet.
3. **Stopping.** The red switch, thermostat and voltage relays of DEC-024 must also stop these controllers. Each half gets a solar contactor in its stop loop, rated for 150 V DC or more. The controller's own input is only a second way: set to "Logic Input 2", where a broken wire means stop. "Logic Input 1" would mean charge. The contactor is not chosen yet.
4. **Arc listing,** as above.

**After an arc trip** the controller must be fully off for 15 seconds, solar and battery breaker both. The battery breaker is in the bay, so it is a service job. That is accepted: the damaged wire must be found first, and the other half keeps working.

## The bay above the dosing machine

Inside 957 wide x 520 deep x 980 mm high (DEC-022, provisional).

| | Two inverters | All-in-one |
| --- | --- | --- |
| Clearance asked by the maker | 100 mm all round | 500 mm above |
| Fit | One on each side wall: needs 477 of 520 mm depth, 778 of 980 mm height. The two controllers side by side need 602 of 661 mm, with 100 mm of space ASSUMED around them. About 400 mm of height is left below them for fuses and converters | No |
| Phoenix, 48 °C outdoors, 71 L/s of air | Bay at 53 °C, inverter gives 1,940 W. The water heater pauses while the room mini-split runs hard. **The controllers are 13 °C over their stated limit** | Over its 45 °C limit |
| Minneapolis winter | Allowed | Under its 0 °C limit without heating |

**It fits only if 957 x 520 x 980 mm is free space after lining and insulation.** The depth has 43 mm to spare; a 20 mm lining on two sides would leave 3. Nobody has drawn it. The bay must be insulated toward the room, and its fan and vents must open only outdoors.

**Longer cables, 4 m instead of 2.5:**

- From battery to inverter is then 5.6 m. Above 5 m the inverter's maker asks for 2/0 AWG instead of 1 AWG. **So use 2/0,** one size up from DEC-024.
- Fuses stay at 150 A for each half. Weight 13.5 kg instead of 6.7, **6.8 kg more**.
- Loss at the highest current 32 W for both halves instead of 25. In normal use it is far less.
- The 150 A fuses must stay in the battery box, so that the whole length is protected.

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
| **New sum** | **158**, 42 over the 116 budgeted |
| Sixth roof panel, counted with the solar panels | about +8 |

The gooseneck house is then about 99 kg short of the 10% rule by the figures of DEC-020, before the sixth panel. The all-in-one would come to about 139 kg, 20 less.

## What would change the choice

- An all-in-one that keeps two batteries apart, works from -35 to 55 °C, switches its neutral link by itself and names UL 1699B.
- An electrician or the panel maker refusing the chosen controllers.
- Solar panels that work below 80 V in rows. Arc detection is understood to be asked for from 80 V (secondary sources; the code itself is UNREAD). One panel for each small booster would do it, but the booster found takes at most 9 A and 60 V, and our panel gives 10.2 A and 58 V on the coldest morning, 61 at the worst.

## Checks

- Cooling in a heat wave without sun: see [electrical.md](electrical.md).
- `electronics/power/compare.py`, `tests/test_power.py`.
- Hand sum: 2 x 49.8 V x (1 + 0.0028 x 59) = 116 V; five in a row 290 V. Cable: 4 x 2.8 x 67.4 mm² x 0.00896 = 6.8 kg for each half.
- Independent review: 7 findings, all acted on. It agreed with two inverters and rejected the two controllers as first written, which led to the four conditions. The corrected text was not reviewed again.

**Not covered:** price, noise, product stock, fuse curves, any test. **Next:** draw the bay with real parts, place the low switch box, then redo the diagram and wire schedule of DEC-024 with the new controllers.

## Sources

Read in the maker's manual: [all-in-one, 6000XP, version 1.7.3](https://eg4electronics.com/wp-content/uploads/2024/04/EG4-6000XP-Manual.pdf); [larger model, FlexBOSS21](https://eg4electronics.com/wp-content/uploads/2024/08/FlexBOSS-21-Manual.pdf); [Classic controller](https://www.midnitesolar.com/pdfs/classic_manual_Rev_1933.pdf); [inverter/charger](https://www.victronenergy.com/media/pg/MultiPlus-II_120V/en/installation.html); [booster](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2689/GVB-8-PCB_Datasheet.pdf). Search summaries only: the Classic's missing UL 1699B listing ([reseller](https://www.solaris-shop.com/midnite-solar-classic-150-mppt-charge-controller/)), the 80 V rule ([Sandia, 2011](http://solarabcs.org/about/publications/meeting_presentations_minutes/2011/02/pdfs/Arc-PV_Codes-Detection-mitigation.pdf)).
