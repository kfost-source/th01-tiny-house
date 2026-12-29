# What must be true before anyone sleeps in or tows this house

2026-12-25. **Today nobody may sleep in it and nobody may tow it.** The house exists only on paper, and of the 60 lines below **29 fail on paper, 25 are still to be shown and 6 hold in part.** None is proven.

**How to read it.** *Fails*: our own sums say it misses the limit. *Still to be shown*: no result, or parts still to be chosen or drawn. *Partly*: some of the limit holds on paper. Everything is still to be measured, so "holds" means "on paper" only. Owner is the kind of work that must close the line; all full limits are in the [safety rules](../../requirements/safety-and-legal.sdoc). The state comes from the rules' own notes, their newest text on branch `gate2/shorter-gooseneck`, and the [virtual tests](which-tests-can-run.md).

## Before anyone sleeps in it

**Even when every line is met:** nobody sleeps, naps included, while a battery is under the floor, until its gas path is proven (SAF-01), and **on battery nobody sleeps when the forecast low is under 10 °C (50 °F).** On shore power the lines are a forecast low of 0 °C (32 °F) with both climate units and +5 °C (41 °F) with the room's alone, with both battery halves at 90% at bedtime, the bed's door or curtain open, the bed fan and the mixing fans running and the thermometer at the bed; otherwise 10 °C. With only the garden's unit, or none, the line is 10 °C too. People are woken at 80% battery on shore power in frost, at 40% on battery, and when shore power is lost: they get up at once, dress, start the vehicle with its exhaust clear and leave. All provisional. Nobody sleeps above a forecast gust of 8 m/s (18 mph) on any ground, nor without all six straps tight, nor on ice, packed snow, slick mud, soaked or soft ground, nor without a working wind meter, and everybody leaves at a measured 12 m/s (27 mph), or when the bed or rooms reach 30 °C.

