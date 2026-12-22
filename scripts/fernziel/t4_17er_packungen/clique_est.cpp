// Messung zu Vorschlag "alle 17er-Klassen zuerst": Knuth-Schaetzung der Zahl
// geordneter Folgen (C2, ..., Cm) vertraeglicher 17er-Packungen zu festem
// C1 (Typvertreter), (a) nur paarweise Vertraeglichkeit, (b) zusaetzlich ohne
// Widerspruch nach Einheitspropagation der Einzelfaerbung (Stichprobe von bis
// zu S Kandidaten je Stufe, Anteil hochgerechnet).
#include "complete.hpp"
#include "lib17.hpp"
#include <cmath>
#include <cstdlib>
void put(Completer &C, const Pack17 &P, int X, std::vector<int> &trail) {
  for (int t = 0; t < 165; t++) if (tget(P.tri, t)) C.assign(55 + t, X), trail.push_back(55 + t);
  for (int e = 0; e < 55; e++) if (P.leave >> e & 1) C.assign(e, X), trail.push_back(e);
}
int main(int argc, char **argv) {
  Geo G(11);
  auto D = read_packings(argv[1]);
  auto A = all17(G, D);
  int r1 = atoi(argv[2]), m = atoi(argv[3]), paths = atoi(argv[4]), S = atoi(argv[5]);
  std::mt19937_64 rng(4242);
  std::vector<double> sumA(m + 1, 0), sumB(m + 1, 0);
  std::vector<int> base;
  for (size_t i = 0; i < A.size(); i++)
    if (!inter(A[i].tri, A[r1].tri) && !(A[i].leave & A[r1].leave)) base.push_back(i);
  for (int p = 0; p < paths; p++) {
    Completer C;
    std::vector<int> trail;
    put(C, A[r1], 0, trail);
    std::vector<int> cand = base;
    std::vector<int> chosen{r1};
    double wA = 1, wB = 1;
    for (int lev = 2; lev <= m; lev++) {
      // (a) paarweise vertraeglich mit allen gewaehlten
      std::vector<int> c2;
      for (int i : cand) {
        bool ok = true;
        for (int j : chosen) if (inter(A[i].tri, A[j].tri) || (A[i].leave & A[j].leave)) { ok = false; break; }
        if (ok) c2.push_back(i);
      }
      cand = c2;
      if (cand.empty()) { wA = wB = 0; break; }
      wA *= cand.size();
      // (b) Stichprobe mit Propagation
      std::vector<int> pass;
      int tries = std::min<int>(S, cand.size());
      for (int s = 0; s < tries; s++) {
        int i = cand[rng() % cand.size()];
        size_t mark = trail.size();
        bool ok = true;
        for (int t = 0; t < 165 && ok; t++) if (tget(A[i].tri, t)) { if (!C.can(55 + t, lev - 1)) ok = false; else C.assign(55 + t, lev - 1), trail.push_back(55 + t); }
        for (int e = 0; e < 55 && ok; e++) if (A[i].leave >> e & 1) { if (!C.can(e, lev - 1)) ok = false; else C.assign(e, lev - 1), trail.push_back(e); }
        if (ok) ok = C.propagate(trail);
        C.undo(trail, mark);
        if (ok) pass.push_back(i);
      }
      if (pass.empty()) { wB = 0; sumA[lev] += wA; break; }
      wB *= cand.size() * double(pass.size()) / tries;
      sumA[lev] += wA, sumB[lev] += wB;
      int pick = pass[rng() % pass.size()];
      chosen.push_back(pick);
      put(C, A[pick], lev - 1, trail);
      bool ok = C.propagate(trail);
      assert(ok);
    }
  }
  for (int lev = 2; lev <= m; lev++) {
    double f = 1;
    for (int k = 2; k <= lev - 1; k++) f *= k; // ungeordnet C2..C_lev
    printf("m=%d: geordnete Folgen (a) %.3g (b) %.3g ; als Mengen {C2..Cm}: (a) %.3g (b) %.3g\n", lev,
           sumA[lev] / paths, sumB[lev] / paths, sumA[lev] / paths / f, sumB[lev] / paths / f);
  }
}
