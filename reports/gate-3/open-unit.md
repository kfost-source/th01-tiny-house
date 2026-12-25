# A closed battery unit in open air: what its fire test shows, and how far away it must stand

**DRAFT for the shorter gooseneck. Paper and hand sums, no test of our own. Nothing here calls a place or a unit safe.** Follows [blast-vent.md](blast-vent.md). Candidate and its data: "Which batteries keep a fire to themselves?" on branch `gate2/battery-box`.

**Result: a clear step forward against any closed box of ours, but not yet at the place now drawn.**

- **What the test showed, once:** with one cell heated on purpose, four of 16 cells ran away. No flame outside, no blast, no flying parts, and the units beside it did not catch. No box of our own has anything like that.
- **What it does not prove:** that our wall survives, that gas cannot collect at our house, or that a unit that is shaken, lies on its edge, or is wrapped behaves the same.
- **Under the garden's edge is not open enough.** Gas rises and collects under any floor or flat roof. The unit must stand clear of the outline above it, or that underside must slope outward without pockets and be a shield itself. The second way is unproven.
- **Distance:** 3 m to air inlets. For doors and windows our first 3 m asks more than any rule we found and is now split by what the opening is for: see [Our rule against the published ones](#our-rule-against-the-published-ones).
- **Of the places now compared none is shown to work.** Under the neck (B) is out. The sun side ahead of the wheels (A) fails as sketched: the units lie under the floor's edge, and gas can reach the front door, the bath's only way out in that fire. **A unit that swings or slides out needs at least 2 m of air to be worth studying, and even then its gas reaches the front door.** **Carts are the only way with no roof, wall or window over the fire,** but they depend on people every day.
- **The shield is heavier than counted:** 69 to 91 kg behind two units instead of 26. With the 354 kg of the battery thread that makes **at least 397 to 419 kg, against 362 today;** a stronger frame, protection against salt and the hand switch are in neither. It is chosen for the fire, not for the weight.

## What the report says, and what we could still to be read

[Unit test](https://discoverenergysys.com/s4x_files/resources/830-0106-helios-ul9540a-3batt-testreport.pdf), TÜV Rheinland, 25 to 27 September 2025. **Read as text through a reader program; drawings and photos not seen, so a person must open it before money is spent.**

| Point | In the report | Means for us |
| --- | --- | --- |
| Which unit | Only the house version, 52-48-16000 | The vehicle version is not named. The maker must confirm it is the same inside |
| Position | Upright on a wall, middle 1.22 m above the floor, indoors, no wind | Ours lies on edge, low above the road: not covered |
| Wall | At least 13 mm gypsum board, painted black, reached 75 °C | It passes because the limit there is 123 °C. **Our foam softens near 75 °C and has thin glass-fibre skins that burn: the same 75 °C is a failure for us** |
| Distance to the wall | Lengths of 490, 25.4 and 1,220 mm. The battery thread had the pages read on Kurt's computer: 25.4 mm between units, the same probably to the wall behind; 490 mm to the edge of the measured wall | The 75 °C probably belongs to a gap of only 25 mm |
| Gas | 684 L that burn, 197 L carbon dioxide | Comes out unburnt here. It may still find a spark outside |
| Hydrogen fluoride | Not in the text | Still unknown. Iron phosphate cells burnt over a flame gave 12 to 198 g per kWh ([Larsson 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5577247)), whole packs with a few failed cells far less. **No normal distance downwind can be called safe while a cell bursts.** So people go far away, crosswise to the wind, and a way out must not lie beside the unit |
| Where gas leaves the case | Unstated. Brown stains on the long side with the connectors | Must be known: that side must not face house, door or road |
| Heat | 7.11 kW/m² on the right neighbour's narrow side, 1.05 on the left one's, 0.35 on the wide side, 0.22 at the "emergency exit" (1.3 allowed; its distance still to be found). Highest heat release 6.72 kW | One side is much hotter. Find out which, and turn it away from doors and seats |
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
| Doors and windows | See [below](#our-rule-against-the-published-ones): 0.91 m at the least, and every room keeps another way out | 2.4 m of burnable gas in still air from four cells |
| Air inlets, hand vent | 3 m at the very least (SAF-14), better on the other side of the house. **Open:** they draw gas in, and no sum covers that | Fans must stop on battery gas |
| Seats outdoors | 3 m. At the first alarm everybody goes far away, crosswise to the wind | Heat, poison |
| Glass above a unit | Fire-rated or toughened glass in a metal frame, as the engineer says. ASSUMED | Flame: at 0.95 m about 4 to 7 kW/m² (CALCULATED); ordinary glass may crack and is then an opening |
| Anything above | Nothing up to the roof edge; the roof edge itself not a gutter for gas | Gas rises |
| Skirt, snow, guard | None that holds gas; 30 to 50 mm air gap behind a sun shade, open at top and bottom | |
| Heater exhaust, inverters, sockets, switches | 3 m, or above no gas path | Sparks. PROPOSED |
| Rear end, wheels | Not there | Crash; a burst tire |

## Our rule against the published ones

| | Doors and windows | Else |
| --- | --- | --- |
| House code for one and two families, [2021 IRC R328.4](https://iaeimagazine.org/issue/winter-2024-issue/energy-storage-systems-ess-installed-at-dwellings/) as quoted there | **0.91 m** from doors and windows that open straight into the home | [20 kWh a unit, 80 kWh on outer walls](https://code-authorities.ul.com/wp-content/uploads/sites/46/2021/08/ESS-Separation-Max-Quantities-2021-Residential-Requirements-002_TLrev_08272021-002.pdf); 0.91 m between units unless the test shows less |
| [New York City](https://www.nyc.gov/assets/buildings/rules/1_RCNY_3616-07_prom_details_date.pdf), one and two families | 0.91 m | Wall or barrier that does not burn |
| Maker | 0.91 m | 25 mm between units |
| Our SAF-01 | 1 m from the vent to an exit, and no jet that reaches the way out | |
| Our SAF-14 | | Air inlets 3 m from a battery vent |
| This report, first version | 3 m to all | |

**Yes, 3 m to every door and window asks more than we found published.** For heat it is more than needed: about 0.7 kW/m² at 3 m even with two cells burning at once. For gas and poison it is not: our sums still find them at 3 m. **0.91 m is the published least for mounting, not a safe distance, and alone it is not enough for us:**

- Those rules are for listed units that stand still at a normal house. Ours is towed, and its test covers another version and another position.
- This house holds about 34 m³ of air. If all the gas of four cells came in, that would be about 2,200 ppm of carbon monoxide; in a house of 300 m³ about 250. Only 2% of it may come in to stay at our 50 ppm.
- 0.91 m lies inside the 1.5 m of burnable gas from one cell in still air.

**So we propose, for requirements and a fire engineer to decide:**

1. **0.91 m at the least** to every door and window, above and to the side.
2. **In a battery fire each room keeps a way out that does not pass the units,** on another side of the house, **and it is shown that this way stays below the limits for gas and carbon monoxide** (SAF-10). An opening near the units may still serve for other fires.
3. **Air inlets on another side,** 3 m or more. Battery gas stops every fan that moves room air.
4. Windows less than 3 m away open only as a way out, not for airing, with a contact that warns when one is open. One exception: the carbon dioxide alarm (SAF-14) needs a bed window; then the one on the far side.
5. Shield G, and nothing that burns above the units as far as a flame reaches.

SAF-01 says no jet may reach "the way out". That may mean every opening, or the way needed in that fire. **The rule must say which.** We do not change it here.

## The places

Layout's plan `gooseneck-7400.yaml`, first version, x from the lower front wall. CALCULATED from it.

### A. Sun side, ahead of the wheels

| Room, battery burning | Way out | |
| --- | --- | --- |
| Bed | Door-side window; stairs and front door | Sun-side bed window starts 1.2 m ahead of the units: do not count on it |
| Bath | Its door, then the front door on the other side | **Bath window is right above and lost** |
| Table, kitchen, garden | Front door, rear window, kitchen window | |

**So each room has a door or window on another side.** For the bed two ways remain, for the bath only the front door. **Whether that door can be used is still to be shown:** it is 2.15 m away, straight across. In light wind toward it our rough sum gives 4% gas while four cells burst and 10% for one fast cell (limit 5.8%), 3,600 ppm of carbon monoxide (SAF-10 allows 1,400) and far too much hydrogen fluoride.

- **It is not open air.** On edge the units' top is 0.69 m above the road; the floor's underside is at about 0.70, and the body cannot get narrower or the units stand further out on the road. So the floor and wall are the roof over the fire, and the neck's underside begins about 0.1 m ahead. It would need a recess in the house's side, open outward, with a steep, tight, shielded ceiling, or units that slide out when parked. Neither is drawn.
- **On edge or upright:** on edge there are 1.09 m to the bath window's sill and 0.95 m to the garden window, which lies over the second unit: both pass 0.91. **Upright, as tested, there are 0.65 and 0.51 m: both fail.** The position that fits is not the tested one.
- **Do not make the bath window fixed, and do not take it away.** Hob and power bay are close to the front door. In a fire there the bath window is the bath's only way out. So it stays a way out for other fires, shut in daily use.
- **Wall and glass:** shield G to at least 1.6 m above the units, about 2.3 m above the road; above that nothing that burns, up to the roof edge, because two fast cells give a flame of 2.3 m. Glass in this area in metal frames and fire-rated. **How long: 30 minutes** (SAF-01), and at the least the time to get out, three times 71 s for the bed. G holds 26 to 31 minutes in our furnace sum, so it is on the edge.
- **Gas under the house:** a plate or flap from the shield to the ground when parked. Its ends stay open, so it slows the gas and does not stop it.
- **Must move:** bed air inlet (right above), backup heater (x 1,950 to 2,600, touches the units' place), low power box (stands there now), the heat pump's outdoor part (about 0.6 m away, sparks and a fan), the hand vent in the front door (2.15 m, SAF-14 asks 3). The mushroom outlet above needs a flap that shuts.
- **Weight and road:** the shield from the ground to 1.6 m above is about 5.7 m², **116 kg** before cut-outs. The hitch comes to about 24.4% against 21 (battery thread). The front tires begin about 0.33 m behind the units, and a side hit is still to be looked at.
- **It needs people too:** flap down at every stop, snow cleared, windows shut.

**Verdict: fails as sketched.** Only a changed house side could be studied.

### B. On the front wall under the neck, upright

- **The bed floor is the roof over the fire.** The units' top is about half a metre below it. Every flame we count, 0.9 to 2.3 m, hits it and spreads along it to both edges. Both bed windows begin only 0.33 m above that floor, one on each side. **So one fire can take both windows.** Stairs and front door stay, one way for two sleepers, who meet smoke first.
- **Gas:** the neck's frame makes pockets of about 0.8 m³ (ASSUMED 0.15 m deep). One cell's 220 L fill them far above the burnable limit, under the sleepers. A slope of 1 in 5 needs about 0.4 m of height; the truck swings below, so there is none to give.
- **The floor would have to hold** the direct flame for the whole time that anybody may sleep through an alarm. We give no number: we would not build on it.

- **Layout's newer spot** (y 710 to 1,680, x -400 to -153, top 1,577 mm above the road, under the strip between bed and stairs, passed on 2026-12-25) puts nobody's bed over the units, but brings the front door to about 1.3 m, the bed windows to 1.0 m or a little more and the bath window to 1.09. **All four ways out of the front half are then within 1.3 m of one fire.** Left are the rear and kitchen windows; sleepers would have to come down the stairs right behind the burning wall. Review still due.
- **Three open sides under a floor are not open air.** Under a smooth, flush floor hot gas would run to the edges and out, and there it rises past the bed windows. The neck's beams hang about 0.2 m below the floor and hold it back.
- **If somebody still wants to test it:** 30 minutes (SAF-01) with flame straight on wall and floor. G holds 26 to 31 in our furnace sum, too close; E (two 20 mm microporous boards, 22.6 kg/m²) 42 to 57.

**Verdict: out,** also with a slope. The tested position and the distances to the windows, 0.98 to 1.18 m, do not mend that. The heat pump's outdoor part also stands on that wall now.

### Carts

- **Not judged by another rule, but by another danger.** No wall, no roof and no window above, so flame does no harm to the house. What is left is gas and poison along the ground.
- **Further is better, and we have no figure to call enough.** Our rough sum in light wind straight at a door gives, for one fast cell, 5.4% gas at 3 m and 3.0% at 4 m (limit 5.8%), and about 1,000 ppm of carbon monoxide at 4 m, 170 at 10 m while four cells burst; hydrogen fluoride may be far worse. **The rule behind it is made for 100 m and more; at half the wind the figures double, on a calm night they may be several times higher.** **For planning: 10 m or more** (changed from 5 on 2026-12-25, because one fast cell reaches 5.8 m in light wind and about 16 m on a calm night). Still to be shown to be enough, above all not for hydrogen fluoride. Windows shut, fans off; out by the door away from the unit, then crosswise to the wind and far away.
- 2 m between the two carts, on bare ground or a mat that does not burn, never dry grass; the side with the connectors turned away from the house, since stains were found there after the test.
- **Under the house with people inside is not allowed,** and that is the weak point: it depends on a tired person every evening. A forgotten cart is the worst place of all, under the floor. So the house must notice: with a unit still in its road place and somebody inside it sounds a warning, and only lights and alarms run. PROPOSED, still to be designed.
- On the road the people sit in the truck. An alarm in the cab, stop, get out, stay away. The house may be lost.

**Verdict: best in a fire while parked, if it is done every time.** People do not do such things every time. To study, not to choose yet.

### Units that slide or swing out: how far is far enough?

**1.0 m is not enough. 2 m is only the least worth studying: still to be shown to be enough for flame, and not enough for gas.** CALCULATED by hand (`open_unit.py`); the distances of the two arms are the battery thread's (`battery-choice.md`, branch `gate2/battery-box`).

| Air between unit and wall | Flame and heat on the wall | Gas |
| --- | --- | --- |
| 0.3 m | A leaning flame touches it; up to 24 kW/m² | As place A |
| **1.0 m, swing arm** | A flame leaning 45° stops 0.1 m short, in stronger wind it touches; 4.4 kW/m² upright with two fast cells, about 15 leaning, enough to crack ordinary glass (from memory). **Keep shield G and fire-rated glass** | Four cells make burnable gas out to 1.9 m in still air: it touches the wall and can run under the floor |
| **2.0 m, arm with a pull-out part** | Falls short by about 1 m for two fast cells; 1.3 kW/m² upright, about 2.4 leaning. **Keep shield G** until a fire engineer says otherwise: burning gas can reach the wall | In still air the burnable part ends just before the wall (all 16 cells: past it). **In light wind one fast cell brings about 10% to the wall, burnable, and it can run under the floor** |
| 3.0 m | 0.6 kW/m² | A quarter of the limit just reaches the wall in still air |
| 5 m or more | 0.2 kW/m² | As carts |

- **Gas is a question of the way out, not of the wall.** In light wind straight at an opening it falls to a quarter of the burning limit after 3.7 m with four cells in 5 minutes, as in the test, and after **5.8 m** with one fast cell in 30 seconds; carbon monoxide to 1,400 ppm (SAF-10) after 3.4 m with four cells, **5.4 m with one fast cell**. At half the wind 1.4 times as far; on a calm night about 2.7 times, 10 to 16 m, and further in less wind.
- **So no arm passes for gas.** With 1 m of air the front door, the bath's only way out in that fire, is about 3.3 m away: 1.8% gas, 4.5% from a fast cell, 1,500 ppm of carbon monoxide. With 2 m it is 4.3 m: 1.1%, 2.6%, 900 ppm, **but 2,200 for a short time from a fast cell.** Better than A's 2.15 m, and still over a quarter of the limit with a fast cell. Hydrogen fluoride is far too high in every case. The house in between helps by an amount we cannot give. **Bath and bed each need another way out, on a side without a unit.**
- **A slide straight out** gets the same distances as an arm. It must bring the whole unit clear of the roof edge, about 0.7 m at the least for gas that rises straight up (ASSUMED spread), so the 2 m cover it. The hole it leaves in the side must shut by itself, or gas goes in there under the floor.
- **Forgotten or stuck, either one is place A.** The same warning as for carts, and the house runs only lights and alarms. A locked arm that opens on the road is a danger of its own.
- **What an arm must have before anyone draws more:** 2 m of air; no window, door or air inlet within 3 m of the unit's outer place except glass that is fire-rated and fixed; connectors turned away from the house; bare ground below; two locks and a contact for the cab.

**Verdict: second to carts.** Worth a drawing only at 2 m, and only if the bath gets another way out. At 1 m it is place A with less heat. As sketched it fails our own list: the bath window is at most 2.5 m away and must open.

### Another product: put in its gas

`python3 sim/fire/open_unit.py --litres 300 --seconds 60` gives the distances for any unit from two lines of its fire test: all the gas it lets out, and how fast. `--limit` and `--co` take its own burning limit and share of carbon monoxide; without them it counts with this gas. **Run it for the fastest single cell too, and use the largest of all the distances.** Never enter the length of the whole event alone: an hour's average gives 1.1 m for this unit, one fast cell 5.8 m.

| Gas let out in one event | Still air, to a quarter of the limit | Light wind, all in 30 s | Light wind, over 5 minutes |
| --- | --- | --- | --- |
| 50 L | 1.2 m | 2.8 m | 0.9 m |
| 100 L | 1.5 m | 3.9 m | 1.2 m |
| 220 L, one cell of this unit | 1.9 m | 5.8 m | 1.8 m |
| 880 L, its four cells | 3.1 m | 11.6 m | 3.7 m |
| 3,520 L, all 16 | 4.9 m | 23.2 m | 7.3 m |

**How fast counts as much as how much:** both under one square root. **No amount of gas is shown to be safe at the front door.** For burning alone, 3.3 m away in light wind, a quarter of the limit is reached at about 70 L in 30 seconds or 700 L spread evenly over 5 minutes; at half the wind at half of that. Hydrogen fluoride may be far too high even then. A quarter of the gas halves the distance in wind. So ask a maker for the litres **and** the time of each cell, and for hydrogen fluoride, which this sum leaves out. Under a floor, in a corner or in a box these distances do not hold at all.

### Behind the wheels with a tight, sloped steel floor above

It helps, and it is **not enough.** Fall 1 in 5 toward the outside, one sheet without holes, G above it. But the frame rails stand on both sides, so gas has to pass under or over them, and the slope ends below the table and the rear window. Six packs may all burn, for longer than the 26 to 31 minutes that G holds in the furnace sum. Only a fire test of the whole arrangement could show it.

### Side by side

| | Fire while parked | What it hangs on |
| --- | --- | --- |
| **Carts** | Nothing above or beside; gas and poison along the ground remain | A person, every stop; the warning when forgotten; the maker's word on towing |
| **An arm or slide, 2 m of air** | Flame falls short of the wall for two fast cells by the sum; burnable gas can reach it in light wind; front door 4.3 m away, over the limits with a fast cell | Bath needs another way out; also people |
| **A with a recess** | Bath has one way out, 2.15 m from the fire | A new house side, a shield of 116 kg, a test; also people |
| Behind the wheels | Under the table | A test of the whole arrangement |
| B, any closed box of ours | | No |

**On fire alone we put carts first.** Whether people will roll them out at every stop is Kurt's to say, and a fire engineer must agree to either.

## The shield

- **Without a flame** build-up A (steel, 25 mm blanket, steel) is **still to be shown to be enough** either: at 250 °C on it, 53 to 56 °C behind it after 10 minutes, 73 to 111 after 20 and 80 to 247 after two hours, against 70 for our foam. The 250 °C come from another maker's pack; smoke came for hours in this test. G gives 57 to 150 after two hours, so it needs its air gap too.
- **With a flame on it, A is not:** 173 to 200 °C behind it after 5 minutes. **G** (blanket and 20 mm microporous board, 20.2 kg/m²) stays at 40 °C for 10 minutes and at 74 to 95 °C after 20.
- **So: G,** nothing that burns in it, with an air gap to the house wall open at top and bottom. From the units' bottom to 0.9 or 1.3 m above them, and 0.3 m to each side: 3.4 to 4.5 m², **69 to 91 kg. That is the least, not a result:** 0.9 m covers only the test's average, and a fast cell reaches 1.6 m, more if the gas leaves at the top. The 0.9 m² of A for each unit assumed so far is about twice the unit's outline and leaves out the flame above it.
- **To save weight:** stand the units further from the wall, or have only the reach of the flame in G and A beside it. Still to be worked out.

## Today's six packs under an open roof

**Answer: a hood closed on three sides is still a box. A roof with one shield is open, but these packs do not belong outdoors.**

1. **How open?** The published rule for a hood closed on three sides, packs counted (outside the range it was made for): long side open 0.15 to 2.0 bar; bottom and half the side 0.07 to 1.5; bottom and whole side 0.04 to 0.37. Sheet metal gives way at a few hundredths of a bar and flies. **So half a side is not enough. Open means: only the house side closed, by the shield; the other three sides and the bottom free, mesh at most.** Then the rule no longer applies and no sum of ours says how high the pressure gets.
2. **Sloping roof?** Yes, a flat one holds gas. Slope it at least 1 in 5 up and away from the house, with no rim, and the whole highest edge open. That lets hot gas go; it does not prove that none stays. It also sends flame out there: **no person, seat, path, awning or window at or above that edge.** This is not a design to build from.
3. **Foam round each pack?** The openness stays the same; the evidence gets weaker. A wrapped pack holds its heat, so more cells may follow, and no test covers that. Plastic foam is fuel. Only mineral or ceramic wool, never over the place where gas leaves.
4. **What rules it out for us:** these packs are IP21, not made for spray and road salt, and their open paper is for one pack alone. Whether fire goes from pack to pack is unknown, so all six count.

**The same for the two Discover units at the drawn place** (bottom 227 mm above the road): if the garden's edge stands out above them, that edge is the flat roof of point 2. They must stand flush with the wall above or further out.

## Other questions asked

**Which units:** the Discover pair stops if the maker does not allow road salt, dew and the shaking of a trailer in writing, as today's manual does not. The larger Pytes ran away in all 16 cells: plan for eight times the gas. Today's packs under an open roof only if they can be kept dry, which still has to be shown.

Filling a closed box so that hardly any free air is left does not help on paper: gas of one cell still needs a way out, the filling blocks it, and then burns outside or in the cracks. We found no test. Not followed further.

## Checks

One separate review, a Claude helper and not a person, who read the report's text again: 11 findings, all worked in. The worst: build-up A was called enough on a ten-minute figure, and 3 m a supported distance. A second reviewer read the places: 10 findings, all worked in; the worst turned the ranking round, because place A lies under the floor's edge and its last way out is reached by gas. A third read the units that come out: 8 findings, all worked in; the worst were 2 m called enough for flame, and a litre figure that read like a permit. The corrections still need a second review. The tests repeat our sums; they prove nothing about a fire.

**Decides:** a fire engineer, and the maker's written answers on position, shaking, gas outlet and whether both versions are the same inside.
