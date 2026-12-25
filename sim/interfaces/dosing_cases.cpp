// SPDX-License-Identifier: GPL-3.0-or-later
// Runs the Nutrient Dosing Machine's own simulator, unchanged, with TH-01's small garden. Simulation only: that machine was never built.
// The other project is not copied here. Build against a clone of github.com/kfost-source/nutrient-dosing-machine, version 3.11.0 (commit ff98588):
//   NDM=/path/to/clone/v3/controls; g++ -std=c++11 -O2 -w -I$NDM/core -I$NDM/sim dosing_cases.cpp -o /tmp/dosing_cases -pthread
//   (echo case,result,value,unit; for i in $(seq 0 21); do /tmp/dosing_cases $i; done) > dosing_cases.csv
#include "plant.h"
static const double DAY = 24 * 3600; static const int DAYS = 4;
// three nutrient loops of 2 m2 and 43 L each, 20 L/day in all (params/th01.yaml: garden_water 130 L; the split is ASSUMED)
static void th01(Res& r, bool kits, float alk = 1.5f) {
  setup(r.c, r.p, 3, alk);
  for (int i = 0; i < NZ; i++) { Crop& z = r.c.cfg.z[i]; z.enabled = i < 3; if (i < 3) { z.area = 2; z.tank_L = 43; r.p.tank[i] = 43; r.p.zl[i] = 30; r.p.use[i] = 20.f / 3 / DAY; } }
  if (!kits) r.p.tamper = [](Inputs& s) { for (int i = 0; i < NZ; i++) s.zone[i].online = false; };
}
static void go(Res& r, double seconds) { uint32_t end = r.t + (uint32_t)(seconds * 1000); while (r.t < end) step(r, 1); }
static bool until(Res& r, int st, double hours) { uint32_t end = r.t + (uint32_t)(hours * 3.6e6); while (r.t < end) { step(r, 1); if (r.c.st == st) return true; } return false; }
static void row(const char* name, const char* what, float v, const char* unit) { printf("%s,%s,%.1f,%s\n", name, what, v, unit); }
static void week(const char* name, bool kits) {
  Res r; th01(r, kits); for (int d = 0; d < DAYS; d++) { go(r, DAY); r.c.newDay(); }   // the firmware starts the new day; the simulator does not
  row(name, "drawn from the feed tank", r.p.inTotal / DAYS, "L/day");
  float top = 0; for (int i = 0; i < 3; i++) top = fmaxf(top, r.p.zl[i]);
  row(name, "deliveries a day", r.c.batches / (float)DAYS, "1/day"); row(name, "sent to the garden", r.c.deliveredL / DAYS, "L/day");
  row(name, "to the drain", r.p.drainL / DAYS, "L/day"); row(name, "one delivery", r.c.batches ? r.c.deliveredL / r.c.batches : 0, "L"); row(name, "fullest 43 L loop at the end (above 43 = overflows)", top, "L");
}
static float lostAt(int s, float loop, bool feed = true) {      // loop: litres left in the emptiest loop, sets the size of the delivery
  Res r; th01(r, true); r.p.zl[0] = loop; if (!until(r, s, 3)) return -1;
  if (s == DELIVER) go(r, 60);
  float d0 = r.p.drainL; Controller::Nv nv = r.c.save(); r.p.f.freeze = true; go(r, 5); r.p.f.freeze = false; Controller n; n.cfg = r.c.cfg; n.restore(nv, false); r.c = n; go(r, 300);
  if (r.p.drainL - d0 > .1f) return -2;                     // it must wait for a person
  r.p.f.noWater = !feed;                                     // feed pump P-501 switched off by the house
  r.c.acknowledge(AL_POWER_RESTORED); until(r, DUMP, .1); until(r, IDLE, 2); return r.p.drainL - d0; }
