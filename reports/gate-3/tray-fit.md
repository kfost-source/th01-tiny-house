# Warm trays round shell's uprights: shape, spill, frost, pipes, feet

> **Newer, 2026-12-29: [units-inside-width.md](units-inside-width.md).** Units, trays and posts stand 60 nearer to the sun side; it holds the y values that count.

**2026-12-27. PROVISIONAL, design stage: CALCULATED by hand and small programs, tried against the solids of house draft 11; the cold test is planned. This page wins over [meltwater.md](meltwater.md) on the shape of the trays, their cable, falls when the house leans, refrigerant pipes and the units' feet.** Mounts: [shell-rear-units.md](../gate-2/shell-rear-units.md). **Two fresh readers.** The first stopped the wall bolts and the posts and found nine more points; the second read the mends: trays yes, posts through the arm yes, seven smaller corrections. Those, the struts back in place and the weights of section 7 are read by their author only.

**In short**

1. **The trays fit round the uprights with their ends set back and one tongue to the wall.** Two notches, as shell asked, would work too; they leave cold corners and take the room the refrigerant pipes need.
2. **Found, a mistake of the older page: its even rim spilled toward the rear door as soon as the house leaned by 1°.** The notch lies at the far end, and the rim stood only 10 over it. The rim now rises from 300 to 317 toward the door. The notch then runs first up to a lean of 3% in any direction.
3. **Found, a second one: the trays hold less cold than was written.** Thin sheet stays colder between cable runs, and a wet warm floor loses heat by vapour. With four runs of cord, 92 W a tray, **the whole wet floor stays above 0 °C down to about -8 °C in moving air and -3 °C in strong wind.** The older page says -16 and -8. **So today's limit for living aboard, a real -5 °C, holds in moving air and fails in strong wind.**
4. **A dead cable gives less time: the lower tray spills after about 7 hours in the wettest hours of steady heating, 4 with both units flat out; with the house 1° off level after 4 and 3.** The older page says 5 to 21.
5. **Refrigerant pipes get shorter with the higher units, by about 0.35 m each,** because the indoor units hang higher still. A way for both pairs is tried and fits.
6. **The posts under the units:** a post standing on the arm has no way for its load. Cure in section 6: posts that pass through the arm, for shell to accept. The top wall bolts move under the struts, which shell's page already mends.
7. **Weight: about 0.1 kg less than booked.** +0.25 kg for the trays; revision 27 books 0.25 for longer pipes, which get shorter, and 0.25 for stronger posts, which are in shell's 5.8 kg already; the longer posts of section 6 add 0.15. **And the old wall arms, about 4.5 kg, are probably booked beside the uprights that replace them** (section 7).

**The rule for use stays:** nobody stays aboard when 3 °C or colder is measured or forecast before the next morning, until the trays have passed their cold test, wet and in wind. After it, strong wind keeps a limit of its own. SAF-22 and SAF-25 stay unmet.

mm; x from the front, y from the sun side, z from the floor. `sim/moisture/tray_fit.py` (sums), `sim/moisture/meltwater_fit.py` (solids), `sim/rear-units/unit_feet.py` (feet).

## 1. Shape

