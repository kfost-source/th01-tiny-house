# SPDX-License-Identifier: GPL-3.0-or-later
"""The planned test of an alarm (SAF-41, SAF-45, DEC-064): the one way in which a person at the house, and nobody else, may clear what sounded. Every line here must hold; whatever is missing, late or unclear makes the sound a real alarm, and that waits for the qualified person.
Siren, stops and words work in full during a test: this program only decides afterwards whether the sound was the test. It knows nothing after a restart, so a power cut turns a test into a real alarm.
Travel controller and panel each run it on their own wires. The alarm boxes clear their memory only when both say the same and they themselves have heard nothing for listen_s. Simulated; switch, handset and the name of the first alarm are still to be drawn. Times: settings.yaml, `alarm_test`."""
from pathlib import Path
import yaml
CFG = yaml.safe_load((Path(__file__).parent / "settings.yaml").read_text(encoding="utf-8")); C = CFG["alarm_test"]
ALARMS = ("smoke", "fire_out", "co", "batt_gas", "refr_rooms", "refr_garden")
# device that the switch can name: the alarm that its button sets off, together with everything linked to it
DEVICES = {**{f"smoke_{i}": "smoke" for i in range(1, 6)}, "heat_hob": "smoke", "smoke_garden": "smoke", "smoke_garden_2": "smoke", **{k: "co" for k in ("co_alarm", "co_alarm_2", "co_low_1", "co_low_2")}, "gas_detector_1": "batt_gas", "gas_detector_2": "batt_gas",
           **{f"refr_{r}_{i}": f"refr_{r}" for r in ("rooms", "garden") for i in (1, 2)}, "siren_board": "fire_out"}
IDLE, OPEN, SOUNDS, SILENT, LISTEN, PASSED = "", "open", "sounds", "silent", "listen", "passed"
WORDS = {OPEN: "test mode is open: press the button at the device and confirm it at the switch", SOUNDS: "the test sounds: let go of both buttons", SILENT: "the test has fallen silent: press the alarm reset so that the fans run again, then turn the test switch back", LISTEN: "the house listens for ten minutes after the test", PASSED: "the test has passed: press the alarm reset to clear it"}


class AlarmTest:
    def __init__(self): self.phase = IDLE; self.name = None; self.opened = True; self.press = self.reset = True; self.why = ""; self.t = self.quiet = 0.0      # a switch or button that is on at the start counts as jammed

    def end(self, why): self.phase, self.name, self.why = IDLE, None, why

    def well(self, s):
        """Meters in their normal range, no sensor dead, no other alarm, and nobody who asks for help. Not knowing counts as bad. The board for fire outside stands for every wheel, hub and battery half: as soon as it names one, that is a real fire, also while the board itself is under test. The board says "nothing burns" aloud, as an empty text in the message of its pulse: a dead wire or an old message ends the test."""
        co = (s["co_low_rooms"], s["co_low_bed"]); cell = (s["cell_max_a"], s["cell_max_b"]); air = (s["co2_a"], s["co2_b"], s["co2_bed"])
        return (None not in co and max(co) < CFG["climate"]["co_warn_ppm"] and None not in cell and max(cell) < CFG["power"]["cell_warn_c"] and None not in air and max(air) <= CFG["climate"]["co2_alarm"] and s["cell_ok_a"] is True and s["cell_ok_b"] is True and s["btn_help"] is False
                and s["batt_wet_a"] is False and s["batt_wet_b"] is False and s["frame_live"] is False and s["frame_live_2"] is False and s["heat_quiet"] is True and s["tilt_ok"] is True and s["fire_text"] == "" and s["under_age_s"] is not None and s["under_age_s"] <= CFG["ready"]["fresh_s"] and s["smoke_fault"] is False and s["refr_fault"] is False)

    def step(self, gap, s, house_well, words=()):
        """`gap`: seconds since the last look. `house_well`: every alarm silent and nothing waits to be cleared, asked only when the switch is turned. `words`: warnings and dangers that the panel says aloud, None when it is silent. None may stand when the switch is turned, nor at any time while the house listens. Returns the alarm that this moment's press of the reset clears, or None."""
        name, press, reset = s["test_open"], s["test_press"] is True, s["btn_alarm"] is True
        turned = name is not None and not self.opened; pressed, self.press = press and not self.press, press; cleared, self.reset = reset and not self.reset, reset; self.opened = name is not None
        sound = {k for k in ALARMS if s[k] is not False}      # a broken wire counts as a sound that nobody can explain
        if self.phase == IDLE:
            if cleared: self.why = ""
            if not turned: return None
            still = s["km_h"] == 0; awake = s["night"] is False and s["hob_on"] is False
            if name in DEVICES and house_well and words is not None and not words and not sound and self.well(s) and still and awake and not press and s["first_alarm"] is None: self.phase, self.name, self.why = OPEN, name, ""; self.t = 0.0; self.held = False
            else: self.why = "test mode stays shut: it opens only for one named device, by day, with the house at rest, the hob off, every alarm silent and nothing left to clear"
            return None
        self.t += gap; kind = DEVICES[self.name]
        if gap > CFG["ready"]["gap_s"]: self.end("the house looked away during the test"); return None
        if not self.well(s): self.end("a meter left its normal range, or somebody asked for help"); return None
        if sound - {kind}: self.end("another alarm sounded, or a wire is broken"); return None
        if self.phase in (OPEN, SOUNDS, SILENT) and self.t > C["open_s"]: self.end("test mode has run out"); return None
        if name not in (None, self.name): self.end("the switch was turned to another device"); return None
        if s["hob_on"] is not False or s["night"] is not False or s["km_h"] != 0: self.end("hob, night or road"); return None
        if self.phase == OPEN:
            self.held = pressed or self.held and press
            if sound:
                if self.held and s["first_alarm"] in (None, self.name): self.phase = SOUNDS; self.quiet = self.loud = self.pushed = 0.0; self.known = s["first_alarm"] == self.name
                else: self.end("it sounded without a confirmed press, or another device was first")
            elif name is None: self.end("")
        elif self.phase == SOUNDS:
            self.loud += gap; first = s["first_alarm"]; self.known = self.known or first == self.name
            self.pushed += gap if press else 0.0
            if not press: self.quiet += gap      # seconds since the button was let go
            if first not in (None, self.name) or not self.known and (self.loud > C["name_s"] or not sound): self.end("nobody knows which device sounded first")
            elif self.pushed > C["press_s"]: self.end("the button was held too long: a real alarm could hide behind it")
            elif name is None and sound: self.end("the switch was turned back while it still sounded")
            elif not sound and not press: self.phase = SILENT
            elif self.quiet > C["silent_s"]: self.end("it sounded on after the button was let go")
        elif sound or press: self.end("it sounded, or somebody pressed, after the test")
        elif self.phase == SILENT:
            # the ten minutes begin when the switch is back, the fans run again and nothing else sounds or stands. What does not go away ends the test by the clock
            if name is None and s["heat_stop"] is False and not words and words is not None and s["box_quiet_1"] is True and s["box_quiet_2"] is True: self.phase = LISTEN; self.quiet = 0.0
        elif name is not None: self.end("the switch was turned during the ten minutes")
        elif not (s["box_quiet_1"] is True and s["box_quiet_2"] is True): self.end("an alarm box sounded while the house listened")
        elif words is None or words: self.end("a warning came while the house listened")
        elif self.phase == LISTEN:
            self.quiet += gap
            if self.quiet >= C["listen_s"]: self.phase = PASSED
        elif cleared: self.end(""); return kind
        return None

    def text(self): return WORDS.get(self.phase, "")
