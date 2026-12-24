# Hazard list

Reviewed at the end of Gate 1, 2026-12-24. **All 47 are open.** None may be closed without evidence and, where marked, a licensed or certified person. Harm runs from 1 to 5 and is ASSUMED: 5 can kill several people, 4 can kill or maim one, 3 needs a doctor. Every hazard has at least one requirement with a pass limit in `requirements/safety-and-legal.sdoc`; `tests/test_requirements.py` checks that. No hazard with harm 4 or 5 may be open when preliminary design closes (Gate 3).

| ID | Hazard | Who is hurt | First control | Needs a professional |
| --- | --- | --- | --- | --- |
| HZ-01 | Lithium battery fire or gas | Occupants | Listed cells, sealed bay vented outside, fire barrier, automatic disconnect | Yes, electrical and fire |
| HZ-02 | Trailer sway, brake or hitch failure | Road users | Sway model, brakes on every wheel, breakaway system | Yes, trailer engineer |
| HZ-03 | Panel, glass or cargo comes loose on the road | Road users | Two independent latches, position sensors | Yes, structural |
| HZ-04 | Electric shock from battery, solar or shore power | Occupants, builders | Protection devices, bonding, rapid shutdown | Yes, electrician |
| HZ-05 | Smoke or fire with one blocked exit | Occupants | Two exits that open without power | Yes, fire |
| HZ-06 | Drinking water contaminated by nutrients, greywater or sewage | Occupants | Air gaps, separate pipes | Yes, plumber |
| HZ-07 | *Legionella* in warm water or the shower loop | Occupants | Temperature control, no dead legs, flushing | Yes, water specialist |
| HZ-08 | Stale air or carbon dioxide while asleep | Occupants | Two fans on separate supplies, opening vent | No |
| HZ-09 | Acid contact, or acid meeting a chlorine product | Occupants | Locked bay, stores kept apart, never bleach | Yes, chemical safety |
| HZ-10 | House falls off its jacks, or parked water overloads the frame | Occupants | Jack rating, level sensors | Yes, structural |
| HZ-11 | Scalding | Occupants | Mixing valve that limits temperature | Yes, plumber |
| HZ-12 | Food poisoning from sprouts, or eating potato and tomato leaves | Occupants | Hygiene plan, plant labels | No |
| HZ-13 | Mold and mushroom spores | Occupants | Humidity control, sealed chamber under suction | No |
| HZ-14 | Overheating with nobody able to act. With cooling lost in July, rooms peak at about 41 to 49 °C by model | Occupants, pets | Alarm, windows and vents that open by themselves, shades that fail safe | No |
| HZ-15 | Towing away while water tanks are full | Road users | Departure check with axle scales | Yes, trailer engineer |
| HZ-16 | Fold-out panels (16 to 19 m²) fail in wind while parked | Occupants, bystanders | Wind limit, automatic stow, two fixings each | Yes, structural |
| HZ-17 | Ultraviolet lamp exposure | Occupants, technicians | Lamp off when any cover opens | No |
| HZ-18 | Refrigerant leak, worst in the small closed garden box | Occupants | Low-hazard refrigerant, detector, ventilation | Yes, refrigeration |
| HZ-19 | Falling from the roof | Technicians, builders | Work from the ground where possible, anchor point | No |
| HZ-20 | Lightning and power surges | Occupants | Bonding, surge protection | Yes, electrician |
| HZ-21 | Microbes or metals in water caught by the drying coils | Occupants | Coated coils, filter, ultraviolet light, never left standing, lab tests, never to a drinking tap | Yes, water specialist |
| HZ-23 | Battery under the floor beside and partly under the way from bed to door, power bay in the middle of the house, one way out of the bathroom (DEC-014) | Occupants | Fire barrier, vents away from both exits, heating, drip barrier, cooktop at the far end of the kitchen, window ladder for the 1.84 m drop | Yes, fire and electrical |
| HZ-24 | Stack of ground panels blocks the aisle, or shifts on the road | Occupants, road users | Straps with two fixings, outside storage when parked | Yes, structural |
| HZ-25 | Hitch overloaded by water or cargo at the front | Road users | Departure check blocks above 1,100 lb as well as below 10% | Yes, trailer engineer |
| HZ-22 | Garden damper stuck open in frost, freezing pipes and plants | Occupants | Outdoor temperature lock, freeze alarm | No |
| HZ-26 | Heating lost in deep cold: with the mini-split down in a Minneapolis January, rooms average about 9 °C and fall to about -5 °C by model; with all power lost -2 and -18 °C | Occupants, water system, plants | Diesel backup heater with its own battery (DEC-017), freeze alarm, drain-down plan for tanks and pipes | Yes, heating |
| HZ-27 | Backup heater under the bed end: exhaust fumes indoors, fire from hot exhaust or diesel, supply air near 100 °C close to bedding (DEC-017) | Occupants | Burner outside the living space, exhaust past any skirt, carbon monoxide alarm at the bed that stops the heater, contacts on the lounge and rear windows, guarded outlet with heat cut-out, separate fuel tank, heat shields | Yes, heating and fire |
| HZ-28 | Stove hood pulls exhaust, sewer or soil air into the tight house | Occupants | Hood runs only with the desk window open and never with the backup heater, water traps, pressure test | Yes, ventilation |
| HZ-59 | Parked house tips or slides in a storm: by hand sum it can start in gusts of 22 to 36 m/s (DEC-031) | Occupants, bystanders | Ground anchors and straps on both sides, no use in high wind until they are designed, leave the house on a storm warning | Yes, structural and soil |
| HZ-60 | House comes loose from its frame when the glue fails with age, damp or a bad bond (DEC-031) | Road users, occupants | Second set of bolts in lengthwise slots, bar up the rear wall, pull tests, regular check of the glue lines | Yes, structural |
| ID | Hazard | Who is hurt | Harm | First control | Requirement | Needs a professional |
| --- | --- | --- | --- | --- | --- | --- |
| HZ-01 | Lithium battery fire or gas | Occupants | 5 | Listed cells, sealed bay vented outside, fire barrier, automatic disconnect | SAF-01, SAF-02 | Yes, electrical and fire |
| HZ-02 | Trailer sway, brake or hitch failure. House wheels that lock in a gentle turn swing it out by 17 degrees on a dry road and 30 to 37 on a wet one (simulated) | Road users | 5 | Sway model, brakes on every wheel that cannot lock, breakaway system, 88 km/h limit on a placard and in the cab | SAF-03, SAF-04, SAF-06 | Yes, trailer engineer |
| HZ-03 | Panel, glass or cargo comes loose on the road | Road users | 5 | Two independent latches, position sensors | SAF-08 | Yes, structural |
| HZ-04 | Electric shock from battery, solar or shore power | Occupants, builders | 4 | Protection devices, bonding, rapid shutdown | SAF-09 | Yes, electrician |
| HZ-05 | Smoke or fire with one blocked exit | Occupants | 5 | Two exits that open without power | SAF-10 | Yes, fire |
| HZ-06 | Drinking water contaminated by nutrients, greywater or sewage | Occupants | 4 | Air gaps, separate pipes | SAF-11 | Yes, plumber |
| HZ-07 | *Legionella* in warm water or the shower loop | Occupants | 4 | Temperature control, no dead legs, flushing | SAF-12 | Yes, water specialist |
| HZ-08 | Stale air or carbon dioxide while asleep | Occupants | 4 | Two fans on separate supplies that no power mode switches off, alarm when one stops, opening vent. With no fan two people head for about 6,900 ppm | SAF-14 | No |
| HZ-09 | Acid contact, or acid meeting a chlorine product | Occupants | 4 | Locked bay, stores kept apart, never bleach | SAF-15 | Yes, chemical safety |
| HZ-10 | House falls off its jacks or legs, tips forward with people in the raised part, or parked water overloads the frame | Occupants | 4 | Jack rating, level sensors | SAF-16 | Yes, structural |
| HZ-11 | Scalding | Occupants | 3 | Mixing valve that limits temperature | SAF-18 | Yes, plumber |
| HZ-12 | Food poisoning from sprouts, or eating potato and tomato leaves | Occupants | 3 | Hygiene plan, plant labels | SAF-19 | No |
| HZ-13 | Mold and mushroom spores | Occupants | 3 | Humidity control, sealed chamber under suction | SAF-20 | No |
| HZ-14 | Overheating with nobody able to act. With cooling lost in July, rooms peak at about 41 to 49 °C by model. Saving power for three days without sun in a Phoenix July does the same, 44 to 48 °C | Occupants, pets | 5 | Second way to keep one place at 35 °C or less, still to be found; alarm, windows and vents that open by themselves, shades that fail safe. Until then: nobody who cannot leave alone, pets included, stays behind when the forecast is above 30 °C, the alarm sounds at once when cooling is lost, and everyone leaves before the rooms reach 30 °C, which can take only 2 to 3 hours | SAF-21 | No |
| HZ-15 | Towing away while water tanks are full | Road users | 5 | Departure check with axle scales | SAF-05 | Yes, trailer engineer |
| HZ-16 | Fold-out panels (16 to 19 m²) fail in wind while parked | Occupants, bystanders | 4 | Fixings that hold a storm with nobody home, two each | SAF-17 | Yes, structural |
| HZ-17 | Ultraviolet lamp exposure | Occupants, technicians | 3 | Lamp off when any cover opens | SAF-24 | No |
| HZ-18 | Refrigerant leak, worst in the small closed garden box | Occupants | 4 | Low-hazard refrigerant, detector, ventilation | SAF-25 | Yes, refrigeration |
| HZ-19 | Falling from the roof | Technicians, builders | 4 | Work from the ground where possible, anchor point | SAF-26 | No |
| HZ-20 | Lightning and power surges | Occupants | 4 | Bonding, surge protection | SAF-09 | Yes, electrician |
| HZ-21 | Microbes or metals in water caught by the drying coils | Occupants | 3 | Coated coils, filter, ultraviolet light, never left standing, lab tests, never to a drinking tap | SAF-13 | Yes, water specialist |
| HZ-22 | Garden damper stuck open in frost, freezing pipes and plants | Occupants | 2 | Outdoor temperature lock, freeze alarm | SAF-22 | No |
| HZ-23 | Battery under the floor beside and partly under the way from bed to door, power bay in the middle of the house, one way out of the bathroom (DEC-014) | Occupants | 5 | Fire barrier, vents away from both exits, heating, drip barrier, cooktop at the far end of the kitchen, window ladder for the 1.84 m drop | SAF-01, SAF-10, SAF-35 | Yes, fire and electrical |
| HZ-24 | Stack of ground panels blocks the aisle, or shifts on the road | Occupants, road users | 4 | Straps with two fixings, outside storage when parked | SAF-08 | Yes, structural |
| HZ-25 | Hitch overloaded by water or cargo at the front, or too light to tow steadily | Road users | 5 | Departure check blocks above the hitch rating as well as below the lowest stable share | SAF-05 | Yes, trailer engineer |
| HZ-26 | Heating lost in deep cold: with the mini-split down in a Minneapolis January, rooms average about 9 °C and fall to about -5 °C by model; with all power lost -2 and -18 °C | Occupants, water system, plants | 4 | Diesel backup heater with its own battery (DEC-017), at least 10 L of diesel in winter, freeze alarm, drain-down plan for tanks and pipes | SAF-22 | Yes, heating |
| HZ-27 | Backup heater under the bed end: exhaust fumes indoors, fire from hot exhaust or diesel, supply air near 100 °C close to bedding (DEC-017) | Occupants | 5 | Burner outside the living space, exhaust past any skirt, carbon monoxide alarm at the bed that stops the heater, contacts on the lounge and rear windows, guarded outlet with heat cut-out, separate fuel tank, heat shields | SAF-23 | Yes, heating and fire |
| HZ-28 | Stove hood pulls exhaust, sewer or soil air into the tight house | Occupants | 5 | Hood runs only with the desk window open, no exhaust fan with the backup heater, 5 Pa limit, water traps | SAF-23 | Yes, ventilation |
| HZ-29 | House loaded to the new 12,500 lb limit on a frame, axles, tyres, hitch or truck good for less. The gooseneck's frame is only sized at concept level (DEC-020). Its open hitch beam failed in twist when the truck brakes; a closed box replaces it, and twist at the axle hangers is open | Road users | 5 | The rated weight on the label never passes the weakest part; departure check; no use of the extra weight before a new frame is checked | SAF-05, SAF-06 | Yes, trailer engineer |
| HZ-30 | Car runs into or under the high rear end, or does not see the parked or slow house at night | Road users | 5 | Low cross-bar at the rear, reflective tape, full lighting | SAF-07 | Yes, trailer engineer |
| HZ-31 | Parked house tips or slides in a storm. When empty it could tip from about 29 m/s by hand sum, sooner with lift on the roof | Occupants, bystanders | 5 | Ground anchors, fitted before a gust of 20 m/s or more and whenever the house is slept in or left alone | SAF-17 | Yes, structural |
| HZ-32 | House rolls away when unhitched, or drops off the hitch because the coupler was not locked | Bystanders, road users | 5 | Wheel chocks, locked coupler, pull test before every trip | SAF-27 | Yes, trailer engineer |
| HZ-33 | Raised deck hits the truck in a tight turn or when the two tilt about 6 to 7 degrees toward each other, and people asleep in the raised part have one way out more than 1.9 m above the road | Occupants, road users | 5 | Clearance check, second way out from the raised part, nobody rides in the house | SAF-28 | Yes, trailer engineer and fire |
| HZ-34 | Roof breaks under snow, hail or a person | Occupants, technicians | 4 | Roof sized for 1.9 kPa of snow (DEC-005) | SAF-29 | Yes, structural |
| HZ-35 | House rolls over in a hard turn, a swerve or a side wind. The gooseneck tips at about 0.62 g in a rigid sum, less on real springs | Road users | 5 | Low balance point, wind and speed limit for towing, tipping sum for every frame | SAF-30 | Yes, trailer engineer |
| HZ-36 | Tyre bursts, bearing seizes or a wheel comes off on the road | Road users | 5 | Pressure and hub temperature sensors, stability control, torque check | SAF-31 | Yes, trailer engineer |
| HZ-37 | Coupler opens or breaks and the house comes loose | Road users | 5 | Two rated chains, breakaway brakes, locked coupler | SAF-32, SAF-04 | Yes, trailer engineer |
| HZ-38 | Mains-voltage heater in the shower loop beside a wet person | Occupants | 5 | Heater outside the wet area, earthed, own ground-fault breaker | SAF-09 | Yes, electrician |
| HZ-39 | Germs in shower water that is used again | Occupants | 4 | Loop locked off until tests pass, full drain after each person | SAF-33 | Yes, water specialist |
| HZ-40 | Scalding from the shower loop when little water flows past its heater | Occupants | 3 | Flow switch and a 45 °C cut-out, both without software | SAF-18 | Yes, plumber |
| HZ-41 | Water heater switched on empty after a frost drain: burnt element, fire | Occupants | 4 | Heater blocked until full | SAF-34 | Yes, plumber |
| HZ-42 | Heated water with no room to expand: burst pipe or heater | Occupants | 4 | Pressure tank, relief valve at 4 bar | SAF-34 | Yes, plumber |
| HZ-43 | 200 L from a cracked tank reaches floor, battery or power bay | Occupants | 4 | Pan with a drain that keeps up, sensor | SAF-35 | Yes, plumber and electrical |
| HZ-44 | Ice from drained water near the steps or a way out | Occupants, bystanders | 3 | Drain outlet away from steps and exits | SAF-22 | No |
| HZ-45 | Fall from the raised bed, 1.06 m, or down its stairs at night | Occupants | 4 | Guard, handrail, light that needs no server | SAF-36 | No |
| HZ-46 | Glue between floor and frame fails and the body slides off the frame on the road | Road users | 5 | Frame that holds the body without the glue, bolts as a back-up, yearly check | SAF-37 | Yes, structural and trailer |
| HZ-47 | Arc or earth fault in the solar wiring starts a fire. No listed detector has been found for this design | Occupants | 5 | Nothing is built until a listing to UL 1699B is shown or a licensed electrician accepts the design | SAF-09 | Yes, electrician |

HZ-29 to HZ-47 are new. HZ-46 and HZ-47, and the newest figures in HZ-08, HZ-14, HZ-26, HZ-29 and HZ-31, are provisional until the shell, electrical, climate and trailer reviews close. HZ-23 and HZ-27 still describe floor plan B of the old trailer and must be rewritten with the gooseneck's layout (DEC-022). HZ-38 to HZ-44 come from the water study (DEC-023). HZ-31, HZ-34 and HZ-35 were known from earlier studies but were missing from this list. The independent review found HZ-35 to HZ-37 missing.
