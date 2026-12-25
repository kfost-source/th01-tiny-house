# A closed battery unit in open air: what its fire test shows, and how far away it must stand

**DRAFT for the shorter gooseneck. Paper and hand sums, no test of our own. Nothing here calls a place or a unit safe.** Follows [blast-vent.md](blast-vent.md). Candidate and its data: "Which batteries keep a fire to themselves?" on branch `gate2/battery-box`.

**Result: a clear step forward against any closed box of ours, but not yet at the place now drawn.**

- **What the test showed, once:** with one cell heated on purpose, four of 16 cells ran away. No flame outside, no blast, no flying parts, and the units beside it did not catch. No box of our own has anything like that.
- **What it does not prove:** that our wall survives, that gas cannot collect at our house, or that a unit that is shaken, lies on its edge, or is wrapped behaves the same.
- **Under the garden's edge is not open enough.** Gas rises and collects under any floor or flat roof. The unit must stand clear of the outline above it, or that underside must slope outward without pockets and be a shield itself. The second way is unproven.
- **Distance we propose for planning: 3 m** to doors, windows that open, air inlets and the hand vent. It is not a safe distance: four cells in still air still give a quarter of the burnable limit at 3.9 m. **The garden window at 0.95 m fails our own rule** and stands in reach of a flame.
- **The shield is heavier than counted:** 69 to 91 kg behind two units, not 26. With the 354 kg of the battery thread that makes **at least 397 to 419 kg, against 362 today;** a stronger frame, protection against salt and the hand switch are in neither. It is chosen for the fire, not for the weight.

## What the report says, and what we could not read

