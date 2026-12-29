# SPDX-License-Identifier: GPL-3.0-or-later
"""Control logic of the TH-01 controllers, concept level. No clock, no input or output here: every controller is
    out, say = controller.step(now, sensors, bus)
`sensors` holds only the signals wired to that controller, None for a broken wire. `bus` holds what the others said.
`out` goes to its relays, `say` to the bus. Rule for every doubt: do the thing that is safe if the doubt is right."""
from pathlib import Path
import math
import os
import re
import yaml
import alarm_test

ROOT = Path(__file__).resolve().parents[2]
CFG = yaml.safe_load((Path(__file__).parent / "settings.yaml").read_text(encoding="utf-8"))
PARAMS = yaml.safe_load(Path(os.environ.get("TH01_PARAMS", ROOT / "params/th01.yaml")).read_text(encoding="utf-8"))
NORMAL = ("AUTO", "HOME", "AWAY", "SAVER", "WINTER")
ZONES = ("kitchen", "toilet", "bath", "garden")          # bath = shower and basin
WET = ("kitchen", "toilet", "bath", "garden", "tanks", "doser")   # tanks = pan under the drinking tank, pump and filters


class Bus:
    """Last value and time of every signal. A value that is too old reads as missing."""
    def __init__(self, stale=CFG["stale_s"]): self.d = {}; self.stale = stale
    def put(self, now, say): self.d.update({k: (v, now) for k, v in say.items()})
    def get(self, now, name, default=None, max_age=None):
        v, t = self.d.get(name, (None, -1e9))
        return v if v is not None and now - t <= (max_age or self.stale) else default


