# The garden's water: straight outdoors, past both dirty tanks

2026-12-29, plumbing thread, for [DEC-080](../../decisions/DEC-080.md). Asked by garden (`reports/gate-4/quick-move-garden.md` on `gate4/garden-always-ready`). **Design stage, on paper.** Sums `python water/plumbing/garden_gas.py`, places in `water/plumbing/plumbing.yaml` (`garden_way`), 3D check `water/plumbing/ceiling_fit.py`. x from the front wall, y from the sun wall, z over the lower floor, mm.

**Result:**

1. **The gas is hydrogen sulfide.** It comes from the old dirty water; the garden's sour water sets more of it free and pushes the tank's air out, a litre for each litre.
2. **Worst on paper: about 2,200 ppm in the tank's air, about 5,500 if a loop also holds a whole bottle of acid.** 500 ppm fells a person within 5 minutes. With the roof vent blocked it comes up in the bath: 46 ppm once mixed, 115 with the bottle, undiluted at the drain itself. 100 ppm counts as danger at once.
3. **FORBIDDEN from today: water from the garden's loops and from the dosing machine in any drain of the house** (shower, basin, toilet, kitchen sink, floor funnel), by pump, hose, can or bucket. SAF-46 carries it for the loops (`gate4/collect-after-126`); the dosing water is asked for. Pages that still order the old way are listed in section 8.
4. **The cure: one way of its own through the sun wall to the place's sewer, for all garden and dosing water.** It meets no dirty tank anywhere. +3.65 kg on the house, +2.1 kg in the truck, 3 minutes of hands (2 to 7), 15 minutes of pumping (11 if the trial allows all pumps at once).
5. **The dosing machine's rejected plant food and rinse water join it** (section 5). Soda and strip stay; the floor funnel into the rear tank goes.
6. **The rule stays until that way is built and tried.** Until then the garden has no allowed way to let its water out, so a house with filled loops stays where it is.

## 1. Which gas, and what makes it

| In the mixture | What it does |
| --- | --- |
| Old dirty water, warm and without air | Germs make sulfide in it. **This is the source.** |
| Loop water, pH 5.8 to 6.0, about 37 mg/L of phosphate's phosphorus | Turns sulfide into its gas form: 24% at pH 7.5, 50% at 7, 91% at 6 |
| A dosing fault, up to a bottle of acid in one loop | All of it becomes gas. Two plumbers died after sulfuric acid went into a home's waste tank ([CDC](https://stacks.cdc.gov/view/cdc/164396)) |
| Plant food | Its sulfate can feed new sulfide over days; its nitrate holds the germs back. Small in one pumping (general knowledge, ASSUMED) |
| Cleaner: soap, 3% peroxide | Peroxide destroys sulfide. No chlorine comes aboard (SAF-15), so chlorine gas has no source |
| Ammonia, carbon dioxide | Sour water holds ammonia back; soda from the acid can gives a little carbon dioxide. Both small here |

