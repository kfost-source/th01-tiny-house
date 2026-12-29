// SPDX-License-Identifier: GPL-3.0-or-later
// Can the unchanged dosing machine hold the garden's tanks near one low level all day, with many small deliveries? The house's level unit is set to small deliveries and one hour of rest.
//   NDM=/path/to/clone/v3/controls; g++ -std=gnu++11 -O2 -w -I$NDM/core -I$NDM/sim small_batches.cpp -o small_batches -pthread;  ./small_batches 5 22.5      (litres a delivery, litres a day of the garden)
// Simulation only. The three loops drink .45 / .40 / .15 of the day. Levels stand in a tank of 43 L, 41.3 is "full": only the swing below it counts here.
#define main cases_main
#include "unit_cases.cpp"
#undef main
int main(int argc, char** argv) {
  float most = atof(argv[1]), day = atof(argv[2]); int days = 6; const Case c = {"", {41, 41, 41}, day, days, nullptr}; static World w; setupWorld(w, c);
  if (most < 20) w.u.s.rest_s = 3600; w.u.s.most_L = most; const float share[3] = {.45f, .40f, .15f}; for (int i = 0; i < N; i++) w.sun[i] = day * share[i]; float low[3] = {99, 99, 99};
  for (long m = 0; m < days * 864000L; m++) { double h = 7 + m / 36000.; w.tick(h); if (h > 31) for (int i = 0; i < N; i++) low[i] = fminf(low[i], w.r.p.zl[i]); if (m % 864000 == 612000) w.r.c.newDay(); }
  printf("%.1f L a delivery, %.1f L a day: %.1f deliveries a day, %.1f L a day to the loops, %.1f L a day into the can, lowest below full %.1f / %.1f / %.1f L, busy at most %.0f min, machine waits for a person %d, unit alarms %u\n", most, day, w.r.c.batches / (float)days, w.r.c.deliveredL / days, w.r.p.drainL / days, 41.3f - low[0], 41.3f - low[1], 41.3f - low[2], w.busyMost / 60, w.r.c.st == HOLD, w.u.alarm); }
