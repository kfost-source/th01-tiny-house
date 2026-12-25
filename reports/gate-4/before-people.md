# What must be true before anyone sleeps in or tows this house

2026-12-25. **Today nobody may sleep in it and nobody may tow it.** The house exists only on paper, and of the 56 lines below **26 fail on paper, 22 are not shown and 8 hold in part.** None is proven.

**How to read it.** *Fails*: our own sums say it misses the limit. *Not shown*: no result, or parts not chosen or drawn. *Partly*: some of the limit holds on paper. Nothing was measured, so "holds" never means more than "on paper". Owner is the kind of work that must close the line; all full limits are in the [safety rules](../../requirements/safety-and-legal.sdoc). The state comes from the rules' own notes, their newest text on branch `gate2/shorter-gooseneck`, and the [virtual tests](which-tests-can-run.md).

## Before anyone sleeps in it

| What must be true | Rule | Today | Owner |
| --- | --- | --- | --- |
| **Fire and ways out** | | | |
| After the smoke alarm everybody has 3 minutes or more to get out | SAF-10 | **Fails:** 30 to 55 seconds are left, 45 to 65 needed | Fire |
| Two ways out of the bed, also when the bed itself burns | SAF-40 | **Fails** for a fire in the bed; no window chosen | Fire, layout |
| Both people are on the ground within 60 seconds | SYS-011 | **Fails:** about 70 seconds, times guessed | Fire, layout |
| Every alarm sounds different, wakes people and says what to do | SAF-44 | **Not shown:** no list of sounds, no sounder chosen | Controls |
| Going back in after an alarm: who decides, with which meter | SAF-45 | **Not shown:** no meters or values chosen | Fire |
| Every protection can be tested, and is | SAF-41 | **Not shown:** half of them have no part chosen | Controls |
| **Battery and electricity** | | | |
| A burning battery pack stays in its box, its gas stays out of the house | SAF-01 | **Fails** beside a way out or behind a skirt; its place is open, the maker's fire test is unread | Battery, fire |
| The battery protects itself against frost, heat and overcharging | SAF-02 | **Fails** in the older drafts with one dead part; newer one on paper only | Electrical |
| No single fault gives anybody a shock, solar panels included | SAF-09 | **Fails** on published data: no fitting earth-fault device found | Electrical |
| Chemicals and fuel are kept away from the power bay | SAF-39 | **Fails** in the last merged plan | Layout |
| **Air** | | | |
| Fresh air at the bed all night, also with one fan or duct lost | SAF-14 | **Fails** if the bed duct is blocked and the other fan stays low; holds with both ducts free | Climate |
| Diesel heater: no carbon monoxide at the pillow, also in wind and snow | SAF-23 | **Not shown:** lock and sensor not drawn | Climate |
| A refrigerant leak cannot burn | SAF-25 | **Fails:** up to 60% of the burnable limit on the floor, 25 allowed | Climate |
| Diesel cans 3 m or more from every way out, over a tray | SAF-42 | **Not shown:** no place drawn | Layout |
| Sewage and its gas stay out of the rooms | SAF-46 | **Not shown:** stop at 90% and rinse container not drawn | Plumbing |
| No mold, no spores from the mushrooms | SAF-20 | **Not shown** | Climate, garden |
| **Heat, cold and storm** | | | |
| The house does not get deadly hot when the cooling stops | SAF-21 | **Fails:** 41 to 49 °C; people must leave | Climate |
| Heat and unfrozen water for 24 hours with the power lost at -37 °C | SAF-22 | **Fails:** fuel for about 15 hours; draining takes 19 minutes, 10 allowed | Climate, plumbing |
| Any one failure leaves light, air, alarms and water | SYS-006 | **Fails:** 72 of 116 single failures still hurt or stop something | Electrical, controls |
| Everything important also works by hand, without the server | SYS-007 | **Not shown:** some hand controls missing | Controls |
| Straps and anchors hold a storm, each anchor pull-tested | SAF-17 | **Partly:** holds with three straps a side on normal ground | Shell |
| A car or a shelter within reach, and reserve water | SAF-43 | **Not shown:** no checklist asks for it | Owner's guides |
| Snow, hail and a person on the roof | SAF-29 | **Fails** beside the skylight by sag; hail not studied | Shell |
| Stands on legs that hold twice their load, never tips | SAF-16 | **Fails:** front legs 1.7 times on uneven ground, rear 1.4; it never tips | Trailer |
| Does not roll away on a slope | SAF-27 | **Fails** on wet grass and ice; holds on a road while the wheels keep their weight | Trailer |
| **Water and body** | | | |
| No tap can scald | SAF-18 | **Partly:** newest design holds with any one part dead, on paper, reviewed once | Plumbing |
| No Legionella in the hot water | SAF-12 | **Fails:** nothing flushes by itself; drinking water too warm in a hot summer | Plumbing |
| Drinking water cannot be polluted | SAF-11 | **Partly:** drawn right, not tried | Plumbing |
| Caught water is never drunk by mistake | SAF-13 | **Not shown** | Plumbing |
| The water heater cannot burst or burn dry | SAF-34 | **Fails:** one dead sensor can leave an empty heater on | Plumbing |
| A cracked tank does not flood the house or reach the battery | SAF-35 | **Fails:** no pan drawn, water sprays past any that fits | Plumbing |
| Leaks are shut off within a minute | SYS-009 | **Fails** for a hidden leak while a tap runs, and at the tank | Plumbing, controls |
| Shower with reused water stays locked off until germ tests pass | SAF-33 | **Not shown:** no lock drawn | Plumbing |
| Used water goes where the law allows | LEG-04 | **Partly:** met on paper | Plumbing |
| No falls from the raised bed or its stairs | SAF-36 | **Fails:** steps 20 mm too short | Layout |
| The ultraviolet lamp goes dark when its cover opens | SAF-24 | **Not shown:** no switch drawn | Plumbing |
| No acid aboard until the lock, tray and eye rinse are tried | SAF-15 | **Not shown:** no daily limit in the machine | Garden |
| Sprouts and other food are clean | SAF-19 | **Not shown:** no hygiene plan accepted | Garden |
| Nobody works on the roof without a railed platform | SAF-26 | **Not shown:** no platform planned | Owner's guides |
| Nobody outside can switch anything in the house | new | **Partly:** holds in simulation with the proposed gateway | Network |