| What must be true | Rule | Today | Owner |
| --- | --- | --- | --- |
| **Fire and ways out** | | | |
| After the smoke alarm everybody has 3 minutes or more to get out | SAF-10 | **Fails:** 30 to 55 seconds are left by the first sum. By a newer one about 114 (36 to 199) for a fire in the bed with today's bedding, and about 36 for two people at the table in a kitchen fire. A coarse fire simulation of a slow bed fire leaves less, 58 with the bed door open and 48 to 52 with it shut at a bed window, 31 at the pillow when sitting up (`sim/fire-model/`); the shorter time counts until somebody has checked | Fire |
| Two ways out of the bed, also when the bed itself burns; steps hung, locked and tried at both doors | SAF-40 | **Fails** for a fire in the bed; no window chosen. The old steps are out of use, the outdoor units now stand in their way; new ones that turn over into the house are on paper (DEC-097). Wooden mock-up, load test, wet test and trials come next | Fire, layout |
| A wheel fire under the house wakes sleepers in time | SAF-49 | **Still to be shown:** sensors, siren and lit window still to be drawn; the garden window over the wheels may break first | Fire, controls |
| Both people are on the ground within 60 seconds | SYS-011 | **Fails:** 53 seconds with a window each, 71 with one jammed, 83 to 99 with a person who needs help; times guessed | Fire, layout |
| Every alarm sounds different, wakes people and says what to do | SAF-44 | **Still to be shown:** no list of sounds, no sounder chosen; the alarm that wakes people when the house gets cold is designed on paper only | Controls |
| Going back in after an alarm: who decides, with which meter | SAF-45 | **Still to be shown:** no meters or values chosen | Fire |
| Every protection can be tested, and is | SAF-41 | **Still to be shown:** half of them have no part chosen | Controls |
| **Battery and electricity** | | | |
| A burning battery pack stays in its box, its gas stays out of the house | SAF-01 | **Fails:** two finished batteries low in the floor are chosen (DEC-055), but no way out is shown when their gas pipe is blocked; and bare rails and axle hangers lead the heat past the fire floor, about 2 minutes as drawn instead of 30, less than three times the way out (SAF-10) | Battery, fire |
| The battery protects itself against frost, heat and overcharging | SAF-02 | **Fails** in the older drafts with one dead part; newer one on paper only | Electrical |
| No single fault gives anybody a shock, solar panels included | SAF-09 | **Fails** on published data: no fitting earth-fault device found | Electrical |
| Chemicals and fuel are kept away from the power bay | SAF-39 | **Fails** in the last merged plan: the acid machine is under the power bay. The newest plan parts them | Layout |
| **Air** | | | |
| Fresh air at the bed all night, also with one fan lost or a duct blocked | SAF-14 | **Fails:** snow or leaves on a shared air intake give more than 5,000 ppm after 4 to 6 hours. With free ducts it holds on paper. The exchanger's outlet stands 2.49 m from the fresh air intake, 3 asked | Climate |
| No burner in the house, no exhaust from an engine outside, no carbon monoxide at the pillow | SAF-23 | **Still to be shown:** the diesel heater is out of the design, but the control draft still runs the fans at full on carbon monoxide; sensors still to be chosen | Controls |
| A refrigerant leak stays too thin to burn | SAF-25 | **Fails:** 375% of the burnable limit on average at the face of a person under the rooms' unit, 391 on the garden tank's lid, 141 in the middle at the drinking pump, 25 allowed. The units now dry the house too, so their fans run far more often; a leak then reaches 58% in the stream. Trays with fans are designed, 41% in the middle while they run with an even share, up to 118 if one fan gets the whole leak; gas test still to come | Climate |
| No fuel aboard, and none near a way out | SAF-42 | **Still to be shown:** tank, cans and filler are out of the design; the drawings and lists still have them | Layout |
| Sewage and its gas stay out of the rooms | SAF-46 | **Still to be shown:** stop at 90% and rinse container still to be drawn | Plumbing |
| No mold, no spores from the mushrooms | SAF-20 | **Still to be shown** | Climate, garden |
| **Heat, cold and storm** | | | |
| The house stays below deadly heat when the cooling stops | SAF-21 | **Fails:** 41 to 49 °C; people must leave | Climate |
| Heat and unfrozen water for 24 hours with the power lost at -37 °C | SAF-22 | **Fails:** no heat is left when the battery or its inverters fail. Draining takes 8 minutes for drinking water, 38 for all water; 10 allowed | Climate, plumbing |
| Any one failure leaves light, air, alarms and water | SYS-006 | **Fails:** 85 of 160 single failures still hurt or stop something; 24 of them can stop the heat | Electrical, controls |
| Everything important also works by hand, without the server | SYS-007 | **Fails:** missing are a switch for the water heater and others | Controls |
| Straps on every night, and they hold the storm; each anchor pull-tested | SAF-17 | **Fails:** three straps a side hold by a careful sum up to a gust of 15 m/s (34 mph), when people must already be gone (still to be reviewed). So no sleeping above a forecast of 8 m/s. The 45 m/s storm is still to be shown, weak ground is too weak. Today's frame has anchor places for two of six; ten fail to fit | Shell |
| A car or a shelter within reach, and reserve water | SAF-43 | **Still to be shown:** the arriving page asks for it now; nobody has tried it in the cold | Owner's guides |
| Snow, hail and a person on the roof | SAF-29 | **Fails** beside the skylight by sag; hail still to be studied | Shell |
| Stands on legs that hold twice their load, always stays upright | SAF-16 | **Fails:** front legs 1.5 to 1.7 times on uneven ground; rear jacks need about 28 kN, the rule asks only 20. It stays upright | Trailer |
| Stays in place on a slope | SAF-27 | **Fails** on wet grass and ice; holds on a road while the wheels keep their weight | Trailer |
| **Water and body** | | | |
| No tap can scald | SAF-18 | **Partly:** newest design holds with any one part dead, on paper, reviewed once | Plumbing |
| No Legionella in the hot water | SAF-12 | **Fails:** drinking water gets too warm in a hot summer. The newest design flushes by itself, but keeps pipes at 43 to 45 °C; a specialist must judge that | Plumbing |
| Drinking water stays clean | SAF-11 | **Partly:** drawn right, still to be tried | Plumbing |
| Caught water is kept from being drunk by mistake | SAF-13 | **Still to be shown** | Plumbing |
| The water heater is safe from bursting and burning dry | SAF-34 | **Still to be shown:** on paper an empty heater is covered with any one guard dead, a half-full one is still to be shown; too much pressure if the vessel loses its charge or its air warms to 35 °C; last valve still to be chosen | Plumbing |
| Water from a cracked tank stays out of the rooms and away from the battery | SAF-35 | **Still to be shown:** on paper the new tray holds the water; where its drain comes out is still to be drawn | Plumbing |
| Leaks are shut off within a minute | SYS-009 | **Fails** for a hidden leak while a tap runs, and at the tank | Plumbing, controls |
| Shower with reused water stays locked off until germ tests pass | SAF-33 | **Still to be shown:** no lock drawn | Plumbing |
| Used water goes where the law allows | LEG-04 | **Partly:** met on paper | Plumbing |
| No falls from the raised bed or its stairs | SAF-36 | **Fails:** steps 20 mm too short | Layout |
| The ultraviolet lamp goes dark when its cover opens | SAF-24 | **Still to be shown:** no switch drawn | Plumbing |
| No acid aboard until the lock, tray and eye rinse are tried | SAF-15 | **Still to be shown:** no daily limit in the machine | Garden |
| Sprouts and other food are clean | SAF-19 | **Still to be shown:** no hygiene plan accepted | Garden |
| Nobody works on the roof without a railed platform | SAF-26 | **Still to be shown:** no platform planned | Owner's guides |
| Nobody outside can switch anything in the house | SAF-47 | **Partly:** holds in simulation with the proposed gateway | Network |

