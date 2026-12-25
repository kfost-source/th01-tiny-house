// SPDX-License-Identifier: GPL-3.0-or-later
// The level unit's own program (level_unit.h) against the unchanged simulator of the Nutrient Dosing Machine 3.11.0 (commit ff98588), with faults. Simulation only: nothing here was built.
// Build against a clone of that project:  NDM=/path/to/clone/v3/controls; g++ -std=gnu++11 -O2 -w -I$NDM/core -I$NDM/sim unit_cases.cpp -o unit_cases -pthread;  ./unit_cases <case number>   (run_cases.py does all)
#include "plant.h"
#include "level_unit.h"
using levelunit::N;
struct Case { const char* name; float start[3], use_L; int days; std::function<void(struct World&, double)> at; };
struct World {
  Res r; levelunit::Unit u; levelunit::In in; bool busyCut = false, frozen = false, flap = false; double busyFor = 0, busyMost = 0; float sun[3] = {0}; bool jammed = false, lampWireCut = false, longNight = false, dead = false, stateLost = false, controlsDead = false, welded = false, cutPermit = false, jitter = false; double dryS = 0; float leakL = 0, driftL = 0, relayFrom = 0, relayL = 110, dayMost = 0; long relayDay = -1; int floatStuck = -1, valveStuck = -1; int levelBad = -1, levelStuck = -1; float stuckAt = 0, over = 0; bool wasBusy = false; double reading = 0; bool pressed = false; float supply = 1e9, before[3] = {0}, silentS = 0;
  World() : u(levelunit::Setup{{43, 43, 43}, 20, 150, 600, .25f, 4 * 3600, 3 * 3600, 14 * 3600, 2 * 86400, 2}) { memset(&in, 0, sizeof in); for (bool& b : in.inUse) b = true; }
  double told = -1; int stage = 3, measured = 0, left = 0; float next = 1.5f;
  void measureAt(double h, double when, float alk, int times = 1) {                                                // the controls: new water in the feed tank, then the machine's own requests setup, setmeasure, setupend, while it is idle and before the permit
    if (h < when) return; if (told != when) { told = when; stage = 0; left = times; next = alk; }
    if (stage == 0 && r.c.st == IDLE && !u.out.busy) { r.p.f.alk = next; if (r.c.setupStart()) stage = 1; }                   // permit open and machine idle first, then the new water, then the measurement
     else if (stage == 1 && r.c.setupMeasure()) stage = 2; else if (stage == 2 && r.c.st == IDLE) { measured++; stage = --left > 0 ? 0 : 3; } }
  void tick(double h) {                                                                               // 0.1 s: controls, unit, machine
    float hour = fmod(h, 24); bool seen = u.out.busy && !busyCut; if (wasBusy && !seen) reading = 60; wasBusy = seen; busyFor = u.out.busy ? busyFor + .1 : 0; busyMost = fmax(busyMost, busyFor); if (reading > 0) reading -= .1;                                             // the controls open the permit for a minute after each batch and read the waste tank
    in.permit = welded || frozen || (!controlsDead && !cutPermit && stage == 3 && hour >= 8 && hour < 20 && reading <= 0 && !(flap && fmod(h * 60, 7) < 2)); in.alive = !controlsDead && !frozen; in.machineOnline = !stateLost; in.machineIdle = r.c.st == IDLE; in.reset = pressed || jammed; if (sun[0] + sun[1] + sun[2] > 0) for (int i = 0; i < N; i++) r.p.use[i] = sun[i] / 86400 * (.1f + .9f * (hour > 6 && hour < 22 ? sinf((hour - 6) / 16 * 3.1416f) * 24 / 16 * 1.5708f : 0)); bool allNight = longNight && h > 92 && h < 104; in.lampsOff = !lampWireCut && !allNight && (hour < 6 || hour >= 22); if (longNight) r.p.use[0] = allNight ? 20 / 86400.f : 7 / 86400.f; pressed = false;
    for (int i = 0; i < N; i++) { float L = r.p.zl[i]; in.level_L[i] = i == levelStuck ? stuckAt : L + r.p.noise(.15f); in.levelOk[i] = i != levelBad; in.arrived_L[i] = i == r.p.f.meterDead ? 0 : r.p.got[i] + (jitter ? r.p.noise(.02f) : 0); in.notFull[i] = L < 42 || i == floatStuck; in.wet[i] = L > 9; over = fmaxf(over, L); if (L < .5f && u.out.healthy && !dead && in.inUse[i]) dryS += .1; }
    if (leakL > 0) r.p.zl[0] = fmaxf(0, r.p.zl[0] - leakL / 36000); if (driftL != 0) in.level_L[0] += driftL * fmaxf(0, h - 7) / 24; long day = (long)floor(h / 24); if (day != relayDay) { relayDay = day; relayFrom = r.p.inTotal; } dayMost = fmaxf(dayMost, r.p.inTotal - relayFrom);
    if (!dead) u.tick(.1f, in); else { memset(u.out.valve, 0, sizeof u.out.valve); u.out.pump = u.out.busy = u.out.healthy = false; }                         // without the unit its relays drop out
    silentS = dead ? silentS + .1f : 0;
    if (r.c.st != DELIVER) for (int i = 0; i < N; i++) before[i] = r.p.got[i];
    int z = r.c.zone; r.p.f.zvClosed = z >= 0 && z < N && !u.out.valve[z] && z != valveStuck ? z : -1; r.p.f.noWater = !u.out.pump || r.p.inTotal > supply || r.p.inTotal - relayFrom > relayL; step(r, 1); }
};
static void setupWorld(World& w, const Case& c) { setup(w.r.c, w.r.p, 3); for (int i = 0; i < NZ; i++) { Crop& z = w.r.c.cfg.z[i]; z.enabled = i < N; if (i < N) { z.area = 2; z.tank_L = 43; w.r.p.tank[i] = 43; w.r.p.zl[i] = c.start[i]; w.r.p.use[i] = c.use_L / 3 / 86400; } }
  World* p = &w; w.r.p.tamper = [p](Inputs& s) { for (int i = 0; i < N; i++) { s.zone[i].online = p->silentS < 10;                 // the machine's own program keeps the last answer of a kit for 10 s
      s.zone[i].level_L = p->u.out.shown_L[i]; s.zone[i].arrived_L = p->u.out.arrived_L[i]; } }; }
