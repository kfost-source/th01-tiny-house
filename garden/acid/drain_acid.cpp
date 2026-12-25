// SPDX-License-Identifier: GPL-3.0-or-later
// How much acid the unchanged Nutrient Dosing Machine 3.11.0 can send down its drain hose, and how many litres at one go. Simulation only; the faults and runs are those of sim/interfaces/dosing_faults.cpp.
// Net acid = what is left when the water's own alkalinity and the pH up in the same water are used up. Dissolved carbon dioxide is not counted.   run: python garden/acid/drain_acid.py /path/to/nutrient-dosing-machine/v3/controls
#include "plant.h"
struct Drain { double meq = 0, l = 0, sour = 0, sourest = 0, sourestL = 0, longest = 0, ph = 14; uint32_t last = 0; };
static thread_local Drain D;
static void watched(Res& r, float demand, bool reset) {
  float before = r.p.drainL; step(r, demand, reset); float d = r.p.drainL - before; if (d <= 0) return;
  if (r.t - D.last > 120000) D.meq = D.l = 0;                                        // two minutes without a drop: a new go
  D.last = r.t; D.meq -= d * r.p.out.alk; D.l += d; D.sour += d * fmaxf(0, -r.p.out.alk); if (D.meq > D.sourest) { D.sourest = D.meq; D.sourestL = D.l; } D.longest = fmax(D.longest, D.l); D.ph = fmin(D.ph, r.p.out.ph()); }
#define step watched
#define main faults_main
#include "dosing_faults.cpp"
#undef main
#undef step
int main(int argc, char** argv) {
  std::vector<Fault> L; const char* keep[] = {"no fault", "acid", "pH probe", "pH up", "stock pump A", "fine"}; for (auto& f : faults()) for (auto k : keep) if (strstr(f.name, k)) { L.push_back(f); break; }
  struct Job { size_t f; float a; int w, h; Drain d; float acid; }; std::vector<Job> J; for (size_t f = 0; f < L.size(); f++) for (float a : {.1f, 1.5f}) for (int w : {(int)MIX_A, (int)DELIVER}) for (int h : {0, 1}) J.push_back({f, a, w, h, Drain(), 0});
  std::atomic<size_t> next{0}; std::vector<std::thread> W; for (unsigned n = std::max(1u, std::thread::hardware_concurrency()); n--;) W.emplace_back([&] { for (size_t i; (i = next++) < J.size();) { D = Drain(); J[i].acid = go(L[J[i].f], J[i].a, J[i].w, J[i].h, 1, {110, 94}).acidUsed; J[i].d = D; } }); for (auto& t : W) t.join();
  printf("fault,alk_meq_l,begins,helper,worst_go_net_acid_meq,that_go_l,longest_go_l,all_sour_water_meq,lowest_ph,acid_left_bottle_ml\n");
  for (auto& j : J) printf("\"%s\",%.1f,%s,%d,%.0f,%.1f,%.1f,%.0f,%.2f,%.0f\n", L[j.f].name, j.a, j.w == MIX_A ? "mixing" : "delivering", j.h, j.d.sourest, j.d.sourestL, j.d.longest, j.d.sour, j.d.ph, j.acid); }
