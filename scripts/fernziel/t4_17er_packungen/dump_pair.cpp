// Gibt fuer C1 = Zeile r1 und k zufaellige vertraegliche C2 die Objektfarben
// (220 Eintraege, -1 frei) aus; mit Benennung = 1 zusaetzlich die Farbnamen
// 2..9 an den freien Objekten ueber dem Paar 01 (fuer die Elementsuche/SAT).
#include "complete.hpp"
#include "lib17.hpp"
#include <cstdlib>
int main(int argc, char **argv) {
  Geo G(11);
  auto D = read_packings(argv[1]);
  auto A = all17(G, D);
  int r1 = atoi(argv[2]), k = atoi(argv[3]);
  std::mt19937_64 rng(atoi(argv[4]));
  int naming = argc > 5 ? atoi(argv[5]) : 1;
  std::vector<int> comp;
  for (size_t i = 0; i < A.size(); i++)
    if (!inter(A[i].tri, A[r1].tri) && !(A[i].leave & A[r1].leave)) comp.push_back(i);
  for (int p = 0; p < k; p++) {
    int r2 = comp[rng() % comp.size()];
    Completer C;
    for (int j = 0; j < 2; j++) {
      auto &P = A[j ? r2 : r1];
      for (int t = 0; t < 165; t++) if (tget(P.tri, t)) C.assign(55 + t, j);
      for (int e = 0; e < 55; e++) if (P.leave >> e & 1) C.assign(e, j);
    }
    int X = 2;
    if (naming)
      for (int kk = 0; kk < 10; kk++) { int o = C.objs_of_edge[0][kk]; if (C.col[o] < 0) C.assign(o, X++); }
    printf("%d", r2);
    for (int o = 0; o < 220; o++) printf(" %d", C.col[o]);
    printf("\n");
  }
}
