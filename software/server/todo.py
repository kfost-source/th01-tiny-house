# SPDX-License-Identifier: GPL-3.0-or-later
"""What to do now: turns the alarms of the controllers, and a few readings, into a short list for the screens. It only advises. The panel by the door says the
alarms without it, danger sounds without it, and the emergency cards hang on the wall. Words follow handbook/cards; card names are files there."""
import re
import limits
DANGER, SOON, HINT = 3, 2, 1; LIMITS = limits.load()
FIRE, CO, HOT, COLD, DARK, GAS, WATER, STORM, AIR = "1-smoke-or-fire", "2-carbon-monoxide", "3-cooling-lost", "4-heating-lost", "5-no-power-at-night", "6-refrigerant-leak", "7-unsafe-water", "8-storm-warning", "9-stale-air-alarm"
EMERGENCY = {"smoke": ("SMOKE. Everyone out now", FIRE), "fire_out": ("FIRE UNDER OR BESIDE THE HOUSE. Everyone out now", FIRE), "co": ("CARBON MONOXIDE. Everyone out now", CO), "batt_gas": ("GAS AT THE BATTERY. Everyone out now", FIRE), "battery": ("BATTERY FAULT. Everyone out now", FIRE),
    "refr_rooms": ("REFRIGERANT GAS IN THE ROOMS. Everyone out now", GAS), "refr_garden": ("REFRIGERANT GAS IN THE GARDEN. Everyone out now", GAS), "person": ("Somebody pressed the emergency button", None)}