static void alk(float a) {                                    // feed water changes from coil water (0.1 meq/L) to drinking water
  Res r; th01(r, true, .1f); r.p.zl[0] = 12; until(r, DELIVER, 3); until(r, IDLE, 3); int b0 = r.c.batches; r.p.f.alk = a; r.p.zl[1] = 12; go(r, 4 * 3600);
  char n[64]; snprintf(n, sizeof n, "feed water changes from 0.1 to %.1f meq/L", a); row(n, "stops with the water-changed alarm (1 = yes)", raised(r.c, AL_ALK_CHANGED), "-"); row(n, "deliveries in the next 4 hours", r.c.batches - b0, "-");
  if (r.c.st == HOLD) { float d0 = r.p.drainL; r.c.acknowledge(AL_ALK_CHANGED); until(r, DUMP, .1); until(r, IDLE, 1); row(n, "to the drain after a person presses OK (29 L delivery)", r.p.drainL - d0, "L"); } }
// Feeding allowed from 8 to 20 h only (control design's answer to M-05 and M-24, 2026-12-24), in two ways. 4 days.
//   pump: feed pump P-501 off outside those hours, the machine knows nothing.   level: the loops are reported full to the machine outside those hours.
static void permit(const char* name, bool pump, float startHour = 20) {
  Res r; th01(r, true); bool on = false; int night = 0, b = 0; float least = 99;
  if (!pump) r.p.tamper = [&on](Inputs& s) { if (!on) for (int i = 0; i < 3; i++) s.zone[i].level_L = 43; };
  for (int m = 0; m < DAYS * 1440; m++) { float h = fmodf(startHour + m / 60.f, 24); on = h >= 8 && h < 20; if (pump) r.p.f.noWater = !on; bool idle = r.c.st == IDLE; go(r, 60);
    if (!on && idle && r.c.st != IDLE) night++; b = r.c.batches; for (int i = 0; i < 3; i++) least = fminf(least, r.p.zl[i]); if (m % 1440 == 239) r.c.newDay(); }
  row(name, "deliveries in 4 days", b, "-"); row(name, "batches begun at night", night, "-"); row(name, "emptiest 43 L loop", least, "L"); row(name, "to the drain", r.p.drainL / DAYS, "L/day");
  row(name, "stopped until a person comes (1 = yes)", r.c.st == HOLD || raised(r.c, AL_NO_WATER) || raised(r.c, AL_ZONE_METER), "-"); }
// The unit between our level sensors and the unchanged machine (project decision of 2026-12-24): shows the loop as full without the permit, and never more than 20 L of free room.
//   CUT:   it shows max(true level, 0.96 tank - 20) at every moment.
//   FLOW:  it adds an offset to the true level, and holds it from the first litre that arrives until 150 s after the last one.
//   IDLE:  the same, but the offset may change only while the machine itself says that it is idle (its GET /state), and 150 s after the last litre.
// gapOff: the permit ends 5 s into the first delivery, before any water has arrived. jitter: the arrival meters read up to 0.02 L wrong.
enum Rule { CUT, FLOW, IDLE_ONLY };
static void unit(const char* name, Rule rule, float tank, float start, float startHour = 7, bool gapOff = false, bool jitter = false) {
  Res r; th01(r, true); bool on = false, ended = false; float off[3] = {0}, was[3] = {0}, wait[3] = {0}, biggest = 0, top = 0, sent = 0, inDeliver = 0, longest = 0, busy = 0; int night = 0, b = 0;
  for (int i = 0; i < 3; i++) { r.c.cfg.z[i].tank_L = tank; r.p.tank[i] = tank; r.p.zl[i] = start; }
  r.p.tamper = [&](Inputs& s) { for (int i = 0; i < 3; i++) { float& L = s.zone[i].level_L; float want = fmaxf(0, (on ? .96f * tank - 20 : tank) - L);
      if (jitter) s.zone[i].arrived_L += r.p.noise(.02f); if (s.zone[i].arrived_L > was[i] + .1f) { was[i] = s.zone[i].arrived_L; wait[i] = 150; } else wait[i] = fmaxf(0, wait[i] - .1f);
      if (rule == CUT || (wait[i] <= 0 && (rule == FLOW || r.c.st == IDLE))) off[i] = want; L += off[i]; } };
  for (int m = 0; m < DAYS * 1440; m++) { float h = fmodf(startHour + m / 60.f, 24); on = h >= 8 && h < 20 && !(ended && m < 1440); bool idle = r.c.st == IDLE;
    for (int k = 0; k < 600; k++) { step(r, 1); if (gapOff && r.c.st == DELIVER && !ended && (inDeliver += .1f) >= 5) { ended = true; on = false; } busy = r.c.st == IDLE ? 0 : busy + .1f; longest = fmaxf(longest, busy); } if (!on && idle && r.c.st != IDLE) night++;
    if (r.c.batches != b) { biggest = fmaxf(biggest, (r.c.deliveredL - sent) / (r.c.batches - b)); sent = r.c.deliveredL; b = r.c.batches; } for (int i = 0; i < 3; i++) top = fmaxf(top, r.p.zl[i]); if (m % 1440 == 1019) r.c.newDay(); }
  row(name, "deliveries in 4 days", b, "-"); row(name, "largest delivery", biggest, "L"); row(name, "batches begun without the permit", night, "-"); row(name, "emptiest loop at the end", fminf(r.p.zl[0], fminf(r.p.zl[1], r.p.zl[2])), "L"); row(name, "highest level", top, "L"); row(name, "longest batch from start to end", longest / 60, "min"); row(name, "to the drain", r.p.drainL / DAYS, "L/day");
  int alarms = 0; for (int i = 0; i < r.c.nlog && i < 64; i++) { alarms++; fprintf(stderr, "%s: alarm %s\n", name, alarmText(r.c.log[i].alarm).title); } row(name, "alarms", alarms, "-"); }
