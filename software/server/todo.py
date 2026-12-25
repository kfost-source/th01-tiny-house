# SPDX-License-Identifier: GPL-3.0-or-later
"""What to do now: turns the alarms of the controllers, and a few readings, into a short list for the screens. It only advises. The panel by the door says the
alarms without it, danger sounds without it, and the emergency cards hang on the wall. Words follow handbook/cards; card names are files there."""
import limits
DANGER, SOON, HINT = 3, 2, 1; LIMITS = limits.load()
FIRE, CO, HOT, COLD, DARK, GAS, WATER, STORM, AIR = "1-smoke-or-fire", "2-carbon-monoxide", "3-cooling-lost", "4-heating-lost", "5-no-power-at-night", "6-refrigerant-leak", "7-unsafe-water", "8-storm-warning", "9-stale-air-alarm"
EMERGENCY = {"smoke": ("SMOKE. Everyone out now", FIRE), "co": ("CARBON MONOXIDE. Everyone out now", CO), "gas": ("GAS AT THE BATTERY. Everyone out now", FIRE), "person": ("Somebody pressed the emergency button", None)}
RULES = (      # words in the alarm, level, what to do, card. The first that fits counts, so the dangerous ones stand first
    ("SMOKE AND CARBON MONOXIDE", DANGER, "Everyone out now. Call the fire service from outside.", FIRE),
    ("EVERYONE LEAVE NOW", DANGER, "Everyone and all pets out now, to a cool place.", HOT),
    ("COOLING LOST", DANGER, "Children, older, ill or pregnant people and pets leave now. The others: outside screens down, then follow the card.", HOT),
    ("NOT ENOUGH POWER TO COOL", SOON, "Plug in outside power, or leave with your pets before the heat.", HOT),
    ("NO HEAT", DANGER, "A cold night, or no climate unit heats: everybody up, dress, into the vehicle, leave now, also by day. Somebody must come.", COLD),
    ("freezing and battery low", DANGER, "Get outside power within hours, or drain the water and leave.", COLD),
    ("NO FRESH AIR", DANGER, "Open a bed window wide. Rear and bath window stay shut while the diesel heater runs.", AIR),
    ("stale air", SOON, "Open a bed window wide. Rear and bath window stay shut while the diesel heater runs.", AIR),
    ("THE DRINKING TANK MAY BE LEAKING", DANGER, "Drain it outside now. No valve can stop it.", WATER),
    ("salt in the drinking water", SOON, "Do not drink, cook or wash with it, boiling does not help. Use the sealed bottles. Have the water tested.", WATER),
    ("ultraviolet light", SOON, "Drink from the sealed bottles. The taps stay shut until a water specialist has tested the water, also after a new lamp.", WATER),
    ("HEAT ALARM DOES NOT ANSWER", SOON, "Leave nobody and no pet alone in the house. Look at the heat alarm.", None),
    ("STOP.", DANGER, "Stop the truck where it is safe, then walk round the house.", None),
    ("slow down", SOON, "Slow down.", None),
    ("BURNER DID NOT START", SOON, "Look at its fuel and its stop contacts. Reset it once, not again and again. Deep frost: the card.", COLD),
    ("wire to the panel broken", SOON, "The siren still works. Have the wire repaired.", None),
    ("PLANTS WITHOUT WATER", SOON, "Look at the garden pumps and the floor. Lettuce and basil may wilt within hours.", None),
    ("pipes close to freezing", SOON, "Warm the room, or drain the pipes.", COLD),
    ("tanks close to freezing", SOON, "Drain the tanks.", COLD),
    ("leak: ", SOON, "Water is off. Find the leak, dry the floor, then press the water reset.", None),
    ("water stopped by the panel", SOON, "Look for a leak and at the waste and grey tanks, then press the water reset.", None),
    ("waste tank 80% full", SOON, "Empty the waste tank today.", None),
    ("waste tank full", SOON, "Empty the waste tank now. Kitchen water and flush are off.", None),
    ("grey tank full", SOON, "Empty the grey tank. Shower and basin are off.", None),
    ("the garden refill never ends", SOON, "Look for a leak or a stuck valve in the garden.", None),
    ("water goes to the garden without", SOON, "Look at the dosing machine and its valves.", None),
    ("loops low and nothing delivered", SOON, "Look at the dosing machine and the loop size entered in it.", None),
    ("garden too hot", SOON, "Shade and air the garden. Lamps are off.", None),
    ("garden tank low", SOON, "Fill the garden tank.", None),
    ("top up the garden water", HINT, "Fill the garden tank.", None),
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


def rule(alarm): return next(((lv, do, card) for words, lv, do, card in RULES if words in alarm), ELSE)


def todo(v, blind_s=0, backup_days=None, hour=12, most=8, own=()):
    """v: the last believed readings by name. blind_s: how long the controllers have not been heard. None: not heard since the start. own: what
    the server has to say about itself. A blind screen says so first and advises nothing old."""
    item = lambda lv, title, do="", card=None: {"level": lv, "title": title[:150], "do": do, "card": card or ""}
    if blind_s is None: return [item(SOON, "This server has just started and has not heard the house yet", "Believe the panel by the door, not the screens."), *(item(*o) for o in own)]
    if blind_s > 30: return [item(SOON, "This screen does not hear the house", "Believe the panel by the door, not the screens. Look at the cable between server and gateway."), *(item(*o) for o in own)]
    out = [item(DANGER, *(lambda t, c: (t, "Follow the card. Go back in only when the fire service or a technician says so." if k != "person" else "Ask what is wrong. Call for help.", c))(*EMERGENCY.get(k, (f"EMERGENCY: {k}", FIRE)))) for k in v.get("emergency") or []]
    for a in v.get("alarms") or []: lv, do, card = rule(a); out.append(item(lv, a.split(": ")[0] if len(a) > 90 else a, do, card))
    n = lambda k: v.get(k) if isinstance(v.get(k), (int, float)) else None; said = " ".join(v.get("alarms") or [])
    hint = lambda cond, title, do: out.append(item(HINT, title, do)) if cond else None
    soc = [n(k) for k in ("soc_shunt_a", "soc_bms_a", "soc_shunt_b", "soc_bms_b") if n(k) is not None]
    hint(n("level_fresh") is not None and n("level_fresh") < 35, "Drinking tank under a third", "Fill it soon.")
    hint(n("level_waste") is not None and 65 <= n("level_waste") <= 80, "Waste tank two thirds full", "Plan to empty it.")
    shore = v.get("shore_ok") is True; line = (LIMITS or {}).get("both_c" if shore else "battery_c")      # card 4, read by limits.py
    if line is None: own = (*own, (SOON, "The limits from the handbook are missing on this server", "Use the printed cards."))
    out += [item(*o) for o in own]; cold = line is not None and n("t_out") is not None and n("t_out") < line
    if cold: out.append(item(DANGER if any(w in said for w in ("NO HEAT", "BURNER DID NOT START", "freezing and battery low")) else SOON, f"Too cold outside to sleep here {'on shore power' if shore else 'on battery'}", f"Tonight sleep elsewhere, or plug into a 30 A post. No climate unit heats? Leave now." if not shore else "Leave before the night. No climate unit heats? Leave now.", COLD))
    wind = None if n("wind") is None or not LIMITS else n("wind") / .44704 + .5; go = LIMITS and LIMITS["gust_leave"]      # mph; half a mile an hour early, because the sensor's steps are half a metre a second
    if wind is not None and wind >= LIMITS["gust"]: out.append(item(DANGER, "Dangerous wind", "Go to a solid building, by truck alone or on foot. Never open a strap or tow the house in this wind.", STORM) if wind >= go else item(SOON, "Strong wind", f"Read the forecast now. At {go:.0f} mph ({go * .44704:.0f} m/s) or a warning, leave early for a solid building.", STORM))
    hint(line is not None and n("t_out") is not None and line < n("t_out") < max(5, line + 5) and not 8 <= hour < 16, "Cold night ahead?", "The house does not know the forecast. Page Sleep here: type it in, and see what speaks against staying.")
    hint(n("t_out") is not None and n("t_out") >= 22 and v.get("screens_down") is False and "HOT DAY" not in said and 7 <= hour < 18, "Warm day", "Outside screens down now: they help only when they are down before the heat.")
    hint(max((n(k) or 0 for k in ("co2_a", "co2_b"))) > 1200 and "air" not in said, "Air is getting stale", "Open a bed window for ten minutes. Rear and bath window stay shut while the diesel heater runs.")
    hint(len(soc) == 4 and min(soc) >= 95 and (n("charge_w_a") or 0) + (n("charge_w_b") or 0) > 800 and v.get("mode") == "HOME", "Batteries full and the sun shines", "Good time to cook, wash or bake.")
    hint(v.get("mode") == "MAINT", "Maintenance", "Turn the knob back when the work is done.")
    hint(backup_days is None or backup_days > 2, "No fresh backup of this server", "Look at the page Server.")
    out.sort(key=lambda x: -x["level"]); more = len(out) - most
    return out[:most] + ([item(SOON, f"{more} more on the panel")] if more > 0 else [])