**Papers and people first:** the maker's battery fire report; a fire model of the bed; signed reviews for fire, electrical, gas, water and structure; then the [real tests](physical-tests.md) PT-17 to PT-22, PT-25, PT-26, PT-28 to PT-30 and PT-37 to PT-39 on the finished house. Nobody has been contacted.

## Before anyone tows it

| What must be true | Rule | Today | Owner |
| --- | --- | --- | --- |
| Loaded house weighs 12,500 lb (5,670 kg) or less, on a scale | SYS-001 | **Partly:** about 5,460 kg planned; 85 to 89% sure, with the neck joint still open | Weight |
| Frame, neck joint, axles, coupler and tyres carry the load | SAF-06 | **Fails:** the neck joint is too weak and is being redesigned | Trailer |
| The hitch carries its right share, measured before each trip | SAF-38 | **Not shown:** figures in revision, no scale chosen | Sway, weight |
| No swing at 55 mph (88 km/h) | SAF-03 | **Partly:** holds in the model with the right hitch load | Sway |
| Stops in time and stays in its lane, also on a wet road | SAF-04 | **Fails** on a wet road; anti-lock brakes not designed in | Sway, trailer |
| Does not roll over in a swerve or a side gust | SAF-30 | **Not shown:** at the limit; towing only below 12 m/s of wind for now | Sway |
| A burst tyre does not throw it out of its lane | SAF-31 | **Fails** in a curve or strong side wind; no tyre alarm chosen | Sway |
| If the coupler opens, the chains hold | SAF-32 | **Fails** unless the chains are short or soft; none chosen | Trailer |
| The raised part never meets the truck | SAF-28 | **Fails** at 6 degrees of tilt | Trailer, layout |
| The house stays on its frame without the glue | SAF-37 | **Fails** in the last merged frame; newer frame holds 0.5 g, in review | Shell, trailer |
| Nothing over 2 kg comes loose, inside or outside | SAF-08 | **Not shown:** no fixing drawn; heavy furniture needs frame bolts | Layout, shell |
| Rear bar, lamps and reflecting tape | SAF-07 | **Not shown:** not drawn | Trailer |
| The departure check finds every forgotten thing | SAF-05 | **Not shown:** no latch or load sensors chosen | Controls |
| The truck and the licence fit | LEG-01 | **Not shown:** truck not chosen | Legal |
| Size within the law | LEG-02 | **Partly:** met on paper | Layout |
| Label and lights as the law asks | LEG-03 | **Not shown:** waits for the frame | Trailer |

**Papers and people first:** the trailer engineer's signed review, a legal plate, then the real tests PT-11 to PT-13 on the bare trailer and PT-23, PT-24, PT-33, PT-35 or a certificate, and PT-36 with the house. Before that it travels only on a carrier.

## What stands in the way first

My order, by how many people it can kill and how much other work waits for it:

1. **Neck joint and frame** (trailer). Chains, legs, hitch load, room to turn and the weight all wait for it.
2. **Place of the battery** (battery, fire). It decides fire, gas, water and layout.
3. **Bed: ways out and fresh air** (fire, layout, climate). No bed is slept in before both are solved.
4. **Wet-road braking** (sway, trailer).
5. **Refrigerant leak and heat with the cooling lost** (climate). For the heat the answer may stay "leave in time".