int main(int argc, char** argv) {                             // one case for each argument 0 to 21, so that they can run side by side
  int k = argc > 1 ? atoi(argv[1]) : 0;
  if (k == 0) week("crop kits connected", true);
  if (k == 1) week("no crop kits", false);
  if (k >= 2 && k <= 5) { const int S[] = {DOSE_A, MIX_B, VERIFY, DELIVER}; const char* N[] = {"first dose", "mixing", "last check", "delivery"}; char w[64]; snprintf(w, sizeof w, "to the drain when power is lost at the %s", N[k - 2]);
    row("20 L delivery", w, lostAt(S[k - 2], 21), "L"); row("29 L delivery", w, lostAt(S[k - 2], 12), "L"); }
  if (k == 9) row("20 L delivery", "to the drain when the feed pump is off as well", lostAt(MIX_B, 21, false), "L");
  if (k == 10) { Res r; th01(r, false); float h = 0; for (; h < 48 && r.p.zl[0] <= 43 && r.p.zl[1] <= 43 && r.p.zl[2] <= 43; h += .1f) go(r, 360); row("no crop kits", "first 43 L loop overflows after", h, "h"); }
  if (k >= 6 && k <= 8) { const float A[] = {.2f, .4f, 1.5f}; alk(A[k - 6]); }
  if (k == 11) permit("feeding 8 to 20 h by the feed pump; first day from 20 h", true);
  if (k == 12) permit("feeding 8 to 20 h by the level signal", false);
  if (k == 13) unit("unit CUT; loops of 43 L nearly empty", CUT, 43, 5);
  if (k == 14) unit("unit IDLE; loops of 43 L nearly empty", IDLE_ONLY, 43, 5);
  if (k == 15) unit("unit IDLE; loops of 43 L half full", IDLE_ONLY, 43, 24);
  if (k == 16) unit("unit IDLE; loops entered as 50 L", IDLE_ONLY, 50, 5);
  if (k == 17) unit("unit IDLE; permit ends while mixing", IDLE_ONLY, 43, 5, 19.7f);
  if (k == 18) unit("unit FLOW; permit ends as a delivery starts", FLOW, 43, 5, 9, true);
  if (k == 19) unit("unit IDLE; permit ends as a delivery starts", IDLE_ONLY, 43, 5, 9, true);
  if (k == 20) unit("unit IDLE; arrival meters 0.02 L wrong", IDLE_ONLY, 43, 5, 7, false, true);
  if (k == 21) permit("feeding 8 to 20 h by the feed pump; first day from 9 h", true, 9);
}
