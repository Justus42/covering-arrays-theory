// Messung: gemeinsame Suche (c_P, c_Q) bei q = 11 mit fixierter 17er-Klasse C1
// von c_P (Typvertreter, Farbe 0) und Lage des Ankers Q als Punkt 10 (je Bahn
// von Aut(C1) auf den Punkten ein Fall). Farbnamen beider Seiten am Paar 01.
// Ausgabe: Knuth-Schaetzung je Fall, optional DFS mit Knotenlimit.
#include "joint.hpp"
#include "lib17.hpp"
#include <chrono>
#include <cmath>
#include <cstdlib>
#include <numeric>
int main(int argc, char **argv) {
  Geo G(11);
  auto D = read_packings(argv[1]);
  int row = atoi(argv[2]), samples = atoi(argv[3]);
  long long lim = argc > 4 ? atoll(argv[4]) : 0;
  int cellsflag = argc > 5 ? atoi(argv[5]) : 1;
  auto aut = aut_of(G, D[row]);
  std::vector<int> orb(11, -1);
  for (int x = 0; x < 11; x++)
    if (orb[x] < 0)
      for (auto &p : aut) orb[p[x]] = x;
  printf("Zeile %d |Aut| = %zu, Punktbahnen:", row, aut.size());
  for (int x = 0; x < 11; x++) if (orb[x] == x) { printf(" {"); for (int y = 0; y < 11; y++) if (orb[y] == x) printf("%d,", y); printf("}"); }
  printf("\n");
  for (int q0 = 0; q0 < 11; q0++) {
    if (orb[q0] != q0) continue;
    int pi[11];
    for (int i = 0; i < 11; i++) pi[i] = i;
    std::swap(pi[q0], pi[10]);
    Joint J;
    J.use_cells = cellsflag;
    for (int t : D[row]) J.assign(0, 55 + G.tid[pi[G.tv[t][0]]][pi[G.tv[t][1]]][pi[G.tv[t][2]]], 0);
    int c4[4][2] = {{0, 1}, {1, 2}, {2, 3}, {3, 0}};
    for (auto &e : c4) J.assign(0, G.eid[pi[e[0]]][pi[e[1]]], 0);
    int X = 1;
    for (int k = 0; k < 10; k++) { int o = J.objs_of_edge[0][k]; if (J.col[0][o] < 0) J.assign(0, o, X++); }
    for (int k = 0; k < 10; k++) J.assign(1, J.objs_of_edge[0][k], k);
    double sn = 0, ss = 0, sn2 = 0;
    J.rng.seed(1000 + q0);
    for (int s = 0; s < samples; s++) { auto [a, b] = J.knuth(); sn += a, ss += b, sn2 += a * a; }
    sn /= samples, ss /= samples;
    printf("Q = Punkt %d (Bahn): Knuth Knoten ~ %.3g (Standardfehler %.2g), Loesungen ~ %.3g", q0, sn, sqrt(std::max(0.0, sn2 / samples - sn * sn) / samples), ss);
    if (lim) {
      auto t0 = std::chrono::steady_clock::now();
      J.node_limit = lim;
      J.dfs();
      double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
      printf(" | DFS %lld Knoten%s, %.0f Knoten/s, Loesungen %lld", J.nodes, J.aborted ? " (Limit)" : " (vollstaendig)", J.nodes / dt, J.sols);
    }
    printf("\n");
    fflush(stdout);
  }
}
