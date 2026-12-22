// Positivkontrolle und Strukturdaten an bekannten Faerbungen (220 Objektfarben
// je Zeile): (1) Modellpruefung, (2) Klassengroessen, Typ jeder 17er-Klasse
// (A = |Aut| 4, B = |Aut| 8, ueber Abgleich mit der Liste aller 17er-Packungen),
// (3) Ergaenzungssuche nach Fixierung zweier 17er-Klassen (Farben umbenannt:
// C1 -> 0, C2 -> 1, Rest am Paar 01): wird die Faerbung wiedergefunden?
#include "complete.hpp"
#include "lib17.hpp"
#include <cstdlib>
#include <iostream>
#include <map>
#include <sstream>
#include <unordered_map>
struct H { size_t operator()(const std::array<U, 4> &a) const { return a[0] * 1000003 ^ a[1] * 911 ^ a[2] * 7 ^ a[3]; } };
int main(int argc, char **argv) {
  Geo G(11);
  auto D = read_packings(argv[1]);
  auto A = all17(G, D);
  int lines = atoi(argv[2]);
  long long lim = atoll(argv[3]);
  int m = argc > 4 ? atoi(argv[4]) : 2;
  std::unordered_map<std::array<U, 4>, int, H> where;
  for (size_t i = 0; i < A.size(); i++) where[{A[i].tri.w[0], A[i].tri.w[1], A[i].tri.w[2], A[i].leave}] = i;
  std::string line;
  int li = 0, found = 0;
  std::map<std::string, int> sig;
  while (li < lines && std::getline(std::cin, line)) {
    std::istringstream is(line);
    int col[220];
    for (int o = 0; o < 220; o++) is >> col[o];
    Completer C;
    for (int o = 0; o < 220; o++) { assert(C.can(o, col[o])); C.assign(o, col[o]); }
    for (int e = 0; e < 55; e++) assert(C.used[e] == 0x3FF);
    for (int a = 0; a < 11; a++) for (int X = 0; X < 10; X++) assert(C.deg[a][X] == 0 || C.deg[a][X] == 2);
    std::vector<int> c17;
    std::string s;
    for (int X = 0; X < 10; X++) {
      Pack17 P{{{0, 0, 0}}, 0};
      int nt = 0;
      for (int t = 0; t < 165; t++) if (col[55 + t] == X) tset(P.tri, t), nt++;
      for (int e = 0; e < 55; e++) if (col[e] == X) P.leave |= U(1) << e;
      if (nt == 17) {
        auto it = where.find({P.tri.w[0], P.tri.w[1], P.tri.w[2], P.leave});
        assert(it != where.end());
        c17.push_back(X);
        // Typ: Zeile innerhalb des Zyklusblocks -> Typ der Ausgangszerlegung
        s += std::to_string(it->second % 15120) + ",";
      }
    }
    // Ergaenzung ab C1 = erste, C2 = zweite 17er-Klasse
    int ren[10], k = m;
    for (int i = 0; i < 10; i++) ren[i] = -1;
    for (int i = 0; i < m; i++) ren[c17[i]] = i;
    for (int kk = 0; kk < 10; kk++) { int o = C.objs_of_edge[0][kk]; if (ren[col[o]] < 0) ren[col[o]] = k++; }
    int target[220];
    for (int o = 0; o < 220; o++) target[o] = ren[col[o]];
    Completer E;
    for (int o = 0; o < 220; o++) if (target[o] < m) E.assign(o, target[o]);
    k = m;
    for (int kk = 0; kk < 10; kk++) { int o = E.objs_of_edge[0][kk]; if (E.col[o] < 0) E.assign(o, k++); }
    bool hit = false;
    E.node_limit = lim;
    E.on_solution = [&](const int *c) { if (std::equal(c, c + 220, target)) { hit = true; return true; } return false; };
    E.dfs();
    found += hit;
    printf("Zeile %d: 17er-Klassen %zu (Zeilenindex in Zyklusblock: %s) Ergaenzung: %s nach %lld Knoten, Loesungen bis dahin %lld\n", li, c17.size(), s.c_str(), hit ? "wiedergefunden" : "NICHT gefunden", E.nodes, E.sols);
    li++;
  }
  printf("wiedergefunden %d von %d\n", found, li);
}