RULES = (      # words in the alarm, level, what to do, card. The first that fits counts, so the dangerous ones stand first
    ("NO WINDOW in this wind", DANGER, "Everybody outside now by a door, to a solid building. The bed windows may not open in this wind.", STORM),
    ("SMOKE AND CARBON MONOXIDE", DANGER, "Everyone out now. Call the fire service from outside.", FIRE),
    ("SMOKE: EVERYONE LEAVE NOW", DANGER, "Everyone out now. Call the fire service from outside.", FIRE),
    ("AIR IS USED UP", DANGER, "Everyone out now, by the way with the least smoke.", AIR),
    ("NO FRESH AIR, BOTH FANS STAND STILL", DANGER, "You do not know why? Everybody outside now, do not stop to air. It may be a gas.", AIR),
    ("NO FRESH AIR: the fans wait for a person", DANGER, "Stay outside. The fans start only after somebody has pressed the reset at the house.", AIR),
    ("NO FRESH AIR AT THE BED", DANGER, "Get up and open the bed door. The fan at the bed has failed.", AIR),
    ("carbon monoxide at 9 ppm", DANGER, "Everyone outside now. Then find out why.", CO),
    ("HEAT WILL NOT LAST, EVERYONE LEAVE NOW", DANGER, "Everybody leaves now, into the warm vehicle or a building.", COLD),
    ("HEAT WILL NOT LAST UNTIL MORNING, WAKE UP: pack and leave", DANGER, "Everybody up, pack and leave now. The frame may be live: touch no cable, plug nothing in.", COLD),
    ("HEAT WILL NOT LAST UNTIL MORNING", DANGER, "Everybody up. Plug in outside power, or pack and leave now.", COLD),
    ("THE POST GIVES LESS", DANGER, "Everybody up. Turn off what you can, or pack and leave now.", COLD),
    ("THE ROOM UNIT IS OUT", DANGER, "Everybody up, dress, leave now for a warm building. Turn the knob to Away as you go.", COLD),
    ("both climate units are out", SOON, "Nobody sleeps here. Have them repaired. In frost leave within two hours, by day too.", COLD),
    ("DO NOT SLEEP HERE TONIGHT", SOON, "Find another place to sleep while it is still light.", COLD),
    ("nobody sleeps here on battery", SOON, "Find a place with outside power, or another place to sleep, while it is still light.", COLD),
    ("STRONG WIND IS COMING", DANGER, "Unlock the entrance door, leave now for a solid building, before the wind is here. Never open a strap.", STORM),
    ("forecast beside a live frame", DANGER, "Call the site's operator now: the frame has to be dead before the wind comes. Stay inside until they say so.", STORM),
    ("forecast and a strap is missing", SOON, "Put on all six straps now, while it is calm, or leave before the wind comes.", STORM),
    ("forecast: look at all six straps", SOON, "Look at all six straps now, while it is calm. Nobody sleeps here tonight.", STORM),
    ("THE WIND METER IS DEAD", DANGER, "Unlock the entrance door, leave now and sleep elsewhere until the meter works. Never open a strap.", STORM),
    ("listens for the wind", SOON, "One of you stays awake and listens for the wind. Have the wind meter repaired.", STORM),
    ("contact is broken, so one thermometer", SOON, "Nobody sleeps here until the wire is mended.", None),
    ("alarm test: ", HINT, "Follow the test card beside the switch.", None),
    ("nobody is woken by strong wind", SOON, "Nobody sleeps here before the wind sensor is repaired.", STORM),
    ("FIRE OUTSIDE, WAKE UP", DANGER, "Everyone out now, away from the glow and smoke. In bed: by the lit window. Call the fire service from outside.", FIRE),
    ("FIRE ALARM FOR OUTSIDE, fault", SOON, "Nobody sleeps here until it is repaired and tested.", FIRE),
    ("the bed door has not shut", DANGER, "Everyone out now. Nobody waits behind that door.", FIRE),
    ("GET OUT: everybody leaves now", DANGER, "Everyone leaves now and stays far away: a battery is far too hot. Call the fire service from outside.", FIRE),
    ("LEAVE TODAY, before it cuts", DANGER, "Pack and leave today. The battery is too hot and may soon cut fans and cooling.", HOT),
    ("IS TOO WARM, over", DANGER, "Shade the house and use less power. Hotter still: leave today.", HOT),
    ("does not tell its hottest cell", SOON, "Nobody sleeps here until it does. Have it repaired.", None),
    ("STRONG WIND", DANGER, "Unlock the entrance door, leave now for a solid building, by truck alone or on foot. Never open a strap.", STORM),
    ("A STRAP IS LOOSE", DANGER, "Leave for a solid building while the wind is still light. Look at the strap only in calm weather.", STORM),
    ("a strap is loose", SOON, "Nobody sleeps here. Look at the strap only in calm weather.", STORM),
    ("THE FRAME MAY BE LIVE AS WELL", DANGER, "Everyone out now, one at a time, over the insulated steps. None there: let go of everything, jump, feet together, touch nothing.", "13-voltage-or-moved"),
    ("THE FRAME IS LIVE", DANGER, "Stay inside, touch nothing outside, leave the plug alone. Call the site's operator. Fire, gas or cold: out over the insulated steps, one at a time.", "13-voltage-or-moved"),
    ("both meters between frame and soil", SOON, "Nobody knows whether the frame is live. Step off only over the insulated steps, one at a time, and have both repaired today.", "13-voltage-or-moved"),
    ("THE HOB IS LIVE: tell the fire service", DANGER, "Everyone leaves as the other alarm says. Tell the fire service that the hob is live.", FIRE),
    ("THE HOB IS LIVE", DANGER, "Switch off the hob's breaker now. Take everything off the hob and have both contactors mended.", FIRE),
    ("shared hob contactor welded", SOON, "Leave hob and cooker socket alone until an electrician has mended it.", None),
    ("hob contactor welded", SOON, "Hob and cooker socket stay dead until an electrician has mended it. Heating and cooling go on.", None),
    ("asks for a new press at the hob", SOON, "After an alarm press END at the hob first, then reset. Have the relay mended.", None),
    ("contact of the hob's contactors is silent", SOON, "Have the wire mended. Until then switch off the hob's breaker after cooking.", None),
    ("NOBODY STAYS ABOARD", SOON, "Pack today and sleep in a warm building. This counts until the warm trays at the rear have passed their cold test.", COLD),
    ("ICE CAN FORM AT THE REAR STEPS", SOON, "Keep off the rear steps, they are out of use: front door only. Bar across the rear door. Have the tray mended, or pack today while the way is dry. The units heat on.", COLD),
    ("water stands in the", SOON, "Look today, before frost comes, hands off: is the way out of the tray free, is the rear dirty tank full?", None),
    ("dirty tank is about to freeze and reads empty", SOON, "Look once whether it truly is empty. Use no water that runs into it.", COLD),
    ("DIRTY TANK IS ABOUT TO FREEZE", SOON, "Use no water that runs into it. Now: everybody out, shore plug out, empty this tank, then the cord in again.", COLD),
    ("the first warming mat of the", SOON, "Have the mat looked at. Before every cold night: everybody out, shore plug out, empty this tank, then the cord in again.", COLD),
    ("dirty tank is silent", SOON, "Have the thermometer looked at. In frost, before the evening: everybody out, shore plug out, empty this tank, then the cord in again.", COLD),
    ("no forecast of wind and cold arrives", SOON, "Page Sleep here: look up the highest gust and the lowest temperature and type them in.", STORM),
    ("its coil stays warm", SOON, "Look at the garden unit's remote. Have its gas and the thermometer on its coil looked at.", None),
    ("its level stands still", SOON, "Look under the tank. Have the level sensor looked at.", WATER),
    ("starts again and again", SOON, "Nobody sleeps here until this controller has been looked at.", None),
    ("a START contact of the hob", SOON, "Press END at the hob. One climate unit still stays off: have the button looked at.", None),
    ("the hob was asked for and stays off", SOON, "Press END at the hob, then both climate units run again. Have the contactors looked at.", None),
    ("could not be tried this evening", SOON, "Count tonight only on the climate unit that the panel names. In frost sleep elsewhere.", COLD),
    ("hides whether the hob is on", SOON, "Have the wire of the hob's contactor mended. Until then count only on the climate unit that the panel names.", COLD),
    ("the outdoor thermometer is silent", SOON, "Read another thermometer. At 3 °C or colder nobody stays aboard. Have this one mended.", COLD),
    ("the button for seen warnings is jammed", SOON, "Look whether something presses on it. Have button and wire looked at.", None),
    ("the power has gone several times", SOON, "Look at plug and battery. Nobody sleeps here until the power stays.", None),
    ("a pause timer of the hob", SOON, "Leave the hob off until the timer is mended. Cook on the cooker socket.", None),
    ("the START button of the hob", HINT, "Look whether something presses on it. Have it mended if it sticks.", None),
    ("the garden unit was asked for heat and stands", SOON, "Have the garden unit looked at. In frost sleep elsewhere.", COLD),
    ("outside power has failed in the night", SOON, "Look at the charge and at the heating. Leave the cable alone in the dark.", DARK),
    ("garden tank, use the canister", SOON, "Use the canister. Look at the garden's 25 L tank and its top-up valve, then press the water reset.", WATER),
    ("ran past five minutes", SOON, "Look at the floats of the garden's 25 L tank and into its pan, then press the water reset.", None),
    ("garden drain open", SOON, "Shut the drain valve of the garden's 25 L tank once you are done.", None),
    ("the feed of the water inputs", SOON, "Have the fuse and the wire of the water inputs looked at.", None),
    ("the power was gone: taps that stay dry", SOON, "Look for wet floors, then press the water reset.", None),
    ("the program's wire for", SOON, "Have the wire mended.", None),
    ("the pump's pressure switch says", SOON, "Have the pressure switch looked at, then press the water reset. Use no hot water.", None),
    ("the house valve says shut while water runs", SOON, "Have the house valve's relay and end switch looked at.", WATER),
    ("the house valve of the water", SOON, "Use the canister and keep every tap shut. Have valve and wire looked at, then press the water reset and run each tap for a minute.", WATER),
    ("lets hot water flow is stuck", SOON, "Use no hot water. Have the relay looked at, then press the water reset.", WATER),
    ("the switch for cold water says", SOON, "Use the canister. Have the pressure switch and the house valve's end switch looked at, then press the water reset.", WATER),
    ("the relay for filling is stuck", SOON, "Have the relay looked at today. Switch the drinking pump's breaker off when the tank is nearly empty.", None),
    ("a rinse lasts longer", SOON, "Have the relay looked at. Hot water waits until then.", None),
    ("the water lock's wire", SOON, "Have the wire mended.", None),
    ("feed tank was topped up again and again", SOON, "Look into the pan of the garden's feed tank. Dry there: press the seen button, then the water reset, and it is filled again.", None),
    ("feed tank stays under 24 L", SOON, "Look at the top-up valve of the garden's feed tank and at its float.", None),
    ("feed pump says for over ten minutes", SOON, "Have the contact and the pump's relay looked at. Look into the pan of the garden's feed tank once a day.", None),
    ("the contact that says water is wanted says no", SOON, "Have the contact looked at. Drink from the sealed bottles until then.", WATER),
    ("feed pump is silent", SOON, "Have the wire mended. Look into the pan of the garden's feed tank once a day.", None),
    ("feed pump runs although", SOON, "Switch the feed pump's breaker off and have its relay looked at.", None),
    ("reads full from one moment", SOON, "Look under the tank. Have the level sensor looked at.", WATER),
    ("tells the temperature and no believable gust", SOON, "Page Sleep here: look up the highest gust and type it in.", STORM),
    ("the light sensor of the water lamp", SOON, "Drink from the sealed bottles. Have sensor and lamp relay looked at, then press the water reset.", WATER),
    ("nobody watches the water lamp", SOON, "Have the wire mended. The taps still wait for the lamp by themselves.", WATER),
    ("home server and dish rest", HINT, "Nothing to do. Emergency numbers work from the phone.", None),
    ("both climate units stand", SOON, "Empty the funnel. In frost or great heat sleep elsewhere.", None),
    ("tells whether the garden unit runs", SOON, "Have the wire mended.", None),
    ("the night timer and the bed switch", SOON, "Have the wire mended. Until then the diesel heater stays off.", None),
    ("its level stood still", SOON, "Shore plug out, then shut the hose. Look under the tank. Dry there: have the level sensor looked at.", WATER),
    ("the meter of the city water", SOON, "Have the meter looked at. When the tank is full: shore plug out, shut the hose, then the cord in again.", None),
    ("the dosing machine stands without its 24 V supply", SOON, "Have the supply looked at.", None),
    ("water is wanted without end", SOON, "Look for a dripping tap and shut it. No tap drips: have the switch behind the house valve looked at.", WATER),
    ("24 V supply A is gone", SOON, "Drink from the sealed bottles. Have the supply looked at. Goggles, gloves: dosing machine off, acid bottle out.", None),
    ("24 V supply B is gone", SOON, "Flush with a bucket. Have the supply looked at.", None),
    ("the contact of 24 V supply", SOON, "Have the wire mended.", None),
    ("the dosing machine stood without its 24 V supply", SOON, "Goggles, gloves: machine off, acid bottle out. It stays off for now.", "17-rejected-food-can"),
    ("AT THE CLIMATE UNITS WITHOUT AIR", SOON, "Do not drive off, and nobody goes in. Have the gas fans mended, then press the reset.", GAS),
    ("AND NOTHING HEATS", DANGER, "A gas fan at a climate unit has stopped, so no unit heats. Leave now for a warm building. The water comes second: only if nobody is in danger.", COLD),
    ("GAS FANS AT THE CLIMATE UNITS ARE DEAD", DANGER, "Everyone outside now, pets too. No switch, no flame. A leak could gather. Nobody comes back before the fans are mended.", GAS),
    ("A GAS FAN AT A CLIMATE UNIT", SOON, "Nobody sleeps here until it is mended. No heat, cooling, hob or running water until then: in frost or heat leave now.", GAS),
    ("ROOM UNIT COOLS ALTHOUGH", SOON, "Set the rooms unit to heating with its remote, or switch it off. Nobody sleeps here in the cold until it blows warm.", COLD),
    ("GARDEN UNIT COOLS ALTHOUGH", SOON, "Set the garden unit to heating with its remote, or switch it off.", None),
    ("watch the drain of the", SOON, "Look at the fuse of these wires. Look by hand whether the drain is free.", None),
    ("drain relay of the", SOON, "Have this relay looked at. Keep the drain empty by hand until then.", None),
    ("rests for half an hour", SOON, "Nothing to do: the unit comes back by itself.", None),
    ("outdoor thermostat", SOON, "Have this thermostat outdoors looked at.", None),
    ("garden flap, leaf", SOON, "Look at the leaf in the garden's front wall, then press the button for seen warnings.", None),
    ("garden flap does not move", SOON, "Look at the fuses of the garden fan's line.", None),
    ("garden fan was asked to run", SOON, "Have the garden fan looked at. Watch the garden for damp corners.", None),
    ("tray of the fresh-air exchanger", SOON, "Empty the exchanger's tray.", None),
    ("rear dirty tank is over three quarters", SOON, "Before the evening: everybody out, shore plug out, empty the rear dirty tank, then the cord in again.", "15-water-after-a-move"),
    ("Rooms unit's funnel is full", SOON, "Switch the rooms unit off at the screen and see its gas fans turn. Then clear the funnel from inside, at the water bay, with tube and syringe. Touch no metal. Stay away from the hose outside.", None),
    ("funnel of the rooms unit", SOON, "Empty the funnel and its drain today. The unit cools again half an hour later.", None),
    ("rear dirty tank is full", SOON, "Today: everybody out, shore plug out, empty the rear dirty tank, then the cord in again. Look at the kitchen funnel too.", "15-water-after-a-move"),
    ("ROOM UNIT SWITCHED OFF", SOON, "Have its fan step looked at, then press the reset. In a cold night leave now.", GAS),
    ("GARDEN UNIT SWITCHED OFF", SOON, "Have its fan step looked at, then press the reset. In a cold night only one unit is left.", GAS),
    ("NOBODY STARTS IT", SOON, "Leave that battery half off and stay out. A professional has to look at it.", FIRE),
    ("Then one try", SOON, "Wait outside for an hour. Is the cause known and gone, no smoke, smell, noise or alarm? Then one try. It trips again: leave it off.", FIRE),
    ("the reader of its flash code is silent", SOON, "Have the alarm board repaired. If that battery half trips, nobody starts it.", None),
    ("Smoke outside: the windows stay shut", DANGER, "No fresh air reaches the bed. The windows stay shut. Look through the pane, push the door back until it holds, or get up and leave.", AIR),
    ("THE BED DOOR IS SHUT", DANGER, "No fresh air reaches the bed. Latch a bed window wide, look through the pane, push the door back until it holds. Nobody sleeps there until it does.", AIR),
    ("the bed door is shut", SOON, "No fresh air reaches the bed. Look through the pane, then push the door back until it holds.", AIR),
    ("STALE AIR AT THE BED", DANGER, "Get up and latch a bed window wide until the meter is under 1,500. Another alarm as well: everybody out.", AIR),
    ("the carbon dioxide alarm at the bed", SOON, "Nobody sleeps there until it works again.", AIR),
    ("has not passed its daily self-check", SOON, "Nobody sleeps here until it does. Have it repaired.", None),
    ("STAYS OFF: the panel by the door has broken", DANGER, "Sleep elsewhere, or have the water drained before it freezes. The panel must be replaced and the cause found, then a press on the reset.", COLD),
    ("THE DOSING CAN IS FULL", SOON, "Look from the door. Floor or drain wet, or out of sight: everybody out, card 14. All dry: goggles, gloves, machine off, acid bottle out, can stays shut. No drain or dirty tank takes its water.", "17-rejected-food-can"),
    ("the dosing can is not in its place", SOON, "Goggles, gloves: machine off, acid bottle out. Put the can back under the dosing machine, shut.", "17-rejected-food-can"),
    ("the dosing machine has been cut off", SOON, "Goggles, gloves: machine off, acid bottle out, the can stays shut. No drain and no dirty tank takes its water.", "17-rejected-food-can"),
    ("SMOKE OUTSIDE", SOON, "Get ready and leave while the way is clear. Shut every window and the hand vent.", None),
    ("If you cannot leave safely yet", SOON, "Open the bed window on the side away from the smoke, only as long as you need it.", AIR),
    ("BATTERY NEARLY EMPTY", DANGER, "Everybody up, dress, leave now for a warm building. The heat is about to end.", COLD),
    ("TOO COLD OUTSIDE FOR WHAT STILL WORKS", DANGER, "Everybody up, dress, leave now for a warm building. Turn the knob to Away as you go.", COLD),
    ("NOT WARM ENOUGH, WAKE UP", DANGER, "Everybody up, dress, leave now for a warm building. Turn the knob to Away as you go.", COLD),
    ("HEATING IS OFF after the alarm", SOON, "Go back in only when the fire service or a technician says so. Then reset at the house, or have the water drained before it freezes.", COLD),
    ("HEATING IS OFF and so are the fans", DANGER, "Look for smoke. None? Press the reset at the house. No air and no heat until then: open a bed window, or go outside.", AIR),
    ("STRONG WIND, WAKE UP", DANGER, "Unlock the entrance door, dress, leave now for a solid building, by truck alone or on foot. Never open a strap.", STORM),
    ("A CLIMATE UNIT HAS STOPPED", SOON, "Get up and look: is it colder outside than the alarm allows, or will it be? Then leave now.", COLD),
    ("a climate unit is out", SOON, "Page Sleep here: type in the forecast. Colder than the alarm allows: sleep elsewhere. Have the unit repaired.", COLD),
    ("no forecast for tonight", SOON, "Page Sleep here: look the forecast up and type it in before you sleep.", STORM),
    ("CARBON MONOXIDE: everyone", DANGER, "Everyone outside now, pets too. Do not stop to air, touch no switch. Bed door shut: out by the bed window. Call the fire service from outside.", CO),
    ("carbon monoxide meter dead", SOON, "Replace it. Nobody sleeps here without it.", CO),
    ("BATTERY GAS, GET OUT", DANGER, "Everyone leaves now and stays far away. Touch no switch. A battery can burn again hours later.", FIRE),
    ("BATTERY FAULT, GET OUT", DANGER, "Everyone leaves now and stays far away. Call the fire service from outside.", FIRE),
    ("REFRIGERANT GAS, GET OUT", DANGER, "Everyone outside now. Entrance door stays open, garden doors shut. No switch, no flame.", GAS),
    ("battery, somebody works on it", SOON, "Nobody sleeps here until it is repaired. Is nobody working on it now? Everyone out, and call for help from outside.", FIRE),
    ("the wire that tells about the stop relays", SOON, "Have the wire repaired. The relays themselves still work.", None),
    ("Nobody goes back in before", DANGER, "Wait outside, far away. The reset button is no permission.", None),
    ("ONE ROOM IS OVER 30 C", DANGER, "Look at that room now. True? Everyone and all pets out, to a cool place.", HOT),
    ("NOBODY ALONE HERE", SOON, "Take pets and anybody who needs help with you.", HOT),
    ("FROST IS FORECAST", SOON, "Before you go: breakers of water heater and water off, shore plug out, only then drain the water by the page.", "11-water"),
    ("GARDEN WATER RUNS INTO A DIRTY TANK", DANGER, "Everyone out now by the front door, leave it open. Stay out of the bath, touch no pump and no valve. The gas can stun without a smell.", None),
    ("ACID MAY BE ON THE FLOOR", DANGER, "Everybody out now by the front door. Step in nothing wet, touch no pump and no tank.", "14-acid-in-a-drain"),
    ("WAIT WITH SLEEPING", SOON, "Stay up and turn off what you can. Both battery halves must fill first. From half past ten on the siren sounds if one goes on falling.", None),
    ("SHORE POWER IS GONE", DANGER, "Get up. Look at plug and post from the door. If it stays away, pack and leave while the battery still heats.", COLD),
    ("the garden's water is low", HINT, "Leave it: no garden loop is filled until its water has a way of its own outdoors. Water the plants by hand.", "9-garden-on-the-road"),
    ("the main valve stands open", SOON, "Shut the lever at the drinking tank by hand. Have the valve and its relay looked at.", None),
    ("the clock for water by hand", SOON, "Turn the clock in the water bay to zero. If it stays jammed, shut the lever at the drinking tank.", None),
    ("the water lock has let go", SOON, "Look for water on all floors. All dry: press the water reset.", None),
    ("one relay of the water lock", SOON, "Water still runs behind the other relay. Have both looked at.", None),
    ("the garden's feed tank was full and has fallen", SOON, "Look into the pan and at the floor under the garden's feed tank, then press the seen button. Wet: have the tank mended.", None),
    ("the front corner is under 8 C", SOON, "Open the front cupboard to the warm room. Its pipes freeze first.", COLD),
    ("the dosing can is nearly full", SOON, "Goggles, gloves: machine off, acid bottle out, the can stays shut. No drain and no dirty tank takes its water.", "17-rejected-food-can"),
    ("the post gives less than", SOON, "Turn off what you can, or look for another post.", None),
    ("the spare fan gives no air", SOON, "Have it repaired. Nobody sleeps here with one fan.", AIR),
    ("BED DOOR WILL SHUT", SOON, "Its small battery is running out. Open the bed window, or sleep elsewhere.", None),
    ("a refrigerant sensor is dead", SOON, "Have it repaired. Both climate units, the hob and the doorway fan stay off until then: in frost or heat sleep elsewhere.", None),
    ("the garden dries badly with one climate unit", SOON, "Have the climate unit repaired. The garden lamps stay low until then, or mould follows.", None),
    ("MONTHLY TEST IS DUE", SOON, "Press every alarm, look at every relay lamp, blow at every sensor.", None),
    ("Arrival is still on", SOON, "Finish the arriving list, then turn the knob.", None),
    ("do not agree: the diesel heater", SOON, "Have the contact repaired. The heater will not start.", None),
    ("START THE DIESEL HEATER BY HAND", SOON, "Only while everybody is awake. Nobody sleeps while it runs.", COLD),
    ("EVERYONE LEAVE NOW", DANGER, "Everyone and all pets out now, to a cool place.", HOT),
    ("COOLING LOST", DANGER, "A room as hot as the card's line: everyone leaves now. Cooler: children, older, ill or pregnant people and pets leave. The others: outside screens down, then follow the card.", HOT),
    (": tell the site", SOON, "Stay inside and touch no cable. Tell the site's operator that the house will get hot.", HOT),
    ("NOT ENOUGH POWER TO COOL", SOON, "Plug in outside power, or leave with your pets before the heat.", HOT),
    ("NO HEAT", DANGER, "A cold night, or no climate unit heats: everybody up, dress, into the vehicle, leave now, also by day. Somebody must come.", COLD),
    ("freezing and battery low", DANGER, "Everybody up, leave now for a warm building. The water comes second: only if nobody is in danger, by the card, shore plug out first.", COLD),
    ("NO FRESH AIR", DANGER, "Open a bed window wide. Rear and bath window stay shut while the diesel heater runs.", AIR),
    ("stale air", SOON, "Open a bed window wide. Rear and bath window stay shut while the diesel heater runs.", AIR),
    ("leave it alone, the frame is live", DANGER, "Stay inside and leave the tank alone. Call the operator of the site about the live frame first.", WATER),
    ("THE DRINKING TANK MAY BE LEAKING", DANGER, "Shore plug out, then drain it outside now. No valve can stop it.", WATER),
    ("salt in the drinking water", SOON, "Do not drink, cook or wash with it, boiling does not help. Use the sealed bottles. Have the water tested.", WATER),
    ("ultraviolet light and drinking pump are off because", SOON, "Drink from the sealed bottles. The lamp is not broken: it is off as long as the gas alarm stands.", WATER),
    ("ultraviolet light", SOON, "Drink from the sealed bottles. The taps stay shut until a water specialist has tested the water, also after a new lamp.", WATER),
    ("HEAT ALARM DOES NOT ANSWER", SOON, "Leave nobody and no pet alone in the house. Look at the heat alarm.", None),
    ("STOP, EVERYBODY GET AWAY", DANGER, "Stop the truck away from buildings and people. Everybody out and far away. Call the fire service.", FIRE),
    ("STOP.", DANGER, "Stop the truck where it is safe, then walk round the house.", None),
    ("slow down", SOON, "Slow down.", None),
    ("BURNER DID NOT START", SOON, "Look at its fuel and its stop contacts. Reset it once, not again and again. Deep frost: the card.", COLD),
    ("wire to the panel broken", SOON, "The siren still works. Have the wire repaired.", None),
    ("PLANTS WITHOUT WATER", SOON, "Look at the garden pumps and the floor. Lettuce and basil may wilt within hours.", None),
    ("pipes close to freezing", SOON, "Warm the room. Else: Drain by the page: breakers of water heater and water off, shore plug out, only then a knob.", "11-water"),
    ("tanks close to freezing", SOON, "Leave the house in time. Drain by the page: breakers of water heater and water off, shore plug out, only then a knob.", "11-water"),
    ("leak: ", SOON, "Water is off. Find the leak, dry the floor, then press the water reset.", None),
    ("water stopped by the panel", SOON, "Look for a leak and at the waste and grey tanks, then press the water reset.", None),
    ("waste tank 80% full", SOON, "Today: everybody out, shore plug out, empty the waste tank, then the cord in again.", "15-water-after-a-move"),
    ("waste tank full", SOON, "Kitchen water and flush are off. Now: everybody out, shore plug out, empty the waste tank, then the cord in again.", "15-water-after-a-move"),
    ("grey tank full", SOON, "The taps rest until it is empty. Everybody out, shore plug out, empty the grey tank, then the cord in again.", "15-water-after-a-move"),
    ("the garden refill never ends", SOON, "Look for a leak or a stuck valve in the garden.", None),
    ("water goes to the garden without", SOON, "Dosing machine off. Look at its valves.", None),
    ("loops low and nothing delivered", SOON, "Leave the loops as they are and the dosing machine off. No loop is filled for now.", "9-garden-on-the-road"),
    ("garden too hot", SOON, "Shade and air the garden. Lamps are off.", None),
    ("garden tank low", SOON, "Leave it: no garden loop is filled until its water has a way of its own outdoors. Water the plants by hand.", "9-garden-on-the-road"),
    ("NOT CHARGING", SOON, "Battery too cold or too hot to charge. Look at the battery box warmer.", None),
    ("outside power needed within", SOON, "Plan outside power, or use less.", None),
    ("low: plug in or start the truck", SOON, "Plug in outside power. With the truck: house windows shut and everybody out.", DARK),
    ("STRICT SAVER STARTED", SOON, "Use as little as you can: one simple hot meal, no hot water.", None),
    ("strict saver chosen", HINT, "The strict saver is on because somebody chose it.", None),
    ("refrigerator switched off", SOON, "Move food that spoils, or bring outside power.", None),
    ("HOT DAY", SOON, "Lower the outside screens, by hand if they do not move.", None),
    ("The cooling has stopped", SOON, "Have it repaired before the day warms up.", HOT),
    ("backup heater fuel low", SOON, "Refill the heater's fuel.", None),
    ("backup heater on", SOON, "Nobody sleeps while the diesel heater runs: its exhaust can reach the bed. The main heating does not keep up.", COLD),
    ("main fresh-air fan has failed", SOON, "The second fan runs. Have the first one repaired.", None),
    ("panel says Travel, the knob does not", SOON, "Turn the knob again, all the way.", None),
    ("mode knob: contacts disagree", SOON, "Turn the knob again, all the way.", None),
    ("is not answering", SOON, "Press the alarm reset once. If it comes back, use the repair table for controllers.", None),
    ("is not believed", HINT, "A tap contact is stuck. Repair it when you can.", None),
    ("sensors disagree", SOON, "A sensor is wrong. The house uses the more careful reading.", None),
    ("thermometers disagree", SOON, "A thermometer is wrong. The house uses the middle one.", None),
    ("level unknown", SOON, "The battery sensor does not answer. Lamps are off meanwhile.", None),
    ("main meter reads low", SOON, "Have the main water meter checked.", None),
    ("broken", SOON, "Have the sensor or its wire repaired.", None),
)
ELSE = (SOON, "Read the panel by the door.", None)


