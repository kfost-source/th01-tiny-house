// SPDX-License-Identifier: GPL-3.0-or-later
// How long 1 L of 1 N acid lasts in the unchanged Nutrient Dosing Machine 3.11.0, in water of different alkalinity (a measure of how much acid it takes). Simulation only.
// Uses the garden's level unit cases as they are.   run: python garden/acid/acid.py /path/to/nutrient-dosing-machine/v3/controls
#define main unit_main
#include "unit_cases.cpp"
#undef main
int main(int argc, char** argv) {
  float alk = atof(argv[1]), use = atof(argv[2]), first = atof(argv[3]); int days = atoi(argv[4]); static World w; Case c = {"acid", {24, 24, 24}, use, days, nullptr}; setupWorld(w, c);
  w.r.p.f.alk = alk; w.r.c.alk = alk; w.r.p.stock[T_ACID] = first; float feed0 = w.r.p.inTotal, warned = -1, lastDay = 0, left = first, sent = 0; unsigned b = 0;
  for (long m = 0; m < days * 864000L; m++) { double h = 7 + m / 36000.; w.tick(h); for (int t = T_A; t <= T_C; t++) if (w.r.p.stock[t] < 4) w.r.p.stock[t] = 8; if (w.r.p.stock[T_EC] < .3f) w.r.p.stock[T_EC] = 1; if (w.r.p.stock[T_BASE] < .3f) w.r.p.stock[T_BASE] = 1;
    if (warned < 0 && w.r.c.active[AL_STOCK_LOW] && w.r.c.alarmZone[AL_STOCK_LOW] == T_ACID) warned = w.r.p.stock[T_ACID];
    if (w.r.c.batches != b) { b = w.r.c.batches; lastDay = (h - 7) / 24; left = w.r.p.stock[T_ACID]; sent = w.r.c.deliveredL; } if (m % 864000 == 612000) w.r.c.newDay(); }
  char names[300] = ""; for (int i = 0; i < w.r.c.nlog && i < 64; i++) { const char* t = alarmText(w.r.c.log[i].alarm).title; if (!strstr(names, t) && strlen(names) + strlen(t) < 280) { if (*names) strcat(names, " / "); strcat(names, t); } }
  printf("%.2f;%.1f;%.2f;%d;%u;%.1f;%.1f;%.3f;%.3f;%.3f;%d;%s\n", alk, use, first, days, b, lastDay, sent, warned, left, w.r.p.stock[T_ACID], w.r.c.st == HOLD, names); }
