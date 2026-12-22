// Partnersuche mit joint.hpp fuer feste Faerbungen c_P (220 Objektfarben je
// Zeile, Anker Q = Punkt 10): Seite Q frei, Farbnamen am Paar 01.
// Querkontrolle zu Astras partner.cpp an der C5-Liste; mit Knotenlimit.
#include "joint.hpp"
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <sstream>
int main(int argc, char **argv) {
  int lines = atoi(argv[1]);
  long long lim = atoll(argv[2]);
  int cells = argc > 3 ? atoi(argv[3]) : 1;
  std::string line;
  int li = 0;
  while (li < lines && std::getline(std::cin, line)) {
    std::istringstream is(line);
    Joint J;
    J.use_cells = cells;
    for (int o = 0; o < 220; o++) { int c; is >> c; J.assign(0, o, c); }
    for (int k = 0; k < 10; k++) J.assign(1, J.objs_of_edge[0][k], k);
    J.node_limit = lim;
    auto t0 = std::chrono::steady_clock::now();
    J.on_solution = [&]() { return true; };
    J.dfs();
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    printf("Zeile %d: %s, Knoten %lld, Partner %lld, %.1f s\n", li, J.aborted ? "Limit" : (J.sols ? "Partner gefunden" : "vollstaendig"), J.nodes, J.sols, dt);
    fflush(stdout);
    li++;
  }
}