OUTDOORS = re.compile(r"garden's 25 L tank|[Gg]rit |[Pp]ack today|[Ee]mpty (it|the|this)\b|[Ll]ook under the tank|[Dd]rain (the|them)|dirty tank|plug and battery|Read another thermometer|Look once whether|waste and grey tanks|garden tank|into (its|the) pan|top-up valve|breaker|Refill the heater|weigh again|[Ss]hore plug out|acid bottle|[Mm]achine off|breakers of|plants by hand")      # work on steps, tanks and luggage

ALL_OUT = re.compile(r"(?i)every(one|body) (leaves?|goes outside) now|water and leave now|ready, leave|get out\b|wake up and leave|(?-i:STRONG WIND|LEAVE NOW)")      # the panel's ALL_OUT and strong wind; a test holds them equal



ACID = "Look from the door. Floor or drain wet, or out of sight: everybody out, card 14. All dry: this waits, first follow the other alarm."


def title(alarm):
    """An alarm as a headline. Its own advice is cut off when it is long."""
    head, _, rest = alarm.partition(": "); return head if len(alarm) > 90 else alarm


def no_plug(do):
    """The same advice without the plug: beside a live frame nobody touches the cable."""
    rest = re.sub(r"(Plug in outside power|Plug into a 30 A post|Plug in|Get outside power[^,.]*|Plan outside power)(, or | or |\. ?)|, or (plug into a 30 A post|look for another post|bring outside power)", "", do); return do if rest == do else "Leave plug and cable alone. " + ". ".join(x[:1].upper() + x[1:] for x in rest.split(". "))


