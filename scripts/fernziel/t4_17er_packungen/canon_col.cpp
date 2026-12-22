// Kanonisierung vollstaendiger Einzelfaerbungen (q = 11) mit nauty unter
// S_11 (Punkte) x S_10 (Farben). Eingabe: Zeilen "FAERBUNG key c0..c219".
// Ausgabe: Zahl der Typen, je Typ |Aut|, Klassengroessen; Vertreter nach
// Datei argv[1] (220 Objektfarben je Zeile).
#define MAXN 512
extern "C" {
#include "nauty.h"
}
#include "common.hpp"
#include <cmath>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
int main(int argc, char **argv) {
  Geo G(11);
  const int q = 11, NC = 10, NO = 220, N = q + NC + NO, m = SETWORDSNEEDED(N);
  std::map<std::vector<setword>, std::pair<double, std::vector<int>>> types;
  std::string line;
  long long rows = 0;
  while (std::getline(std::cin, line)) {
    std::istringstream is(line);
    std::string tag, key;
    is >> tag >> key;
    if (tag != "FAERBUNG") continue;
    std::vector<int> c(NO);
    for (auto &x : c) is >> x;
    std::vector<graph> g(N * m), cg(N * m);
    int lab[MAXN], ptn[MAXN], orbits[MAXN];
    static DEFAULTOPTIONS_GRAPH(opt);
    statsblk st;
    opt.getcanon = TRUE, opt.defaultptn = FALSE;
    EMPTYGRAPH(g.data(), m, N);
    for (int o = 0; o < NO; o++) {
      int v = q + NC + o;
      if (o < 55) {
        ADDONEEDGE(g.data(), G.ea[o], v, m);
        ADDONEEDGE(g.data(), G.eb[o], v, m);
      } else
        for (int x : G.tv[o - 55]) ADDONEEDGE(g.data(), x, v, m);
      ADDONEEDGE(g.data(), q + c[o], v, m);
    }
    int k = 0;
    for (int i = 0; i < q; i++) lab[k] = i, ptn[k++] = 1;
    ptn[k - 1] = 0;
    for (int i = 0; i < NC; i++) lab[k] = q + i, ptn[k++] = 1;
    ptn[k - 1] = 0;
    for (int o = 0; o < 55; o++) lab[k] = q + NC + o, ptn[k++] = 1;
    ptn[k - 1] = 0;
    for (int o = 55; o < NO; o++) lab[k] = q + NC + o, ptn[k++] = 1;
    ptn[k - 1] = 0;
    densenauty(g.data(), lab, ptn, orbits, &opt, &st, m, N, cg.data());
    if (!types.count(cg)) types[cg] = {st.grpsize1 * pow(10.0, st.grpsize2), c};
    rows++;
  }
  printf("Faerbungen %lld, Isomorphietypen %zu\n", rows, types.size());
  FILE *f = fopen(argv[1], "w");
  std::map<std::pair<double, std::string>, int> stat;
  for (auto &[k, v] : types) {
    int sz[10] = {};
    for (int o = 55; o < NO; o++) sz[v.second[o]]++;
    std::sort(sz, sz + 10);
    std::string s;
    for (int i = 0; i < 10; i++) s += std::to_string(sz[i]) + (i < 9 ? "," : "");
    stat[{v.first, s}]++;
    for (int o = 0; o < NO; o++) fprintf(f, "%d%c", v.second[o], o + 1 < NO ? ' ' : '\n');
  }
  fclose(f);
  for (auto &[k, c] : stat) printf("  |Aut| = %.0f, Klassengroessen %s: %d Typen\n", k.first, k.second.c_str(), c);
}
