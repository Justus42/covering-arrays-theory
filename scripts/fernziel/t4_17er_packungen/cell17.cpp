// Messung zur Kopplung auf Ebene der 17er-Klassen: Anteil der Paare (C, Y) aus
// einer 17er-Klasse C von c_P (Typvertreter, Anker Q = Punkt 10 in jeder Bahn
// von Aut(C)) und einer beliebigen beschrifteten 17er-Packung Y von c_Q (auf
// U + P, P = Punkt 10), die die Zellbedingung erfuellen: gemeinsame Bloecke in
// U (Tripel und Restkanten ohne Punkt 10) paarweise punktfremd.
#include "lib17.hpp"
#include <cstdlib>
int main(int argc, char **argv) {
  Geo G(11);
  auto D = read_packings(argv[1]);
  auto A = all17(G, D);
  for (int r = 2; r < argc; r++) {
    int row = atoi(argv[r]);
    auto aut = aut_of(G, D[row]);
    for (int q0 : point_orbit_reps(aut)) {
      int pi[11];
      std::iota(pi, pi + 11, 0);
      std::swap(pi[q0], pi[10]);
      // Bloecke von C in U: Tripel ohne 10, Restkanten ohne 10
      std::vector<int> ct, ce;
      for (int t : D[row]) {
        int a = pi[G.tv[t][0]], b = pi[G.tv[t][1]], c = pi[G.tv[t][2]];
        if (a != 10 && b != 10 && c != 10) ct.push_back(G.tid[a][b][c]);
      }
      int c4[4][2] = {{0, 1}, {1, 2}, {2, 3}, {3, 0}};
      for (auto &e : c4) { int a = pi[e[0]], b = pi[e[1]]; if (a != 10 && b != 10) ce.push_back(G.eid[a][b]); }
      long long ok = 0;
      for (auto &Y : A) {
        int used = 0; // Punkte der gemeinsamen Bloecke
        bool good = true;
        for (int t : ct)
          if (tget(Y.tri, t)) {
            int m = (1 << G.tv[t][0]) | (1 << G.tv[t][1]) | (1 << G.tv[t][2]);
            if (used & m) { good = false; break; }
            used |= m;
          }
        if (good)
          for (int e : ce)
            if (Y.leave >> e & 1) {
              int m = (1 << G.ea[e]) | (1 << G.eb[e]);
              if (used & m) { good = false; break; }
              used |= m;
            }
        ok += good;
      }
      printf("C = Zeile %d, Q = Punkt %d: Bloecke in U %zu Tripel + %zu Restkanten; zellvertraegliche Y: %lld von %zu (%.4f)\n",
             row, q0, ct.size(), ce.size(), ok, A.size(), double(ok) / A.size());
    }
  }
}