def rule(alarm): return next(((lv, do, card) for words, lv, do, card in RULES if words in alarm), ELSE)


def beside(v):
    """(the frame is live, people are called to leave), by what the house says now. For every page that gives advice."""
    words = " ".join(v.get("alarms") or []); return "THE FRAME IS LIVE" in words or "THE FRAME MAY BE LIVE" in words, bool(set(v.get("emergency") or ()) - {"person"}) or bool(ALL_OUT.search(words))


def hold_back(do, live, go, lv=SOON, alarm=""):
    """The advice as it may stand beside a live frame or a call to leave: errands and windows wait, as on the panel."""
    if "away from the smoke" in do: return do      # the way for people whom the smoke holds inside
    if (live or go) and "drain it outside" in do: return "This waits: first follow the other alarm."      # a leak of water is the smaller danger, at any level
    if (live or go) and "SHORE POWER IS GONE" in alarm: return "This waits: first follow the other alarm."
    if (live or go) and lv != DANGER and OUTDOORS.search(do): return "Keep off the rear steps." if "ICE CAN FORM" in alarm and not live else ACID if "DOSING CAN IS FULL" in alarm else "This waits: first follow the other alarm."
    if go and lv != DANGER and re.search(r"(?i)\b(open|latch) (a|the) (bed |rear )?window", do): return "This waits: first follow the other alarm."
    return no_plug(do) if live else do