**What the gas does (SOURCED, [OSHA](https://www.osha.gov/hydrogen-sulfide/hazards), [NIOSH](https://cdc.gov/niosh/idlh/7783064.html)):** 100 ppm is danger at once and numbs the nose in 2 to 15 minutes, so smell warns badly. 500 to 700: collapse within 5 minutes. 700 to 1,000: within one or two breaths.

## 2. How much at worst, and where it comes out

CALCULATED for a closed tank at 25 °C, water and air in balance, which is the careful side. The front tank holds 99 L to its brim and is half full. **The sulfide in our dirty water is ASSUMED: 3, 10 and 30 mg/L.** Its hardness too. Real tanks have to be measured.

| Sulfide in the dirty water | Tank's air before | **After garden water to the 75% stop** | With a bottle of acid in it | Bath, 25 L of air pushed in | **Bath, all 84 L** | Bath, 84 L and the bottle |
| --- | --- | --- | --- | --- | --- | --- |
| 3 mg/L, likely | 205 ppm | 247 | 549 | 2 ppm | **5** | 12 |
| 10 mg/L, bad | 682 | 796 | 1,830 | 5 | **17** | 38 |
| 30 mg/L, very bad | 2,047 | **2,198** | **5,490** | 14 | **46** | **115** |

- **The tank is deadly before the garden adds anything.** The loop water raises the gas a little, since it also thins the dirty water. What it adds is the push: 12 L of tank air a minute, up to 84 L in one go. A shower pushes the same way.
- **Bath** means 4 m³ of air, evenly mixed. A person bent over the drain breathes far more. All dissolved sulfide as gas in the bath makes 280 ppm for the worst row. Strong acid can also free sulfide bound in the sludge, which comes on top and is uncounted.
- **Way 1, roof vent open:** out at x 4,376, y 104, z 2,900. About 1 ppm half a metre off in light wind. The vent is still on paper.
- **Way 2, vent frozen, blocked or missing:** up through the dry traps of shower and basin into the bath. Such a trap under a basin is the likely way the gas took on a boat in Sydney in 2019, where a passenger died ([OTSI](https://www.otsi.nsw.gov.au/sites/default/files/2022-06/safety_advisory_risks_hydrogen_sulphide_exposure_domestic_commercial_vessels_20200528.pdf)).
- **Way 3, the sewer hose,** where a person kneels to open the valve.
- **The older way through the kitchen sink is no better:** the rear tank takes 63 L, less than the 84, and has the same gas.

## 3. Five cures compared

| Cure | For | Against |
| --- | --- | --- |
| Through the shower, with a fixed order: dump, rinse, then garden | No new hole | The order can be forgotten; sludge stays in the tank; the push stays |
| A branch into the dirty tank's hose, past the tank | One hose | Joined to sewage: a wrong valve sends it or its gas toward the plants, or garden water back into the tank |
| A tank of its own | Works without a sewer | 84 L are 84 kg and have no place |
| A better vent alone | Needed in any case | Freezes, gets blocked, and the gas stays at the hose |
| **An own way through the sun wall** | **The two waters meet nowhere aboard.** Shortest, runs empty by itself | One hole of 40 mm, one more hose |

**Chosen: the last one.** The floor under the garden is the battery's (x 2,540 to 3,760 stays free of holes).

## 4. The way

1. **Three valves, one a loop,** each with a contact at both ends. Bought only with a spring that turns them back to the plants without power.
2. **Three lines of 16 mm,** at z 500 over the tanks, each to a mouth of its own over a small funnel. The mouths hang in open air 8 mm over the funnel's edge and above the tanks' rims (z 490). So **no tank can siphon empty and a sick root stays in its loop.**
3. **The funnel** (x 1,564 to 1,608, y 12 to 192, z 376 to 484), between the entrance cupboard and the sun tank: three walls between the mouths, a lid, a float 30 mm under the edge and a second contact above it, either stops all pumps by wire. **A pan below catches funnel, flap and wall joint and has a leak tape of its own,** since the garden's floor tray begins only at x 1,603. The funnel takes 11 L/min on paper with careful losses, 6 come.
4. **The pipe:** 32 mm, from a soft flap in the funnel through the sun wall at x 1,586, z 392, 8 mm of fall. The pipe runs empty after use, so frost finds it dry. The flap keeps cold air, insects and sewer gas out.
5. **Outside:** a lever coupling set back under a lid, flush with the wall, shut on the road. On the hose's own coupling stands a 10 mm air tube, open outdoors at z 520: it lets out the air that a belly in the hose would trap. The coupling's size fits neither the drinking water's thread nor the dirty tanks' hose. A hose of 5 m ends 50 mm over a funnel of 200 mm on one arm of a two-way piece in the place's sewer opening, with a flap against sewer gas; the dirty tanks' hose sits on the other arm: **open air between sewer and house.** The last 2 L of a loop, and a jug, go into the same funnel, while the shore plug is out.

**What makes the wrong way impossible by its pipes, what an interlock stops, and what stays a rule:**

| Wrong way | What stops it |
| --- | --- |
| Pumping into a dirty tank | **No pipe leads there.** Four lines, one funnel, one hole outward |
| Pumping without the hose | Outward they get current only through two contacts in the coupling, shut when it is seated, of different make, each seen open since the last move. They prove the house end; **somebody looks at the far end** when the hose goes on |
| A valve stuck outward while the plants are fed | Each loop's pump runs only with its valve's contact on the plants' side |
| Funnel full or hose kinked | Two contacts in the funnel and the tape in the pan, each by wire; 20 minutes at most |
| Dirty tank's hose used for it, or the other way round | The couplings differ at the house. At the sewer both end in one two-way piece, the garden's in open air over its funnel: **they meet nowhere aboard** |
| Dirty tanks emptied at the same time | One at a time. **Order: garden first, while the dirty tanks are still shut; dirty tanks last,** as in garden's time table |
| Acid in a loop | Under pH 5, or after an acid alarm, the button is dead (garden's rule) |
| The machine's can, its tub, a loop with a dead pump | A hand pump whose hose ends in a coupling that **opens only in the port at the garden's front** |
| **A bucket carried to the sink, the hose's end laid in through a door** | **Only the rule and a label at each drain: hardware leaves this open** |

**The hose's end lies 3 m straight out from the sun wall,** so 3 m or more from every window there and from the rear door. The bath window, a way out, ends 426 mm forward of the hole: the hose stays rearward of it. A sewer opening closer than that, or farther than 5 m of hose, counts as no sewer. People stay upwind of an open sewer.

**Shore power, found by wiring, 2026-12-29:** whoever stands on the soil and touches a plugged-in house can get up to 120 V through a broken site earth, and water in a hose counts as a wire (about 8 kΩ a metre in our bore, CALCULATED by wiring, conductivity ASSUMED). **So both outside hoses go on before the plug goes into the post and come off after it is out. Nothing of the daily work happens outdoors:** button, port and cans are all inside. Touching an outside hose with the plug in stays forbidden; an electrician judges whether that can ever change.

**The dirty tanks' valves fall under the same rule, plug out first** (wiring, 2026-12-29). They fill in 1.3 to 3 days, so on a post this comes every second day: post breaker off, cord out at the post, garden's hose first, then the dirty tanks, valves shut, cord in, tell the panel the post's size again. The batteries carry the house meanwhile; touching the house on its own power with both cord ends out is still OPEN for an electrician. **Next idea to work out: valves pulled by a cable from indoors,** so nobody stands on the soil for it.

**After a total blackout the outward way stays dead** until the hose has been taken off and put on once with the plug out: the proof that both contacts can open is a latch that falls without power. The machine's can then goes into a labelled can indoors.

- **One opening with the two-way piece: garden first, dirty tanks last,** since a tank emptied at full bore can push up into the garden's arm. **Two openings of their own at the place: both may run at once.** The piece adds about 0.4 kg and $40 (ASSUMED).
- **Ice closes the drop or the opening:** water backs up through the hose (3 L), then the funnel's float stops the pumps by wire. That water stays in the hose and freezes, so the hose is out of use until it is thawed with the plug out; meanwhile the cans indoors count.
- **The open drop is a break for water and gas, for electricity only once tried:** a steady stream over 50 mm conducts, about 7.5 mA at 120 V over 2 m of hose, 3 over 5 m (wiring, CALCULATED, conductivity ASSUMED; 5 is the limit). Trial: does a rose at the hose's end break it into drops at 6 L/min without clogging.

## 5. The dosing machine's water, and the regular change

**Judged: with soda and pH 7 or more the gas grows no further; pouring by hand stays the weak point.** 9 L into the half full rear tank, its air in ppm:

| Sulfide | Before | After, water at pH 7 | After, all 120 g of soda still there | In 1 m³ round the person, vent blocked |
| --- | --- | --- | --- | --- |
| 3 mg/L | 205 | 204 | 48 | 2 |
| 10 mg/L | 682 | 667 | 167 | 6 |
| 30 mg/L | 2,047 | 1,924 | 562 | 17 |

Unused soda even holds the gas back. Two things speak against that way all the same: a person opens a funnel into this tank and pushes 9 L of its air out beside their face, and one skipped soda and strip after a pump fault brings up to a whole bottle of acid into it. Kitchen water pushes air too, though with nobody bent over an open funnel. **So it joins the new way.**

- **How:** soda, stir, strip at 7 or more (tub: hand meter), **then** the hand pump. It hangs beside the strips, has 3 m of hose and goes into the can, or the 60 L tub for cleaning (40 L) and measuring (27 L). Its end sits in a port at x 1,610 to 1,640, y 762 to 798, z 442 to 474, behind a round opening in the garden's lift-off cover, over the garden's floor tray. Pump's end and port each shut by themselves.
- **A line of its own** leads into the funnel by a closed tube down to z 440, under the loops' mouths, so nothing splashes back to the plants.
- **The hand pump's stop is a valve in that line.** It is shut without power and opens by wire only with the hose on, funnel and pan dry and no loop pumping outward; the plants' pumps run on meanwhile. It has an end switch for "shut". **This line has no pH contact: soda and strip are its only guard,** also for a loop with a dead pump, which goes out by it at pH 5 or more.
- **After every use 1 L of clean water.** About 0.1 L stays in the line, so what stays is clean.
- **How much and how often (garden, SIMULATED):** 3.6 L on a normal day, 4.1 in July, with soda and rinse 5 to 6. The can stops at 9 L: **once a day,** about 3 minutes with pumping and rinse; the outside hose stays on. After a power cut in a batch 16 to 26 L.
- **Soda and strip stay as they are:** acid in the place's sewer makes the same gas there.
- **The rear tank gains that room.** The floor funnel D9 goes. Garden writes the new text of DEC-057.

**The regular change is one loop in turn every two weeks:** 21 L and 12 L of rinsing, about 17 L a week. Each loop has its turn every six weeks (garden's proposal, ASSUMED). It may wait two weeks more at pH 5.0 to 6.5, strength within 20%, no slime or smell, and with that loop's food cooked. **No waiting after illness, E. coli or dirty water:** then up to 41 L and 12 of rinsing go out, five cans. So the cans have to be there before any loop is filled.

**Road width:** the house is 2,420 mm wide, 2,438 allowed. Lid and coupling lie flush in the wall and add nothing; hose and funnel come off for the road.

**Frost:** funnel, lines and pipe run empty by themselves after each use, all but the sun wall's 137 mm lies in warm air, and the flap stands behind the coupling. The hose stays on while parked and has to hang so that it falls all the way: supports under it, since a belly full of water freezes. **Ice in the place's sewer opening counts as no sewer.** Trial in deep cold still to come.

## 6. Where the water may go

It carries plant food: about 180 mg/L of nitrogen and 37 of phosphorus.

- **Into the place's sewer or dump station,** after a look at the place's own rules.
- **A septic tank only with the owner's yes.** EPA's sheet for hemp and cannabis growers names nitrate, nitrite and phosphate as the concern and asks its Region 8 growers for a permit ([EPA](https://www.epa.gov/system/files/documents/2025-01/marijuana-grow-and-production-facility-fact-sheet.pdf)). That is a business; a household's share is smaller, and the place decides.
- **Forbidden: a storm drain, a stream, the bare ground of a campground.** In US national parks a vehicle may drain only into facilities made for it ([36 CFR 2.14](https://www.law.cornell.edu/cfr/text/36/2.14)).
- **No sewer at the place:** cans of 20 L, filled **indoors** by the same hand pump, straight from the loop's tank or the machine's can. The can's cap has the port's own coupling and a vent; a line marks 13 L. They are labelled for garden water and dosing water at pH 7 or more, only, and hold nothing from a dirty tank. A loop change (33 L) is three cans and about 8 minutes of pumping, 84 L would be seven. The dosing machine fills about one in two days. Then on a cart to a dump station. **No sewer and no free can: machine off, no acid.** **For a quick move without a sewer, the tanks stay full and the house stays.**

## 7. Weight and minutes

| | House, kg | Truck, kg |
| --- | --- | --- |
| Three valves with end contacts 0.75, lines 0.25 (garden had counted 0.75 and 0.45) | 1.0 | |
| Funnel, float, lid 0.2; wall pipe, sleeve, flap 0.2; coupling, contact, outside lid 0.25; pan and tape 0.1 | 0.75 | |
| Level sensors and button (garden's 0.2) | 0.2 | |
| Hand pump with hose 0.9, its line and port 0.2, valve 0.3 | 1.4 | |
| Pan of the outside pocket (shell) | 0.3 | |
| Hose of 5 m with air tube 1.3, two-way piece with funnel 0.8 | | 2.1 |
| **Sum, ASSUMED** | **3.65, of it 2.25 more than garden's 1.4** | **2.1** |

| Minutes | Hands | Alone |
| --- | --- | --- |
| Once at a place, shore plug still out: hose on, two-way piece in, look | 2 (1 to 4) | |
| Pumping: leaves alone, then sun wall and roots together, 6 L/min at most | | 15 |
| Leaving, after the plug is out: hose off, run out, lid shut | 1 (1 to 3) | |

The dirty tanks then have their full room for the household, and the shower stays free meanwhile.

## 8. Open

- **Wiring has drawn it:** sheet E10, `reports/gate-4/garden-water-wires.md` on `gate4/wiring-garden-water-out`.
- **Pages that still order an old way, to be mended by their owners before anybody follows them:** for the loops `garden/moving-day.md`, `garden/loop-hygiene.md`, `garden/food-safety.md`, `reports/gate-3/garden-draft12.md` (mended on `gate4/garden-water-outdoors`) and `handbook/routines/9-garden-on-the-road.md` (on `gate5/owner-guides-3`). **For the dosing machine's can and tub:** handbook page 17 and `handbook/routines/3-every-day.md`, `reports/gate-3/dosing-rejects.md`, DEC-057, the connection sheet ICD-02, the build guide's floor hole.
- **After the two readers, by wiring's point:** hoses stay on, two-way piece at the sewer, cans filled indoors. Wiring read it as a separate reader: the change holds; its two findings are in.
- **One litre by mistake into a drain** pushes out one litre of the tank's air, about 0.6 ppm in the bath at the very worst sulfide, more at the drain itself. The handbook's card 14 still says everybody out for any amount, since nobody can see how much acid came with it.
- **Garden says yes** (2026-12-29) to place, mouths, order, flow, valves and the port. Its wishes on cleaning, pump and splash are in.

- **Shell says yes** (2026-12-29, `gate3/shell-open-points`, section 4j, SIMULATED): cut 40 with a glued sleeve of 36; pocket x 1,531 to 1,641, z 337 to 447, 60 deep, corners of radius 20, glass-fibre pan glued on; 23 stay free to the garden rail's plate. Leaning on the hose uses 0.07 of 0.15 N/mm². **Wiring** draws coupling contact, float and end contacts as one chain by wire. **Garden** takes places and minutes over.
- **Trial with clean water before any plant food:** 6, then 12 L/min for 15 minutes; hose with a belly and its end 300 mm up; kinked; coupling opened while running; each contact, tape and valve failed in turn; then a night of frost. The water has only 58 mm of height to push with, flap included.
- **Measure the sulfide in our own dirty tank** after 3, 7 and 14 days of use, by a laboratory's test strip outdoors.
- **The tanks' roof vents have to stand before anybody showers aboard:** the push from a shower is the same. A gas meter for hydrogen sulfide on whoever opens a sewer valve is a cheap extra (about $100, ASSUMED).
- **The rear tank's days** still count 2.9 L a day of old plant water (`used_l_day`), the careful side; they get longer once this way is in.
- **Read by a separate reader, 2026-12-29:** chemistry, siphon and table figures held; ten findings. A second one read the mends and the dosing water: eight more, among them a hand pump without a stop and an air tube that went round the flap. All are worked in or named as open; the last mends are read by the author only.
- DEC-080 stays as decided; SAF-46 stays unmet.
