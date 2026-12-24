// SPDX-License-Identifier: CERN-OHL-S-2.0
// Runs the Nutrient Dosing Machine's own simulator, unchanged, with TH-01's small garden. Simulation only: that machine was never built.
// The other project is not copied here. Build against a clone of github.com/kfost-source/nutrient-dosing-machine, version 3.11.0 (commit ff98588):
//   NDM=/path/to/clone/v3/controls; g++ -std=c++11 -O2 -w -I$NDM/core -I$NDM/sim dosing_cases.cpp -o /tmp/dosing_cases -pthread
//   (echo case,result,value,unit; for i in 0 1 2 3 4 5 6 7 8 9 10; do /tmp/dosing_cases $i; done) > dosing_cases.csv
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
int main(int argc, char** argv) {                             // one case for each argument 0 to 10, so that they can run side by side
  int k = argc > 1 ? atoi(argv[1]) : 0;
  if (k == 0) week("crop kits connected", true);
  if (k == 1) week("no crop kits", false);
  if (k >= 2 && k <= 5) { const int S[] = {DOSE_A, MIX_B, VERIFY, DELIVER}; const char* N[] = {"first dose", "mixing", "last check", "delivery"}; char w[64]; snprintf(w, sizeof w, "to the drain when power is lost at the %s", N[k - 2]);
    row("20 L delivery", w, lostAt(S[k - 2], 21), "L"); row("29 L delivery", w, lostAt(S[k - 2], 12), "L"); }
  if (k == 9) row("20 L delivery", "to the drain when the feed pump is off as well", lostAt(MIX_B, 21, false), "L");
  if (k == 10) { Res r; th01(r, false); float h = 0; for (; h < 48 && r.p.zl[0] <= 43 && r.p.zl[1] <= 43 && r.p.zl[2] <= 43; h += .1f) go(r, 360); row("no crop kits", "first 43 L loop overflows after", h, "h"); }
  if (k >= 6 && k <= 8) { const float A[] = {.2f, .4f, 1.5f}; alk(A[k - 6]); }
}