static bool delivering(World& w, float litres) { return w.r.c.st == DELIVER && w.r.p.got[w.r.c.zone] - w.before[w.r.c.zone] > litres; }
int main(int argc, char** argv) {
  bool once = false; double t0 = 0;
  const Case C[] = {
    {"normal, loops nearly empty at the start", {5, 6, 7}, 20, 10, nullptr},
    {"normal, loops at different levels", {12, 24, 33}, 20, 10, nullptr},
    {"thirsty July garden, 30 L a day", {24, 24, 24}, 30, 10, nullptr},
    {"arrival meters 0.02 L wrong", {5, 6, 7}, 20, 10, [](World& w, double) { w.jitter = true; }},
    {"permit ends as a delivery starts", {5, 24, 24}, 20, 4, [&](World& w, double h) { if (!once && w.r.c.st == DELIVER) { once = true; t0 = h; } w.cutPermit = once && h < 24; }},
    {"permit ends while mixing", {5, 24, 24}, 20, 4, [&](World& w, double h) { if (!once && w.r.c.st == MIX_B) once = true; w.cutPermit = once && h < 24; }},
    {"level sensor of loop 1 lost, machine idle", {12, 12, 12}, 20, 6, [](World& w, double h) { if (h > 6) w.levelBad = 0; }},
    {"level sensor of loop 1 lost in its delivery", {5, 24, 24}, 20, 6, [&](World& w, double) { if (delivering(w, 5) && w.r.c.zone == 0) w.levelBad = 0; }},
    {"level sensor of loop 1 stuck at 10 L, loop really at 30", {30, 24, 24}, 20, 6, [](World& w, double) { w.levelStuck = 0; w.stuckAt = 10; }},
    {"level sensor of loop 1 stuck at 30 L", {24, 24, 24}, 20, 10, [](World& w, double h) { if (h > 9) { w.levelStuck = 0; w.stuckAt = 30; } }},
    {"level sensor of loop 1 drifts up 2 L a day", {24, 24, 24}, 20, 20, [](World& w, double) { w.driftL = 2; }},
    {"level sensor of loop 1 drifts down 2 L a day", {24, 24, 24}, 20, 20, [](World& w, double) { w.driftL = -2; }},
    {"loop 1 leaks 1 L an hour", {24, 24, 24}, 20, 10, [](World& w, double h) { if (h > 30) w.leakL = 1; }},
    {"loop 1 leaks half a litre an hour", {24, 24, 24}, 20, 10, [](World& w, double h) { if (h > 30) w.leakL = .5f; }},
    {"lamp signal lost, and loop 1 leaks half a litre an hour", {24, 24, 24}, 20, 10, [](World& w, double h) { w.lampWireCut = true; if (h > 30) w.leakL = .5f; }},
    {"lamps on through one night, loop 1 drinks 10 L in it", {24, 24, 24}, 20, 10, [](World& w, double) { w.longNight = true; }},
    {"loop 1 leaks a fifth of a litre an hour", {24, 24, 24}, 20, 10, [](World& w, double h) { if (h > 30) w.leakL = .2f; }},
    {"loop 1 loses 30 L in 10 minutes as its turn begins", {21, 30, 30}, 20, 6, [&](World& w, double h) { if (!once && w.u.out.valve[0]) { once = true; t0 = h; } w.leakL = once && h < t0 + 1. / 6 ? 120 : 0; }},
    {"loop 1 leaks 1 L an hour and the reset button is jammed", {24, 24, 24}, 20, 6, [](World& w, double h) { w.jammed = true; if (h > 30) w.leakL = 1; }},
    {"drinking with the sun, loop 1 drinks 12 L a day", {24, 24, 24}, 24, 10, [](World& w, double) { w.sun[0] = 12; w.sun[1] = w.sun[2] = 9; }},
    {"drinking with the sun, loop 1 drinks 15 L a day", {24, 24, 24}, 27, 10, [](World& w, double) { w.sun[0] = 15; w.sun[1] = w.sun[2] = 6; }},
    {"winter, 6 L a day in all", {24, 30, 36}, 6, 20, nullptr},
    {"loop 1 drained for travel and switched out of use", {24, 24, 24}, 20, 10, [](World& w, double h) { if (h > 9) { w.in.inUse[0] = false; w.leakL = 60; } }},
    {"valve of loop 1 stuck open", {5, 24, 24}, 20, 6, [](World& w, double) { w.valveStuck = 0; }},
    {"valve of loop 1 stuck open and its sensor stuck at 10 L, loop really at 30", {30, 24, 24}, 20, 6, [](World& w, double) { w.valveStuck = 0; w.levelStuck = 0; w.stuckAt = 10; }},
    {"float of loop 1 stuck and its sensor stuck at 10 L, loop really at 30", {30, 24, 24}, 20, 6, [](World& w, double) { w.floatStuck = 0; w.levelStuck = 0; w.stuckAt = 10; }},
    {"memory damaged at a restart", {12, 24, 33}, 20, 6, [&](World& w, double h) { if (!once && h > 33) { once = true; levelunit::Keep k = w.u.k; k.turn = 77; w.u = levelunit::Unit(w.u.s); w.u.restart(k); } }},
    {"July, 30 L a day, and one measurement of new water", {5, 6, 7}, 30, 10, [](World& w, double h) { w.measureAt(h, 36, 1.9f); }},
    {"the unit dies, machine idle", {12, 24, 33}, 20, 4, [](World& w, double h) { if (h > 6) w.dead = true; }},
    {"the unit dies in a delivery", {5, 24, 24}, 20, 4, [&](World& w, double) { if (delivering(w, 5)) w.dead = true; }},
    {"the unit restarts in a delivery, 3 s", {5, 24, 24}, 20, 4, [&](World& w, double h) { if (!once && delivering(w, 5)) { once = true; t0 = h; } if (once && h < t0 + 3. / 3600) { w.dead = true; } else if (once && w.dead) { levelunit::Keep k = w.u.k; w.u = levelunit::Unit(w.u.s); w.u.restart(k); w.dead = false; } }},
    {"the unit is away for 36 s while the machine is idle", {12, 24, 33}, 20, 6, [&](World& w, double h) { if (h > 33 && h < 33.01) w.dead = true; else if (w.dead) { levelunit::Keep k = w.u.k; w.u = levelunit::Unit(w.u.s); w.u.restart(k); w.dead = false; } }},
    {"the unit restarts while the machine is idle, 3 s", {12, 24, 33}, 20, 6, [&](World& w, double h) { if (h > 33 && h < 33 + 3. / 3600) w.dead = true; else if (w.dead) { levelunit::Keep k = w.u.k; w.u = levelunit::Unit(w.u.s); w.u.restart(k); w.dead = false; } }},
    {"the machine's state cannot be read", {12, 24, 24}, 20, 4, [](World& w, double h) { if (h > 6) w.stateLost = true; }},
    {"the controls die", {12, 24, 24}, 20, 4, [](World& w, double h) { if (h > 6) w.controlsDead = true; }},
    {"permit contact welded shut", {5, 6, 7}, 20, 4, [](World& w, double h) { if (h > 9) w.welded = true; }},
    {"controls frozen with the permit closed, watchdog opens alive", {5, 6, 7}, 20, 4, [](World& w, double h) { if (h > 9) w.frozen = true; }},
    {"permit opens for 2 of every 7 minutes, also in batches", {5, 6, 7}, 20, 10, [](World& w, double) { w.flap = true; }},
    {"busy wire broken", {5, 6, 7}, 20, 6, [](World& w, double) { w.busyCut = true; }},
    {"emergency stop of the feed pump in a delivery", {5, 24, 24}, 20, 4, [&](World& w, double) { if (delivering(w, 5)) w.supply = 0; }},
    {"arrival meter of loop 1 dead", {5, 24, 24}, 20, 4, [](World& w, double) { w.r.p.f.meterDead = 0; }},
    {"feed water gets harder in one step, not announced", {5, 24, 24}, 20, 6, [](World& w, double h) { if (h > 31) w.r.p.f.alk = 2.0f; }},
    {"feed water gets harder in one step, machine told to measure it", {5, 24, 24}, 20, 6, [](World& w, double h) { w.measureAt(h, 33.5, 2.0f); }},
    {"feed water gets much softer in one step, measured once", {5, 24, 24}, 20, 6, [](World& w, double h) { if (h < 33.5) w.r.p.f.alk = 2.0f; w.measureAt(h, 33.5, .5f); }},
    {"feed water gets much softer in one step, measured twice", {5, 24, 24}, 20, 6, [](World& w, double h) { if (h < 33.5) w.r.p.f.alk = 2.0f; w.measureAt(h, 33.5, .5f, 2); }},
    {"feed water swings between 0.8 and 1.2 every day, measured once each time", {5, 24, 24}, 20, 10, [](World& w, double h) { double d = floor(h / 24); if (h < 33.5) w.r.p.f.alk = 1.2f; if (d > 0) w.measureAt(h, 24 * d + 9.5, fmod(d, 2) ? .8f : 1.2f); }},
    {"feed tank runs dry in a batch", {5, 24, 24}, 20, 4, [](World& w, double) { w.supply = 12; }}};
  int k = argc > 1 ? atoi(argv[1]) : 0; if (k >= (int)(sizeof C / sizeof *C)) return 1; const Case& c = C[k]; static World w; setupWorld(w, c); const char* n = c.name;
  int night = 0, starts = 0, b = 0, firstAlarmH = -1; float big = 0, sent = 0, low = 99, lowAll = 99; bool was = true; int bothOpen = 0; long openH = 0; double firstOpen = -1; unsigned seen = 0, faults = 0; double firstUnit = -1, firstMachine = -1; float s0[4]; for (int i = 0; i < 4; i++) s0[i] = w.r.p.stock[i]; float perDay[3] = {0};
  for (long m = 0; m < c.days * 864000L; m++) { double h = 7 + m / 36000.; if (c.at) c.at(w, h - 0); w.tick(h); bool idle = w.r.c.st == IDLE; float hour = fmod(h, 24); if (was && !idle && (hour < 8 || hour >= 20.01)) night++; was = idle;
    if (w.r.c.batches != (unsigned)b) { float d = (w.r.c.deliveredL - sent) / (w.r.c.batches - b); big = fmaxf(big, d); sent = w.r.c.deliveredL; b = w.r.c.batches; }
    openH += !w.u.out.healthy; if (!w.u.out.healthy && firstOpen < 0) firstOpen = h; int v = 0; for (int i = 0; i < N; i++) v += w.u.out.valve[i]; if (v > 1) bothOpen++; for (int i = 0; i < N; i++) low = fminf(low, w.r.p.zl[i]);
    if (!w.dead) { seen |= w.u.alarm; for (int i = 0; i < N; i++) faults |= w.u.k.fault[i]; if ((w.u.alarm || (w.u.k.fault[0] | w.u.k.fault[1] | w.u.k.fault[2]) & ~16u) && firstUnit < 0) firstUnit = h; }
    if (m % 864000 == 612000) w.r.c.newDay(); }
  int al = 0; char names[400] = ""; for (int i = 0; i < w.r.c.nlog && i < 64; i++) { al++; const char* t = alarmText(w.r.c.log[i].alarm).title; if (!strstr(names, t) && strlen(names) + strlen(t) < 380) { if (*names) strcat(names, " / "); strcat(names, t); } }
  auto row = [&](const char* q, float v, const char* u) { printf("%s;%s;%.1f;%s\n", n, q, v, u); };
  row("days", c.days, "-"); row("deliveries", b, "-"); row("largest delivery", big, "L"); row("started at night", night, "-"); row("two loops open at once", bothOpen, "-"); row("highest level", w.over, "L"); row("lowest level", low, "L"); for (int i = 0; i < N; i++) { char q[40]; snprintf(q, sizeof q, "loop %d at the end", i + 1); row(q, w.r.p.zl[i], "L"); }
  row("sent to the loops", w.r.c.deliveredL / c.days, "L/day"); row("to the drain", w.r.p.drainL / c.days, "L/day"); row("on the floor", w.r.p.floorL, "L"); row("drawn from the feed tank", w.r.p.inTotal / c.days, "L/day"); row("acid used", (s0[3] - w.r.p.stock[3]) * 1000 / c.days, "mL/day"); row("stock A used", (s0[0] - w.r.p.stock[0]) * 1000 / c.days, "mL/day");
  row("times the new water was measured", w.measured, "-"); row("alkalinity the machine works with at the end", w.r.c.alk, "meq/L");
  row("hours a loop was dry without an alarm", w.dryS / 3600, "h"); row("over the edge of a loop", fmaxf(0, w.over - 43), "L"); row("first alarm of the unit", firstOpen, "h"); row("most drawn in one day", w.dayMost, "L/day");
  row("busy at most", w.busyMost / 60, "min"); row("alarm contact closed at the end", w.u.out.healthy, "-"); row("hours with the alarm contact open", openH / 36000., "h");
  row("machine waits for a person", w.r.c.st == HOLD, "-"); row("machine alarms", al, "-"); row("unit alarms seen", seen, "bits"); row("loop faults seen", faults, "bits"); printf("%s;machine alarm names;%s;-\n", n, names); }