**Papers and people first:** the maker's battery fire report; a fire model of the bed; signed reviews for fire, electrical, gas, water and structure; then the [real tests](physical-tests.md) PT-06, PT-16, PT-47, PT-53, PT-59 and PT-60, then PT-17 to PT-22, PT-25, PT-26, PT-28 to PT-30, PT-38, PT-39, PT-50, PT-51, PT-64, PT-67, PT-70 and PT-73 on the finished house, before frost PT-65 and PT-66, before a night on battery PT-69, the burn tests PT-40 and PT-45, and last PT-27, the first nights with a watcher outside. Nobody has been contacted.

## Before anyone tows it

**Always:** nobody rides in the house, and nobody tows it faster than 55 mph (88 km/h).

| What must be true | Rule | Today | Owner |
| --- | --- | --- | --- |
| Loaded house weighs 12,500 lb (5,670 kg) or less, on a scale | SYS-001 | **Fails** the 10% margin asked on paper: 5,669 kg in the middle of the estimates, 1 under the limit, 0.0%. About half of the estimates are under the limit, 25% pass the check before a drive. The scale decides, and things come out until it passes | Weight |
| Frame, neck joint, axles, coupler and tyres carry the load | SAF-06 | **Fails:** the neck joint is too weak and is being redesigned; the axle hangers hold three road lives on paper since they have knees, 0.92 of the limit, but miss the code's extra factor at the rear, 1.30 (DEC-074); shaker test to come | Trailer |
| The hitch carries its right share, measured before each trip | SAF-38 | **Still to be shown:** about 1,185 kg planned at 5,670, 40 under the most a scale may show; no scale chosen | Sway, weight |
| A stone, a kerb or a misplaced jack does not reach the battery under the floor | SAF-51 | **Still to be shown:** the guard's 3 mm sheet holds in simulation, at a slot's edge just at the edge of the mesh rule; the press test PT-54 comes before it is built, and nothing tells the driver of a blow | Structures, fire |
| The READY lamp stays dark in strong wind, with straps or steps on, with a dead fire board, a warm battery cell or any alarm | SAF-50 | **Fails:** the control program checks none of these but by asking a person | Controls |
| Dirty tanks are proven empty, every part of them | SAF-48 | **Still to be shown:** no strips drawn, and the controls know one level for each tank | Plumbing, controls |
| No swing at 55 mph (88 km/h) | SAF-03 | **Partly:** holds in the model with the right hitch load | Sway |
| Stops in time and stays in its lane, also on a wet road | SAF-04 | **Fails** on a wet road at 55 mph, and on a dry one with one inner wheel's brake dead. For now 35 mph on wet roads, 30 in wet bends, which only the driver can keep | Sway, trailer |
| Stays upright in a swerve or a side gust | SAF-30 | **Fails:** the rule's gust of 20 m/s (45 mph) at full speed can lift a wheel. For now slower from a forecast gust of 8 m/s (18 mph), no setting off above 10 m/s (22 mph), no towing above 12 m/s (27 mph); 5 mph in every bend above 10 m/s; provisional | Sway |
| It stays in its lane when a tyre bursts | SAF-31 | **Fails** in a curve or strong side wind; no tyre alarm chosen | Sway |
| If the coupler opens, the chains hold | SAF-32 | **Fails** unless the chains are short or soft; none chosen | Trailer |
| The raised part always stays clear of the truck | SAF-28 | **Fails** at 6 degrees of tilt | Trailer, layout |
| The house stays on its frame without the glue | SAF-37 | **Fails** in the last merged frame; newer frame holds 0.5 g, in review | Shell, trailer |
| Nothing over 2 kg comes loose, inside or outside | SAF-08 | **Still to be shown:** no fixing drawn; heavy furniture needs frame bolts. The outdoor units' mount holds by calculation, its welds' long life is open: the house travels with the units on it only after the shaker test PT-55 | Layout, shell |
| Rear bar, lamps and reflecting tape | SAF-07 | **Still to be shown:** still to be drawn | Trailer |
| The departure check finds every forgotten thing | SAF-05 | **Still to be shown:** no latch or load sensors chosen | Controls |
| The truck and the licence fit | LEG-01 | **Still to be shown:** truck still to be chosen | Legal |
| Size within the law | LEG-02 | **Partly:** met on paper | Layout |
| Label and lights as the law asks | LEG-03 | **Still to be shown:** waits for the frame | Trailer |