def todo(v, blind_s=0, backup_days=None, hour=12, most=8, own=(), straps=False):
    """v: the last believed readings by name. blind_s: how long the controllers have not been heard. None: not heard since the start. straps: whether somebody has
    told the page Sleep here that six straps are set. own: what
    the server has to say about itself. A blind screen says so first and advises nothing old."""
    item = lambda lv, title, do="", card=None: {"level": lv, "title": title[:150], "do": do, "card": card or ""}
    if blind_s is None: return [item(SOON, "This server has just started and has not heard the house yet", "Believe the panel by the door, not the screens."), *(item(*o) for o in own)]
    if blind_s > 30: return [item(SOON, "This screen does not hear the house", "Believe the panel by the door, not the screens. Look at the cable between server and gateway."), *(item(*o) for o in own)]
    live, away = beside(v)
    item = lambda lv, title, do="", card=None: {"level": lv, "title": title[:150], "do": no_plug(do) if live else do, "card": card or ""}      # a live cable
    out = [item(DANGER, *(lambda t, c: (t, "Follow the card. Go back in only when the fire service or a technician says so." if k != "person" else "Ask what is wrong. Call for help.", c))(*EMERGENCY.get(k, (f"EMERGENCY: {k}", FIRE)))) for k in v.get("emergency") or []]
    for a in v.get("alarms") or []:
        lv, do, card = rule(a); do = hold_back(do, live, away, lv, a)      # the panel cuts these errands as well
        out.append(item(lv, title(a), do, card))
    n = lambda k: v.get(k) if isinstance(v.get(k), (int, float)) else None; said = " ".join(v.get("alarms") or [])
    hint = lambda cond, title, do: out.append(item(HINT, title, do)) if cond else None
    soc = [n(k) for k in ("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b") if n(k) is not None]
    hint(n("level_fresh") is not None and n("level_fresh") < 35, "Drinking tank under a third", "Shore plug out first, then fill it soon." if not (live or away) else "This waits: first follow the alarms.")
    hint(n("level_waste") is not None and 65 <= n("level_waste") <= 80, "Waste tank two thirds full", "Plan to empty it: everybody out, shore plug out, empty it, cord in again." if not (live or away) else "This waits: first follow the alarms.")
    shore = v.get("shore_ok") is True; line = (LIMITS or {}).get("both_c" if shore else "battery_c")      # card 4, read by limits.py
    if line is None: own = (*own, (SOON, "The limits from the handbook are missing on this server", "Use the printed cards."))
    out += [item(*o) for o in own]; cold = line is not None and n("t_out") is not None and n("t_out") < line
    if cold: out.append(item(DANGER if any(w in said for w in ("NO HEAT", "BURNER DID NOT START", "freezing and battery low")) else SOON, f"Too cold outside to sleep here {'on shore power' if shore else 'on battery'}", f"Tonight sleep elsewhere, or plug into a 30 A post. No climate unit heats? Leave now." if not shore else "Leave before the night. No climate unit heats? Leave now.", COLD))
    wind = None if n("wind") is None or not LIMITS else n("wind") / .44704 + .5; row = "straps" if straps else "none"; go = LIMITS and LIMITS["leave_gust"][row]; soon = LIMITS and (max(LIMITS["sleep_gust"][row]) or max(LIMITS["sleep_gust"]["straps"]))      # mph; half a mile an hour early, because the sensor's steps are half a metre a second
    if wind is not None and wind >= min(soon, go): out.append(item(DANGER, "Dangerous wind", "Leave now for a solid building, by truck alone or on foot. Never open a strap or tow the house in this wind." + ("" if straps else " Counted as a house without straps: nobody has ticked them on the page Sleep here."), STORM) if wind >= go else item(SOON, "Strong wind", f"Read the forecast now. At {go:.0f} mph ({go * .44704:.0f} m/s) or a warning, leave early for a solid building.", STORM))
    hint(line is not None and n("t_out") is not None and line < n("t_out") < max(5, line + 5) and not 8 <= hour < 16, "Cold night ahead?", "The house does not know the forecast. Page Sleep here: type it in, and see what speaks against staying.")
    hint(n("t_out") is not None and n("t_out") >= 22 and v.get("screens_down") is False and "HOT DAY" not in said and 7 <= hour < 18, "Warm day", "Outside screens down now: they help only when they are down before the heat.")
    hint(max((n(k) or 0 for k in ("co2_a", "co2_b"))) > 1200 and "air" not in said and not (live or away), "Air is getting stale", "Open a bed window for ten minutes. Rear and bath window stay shut while the diesel heater runs.")
    hint(len(soc) == 4 and min(soc) >= 95 and (n("charge_w_a") or 0) + (n("charge_w_b") or 0) > 800 and v.get("mode") == "HOME", "Batteries full and the sun shines", "Good time to cook or bake.")
    hint(v.get("mode") == "MAINT", "Maintenance", "Turn the knob back when the work is done.")
    hint(backup_days is None or backup_days > 2, "No fresh backup of this server", "Look at the page Server.")
    out.sort(key=lambda x: -x["level"]); more = len(out) - most
    return out[:most] + ([item(SOON, f"{more} more on the panel")] if more > 0 else [])
