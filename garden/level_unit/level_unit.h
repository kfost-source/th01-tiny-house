// SPDX-License-Identifier: GPL-3.0-or-later
// Level unit between the garden's three nutrient loops and the unchanged Nutrient Dosing Machine. It stands in for the machine's crop kits (M-04, M-05, M-11, M-24). Portable C++11, no heap.
// It can never add anything. It only decides which loop may be fed, and the parts outside it fail shut: one valve for each loop and a contact in the feed pump's wire.
#pragma once
#include <math.h>
#include <string.h>
namespace levelunit {
static const int N = 3;
enum Fault { OK = 0, LEVEL = 1, FULL_SWITCH = 2, NO_RISE = 4, NOT_TAKEN = 8, LOW = 16, LEAK = 32, STRAY = 64 };                 // for one loop. All but LOW stay until a person presses reset. LEAK: the level falls faster than plants drink. STRAY: litres into a loop whose valve should be shut
enum Alarm { NONE = 0, CONTROLS_LOST = 1, PERMIT_STUCK = 2, MACHINE_SILENT = 4, NOT_FED = 8, MACHINE_STOPPED = 16, OLD = 32, MEMORY = 64 };           // for the unit
struct Setup { float loop_L[N]; float most_L, settle_s, silent_s, low_share, late_s, skip_s, rest_s, old_s, leak_L; };
// rest_s: shortest time between two deliveries to one loop, so one a day at most. old_s: longest time that a loop with room may wait. leak_L: largest fall of the level in 3.5 h of darkness that plants can cause. skip_s: a loop that got its turn and no water for so long is passed over. loop_L: 44 at most, the same number as in the machine; most_L: largest delivery
struct In { float level_L[N], arrived_L[N]; bool levelOk[N], notFull[N], wet[N], inUse[N];               // wet: a second float at 9 L, closed while there is water. inUse: a switch for each loop, open when it is drained for travel or cleaning
  // levelOk: 4 to 20 mA inside its limits. notFull: the separate float switch, closed while there is room, so a cut wire counts as full
  bool permit, alive, machineOnline, machineIdle, reset, lampsOff; };                                              // permit and alive: two contacts from the controls. machineIdle: GET /state of the machine. lampsOff: contact of the lamp relay, closed while the garden lamps are off
struct Out { float shown_L[N], arrived_L[N]; bool online[N], valve[N], pump, busy, healthy; };                    // valve: power on = open. pump: contact in the wire of feed pump P-501. busy: contact to the controls, from the choice of a loop until everything has settled. healthy: alarm contact, closed while all is well, so that a cut wire or a dead unit alarms too
struct Keep { float since[N], off[N], wait, before_L, arrived0, waited; int turn, fresh, sawOpen, moving; unsigned fault[N], check; };   // kept through a power cut
class Unit {
 public:
  Setup s; Keep k; Out out; unsigned alarm = 0;
  explicit Unit(const Setup& c) : s(c) { clear(); }
  void clear() { memset(&k, 0, sizeof k); memset(&out, 0, sizeof out); k.turn = -1; k.wait = s.settle_s; for (int i = 0; i < N; i++) k.off[i] = s.loop_L[i], k.since[i] = s.rest_s; k.check = sum(k); }   // starts with all loops shown full
  void tick(float dt, const In& in) {
    silent = in.machineOnline ? 0 : silent + dt; working = in.machineOnline && !in.machineIdle ? working + dt : 0; quiet = in.alive ? 0 : quiet + dt; bool idle = in.machineOnline && in.machineIdle, permit = in.permit && quiet < 10;
    if (in.reset && !resetWas) { lostMemory = false; for (int i = 0; i < N; i++) k.fault[i] = 0; }
    resetWas = in.reset;                                                                                   // only a fresh press counts, so that a jammed button cannot hide a fault
    closed = permit ? 0 : closed + dt; off = in.lampsOff ? off + dt : 0; noSignal = in.lampsOff ? 0 : noSignal + dt;
    bool dark = closed > 2 * 3600 && closed < 10 * 3600 && (off > 3600 || noSignal > 26 * 3600);         // the permit ends at 20:00, so this is 22:00 to 06:00, and an hour after the lamps went off. Without a sign from the lamps for 26 h: the permit alone. Plants hardly drink then, and a falling level means a leak
    for (int i = 0; i < N; i++) { bad[i] = in.levelOk[i] ? 0 : bad[i] + dt; if (bad[i] > 5) k.fault[i] |= LEVEL; full[i] = in.notFull[i] ? 0 : full[i] + dt; if (full[i] > 1) k.fault[i] |= FULL_SWITCH;
      mean[i] = first || !in.levelOk[i] ? in.level_L[i] : mean[i] + (in.level_L[i] - mean[i]) * fminf(1, dt / 60);               // one-minute average for everything slow, so that one odd reading does nothing
      float lowest = s.low_share * s.loop_L[i]; if (in.levelOk[i] && mean[i] < lowest) k.fault[i] |= LOW; else if (mean[i] > lowest + 1) k.fault[i] &= ~LOW;
      dry[i] = in.wet[i] ? 0 : dry[i] + dt; if (dry[i] > 60 && !(k.fault[i] & LOW)) k.fault[i] |= LEVEL;       // the bottom float says dry and the sensor does not: the sensor is wrong
      k.since[i] += dt; float a = in.arrived_L[i]; if (first || fabsf(a - got[i]) > 200) got[i] = a, mark[i] = mean[i], markS[i] = 0;
      if (!dark) mark[i] = mean[i], markS[i] = 0;
      if (a > got[i] + .5f) { if (shut[i] > 10) k.fault[i] |= STRAY; got[i] = a; mark[i] = mean[i]; markS[i] = 0; k.since[i] = 0; }      // litres into a loop whose valve should be shut
      if ((markS[i] += dt) > 3.5f * 3600) { if (mark[i] - mean[i] > s.leak_L) k.fault[i] |= LEAK; mark[i] = mean[i]; markS[i] = 0; }
      ready[i] = room(i, in) >= s.most_L ? ready[i] + dt : 0; if (!in.inUse[i]) k.fault[i] &= STRAY, dry[i] = bad[i] = full[i] = ready[i] = 0; }
    first = false;
    // a delivery: from the first litre that arrives until settle_s after the last one
    if (k.turn >= 0) { int z = k.turn; if (in.arrived_L[z] > last + .1f) { last = in.arrived_L[z]; k.wait = 0; k.moving = true; } }
    if (k.turn >= 0 && !k.moving && permit && (k.waited += dt) > s.skip_s) k.fault[k.turn] |= NOT_TAKEN;            // the machine has blocked it, or its valve or hose is shut. The others must not starve
    k.wait = fminf(s.settle_s, k.wait + dt); bool still = idle && k.wait >= s.settle_s;
    // the permit counts once: it must have been open since the last batch, so the controls have read the waste tank again
    if (!permit) k.sawOpen = true; if (permit && k.sawOpen && k.turn < 0) k.fresh = true; if (!permit) k.fresh = false;
    if (still && k.turn >= 0 && (k.moving || !permit || k.fault[k.turn] & ~LOW || !in.inUse[k.turn])) { int z = k.turn; float came = in.arrived_L[z] - k.arrived0;                                     // the turn is over. Did the level rise with what the meter saw?
      if (k.moving && came > 5 && in.level_L[z] - k.before_L < .5f * came) k.fault[z] |= NO_RISE; k.turn = -1; k.moving = false; k.fresh = false; k.sawOpen = !permit; }
    if (still && k.turn < 0 && k.fresh && !lostMemory) { float best = 0; for (int i = 0; i < N; i++) { float r = room(i, in), share = r / s.loop_L[i]; if (in.inUse[i] && !(k.fault[i] & ~LOW) && k.since[i] >= s.rest_s && r >= s.most_L && share > best) { best = share; k.turn = i; } }
      if (k.turn >= 0) { k.waited = 0; k.before_L = in.level_L[k.turn]; k.arrived0 = last = in.arrived_L[k.turn]; } }
    // once a delivery has ended the loop shows at least what it had plus what arrived: the machine may choose again after 25 s, and one turn is one delivery. Not simply "full": 90 s later the machine compares the rise with what it sent (3% + 1.8 L)
    // what the machine sees: the true level plus an offset. The offset changes only while the machine is idle and all is still
    for (int i = 0; i < N; i++) { if (still) k.off[i] = fmaxf(0, (i == k.turn ? .96f * s.loop_L[i] - s.most_L : s.loop_L[i]) - in.level_L[i]); bool f = k.fault[i] & ~LOW || !in.inUse[i], done = i == k.turn && k.moving && idle;
      out.shown_L[i] = done ? fmaxf(in.level_L[i], k.before_L + in.arrived_L[i] - k.arrived0) + k.off[i] : f && !(i == k.turn && k.moving) ? s.loop_L[i] : in.level_L[i] + k.off[i]; out.arrived_L[i] = in.arrived_L[i]; out.online[i] = true; out.valve[i] = i == k.turn && !f; shut[i] = out.valve[i] ? 0 : shut[i] + dt; }
    out.pump = true; bool old = false; for (int i = 0; i < N; i++) { if (k.fault[i] & STRAY) out.pump = false; old |= ready[i] > s.old_s; } out.busy = k.turn >= 0; stuck = permit && !k.fresh && k.turn < 0 ? stuck + dt : 0; bool due = false; for (int i = 0; i < N; i++) due |= k.fault[i] & LOW; notFed = due ? notFed + dt : 0;
    alarm = (quiet >= 10 ? CONTROLS_LOST : 0) | (stuck > 900 ? PERMIT_STUCK : 0) | (silent > s.silent_s ? MACHINE_SILENT : 0) | (notFed > s.late_s ? NOT_FED : 0) | (working > 3600 ? MACHINE_STOPPED : 0) | (old ? OLD : 0) | (lostMemory ? MEMORY : 0);      // the longest normal batch takes half an hour
    out.healthy = !ill(); k.check = sum(k); }      // an open permit alone is normal: it happens every night
  void restart(const Keep& old) { if (old.check != sum(old) || old.turn < -1 || old.turn >= N) { clear(); lostMemory = true; return; } k = old; if (k.turn >= 0) k.wait = 0; last = k.arrived0; }             // after a power cut: same offsets, and a new settling time
  bool ill() const { for (int i = 0; i < N; i++) if (k.fault[i] & ~LOW) return true; return alarm != 0; }
 private:
  float room(int i, const In& in) const { return .96f * s.loop_L[i] - in.level_L[i]; }
  float silent = 0, quiet = 0, bad[N] = {0}, full[N] = {0}, last = 0, stuck = 0, notFed = 0, working = 0, mean[N] = {0}, dry[N] = {0}, got[N] = {0}, mark[N] = {0}, markS[N] = {0}, shut[N] = {0}, ready[N] = {0}, closed = 0, off = 0, noSignal = 0; bool first = true, lostMemory = false, resetWas = true;
  static unsigned sum(const Keep& q) { Keep c; memcpy(&c, &q, sizeof c); c.check = 0; const unsigned char* b = (const unsigned char*)&c; unsigned h = 2166136261u; for (size_t i = 0; i < sizeof c; i++) h = (h ^ b[i]) * 16777619u; return h; }
};
}  // namespace levelunit