**Papers and people first:** the trailer engineer's signed review, a legal plate, then the real tests PT-54, PT-57, PT-58 and PT-71 on battery guard, crush tube and axle hanger, PT-11 to PT-13 on the bare trailer and PT-23, PT-24, PT-33, PT-35 or a certificate, PT-36 and PT-63 with the house, and PT-55 when the outdoor units ride along. Before that it travels only on a carrier.

## What stands in the way first

**For sleeping,** by how many people it can kill:

1. **Battery place** (battery, fire). It also decides water, weight and layout.
2. **The bed: ways out and fresh air** (fire, layout, climate).
3. **Refrigerant leak, and heat with the cooling lost** (climate). For the heat the answer may stay "leave in time".

**Two open points that no design work closes:** a fire test of a whole battery is in no budget (25,000 to 60,000 dollars by one seller's page, more with house and duct, [PT-45](physical-tests.md)); and nobody is assigned to sign the fresh air at the bed since the diesel heater went out of the plan ([reviews](../../safety/reviews/README.md)).

**For towing:**

1. **Neck joint and frame** (trailer). Worked on first of all, because chains, legs, hitch load, room to turn and weight wait for it.
2. **Braking on wet roads** (sway, trailer).
3. **Rolling over and a burst tyre** (sway).

**Checked** by a separate reviewer: 14 findings, acted on; four states became worse, none better. The corrected page still needs a second review.