| Way | Inner corners at the wall | Room for pipes beside the upper tray | Verdict |
| --- | --- | --- | --- |
| Two notches with rims (shell's list) | 4, and two cold ends behind the uprights | none | works, second choice |
| Straight wall edge at x 4,867, boot moved out | none | yes | boot rubs on the lower unit's back, 2 mm left |
| **Ends set back, one tongue between the uprights** | 2 | 44 deep | **chosen** |

| Part | x | y | z, lower tray | z, upper tray |
| --- | --- | --- | --- | --- |
| Tray, outer edge | 4,867 to 5,193 | 1,560 to 2,280 | | |
| Tongue to the wall, lower tray | 4,823 to 4,867 | 1,815 to 2,100 | | |
| Tongue to the wall, upper tray | 4,823 to 4,867 | 2,030 to 2,100 | | |
| Foam and skin | 10 round the metal, 20 below | | from 240 | from 905 |
| Floor, 2% fall to the spout | spout 4,840 / 1,851 lower, 4,857 / 2,070 upper | | 260 at its lowest | 925 |
| **Rim, straight slant** | | from 2,280 to 1,560 | **300 to 317** | **965 to 982** |
| Notch, 60 wide | 4,900 to 4,960 | 2,280 | 285 | 950 |
| **Collars, four a tray, standing in the floor,** 30 outside, wall 0.6 | 4,949 and 5,159 | 1,671 and 2,169 | up to **317** | up to **982** |
| Sump at the lower spout | 4,833 to 4,865 | 1,831 to 1,871 | floor of it 232, foam down to 212 | |
| Boot: 55 x 55 with foam, below z 325 bare pipe of 32, a sleeve that slides up 20 | middle 4,857 | middle 2,070 | end at 298 | from 925 |

- **Ice at the uprights, the question of the second reader of shell's page:** with notches only 3 to 7 of air stay there and no room for foam. Here the tray ends 12 before the uprights, with 10 of foam round the whole rim, and the warm metal is 22 away. What runs down the uprights falls past the tray. Rim and foam stay clear, so ice there has nothing to grow from but rain.
- **Collars are open pipes, higher than the water can rise.** The post (20, its ring 25) passes freely, so nothing has to seal. A rubber hat on the post, 40 across, throws drips from the unit into the tray.
- **Clear:** 12 from the set-back edge to the uprights, 5 from the tongue to the upright at y 2,125, 7 from the boot to that upright.
- **Lower spout:** the pipe comes through the wall from the cupboard side and ends in a rubber ring in the sump's wall face. Drawn back 30 it frees the tray.
- Water that runs down the uprights and arms themselves (rain, dew) falls outside the trays, as it does from the wall. The drip cap keeps the wall's share small. Look at the steps on frosty mornings.
- **Metal:** 0.6 sheet, welded or folded and glued; all seams above the water line except sump, spout and collars. Fill each tray to the notch for a day before it is hung.

**Order, up:** uprights with arms, wall pipe drawn back, trays pushed in from outside on the arms, posts dropped through the collars and bolted from below, wall pipe and boot sleeve into place, hats, lower unit, upper unit, refrigerant pipes last. **One tray down for repair:** the units over and under it are unbolted at the feet and set aside on their loose pipe loops (two people, a stand); for the lower tray that is the lower unit alone, for the upper tray both, as only 20 stay for a spanner between arm and lower unit. The four posts are pulled up through the collars, spout and sleeve drawn back, tray out toward the rear.

## 2. Spill when the house leans

Worst of all directions; "over the water" means while the notch runs.

| Lean | Rim over the water | Collars over it | Kitchen funnel's rim over it | Lower tray holds | Upper tray holds |
| --- | --- | --- | --- | --- | --- |
| Level | 15 mm | 32 | 25 | 4.4 L | 4.1 L |
| 1° (1.75%), the most for sleeping aboard | 11 | 21 | 15 | 2.9 L | 2.7 L |
| 3%, the most for parking | 8 | 13 | 7 | 2.0 L | 1.9 L |

- **With the older even rim of 295 the first line is 10, the second -3, the third -13:** water over the edge toward the door.
- At 3% the floor lies uphill in part: puddles of 5 to 6 mm stay and are warm. At 1° everything still runs off.
- Water stands a few mm high at a metal lip before it runs, so at 3% the true margin is about 4 mm. **Fill test: at level, at 1° and at 3% toward the door.**
- **Time until a tray with a dead cable spills,** if all water stays in it (0.67 L/h in the wettest hour of five cities, 1.0 with both units flat out):

| Lean | Lower tray, both units' water: wettest hour / flat out | Upper tray, its own unit's half |
| --- | --- | --- |
| Level | 6.6 h / 4.4 h | 12 h / 8 h |
| 1° | 4.4 h / 2.9 h | 8 h / 5.5 h |
| 3% | 2.9 h / 2.0 h | 6 h / 4 h |

Ice grows uneven, so an earlier spill is possible. The alarm comes after 45 minutes (wiring), and its text stays right: look at the steps, grit, mend or leave the same day while the way is dry.

## 3. Frost and cable

A plane model of the sheet (5 mm grid, sheet alloy with 160 W/mK, ASSUMED) with rims and collars as fins.

| | Lower tray | Upper tray |
| --- | --- | --- |
| Cord under the floor, 27 W/m | 3.3 m, 89 W | 3.1 m, 83 W |
| Tail through the wall or down the boot, 10 W/m | 0.3 m, 3 W | 0.9 m, 9 W |
| **Together** | **92 W, 0.8 A** | **92 W, 0.8 A** |
| At -5 °C, wet: coldest and warmest spot of the floor, lip of the notch | +3, +12, +8 °C | +3, +11, +8 °C |
| **Whole wet floor above 0 °C down to, moving air / strong wind** | **-8.7 / -3.1 °C** | **-8.4 / -3.0 °C** |
| Half of it wet | -10.4 / -4.2 | -10.3 / -4.2 |
| Dry | -12.7 / -5.7 | -12.7 / -5.7 |
| Lip of the notch, wet | -15 / -7 | -15 / -7 |

- **184 W in all; wiring drew 186, so its feeds and night sums hold.** The split changes: 92 and 92 in place of 84 and 102. The energy for frost was counted without vapour and will be higher; the 184 W are the most.
- **Below these limits** ice grows from the coldest strips first, between the runs. The channel of the notch and the spout stay open longest.
- **Way of the cord, lower tray:** (4,843 / 1,851), (4,843 / 2,078), (4,893 / 2,078), (4,893 / 1,580), (4,985 / 1,580), (4,985 / 2,150), (4,893 / 2,150), (4,893 / 2,262), (5,088 / 2,262), (5,088 / 1,580), (5,178 / 1,580), (5,178 / 2,262). Upper tray: starts at (4,857 / 2,070), (4,843 / 2,046), (4,893 / 2,046), its third run turns at y 2,125, the rest is the same. No crossing. The last run passes between collars and rim, 1.5 from the collars' weld and 2.5 from the rim; the tape is cut round the collars.
- **Kind: a round silicone cord of 5 mm with an earthed braid, constant 27 W/m, for 105 °C and more** (ASSUMED, product still to be found). The usual flat self-regulating cable is 10 to 12 wide and is made to bend over its flat side only, so it does badly at four turns on a sheet. **The price: such a cord has no limit of its own.**
  - On good contact its hottest spot stands 25 K over the air. **Where the glue lets go over 0.5 to 2 mm, the cord itself runs 70 to 120 K over the sheet** (the reader's sum), and a switch on the sheet is blind to that.
  - So a strip of aluminium tape, 50 wide, holds the cord to the sheet along its whole length, and glue and first foam layer are made for 105 °C and more. **Bench test: 100 mm of cord loosened on purpose, 24 hours on, foam and glue unharmed.** If it fails: a cord that limits itself.
  - **Cut-out at 60 °C with a hand reset, heat fuse at about 80 °C.** At 40 °C a hot summer day alone would trip it, and the tray would be dead at the first frost. **Each autumn: try both trays by hand** ("tray warm after 20 minutes").
- **The tails are a thin self-regulating cable of 10 W/m.** The cord of constant power would bring the foamed boot to 100 K over the air; this one can reach 37 at most.
- **Rims and collars** (dry sum): over a floor of +2 °C their upper edge has about 0 °C at -10 °C, and -1 at -8 °C in strong wind. A thin edge of ice above the water line does no harm; the notch is on the last run and stays warm longest.
- The unit's own cold air, snow in the trays, wind above 25 W/m²K, and lumps of ice that fall from the coil are left out: 1 kg of ice takes a tray's whole heat for more than an hour.
- Thermostat between run 2 and 3, at (5,036 / 1,580), the coldest spot. The two eyes stay: spout and notch.

**Newer, 2026-12-27: [climate-draft12.md](climate-draft12.md) wins** on the foot's lock, boot, its cable and the upper tray's collar, the lower cord's start, and on how the refrigerant pipes are bent and where their joints stand.

## 4. Refrigerant pipes

| | Garden unit (upper) | Rooms unit (lower) |
| --- | --- | --- |
| Way outdoors | hole y 2,020, z 2,070; across at z 2,050 to y 2,249; down behind the units; round their corner to the valves | hole y 600, z 2,100; **down first to z 2,020, so that rain runs away from the hole,** then falling to 1,996 over the rear door to y 2,179; down behind both units; round the corner |
| Length of the pair with 0.4 m for a loose loop | **1.7 m** (2.1 with the old height) | **3.8 m** (4.1) |
| Weight, 0.39 kg/m with foam (CALCULATED, wall 0.8 ASSUMED) | 0.7 kg | 1.5 kg |
| If bought filled, 16 ft = 4.9 m | 1.9 kg, 3.1 m too long | 1.9 kg, 1.1 m too long |

- **Booked: 6 kg.** Two filled sets, clips and the coil of spare pipe come to about 4.2, with a gutter under the pipes over the door (0.8 m, falling to the corner side, so that drips land beside the way out).
- Both pairs lie flat on the wall in the strip y 2,150 to 2,280 behind the units, 28 deep of the 104 there; the rooms pair passes the upper tray's set-back end.
- **Spare length:** one flat coil, 250 across, on the wall over the upper unit. The [set's manual](https://hvacdirect.com/media/pdf/Infinity-DIYC-LS-R454B-im-en-01-080725.pdf) allows bends of 100 radius and more, at most three times. **This way has more bends than three: the maker has to say whether that means one spot or the whole pipe.** Else a pipe cut to length and filled by the technician.
- **A sister unit's [manual](https://hvacdirect.com/media/pdf/Infinity-DIYC-MZ-ODU-im-om-en-01-060325(16122300A25232).pdf) asks for 3 m of pipe at least, against shaking and noise.** The garden pair needs its coil for that.
- **For SAF-25: no joint near the rear door.** The rooms unit's hole lies 100 from the door's side. Its pipes run over the door in one piece, and the joint goes to the sun side of the hole, pressed and permanent, or down to the valves (a screwed one is forbidden indoors, [climate-draft12.md](climate-draft12.md), section 4).
- **Valves:** ASSUMED on the corner side, as such units usually have them. **Corrected 2026-12-29:** at the places on this page the cover stands at y 2,345 and the house measures 2,491; **2,438 is allowed** (DEC-004). Units, trays and pipes therefore move 60 toward the sun side: [units-inside-width.md](units-inside-width.md) wins on every y value here. The first thing to look for on the real unit.

## 5. Feet, and what the maker's data must show

**Joint at each foot (two parts of rubber, metal on both sides):** the post ends 10 under the unit (z 330 and 995) with a plate of 40 across and a thread M8 in a plug; bolt with a locking washer that is bent over, the only lock; rubber ring 40 across and 10 thick; the unit's foot; second rubber ring; steel washer 40 across, 3 thick; sleeve that sets the squeeze. **If the rubber goes, the washers still hold the foot,** as they are wider than its slot. The makers' manuals name M10 for the feet, so M8 stands in a slot made for M10: the sleeve fills it. About 0.07 kg each, inside shell's 1.1 kg of small parts.

**What a foot carries** (`unit_feet.py`, unit 26 kg; road with the factor 1.5):

| N for one foot | Pull up | Push down | Sideways |
| --- | --- | --- | --- |
| Road, all four posts | 370 | 740 | 300 |
| Storm 45 m/s, all four | 660 | 620 | 550 |
| Any one post open, road or storm | **1,060** | **1,070** | **690** |

**The makers' public manuals read so far (two of ACiQ, one named in section 4) say nothing about vehicles, and storing or moving is by the original packing only.** To ask the maker, or to find in the data:

1. Drawing of the foot: thickness of the sheet, slot, distance of the holes, how the foot is joined to the floor sheet. **Must show 1.1 kN up and down and 0.7 kN sideways at any one foot without tearing.**
2. The housing with the compressor: 4 g down, 2 g up, 0.8 forward, 0.5 sideways (before the 1.5), again and again, bolted by its four feet and out of its packing.
3. **Compressor on its own rubber feet:** weight, how far it may swing, transport bolts, and how much its pipes bend. This is the likeliest part to break, by judgment.
4. Shaking for the whole life of the house: a test level and hours, for example a transport test of the packed unit, and what changes without the packing.
5. Whether running, resting and leaning by 3% are allowed after a drive, and the wait before the start.
6. Yes to a tray under the feet, 170 between the units, 96 to 104 behind them with two uprights of 40 in it (about 5% less opening), and to cooling air in a storm-proof mount.
7. Side of the valves, holes in the floor for the meltwater, a heated floor.

**If the maker stays silent:** one unit without its gas goes through our own trial: a pull of 1.1 kN at one foot, up, down and 0.7 sideways, then hours on a shaker, then a pressure test. **Way back if the feet fail:** a strap over the lid down to both arms carries the pull; about 0.4 kg a unit, for which something else has to go out.

## 6. For CAD, the final list for draft 12

**From shell:** uprights, arms, struts, stubs, wall plates as in its page, **with the top bolt under the strut** (**now z 760**, done there; that page also wins on the posts' bolts, M8 across instead of from below, and on the foot's load, 1.4 kN down; the reader's own sum with 770: 0.84 kN on the road, 0.95 in the storm; the wall's foam has to be run again).

**Posts, proposed here for shell to accept:**

| Way | Load | Trays | |
| --- | --- | --- | --- |
| As on shell's page: post stands on the arm, one M8 | 42 to 47 Nm on a 2 mm wall, no way for it | | fails, two readers |
| Foot plate 40 x 40 x 5 under each post | the same moment over 40 mm: roughly 3 kN on bolts in a 2 mm wall, still to be summed | the plate passes no collar, so the tray goes on over the posts, 100 up, and every repair takes the boot off; foam cut out 46 x 46 at each post | works for the trays, second choice |
| **Post passes through both walls of arm or stub, 40 deep** | **a pair of 1.2 kN, 31 MPa at the holes' edges; 2.5 kN and 62 MPa with a post open.** Arm with both holes 96 MPa on the road with a wall bolt open, 79 in the storm; 111 in the storm with a post open, more than SAF-08 asks | posts come out upward through the collars, trays stay whole | **chosen here**, read by a second reader: yes |

A ring 25 across, 3 thick, welded on the post, rests on the arm; from below a bolt M8 with a washer of 30 goes into a plug in the post and holds it down. Welds on the arm keep 20 from the holes, because beside a weld it yields at 105 MPa. Weight about +0.15 against shell's posts (longer tube and rings 0.35, cross bolts and sleeves -0.2, ASSUMED).

**From here:**

1. Both trays by the table in section 1: set-back ends, tongues, slanted rim, open collars up to 317 and 982, sump, notch. In place of the notches in shell's list.
2. Boot 55 x 55 from z 885 to 325, sliding bare pipe to 298.
3. Cords by section 3, 5 thick, under the floor; tails; thermostat, cut-out, fuse, two eyes for each tray.
4. Wall pipe, lying dry trap, backwater valve, tee and the two holes: as in [meltwater.md](meltwater.md).
5. Foot joints by section 5, eight; rubber hats under them, 40 across, above z 317 and 982 and under the units at 340 and 1,005.
6. Refrigerant pipes by section 4: `ROUTES` in `sim/moisture/tray_fit.py` holds the points. Hole of the garden unit at z 2,070 instead of 2,100. Gutter over the rear door. A space for valves y 2,280 to 2,345, x 4,950 to 5,180, z 400 to 570 and 1,065 to 1,235. Coil of spare pipe over the upper unit.
7. Drip cap on the wall over the gap; wiring's box at the rear wall, clear of all this.
8. Tests: water runs from the notch first at 3% lean; nothing of trays and boot nearer than 5 to the uprights, a tool reaches every wall bolt; `meltwater_fit.py`'s expected contacts only.

**Tried** against 977 pieces of draft 11: hole in the cupboard's end board and tee on the sink's drain, both wanted; nothing else touches. Among the new parts: only parts that belong together; the wall bolts can be reached with the units off. Rooms unit: 495 high at most, a buying rule since revision 27.

## 7. Weight

| | kg |
| --- | --- |
| Two trays, 1.52 against 1.69 | -0.17 |
| Longer cord | +0.13 |
| Eight collars, hats, sump, aluminium tape | +0.27 |
| **Trays together** | **+0.25** |
| Booked in revision 27 for longer pipes and stronger posts, to come out | -0.5 |
| Longer posts of section 6 | +0.15 |
| **Against the shared numbers** | **-0.1** |

**The 10 kg for "mounts of the climate units, second mount and pipes"** (`sim/air-exchanger/air-parts.csv`, quiet-air.md): it is a sum of two old lines, 6 kg "mounts" in `sim/weight/savings.yaml` and "about 4 kg for a second mount and pipes" in climate-units.md. Neither was ever split by part. **Split by judgment (ASSUMED):**

| | kg | |
| --- | --- | --- |
| Four outdoor wall arms, as drawn in draft 11 | about 4.5 (shell's count) | **out: the uprights replace them** |
| Plates of the two indoor units, screws | about 2 | stay |
| Pipes, clips, small parts | about 3.5 | the pipes stand a second time in "refrigerant lines, condensate pump, 6 kg", which covers both filled sets, coil, clips and gutter with 4.4 |

**So 4.5 kg may come out against shell's 5.8. Up to 3.5 more are probably booked twice; they stay in until everything is drawn,** as the old lines were guesses. **Also out: the condensate pump** in the 6 kg line; all water now runs by its own fall.

## 8. For the others

- **Wiring:** 92 and 92 W instead of 84 and 102, sum 184. Constant power has no cold-start peak but for the tails. Cut-out 60 °C and fuse 80 °C at each tray. **The alarm board should also hear a tripped cut-out at once,** in summer too.
- **Shell:** **the posts in section 6 to accept or replace, before CAD draws them;** set-back ends replace the notches; foot joint above; coil and pipe clips on the wall.
- **Shared numbers:** SAF-22's note: 3 to 7 hours instead of 5 to 21; the weights in section 7.
- **Guides:** the house stands within 1° before anybody sleeps aboard, as they say already; both trays tried by hand each autumn.
- **Technician:** joint away from the door, coil, number of bends.
