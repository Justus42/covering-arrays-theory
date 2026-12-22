// Schritt 1, Weg A: direkte Kanonisierung mit nauty (densenauty).
// Eingabe: je Zeile eine Packung (Tripelnummern wie common.hpp) auf n Punkten.
// Graph: n Punktknoten | b Blockknoten (Inzidenz), Partition Punkte|Bloecke.
// Ausgabe: Zahl der Typen, je Typ |Aut| (Ordnung der Gruppe auf den Punkten,
// = Automorphismengruppe des Inzidenzgraphen, da Bloecke durch Punkte
// bestimmt sind), Zahl der Eingabezeilen je Typ und ein Vertreter.
#define MAXN 64
extern "C" {
#include "nauty.h"
}
#include "common.hpp"
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
int main(int argc, char **argv) {
  int n = atoi(argv[1]);
  Geo G(n);
  std::string line;
  std::map<std::vector<setword>, std::pair<long long, std::pair<double, std::string>>> types;
  long long rows = 0;
  while (std::getline(std::cin, line)) {
    std::istringstream is(line);
    std::vector<int> t;
    int x;
    while (is >> x) t.push_back(x);
    int b = t.size(), N = n + b, m = SETWORDSNEEDED(N);
    graph g[MAXN * 1], cg[MAXN * 1];
    int lab[MAXN], ptn[MAXN], orbits[MAXN];
    static DEFAULTOPTIONS_GRAPH(opt);
    statsblk st;
    opt.getcanon = TRUE;
    opt.defaultptn = FALSE;
    EMPTYGRAPH(g, m, N);
    for (int i = 0; i < b; i++)
      for (int v : G.tv[t[i]]) ADDONEEDGE(g, v, n + i, m);
    for (int i = 0; i < N; i++) lab[i] = i, ptn[i] = 1;
    ptn[n - 1] = 0, ptn[N - 1] = 0;
    densenauty(g, lab, ptn, orbits, &opt, &st, m, N, cg);
    std::vector<setword> key(cg, cg + N * m);
    auto &e = types[key];
    if (e.first++ == 0) e.second = {st.grpsize1 * pow(10.0, st.grpsize2), line};
    rows++;
  }
  printf("Eingabezeilen %lld, Typen %zu\n", rows, types.size());
  int i = 0;
  for (auto &[k, v] : types)
    printf("Typ %d: |Aut| = %.0f, Zeilen %lld, Vertreter: %s\n", i++, v.second.first, v.first, v.second.second.c_str());
}
