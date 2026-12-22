// Schritt 1a: alle Zerlegungen von K_n minus festem Viererzyklus 0-1-2-3-0
// in Dreiecke (n = 11: 17 Tripel; n = 5: 2 Tripel). Ausgabe: je Zeile die
// Tripelnummern (aufsteigend). Verzweigung: kleinste offene Kante (nach
// Auswahlzahl), alle Dreiecke durch sie -> vollstaendig.
#include "common.hpp"
#include <cstdlib>
#include <string>
int n;
Geo *G;
std::vector<int> cur;
long long sols = 0;
FILE *out;
void rec(U rem) {
  if (!rem) {
    sols++;
    std::vector<int> s = cur;
    std::sort(s.begin(), s.end());
    for (size_t i = 0; i < s.size(); i++) fprintf(out, "%d%c", s[i], i + 1 < s.size() ? ' ' : '\n');
    return;
  }
  int best = 99, be = -1;
  for (U l = rem; l; l &= l - 1) {
    int e = __builtin_ctzll(l), c = 0;
    for (int t : G->tri_of_edge[e]) c += (G->tedges[t] & rem) == G->tedges[t];
    if (c < best) best = c, be = e;
    if (!c) return;
  }
  for (int t : G->tri_of_edge[be])
    if ((G->tedges[t] & rem) == G->tedges[t]) {
      cur.push_back(t);
      rec(rem ^ G->tedges[t]);
      cur.pop_back();
    }
}
int main(int argc, char **argv) {
  n = argc > 1 ? atoi(argv[1]) : 11;
  G = new Geo(n);
  out = stdout;
  U all = (n * (n - 1) / 2 == 64) ? ~U(0) : ((U(1) << (n * (n - 1) / 2)) - 1);
  U c4 = (U(1) << G->eid[0][1]) | (U(1) << G->eid[1][2]) | (U(1) << G->eid[2][3]) | (U(1) << G->eid[3][0]);
  rec(all ^ c4);
  fprintf(stderr, "n=%d Zerlegungen von K_n - C4(0123): %lld\n", n, sols);
}