[Unit test](https://discoverenergysys.com/s4x_files/resources/830-0106-helios-ul9540a-3batt-testreport.pdf), TÜV Rheinland, 25 to 27 September 2025. **Read as text through a reader program; drawings and photos not seen, so a person must open it before money is spent.**

| Point | In the report | Means for us |
| --- | --- | --- |
| Which unit | Only the house version, 52-48-16000 | The vehicle version is not named. The maker must confirm it is the same inside |
| Position | Upright on a wall, middle 1.22 m above the floor, indoors, no wind | Ours lies on edge, low above the road: not covered |
| Wall | At least 13 mm gypsum board, painted black, reached 75 °C | It passes because the limit there is 123 °C. **Our foam softens near 75 °C and has thin glass-fibre skins that burn: the same 75 °C is a failure for us** |
| Distance to the wall | Lengths of 490, 25.4 and 1,220 mm. By the order of the clauses 25.4 mm is **probably** a gap to a wall and between units, 1,220 the mounting height | Confirm on the drawing. The 75 °C may belong to a gap of only 25 mm |
| Gas | 684 L that burn, 197 L carbon dioxide | Comes out unburnt here. It may still find a spark outside |
| Hydrogen fluoride | Not in the text | Not known. Other tests found from hardly any to 50 g per kWh. So people go far away and upwind |
| Where gas leaves the case | Not in the text | Must be known: that side must not face house, door or road |
| Heat | 7.11 kW/m² on the right neighbour's narrow side, 1.05 on the left one's, 0.35 on the wide side, 0.22 at the "emergency exit" (1.3 allowed; its distance not found). Highest heat release 6.72 kW | One side is much hotter. Find out which, and turn it away from doors and seats |
| Test for outdoor units | Asked for when they may stand **less than 3 m** from a way out | It says when to test. It does not call 3 m safe |

One test with one heated cell. A crash, water inside or a wrong charge can start several cells at once.

**The [vehicle manual](https://discoverbattery.com/s4x_files/resources/dlm-16000-48v.pdf) also says:** 91 cm to openings in the wall; a closed room of at least 32.5 m³; no direct sun, no salt spray, no condensation, no "excessive vibrations"; back down recommended.

## How far gas and flame reach

`sim/fire/open_unit.py`, CALCULATED from the report's gas and ASSUMED values. Still air, gas evenly mixed. **Not careful in any direction where a floor, roof, wall or wind guides the gas:** under a floor 2.42 m wide and 0.6 m high the gas of four cells would fill about 10 m of length.

| Cells | Air made burnable | Radius on the wall | Radius at a quarter of the limit |
| --- | --- | --- | --- |
| 1 | 3.8 m³ | 1.5 m | 2.4 m |
| **4, as in the test** | **15.2 m³** | **2.4 m** | 3.9 m |
| 16 | 60.8 m³ | 3.9 m | 6.1 m |

- **Under the house** there are about 11 m³. Four cells can fill all of it with burnable gas if a skirt, snow or a bank closes the sides. Gas of **one** cell overfills one bay between two floor beams.
- **If the gas burns outside:** 48 kW and a flame about 0.9 m high on the wall when four cells burn over 5 minutes as in the test; 120 kW and 1.6 m for one cell in 30 seconds; 239 kW and 2.3 m for two cells in 30 seconds, worse than the test. Bare skin feels pain up to about 0.7, 1.2 and 1.6 m away.

## What we would ask of a place

| To | Distance | Why |
| --- | --- | --- |
| Doors, ways out, bed windows, windows that open | **3 m or more**, none above it. PROPOSED, for a fire engineer | 2.4 m from the sum for four cells, with little to spare. The maker's 0.91 m is a rule for mounting |
| Air inlets, hand vent | 3 m at the very least (SAF-14), better on the other side of the house. **Open:** they draw gas in, and no sum covers that | Fans must stop on battery gas |
| Seats outdoors | 3 m. At the first alarm everybody goes far away and upwind | Heat, poison |
| Fixed glass | 1 m to the side, none above. ASSUMED | Flame: at 0.95 m about 4 to 7 kW/m² (CALCULATED); ordinary glass may crack and is then an opening. Move the window, or fire-rated glass that the engineer agrees to |
| Anything above | Nothing up to the roof edge; the roof edge itself not a gutter for gas | Gas rises |
| Skirt, snow, guard | None that holds gas; 30 to 50 mm air gap behind a sun shade, open at top and bottom | |
| Heater exhaust, inverters, sockets, switches | 3 m, or above no gas path | Sparks. PROPOSED |
| Rear end, wheels | Not there | Crash; a burst tire |

**If no place has 3 m to every door and opening window,** the nearest thing is less than 3 m with a fixed window, a shield and a gas alarm, and a fire engineer must agree. We cannot.

## The shield

- **Without a flame** build-up A (steel, 25 mm blanket, steel) is **not shown to be enough** either: at 250 °C on it, 53 to 56 °C behind it after 10 minutes, 73 to 111 after 20 and 80 to 247 after two hours, against 70 for our foam. The 250 °C come from another maker's pack; smoke came for hours in this test. G gives 57 to 150 after two hours, so it needs its air gap too.
- **With a flame on it, A is not:** 173 to 200 °C behind it after 5 minutes. **G** (blanket and 20 mm microporous board, 20.2 kg/m²) stays at 40 °C for 10 minutes and at 74 to 95 °C after 20.
- **So: G,** nothing that burns in it, with an air gap to the house wall open at top and bottom. From the units' bottom to 0.9 or 1.3 m above them, and 0.3 m to each side: 3.4 to 4.5 m², **69 to 91 kg. That is the least, not a result:** 0.9 m covers only the test's average, and a fast cell reaches 1.6 m, more if the gas leaves at the top. The 0.9 m² of A for each unit assumed so far is about twice the unit's outline and leaves out the flame above it.
- **To save weight:** stand the units further from the wall, or have only the reach of the flame in G and A beside it. Not worked out.

## Today's six packs under an open roof

**Answer: a hood closed on three sides is still a box. A roof with one shield is open, but these packs do not belong outdoors.**

1. **How open?** The published rule for a hood closed on three sides, packs counted (outside the range it was made for): long side open 0.15 to 2.0 bar; bottom and half the side 0.07 to 1.5; bottom and whole side 0.04 to 0.37. Sheet metal gives way at a few hundredths of a bar and flies. **So half a side is not enough. Open means: only the house side closed, by the shield; the other three sides and the bottom free, mesh at most.** Then the rule no longer applies and no sum of ours says how high the pressure gets.
2. **Sloping roof?** Yes, a flat one holds gas. Slope it at least 1 in 5 up and away from the house, with no rim, and the whole highest edge open. That lets hot gas go; it does not prove that none stays. It also sends flame out there: **no person, seat, path, awning or window at or above that edge.** This is not a design to build from.
3. **Foam round each pack?** The openness stays the same; the evidence gets weaker. A wrapped pack holds its heat, so more cells may follow, and no test covers that. Plastic foam is fuel. Only mineral or ceramic wool, never over the place where gas leaves.
4. **What rules it out for us:** these packs are IP21, not made for spray and road salt, and their open paper is for one pack alone. Whether fire goes from pack to pack is unknown, so all six count.

**The same for the two Discover units at the drawn place** (bottom 227 mm above the road, under the garden's edge): the edge above is the flat roof of point 2. Not supported as drawn.

## Order we would choose

1. Discover units clear of the outline above them, shield G, 3 m to openings. **Stops if the maker does not allow road salt, dew and the shaking of a trailer in writing,** as today's manual does not.
2. The same type of unit from another maker with a whole-unit test. The larger Pytes ran away in all 16 cells; plan for eight times the gas.
3. Today's packs under a roof with one shield: only if they can be kept dry, which nobody has shown.
4. Any closed box of ours: no.

Filling a closed box so that hardly any free air is left does not help on paper: gas of one cell still needs a way out, the filling blocks it, and then burns outside or in the cracks. We found no test. Not followed further.

## Checks

One separate review, a Claude helper and not a person, who read the report's text again: 11 findings, all worked in. The worst: build-up A was called enough on a ten-minute figure, and 3 m a supported distance. The corrections were not reviewed again. The tests repeat our sums; they prove nothing about a fire.

**Decides:** a fire engineer, and the maker's written answers on position, shaking, gas outlet and whether both versions are the same inside.
