// Messung Schritt 2: C1 = Typvertreter (Farbe 0), C2 = zufaellige vertraegliche
// 17er-Packung (Farbe 1), Farbnamen 2..9 ueber die 8 freien Objekte am Paar 01.
// Knuth-Schaetzung des Ergaenzungsbaums je (C1, C2).
#include "complete.hpp"
#include "lib17.hpp"
#include <chrono>
#include <cstdlib>
#include <cmath>
void put(Completer &C, const Pack17 &P, int X) {
  for (int t = 0; t < 165; t++) if (tget(P.tri, t)) C.assign(55 + t, X);
  for (int e = 0; e < 55; e++) if (P.leave >> e & 1) C.assign(e, X);
}
void name_colours(Completer &C) {
  int X = 2;
  for (int k = 0; k < 10; k++) {
    int o = C.objs_of_edge[0][k];
    if (C.col[o] < 0) { assert(C.can(o, X)); C.assign(o, X++); }
  }
  assert(X == 10);
}
int main(int argc, char **argv) {
  Geo G(11);
  auto D = read_packings(argv[1]);
  auto A = all17(G, D);
  int r1 = atoi(argv[2]), npairs = atoi(argv[3]), samples = atoi(argv[4]);
  long long lim = argc > 5 ? atoll(argv[5]) : 0;
  std::mt19937_64 rng(12345);
  std::vector<int> comp;
  for (size_t i = 0; i < A.size(); i++)
    if (!inter(A[i].tri, A[r1].tri) && !(A[i].leave & A[r1].leave)) comp.push_back(i);
  printf("C1=%d vertraegliche C2: %zu\n", r1, comp.size());
  double tot_nodes = 0, tot_sols = 0;
  for (int p = 0; p < npairs; p++) {
    int r2 = comp[rng() % comp.size()];
    Completer C;
    C.rng.seed(p + 1);
    put(C, A[r1], 0), put(C, A[r2], 1), name_colours(C);
    double sn = 0, ss = 0, sn2 = 0;
    for (int s = 0; s < samples; s++) {
      auto [a, b] = C.knuth();
      sn += a, ss += b, sn2 += a * a;
    }
    sn /= samples, ss /= samples;
    tot_nodes += sn, tot_sols += ss;
    printf("C2=%d Knoten ~ %.3g (sd/sqrt %.2g) Loesungen ~ %.3g", r2, sn, sqrt(sn2 / samples - sn * sn) / sqrt(samples), ss);
    if (lim) {
      auto t0 = std::chrono::steady_clock::now();
      C.node_limit = lim;
      C.dfs();
      double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
      printf(" | DFS %lld Knoten %s, %.0f Knoten/s, Loesungen %lld", C.nodes, C.aborted ? "(Limit)" : "(vollstaendig)", C.nodes / dt, C.sols);
    }
    printf("\n");
    fflush(stdout);
  }
  printf("Mittel je Paar: Knoten %.3g, Loesungen %.3g\n", tot_nodes / npairs, tot_sols / npairs);
}