def vote(values, lo, hi, tol):
    """Middle of the believable readings and True when they agree. None when nothing is believable."""
    good = sorted(v for v in values if v is not None and lo <= v <= hi)
    if not good: return None, False
    n = len(good); mid = good[n // 2] if n % 2 else (good[n // 2 - 1] + good[n // 2]) / 2
    return mid, len(good) == len(values) and good[-1] - good[0] <= tol


class Held:
    """True once a condition has lasted `need` seconds without a break."""
    def __init__(self): self.t0 = None
    def __call__(self, now, cond, need):
        if not cond: self.t0 = None; return False
        if self.t0 is None: self.t0 = now
        return now - self.t0 >= need


class Controller:
    name = ""
    def __init__(self, nvm=None):
        self.nvm = nvm if nvm is not None else {}          # survives a restart
        self.held = {}; self.begun = False; self.nvm.pop("by_hand", None); self.nvm.pop("post_30", None)      # what a person confirmed does not survive one
    def clock(self, now):
        """After a power cut the clock may start at zero again. Then every saved time is worthless and is thrown away."""
        if now < self.nvm.get("clock", now) - CFG["clock_step_s"]:      # a clock that is put right by a few seconds is no news
            for k in ("by_hand", "by_hand_t", "backup", "backup_t", "arrived", "saver_t0", "t", "wet_t", "hot_t", "burner_bad", "calm_s", "still_s"): self.nvm.pop(k, None)
            self.held = {}; self.nvm["hour_unknown"] = self.nvm.get("hour_unknown", False) or self.nvm["clock"] - now > 14400      # a person or a trip west sets it back by a few hours at most; more is a clock that started anew. The real one looks at the year, too
            #      # until somebody sets the clock: the evening warning comes at all hours
        elif self.nvm.get("hour_unknown") and self.begun and now - self.nvm.get("clock", now) > 14400: self.nvm["hour_unknown"] = False      # it jumped forward while the controller ran: somebody has set it. After a power cut the same jump is only the cut
        if not self.begun: self.nvm["boots"] = [t for t in self.nvm.get("boots", []) if 0 <= now - t < CFG["restarts"]["within_s"]][-9:] + [now]
        self.begun = True
        self.nvm["gap"] = min(300.0, max(0.0, now - self.nvm.get("clock", now)))      # what must not start again is counted in seconds, not by the clock
        self.nvm["clock"] = now
    def boots(self, now):
        """How often this controller has started within the last hour, for the panel: one that starts again and again answers in between, while everything that it counts in minutes begins anew each time."""
        return {f"boots_{self.name}": sum(0 <= now - t < CFG["restarts"]["within_s"] for t in self.nvm.get("boots", []))}
    def back_for(self, s, wired=True, both=False):
        """Called once at the top of every step, because the first look after a start decides. Seconds since the power came back after a blackout: the machines then start one after the other (wiring's line 142 does it for garden pumps and doorway fan). The watch of supply A pulls in 30 minutes late, so when it is out at the first look there was one.
        `both`: the water controller sees the watch of supply B, too, and needs no guess: that one pulls in after a minute, so B out at the first look means that the power was gone just now, however short, and B well means that only this controller started anew. So a second short blackout counts, and a controller that starts again and again holds the water off for a minute at most.
        `wired` False: this controller has no wire to the watches and waits after every start of its own. That is the power controller with the water heater, which may wait at any time."""
        n = self.nvm; first = not self.held.get("back_seen"); self.held["back_seen"] = True; was = n.get("back_s", 1e9); R = CFG["restarts"]
        dark = n["gap"] >= R["dark_s"] or was >= R["back_again_s"] and not 0 < n["gap"] < R["blink_s"]      # a long gap is a loss of power every time. A short one counts once in ten minutes, and a blink is only a restart: a controller that starts again and again must not hold the water off for ever
        if not wired: dark = True
        elif both and s["supply_b"] is not None: dark = s["supply_b"] is False
        n["back_s"] = 0.0 if first and dark and (not wired or s["supply_a"] is False) else min(1e9, was + n["gap"]); return n["back_s"]
    def night_words(self, now, s, bus):
        """While the home server rests for a night on battery, and while it starts again (`night_boot_s`), the forecast it told last goes on counting, for `night_keep_s` at most. Without a word of the power controller nothing is kept."""
        old = self.nvm.setdefault("told", {}); new = {}
        if bus.get(now, "server_rests") is True: self.nvm["rest_s"] = CFG["climate"]["night_boot_s"]
        elif self.nvm.get("rest_s", 0.0) > 0: self.nvm["rest_s"] -= self.nvm.get("gap", 0.0)
        rests = self.nvm.get("rest_s", 0.0) > 0
        for k in FORECAST:
            if k not in s: continue
            if s[k] is not None: old[k] = (s[k], now)
            elif rests and k in old and 0 <= now - old[k][1] < CFG["climate"]["night_keep_s"]: new[k] = old[k][0]
        return {**s, **new}
    def kept(self, now, s, bus):
        """Alarms that this controller remembers by itself, from its own wires and from the panel. A panel that goes silent clears nothing. Cleared only when the panel says there is none, the own wires are quiet and somebody has just pressed the reset."""
        own = {k for k in ALARMS if s[k] is True or (s[k] is None and k in self.nvm.get("em", []))}; told = bus.get(now, "emergency")
        if self.pressed(s["btn_alarm"], "btn_kept"): self.held["reset_t"] = now
        old = set(self.nvm.get("em", []))
        if told is not None and not told and not own and (now - self.held.get("reset_t", -1e9) < 30 or not old - {"person"}): old = set()
        self.nvm["em"] = sorted(old | own | set(told or ())); return set(self.nvm["em"])
    def pressed(self, now_down, key):
        """True only at the moment a button goes down, so a jammed button resets nothing."""
        was = self.held.get(key, True); self.held[key] = bool(now_down); return bool(now_down) and not was
    def tray_watch(self, now, s, em):
        """(some gas fan, more than one) without air for proven_s. A fan that comes and goes is caught, too: its bad seconds add up. Both stand until a person has pressed the reset while every fan blows. Climate controller and panel each look."""
        lost = 0 if em & {"smoke", "fire_out", "co", "batt_gas"} else sum(tray_dead(s).values()); n = self.nvm; need = CFG["gas_fans"]["proven_s"]; reset = self.pressed(s["btn_alarm"], "btn_tray") and not lost
        for k, on in (("tray_s", lost > 0), ("tray2_s", lost > 1)):
            was = self.held.get(k, False); self.held[k] = on; x = min(2 * need, n.get(k, 0.0) + n["gap"]) if on and was else n.get(k, 0.0) if on else max(0.0, n.get(k, 0.0) - n["gap"] / 10)
            n[k] = 0.0 if reset else x; n[k + "_off"] = not reset and (n.get(k + "_off", False) or x >= need)
        return lost, n["tray_s_off"], n["tray2_s_off"]
    def taps(self, now, s, supply, rest=()):
        """Which taps are open. A contact that says open for 30 s with no water moving is not believed until it has said shut.
        It is not judged while there is no water to move."""
        r = {}
        for z in ZONES:
            c, k = s[f"tap_{z}"], f"tap_{z}"
            if c is not True: self.nvm[k] = False
            if self.hold(k, now, c is True and supply and z not in rest and (s[f"flow_{z}"] or 0) < 0.1, 30): self.nvm[k] = True
            r[z] = c is True and not self.nvm.get(k, False)
        return r
    def idle_litres(self, now, flows, main, tap):
        """Litres that passed a meter while its taps were shut, slowly forgotten. Kept through a restart, so a pulsing leak or a rebooting controller cannot hide it.
        The first seconds after a tap shuts do not count, because meters lag. The pressure tank sits before the main meter, so its refilling is not seen here."""
        c = CFG["leak"]; dt = min(120.0, max(0.0, now - self.held.get("t", now))); self.held["t"] = now; box = self.nvm.setdefault("idle_l", {}); settle = max(c["settle_s"], 2 * dt)
        quiet = {z: self.hold(f"shut_{z}", now, not tap[z], settle) for z in ZONES}
        seen = {**{z: flows[z] if quiet[z] else None for z in ZONES}, "pipes": main if all(quiet.values()) and max(flows.values()) < c["idle_from_l_min"] else None}
        for k, f in seen.items(): box[k] = max(0.0, box.get(k, 0.0) + (f if f is not None and f >= c["idle_from_l_min"] else -c["idle_forget_l_min"]) * dt / 60)
        return next((k for k, v in box.items() if v > c["idle_l"]), None)
    def fill_words(self, now, s, was, alarms):
        """The hose fills the drinking tank: does water come, does the meter tell it, does the level rise? Judged minute by minute, by meter and level together, because either of them may be dead. A level that stands still although water comes is a stuck sensor or a leak: the inlet shuts and a person looks."""
        c = CFG["leak"]; n = self.nvm; lvl, flow = s["lvl_fresh"], s["flow_fill"]
        if not was: n.pop("fill", None)
        else:
            t, start, low, litres, came = n.get("fill", (0.0, lvl, lvl, 0.0, False)); t += n["gap"]; litres += max(0.0, (flow or 0.0) - (s["flow_main"] or 0.0)) * n["gap"] / 60; came = came or flow is not None and flow > c["idle_from_l_min"]
            rise = None if None in (lvl, start) else lvl - start
            drawn = n.get("fill_drawn", 0.0) * (t > n["gap"]) + (s["flow_main"] or 0.0) * n["gap"] / 60; n["fill_drawn"] = drawn
            if t >= (c["hose_s"] if came or lvl is None else c["hose_blind_s"]):      # nothing metered: a dead meter or no hose, so the level gets its time to judge
                step = None if None in (lvl, low) else lvl - low + drawn / TANKS["fresh"]
                if came: n["fill_blind"] = False
                elif step is not None and step >= c["fill_step"]: n["fill_blind"] = True      # it rises and the meter shows nothing
                elif step is not None or flow is not None: n["no_hose"] = c["hose_again_s"]
                t, low, came = 0.0, lvl, False; n["fill_drawn"] = 0.0
            if rise is not None and litres > c["fill_judge_l"] and rise < c["fill_share"] * litres / TANKS["fresh"]: n["fill_odd"] = True; n["no_hose"] = c["hose_again_s"]
            elif rise is not None and litres > c["fill_judge_l"]: n["fill_odd"] = False; start, litres = lvl, 0.0
            n["fill"] = (t, start, low, litres, came)
        if n.get("fill_odd"): alarms.append("the drinking tank was filled and its level stood still: its sensor is stuck or the tank leaks. Shut the hose, look under the tank")
        if self.hold("fill_wire", now, flow is None, c["supply_s"]): alarms.append("the meter of the city water is broken: have it looked at")
        elif n.get("fill_blind"): alarms.append("the meter of the city water shows nothing while the tank fills: have it looked at")
    def leak_signs(self, now, s, tap, limit, wait, rinse=False):
        """What the meters and tap contacts say about a leak, in words, or None. The water controller and the panel each run this on their own readings.
        `rinse`: filling or rinsing by the buttons. That water leaves through the by-pass behind the main meter and passes no zone meter, so for these minutes only the zones and the ten minutes without a break are judged. Floor strips and tapes watch on."""
        c = CFG["leak"]; f = {z: s[f"flow_{z}"] or 0 for z in ZONES}; tot = max(s["flow_main"] or 0, sum(f.values())); main = sum(f.values()) if rinse else s["flow_main"] or 0; both = sum(f.values()); idle = not any(tap.values()); why = None
        if self.pressed(s["btn_long"], "btn_long"): self.held["long_t"] = now                    # filling or cleaning: a person allows long draws for half an hour
        long_ok = now - self.held.get("long_t", -1e9) < c["long_ok_s"]
        for z in ZONES:
            if self.hold(z, now, not tap[z] and f[z] >= limit, wait): why = why or f"flow with taps shut: {z}"
            run = self.hold(f"long_{z}", now, f[z] >= c["flow_l_min"], c["draw_s"][z]); step = min(120.0, max(0.0, now - self.held.get(f"d_{z}", now))); self.held[f"d_{z}"] = now
            self.held[f"l_{z}"] = self.held.get(f"l_{z}", 0.0) + f[z] * step / 60 if f[z] >= c["flow_l_min"] else 0.0
            over = bool((run or self.held[f"l_{z}"] > c["draw_l"]) and not long_ok); self.held["over"] = {**self.held.get("over", {}), z: over}
            self.held["soon"] = {**self.held.get("soon", {}), z: not long_ok and (self.hold(f"soon_{z}", now, f[z] >= c["flow_l_min"], c["draw_warn"] * c["draw_s"][z]) or self.held[f"l_{z}"] > c["draw_warn"] * c["draw_l"])}
        if self.hold("main", now, idle and main >= limit, wait): why = why or "flow with all taps shut"
        slow = self.idle_litres(now, f, main, tap)
        if slow: why = why or f"water passed with taps shut: {slow}"
        if self.hold("gap", now, s["flow_main"] is not None and all(s[f"flow_{z}"] is not None for z in ZONES) and main - both > max(c["mismatch_l_min"], c["mismatch_share"] * main), c["mismatch_s"]): why = why or "water lost between the meters"
        if self.hold("long", now, tot >= c["flow_l_min"], c["long_draw_s"]) and not long_ok: why = why or "water ran for 10 minutes without a break"
        return why
    def rinse_time(self, now, told):
        """True while a filling or rinse runs, for `rinse_s` at most: a relay that sticks must not blind the look for leaks."""
        n = self.nvm; n["rinse_run"] = min(2 * CFG["leak"]["rinse_s"], n.get("rinse_run", 0.0) + n["gap"]) if told else 0.0 if self.hold("rinse_out", now, True, CFG["leak"]["rinse_out_s"]) else n.get("rinse_run", 0.0)      # a wire that blinks begins no new ten minutes, a relay that has let go does
        if told: self.hold("rinse_out", now, False, 1)
        return bool(told) and n["rinse_run"] <= CFG["leak"]["rinse_s"]
    def night(self, now, s):
        """People may be asleep: the diesel heater stays off. The timer relay and the bed switch come in on one contact; the own clock backs them up. A broken wire counts as night."""
        a, b = CFG["climate"]["night_hours"]; h = now / 3600 % 24
        return s["night"] is not False or (s["house_empty"] is not True and (h >= a or h < b))
    def co_low(self, now, s):
        """What the two low-level carbon monoxide meters say: (stop the heater and wake people, warn). A second look: the meters' own relays need no software."""
        c = CFG["climate"]; stop = warn = False; dt = min(600.0, max(0.0, now - self.held.get("co_t", now))); self.held["co_t"] = now; box = self.nvm.setdefault("co_8h", {})
        for k in ("co_low_rooms", "co_low_bed"):
            v = s[k]; warn = warn or v is None or v >= c["co_warn_ppm"]; v = v or 0.0
            q = [x for x in box.get(k, []) if now - 28800 < x[0] <= now]                                                 # quarters of an hour: [start, ppm seconds]
            if not q or now - q[-1][0] >= 900: q.append([now, 0.0])
            q[-1][1] += v * dt; box[k] = q
            stop = stop or self.hold(k, now, v >= c["co_hour_ppm"], 3600) or self.hold(k + "f", now, v >= c["co_fast_ppm"], 30) or (v >= c["co_warn_ppm"] and sum(x[1] for x in q) >= c["co_8h_ppm"] * 28800)
        return stop, warn
    def alive(self, s):
        """The wind only while its pulse is alive: a signal that stands still at "calm" counts as a broken meter."""
        s = s if s["wind_age_s"] is not None and s["wind_age_s"] <= CFG["ready"]["fresh_s"] else {**s, "wind": None}
        return s if s["forecast_gust_age_s"] is not None and s["forecast_gust_age_s"] <= CFG["climate"]["gust_pulse_s"] else {**s, "forecast_gust": None}      # the same for the gust that the home server tells: its last word would stand for ever
    def wind_now(self, now, s, asleep, here=True, road=False, em=()):
        """Strong wind at the house, whatever the forecast said. The climate controller and the panel each look by themselves, day and night, also while nobody is here; `here`: somebody has to be told.
        A gust stands until the meter has been seen calm for clear_s, added up in seconds with a living meter: a meter that dies after the gust ends nothing, and no restart does.
        A jammed meter reads 0 with a living pulse. So calm counts only while the meter has turned within the last `turn_s` since the gust, and, when the fresh forecast is strong, has reached half of it. Air may truly stand still, so after half an hour without a gust a person at the house may end the alarm with the reset, but only while no fresh forecast calls for strong wind, and with a press of its own: one that also answers smoke or another alarm of the last minutes does not count.
        `road`: the knob is at Travel. While the wheels turn there, the meter reads the drive, and that is no wind. A gust from before a drive belongs to another place."""
        if em or s["heat_stop"] is True or any(tray_dead(s).values()) or self.nvm.get("tray_s_off") or self.nvm.get("tray2_s_off") or self.nvm.get("slow_ask") or True in (s["frame_live"], s["frame_live_2"]): self.held["other_alarm"] = now      # everything else that asks for this press
        w = CFG["climate"]["wind"]; tied = (s["straps_on"] or 0) >= 6; n = self.nvm; v = s["wind"]; lim = w["leave" if tied else "leave_no_straps"]; R = CFG["ready"]; fc, age = s["forecast_wind"], s["forecast_wind_age_h"]; dead = v is None; gap = n["gap"]; reset = self.pressed(s["btn_alarm"], "btn_wind") and now - self.held.get("other_alarm", -1e9) > w["own_press_s"]; self.held["wind_press"] = reset
        if road and (s["km_h"] is None or s["km_h"] > CFG["travel"]["move_km_h"]): self.held["rolled"] = now
        n["rolled_s"] = 0.0 if not road else n.get("rolled_s", 0.0) + gap * ((s["km_h"] or 0) > CFG["travel"]["move_km_h"])
        if n["rolled_s"] >= w["other_place_s"]: n.pop("gust", None); n.pop("coming", None)
        if road and 0 <= now - self.held.get("rolled", -1e9) < w["roll_out_s"]: v = None
        strong = fc is not None and age is not None and 0 <= age <= R["forecast_h"] and w["leave_no_straps"] <= fc
        before = self.held.get("wind_seen", False); self.held["wind_seen"] = v is not None; believed = True
        if v is not None and v >= lim: n["gust"] = {"calm": 0.0, "quiet": 0.0, "still": 1e6, "low": 1e6}
        elif "gust" in n:
            g = n["gust"]; g["still"] = 0.0 if v is not None and v >= R["turns_m_s"] else g["still"] + gap; g["low"] = 0.0 if strong and v is not None and v >= R["meter_low_share"] * fc else g["low"] + gap
            believed = v is not None and g["still"] <= w["turn_s"] and (not strong or g["low"] <= w["turn_s"])
            if v is not None and before: g["quiet"] += gap; g["calm"] += gap * believed
            if g["calm"] >= w["clear_s"] or g["quiet"] >= w["clear_s"] and reset and v is not None and not strong and max(self.forecast(s)[0] or 0.0, n.get("coming", (0.0,))[0]) < w["leave_no_straps"]: del n["gust"]
        blind = self.hold("wind_blind", now, dead and asleep, CFG["climate"]["wind_blind_s"])
        if not here: return []
        if "gust" in n: return ["STRONG WIND" + (", WAKE UP" if asleep else "") + ": everybody leaves now by a door, before it gets stronger. The bed windows may not open, and nobody climbs a ladder in this wind" + (". The wind meter has gone silent since, so this alarm stands until it works again" if dead else "" if believed else ". The meter stands still or shows far less than the forecast: it may be jammed. Only when it has truly been calm outside for half an hour does a person end this alarm with the reset, pressed while no other alarm waits for it" + (", and only once the forecast has dropped" if max(self.forecast(s)[0] or 0.0, n.get("coming", (0.0,))[0]) >= w["leave_no_straps"] else ""))]
        return ["THE WIND METER IS DEAD AND STRONG WIND COULD COME UNSEEN, WAKE UP: everybody leaves now by a door and sleeps elsewhere until the meter works"] if blind else []
    def forecast(self, s):
        """The highest gust that anybody tells of now: the home server's, and the typed one of the hour while it is fresh. A number too high to be true counts as strong, a negative one as no word."""
        fc, age = s["forecast_wind"], s["forecast_wind_age_h"]; typed = fc if age is not None and 0 <= age <= CFG["ready"]["forecast_h"] else None
        return max((min(v, 90.0) for v in (gust_told(s), typed) if v is not None and v >= 0), default=None), typed
    def wind_coming(self, now, s, asleep, live=False):
        """The forecast alone (SAF-17): a word over `night`, again from `anchors` without all six straps, and everybody out from `out_by`, so that nobody is inside when it comes. Climate controller and panel each look, after `wind_now`.
        A call to leave stands until the forecast is under `anchors` and a person at the house has said so, by typing the newer forecast or with a press of the reset of its own; otherwise for a day after the last strong word. So neither a home server that falls silent nor one that suddenly says "calm" ends it alone. A forecast from before a drive belongs to another place.
        `live`: only wind that is measured, fire or gas outweighs a live frame."""
        w = CFG["climate"]["wind"]; n = self.nvm; told, typed = self.forecast(s); top, t = n.get("coming", (0.0, 0.0)); t += n["gap"]; called = top >= w["out_by"]
        h = s["forecast_wind_age_h"]; fc, age = n.get("typed", (None, 1e9))
        if typed is not None: n["typed"] = (typed, h); n["typed_new"] = n.get("typed_new", False) or h < age - 0.02 or h < 0.05 and typed != fc      # somebody has typed: the age starts anew. A number that changes alone, or a wire that was gone for a moment, proves nothing
        newer = typed is not None and n.get("typed_new", False); by_hand = newer or self.held.get("wind_press", False) and s["forecast_gust"] is not None
        if told is not None and (told >= min(top, w["out_by"]) or not called and (newer or s["forecast_gust"] is not None) or told < w["anchors"] and by_hand): top, t = told, 0.0; n["typed_new"] = False
        if t > w["forecast_keep_s"]: top, t = told or 0.0, 0.0
        n["coming"] = (top, t); tied = (s["straps_on"] or 0) >= 6
        if top <= w["night"]: return []
        if live: return [f"gusts of {top:.0f} m/s are forecast beside a live frame: call the site's operator now, the frame has to be dead before the wind comes"]
        if top >= w["out_by"]: return [f"STRONG WIND IS COMING, gusts of {top:.0f} m/s are forecast" + (", WAKE UP" if asleep else "") + ": everybody leaves now, before it is here. The straps stay on" + ("" if told is not None and told >= w["anchors"] else ". Once a new forecast says less, type it in or press the reset")]
        if top >= w["anchors"] and not tied: return [f"gusts of {top:.0f} m/s are forecast and a strap is missing: put on all six now, while it is calm. If that fails, everybody leaves before the wind comes"]
        return [f"gusts of {top:.0f} m/s are forecast: look at all six straps now, while it is calm. Nobody sleeps here tonight"]
    def above_hot(self, now, s, x, ok=True):
        """A cell over "leave today" at this moment, at an hour when somebody may sleep above it: then "today" means now."""
        a, b = CFG["power"]["sleep_above_h"]; hot = x is not None and CFG["power"]["cell_leave_today_c"] <= x < 200 or ok is False
        return hot and (bool(self.nvm.get("hour_unknown")) or self.night(now, s) or not b <= now / 3600 % 24 < a)
    def too_hot(self, half, x):
        """The hottest cell has passed "leave today". It stays so until the battery is clearly cooler, so that the words and the charger do not flicker. Power controller and panel each look."""
        c = CFG["power"]; k = f"hot_{half}"
        if x is not None and -40 < x < 200: self.nvm[k] = x >= (c["cell_cool_c"] if self.nvm.get(k) else c["cell_leave_today_c"])
        return self.nvm.get(k, False)
    def tank_book(self, now, s, away):
        """The drinking tank itself cannot be shut off, only drained by a person: compare its level with what the meters let through. True when it seems to leak. The water controller and the panel each keep the book."""
        c = CFG["leak"]; lvl = s["lvl_fresh"]; dt = min(120.0, max(0.0, now - self.held.get("t2", now))); self.held["t2"] = now
        if lvl is None or away: self.nvm.pop("book", None); self.nvm["tank_leak"] = False; return False
        ref, used = self.nvm.get("book", (lvl, 0.0)); used += (s["flow_main"] or 0) * dt / 60      # what the hose brings stays out of this book: a dead fill meter or a stuck level would look like a leak. A tank that leaks while it is filled shows when its level falls, by `fill_words`, or as soon as the hose is off
        if lvl > ref - used / TANKS["fresh"]: ref, used = lvl, 0.0
        self.nvm["book"] = (ref, used)
        if ref - lvl - used / TANKS["fresh"] > c["tank_drop"] + c["tank_meter_share"] * max(0.0, used) / TANKS["fresh"]: self.nvm["tank_leak"] = True
        return self.nvm.get("tank_leak", False)
    def hold(self, key, now, cond, need): return self.held.setdefault(key, Held())(now, cond, need)
    def mode(self, now, bus):
        """The panel's mode. If the panel goes quiet, keep the last one, also through a restart."""
        m = bus.get(now, "mode")
        if m in CFG["modes"]: self.nvm["mode"] = m
        return self.nvm.get("mode", "START")               # never told: heat and air on, water and dosing off


# three levels. Danger: loud, cannot be silenced. Everything else: a chirp until a person presses "seen", then a lamp. Information: a lamp only
DANGER = ("GET OUT", "WAKE UP", "CARBON MONOXIDE", "COOLING LOST", "EVERYONE LEAVE", "NO HEAT", "NO FRESH AIR", "HEATING IS OFF", "ONE ROOM IS OVER", "AIR IS USED UP", "THE DRINKING TANK", "IS TOO WARM", "LEAVE TODAY", "STRONG WIND", "THE FRAME IS LIVE", "THE HOB IS LIVE", "freezing and battery low", "NOTHING HEATS")
INFORM = ("alarm test: ", "strict saver chosen", "backup heater on", "the garden's water is low", "is not believed", "no forecast for tonight", "nobody sleeps here on battery", "home server and dish rest", "button for seen warnings")
def level(alarm): return 3 if any(k in alarm for k in DANGER) else 1 if any(k in alarm for k in INFORM) else 2
def loud(alarms): return any(level(a) == 3 for a in alarms)      # each controller has its own contact to the sounder, so that one lying panel cannot keep danger quiet


class Power(Controller):
    name = "PWR"
    def believed(self, h, s, dt):
        """The level of one half that people are woken by. While its two meters agree the lower one counts, and from there the energy that comes and goes is counted along. When they differ or fall silent, the meter counts that stands near this sum, so that one stuck meter neither hides an empty half nor sends people out of a full house. After `count_s` without agreement the lower one counts again."""
        c = CFG["power"]; n = self.nvm; v = [x for x in (s[f"soc_bms_{h}"], s[f"soc_shunt_{h}"]) if x is not None and 0 <= x <= 1]; fine = (s[f"volts_{h}"] or 0) > c["volts_fine"]; est, age = n.get(f"count_{h}", (None, 0.0))
        if len(v) == 2 and max(v) - min(v) <= c["soc_disagree"]: n[f"count_{h}"] = (min(v), 0.0); return min(v)
        if est is not None:
            load, cap = s[f"load_w_{h}"], s[f"cap_kwh_{h}"] or 0.4 * PARAMS["power"]["battery_nominal"]["value"]
            if load is not None: est = min(1.0, max(0.0, est + ((s[f"charge_w_{h}"] or 0) - load) * dt / 3.6e6 / cap))
            age += dt * (1 if load is not None else 4); n[f"count_{h}"] = (est, age) if age < c["count_s"] else (None, 0.0)
            near = [x for x in v if abs(x - est) <= c["soc_disagree"]]
            if fine and (near or load is not None or not v): return min(near) if near else est      # without watts the count stands still: then the meter that still speaks counts
            return min(v + [est])
        real = [x for x in v if x >= c["night_out"]] if fine else v      # with this voltage no half is nearly empty: a meter that says so is broken
        return min(real) if real else c["night_wake"] if fine else 0.0
    def at_post(self, h, level, s, dt):
        """Whether one half falls at the post: looked at over an hour, because the climate units come and go. Kept through a restart and a short blink of the post."""
        c = CFG["power"]; book = self.nvm.setdefault("post", {}); p = book.get(h)
        if s["shore_ok"] is not True:
            if p and p.get("out", 0.0) + dt > c["post_blink_s"]: del book[h]
            elif p: p["out"] = p.get("out", 0.0) + dt
            return
        if dt > c["post_blink_s"]: book.pop(h, None); p = None      # after a long silence the old levels say nothing about this hour
        net = (s[f"charge_w_{h}"] or 0) - (s[f"load_w_{h}"] if s[f"load_w_{h}"] is not None else 0)
        if not p: p = book[h] = {"s": 0.0, "at": 0.0, "last": [level], "w": net, "lose": False, "low": level}
        p["out"] = 0.0; p["s"] += dt; p["w"] += (net - p["w"]) * min(1.0, dt / 300)
        if p["s"] - p["at"] >= c["post_look_s"]: p["at"] = p["s"]; p["last"] = (p["last"] + [level])[-13:]
        fell = max(p["last"]) - level; hour = len(p["last"]) >= 13
        if p["lose"]:
            p["low"] = min(p["low"], level)
            if level > p["low"] + c["post_rise"] or hour and fell <= c["post_flat"]: p["lose"] = False; p["last"] = [level]
        elif p["s"] >= c["post_grace_s"] and fell > c["post_fell"]: p["lose"] = True; p["low"] = level; p["last"] = [level]
    def step(self, now, s, bus):
        self.clock(now); seen = self.pressed(s["btn_seen"], "btn_waking"); back = self.back_for(s, False)
        c = CFG["power"]; alarms = []; mode = self.mode(now, bus); stage, left, frost, use, hours = {}, {}, {}, {}, {}; dt = min(600.0, max(0.0, now - self.nvm.get("t", now))); self.nvm["t"] = now
        for h in "ab":                                     # the two battery halves run apart, and each sheds by its own level
            two = [v for v in (s[f"soc_bms_{h}"], s[f"soc_shunt_{h}"]) if v is not None and 0 <= v <= 1]; st = self.nvm.get(f"stage_{h}", 0); H = h.upper()
            if not two: st = max(st, 2); alarms.append(f"battery {H} level unknown")
            else:
                soc = min(two)                             # the pessimist wins
                if len(two) < 2 or max(two) - soc > c["soc_disagree"]: alarms.append(f"battery {H} level sensors disagree")
                if soc < c["normal_floor"]: alarms.append(f"battery {H} low: plug in or start the truck")
                down = sum(soc <= x for x in c["shed"]); up = sum(soc <= x + (c["release_post"] if s["shore_ok"] is True else c["release"]) for x in c["shed"]); st = max(down, min(st, up))
                if (len(two) < 2 or max(two) - soc > c["soc_disagree"]) and (s[f"volts_{h}"] or 0) > c["volts_fine"]: st = min(st, 2)      # one false reading must not take the heating away
            stage[h] = self.nvm[f"stage_{h}"] = st
            amps = s[f"frost_amps_{h}"]; frost[h] = amps is None or amps > 0.5
            # how long will it last? Uses the capacity the shunt has measured, so an aged battery is treated as one
            cap = s[f"cap_kwh_{h}"] or 0.4 * PARAMS["power"]["battery_nominal"]["value"]; u = self.nvm.get(f"use_{h}", 150.0); load = s[f"load_w_{h}"]
            u += ((load if load is not None else u) - (s[f"charge_w_{h}"] or 0) - u) * min(1.0, dt / 172800); use[h] = self.nvm[f"use_{h}"] = u
            left[h] = max(0.0, (min(two) if two else 0.3) - c["normal_floor"]) * cap; hours[h] = left[h] * 1000 / u if u > 20 else 999.0
        # frost warmers on a low battery eat it in hours: say so early, then give up the refrigerator, which hangs on half B
        if any(frost[h] and stage[h] >= 3 for h in "ab"): alarms.append("freezing and battery low: get outside power within hours, or leave. People first, the water comes second")
        fridge = not (stage["b"] >= 4 and frost["b"])
        if not fridge: alarms.append("refrigerator switched off to keep pipes and air going")
        t = [v for v in (s["batt_t_own"], s["batt_t_ours"]) if v is not None and -40 < v < 100]
        if len(t) < 2: alarms.append("battery thermometer broken")
        charge = bool(t) and min(t) > c["charge_min_t"] and max(t) < c["charge_max_t"]          # the worse one counts, hot and cold. May only hold charging back; the plain thermostats and the battery itself decide without software
        if not charge: alarms.append("NOT CHARGING: battery too cold or too hot")
        for h in "ab":      # the hottest cell counts, never the average. A battery that does not tell it counts as unknown, not as fine
            x = s[f"cell_max_{h}"]; H = h.upper()
            if s[f"cell_ok_{h}"] is False: charge = False      # the maker's contact, whatever the thermometer says
            if x is None or not -40 < x < 200: x = None; alarms.append(f"battery {H} does not tell its hottest cell: unknown, do not sleep here")
            if x is not None and x >= c["cell_out_c"]: charge = False; alarms.append(f"BATTERY {H} IS OVER {c['cell_out_c']} C, GET OUT: everybody leaves now")
            elif True not in (s["frame_live"], s["frame_live_2"]) and self.above_hot(now, s, x, s[f"cell_ok_{h}"]) and bus.get(now, "alarms") is None and mode != "TRAVEL" and bus.get(now, "gone") is not True: charge = False; self.too_hot(h, x); alarms.append(f"BATTERY {H} IS OVER {c['cell_leave_today_c']} C AND PEOPLE MAY SLEEP ABOVE IT, WAKE UP, GET OUT: everybody leaves now")      # the panel, which looks at the pack and the hour, is silent
            elif self.too_hot(h, x): charge = False; alarms.append(f"BATTERY {H} IS OVER {c['cell_leave_today_c']} C: LEAVE TODAY, before it cuts fans and cooling. It is not charged any more")
            elif s[f"cell_ok_{h}"] is False and bus.get(now, "alarms") is None: charge = False; alarms.append(f"BATTERY {H} IS OVER {c['cell_leave_today_c']} C by the maker's contact: LEAVE TODAY, before it cuts fans and cooling")
            elif x is not None and x >= c["cell_warn_c"]: alarms.append(f"BATTERY {H} IS TOO WARM, over {c['cell_warn_c']} C: shade it, use less power")
        # strict saver, the last step of Energy saver: starts when a half could only just finish the 72 hours in it, or when a person chooses it
        saver = mode == "SAVER"; full = all((s[f"soc_shunt_{h}"] or 0) > .9 for h in "ab")
        t0 = self.nvm["saver_t0"] = self.nvm.get("saver_t0", now) if saver and not full else now
        days = max(1.0, (c["floor_hours"] * 3600 - (now - t0)) / 86400); need = lambda h: (c["strict_need_kwh"][h] * c["strict_margin"] + (s[f"frost_amps_{h}"] or 0) * 48 * 24 / 1000) * days
        short = saver and not s["shore_ok"] and any(left[h] < need(h) * (1.2 if self.nvm.get("strict") else 1.0) for h in "ab")
        strict = bool(s["btn_strict"] or short or max(stage.values()) >= 3); self.nvm["strict"] = strict
        if strict: alarms.append(("strict saver chosen" if s["btn_strict"] else "STRICT SAVER STARTED") + ": no hot water or drying; cooling only above 27 C; one simple hot meal a day; internet 18 to 20 h; warmth from the room unit" + (", or by hand from the diesel heater" if CFG["climate"]["diesel_fitted"] else ""))
        h = min(hours, key=hours.get)
        if self.hold("soon", now, hours[h] < c["warn_hours"], 10800): alarms.append(f"battery {h.upper()}: outside power needed within " + ("12 hours" if hours[h] < 12 else "a day and a half"))
        # a hot day without enough in the battery for cooling: say so while there is time to go. It counts the load that is coming, not the load of a cool morning
        to = bus.get(now, "t_out"); hot_t = self.nvm.get("hot_t"); sun = s["charge_w_a"] or 0; hr = now / 3600 % 24
        day = self.nvm.get("sun_day", 0.0); day += (sun - day) * min(1.0, dt / 86400); soon = self.nvm.get("sun_hour", sun); soon += (sun - soon) * min(1.0, dt / 3600); self.nvm.update(sun_day=day, sun_hour=soon)
        if to is not None and to > c["hot_day_c"]: hot_t = self.nvm["hot_t"] = now
        above = max(0.0, (min(s[k] if s[k] is not None else .3 for k in ("soc_bms_a", "soc_shunt_a")) - c["shed"][3]) * (s["cap_kwh_a"] or 12)) * 1000
        a, b = c["hot_hours"]; ahead = b - max(a, hr) if hr < b else b - a; light = min(1.0, max(0.0, (19 - max(7, hr)) / 12)) if hr < b else 1.0
        come = day * 24 * light if not 10 <= hr < 16 else min(day * 24 * light, soon * (19 - hr) * .8)      # by day the sun of the last hour has the last word
        load = s["load_w_a"] if s["load_w_a"] is not None else c["hot_load_w"]
        # a cold night on battery: wake people while there is still time to go. Either half counts, by the level that its meters and the counted energy agree on
        level = {h: self.believed(h, s, dt) for h in "ab"}; low = min(level.values())
        cold_t = bus.get(now, "t_cold"); shore = s["shore_ok"] is True; mark = c["night_wake_shore"] if shore else c["night_wake"]
        for h in "ab": self.at_post(h, level[h], s, dt)
        risk = mode != "TRAVEL" and bus.get(now, "gone") is not True and (self.night(now, s) or self.nvm.get("waking") is True) and (cold_t is None or cold_t < c["night_cold_c"])      # only the knob itself says that nobody is here, never the server or one wire
        # on battery 40% wakes people. At a post a half that has fallen within the hour does, and at 40% every half that does not rise. Each half by itself; from 20% down everybody leaves all the same
        post = self.nvm.get("post", {}); lose = {h: shore and post.get(h, {}).get("lose", False) for h in "ab"}; rise = {h: shore and (post.get(h, {}).get("w", 0.0) >= 0 or level[h] > post.get(h, {}).get("last", [9])[0] + .005) for h in "ab"}; was = self.nvm.get("night_step", 0)
        thin = any(level[h] <= c["night_wake"] + (c["release"] if was else 0) and not rise[h] for h in "ab"); falls = any(level[h] <= mark and lose[h] for h in "ab"); step = 0 if not risk else 2 if low <= c["night_out"] else 1 if thin or falls else 0
        # right after showers and lamps many healthy evenings stand low: until 23 h a word without the siren, unless a half stands lower at half past ten than at ten (climate, SAF-06)
        if hr < 22 or hr >= 23: self.nvm.pop("ten", None)
        else: self.nvm.setdefault("ten", dict(level))
        quiet = step == 1 and not thin and was == 0 and 22 <= hr < 23 and not (hr >= 22.5 and any(level[h] < self.nvm["ten"][h] - c["post_flat"] for h in "ab"))
        if quiet: step = 0; alarms.append("WAIT WITH SLEEPING: a battery half has fallen within the hour although shore power is there. Turn off what you can. The siren sounds from half past ten on if it goes on falling")
        self.nvm["night_step"] = step; self.nvm["waking"] = bool(step) and (self.night(now, s) or not seen)      # goes on after 7 h, until its cause ends or somebody who is up presses "seen"
        # shore power that goes while people sleep on it: the night was planned with it
        if shore: self.nvm["on_post"] = min(1e6, self.nvm.get("on_post", 0.0) + dt); self.nvm["cut"] = 0.0
        elif self.nvm.get("on_post", 0.0) >= c["post_grace_s"]: self.nvm["cut"] = self.nvm.get("cut", 0.0) + dt
        if self.nvm.get("cut", 0.0) > c["post_blink_s"] and (seen or not risk): self.nvm["on_post"] = self.nvm["cut"] = 0.0
        gone_now = risk and True not in (s["frame_live"], s["frame_live_2"]) and self.nvm.get("cut", 0.0) > c["post_blink_s"] and low < CFG["climate"]["bedtime_full_battery"]
        if shore and low <= c["night_wake"] and not step and not all(rise.values()): alarms.append("the post gives less than the house uses: turn off what you can, or look for another post")
        pack = [v for v in (s["batt_t_own"], s["batt_t_ours"]) if v is not None and -40 < v < 100]; told = bus.get(now, "low_told"); room = bus.get(now, "t_room")
        cold_now = to < c["night_cold_c"] if to is not None else told < c["night_cold_c"] if told is not None else not (len(pack) == 2 and min(pack) >= c["pack_warm_c"])      # nobody tells how cold it is outdoors: then it counts as cold, unless both thermometers of the pack are so warm that no frost can stand outside. A warm room alone only proves that the heating still runs
        if step: alarms.append("BATTERY NEARLY EMPTY, WAKE UP, everybody leaves now: the heat is about to end" if step == 2 else ("THE POST GIVES LESS THAN THE HOUSE USES, WAKE UP: turn off what you can, or pack and leave." if shore else "HEAT WILL NOT LAST UNTIL MORNING, WAKE UP: plug in, or pack and leave.") + "")
        elif mode != "TRAVEL" and bus.get(now, "gone") is not True and not shore and low <= c["night_wake"] and cold_now: alarms.append("HEAT WILL NOT LAST, EVERYONE LEAVE NOW: a battery half is at 40% or less and it is cold outside")      # awake as well (SAF-22, card 4): the last units run for an hour from here
        elif gone_now: alarms.append("SHORE POWER IS GONE, WAKE UP: look at the plug and the post from the door. If it stays away, pack and leave while the battery still heats")
        too_hot = hot_t is not None and now - hot_t < 86400 and not s["shore_ok"] and (above + come < c["hot_load_w"] * ahead or above < c["hot_warn_now_h"] * max(load - soon, 0))
        if too_hot: alarms.append("NOT ENOUGH POWER TO COOL THE HOUSE FOR ANOTHER HOT DAY: get outside power, or leave with your pets before the heat")
        a, b = c["strict_net_hours"]; net = stage["a"] < 4 and (not strict or a <= now / 3600 % 24 < b)
        hot = s["heater_full"] is True and bus.get(now, "hot_stuck") is not True and not strict and stage["a"] < 3 and not bus.get(now, "hp_hard", False) and not (self.night(now, s) and s["shore_ok"] is not True) and back >= c["starts_s"]["heater"]      # on battery it waits while people sleep; second to the wired night lock. After a blackout it is the last big machine to start
        em = self.kept(now, s, bus)      # its own memory of every alarm
        if "batt_gas" in em: stage_ok, hot, charge = False, False, False
        else: stage_ok = True
        if s["batt_wet_a"] is True or s["batt_wet_b"] is True: charge = False
        cool = (bus.get(now, "t_room") or 0) > c["strict_cool_above"]
        # germs in the hot water (SAF-12): after two hours below 55 C the lamp at the shower stays dark until the tank has had an hour at 60 C without a break. Not knowing counts as not clean
        th = s["hot_tank_t"]
        heat, idle, clean = self.held.get("hot_tank", (0.0, 0.0, False)) if dt < 600 else (0.0, 0.0, False)      # forgotten at every start and after any gap: nobody knows how cold the tank was
        well = th is not None and th < 90; heat = heat + dt if well and th >= c["hot_tank_c"] else 0.0; idle = 0.0 if well and th >= c["hot_tank_cool_c"] else idle + dt
        clean = clean and idle < c["hot_tank_idle_s"] or heat >= c["hot_tank_heat_s"]; self.held["hot_tank"] = (heat, idle, clean); clean = clean and th is not None
        hob = not (s["unit_on_b"] is not False and s["ac_on"] is not False)                     # room unit moved to half B: with the hob its inverter would be overloaded
        hob = hob and not sum(tray_dead(s).values())          # no hob without air at every gas fan; second to the relay
        hob = hob and not em & set(ALARMS)                    # second to the hob's own relay, which drops out by itself
        # the hob sits behind two contactors, its own (line 475) and one that it shares with the cooker socket (line 476). A welded one shows only while the other is open or the wish is taken back, so once a day the wish pauses for half a minute (DEC-068)
        # The hob itself starts and ends with its own button, timers and alarms (lines 505, 530 to 535, DEC-069): "hob_ok" is the wish for the cooker socket, and it moves a running hob no more
        own, shared, may = s["hob_on"], s["hob_shared"], s["hob_may"]; ask = s["hob_ask1"], s["hob_ask2"]; asked = self.held.get("hob_asked", True)
        hob = hob and not (own is False and c["hob_test_h"] * 3600 <= now % 86400 < c["hob_test_h"] * 3600 + c["hob_test_s"])
        if self.hold("hob_weld", now, shared is True and own is False and not asked, c["hob_weld_s"]): self.nvm["hob_weld"] = True
        elif shared is False: self.nvm["hob_weld"] = False
        own_weld = self.hold("hob_own", now, own is True and (shared is False or may is False), c["hob_weld_s"]); two = self.nvm.get("hob_weld", False) or own_weld and shared is not False; hob = hob and not two and not own_weld      # its relay out and the contactor still in is a weld as well: with both welded nothing else shows it, because the daily pause waits for the hob to be off
        out = em - {"person"}      # while people leave there is one advice only: nobody goes to a breaker
        if own_weld and two and out: alarms.append("THE HOB IS LIVE: tell the fire service")
        elif own_weld and out: alarms.append("hob contactor welded")
        elif own_weld and two: alarms.append("THE HOB IS LIVE AND CANNOT SWITCH OFF: both its contactors are welded. Switch off its breaker now, and keep the room clear of it until an electrician has mended it")
        elif own_weld: alarms.append("hob contactor welded: hob and cooker socket stay dead until an electrician has mended it. Both climate units run on")
        elif two: alarms.append("shared hob contactor welded: cook only after an electrician has mended it, one contactor alone holds the hob now")
        if self.hold("hob_may", now, may is True and (bool(em & {"batt_gas", "refr_rooms", "refr_garden"}) or own is True and shared is False), c["hob_weld_s"]): self.nvm["hob_may_stuck"] = True
        elif may is False: self.nvm["hob_may_stuck"] = False
        if self.nvm.get("hob_may_stuck"): alarms.append("the relay that asks for a new press at the hob is stuck: after an alarm press END at the hob before anybody resets")
        if self.hold("hob_wires", now, None in (own, shared, may, s["hob_pause"], s["hob_button"], *ask), c["hob_wire_s"]): alarms.append("a contact of the hob's contactors is silent, a wire is broken: a welded one would stay unseen")
        self.held["hob_asked"] = hob
        # the two requests of the hob keep both climate units off (lines 490, 491): one alone is a stuck contact, both without a hob is a contactor that holds it back
        if self.hold("hob_ask_one", now, True in ask and False in ask, c["hob_weld_s"]): alarms.append("a START contact of the hob is stuck, and one climate unit stays off for it: press END at the hob. If that changes nothing, have it looked at")
        elif self.hold("hob_ask_both", now, ask == (True, True) and own is False, c["hob_wait_s"]): alarms.append("the hob was asked for and stays off, and both climate units wait for it: press END at the hob")
        # both pause timers hold the climate units off while the hob is hot (line 481), and its START button starts something only after it has been let go (line 482)
        if self.hold("hob_pause", now, own is True and shared is True and s["hob_pause"] is not True, c["hob_weld_s"]): self.nvm["hob_pause"] = True
        elif s["hob_pause"] is True: self.nvm["hob_pause"] = False
        if self.nvm.get("hob_pause"): alarms.append("a pause timer of the hob does not hold: a climate unit could start and blow at the hot hob. Keep the hob off until it is mended")
        if self.hold("hob_start", now, s["hob_button"] is False and may is True and own is False, c["hob_start_s"]): alarms.append("the START button of the hob is held or jammed: it starts nothing until it has been let go")
        need_unit = bus.get(now, "unit_needed") is True
        # a night on battery has no watt to spare (DEC-069): home server and dish rest while people sleep here without shore power. An empty house keeps both, for its messages, and so does a night whose forecast is unknown or windy. The server hears of it first, so that it can shut itself down
        # In any alarm it goes on, because messages and the call for help leave through it. The clock has to say night as well: a broken night wire counts as night for the heater only
        early, late = CFG["climate"]["night_hours"][1], CFG["climate"]["night_hours"][0]; hr = now / 3600 % 24; told = bus.get(now, "emergency"); em_known = bool(told) or loud(bus.get(now, "alarms") or ()) or loud(alarms); em_told = told is None or em_known      # a climate controller that says nothing keeps both from resting, and leaves the strict saver's hours for the dish as they are
        rests = s["night"] is not False and (hr >= late or hr < early) and not em and not em_told and s["heat_stop"] is not True and bus.get(now, "calm_night") is True and not bus.get(now, "leak") and not any("carbon monoxide" in a for a in bus.get(now, "alarms") or ()) and s["shore_ok"] is not True and mode not in ("TRAVEL", "AWAY") and bus.get(now, "gone") is not True and s["house_empty"] is not True; cut = self.hold("server_rests", now, rests, c["server_warn_s"])
        if rests: alarms.append(f"home server and dish rest until {early} h, or until an alarm: this night runs on battery")
        # the post's current (DEC-096): 12 and 12 A stay stored in the inverters. 14 and 10 only while a person has told the panel "30 A" and half B's inverter has power from the post, which takes the 30 A cord. After every loss of the voltage the panel has to let go of the old word before a new one counts
        n = self.nvm; told = bus.get(now, "told_30") is True
        if not shore: n["post_old"] = True
        elif bus.get(now, "told_30") is False: n["post_old"] = False      # a silent panel has let go of nothing
        wide = shore and told and s["post_b"] is True and not n.get("post_old", True); amps = c["post_amps"]["wide" if wide else "stored"]
        full_up = c["full_on_cold"] and shore and c["full_hours"][0] <= hr < c["full_hours"][1] and bus.get(now, "low_told") is not None and bus.get(now, "low_told") < c["night_cold_c"]
        return ({"danger": loud(alarms), "comfort_a": stage_ok and stage["a"] < 3, "room_unit": not em & STOPS_HEAT and stage["a"] < (4 if cool or need_unit or s["shore_ok"] is True else 3), "comfort_b": stage_ok and stage["b"] < 3, "inverter_a": stage_ok and stage["a"] < 4, "inverter_b": stage_ok and stage["b"] < 4, "server": stage["a"] < 4 and not cut, "fridge": fridge, "charge": charge, "hot_water": hot, "hot_clean": clean, "amps_a": amps[0], "amps_b": amps[1], "charge_to": 1.0 if full_up else c["charge_to"], "hob_ok": hob, "starlink": stage["a"] < 4 and (net or bool(em) or em_known) and not cut},
                {"server_rests": rests, "shore_now": shore, "shed_a": stage["a"], "shed_b": stage["b"], "strict": strict, "hours_left": round(hours[h]), "no_power_for_cooling": too_hot, "pwr_alarm": alarms, **self.boots(now)})


PLUG_OUT = " Shore plug out before anybody touches its outside valve"      # SAF-46


class Water(Controller):
    name = "WTR"
    def step(self, now, s, bus):
        self.clock(now); back = self.back_for(s, both=True)
        c = CFG["leak"]; mode = self.mode(now, bus); mode = "START" if mode == "TRAVEL" and s["road_contact"] is not True else mode; m = CFG["modes"][mode];      # a panel that says Travel is believed only when the knob says so, too
        why = self.nvm.get("leak"); alarms = []
        wet = [z for z in WET if s[f"wet_{z}"] is not False]           # a broken wire counts as wet
        flows = {z: s[f"flow_{z}"] for z in ZONES}; main = s["flow_main"]
        bad = main is None or None in flows.values()
        limit = c["arrival_l_min"] if mode == "ARRIVAL" else c["flow_l_min"]       # after the road the pipes are tested with a finer limit
        tot = max([main or 0, sum(f or 0 for f in flows.values())])
        if wet: why = why or f"floor wet: {wet[0]}"
        full = {k: s[f"lvl_{k}"] is None or s[f"lvl_{k}"] > c["waste_full" if k == "waste" else "tank_full"] or s[f"high_{k}"] is not False for k in ("waste", "grey")}
        held = {z: now for z in ZONES if z != "garden" and (full["grey"] or full["waste"] and z != "bath")}      # these taps rest until a dirty tank is emptied
        supply = self.nvm.get("go", False) and (s["lvl_fresh"] is None or s["lvl_fresh"] > .03) and not self.nvm.get("garden_high") and not self.nvm.get("dark_chain"); rest = self.nvm.setdefault("rest", {}); dry = {"garden": now} if bus.get(now, "feed_leak") is True else {}; tap = self.taps(now, s, supply, {**rest, **dry, **held})      # a resting zone gives no water, so its contact is not judged; nor does the garden while its feed tank seems split
        alarms += [f"tap contact in {z} is not believed" for z in ZONES if self.nvm.get(f"tap_{z}") and z not in rest and z not in dry and z not in held]
        rinse = self.rinse_time(now, s["rinsing"] is True or s["filling"] is True) and not self.hold("byp_shut", now, s["bypass_shut"] is True and s["btn_rinse2"] is not True and not self.held.get("is_fill"), c["settle_s"]); self.held["is_fill"] = s["filling"] is True      # a filling runs into the heater, too, with the by-pass shut
        sign = self.leak_signs(now, s, tap, limit, c["no_fixture_s"], rinse); why = sign if sign and (why or "").startswith(("floor wet", "salt")) else why or sign      # a real leak outweighs a broken tape or salt meter: only then TAPS opens beside the hand clock
        # a draw at its limit is no leak: that zone alone rests until its tap has been shut. A leak hidden behind the tap shows itself then
        for z in ZONES:
            if self.held.get("over", {}).get(z): rest.setdefault(z, now)
            elif z in rest and s[f"tap_{z}"] is not True: del rest[z]
            elif z == "garden" and z in rest and now - rest[z] > c["garden_rest_s"] and self.nvm.get("again", 0) < 2: del rest[z]; self.nvm["again"] = self.nvm.get("again", 0) + 1
        if s["tap_garden"] is not True: self.nvm["again"] = 0
        if "garden" in rest and self.nvm.get("again", 0) >= 2: alarms.append("the garden refill never ends: look for a leak or a stuck valve")
        if s["salt_us_cm"] is None or s["salt_us_cm"] > c["salt_max_us_cm"]: why = why or "salt in the drinking water, or its sensor broken: do not drink"
        if why and not why.startswith("salt") and (s["salt_us_cm"] is None or s["salt_us_cm"] > c["salt_max_us_cm"]): alarms.append("salt in the drinking water, or its sensor broken: do not drink")
        if not bad and sum(flows.values()) - main > max(c["mismatch_l_min"], c["mismatch_share"] * tot): alarms.append("main meter reads low")
        if bad: alarms.append("water meter broken")
        # the lamp burns only while water is wanted, and the house valve opens only on its light (lines 906, 915 to 919, DEC-069). So it is judged while water is wanted, and light at rest means a sensor or relay that lies
        self.nvm["flow_s"] = 0.0 if tot >= c["flow_l_min"] else min(1e6, self.nvm.get("flow_s", 1e6) + self.nvm["gap"])      # seconds since water ran: lamp and house valve stay on for about a minute after it
        wanted, lit = s["water_wanted"], s["uv_ok"]; again = self.pressed(s["btn_water"], "btn")
        # gas and a dead supply A darken a healthy lamp, and the wire holds the water back meanwhile. A lamp that failed stays failed until a person has pressed the water reset: that press allows one try
        dead = sum(tray_dead(s).values()) > 0; tray = self.nvm["tray_x"] = self.hold("tray_s", now, dead, CFG["gas_fans"]["proven_s"]) or self.nvm.get("tray_x", False) and lit is not True and not self.pressed(s["btn_alarm"], "btn_x")      # its relay keeps the lamp dark until the reset. A short blip leaves nothing behind, and a lamp that is lit proves the relay back
        excused = s["supply_a"] is False or bool(({k for k in ("refr_rooms", "refr_garden", "batt_gas") if s[k] is not False} | set(bus.get(now, "emergency") or ())) - {"person"}) or dead or tray
        if self.hold("uv_dark", now, wanted is True and lit is not True and not excused, c["uv_wait_s"]): self.nvm["uv_dark"] = True
        elif again: self.nvm["uv_dark"] = False
        if self.hold("uv_lies", now, wanted is False and self.nvm["flow_s"] > c["wish_after_s"] and lit is True and s["house_shut"] is not False, c["uv_after_s"]): self.nvm["uv_lies"] = True
        elif again and lit is False: self.nvm["uv_lies"] = False
        # the two relays of the water chain let go in a blackout of the whole house and wait for a person (lines 903, 904). The program cannot see them: it says so after every blackout, until water runs or the reset has been pressed
        if back == 0.0 and not self.held.get("no_dark"): self.nvm["dark_chain"] = True
        elif again or tot >= c["flow_l_min"]: self.nvm["dark_chain"] = False
        if self.nvm.get("dark_chain") and mode != "TRAVEL": alarms.append("the power was gone: taps that stay dry wait for the water reset")
        uv = lit is not None and not self.nvm.get("uv_dark") and not self.nvm.get("uv_lies")
        lock = self.hot_lock(now, s, wanted, lit, tot, again, alarms, back)
        if self.nvm.get("uv_lies"): alarms.append("the light sensor of the water lamp says lit while the lamp rests: taps shut, untreated water could pass. Drink from the bottle")
        if self.hold("uv_wish", now, wanted is None, c["supply_s"]): alarms.append("the contact that says water is wanted is silent, a wire is broken: nobody watches the water lamp")
        n = self.nvm; n["drip_s"] = min(c["wanted_s"] + 300.0, max(0.0, n.get("drip_s", 0.0) + n["gap"] * (1.0 if wanted is True else -0.5))) if tot < c["flow_l_min"] and not dry and not any(s[f"tap_{z}"] is not False for z in held) else 0.0      # a dripping tap asks again and again, so the seconds are added up
        if n["drip_s"] >= c["wanted_s"]: alarms.append("water is wanted without end: a tap drips, or its switch is stuck, and the water lamp burns on")
        for h, text in (("a", "24 V supply A is gone, or it was within the last half hour: a tap that stays dry waits for it"), ("b", "24 V supply B is gone: the flush pump rests, flush with a bucket")):
            if self.hold(f"supply_{h}", now, s[f"supply_{h}"] is not True, c["supply_s"]) and not (h == "a" and self.held.get("blind")): alarms.append(text if s[f"supply_{h}"] is False else f"the contact of 24 V supply {h.upper()} is silent: a wire is broken")
        # a full tank from one moment to the next: no hose does that
        n = self.nvm; now_l = s["lvl_fresh"]; low, came = n.get("lvl_low", (now_l, 0.0)); came += (s["flow_fill"] or 0.0) * n["gap"] / 60      # the lowest level of late, and what the hose has brought since
        if now_l is None or mode == "TRAVEL": n.pop("lvl_low", None)
        else: n["lvl_low"] = (now_l, 0.0) if low is None or now_l <= low + .005 or n.get("lvl_jump") and again else (low, came)
        n["lvl_t"] = n.get("lvl_t", 0.0) + n["gap"]
        if n["lvl_t"] > c["level_look_s"] and now_l is not None and mode != "TRAVEL" and now_l < c["level_top"]: n["lvl_low"] = (now_l, 0.0); n["lvl_t"] = 0.0      # an old filling hides no jump of today
        if None not in (low, now_l) and mode != "TRAVEL" and s["flow_fill"] is not None and now_l >= c["level_top"] and (now_l - low) * TANKS["fresh"] > 2 * came + c["level_jump_l"]: n["lvl_jump"] = True
        elif again or s["lvl_fresh"] is None or s["lvl_fresh"] < c["level_top"]: self.nvm["lvl_jump"] = False
        if self.nvm.get("lvl_jump"): alarms.append("the drinking tank reads full from one moment to the next: its level sensor is wrong, and a leak or an empty tank would stay unseen. Look under the tank and have the sensor looked at")
        if again and not wet: why = None; self.held = {"btn": True, "btn_long": True, "no_dark": True}; self.nvm["idle_l"] = {}; self.nvm["tank_leak"] = False; [self.nvm.pop(k, None) for k in ("book", "fill", "fill_odd", "fill_blind", "level_stands", "draw")]
        self.nvm["leak"] = why
        if s["lvl_waste"] is not None and c["waste_evening"] < s["lvl_waste"] <= c["waste_warn"] and 16 <= now / 3600 % 24 < 22: alarms.append("the rear dirty tank is over three quarters full: empty it before the evening, the garden unit's water runs into it all night." + PLUG_OUT)
        if s["lvl_waste"] is not None and s["lvl_waste"] > c["waste_warn"]: alarms.append("waste tank 80% full: empty it, the toilet cannot be stopped." + PLUG_OUT)
        alarms += [f"{k} tank full or its sensor broken" for k in full if full[k]]
        t = s["tank_t"]
        if s["pipe_t"] is None or s["pipe_t"] < CFG["climate"]["pipe_warn"]: alarms.append("pipes close to freezing: warm the room. Drain only by page 11: water heater's breakers off and shore plug out first")
        if self.hold("front", now, s["front_cool"] is not True and mode != "TRAVEL", c["supply_s"]): alarms.append("the front corner is under 8 C, or its wire is broken: its pipes freeze first. Open the cupboard to the warm room")
        if t is None or t < CFG["climate"]["drain_warn"]: alarms.append("tanks close to freezing: drain them." + PLUG_OUT)
        # both dirty tanks lie under the floor with two mats each (lines 316 to 319, 489): the first holds 5 C and more, the second steps in under 3
        n_dirty = self.nvm.setdefault("dirty_s", {})
        for k, name in (("t_waste", "rear"), ("t_grey", "front")):
            x = s[k]
            cold = n_dirty[k] = -c["dirty_road_s"] if mode == "TRAVEL" else min(1e6, n_dirty.get(k, 0.0) + self.nvm["gap"]) if x is not None and x < c["dirty_mat_c"] else 0.0      # after the road the mats get some hours to warm the tank
            if mode == "TRAVEL": self.hold(f"{k}_wire", now, False, 1); continue      # on the road the tanks are empty and their mats dark
            if self.hold(f"{k}_wire", now, x is None, c["supply_s"]): alarms.append(f"the thermometer of the {name} dirty tank is silent: nobody would see it freeze. In frost empty it before the evening." + PLUG_OUT)
            elif x is not None and x < c["dirty_empty_c"] and (1.0 if s[f"lvl_{k[2:]}"] is None else s[f"lvl_{k[2:]}"]) < c["dirty_dry"]: alarms.append(f"the {name} dirty tank is about to freeze and reads empty: look once whether it truly is, and use no water that runs into it")
            elif x is not None and x < c["dirty_empty_c"]: alarms.append(f"THE {name.upper()} DIRTY TANK IS ABOUT TO FREEZE: empty it now and use no water that runs into it. Its warming mats are out, or still cold after the road." + PLUG_OUT)
            elif cold >= c["dirty_mat_s"]: alarms.append(f"the first warming mat of the {name} dirty tank is dead, the second one holds: have it looked at, and empty the tank before every cold night." + PLUG_OUT)
        # a level sensor that stands still while water is drawn hides an empty tank and a leaking one
        n = self.nvm; got = s["lvl_fresh"]
        if got is None or self.held.get("fill_was") or s["flow_fill"] is None or s["flow_fill"] > 0 or mode == "TRAVEL": n.pop("draw", None)
        else:
            ref, drawn = n.get("draw", (got, 0.0)); drawn += (main or 0.0) * n["gap"] / 60; ref = max(ref, got)
            if drawn >= c["level_judge_l"]: n["level_stands"] = (ref - got) * TANKS["fresh"] < c["level_share"] * drawn; ref, drawn = got, 0.0
            n["draw"] = (ref, drawn)
        if n.get("level_stands") and got is not None: alarms.append(f"over {c['level_judge_l']} L were drawn from the drinking tank and its level stands still: the sensor is stuck, so a leak or an empty tank would stay unseen. Look under the tank and have the sensor looked at")
        lvl = s["lvl_fresh"]; self.tank_book(now, s, mode == "TRAVEL")      # also at Maintenance: whoever drains the tank by hand presses the water reset
        if lvl is None: alarms.append("the level sensor of the drinking tank is broken: nobody would notice a leak of the tank. Look at it, and look under the tank every day. Shore water fills it only for half an hour after a press of the button for long draws")
        if s["wet_tanks"] is None: alarms.append("floor strip at the drinking tank: wire broken")
        if self.nvm.get("tank_leak") or s["wet_tanks"] is True: alarms.append(TANK_TEXT)
        if lit is None or self.nvm.get("uv_dark"): alarms.append("ultraviolet light has failed: water off, drink from the bottle")
        if mode == "ARRIVAL" and (s["lvl_garden"] or 0) < .5: alarms.append("the garden's water is low: it is topped up only once its own way outdoors is built and tried")
        if mode != "ARRIVAL": self.nvm.pop("arrived", None); testing = False
        else: testing = now - self.nvm.setdefault("arrived", now) < c["arrival_test_s"]
        go = why is None and not bad and uv and lock
        zone = {"kitchen": m["taps"] and not full["waste"] and not full["grey"], "toilet": m["taps"] and not full["waste"] and not full["grey"], "bath": m["taps"] and not full["grey"], "garden": m["garden_water"] and not dry}      # a feed tank that seems split gets no more drinking water
        main_on = bool(go and any(zone.values()))
        zone = {z: bool(go and v and not testing) for z, v in zone.items()}; self.nvm["go"] = any(zone.values()); zone = {z: v and z not in rest for z, v in zone.items()}
        # city water: its valve takes 10 W, so it opens only for a tank that has room, and it shuts again when no water comes, because then no hose is on. It looks again every `hose_again_s`, and at a press of the button for long draws. The night without shore power has no watt for it
        n = self.nvm; n["room"] = lvl is None or lvl < (c["fill_to"] if n.get("room") else c["fill_from"]); was = self.held.get("fill_was") is True; self.fill_words(now, s, was, alarms)
        if self.pressed(s["btn_long"], "btn_hose") or not n["room"] and not n.get("fill_odd"): n["no_hose"] = 0.0
        n["no_hose"] = max(0.0, n.get("no_hose", 0.0) - n["gap"]); hose = n["no_hose"] <= 0 and n["room"] and not (self.night(now, s) and s["shore_ok"] is not True and s["house_empty"] is not True)
        hose = hose and n["no_hose"] <= 0
        leaks = why is not None and not why.startswith(("floor wet", "salt"))      # a tape holds the water by its own wire, and beside a broken salt meter or tape people may still wind the clock; at a leak that only this program finds TAPS opens as well (DEC-098)
        pump_on = main_on and (lvl > c["dry_level"] if lvl is not None else not n.get("fill_stuck")) and back >= CFG["power"]["starts_s"]["pump"]      # the pump has no contact of its own: it follows the main valve's end switch (lines 905, 911), so the valve waits where the pump has to
        # line 947 tells whether the valve has really shut, line 943 whether the wind-up clock for water by hand runs
        told_shut = self.held.get("main_was") is False or bus.get(now, "pnl_leak") is True
        if self.hold("main_stands", now, told_shut and s["main_open"] is True and s["water_by_hand"] is not True, c["valve_close_s"] + 10): n["main_stuck"] = True
        elif s["main_open"] is not True: n["main_stuck"] = False
        if n.get("main_stuck"): pump_on = False; alarms.append("the main valve stands open although it has to be shut: its relay or the valve is stuck. Shut the lever at the tank by hand")
        if self.hold("hand_clock", now, s["water_by_hand"] is True, c["hand_clock_s"]): alarms.append("the clock for water by hand has run for over 20 minutes: it is jammed and would hide a leak. Turn it to zero, or shut the lever at the tank")
        # the two relays of the water lock (lines 931, 932)
        chain = (s["chain_1"], s["chain_2"]); lit_up = s["supply_b"] is True and mode != "TRAVEL" and s["road_contact"] is not True
        if self.hold("chain_out", now, lit_up and chain == (False, False) and not wet and why is None and not n.get("dark_chain") and not n.get("garden_high"), c["chain_s"]): alarms.append("the water lock has let go and waits for a person: look for water on all floors, then press the water reset")
        if self.hold("chain_odd", now, lit_up and None not in chain and chain[0] != chain[1], c["chain_s"]): alarms.append("one relay of the water lock has let go and the other holds: one of them is stuck. Have it looked at")
        # garden water in a dirty tank (SAF-46): the loops lose litres while a dirty tank gains more than came out of the main
        g, d = s["lvl_garden"], [s["lvl_grey"], s["lvl_waste"]]
        if g is None or None in d or main is None or mode == "TRAVEL": n.pop("mix", None)
        else:
            g, d = g * TANKS["garden"], d[0] * TANKS["grey"] + d[1] * TANKS["waste"]; t0, g0, d0, ran = n.get("mix", (0.0, g, d, 0.0)); t0 += n["gap"]; ran += max(0.0, max(main, sum(f or 0 for f in flows.values())) - (flows["garden"] or 0)) * n["gap"] / 60
            if g > g0 + 1 or d < d0 - 1: t0, g0, d0, ran = 0.0, g, d, 0.0      # garden filled or dirty tank emptied meanwhile: count from here
            if g0 - g >= c["mix_l"] and d - d0 - ran >= c["mix_l"]: n["mixed"] = True
            n["mix"] = (t0, g0, d0, ran) if t0 < c["mix_s"] else (0.0, g, d, 0.0)
        if again and n.get("mixed"): n["mixed"] = False; n.pop("mix", None)
        if n.get("mixed"): alarms.append(GARDEN_TEXT)
        out = {"danger": loud(alarms), "taps": lock and not n.get("uv_lies") and not leaks and not n.get("main_stuck"), "fill": hose and (lvl is not None or now - self.held.get("long_t", -1e9) < c["long_ok_s"]) and not (self.nvm.get("tank_leak") or s["wet_tanks"] is not False) and mode != "TRAVEL", "main_valve": pump_on, "pump": pump_on, "draw_soon": any(self.held.get("soon", {}).values()) or any(z in rest for z in ZONES), **{f"zone_{z}": v for z, v in zone.items()}}
        self.held["fill_was"] = out["fill"]; self.held["taps_on"] = out["taps"]; self.held["main_was"] = out["main_valve"]; out.update(self.rinse(now, s, flows, main))
        return out, {"hot_stuck": bool(n.get("hot_stuck") or n.get("ps101")), "garden_drain": s["garden_drain_shut"] is False, "rinse": rinse, "leak": why or "", "water_on": bool(self.nvm["go"]) and not n.get("garden_high") and not n.get("dark_chain"), "wtr_alarm": alarms, **self.boots(now), "flushing": (flows["toilet"] or 0) >= c["flow_l_min"], "resting": sorted({*rest, *dry, *held}), "waste_full": full["waste"], "levels": {k: s[f"lvl_{k}"] for k in ("fresh", "grey", "waste", "garden")}}


    def hot_lock(self, now, s, wanted, lit, tot, again, alarms, back=1e9):
        """The water lock's four wires to the program (lines 494 to 497, reports/gate-3/wiring-hot-lock.md). True while the taps may run.
        House valve: it belongs shut while nobody wants water, while the lamp is dark, and while this program holds the taps. Open then: it sticks or its wire is broken. The lamp burns by itself, and pump and main valve rest over TAPS. Where the lamp was dark meanwhile, up to 2 L from the pressure tank may have passed it."""
        c = CFG["leak"]; n = self.nvm; shut = s["house_shut"]; power = s["supply_a"] is not False or s["supply_b"] is not False      # without any 24 V its relay is out as well
        rest = wanted is False or lit is False or self.held.get("taps_on") is False
        blind = self.hold("inputs", now, wanted is False and shut is False and s["hot_shut"] is False and s["supply_a"] is False and back > c["supply_back_s"], c["inputs_s"]); self.held["blind"] = blind      # four contacts on one feed (line 465) fall silent together: the feed is gone, and nobody of them says a thing
        if blind: alarms.append("the feed of the water inputs is gone, a fuse or a wire: nobody watches the water lock until it is mended. The taps go on behind the lamp")
        # water ran just now, lamp and house valve are on by wire, and "wanted" says no: then that contact lies, and it may accuse nobody else
        if self.hold("wish_lies", now, wanted is False and n["flow_s"] < c["wish_within_s"] and lit is True and shut is False and (s["supply_a"] is not False or back <= c["supply_back_s"]), c["wish_s"]): n["wish_lies"] = True
        elif wanted is True: n["wish_lies"] = False
        if n.get("wish_lies"): alarms.append("the contact that says water is wanted says no although water has just run: have it looked at. Nobody watches the water lamp until then")
        asleep = wanted is False and not n.get("wish_lies") and n["flow_s"] > c["wish_after_s"]      # truly nobody wants water
        rest = rest and (asleep or lit is False or self.held.get("taps_on") is False)
        if self.hold("house_open", now, shut is False and rest and power and not (wanted is False and s["hot_shut"] is False and s["supply_a"] is False), c["house_s"]): n["house_open"] = True
        elif again and shut is True: n["house_open"] = n["house_dark"] = False
        if n.get("house_open") and shut is False and lit is not True: n["house_dark"] = True
        if n.get("house_open"): alarms.append("the house valve of the water stands open while it belongs shut, or the wire of the valve or of the lamp sensor is broken: taps shut, use the canister." + (" Untreated water may have passed. No tap until the water reset, then run each tap for a minute" if n.get("house_dark") else " Have it looked at, then press the water reset"))
        if self.hold("hot_stuck", now, s["hot_shut"] is False and asleep and power and not (shut is False and s["supply_a"] is False), c["house_s"]): n["hot_stuck"] = True
        elif again and s["hot_shut"] is True: n["hot_stuck"] = False
        runs = shut is True and tot >= c["flow_l_min"]      # water runs although the house valve says "shut". Somebody wants it and the lamp is lit: then only the word is wrong. Nobody wants it: it finds a way past the valve
        if self.hold("shut_lies", now, runs and wanted is True and lit is True, c["house_s"]): n["shut_lies"] = True
        elif shut is not True: n["shut_lies"] = False
        if n.get("shut_lies"): alarms.append("the house valve says shut while water runs: its relay or end switch is stuck, and a valve that stands open would stay unseen. Have it looked at")
        if self.hold("cold_stuck", now, s["cold_there"] is True and runs and not (wanted is True and lit is True), c["cold_s"]): n["cold_stuck"] = True
        elif again: n["cold_stuck"] = False
        if n.get("cold_stuck"): alarms.append("the switch for cold water says 'there' and the house valve says 'shut' while water flows, so one of them is wrong: taps shut, use the canister and have both looked at")
        if n.get("hot_stuck"): alarms.append("the relay that lets hot water flow is stuck, or its wire is broken: hot water is off. Have it looked at" + ("" if n.get("house_open") or n.get("cold_stuck") or n.get("uv_lies") or n.get("uv_dark") or lit is None else ". Use the cold taps only"))
        if self.hold("ps101", now, s["pump_low"] is False and s["water_drained"] is True, c["drained_s"]): n["ps101"] = True
        elif again and (s["pump_low"] is True or s["water_drained"] is not True): n["ps101"] = False      # filled again it says "pressure" rightly; still stuck, it is named at the next drain
        if n.get("ps101"): alarms.append("the pump's pressure switch says pressure in a drained house: it is stuck, and hot water stays off. Have it looked at, then press the water reset")
        if s["garden_level_ok"] is False: n["garden_high"] = True      # its relays wait for the water reset, also once the float is well again
        elif again and s["garden_level_ok"] is True: n["garden_high"] = False
        if n.get("garden_high") and n.get("mode") != "TRAVEL": alarms.append("garden tank, use the canister: it is or was overfull, or its high float or wire is broken, and all taps rest by wire. Look at the garden's 25 L tank and its top-up valve, then press the water reset")
        if s["feed_ok"] is False and n.get("mode") != "TRAVEL": alarms.append("a filling of the garden's 25 L tank ran past five minutes: a float sticks, the tank leaks or water is missing. Or the power was gone. It stays locked until the water reset")
        if s["garden_drain_shut"] is False and n.get("mode") != "TRAVEL": alarms.append("garden drain open: the garden's 25 L tank takes no water and feeds nothing until its drain valve is shut")
        for k, name in (("garden_level_ok", "high float of the garden's tank"), ("feed_ok", "lock of the garden's filling"), ("garden_drain_shut", "drain valve of the garden's tank"), ("pump_low", "pressure at the pump")):
            if self.hold(f"{k}_wire", now, s[k] is None, c["supply_s"]): alarms.append(f"the program's wire for '{name}' is broken: have it mended")
        n["fill_run"] = n.get("fill_run", 0.0) + n["gap"] if s["filling"] is True else 0.0; n["fill_stuck"] = n["fill_run"] > c["filling_s"]
        if n["fill_stuck"]: alarms.append("the relay for filling is stuck: nothing guards the drinking pump against running dry. Have it looked at today")
        if self.hold("kr1", now, s["rinsing"] is True, c["rinse_s"]): alarms.append("a rinse lasts longer than its ten minutes, its relay is stuck: hot water and both top-ups rest. Have it looked at")
        for k, name in (("house_shut", "house valve"), ("hot_shut", "hot water"), ("cold_there", "cold water"), ("filling", "filling"), ("rinsing", "rinse"), ("rinse_half", "first half of the rinse"), ("bypass_shut", "by-pass"), ("probes_cool", "probes of the rinse")):
            if self.hold(f"{k}_wire", now, s[k] is None, c["supply_s"]): alarms.append(f"the water lock's wire to the program for '{name}' is broken: have it mended")
        return not n.get("house_open") and not n.get("cold_stuck")
    def rinse(self, now, s, flows, main):
        """The rinse after a scald trip: the two contacts RINA and RINB of lines 925 and 926. This program counts litres and seconds; order, knob, by-pass and probes hold by wire. Every doubt, a restart and a dead program keep both open, and hot water then stays off.
        First half: 2 L through the by-pass, then the by-pass let go, no more flow and three probes under 40 C for 10 s. A probe that rises starts the count anew. Second half: 1.5 L while button 2 is held."""
        c = CFG["leak"]; h = self.held; dt = self.nvm["gap"] if h.get("rinse_on") else 0.0; h["rinse_on"] = s["rinsing"] is True
        if s["rinsing"] is not True or main is None or None in flows.values(): h["rin_a"] = h["rin_b"] = 0.0; self.hold("rin_wait", now, False, 1); return {"rinse_a": False, "rinse_b": False}
        run = max(0.0, main - sum(flows.values())); run = run if run >= c["idle_from_l_min"] else 0.0; half = s["rinse_half"] is True
        if not half: h["rin_a"] = 0.0 if h.get("rin_a", 0.0) >= c["rinse_a_l"] and s["probes_cool"] is not True else h.get("rin_a", 0.0) + run * dt / 60
        if half: h["rin_a"] = 0.0      # a new first half needs its own 2 L
        a = self.hold("rin_wait", now, h.get("rin_a", 0.0) >= c["rinse_a_l"] and s["bypass_shut"] is True and s["probes_cool"] is True and run == 0, c["rinse_wait_s"])
        h["rin_b"] = h.get("rin_b", 0.0) + run * dt / 60 * (s["btn_rinse2"] is True) if half else 0.0
        return {"rinse_a": bool(a and not half), "rinse_b": half and h["rin_b"] >= c["rinse_b_l"]}


def garden_limit(t_out):
    """Highest humidity in the garden that keeps the skylight corner dry. No outdoor reading: the lowest limit."""
    c = CFG["climate"]; pts = sorted(c["rh_garden"].items()); lo, hi = c["rh_garden_min"], c["rh_garden_max"]
    if t_out is None: return lo
    x = pts[0][1] if t_out <= pts[0][0] else pts[-1][1]
    for (a, u), (b, v) in zip(pts, pts[1:]):
        if a <= t_out <= b: x = u + (v - u) * (t_out - a) / (b - a)
    return min(hi, max(lo, x))


def steam(t, rh):
    """Water vapour in the air, kPa. No reading of the humidity outdoors: as if it were soaked, the worst case for drying with it."""
    return None if t is None else (1.0 if rh is None else rh) * 0.6108 * math.exp(17.27 * t / (t + 237.3))


UNITS = {"rooms": "rooms unit", "garden": "garden unit"}
def gust_told(s): return s["forecast_gust"] if s["forecast_gust"] is not None and s["forecast_gust"] >= CFG["climate"]["wind"]["least_told"] else None      # a day without any gust does not exist: 0 is a broken word, no calm
def gas_still(s, em): return not set(em) & set(ALARMS) and s["refr_rooms"] is False and s["refr_garden"] is False and s["refr_fault"] is False


class Climate(Controller):
    name = "CLM"
    def drains(self, now, s):
        """The drain of each climate unit (DEC-067, wiring's lines 465 to 474): (may only heat, stands because of its drain, warnings), the first two by unit.
        Over 10 C outdoors a full drain takes the unit's power by wire. Under 10 C the wire keeps it on, because heat comes before a dry floor: there this program alone ends cooling and drying. An open wire counts as full. When the feed of these wires is dead, what stands beside it counts for nothing: in the cold the drain then counts as full, in mild weather the wire looks after it."""
        d = CFG["drains"]; out = s["t_out"]; live = {u: s[f"{u}_feed"] is True for u in UNITS}; cold = {i: s[f"cold_{i}"] is True if live[u] else None for i, u in enumerate(UNITS, 1)}; only, rests, say = {}, {}, []
        for i, (u, name) in enumerate(UNITS.items(), 1):
            raw = live[u] and s[f"{u}_drain"] is not True; since = self.nvm[f"free_{u}"] = 0.0 if raw else min(1e9, self.nvm.get(f"free_{u}", 1e9) + self.nvm["gap"]); full = raw or since < d["free_s"]; relay = s[f"{u}_drain_relay"] is True if live[u] else None
            only[u] = full or not live[u] and (out is None or out < d["open_c"]); rests[u] = relay is False and True not in cold.values() and (out is None or out >= d["cold_c"] - d["off_k"]) and since <= d["back_s"]      # only beside a drain that is or was full: an open wire alone excuses no unit
            if self.hold(f"feed_{u}", now, not live[u], d["relay_s"]): say.append(f"the wires that watch the drain of the {name} have lost their feed: look at its fuse. Until then nobody knows whether this drain is free")
            if full: say.append(("the funnel of the rooms unit is full" if u == "rooms" else "the kitchen funnel or the rear dirty tank is full") + f", or a wire is broken: empty it today" + ("" if u == "rooms" else ", a dirty tank only with the shore plug out") + f". The {name} may only heat" + (", and it rests until half an hour after that, or until it gets cold outdoors" if rests[u] else ""))
            elif rests[u]: say.append(f"the {name} rests for half an hour after its drain was full")
            if self.hold(f"kdr_in_{u}", now, full and relay is True, d["relay_s"]): say.append(f"the drain relay of the {name} does not let go: with a full drain it could cool on and drip")
            if self.hold(f"kdr_out_{u}", now, live[u] and since > d["back_s"] and relay is False, d["relay_s"]): say.append(f"the drain relay of the {name} stays open beside a free drain: over 10 C outdoors this unit stands")
            if self.hold(f"thermo_{i}", now, out is not None and cold[i] is not None and (cold[i] and out > d["open_c"] + d["off_k"] or not cold[i] and out < d["cold_c"] - d["off_k"]), d["thermo_s"]): say.append(f"outdoor thermostat {i} says " + ("cold" if cold[i] else "warm") + f" at {out:.0f} C outdoors: have it looked at")
        return only, rests, say
    def lowest(self, out, low, now):
        """The colder of now and the forecast, for the 3 C rule. When the home server falls silent, its last low counts on until 9 h in the morning: silence ends no warning."""
        n = self.nvm; old, left = n.get("low_kept", (None, 0.0))
        if low is not None: old, left = low, CFG["climate"]["wind"]["forecast_keep_s"]
        elif self.held.get("low_at") != now: left = max(0.0, left - n["gap"]) * (not 9 <= now / 3600 % 24 < 10 or left > 79200)
        self.held["low_at"] = now; n["low_kept"] = (old, left)
        return min((v for v in (out, old if left > 0 else None) if v is not None), default=None)
    def warm_trays(self, now, s, rests, home, t_cold, road=False):
        """The two warmed trays that catch the thaw water of the outdoor units (lines 484, 485 and 540 to 546, reports/gate-3/wiring-warm-trays.md): what to say about them. The contact is closed while spout and notch are over 0 C and no water stands at the notch.
        A tray has power only beside its unit: the lower one with either unit, the upper one with the garden unit, both at rest while the hob is hot. So the seconds count in which it is fed and still open, `fed_s` of them; a closed contact ends the count and a rest lowers it slowly, so that cooking every hour hides no dead cable. A resting tray is cold by plan. The units heat on: warmth comes first."""
        c = CFG["trays"]; n = self.nvm; bad = []; idle = hob_live(s) is True or n.get("hob_s", 0.0) > 0; fed_g = s["gu_ok"] is True and not rests["garden"] and self.held.get("garden_ask", (None, None, False))[2]; fed_r = s["ac_ok"] is True and not rests["rooms"] and not idle
        for k, name, fed in (("tray_low", "lower", fed_r or fed_g), ("tray_up", "upper", fed_g)):
            was = n.get(f"{k}_s", 0.0); n[f"{k}_shut"] = n.get(f"{k}_shut", 0.0) + n["gap"] if s[k] is True else 0.0      # a loose contact that closes for a moment ends no count
            n[f"{k}_s"] = 0.0 if road or n[f"{k}_shut"] >= c["shut_s"] else max(0.0, was - n["gap"] / 10) if s[k] is True else min(1.25 * c["fed_s"], was + n["gap"]) if fed else max(0.0, was - n["gap"] / 4) if was < c["fed_s"] else was
            if n[f"{k}_s"] >= c["fed_s"]: bad.append(name)
        if not bad or not home: return []
        which = f"the {' and the '.join(bad)} warm tray{'s' * (len(bad) > 1)} under the outdoor units"
        if t_cold is None or t_cold <= c["frost_c"]: return [f"ICE CAN FORM AT THE REAR STEPS within hours, {which} {'are' if len(bad) > 1 else 'is'} cold or full, or a wire is broken: keep off them and use the front door only. Have it mended, or pack today while the way is dry. The units heat on"]
        return [f"water stands in {which}, or a wire is broken: look at its drain and at the rear dirty tank today, before frost comes"]
    def send(self, now, key, want, power, does, opposite):
        """A unit keeps its own last setting through a power cut and beside a dead program, so it could come back cooling in the cold. What it shall do goes out at every change and every return of power, then once a minute for ten minutes until it does it, once a minute while it does the opposite, and else once an hour. Returns (send now, it has done the opposite for warm_s)."""
        d = CFG["drains"]; last, t, was, since = self.held.get(f"sent_{key}", (None, -1e9, False, now)); new = want != last or power and not was; since = now if new else since
        go = new or now - t >= (d["resend_s"] if opposite or not does and now - since <= d["warm_s"] else d["resend_ok_s"]); self.held[f"sent_{key}"] = (want if go else last, now if go else t, power, since)
        return go, self.hold(f"opposite_{key}", now, opposite, d["warm_s"])
    def garden_stands(self, now, s, rests, heat, home=False):
        """`home`: somebody is here and the battery plan lets the garden unit run. Has the garden unit been asked for heat and stood still, whatever its fault contact says? When the rooms unit begins to rest for its drain, it is asked for a warm setting until its running current has been seen: a unit that nobody has seen running is no company for one that rests."""
        c = CFG["climate"]; n = self.nvm; mode, want_c, may = self.held.get("garden_ask", ("heat", None, False)); t = vote([s["t_room1"], s["t_room2"], s["t_room3"]], -30, 60, c["sensor_disagree_k"])[0]
        if not rests["rooms"]: n["garden_seen"] = False
        elif s["garden_unit_runs"] is True: n["garden_seen"] = True
        warm = "garden_low" in self.held and t is not None and t > self.held["garden_low"] + c["garden_warms_k"]      # the rooms unit rests and it grows warmer: something heats, and the current's contact lies
        asked = may and mode == "heat" and want_c is not None and not rests["garden"] and hob_live(s) is not True and n.get("hob_s", 0.0) <= 0 and s["gu_ok"] is True and (t is None or t < want_c - c["garden_band_k"])
        if not asked or t is None or warm: self.held.pop("garden_low", None)
        elif rests["rooms"]: self.held["garden_low"] = min(t, self.held.get("garden_low", t))
        # every cool evening, before people lie down: a unit that has stood since the afternoon is asked once, so that a dead one is known while there is time to go
        n["garden_stood"] = 0.0 if s["garden_unit_runs"] is True or warm else min(1e6, n.get("garden_stood", 1e6) + n["gap"]); a, b = c["garden_trial_h"]
        trial = home and a <= now / 3600 % 24 < (b if n.get("trial_open") else b - .25) and n["garden_stood"] > c["garden_trial_s"] and s["gu_ok"] is True and (s["t_out"] is None or s["t_out"] < c["hot_season_c"]) and self.nvm.get("hp") != "cool"
        if not trial and (s["garden_unit_runs"] is True or not b <= now / 3600 % 24 and not now / 3600 % 24 < 7): n["trial_open"] = False
        elif not home and a <= now / 3600 % 24 < b: n["trial_open"] = False      # it rests for the battery, or nobody is here
        elif trial: n["trial_open"] = True
        due = n.get("garden_idle") or trial or rests["rooms"] and not n["garden_seen"]; window = c["heating_late_s"] + 120; since = n.get("garden_try", 0.0)
        if self.pressed(s["btn_alarm"], "btn_garden") or not due or since >= c["garden_again_s"]: since = 0.0
        elif warm and since < window: since = c["garden_again_s"] - c["garden_soon_s"]      # warmth from people or from cooking proves nothing: asked again before long
        else: since += n["gap"] * (since >= window or asked)      # the short while counts only while it is truly asked
        n["garden_try"] = since
        self.held["garden_warm_ask"] = bool(due) and (t is None or t < (c["garden_try_c"] - 2 if trial else heat + c["garden_over_k"])) and since < window      # asked for more warmth than it needs, only to see it start: for a short while, then again after hours or at the reset
        if self.hold("garden_late", now, asked and s["garden_unit_runs"] is False and not warm, c["heating_late_s"]): n["garden_idle"] = True
        elif s["garden_unit_runs"] is True or s["gu_ok"] is not True: n["garden_idle"] = False      # it stays counted out until it has been seen running, or until its wire says so itself
        return n.get("garden_idle", False)
    def garden_power(self, s, shed_b, strict, alone): return shed_b < 2 and (not strict or alone) or s["shore_ok"] is True and shed_b < 4
    def garden_air(self, now, s, may):
        """The garden fan and its flap of two blades (wiring's lines 460 to 463): (flap, fan in L/s, warnings). The fan runs only while both blades say that they have moved away, and it stops before the flap shuts. A leaf with both or neither contact, or one that stays where it should move, locks the fan off until a person has looked and pressed "seen", a button that ends no alarm. Once a month the flap shuts for a minute, so that a leaf that sticks open shows."""
        g = CFG["garden_fan"]; n = self.nvm; leaf = {i: (s[f"leaf{i}_shut"], s[f"leaf{i}_away"]) for i in (1, 2)}; n["flap_s"] = n.get("flap_s", 0.0) + n["gap"]
        if n["flap_s"] > g["test_days"] * 86400 and g["test_h"] <= now / 3600 % 24 < g["test_h"] + 1: n["flap_test"] = n["flap_s"] = 0.0
        if "flap_test" in n:
            n["flap_test"] += n["gap"]
            if n["flap_test"] > g["test_s"]: del n["flap_test"]
        ask = may and not n.get("flap_bad") and "flap_test" not in n
        if ask: self.held["flap_t"] = now
        flap = ask or may and now - self.held.get("flap_t", -1e9) < g["stop_first_s"]
        dark = flap and all(shut is True and away is False for shut, away in leaf.values()); none = all(v is None or v is False for x in leaf.values() for v in x)      # both blades at once: their line or the feed of their switches has no power, and nobody has to look at a blade
        bad = [] if dark or none else [i for i, (shut, away) in leaf.items() if self.hold(f"leaf_odd_{i}", now, shut is None or away is None or shut == away, g["leaf_s"]) | self.hold(f"leaf_open_{i}", now, not flap and shut is not True, g["leaf_s"]) | self.hold(f"leaf_shut_{i}", now, flap and away is not True, g["leaf_s"])]
        if self.pressed(s["btn_seen"], "btn_flap") and not bad: n["flap_bad"] = []
        n["flap_bad"] = sorted({*n.get("flap_bad", []), *bad}); say = [f"garden flap, leaf {' and '.join(map(str, n['flap_bad']))}: it sticks or its switch is broken. The garden fan is locked off and the garden gets damp. Have it looked at, then press the button for seen warnings"] if n["flap_bad"] else ["the garden flap does not move, or its switches tell nothing: look at the fuses of its line. The garden fan stands, and starts again by itself"] if self.hold("flap_dark", now, dark or none, g["dark_s"]) else []
        fast = g["day_hours"][0] <= now / 3600 % 24 < g["day_hours"][1]
        flow = (g["day_l_s"] if fast else g["night_l_s"]) if ask and all(away is True and shut is False for shut, away in leaf.values()) else 0
        if self.hold("fan_stands", now, flow > 0 and s["garden_fan_turns"] is not True, g["dark_s"]): say.append("the garden fan was asked to run and stands still: the garden gets damp. Have it looked at")
        return bool(flap), flow, say
    def step(self, now, s, bus):
        self.clock(now); seen = self.pressed(s["btn_seen"], "btn_waking")
        s = self.night_words(now, self.alive(s), bus); c = CFG["climate"]; mode = self.mode(now, bus); m = CFG["modes"][mode]; shed_a, shed_b = bus.get(now, "shed_a", 1), bus.get(now, "shed_b", 1); strict = bus.get(now, "strict") is True; alarms = []
        if mode == "TRAVEL" and s["road_contact"] is not True: mode = "START"; m = CFG["modes"][mode]; alarms.append("panel says Travel, the knob does not: heat and air stay on")
        t, agree = vote([s["t_room1"], s["t_room2"], s["t_room3"]], -30, 60, c["sensor_disagree_k"])
        if not agree: alarms.append("room thermometers disagree")
        lit = s["burner_on"] is True
        if lit: self.nvm.pop("burner_bad", None)
        elif self.hold("nolight", now, self.nvm.get("backup", False), c["burner_light_s"]): self.nvm["burner_bad"] = now
        broken = now - self.nvm.get("burner_bad", -1e9) < c["burner_retry_s"]                  # no flame, or a stop contact is open: the room unit must heat, also in the strict saver
        if broken: alarms.append("BURNER DID NOT START: look at its fuel, its stop contacts and its reset")
        em = self.kept(now, s, bus); stop_fans = bool(em & STOPS_FANS); stop_heat = bool(em & STOPS_HEAT)      # second to the relays, which need no software
        # an alarm must not burn the fuel of an empty house: Emergency keeps the lower setting of the mode it broke into
        if mode != "EMERGENCY": self.nvm["calm"] = mode
        else: m = {**m, "heat": min(m["heat"], CFG["modes"][self.nvm.get("calm", "HOME")]["heat"] or m["heat"])}
        heat, cool = m["heat"], max(m["cool"], CFG["power"]["strict_cool_above"]) if strict else m["cool"]; asleep = self.night(now, s); save = strict and m["backup"] and not asleep and (s["lvl_fuel"] or 0) > .05 and not s["shore_ok"] and not broken and t is not None and t < heat - 1; burn = strict and m["backup"] and not asleep and (s["lvl_fuel"] or 0) > .05 and not s["shore_ok"] and not broken and c["diesel_fitted"] and (s["house_empty"] is True or s["burner_hand"] is True)      # strict saver: warmth comes from diesel while there is any
        # the damp garden (DEC-061): no separate dryer. One climate unit dries, the other warms the rooms, because warm air is drier, and by day the fresh-air exchanger runs faster. All its air comes from the rooms, through the bath: the garden has no duct any more, its fan blows into the rooms (reports/gate-3/drying-duct.md)
        d = c["dry"]; rh, rg, to = s["rh_room"], s["rh_garden"], s["t_out"]; damp = self.nvm["damp"] = rh is not None and rh >= (d["rh_off"] if self.nvm.get("damp") else d["rh_on"]); damp_g = rg is not None and rg > garden_limit(to) and (rh is None or rh > d["air_from"])      # beside dry rooms the garden fan alone dries the garden
        rested = (s["shore_ok"] is True or not asleep) and not strict and mode not in ("TRAVEL", "EMERGENCY") and not em; warm_to = PARAMS["air"]["warm_when_damp"]["value"]
        if damp and rested and shed_a < 1 and (s["shore_ok"] is True or min(s["soc_bms_a"] or 0, s["soc_shunt_a"] or 0) >= d["warm_soc"]) and to is not None and to >= d["unit_min_out_c"] and mode in ("HOME", "WINTER"): warm, hot_to = max(heat, warm_to), min(cool, warm_to + 1)
        else: warm, hot_to = heat, cool      # in frost the heat for 24 C would empty the battery beside a 15 A post: there warmth comes before drying
        want = "off"
        fuel_low = not c["diesel_fitted"] or asleep or not (s["house_empty"] is True or s["burner_hand"] is True) or not (s["lvl_fuel"] or 0) > .05; fine = (s["volts_a"] or 0) > CFG["power"]["volts_fine"]      # its own look at the battery, in case the power controller is wrong
        if t is not None and (shed_a < 3 or (shed_a < 4 and s["shore_ok"] is True) or (shed_a < 4 and t > CFG["power"]["strict_cool_above"]) or (fine and (t < 10 or fuel_low or broken)) or (shed_a < 4 and t < 12 and (fuel_low or broken))):
            last = self.nvm.get("hp", "off")
            if t < warm - 0.3 or (last == "heat" and t < warm + 0.3): want = "off" if burn else "heat"
            elif t > hot_to + 0.3 or (last == "cool" and t > hot_to - 0.3): want = "cool"
        # gas fans under the climate units: they run day and night. One without air takes both units, the hob and everything that can spark away by relay; this is the second look
        lost, fans_dead, two_dead = self.tray_watch(now, s, em)
        # the units' own fan: slowly, a leak in front of it could burn, so it may only blow at its high step until a gas test has passed (climate fa8c382)
        if self.pressed(s["btn_alarm"], "btn_slow"): self.nvm["slow_fan"] = self.nvm["slow_garden"] = False
        if self.hold("slow_fan", now, s["ac_on"] is True and (s["unit_fan_l_s"] is None or s["unit_fan_l_s"] < CFG["gas_fans"]["unit_least_l_s"]), CFG["gas_fans"]["unit_slow_s"]): self.nvm["slow_fan"] = True
        if self.hold("slow_garden", now, s["garden_unit_runs"] is True and (s["garden_fan_l_s"] is None or s["garden_fan_l_s"] < CFG["gas_fans"]["unit_least_l_s"]), CFG["gas_fans"]["unit_slow_s"]): self.nvm["slow_garden"] = True
        slow_fan, slow_g = self.nvm.get("slow_fan", False), self.nvm.get("slow_garden", False)
        road = s["road_contact"] is True and (mode == "TRAVEL" or self.nvm.get("calm") == "TRAVEL")      # the contact and the panel together: one stuck contact takes no heat
        if stop_heat or road: want = "off"      # an alarm on the road starts no heat
        if s["refr_fault"] is not False or fans_dead or slow_fan: want = "off"      # SAF-25, second to the relays
        if hob_live(s) is True and not self.night(now, s) and self.nvm.get("cook_s", 0.0) < c["cook_max_s"]: want = "off"      # it blows at the hob, too. Second to the relay; at night and after a very long time the heat counts more than a contact that may be stuck
        only, rests, drain_say = self.drains(now, s); alarms += drain_say if mode != "TRAVEL" else []
        hot_wish = want == "cool"; want = "off" if hot_wish and only["rooms"] else want      # DEC-067: beside a full drain a unit may only heat
        # what the unit goes on doing by its own thermostat when nobody speaks to it any more: heat, except in hot weather, and nothing after an alarm
        D = CFG["drains"]; warm_out = self.nvm["warm_out"] = to is not None and to > D["keep_cool_c"] - (D["off_k"] if self.nvm.get("warm_out") else 0); keep = "off" if stop_heat or road or s["refr_fault"] is not False or fans_dead or slow_fan else "cool" if warm_out and not only["rooms"] else "heat"
        on, heats = s["ac_on"] is True, s["ac_heats"] is True
        send, other_way = self.send(now, "rooms", (want, keep), s["ac_ok"] is True and not rests["rooms"], not on if want == "off" else on and heats == (want == "heat"), on and not heats and want != "cool")
        cold_in = t is None or t < heat - 1
        if other_way and (want == "off" or cold_in or only["rooms"]): alarms.append("THE ROOM UNIT COOLS ALTHOUGH IT MAY NOT: set it to heating with its remote, or switch it off" + (", its drain is full and water runs over" if only["rooms"] else "") + (". WAKE UP" if asleep and cold_in else ""))
        other_way = other_way and want == "heat" and cold_in
        self.nvm["hp"] = want
        # backup heater: too cold, or the heat pump has had its hour
        alone = s["ac_ok"] is not True or (s["t_out"] is not None and s["t_out"] < c["unit_min_out_c"]); start = heat - 2 if burn else heat - c["backup_start_alone"] if alone else min(c["backup_start"], heat - 2.5); start = min(start, c["empty_start_c"]) if s["house_empty"] is True else start; was = self.nvm.get("backup", False); since = now - self.nvm.get("backup_t", -1e9)
        fail = self.hold("fail", now, t is not None and t < heat - c["heat_fail_k"], c["heat_fail_s"])
        stop = (heat - 1 if self.nvm.get("backup_fail") else start + c["backup_band"])
        run = (t is not None and t < stop) or since < c["backup_min_run_s"] if was else (t is not None and t < start or fail and s["house_empty"] is not True) and since >= c["backup_min_off_s"]
        # how cold may it get outdoors with people asleep here? By power and by working units; the house moves to the lower line by itself
        weak = self.hold("weak", now, s["ac_on"] is True and s["ac_heats"] is True and (s["unit_air_k"] is None or s["unit_air_k"] < c["unit_air_k"]), c["unit_air_s"]); stands = self.hold("late_heat", now, want == "heat" and s["ac_on"] is not True and not rests["rooms"] and hob_live(s) is not True and self.nvm.get("hob_s", 0.0) <= 0, c["heating_late_s"])      # it was asked for heat and stands, whatever its fault contact says
        room_unit = s["ac_ok"] is True and not weak and not stands and not other_way and not slow_fan and not fans_dead; home = mode != "TRAVEL" and bus.get(now, "gone") is not True; idle_g = self.garden_stands(now, s, rests, heat, home and self.garden_power(s, shed_b, strict, False)); blind = self.hold("hob_blind", now, hob_live(s) is None, c["night_wire_s"]); g_ok = s["gu_ok"] is True and not fans_dead and not slow_g and not idle_g and not blind; units = room_unit + g_ok; lines = c["sleep_low_c"]; line = lines[("shore" if s["shore_ok"] is True else "battery") + str(units)] if room_unit else lines["none"]; hr = now / 3600 % 24
        T = CFG["trays"]      # in strong wind the warm trays under the outdoor units hold less frost than the units
        gusty = s["wind"] is not None and s["wind"] >= T["wind_m_s"]; self.nvm["tray_wind_s"] = T["wind_s"] if gusty else max(0.0, self.nvm.get("tray_wind_s", 0.0) - self.nvm["gap"])      # counted down, so a clock set back forgets no gust
        self.nvm["tray_word_s"] = min(1e6, self.nvm.get("tray_word_s", 0.0) + self.nvm["gap"]) if s["wind"] is None or gust_told(s) is None else 0.0      # a short silence of meter or server wakes nobody. Kept through a restart
        said_gust = self.forecast(s)[0] or 0.0; self.nvm["tray_gust"] = said_gust if 9 <= hr < 10 else max(said_gust, self.nvm.get("tray_gust", 0.0))      # the strongest word for the night counts on until 9 h, also a typed one that has grown old
        if self.nvm["tray_word_s"] >= c["no_word_s"] or self.nvm["tray_wind_s"] > 0 or self.nvm["tray_gust"] >= T["wind_m_s"]: line = max(line, T["wind_c"])
        # `home`: only the knob itself, at Away, says that nobody is here
        # for the sirens a unit that rests for its drain excuses its own absence and no other's: it comes back by itself when it gets cold. When no unit has power, nothing excuses
        alive = {"rooms": room_unit and not rests["rooms"], "garden": g_ok and not rests["garden"] and (room_unit and not rests["rooms"] or self.garden_power(s, shed_b, strict, True))}; there = (alive["rooms"] or rests["rooms"]) + (alive["garden"] or rests["garden"]) if any(alive.values()) else 0
        if self.hold("garden_wire", now, s["garden_unit_runs"] is None, c["night_wire_s"]) and mode != "TRAVEL": alarms.append("the wire that tells whether the garden unit runs is broken: a dead garden unit would stay unseen")
        if self.hold("night_wire", now, s["night"] is None, c["night_wire_s"]) and mode != "TRAVEL": alarms.append("the wire of the night timer and the bed switch is broken: it counts as night all day, so the diesel heater stays off")
        if idle_g and mode != "TRAVEL": alarms.append("the garden unit was asked for heat and stands, although its wire says that it is well: count on no heat from it")
        count = "count on the rooms unit alone" if room_unit and not rests["rooms"] else "count on no climate unit"
        if home and self.nvm.get("trial_open") and not idle_g and not blind and s["gu_ok"] is True and not c["garden_trial_h"][0] <= hr < c["garden_trial_h"][1]: alarms.append("the garden unit could not be tried this evening: " + count + " tonight")
        if blind and mode != "TRAVEL": alarms.append("the garden unit rests, because a broken wire hides whether the hob is on: have the wire of the hob's contactor mended. Until then " + count)
        if self.hold("out_wire", now, s["t_out"] is None, c["night_wire_s"]) and mode != "TRAVEL": alarms.append("the outdoor thermometer is silent, so nobody would see frost come: read another one, and at 3 C or colder nobody stays aboard")
        if self.hold("seen_jam", now, s["btn_seen"] is not False, c["seen_jam_s"]): alarms.append(SEEN_JAM)
        if rests["rooms"]: self.nvm["unseen"] = True
        elif on and heats and not weak: self.nvm["unseen"] = False
        out_t = s["t_out"]; low = s["forecast_low"]; high = s["forecast_high"]; gust = gust_told(s); tied = (s["straps_on"] or 0) >= 6; t_cold = None if out_t is None else out_t if low is None else min(out_t, low); cold_out = t_cold is None or t_cold < c["hot_season_c"]; frosty = t_cold is None or t_cold < CFG["power"]["night_cold_c"]
        both = home and rests["rooms"] and g_ok and not self.garden_power(s, shed_b, strict, True)
        if both: alarms.append("both climate units stand, one rests for its drain and the other gets no power from a low battery: empty the funnel today, half an hour later the rooms unit works again")
        if home and units < 2 and not both and cold_out and not fans_dead and not slow_fan: alarms.append(f"a climate unit is out: sleep here only when the night stays above {line} C" if units else "both climate units are out: do not sleep here")
        # the evening before: reasons not to sleep here. The house never says that sleeping is all right; the green lamps of the cold night alarm (ICD-13) belong to that device alone
        ok_c = line + c["forecast_error_k"]; door_open = s["bed_door_shut"] is False; lvl = {h: min(s[f"soc_bms_{h}"] or 0, s[f"soc_shunt_{h}"] or 0) for h in "ab"}; charged = min(lvl.values()) >= c["bedtime_full"]
        row = c["bedtime_kwh"][max(k for k in c["bedtime_kwh"] if k <= low)] if low is not None else None; enough = row is None or s["shore_ok"] is True or all((lvl[h] - CFG["power"]["last"]) * (s[f"cap_kwh_{h}"] or 0) >= x + c["bedtime_floor_kwh"] for h, x in zip("ab", row))
        bedtime = not 7 <= hr < 22      # the two sums about the battery look ahead to the whole night: made in the evening and kept until morning. People who come home at night get them once
        power = (["both battery halves must be at 90% at bedtime"] if (hr >= c["bedtime_from_h"] or hr < 7) and s["shore_ok"] is True and not charged else []) + ([f"both battery halves must be at {c['bedtime_full_battery']:.0%} at bedtime without shore power"] if (hr >= c["bedtime_from_h"] or hr < 7) and s["shore_ok"] is not True and min(lvl.values()) < c["bedtime_full_battery"] else []) + (["not enough in the battery for this night"] if (hr >= c["bedtime_from_h"] or hr < 7) and not enough else [])
        if not home: self.nvm.pop("power_no", None)
        elif not bedtime or "power_no" not in self.nvm: self.nvm["power_no"] = power
        elif s["shore_ok"] is True and charged: self.nvm["power_no"] = []      # it has filled at the post since
        no = (["the knob stands on Maintenance"] if s["knob"] == "MAINT" else []) + (["no forecast"] if None in (low, gust, high) else []) + (["the wind sensor is broken"] if s["wind"] is None else []) + self.nvm.get("power_no", []) + ([f"low of {round(low)} C, limit {ok_c} C"] if low is not None and low < ok_c else []) + ([f"{CFG['trays']['stay_c']} C or colder before the warm trays are tested"] if (lambda x: x is not None and x <= CFG["trays"]["stay_c"])(self.lowest(out_t, low, now)) and not CFG["trays"]["cold_tested"] else []) + ([f"gusts of {round(gust)} m/s, limit {c['wind']['night']}"] if gust is not None and gust > c["wind"]["night"] else []) + ([] if tied else ["not all six straps are on"]) + ([f"high of {round(high)} C, limit {c['stay_high_c']} C"] if high is not None and high > c["stay_high_c"] else []) \
            + (["a battery does not tell its hottest cell"] if None in (s["cell_max_a"], s["cell_max_b"]) else ["a battery is too warm"] if max(s["cell_max_a"], s["cell_max_b"]) >= CFG["power"]["cell_warn_c"] else []) + (list(s["under_faults"]) if s["under_faults"] is not None else ["the siren board for fire outside is silent"]) + (["driven less than an hour ago, or nobody knows: wait, then hold a hand near each hub"] if s["parked_s"] is None or s["parked_s"] < CFG["under_house"]["wait_after_drive_s"] else []) \
            + ([] if door_open else ["the bed's smoke door does not stand open"]) + ([] if s["airflow_bed"] is True else ["the bed fan gives no air"]) + ([] if s["co2_bed"] is not None else ["the carbon dioxide alarm at the bed is dead"]) + ([] if s["smoke_fault"] is False else ["a smoke sensor is broken"]) + (["a gas fan at a climate unit gives no air"] if lost else []) + (["the room unit has rested for its drain and has still to be seen heating"] if cold_out and self.nvm.get("unseen") else []) + [f"no self-check today: {n}" for k, n in SELFCHECK.items() if s[k] is None or s[k] > c["selfcheck_h"]]
        mild = no == ["no forecast"] and out_t is not None and out_t > c["mild_out_c"]
        if home and no and (hr >= 15 or hr < 7 or self.nvm.get("hour_unknown")): alarms.append(("no forecast for tonight, look it up before you sleep here" if mild else "DO NOT SLEEP HERE TONIGHT: " + "; ".join(no)))
        if home and s["shore_ok"] is not True and not c["night_switch"] and True not in (s["frame_live"], s["frame_live_2"]) and (hr >= 15 or hr < 7 or self.nvm.get("hour_unknown")): alarms.append("nobody sleeps here on battery before the night switch is built")      # live, outside the frozen sum, so also after shore power is lost late (SYS-006, DEC-068). It gives no advice, and beside a live frame it says nothing. A line and a lamp without a chirp: it stands every evening off the grid, and a chirp would hide others
        if not asleep or not home or s["shore_ok"] is True: self.nvm["on_post"] = bool(asleep and home and s["shore_ok"] is True)
        if self.hold("post_lost", now, self.nvm.get("on_post") is True and s["shore_ok"] is not True, c["post_lost_s"]) and not em - {"person"} and s["heat_stop"] is not True and True not in (s["frame_live"], s["frame_live_2"]) and not any(SENDS_OUT.search(a) for a in alarms): alarms.append("outside power has failed in the night: " + ("turn the night switch to battery, or the water valves go on from it" if c["night_switch"] else "the house runs on its battery now"))
        if s["wind"] is None: alarms.append("wind sensor broken: nobody is woken by strong wind")
        wake = home and (asleep or self.nvm.get("waking") is True)
        if self.hold("deep", now, wake and cold_out and (out_t is not None and out_t < line or not room_unit and not (rests["rooms"] and alive["garden"]) and (t is None or t < heat - 2)), 60): alarms.append((f"TOO COLD OUTSIDE FOR WHAT STILL WORKS, WAKE UP and leave: colder than {line} C" if room_unit else "THE ROOM UNIT IS OUT, WAKE UP and leave: too little keeps the rooms warm") + ". Turn the knob to Away as you go")
        alarms += self.wind_now(now, s, asleep, home, mode == "TRAVEL", em)
        coming = self.wind_coming(now, s, asleep, True in (s["frame_live"], s["frame_live_2"])); alarms += coming if home and not any("STRONG WIND" in a for a in alarms) and not (set(em) - {"person"} and "STRONG WIND" not in "".join(coming)) else []
        if home and s["straps_set"] is True and not tied: alarms.append(("A STRAP IS LOOSE, WAKE UP" if asleep else "a strap is loose") + ": the lower wind limit counts now, and nobody sleeps here. Look at it only in calm weather" * (True not in (s["frame_live"], s["frame_live_2"])))
        # the bed's smoke door has fallen shut without an alarm: almost no air reaches the bed. Its own sounder says so without software
        shut_bed = self.hold("bed_door", now, mode != "TRAVEL" and not em - {"person"} and s["bed_door_shut"] is True, c["bed_door_s"])
        # until the trays have passed a cold test (reports/gate-3/meltwater.md, tray-fit.md) thaw water may freeze on the steps: nobody stays aboard. A chirp by day and night, no siren: with warm trays the way out is dry, and a siren on every winter evening would teach people to sleep through it. Beside a live frame it says nothing, because there people stay inside
        known = self.lowest(out_t, low, now); self.nvm["too_cold"] = known is not None and known <= T["stay_c"] + T["stay_off_k"] * bool(self.nvm.get("too_cold")) and not T["cold_tested"]
        if home and self.nvm["too_cold"] and True not in (s["frame_live"], s["frame_live_2"]): alarms.append(f"NOBODY STAYS ABOARD, {T['stay_c']} C or colder is measured or forecast before morning: pack today and sleep in a warm building, until the warm trays at the rear have passed their cold test")
        alarms += self.warm_trays(now, s, rests, home, None if out_t is None else known, mode == "TRAVEL")
        if self.hold("no_word", now, home and (low is None or self.forecast(s)[0] is None), c["no_word_s"]): alarms.append("no forecast of wind and cold arrives: look up the highest gust and the lowest temperature until tomorrow morning, and look again before the evening")
        self.nvm["gust_gone"] = 0.0 if gust_told(s) is not None else min(1e6, self.nvm.get("gust_gone", 0.0) + self.nvm["gap"])      # a word that somebody has typed since the server's gust went counts while it is fresh
        if self.hold("no_gust", now, home and low is not None and gust_told(s) is None and not (self.forecast(s)[1] is not None and self.nvm.get("gust_gone", 0.0) > (s["forecast_wind_age_h"] or 0.0) * 3600), c["no_gust_s"]): alarms.append("the home server tells the temperature and no believable gust: look up the highest gust until tomorrow morning and type it in")      # beside an older typed word nobody would miss it
        if shut_bed: alarms.append(("THE BED DOOR IS SHUT AND NO ALARM STANDS, WAKE UP" if asleep else "the bed door is shut and no alarm stands") + ": no fresh air reaches the bed. " + ("Smoke outside: the windows stay shut. Look through the pane, push the door back until its magnet holds it, or get up and leave" if s["smoke_out"] is True else "Latch a bed window wide, look through the pane, then push the door back until its magnet holds it. Until then nobody sleeps there"))
        # the panel alone ends an alarm. When it breaks for good before that, the heating and the fans stay off, on purpose: nobody can know any more whether the danger is over
        if self.hold("panel_gone", now, bool(em - {"person"}) and bus.get(now, "emergency") is None, 60): alarms.append("HEATING IS OFF AND STAYS OFF: the panel by the door has broken after an alarm, and no press can end that. Nobody sleeps here. Whoever looks after the controls has to replace the panel, look for the cause of the alarm and then press the reset")
        if s["bed_door_shut"] is None: alarms.append("nobody knows whether the bed door stands open: its contact is broken")
        if mode != "TRAVEL" and (s["co2_bed"] or 0) > c["co2_bed_wake"] and not em - {"person"} and s["smoke_out"] is not True: alarms.append("STALE AIR AT THE BED" + (", WAKE UP" if asleep else "") + ": latch a bed window wide until the meter is under 1,500 ppm")
        if s["co2_bed"] is None: alarms.append("the carbon dioxide alarm at the bed is dead: nobody sleeps there")
        # a unit that stops in a cold night wakes people, also when the weather still allows it. The reset button says: seen, we stay, and only counts while the limit for what is left allows it
        if not wake: self.nvm["units_were"] = there
        else: self.nvm["units_were"] = there if self.pressed(s["btn_alarm"], "unit_btn") and room_unit and out_t is not None and out_t >= line else max(there, self.nvm.get("units_were", there))
        unit_gone = self.hold("unit_gone", now, wake and frosty and not fans_dead and not slow_fan and there < self.nvm["units_were"], 60)
        if unit_gone: alarms.append(f"A CLIMATE UNIT HAS STOPPED, WAKE UP: from now on sleep here only above {line} C outside")
        needed = bool(run and m["backup"]); odd = [w for w in ("win_bath", "door") if s[f"{w}_1"] is None or s[f"{w}_1"] != s[f"{w}_2"]]
        if c["diesel_fitted"] and self.hold("odd", now, bool(odd), 10): alarms.append(f"the two contacts of {' and '.join('the bath window' if w == 'win_bath' else 'the entrance door' for w in odd)} do not agree: the diesel heater will not start")
        # with people aboard only a hand on its button starts the heater, once for each start; by itself it starts only behind the hard-wired key "house empty". Both are relays of their own, SAF-23
        permit = c["diesel_fitted"] and (s["house_empty"] is True or s["burner_hand"] is True); run = needed and not stop_heat and not asleep and permit
        if c["diesel_fitted"] and (needed or save) and not permit and not asleep and not stop_heat and mode != "TRAVEL" and (s["lvl_fuel"] or 0) > .05: alarms.append("COLD: START THE DIESEL HEATER BY HAND, only while everybody is awake" if home else "COLD: THE DIESEL HEATER IS LOCKED, the key \"house empty\" is not turned")
        # no diesel while people sleep: if the climate units cannot hold the rooms, people must wake and go. Counted from the same limits that would have started the heater
        bed = s["t_room2"] if s["t_room2"] is not None and -30 < s["t_room2"] < 60 else t
        if self.hold("cold_night", now, wake and (bed is None or bed <= c["bed_wake_now_c"]), 60) or self.hold("cool_bed", now, wake and bed is not None and bed <= c["bed_wake_c"], c["bed_wake_s"]): alarms.append("NOT WARM ENOUGH, WAKE UP and leave. Turn the knob to Away as you go" + (": the diesel heater stays off while people sleep, the key \"house empty\" lets it keep the pipes warm" if c["diesel_fitted"] else ""))
        if fans_dead: alarms.append(fan_words(two_dead, asleep, mode == "TRAVEL", frosty))
        self.nvm["slow_ask"] = bool(slow_g or slow_fan)
        if slow_g: alarms.append("GARDEN UNIT SWITCHED OFF, its fan blows too slowly: a leak in front of it could burn. Have its fan step looked at, then press the reset")
        if slow_fan: alarms.append("ROOM UNIT SWITCHED OFF, its fan blows too slowly: a leak in front of it could burn. Have its fan step looked at, then press the reset" + (". WAKE UP and leave, nothing else warms the rooms" if wake and cold_out else ""))
        if self.hold("bed_air", now, mode != "TRAVEL" and not stop_fans and s["smoke_out"] is not True and s["airflow_bed"] is not True, 120): alarms.append("NO FRESH AIR AT THE BED" + (", WAKE UP" if asleep else "") + ": open the bed door, the bed fan has failed")
        self.nvm["waking"] = any("WAKE UP" in a and "STALE AIR" not in a for a in alarms) and (asleep or not seen)
        if s["test_days"] is None or s["test_days"] > c["test_every_days"]: alarms.append("MONTHLY TEST IS DUE: press every alarm, look at every relay lamp, blow at every sensor. A part that has died in silence shows only there")
        if run != was: self.nvm["backup"] = run; self.nvm["backup_t"] = now; self.nvm["backup_fail"] = fail
        if c["diesel_fitted"] and (s["lvl_fuel"] is None or s["lvl_fuel"] < .3): alarms.append("backup heater fuel low: refill")
        if run and not burn: alarms.append("backup heater on: main heating is not keeping up")
        # fresh air
        co2 = [v for v in (s["co2_a"], s["co2_b"]) if v is not None and 300 <= v <= 20000]
        worst = max(co2) if co2 else 1e9
        if len(co2) < 2 or max(co2) - min(co2) > 400: alarms.append("carbon dioxide sensors disagree")
        air = m["air"] if mode == "TRAVEL" else max(m["air"], 1.0 if worst > c["co2_boost"] else 0, 1.7 if worst > 1.4 * c["co2_boost"] else 0)
        if mode != "TRAVEL" and worst > c["co2_alarm"]: alarms.append("stale air: open a window")
        weak = lambda f: f is None or f < c["fresh_min_l_s"]
        fan2 = air > 1 or (mode != "TRAVEL" and self.hold("fan", now, weak(s["airflow1"]), 60))
        gone = min(300.0, max(0.0, now - self.held.get("air_t", now))); self.held["air_t"] = now; none = mode != "TRAVEL" and weak(s["airflow1"]) and weak(s["airflow2"])
        self.held["noair"] = min(3600.0, max(0.0, self.held.get("noair", 0.0) + (gone if none else -gone)))      # minutes add up, so short gusts do not start the count again
        if none and s["smoke_out"] is not True and self.held["noair"] >= 300: alarms.append("NO FRESH AIR, BOTH FANS STAND STILL: if you do not know why, everybody goes outside now, do not stop to air" if not stop_fans else "NO FRESH AIR: the fans wait for a person")
        if fan2 and air <= 1: alarms.append("main fresh-air fan has failed")
        daily = mode != "TRAVEL" and c["fan2_test_h"] * 3600 <= now % 86400 < c["fan2_test_h"] * 3600 + 180; fan2 = fan2 or daily      # the spare fan runs three minutes a day, or nobody would know that it is dead
        if stop_fans or (em and road): air, fan2 = 0.0, False
        if fan2 and self.nvm.get("fan2_on") and self.hold("spare", now, weak(s["airflow2"]), 90): self.nvm["spare_dead"] = True
        elif not weak(s["airflow2"]): self.nvm["spare_dead"] = False
        if not fan2: self.hold("spare", now, False, 90)
        self.nvm["fan2_on"] = fan2
        # the garden fan carries damp air out of the garden, day and night. It stops first at every gas, smoke or silent leak sensor
        flap, garden_fan, flap_say = self.garden_air(now, s, mode != "TRAVEL" and gas_still(s, em) and not stop_fans and not lost and not fans_dead and s["smoke_out"] is not True and shed_b < 3); alarms += flap_say if mode != "TRAVEL" else []
        if self.nvm.get("spare_dead"): alarms.append("the spare fan gives no air: have it repaired, do not sleep here with one fan")
        # moisture
        out_one = self.hold("unit_out", now, s["ac_ok"] is not True or s["gu_ok"] is not True, d["lamps_low_s"])
        dry = (damp or damp_g) and rested and t is not None and t >= max(d["room_min_c"], heat - (1.0 if s["ac_ok"] is True else 0.0)) and (shed_b < 1 or shed_b < 2 and s["shore_ok"] is True) and to is not None and to >= d["unit_min_out_c"] and s["gu_ok"] is True and not only["garden"] and not rests["garden"] and not fans_dead and not slow_g and not stop_fans
        if not d["air_hours"][0] <= hr < d["air_hours"][1]:      # at night the garden's unit is heard at the pillow: at most night_s of drying in each hour
            hour, used = self.nvm.get("dry_night", (0, 0.0)); used = used if hour == int(now // 3600) else 0.0; dry = dry and used < d["night_s"]; self.nvm["dry_night"] = (int(now // 3600), used + self.nvm["gap"] * bool(dry))
        dry = dry and not self.held.get("garden_warm_ask"); gu_mode = "dry" if dry else "cool" if hot_wish and not only["garden"] else "heat"; cools = s["garden_unit_cools"] is True
        gu_c = None if gu_mode == "dry" else c["garden_try_c"] if gu_mode == "heat" and self.held.get("garden_warm_ask") else (heat if rests["rooms"] or not room_unit else min(heat, c["garden_unit_c"])) if gu_mode == "heat" else hot_to      # it comes to help when one unit is too weak, and it takes over when the rooms unit rests or fails
        gu_send, wrong = self.send(now, "garden", (gu_mode, gu_c), s["gu_ok"] is True and not rests["garden"], cools or gu_mode == "heat", cools and gu_mode == "heat")
        if wrong: alarms.append("THE GARDEN UNIT COOLS ALTHOUGH IT MAY NOT: set it to heating with its remote, or switch it off" + (", its drain is full and water runs over" if only["garden"] else ""))
        if self.hold("coil", now, gu_mode in ("dry", "cool") and s["garden_unit_runs"] is True and not cools, c["coil_s"]) and mode != "TRAVEL": alarms.append("the garden unit was asked to dry or cool, it runs and its coil stays warm: look at its remote, its gas and the thermometer on the coil. While that wire is broken nobody notices cooling into a full drain")
        x = steam(to, s["rh_out"]); drier = x is not None and t is not None and rh is not None and x < steam(t, rh)
        fast = rh is not None and rh > d["air_from"] and d["air_hours"][0] <= hr < d["air_hours"][1] and drier and rested and shed_b < 2 and not stop_fans and s["smoke_out"] is not True and to >= d["air_min_c"] and (to >= 0 or s["shore_ok"] is True)      # below frost the preheater keeps the core free of ice, and it runs on outside power only
        step = PARAMS["air"]["exchanger_damp"]["value"] / PARAMS["air"]["fresh_air"]["value"] if fast else 1.0; step = (step + 1) / 2 if fast and to < d["air_half_c"] else step
        calm_fire = not run and s["burner_on"] is False and not stop_fans          # hood, shower fan and mushroom fan pull air out: never with the burner (SAF-23; the mushroom fan by climate's stricter rule)
        hood = bool(m["hood"] and s["win_desk"] and calm_fire); wet = (damp or damp_g) and not dry and not fast
        if s["exch_tray_dry"] is not True and mode != "TRAVEL": alarms.append("water in the tray of the fresh-air exchanger, or its wire is broken: empty it. The exchanger runs on")
        if out_one and m["lamps"] and home: alarms.append("the garden dries badly with one climate unit: its lamps stay at their winter step until the other is repaired")
        # button SMOKE OUTSIDE (N-36): a relay of its own stops every fan; here the vent shuts and the panel says what to do
        shut = s["smoke_out"] is True
        if shut:
            self.nvm["smoke_out_s"] = self.nvm.get("smoke_out_s", 0.0) + self.nvm["gap"]; worst_bed = max(worst if co2 else 0, s["co2_bed"] or 0)
            alarms.append("SMOKE OUTSIDE: get ready, leave while the way is clear. Shut all windows and the hand vent")
            if self.nvm["smoke_out_s"] > c["smoke_out_s"] or worst_bed > c["smoke_out_co2"]: alarms.append("AIR IS USED UP, EVERYONE LEAVE NOW")
            elif worst_bed > c["co2_alarm"]: alarms.append("Air is getting stale. If you cannot leave safely yet: open the bed window wide on the side away from the smoke")
        else: self.nvm.pop("smoke_out_s", None)
        # who may stay here alone (N-46), said for an hour after the knob goes to Away
        if mode != "AWAY": self.nvm["not_away"] = now
        elif now - self.nvm.get("not_away", -1e9) < 3600 and (s["forecast_high"] is None or s["forecast_high"] >= c["alone_max_c"] or low is None or low < 0): alarms.append("NOBODY ALONE HERE: no pet and no person who needs help stays alone, 25 C or more or frost is forecast, or there is no forecast")
        if mode == "AWAY" and now - self.nvm.get("not_away", -1e9) < 3600 and (low is None or low < 0) and s["water_drained"] is not True: alarms.append("FROST IS FORECAST: drain the water before you go")
        # an alarm in a house that nobody comes back to: how long until it freezes, from the coldest of now and the forecast
        if (stop_heat or s["heat_stop"] is True) and t is not None:
            cold = min(v for v in (to, low) if v is not None) if (to, low) != (None, None) else -30.0; left = 0.0 if t <= 5 else c["cool_tau_h"] * math.log((t - cold) / (5 - cold)) if cold < 5 else None
            if left is not None: alarms.append(f"HEATING IS OFF after the alarm until a person resets it at the house: about {left:.0f} hours until 5 C (around {(hr + left) % 24:.0f} h), then things freeze. The water is " + ("drained" if s["water_drained"] is True else "NOT DRAINED"))
        if mode == "ARRIVAL" and self.hold("arrival", now, True, c["arrival_remind_s"]): alarms.append("Arrival is still on: finish its list, then turn the knob")
        elif mode != "ARRIVAL": self.hold("arrival", now, False, 1)
        # heat, first alarm: cooling lost in the hot season, or any room over 28 C whatever the season. Not knowing counts as hot
        if to is not None and (to > c["hot_season_c"] or ("hot_t" not in self.nvm and to > c["hot_unknown_c"])): self.nvm["hot_t"] = now
        hot = to is None and (high is None or high > c["hot_season_c"]) or now - self.nvm.get("hot_t", -1e9) < c["hot_season_days"] * 86400; risk = False
        saving = shed_a >= 3 and t is not None and t < 26 and to is not None and to < 24                 # the battery plan has switched the unit off and nobody needs it now
        rooms = [v for v in (s["t_room1"], s["t_room2"]) if v is not None and -30 <= v <= 60] or [v for v in (s["t_room3"],) if v is not None and -30 <= v <= 60]; top = max(rooms) if all(s[k] is not None and -30 <= s[k] <= 60 for k in ("t_room1", "t_room2")) else None; top = top if hot else t; slow = False      # hot season: the hottest room counts for the 30 minutes, and a failed thermometer as too hot. In the cold season one lying thermometer must not send people into the frost. The bath counts only when the others are gone: a shower is no heat wave
        if mode != "TRAVEL":
            lim = c["heat_warn_c"] - (.5 if self.held.get("warm") else 0); warm = not rooms or min(rooms) > lim or self.hold("one_room", now, max(rooms) > lim, c["one_room_s"]); self.held["warm"] = warm
            self.nvm["cook_s"] = self.nvm.get("cook_s", 0.0) + self.nvm["gap"] if hob_live(s) is True or self.nvm.get("hob_s", 0.0) > 0 else 0.0; cooking = 0 < self.nvm["cook_s"] < c["cook_max_s"]      # the hob's relay holds both units off while it is on and hot. Longer than any meal counts as a stuck contact, and as cooling lost
            slow = self.hold("late", now, want == "cool" and s["ac_on"] is not True and not cooking, c["cooling_late_s"]); risk = bool(warm or (hot and (s["ac_ok"] is False or rests["rooms"]) and not saving and not (rests["rooms"] and None not in (to, high) and max(to, high) < D["cool_out_c"])) or slow)
        if s["refr_fault"] is not False: alarms.append("a refrigerant sensor is dead: both climate units, the hob and the doorway fan stay off until it is repaired")
        gas_free = gas_still(s, em) and not lost and not fans_dead
        if s["ac_ok"] is None: alarms.append("room unit: wire of its fault contact broken")
        if risk: alarms.append("COOLING LOST OR ROOMS OVER 28 C: children, older, ill or pregnant people and pets leave now. Lower the garden screen. " + ("Open the garden doors and start the doorway fan. " if gas_free else "Keep the garden doors SHUT and the doorway fan OFF, there may be a gas leak. ") + "Everyone leaves at 28 C without cooling, or if it is not back in 30 minutes")
        if self.hold("cool_again", now, not risk, c["heat_clear_s"]): self.nvm.pop("risk_s", None)
        sure = s["ac_ok"] is not True or rests["rooms"] or slow or not rooms or min(rooms) > c["heat_warn_c"] - .5      # one lying thermometer warns, but it does not send everybody out of a house whose cooling works
        self.nvm["risk_s"] = self.nvm["risk_s"] + self.nvm["gap"] if "risk_s" in self.nvm else 0.0 if risk else None
        if self.nvm["risk_s"] is None: del self.nvm["risk_s"]
        lost_now = risk and (s["ac_ok"] is not True or rests["rooms"] or slow); out_c = c["heat_warn_c"] - (.5 if self.held.get("hot_out") else 0); self.held["hot_out"] = lost_now and bool(rooms) and (max(rooms) if hot else min(rooms)) >= out_c      # SAF-21: cooling lost and 28 C in any room, everybody at once. In the cold season one lying thermometer sends nobody into the frost
        now_top = max(rooms) if rooms else 99.0; t0, ref, falls = self.held.get("top", (now, now_top, False)); self.held["top"] = (now, now_top, now_top < ref - .1) if now - t0 >= 600 else (t0, ref, falls)      # a unit that runs and cools is cooling that is back, for example after a meal
        late = risk and sure and not (falls and s["ac_on"] is True and not lost_now and self.nvm.get("risk_s", 0) < c["leave_latest_s"] and not self.held.get("late_said")) and self.nvm.get("risk_s", 0) >= c["leave_after_s"] or self.held["hot_out"]; self.held["late_said"] = late      # once said it stands until the danger is over                      # counted from the first alarm, whatever the temperature
        if mode != "TRAVEL" and (late or (rooms and max(rooms) >= c["leave_at_c"] and min(rooms) >= c["heat_warn_c"] - 1)): alarms.append("EVERYONE LEAVE NOW: the rooms are over 30 C, or at 28 C without cooling, or the cooling has been off for half an hour")
        elif mode != "TRAVEL" and rooms and max(rooms) >= c["leave_at_c"]: alarms.append("ONE ROOM IS OVER 30 C: check it now, then leave if it is true")
        # garden vent: for damp, for stale air, and for heat when it is cooler outdoors. Saving water comes after both
        hob = hob_live(s) is not False or self.nvm.get("hob_s", 0.0) > 0; self.nvm["hob_s"] = c["hob_cool_s"] if hob_live(s) is True else max(0.0, self.nvm.get("hob_s", 0.0) - self.nvm["gap"])      # the garden unit blows over the hob. Second to the two relays that lock each other out
        need = worst > c["co2_alarm"] or (risk and t is not None and to is not None and to < t - 1); short = s["lvl_fresh"] is None or s["lvl_fresh"] < c["water_short"]
        damper = mode not in ("TRAVEL", "EMERGENCY") and not shut and to is not None and to > c["damper_min_out"] and (need or (rg is not None and rg > .80 and not short))
        # outside screens: down before the heat, in for wind and for the road
        shade = mode != "TRAVEL" and hot and (to is None or to > c["screens_out_c"] or (t is not None and t > cool - 1)); calm = s["wind"] is not None and s["wind"] < c["screens_wind_m_s"]
        if shade and calm and self.hold("screens", now, s["screens_down"] is not True, 120): alarms.append("HOT DAY: lower the outside screens now, by hand if they do not move")
        if "batt_gas" in em: down, down_g = self.nvm.get("screens_were", (False, False))      # no motor moves in battery gas
        else: down, down_g = self.nvm["screens_were"] = (shade and calm, shade and calm and risk)
        cold = mode != "TRAVEL" and ((t is not None and t < c["cold_warn_c"]) or (broken and to is not None and to < c["unit_min_out_c"]))
        if cold: alarms.append("NO HEAT: someone must come. After a smoke or carbon monoxide alarm the backup heater waits until a person resets it")
        g_may = bool(mode != "TRAVEL" and not road and self.garden_power(s, shed_b, strict, rests["rooms"] or not room_unit) and not stop_heat and not hob and s["refr_fault"] is False and not fans_dead and not slow_g); self.held["garden_ask"] = (gu_mode, gu_c, g_may)
        return {"danger": loud(alarms), "hp": want, "hp_send": send, "hp_keep": keep, "gu_mode": gu_mode, "gu_c": gu_c, "gu_send": gu_send, "garden_fan": garden_fan, "backup": bool(run), "fan1": min(air, 1.0) * step, "garden_flap": flap, "fan2": 1.0 if fan2 else 0.0, "dehum": dry, "damper": damper, "hood_ok": hood, "shower_ok": calm_fire and mode != "TRAVEL", "mush_ok": calm_fire and mode != "TRAVEL", "bed_fan": mode != "TRAVEL" and not stop_fans, "garden_follows_rooms": mode != "TRAVEL" and not room_unit and gas_free and not stop_heat and not em, "garden_unit": g_may,
                "screens": down, "screen_garden": down_g, "tell_out": risk or cold or two_dead or fans_dead and frosty, "leave_out": mode != "TRAVEL" and any("EVERYONE LEAVE" in a for a in alarms)}, {"t_room": t, "t_out": to, "calm_night": gust is not None and gust <= c["wind"]["night"] and "gust" not in self.nvm and self.nvm.get("coming", (0.0,))[0] <= c["wind"]["night"], "heat_risk": risk, "t_cold": t_cold, "low_told": low, "lamps_rest": risk, "damp_rest": wet, "lamps_low": out_one, "unit_needed": t is not None and t < 12 and (fuel_low or broken), "hp_hard": want != "off" and (to is None or to > CFG["power"]["heat_pump_hard_c"]), "clm_alarm": alarms, **self.boots(now)}


class Garden(Controller):
    name = "GDN"
    def feed_tank(self, now, s, bus, doser, alarms):
        """The garden's feed tank of 25 L (T-501, reports/gate-3/garden-draft12.md). A split tank runs into its pan and out of the house, and the top-up fills it again and again: so a top-up that ends in a full tank is counted, and a delivery wipes the count."""
        g = CFG["garden"]; n = self.nvm; full = s["feed_24"]; flow = (s["flow_garden"] or 0) > .3; runs = s["feed_runs"]
        n["ran_s"] = n.get("ran_s", 0.0) + n["gap"] if runs is True else 0.0; long = n["ran_s"] > g["feed_most_s"]      # a delivery empties the tank within five minutes: longer is a contact that lies
        if n["ran_s"] >= g["feed_ran_s"] and not long and not n.get("feed_leak"): n["top_ups"] = -1; n["top_l"] = 0.0; n["since_l"] = -g["feed_refill_l"]      # the refill after it is no top-up without a delivery
        if self.mode(now, bus) == "TRAVEL" or bus.get(now, "garden_drain") is True: n["top_ups"] = -1; n["top_l"] = 0.0; n["since_l"] = -g["feed_refill_l"]; n["feed_leak"] = False if self.mode(now, bus) == "TRAVEL" else n.get("feed_leak", False)      # it is emptied for the road or by hand, and the water controller says so itself
        if long: alarms.append("the contact of the garden's feed pump says for over ten minutes that it runs: its wire or the pump's relay is stuck, and a leaking feed tank would stay unseen. Have it looked at")
        n["since_l"] = n.get("since_l", -g["feed_refill_l"]) + (s["flow_garden"] * n["gap"] / 60 if flow else 0.0)      # a tank that loses water faster than a litre a minute is topped up without a pause
        if full is True: n["since_l"] = max(0.0, n["since_l"])      # it has been full once: the refill is over, from here on a few litres are enough
        if flow: n["top_l"] = n.get("top_l", 0.0) + s["flow_garden"] * n["gap"] / 60
        n["top_age"] = min(1e6, n.get("top_age", 0.0) + n["gap"])
        if self.hold("top_end", now, not flow, g["top_end_s"]):
            if n.get("top_l", 0.0) >= g["top_least_l"] and full is True: n["top_ups"] = min(n.get("top_ups", 0), 0 if n.get("top_age", 0.0) > g["top_apart_s"] else 99) + 1; n["since_l"] = min(n["since_l"], n["top_l"]) if n["top_age"] > g["top_apart_s"] else n["since_l"]; n["top_age"] = 0.0      # a little lost in days is no split tank
            if full is True or n.get("top_l", 0.0) < g["top_least_l"]: n["top_l"] = 0.0      # interrupted by a rest or a power cut: the rest of it belongs to the same top-up
        if self.pressed(s["btn_seen"], "btn_feed") and n.get("feed_leak"): n["top_ups"] = -1 if full is not True else 0; n["since_l"] = -g["feed_refill_l"]
        # the float alone, for the hours in which no water comes or the meter stands still: a tank that was full stays full until a delivery
        away = self.mode(now, bus) == "TRAVEL" or bus.get(now, "garden_drain") is True; n["dip_age"] = min(1e6, n.get("dip_age", 1e6) + n["gap"])
        if away or runs is not False or self.pressed(s["btn_seen"], "btn_dips"): n["stood"] = False; n["dips"] = 0; n["sag_s"] = 0.0
        elif full is True:
            if n.get("sag_s", 0.0) > 0 and n["dip_age"] > g["dip_apart_s"]: n["dips"] = (n.get("dips", 0) if n["dip_age"] < g["top_apart_s"] else 0) + 1; n["dip_age"] = 0.0
            n["stood"] = True; n["sag_s"] = 0.0
        elif n.get("stood"): n["sag_s"] = n.get("sag_s", 0.0) + n["gap"] * (full is False)
        if n.get("top_ups", 0) >= g["top_ups"] or n["since_l"] > g["top_most_l"] or n.get("dips", 0) >= g["dips"]: n["feed_leak"] = True
        elif n.get("top_ups", 0) <= 0 and n["since_l"] < g["top_most_l"]: n["feed_leak"] = False
        if n.get("sag_s", 0.0) > g["sag_s"] and not n.get("feed_leak"): alarms.append("the garden's feed tank was full and has fallen under 24 L without a delivery: it may leak. Look into its pan and at the floor under it, then press the seen button")
        if n.get("feed_leak"): alarms.append("the garden's feed tank was topped up again and again without a delivery: it may leak, and drinking water runs away unseen. No more water runs to it. Look into its pan, press the seen button, then the water reset")
        water = bus.get(now, "water_on") is True and "garden" not in (bus.get(now, "resting") or ())
        n["feed_low"] = 0.0 if full is True else min(1e6, n.get("feed_low", 0.0) + n["gap"] * (water and bus.get(now, "garden_drain") is not True and not (self.night(now, s) and s["shore_ok"] is not True)))      # asleep on battery its valve rests by wire (line 910)
        if n["feed_low"] > g["feed_low_s"] and not n.get("feed_leak"): alarms.append("the garden's feed tank stays under 24 L, or its float is broken: the dosing machine waits. Look at the top-up valve and the float")
        if self.hold("feed_wire", now, runs is None, CFG["leak"]["supply_s"]): alarms.append("the contact of the garden's feed pump is silent, a wire is broken: a leaking feed tank would stay unseen")
        if self.hold("feed_odd", now, runs is True and not doser, CFG["leak"]["supply_s"]): alarms.append("the garden's feed pump runs although this program holds it: its relay is stuck. Have it looked at")
    def step(self, now, s, bus):
        self.clock(now); back = self.back_for(s)
        g = CFG["garden"]; m = CFG["modes"][self.mode(now, bus)]; shed = {h: bus.get(now, f"shed_{h}", 1) for h in "ab"}; alarms = []; strict = bus.get(now, "strict") is True or bus.get(now, "lamps_rest") is True
        full = min(m["lamps"], CFG["modes"]["WINTER"]["lamps"]) if bus.get(now, "lamps_low") is True else m["lamps"]; lamp = {h: 0 if strict or bus.get(now, "damp_rest") is True else full * (1 if shed[h] == 0 else .5 if shed[h] == 1 else 0) * (6 <= now / 3600 % 24 < 22) * (s["shore_ok"] is True or not self.night(now, s)) for h in "ab"}      # one bank on each battery half
        t = s["t_garden"]
        self.nvm["warm"] = t is None or t >= (g["lamp_on_t"] if self.nvm.get("warm") else g["lamp_off_t"])
        if self.nvm["warm"] or sum(tray_dead(s).values()): lamp = {"a": 0, "b": 0}
        if t is None or t > g["lamp_off_t"]: lamp = {"a": 0, "b": 0}; alarms.append("garden too hot, or its thermometer broken: lamps off")
        lvl = s["lvl_garden"]; dry = lvl is None or lvl < .1
        if dry: alarms.append("garden tank low")
        spill = s["wet_garden"] is not False or s["wet_doser"] is not False
        if spill: alarms.append("PLANTS WITHOUT WATER: garden pumps stopped, water on the garden floor")
        pump = m["garden_pump"] and shed["b"] < 4 and not dry and not spill and now % g["flood_every_s"] < g["flood_for_s"] and back >= CFG["power"]["starts_s"]["garden"]
        if spill or now - self.nvm.get("wet_t", now) > g["dry_alarm_s"]: lamp = {"a": 0, "b": 0}      # no light on roots without water
        gone = "batt_gas" in self.kept(now, s, bus)      # battery gas: nothing that can spark, second to its own relays
        if gone: lamp = {"a": 0, "b": 0}; pump = False
        doser = bool(not gone and m["doser"] and s["bay_shut"] and not spill and shed["b"] < 2 and not strict and bus.get(now, "waste_full") is False and bus.get(now, "leak") == "")
        # "doser" is the emergency stop: it cuts the machine's feed pump, not its power, because a batch that loses power drains 16 to 33 L.
        # The everyday permit goes to a small unit between the loop level sensors and the machine, which says "loops full" without it. A started batch then ends in its own way
        # the machine drains into a can of its own (DEC-057). Its two floats and the switch under it act by wire; a broken wire counts as full
        if s["supply_a"] is True: self.nvm["fed"] = True
        elif s["supply_a"] is False and self.nvm.get("fed"): self.nvm["fed"] = False; self.nvm["batch"] = s["can_cut"] is not True or bool(self.nvm.get("batch"))      # kept in the memory that no restart clears. After a blackout the can's own relay asks the same of a person
        if self.pressed(s["btn_seen"], "btn_batch") and s["supply_a"] is True: self.nvm["batch"] = False
        for bad, text in ((bool(self.nvm.get("batch")) and s["supply_a"] is not True, "the dosing machine stands without its 24 V supply: it waits"), (bool(self.nvm.get("batch")), "the dosing machine stood without its 24 V supply: look at its batch, then press the seen button. Until then it waits"), (s["can_in"] is not True, "the dosing can is not in its place: the dosing machine stays off"), (s["can_13"] is not False and s["wet_doser"] is True, "ACID MAY BE ON THE FLOOR, EVERYONE LEAVE NOW: the dosing can is full and the floor at it is wet. Touch nothing, front door"), (s["can_13"] is not False, "THE DOSING CAN IS FULL AND MAY HOLD ACID: look from the door. Floor or drain wet: everybody out of the house. Dry: machine off, acid bottle out, and the can stays shut"), (s["can_9"] is not False, "the dosing can is nearly full: machine off, acid bottle out, and the can stays shut until its water has a way out of its own. Feeding waits"), (s["can_cut"] is not False, "the dosing machine has been cut off, by its can or by a power cut: look from the door how full the can is. Under its mark and dry around it: press the can's reset")):
            if bad: alarms.append(text); break
        room = not self.nvm.get("batch") and s["can_in"] is True and s["can_9"] is False and s["can_13"] is False and s["can_cut"] is False; doser = doser and room and not sum(tray_dead(s).values()) and not {"refr_rooms", "refr_garden"} & ({k for k in ("refr_rooms", "refr_garden") if s[k] is True} | set(bus.get(now, "emergency") or ())); day = g["doser_hours"][0] <= now / 3600 % 24 < g["doser_hours"][1]
        may = bool(doser and day and bus.get(now, "flushing") is not True); feed = may and s["feed_24"] is True      # a delivery of 20 L draws 22.5 from the feed tank and 0.7 stay in it, so it begins at 24 L only. Below that a started batch ends in its own way
        self.feed_tank(now, s, bus, doser, alarms); gave = (s["flow_garden"] or 0) > .3; step = min(300.0, max(0.0, now - self.held.get("t", now))); self.held["t"] = now
        self.nvm["unfed"] = 0.0 if gave or lvl is None or lvl >= g["loop_low"] else self.nvm.get("unfed", 0.0) + step * may      # the machine itself stays silent when its loop size is entered wrongly
        if self.nvm["unfed"] > g["unfed_s"]: alarms.append("loops low and nothing delivered: look at the dosing machine and its loop size")
        if gave and not may and self.hold("unasked", now, True, 900): alarms.append("water goes to the garden without a feeding permit: the permit contact or a valve is stuck")
        if not gave or may: self.hold("unasked", now, False, 900)
        if s["garden_flow"]: self.nvm["wet_t"] = now
        if now - self.nvm.setdefault("wet_t", now) > g["dry_alarm_s"] and not any("PLANTS" in a for a in alarms): alarms.append("PLANTS WITHOUT WATER: garden pump stopped, lettuce and basil may wilt within hours")
        return {"lamps_a": lamp["a"], "lamps_b": lamp["b"], "flood": bool(pump), "doser": doser, "feed_permit": feed}, {"feed_leak": bool(self.nvm.get("feed_leak")), "plants_dry": any("PLANTS" in a for a in alarms), "gdn_alarm": alarms, **self.boots(now)}


TANKS = {"fresh": PARAMS["water"]["tank_fresh"]["value"], "grey": PARAMS["water"]["tank_grey"]["value"], "waste": PARAMS["water"]["tank_waste"]["value"], "garden": PARAMS["water"]["garden_water"]["value"]}
LATCHES = ("door", "bed_window", "lounge_window", "desk_window", "kitchen_window", "garden_vent", "panel_rack_a", "panel_rack_b", "drawers", "fridge", "doser_bay", "battery_hatch")
STATES = {"jacks_up": "jacks up", "panels_in": "solar panels stowed", "screens_in": "outside screens in and locked", "shore_off": "shore cable off", "heater_cold": "backup heater off and cooled", "doser_empty": "dosing machine emptied and locked",
          "water_shut": "main valve shut and pump off", "breakaway_ok": "breakaway battery charged", "tyres_ok": "tyre pressures right"}
# SAF-50: every strap's travel place and every latch of the two steps that fold inside (DEC-097, lines 952, 955 to 957) has a two-way contact of its own, so that a cut or shorted line shows
STOWED = {**{f"strap_{i}": f"ground strap {i} in its travel holder" for i in range(1, 7)}, "step_latch_1": "front step inside, first latch locked", "step_latch_2": "front step inside, second latch locked", "step_latch_3": "rear step inside, first latch locked", "step_latch_4": "rear step inside, second latch locked"}
TO_CLEAR = {"smoke": "smoke", "fire_out": "fire outside", "co": "carbon monoxide", "batt_gas": "battery gas", "refr_rooms": "refrigerant in the rooms", "refr_garden": "refrigerant in the garden", "battery": "battery fault", "frame": "live frame, an electrician only", "cell_a": "battery A was at 45 C or more", "cell_b": "battery B was at 45 C or more"}      # SAF-45 and SAF-50: only a qualified person ends these, never a reset button, time or a restart
BY_HAND = ("hitch locked, chains and breakaway cable on", "lights and brakes tried", "nobody and no animal inside", "cargo where the plan says, at most 100 kg on the deck over the truck", "chocks and tie-downs off, walked once round",
           "both steps lie folded inside, nothing on or under them", "house level within half a degree while weighed", "both parts of every waste tank looked at and empty", "the load limit on the panel is the number on this truck's own door sticker")
STILL_AIR = "the wind meter stands still, and trees and flags stand still as well"      # asked only while the meter shows no wind for half an hour
CELLS = ("load_left_front", "load_left_rear", "load_right_front", "load_right_rear")


def departure(s, levels, confirmed=(), params=PARAMS):
    """List of (item, True / False / None for unknown, words). READY needs every item True. Unknown is never ready."""
    t = CFG["travel"]; lim = params["limits"]
    cap = lim["loaded_mass"]["value"]; lo, pin_max = lim["tongue_fraction_min"]["shown_min"], params["layout"]["tongue_load"]["shown_max"]       # what the scale may show, its error taken off
    r = []; add = lambda name, ok, words="": r.append((name, ok, words)); say = lambda x, d=0: "unknown" if x is None else f"{x:.{d}f}"
    c = [s[k] for k in CELLS]; pin = s["load_pin"]; known = pin is not None and all(v is not None and v >= 0 for v in c)
    total = sum(c) + pin + t["unsprung_kg"] if known else None                    # the cells sit above axles and wheels
    lv = levels or {}; litres = None if any(lv.get(k) is None for k in TANKS) else sum(lv[k] * v for k, v in TANKS.items())
    ticket = s["ticket_kg"] if s["ticket_age_days"] is not None and s["ticket_age_days"] <= t["ticket_days"] else None
    est = None if litres is None or ticket is None else ticket + litres
    add("weight", None if not known else total <= cap * (1 - t["weigh_error"]), f"{say(total)} kg, at most {cap * (1 - t['weigh_error']):.0f}")
    add("weight agrees with the last scale ticket", None if not known or est is None else abs(total - est) <= t["weigh_disagree"] * cap, f"ticket plus tanks {say(est)} kg")
    share = pin / total if known and total else None
    add("hitch load", None if share is None else share >= lo and pin <= pin_max, f"{say(share and 100 * share, 1)}%, at least {100 * lo:.1f}%, at most {pin_max} kg")
    side = [c[0] + c[1], c[2] + c[3]] if known else None; wheel = t["unsprung_kg"] / 4
    add("left and right wheels", None if not known else abs(side[0] - side[1]) <= t["side_share"] * max(sum(side), 1), f"within {100 * t['side_share']:.0f}%")
    add("each axle and wheel", None if not known else max(c) + wheel <= t["wheel_max_kg"] and max(c[0] + c[2], c[1] + c[3]) + 2 * wheel <= t["axle_max_kg"], f"{t['axle_max_kg']} and {t['wheel_max_kg']} kg")
    room = None if s["truck_payload_kg"] is None or s["truck_people_kg"] is None or s["truck_payload_kg"] > t["payload_most_kg"] or s["truck_people_kg"] < t["people_least_kg"] else s["truck_payload_kg"] - s["truck_people_kg"] - t["truck_cargo_kg"] - t["hitch_kit_kg"]
    add("truck can carry the hitch load", None if room is None or pin is None else pin <= room, f"{say(room)} kg left on its door sticker")
    for k, most in t["tank_l"].items(): add(f"{k} tank at road level", None if lv.get(k) is None else lv[k] * TANKS[k] <= most, f"{say(None if lv.get(k) is None else lv[k] * TANKS[k])} L, at most {most}")       # one by one: a sum would let 27 L of waste through
    for k in TANKS: add(f"{k} tank float down", s[f"low_{k}"], "a float of its own, not the level probe")
    for k, words in {**{k: k.replace("_", " ") + " latched" for k in LATCHES}, **STATES}.items():       # two-way contacts: exactly one of the two wires must be live
        a, b = s[f"{k}_yes"], s[f"{k}_no"]; add(words, None if a is None or b is None or a == b else a, "" if a != b else "contact broken")
    for k in BY_HAND: add(k, k in confirmed or None, "a person looks and presses")
    return r


class Trip(Controller):
    """What the travel controller and the panel both need: each keeps its own copy of what a person confirmed."""
    def hand(self, now, s, mode):
        if s["btn_confirm"]: self.nvm["by_hand"] = list(s["btn_confirm"]); self.nvm["by_hand_t"] = now
        moving = s["km_h"] is not None and s["km_h"] > CFG["travel"]["move_km_h"]
        if moving: self.nvm["by_hand_t"] = now
        if mode != "TRAVEL" or now - self.nvm.get("by_hand_t", -1e9) > CFG["travel"]["confirm_s"]: self.nvm["by_hand"] = []
        return self.nvm.get("by_hand", ()), moving

    def test_words(self):
        t = self.held.get("alarm_test"); return [] if t is None or not (t.phase or t.why) else [f"alarm test: {t.text() or t.why + '. Whatever sounded counts as a real alarm'}"]

    def dangers(self, now, s, em, alarms, bus, confirmed=()):
        """SAF-50: what keeps READY dark at once, as (item, True / False / None for unknown, words). Every line needs its own signal, and a signal that stands still for `fresh_s` counts as none.
        Runs in every mode, because the wind of the last half hour and a hot cell of last week count too. `em`: the alarms that stand, `alarms`: the panel's words, None when the panel is silent, `confirmed`: warnings that somebody has confirmed with "seen", so that they are silent."""
        c = CFG["ready"]; n = self.nvm; r = []; add = lambda name, ok, words="": r.append((name, ok, words))
        fresh = lambda k: s[f"{k}_age_s"] is not None and 0 <= s[f"{k}_age_s"] <= c["fresh_s"]; gap = n["gap"]
        # wind. Counted in seconds that this controller has really watched, so that a set clock, a restart or a drive proves nothing. On the road the meter reads the drive, not the weather
        w = s["wind"] if fresh("wind") and s["wind"] is not None and 0 <= s["wind"] < 90 else None; rolling = (s["km_h"] or 0) > CFG["travel"]["move_km_h"]
        most = c["gust_m_s"] * (1 - c["meter_error"]); slow = c["brake_test"] and (s["km_h"] or 0) <= c["brake_km_h"]; n["roll_s"] = n.get("roll_s", 0.0) + gap if rolling else n.get("roll_s", 0.0) if n.get("calm_s", 0.0) > 0 else 0.0
        n["calm_s"] = 0.0 if w is None or w > most or gap > c["gap_s"] or rolling and not (slow and n["roll_s"] <= c["brake_test_s"]) else n.get("calm_s", 0.0) if rolling else min(1e6, n.get("calm_s", 0.0) + gap)      # a short brake test at walking pace only halts the count, once the rule allows it
        n["still_s"] = 0.0 if w is not None and w >= c["turns_m_s"] else min(1e6, n.get("still_s", 1e6) + gap)
        told = lambda k: s[k] if s[k] is not None and fresh(k) and 0 <= s[k] < 90 and s[f"{k}_age_h"] is not None and 0 <= s[f"{k}_age_h"] <= c["forecast_h"] else None; now_f, trip_f = told("forecast_wind"), told("trip_gust")
        n["low_s"] = n.get("low_s", 0.0) + gap if w is not None and now_f is not None and w < c["meter_low_share"] * now_f else 0.0
        add("wind at the house", None if w is None else n["calm_s"] >= c["gust_window_s"], "the meter is silent" if w is None else f"over {most:.1f} m/s by a meter that may read low, on the road, or not watched, in the last 30 minutes. Wait")
        calm_seen = STILL_AIR in (self.nvm.get("by_hand") or ())      # a meter that shows no wind at all for half an hour is broken or the air stands: somebody looks at trees and flags
        add("wind meter healthy", None if w is None or now_f is None else n["still_s"] <= (c["meter_still_s"] if calm_seen else c["gust_window_s"]) and n["low_s"] <= c["meter_low_s"], "no fresh forecast to hold it against" if now_f is None else "it has stood still for half an hour, or it reads less than half of the forecast. Do trees and flags stand still, too? Then confirm it on the list" if n["still_s"] <= c["meter_still_s"] else "it has not turned for a day, or it reads less than half of the forecast")
        # the fire board's word on its battery and the tilt alarm both open for a moment in the board's daily self-test. A contact that has not moved for a day is stuck
        moved = n["moved"] = {k: 0.0 if s[k] is False else min(1e6, n.get("moved", {}).get(k, 1e6) + gap) for k in ("under_batt_ok", "tilt_ok")}
        add("fire board and tilt alarm moved in their daily test", max(moved.values()) <= c["fire_test_h"] * 3600 + 3600, "the contact of " + ("the fire board's battery" if moved["under_batt_ok"] >= moved["tilt_ok"] else "the tilt alarm") + " has not moved for a day: it is stuck, or its test is missing")
        add("forecast for the trip", None if trip_f is None or now_f is None else trip_f <= c["gust_m_s"] and trip_f >= now_f, "look up the highest gust of the whole trip, not older than 3 hours" if trip_f is None else f"gusts of {trip_f:.0f} m/s, at most {c['gust_m_s']}, and never less than the wind now")
        for k, words in STOWED.items():
            a, b = s[f"{k}_yes"], s[f"{k}_no"]; add(words, None if a is None or b is None or a == b or not fresh(k) else a, "contact broken or silent" if a == b or not fresh(k) else "")
        add("no strap pulls", None if s["straps_on"] is None or not fresh("straps_on") else s["straps_on"] == 0, "a strap is still tight, or its switch is broken")
        # the siren board for fire outside
        add("fire alarm for outside", None if s["under_faults"] is None or s["under_batt_ok"] is None or s["under_test_h"] is None or not fresh("under") else not s["under_faults"] and s["fire_out"] is False and s["under_batt_ok"] and 0 <= s["under_test_h"] <= c["fire_test_h"], "its board is silent, blind, on a weak battery or not tested today")
        # the batteries, by the hottest cell and by the maker's own contact. 45 C is remembered until a qualified person has cleared that battery
        hot = {}; packs = [s["batt_t_own"], s["batt_t_ours"]]; pack = max(packs) if all(v is not None and -40 < v < 200 for v in packs) else None; top = CFG["power"]["cell_leave_today_c"]      # no cell is colder than its pack, so a warm pack counts like a warm cell
        for h in "ab":
            x = s[f"cell_max_{h}"]; known = x is not None and -40 < x < 200; hot[h] = known and x >= top or s[f"cell_ok_{h}"] is False or any(v is not None and top <= v < 200 for v in packs)
            add(f"battery {h.upper()} cool", None if not known or not fresh(f"cell_max_{h}") or s[f"cell_ok_{h}"] is None or pack is None or x < pack - c["cell_below_pack_k"] else max(x, pack) < CFG["power"]["cell_warn_c"] and s[f"cell_ok_{h}"], f"its hottest cell must be known and under {CFG['power']['cell_warn_c']} C")
        # alarms: this controller's own wires, the panel's words, the two alarm boxes, the heat alarm
        live = [s["frame_live"], s["frame_live_2"]]; frame = True if True in live else None if None in live or not fresh("frame_live") or not fresh("frame_live_2") else False
        stand = sorted(set(em) - {"person"}); loudest = None if alarms is None else [a for a in alarms if level(a) >= 2]
        others = {n: bus.get(now, k) for n, k in SPEAKS.items() if n != "TRV"}; own = [f"controller {n} is silent" for n, a in others.items() if a is None] + [x for a in others.values() for x in a or () if level(x) >= 2] + (["water where it does not belong"] if bus.get(now, "leak") else [])      # asked by itself, so that a panel that says "nothing" hides nothing
        add("the other controllers report nothing", not own, "; ".join(a.split(":")[0] for a in own[:2]))
        add("every sensor for smoke, refrigerant and carbon monoxide works", None if s["smoke_fault"] is None or s["refr_fault"] is None or None in (s["co_low_rooms"], s["co_low_bed"]) else not s["smoke_fault"] and not s["refr_fault"] and max(s["co_low_rooms"], s["co_low_bed"]) < CFG["climate"]["co_warn_ppm"], "one is dead, or a meter shows carbon monoxide")
        wet = [s[f"wet_{z}"] for z in WET]; add("floors dry", False if True in wet else None if None in wet else True, "a floor strip is wet, or its wire is broken")
        air = [s["co2_a"], s["co2_b"], s["co2_bed"]]; add("carbon dioxide", None if None in air else max(air) <= CFG["climate"]["co2_alarm"], "a meter is dead" if None in air else "air the house first")
        add("no alarm stands", None if loudest is None else not em and not loudest, "the panel is silent" if loudest is None else "; ".join([TO_CLEAR.get(k, k) for k in stand] + [a.split(":")[0] for a in loudest][:2]) or "somebody asks for help")
        add("frame dead", None if frame is None else not frame, "a meter between frame and soil is broken" if frame is None else "THE FRAME IS LIVE")
        for k, words in {"box_quiet_1": "alarm box by the front door quiet", "box_quiet_2": "alarm box at the pillow quiet", "heat_quiet": "heat and cold alarm quiet", "tilt_ok": "tilt alarm quiet", "box_clean_1": "alarm box by the front door keeps no uncleared alarm", "box_clean_2": "alarm box at the pillow keeps no uncleared alarm"}.items(): add(words, None if s[k] is None or not fresh(k) else s[k], "it is silent, broken or in alarm" if "clean" not in k or s[k] is None else "something sounded, a qualified person has to clear it")
        # what a qualified person has to clear. A name counts at the moment it is given, and not while its cause is still there
        # the two alarm boxes have batteries of their own and keep what sounded while both controllers were dark; the wires of water at the batteries count in every mode, whatever the panel calls it
        there = {k for k in em if k in TO_CLEAR} | ({"battery"} if True in (s["batt_wet_a"], s["batt_wet_b"]) else set()) | ({"frame"} if frame else set()) | {f"cell_{h}" for h in "ab" if hot[h]}; given = set(s["btn_cleared"] or ()); new = given - self.held.get("cleared", given); self.held["cleared"] = given
        # the planned test of an alarm (DEC-064): a person at the house may clear what it set off, and nothing else. Each of the two controllers judges it by itself
        test = self.held.setdefault("alarm_test", alarm_test.AlarmTest()); passed = test.step(gap, s, not n.get("wait") and not there and not em and alarms is not None and s["box_clean_1"] is True and s["box_clean_2"] is True, None if alarms is None else [a for a in loudest if level(a) == 3 or a not in (confirmed or ())]); self.held["test_ok"] = (passed, now) if passed else self.held.get("test_ok"); k, at = self.held["test_ok"] or (None, 0.0)
        if k and (s[k] is not False or now - at > 30): self.held["test_ok"] = None      # the press also ends the alarm itself, one controller after the other
        elif k and k not in there: new = new | {k}
        add("no alarm test runs", s["test_open"] is None and not test.phase, test.text() or test.why or "the test switch is on")
        n["wait"] = sorted((set(n.get("wait", [])) - new) | there); add("nothing waits for a qualified person", not n["wait"], "; ".join(TO_CLEAR[k] for k in n["wait"]))
        return r


class Travel(Trip):
    name = "TRV"
    def step(self, now, s, bus):
        self.clock(now)
        mode = self.mode(now, bus); by_hand, moving = self.hand(now, s, mode); alarms = []
        em = self.kept(now, s, bus); bad = [(n, words) for n, ok, words in self.dangers(now, s, em, bus.get(now, "alarms"), bus, bus.get(now, "seen")) if ok is not True]      # watched in every mode
        missing = [n for n, ok, _ in departure(s, s["levels_raw"], by_hand) if ok is not True] + [f"{n}: {w}" if w else n for n, w in bad] if mode == "TRAVEL" or moving else ["knob at Travel"]
        loose = [n for n in missing if "latched" in n or "latch locked" in n or n in ("jacks up", "solar panels stowed")]
        if moving and (mode != "TRAVEL" or loose): alarms.append("STOP. No longer true: " + (loose[0] if loose else "house is in Travel mode"))
        if s["km_h"] is not None and s["km_h"] > CFG["travel"]["top_km_h"]: alarms.append(f"slow down to {CFG['travel']['top_km_h']} km/h")
        danger = sorted((em | set(bus.get(now, "emergency") or ())) - {"person"})      # its own wires, too: the panel may be dead
        if (mode == "TRAVEL" or moving or s["road_contact"] is True) and danger: alarms = ["STOP, EVERYBODY GET AWAY FROM TRUCK AND HOUSE: " + ", ".join(ON_THE_ROAD[k] for k in danger) + ". Do not go inside"]      # also when the truck stands: the cause is still there
        # cab_note is a small steady lamp without sound: look at the next stop
        return {"ready": mode == "TRAVEL" and not missing, "test_clear": (self.held.get("test_ok") or (None,))[0], "cab_warning": bool(alarms), "cab_note": mode == "TRAVEL" and bus.get(now, "plants_dry", True)}, {"missing": missing, "trv_alarm": alarms, **self.boots(now)}


class Panel(Trip):
    """Knob, buttons, lamps and buzzer by the door. It owns the mode. The server can only ask, and only with the knob on AUTO."""
    name = "PNL"
    def co_now(self, s): v = [s[k] for k in ("co_low_rooms", "co_low_bed") if s[k] is not None]; return "co" in self.nvm.get("emergency", []) and (len(v) < 2 or max(v) >= CFG["climate"]["co_warn_ppm"])      # reset by the readings of this moment; a dead meter does not read 0
    def step(self, now, s, bus):
        self.clock(now)
        knob = s["knob"]; was_em = self.nvm.get("emergency", []); kinds = [k for k in ALARMS if s[k] is True or (s[k] is None and k in was_em)]      # a wire that breaks during its own alarm clears nothing
        fault = [w for w, on in (("water in the case of battery A", s["batt_wet_a"] is not False), ("water in the case of battery B", s["batt_wet_b"] is not False), ("battery A has dropped out by itself", s["contactor_a_closed"] is not True), ("battery B has dropped out by itself", s["contactor_b_closed"] is not True)) if on]
        hot = [f"battery {h.upper()} has a cell over {CFG['power']['cell_out_c']} C" for h in "ab" if -40 < (s[f"cell_max_{h}"] or 0) < 200 and (s[f"cell_max_{h}"] or 0) >= CFG["power"]["cell_out_c"]]      # sends everybody out at Maintenance, too
        # the maker's own contact opens at 45 C. When the thermometer beside it tells of a cool battery, one of the two lies and nobody knows how hot it is: everybody out
        hot += [f"battery {h.upper()} is over {CFG['power']['cell_leave_today_c']} C by the maker's contact, but its thermometer says less: nobody knows how hot it is" for h in "ab" if self.hold(f"cell_lie_{h}", now, s[f"cell_ok_{h}"] is False and (s[f"cell_max_{h}"] is None or not CFG["power"]["cell_cool_c"] <= s[f"cell_max_{h}"] < 200), CFG["power"]["cell_lie_s"])]
        # one thermometer may read too low, and 54 C read 12% low looks like 47. Two things tell without it: a hot cell far above its own pack is a cell that fails, and a pack this hot has cells at least as hot. While people sleep above the battery, "today" means now
        P = CFG["power"]; packs = [v for v in (s["batt_t_own"], s["batt_t_ours"]) if v is not None and -40 < v < 200]; pack = max(packs) if packs else None; warm = {h: P["cell_leave_today_c"] <= (s[f"cell_max_{h}"] or 0) < 200 or s[f"cell_ok_{h}"] is False for h in "ab"}      # at this moment: a battery that cools down calls nobody out
        hot += [f"battery {h.upper()} has one cell far hotter than the rest" for h in "ab" if self.hold(f"cell_lone_{h}", now, warm[h] and pack is not None and s[f"cell_max_{h}"] is not None and pack + P["cell_apart_k"] <= s[f"cell_max_{h}"] < 200, P["cell_lie_s"])]
        hot += [f"both batteries' own thermometers show over {P['cell_out_c']} C"] * (pack is not None and pack >= P["cell_out_c"] and (len(packs) == 2 and min(packs) >= P["cell_out_c"] or any(warm.values())))
        hot += [f"battery {h.upper()} is over {P['cell_leave_today_c']} C and people sleep above it" for h in "ab" if knob not in ("AWAY", "TRAVEL") and True not in (s["frame_live"], s["frame_live_2"]) and self.above_hot(now, s, s[f"cell_max_{h}"], s[f"cell_ok_{h}"])]      # beside a live frame the word for today stays: the frame kills at once, and its alarm has woken them
        # a battery that has fallen silent, thermometer and contact alike, while an alarm box, which hears the maker's contact on wires of its own, has kept heat, gas or water at the batteries: it may still be hot
        mute = [h for h in "ab" if s[f"cell_max_{h}"] is None or s[f"cell_max_{h}_age_s"] is None or s[f"cell_max_{h}_age_s"] > CFG["ready"]["fresh_s"]]
        hot += [f"battery {h.upper()} has stopped telling its hottest cell and an alarm box remembers heat, gas or water at the batteries: nobody knows how hot it is" for h in "ab" if self.hold(f"cell_lie_box_{h}", now, h in mute and False in (s["box_cool_1"], s["box_cool_2"]), CFG["power"]["cell_lie_s"])]
        wet = s["batt_wet_a"] is not False or s["batt_wet_b"] is not False; a, b = CFG["power"]["maint_siren_h"]; dark = bool(self.nvm.get("hour_unknown")) or not b <= now / 3600 % 24 < a      # at Maintenance somebody may be at work on the battery: by day words and the buzzer, at night or with an unknown hour the whole alarm
        kinds += (["batt_gas"] if self.hold("gas_unknown", now, s["batt_gas"] is None, 10) else []) + (["battery"] if hot or fault and knob != "MAINT" or wet and dark else []) + (["person"] if s["btn_help"] else [])
        reset = self.pressed(s["btn_alarm"], "btn"); co_stop, co_warn = self.co_low(now, s)
        if co_stop and "co" not in kinds: kinds.append("co")
        # the siren board hears the same press and lets go a moment later: a press that found nothing but its siren counts for five more seconds
        if reset and kinds == ["fire_out"]: self.held["late_reset"] = now
        elif not kinds and now - self.held.get("late_reset", -1e9) <= max(5.0, self.nvm["gap"]): reset = True; self.held.pop("late_reset")
        if kinds: self.nvm["emergency"] = sorted(set(self.nvm.get("emergency", [])) | set(kinds))
        elif reset and not self.co_now(s): self.nvm["emergency"] = []
        em = self.nvm.get("emergency", [])
        crossed = (knob == "TRAVEL") != (s["road_contact"] is True)          # the knob's two contacts must tell the same story before the house shuts down for the road
        base = knob if knob in CFG["modes"] and knob not in ("EMERGENCY", "START") and not (crossed and knob == "TRAVEL") else self.nvm.get("base", "HOME")
        if knob == "AUTO":
            ask = bus.get(now, "server_ask", max_age=1e9)
            base = ask if ask in CFG["server_may_ask"] else (self.nvm.get("base") if self.nvm.get("base") in CFG["server_may_ask"] else "HOME")
        self.nvm["base"] = base; mode = "EMERGENCY" if em else base
        # second opinion on two things where one lying controller could hurt somebody: hidden leaks and the READY lamp
        by_hand, _ = self.hand(now, s, base); water_ok = trip_ok = True; c = CFG["leak"]
        supply = bool(bus.get(now, "water_on")) and (s["lvl_fresh"] is None or s["lvl_fresh"] > .03); tap = self.taps(now, s, supply, bus.get(now, "resting") or ())
        water_reset = self.pressed(s["btn_water"], "btn2")
        # the outlet's number, told by a person (DEC-096): it counts until the outlet's voltage goes, and then somebody tells it again
        if self.pressed(s["btn_post_30"], "btn_30") and bus.get(now, "shore_now") is True: self.nvm["post_30"] = True
        if bus.get(now, "shore_now") is not True: self.nvm["post_30"] = False
        if water_reset: self.nvm["tank_leak"] = False; self.nvm.pop("book", None)
        if SECOND_OPINION:
            if self.leak_signs(now, s, tap, c["flow_l_min"], c["second_opinion_s"], self.rinse_time(now, bus.get(now, "rinse") is True)): self.nvm["leak"] = True
            if water_reset: self.nvm["leak"] = False; self.nvm["idle_l"] = {}; self.held = {**{k: v for k, v in self.held.items() if k in PANEL_KEEPS or k.startswith("co_")}, "btn_long": True}      # forgets what it measured of the water, and nothing else
            for z in ZONES:
                if self.hold(f"over_{z}", now, self.held.get("over", {}).get(z, False), 60): self.nvm["leak"] = True      # the water controller should have rested that zone by now
            for k, zs in {"waste": ("kitchen", "toilet"), "grey": ("bath",)}.items():
                if self.hold(k, now, s[f"high_{k}"] is not False and sum(s[f"flow_{z}"] or 0 for z in zs) > .5, 15): self.nvm["leak"] = True
            water_ok = not self.nvm.get("leak")
        tank = self.tank_book(now, s, base == "TRAVEL")
        names = SPEAKS; alarms = [a for k in names.values() for a in bus.get(now, k, [])]
        alarms += [f"controller {c} is not answering" for c, k in names.items() if bus.get(now, k) is None] + ([f"leak: {bus.get(now, 'leak')}"] if bus.get(now, "leak") else []) + ([] if water_ok else ["water stopped by the panel: leak or full tank"]) + (["mode knob: contacts disagree"] if crossed else []) + [f"{k} alarm: wire to the panel broken. The siren and its relays still work" for k in ALARMS if s[k] is None] + (["a smoke sensor is broken or its wire is: replace it today"] if s["smoke_fault"] is not False else [])
        often = [n for n in (*names, "PNL") if (self.boots(now)["boots_PNL"] if n == "PNL" else bus.get(now, f"boots_{n}", 0)) >= CFG["restarts"]["most"]]      # it answers in between, so nothing else would name it
        alarms += ["the power has gone several times within an hour, and every controller started anew: look at plug and battery, nobody sleeps here until it stays"] if len(often) > 3 else [f"controller {n} starts again and again, and what it watches may go unsaid: nobody sleeps here until it has been looked at" for n in often]
        if self.hold("seen_jam", now, s["btn_seen"] is not False, CFG["climate"]["seen_jam_s"]) and SEEN_JAM not in alarms: alarms.append(SEEN_JAM)
        alarms += [a for a in ([TANK_TEXT] if tank else []) + self.wind_now(now, self.night_words(now, self.alive(s), bus), self.night(now, s), knob not in ("AWAY", "TRAVEL"), knob == "TRAVEL", set(em) | set(was_em)) if a not in alarms]      # its own look at two things that only one controller would tell
        coming = self.wind_coming(now, s, self.night(now, s), True in (s["frame_live"], s["frame_live_2"]))
        alarms += [a for a in coming if knob not in ("AWAY", "TRAVEL") and a not in alarms and not any("STRONG WIND" in b for b in alarms)]
        if "battery" in em: alarms = [a for a in alarms if "LEAVE TODAY" not in a]      # there is one advice only
        for h in "ab":
            age = s[f"cell_max_{h}_age_s"]
            if age is None or age > CFG["ready"]["fresh_s"]: alarms.append(f"battery {h.upper()} does not tell its hottest cell any more, its signal stands still: nobody sleeps here, have it looked at today")
            if s[f"cell_ok_{h}"] is None: alarms.append(f"battery {h.upper()}: the wire of the maker's {CFG['power']['cell_leave_today_c']} C contact is broken, so one thermometer alone watches it: nobody sleeps here until it is mended")
            if (self.too_hot(h, s[f"cell_max_{h}"]) or s[f"cell_ok_{h}"] is False) and "battery" not in em and not any("LEAVE TODAY" in a for a in alarms): alarms.append(f"BATTERY {h.upper()} IS OVER {CFG['power']['cell_leave_today_c']} C: LEAVE TODAY, before it cuts fans and cooling")
        # what must reach people who are out: goes by a plain contact to the separate heat alarm, which has its own battery and phone link. A dead panel opens the contact, too
        # its own look at the gas fans, in case the climate controller says nothing or lies
        lost, fans_dead, two_dead = self.tray_watch(now, s, set(em)); said_fan = any("GAS FAN" in a for a in alarms)
        if fans_dead and not said_fan or two_dead and not any("GAS FANS" in a for a in alarms): alarms.append(fan_words(two_dead, self.night(now, s), base == "TRAVEL", False))
        if fans_dead or {"refr_rooms", "refr_garden"} & set(em): alarms = ["ultraviolet light and drinking pump are off because of the gas alarm: drink from the bottle" if "ultraviolet light has failed" in a else a for a in alarms]      # the lamp is not broken
        tell = bool(em) or bool({"CLM", "PWR"} & set(often)) or None in [s[k] for k in ALARMS] or bus.get(now, "heat_risk") is True or self.hold("tell", now, bus.get(now, "heat_risk") is None, 15)      # silence is given 15 s, a real loss none
        if s["heat_alarm_ok"] is not True: alarms.append("HEAT ALARM DOES NOT ANSWER: people who are out get no message. Leave nobody and no pet alone")
        if {"smoke", "co"} <= set(em): alarms.append("SMOKE AND CARBON MONOXIDE: EVERYONE LEAVE NOW")
        gas = {"refr_rooms", "refr_garden"} & set(em)
        if set(em) - {"person"}: alarms = [a.split(":")[0] if any(w in a.lower() for w in ("open ", "start the", "lower ", "plug in", "drain", "night switch")) and "HEATING IS OFF" not in a and "ICE CAN FORM" not in a or "STRONG WIND" in a and ("fire_out" in em or "IS COMING" in a) else a for a in alarms if "are forecast" not in a or "STRONG WIND" in a]      # at "out" there is one advice only
        if s["heat_stop"] is None: alarms.append("the wire that tells about the stop relays is broken")
        if s["heat_stop"] is True and not em: alarms.append("HEATING IS OFF and so are the fans: the stop relays have dropped, by a power cut or a fault. Look for smoke, then press the reset"); tell = True
        if s["door_batt"] is None or s["door_batt"] < CFG["climate"]["door_batt_warn"]: alarms.append("BED DOOR WILL SHUT, its small battery is running out: open the bed window or sleep elsewhere")
        if co_warn: alarms.append("carbon monoxide meter dead: replace it, nobody sleeps here without it" if None in (s["co_low_rooms"], s["co_low_bed"]) else "carbon monoxide at 9 ppm or more: go outside, find out why")
        if "co" in em and "smoke" not in em: alarms.append("CARBON MONOXIDE: everyone goes outside now, do not stop to air. Every fan is off until a person has aired the house and pressed reset, below 9 ppm")
        if "smoke" in em and "co" not in em: alarms.append("SMOKE: EVERYONE LEAVE NOW")
        if "batt_gas" in em: alarms.append("BATTERY GAS, GET OUT: everyone leaves now, stay far away. A battery can burn again hours later")
        if "battery" in em: alarms.append("BATTERY FAULT, GET OUT: " + ("; ".join(fault + hot) or "it has passed, nobody knows why") + ". Everyone leaves now")
        elif fault: alarms.append("battery, somebody works on it: " + "; ".join(fault))
        alarms += [s[f"box_text_{h}"] for h in "ab" if s[f"box_text_{h}"]] + [f"battery {h.upper()}: the reader of its flash code is silent. After a trip nobody starts it" for h in "ab" if s[f"box_text_{h}"] is None]
        if "fire_out" in em: alarms.append(s["fire_text"] or "FIRE OUTSIDE, WAKE UP AND GET OUT: in bed, out by the window that lights up. Both blink or none lights: the one with less glow and smoke. Awake in the rooms: the front door only if no wheel burns on that side")
        if self.hold("door_open", now, bool({"smoke", "fire_out"} & set(em)) and s["bed_door_shut"] is not True, 15): alarms.append("the bed door has not shut: nobody waits behind it")
        if s["under_faults"] is None or s["under_faults"]: alarms.append("FIRE ALARM FOR OUTSIDE, fault: nobody sleeps here until it works: " + ("; ".join(s["under_faults"]) if s["under_faults"] else "its board is silent"))
        for k, n in SELFCHECK.items():
            if s[k] is None or s[k] > CFG["climate"]["selfcheck_h"]: alarms.append(f"{n} has not passed its daily self-check: nobody sleeps here until it does")
        if gas: alarms.append("REFRIGERANT GAS, GET OUT: leave the entrance door open, no switch, no flame, keep the garden doors shut")
        live = self.hold("frame", now, True in (s["frame_live"], s["frame_live_2"]), 1)
        if live or set(em) - {"person"}: alarms = [WIND_DEAD if "WIND METER IS DEAD" in a else a for a in alarms]      # only wind that was measured outweighs a live frame, and in a fire or gas alarm there is one advice only
        if live: alarms = [a.replace(": shore plug out, then drain it outside now", ": leave it alone, the frame is live. Tell the site's operator").replace("plug in, or pack and leave", "pack and leave").replace(": plug in or start the truck", "").replace(": get outside power, or leave with your pets before the heat", ": tell the site's operator") for a in alarms]; alarms = [re.sub(r"get outside power[^,]*, or ", "", a) for a in alarms]      # nobody touches the cable now
        if any(ALL_OUT.search(a) for a in alarms) or set(em) - {"person"}: alarms = ["THE HOB IS LIVE: tell the fire service" if "THE HOB IS LIVE" in a else a for a in alarms]      # whoever leaves goes to no breaker
        if any("STRONG WIND" in a and "IS COMING" not in a for a in alarms): alarms = [a.split(":")[0] + ": NO WINDOW in this wind, go outside by a door" if OPEN_WINDOW.search(a) else a for a in alarms]
        if live or set(em) - {"person"} or any(ALL_OUT.search(a) or "STRONG WIND" in a or "LEAVE NOW" in a for a in alarms): alarms = [a.split(":")[0] + ("" if live or "ICE CAN FORM" not in a else ": keep off the rear steps. Only if the front is blocked: rear door, bar off, jump" if set(em) - {"person"} else ": keep off the rear steps, front door only") if ERRAND.search(a) else a for a in alarms]      # nobody goes to steps, tanks or luggage beside a live frame or while everybody leaves
        if CFG["drains"]["funnel_inside"] and not set(em) - {"person"} and not any(ALL_OUT.search(a) or "LEAVE NOW" in a for a in alarms) and (live or any("STRONG WIND" in a or "ICE CAN FORM" in a for a in alarms)): alarms = [FUNNEL_TEXT if "funnel of the rooms unit is full" in a else a for a in alarms]      # the funnel stands indoors, so it need not wait for the way outside
        if live: alarms.append("THE FRAME IS LIVE: stay inside, touch nothing outside, do not pull the plug, call the site's operator. The meter's own relay waits for a person. Only if fire, gas or cold drives you out: over the insulated steps, one at a time, a hand on their rail and on nothing else. Leaving today waits until the operator says that it is dead" if not set(em) - {"person"} and not any(SENDS_OUT.search(a) for a in alarms) else "THE FRAME MAY BE LIVE AS WELL, STILL GET OUT: nearest way without smoke, away from the battery. Down the insulated steps, one at a time, a hand on their rail only, touch nothing else. No steps: jump clear, feet together. A low reading proves nothing")
        elif None in (s["frame_live"], s["frame_live_2"]): alarms.append("a meter between frame and soil is broken: step off only over the insulated steps, and have it repaired. The other one still watches" if [s["frame_live"], s["frame_live_2"]].count(None) == 1 else "both meters between frame and soil are broken: nobody knows whether the frame is live. Step off only over the insulated steps")
        alarms += self.test_words()
        if em and em != ["person"]: alarms.append("Nobody goes back in before the fire service or a technician says so. The reset button is no permission")
        seen = {a: x for a, x in self.held.get("seen", {}).items() if now - x < CFG["seen_s"]}      # an alarm that comes and goes does not chirp again for half a day
        if self.pressed(s["btn_seen"], "btn3"): seen.update({a: now for a in alarms if level(a) == 2})
        self.held["seen"] = seen; sound = bool(em) or loud(alarms)
        # room lamps on in an alarm. In gas they stay as they are: neither on nor off, a switch makes the spark
        lit = self.nvm.get("lit", False) if {"batt_gas", "refr_rooms", "refr_garden"} & set(em) or s["batt_gas"] is not False else bool(em); self.nvm["lit"] = lit
        # second contact for warnings, so that an old warning never hides a new danger
        warn = bus.get(now, "no_power_for_cooling") is not False or any("BURNER DID NOT" in a or "PLANTS WITHOUT WATER" in a or "ABOUT TO FREEZE" in a for a in alarms)
        danger50 = self.dangers(now, s, em, alarms, bus, seen)      # SAF-50, the panel's own look with its own memory
        if SECOND_OPINION: trip_ok = base == "TRAVEL" and mode == "TRAVEL" and all(ok is True for _, ok, _ in departure(s, s["levels_raw"], by_hand) + danger50)
        return {"tell_out": tell, "warn_out": self.hold("warn", now, warn, 15), "danger": sound, "buzzer": sound or any(level(a) == 2 and a not in seen for a in alarms), "lights_on": lit, "bay_fan": False, "water_ok": water_ok, "trip_ok": trip_ok, "test_clear": (self.held.get("test_ok") or (None,))[0], "wet_siren": dark, "post_30": bool(self.nvm.get("post_30")), "burner_ok": not {"co", *STOPS_HEAT} & set(em) and  base != "TRAVEL" and not self.night(now, s)}, {"mode": mode, "pnl_leak": not water_ok, "told_30": bool(self.nvm.get("post_30")), "gone": knob == "AWAY", "emergency": em, "alarms": alarms, "seen": sorted(seen), "trip_no": [f"{n}: {w}" if w else n for n, ok, w in danger50 if ok is not True] if base == "TRAVEL" else []}


SPEAKS = {"PWR": "pwr_alarm", "WTR": "wtr_alarm", "CLM": "clm_alarm", "GDN": "gdn_alarm", "TRV": "trv_alarm"}
ON_THE_ROAD = {"smoke": "smoke in the house", "fire_out": "fire under or beside the house", "co": "carbon monoxide in the house", "batt_gas": "gas at the battery", "battery": "battery fault", "refr_rooms": "refrigerant gas in the rooms", "refr_garden": "refrigerant gas in the garden"}
GARDEN_TEXT = "GARDEN WATER RUNS INTO A DIRTY TANK, EVERYONE LEAVE NOW: it can free a deadly gas there that comes up through the shower. Stay out of the bath, leave the outer door open behind you, touch no pump and no valve"      # SAF-46, reports/gate-3/garden-water-out.md
TANK_TEXT = "THE DRINKING TANK MAY BE LEAKING. Nothing can shut that off: shore plug out, then drain it outside now"
SELFCHECK = {"gas_test_h": "the gas detector at the battery", "air_test_h": "the carbon dioxide alarm at the bed"}      # the two parts whose silent death would hurt most: they test themselves every day
ALARMS = ("smoke", "fire_out", "co", "batt_gas", "refr_rooms", "refr_garden")          # battery gas and refrigerant are two signals and never one word "gas": they may need opposite fans
STOPS_HEAT = {"smoke", "fire_out", "co", "batt_gas", "refr_rooms", "refr_garden"}      # until a person resets it at the house, SAF-22
STOPS_FANS = {"smoke", "fire_out", "co", "batt_gas"} | (set() if CFG["climate"]["refrigerant_fans"] else {"refr_rooms", "refr_garden"})
WIND_DEAD = "the wind meter is dead: one of you stays awake and listens for the wind"
PANEL_KEEPS = ("seen_jam", "rolled", "other_alarm", "cell_lone_a", "cell_lone_b", "btn_wind", "btn", "btn2", "btn3", "seen", "wind_seen", "wind_blind", "frame", "door_open", "gas_unknown", "cell_lie_a", "cell_lie_b", "cell_lie_box_a", "cell_lie_box_b", "tell", "warn", "t2")
SECOND_OPINION = True
def fan_words(two, asleep, road, frost):
    """One dead gas fan, or more. Said by the climate controller, and by the panel when that one says nothing."""
    if road: return ("GAS FANS" if two else "A GAS FAN") + " AT THE CLIMATE UNITS WITHOUT AIR: no departure, and nobody goes in"
    if two: return "GAS FANS AT THE CLIMATE UNITS ARE DEAD, EVERYONE LEAVE NOW: a leak could gather"
    return "A GAS FAN AT A CLIMATE UNIT HAS STOPPED" + (", WAKE UP" if asleep else "") + ": both climate units, hob, garden lamps, dosing machine and running water are off until it is mended and somebody has pressed the reset, and nobody sleeps here. If a second one stops, everybody leaves" + (". IT IS COLD AND NOTHING HEATS: everybody leaves now, the water comes second" if frost else "")
SENDS_OUT = re.compile(r"(?i)leaves? now|(and|or|then) leave\b|everyone leave|be away|\bgo(es)? outside|get out\b|ready, leave")      # every way in which a text of this program sends people out. "Leave today" is not one: the text about the live frame speaks of it itself
ALL_OUT = re.compile(r"(?i)every(one|body) (leaves?|goes outside) now|water and leave now|ready, leave|get out\b|wake up and leave")      # everybody, at once: beside it nobody goes to a breaker. Advice for later or for some people stays outside
ERRAND = re.compile(r"grit |look at (the )?plug|look for water on all floors|[Ss]hut the lever|Drain only|drain them|read another one|pack today|(?<!test it, )\bempty (it|the)\b|dirty tank today|[Ll]ook under the tank|for it: press END|look once whether|[Ll]ook into its pan|[Ll]ook at the top-up valve|[Ll]ook at the garden's 25 L tank")      # work on steps, tanks and luggage, which waits when people have to stay inside or to leave
FUNNEL_TEXT = "Rooms unit's funnel is full. Switch that unit off at the screen, see its gas fans turn, then clear it from inside, at the water bay, with tube and syringe. Touch no metal. Stay away from the hose outside."      # climate-draft12.md, section 5, word for word. Behind the switch `funnel_inside` until an electrician has agreed
SEEN_JAM = "the button for seen warnings is jammed or its wire is broken: it ends no wake-up call and silences no chirp. Have it looked at"
OPEN_WINDOW = re.compile(r"(?i)\b(open|latch) (a|the) (bed )?window")
TRAY = {"rooms": tuple(f"tray_r{i}" for i in range(1, 5)), "garden": tuple(f"tray_g{i}" for i in range(1, 4))}      # one air switch at each gas fan in the trays under the climate units (climate fa8c382). To be tested, not shown to be safe
def hob_live(s):
    """Power at the hob: it goes through two contactors, so an open one is enough. Beside a silent shared one its own decides."""
    return False if s["hob_shared"] is False else s["hob_on"]


def tray_dead(s): return {u: sum(s[k] is not True for k in ks) for u, ks in TRAY.items()}
CONTROLLERS = {c.name: c for c in (Power, Water, Climate, Garden, Travel, Panel)}


FORECAST = {"forecast_low": (-60, 50), "forecast_high": (-60, 60), "forecast_gust": (0, 90)}
def gateway(message, link):
    """The one door between the house network and the control bus. Everything not on the list is dropped, whoever sends it."""
    if link != "server" or not isinstance(message, dict) or len(message) != 1: return None
    (k, v), = message.items()
    if k == "forecast_gust" and isinstance(v, (int, float)) and v > 90: return {k: 90.0}      # too high to be true counts as strong, never as "no forecast"
    if k in FORECAST: lo, hi = FORECAST[k]; return message if isinstance(v, (int, float)) and not isinstance(v, bool) and lo <= v <= hi else None      # the weather is information: a high one can only warn or call people out; a low one is the same as no word: it ends no call that stands
    if k != "server_ask" or not isinstance(v, str): return None
    return message if message["server_ask"] in CFG["server_may_ask"] else None
