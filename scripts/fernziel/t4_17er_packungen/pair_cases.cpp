// Zahl der Faelle (C1, C2) in Schritt 2: Bahnen von Aut(C1) auf den mit C1
// vertraeglichen 17er-Packungen C2 (Burnside, Aut(C1) explizit in D4 x S7).
#include "lib17.hpp"
#include <cstdlib>
#include <numeric>
int main(int argc, char **argv) {
  Geo G(11);
  auto D = read_packings(argv[1]);
  auto A = all17(G, D);
  for (int r = 2; r < argc; r++) {
    int row = atoi(argv[r]);
    std::vector<int> sorted = D[row];
    std::sort(sorted.begin(), sorted.end());
    std::vector<std::vector<int>> aut;
    std::vector<int> rest(7);
    std::iota(rest.begin(), rest.end(), 4);
    do
      for (int k = 0; k < 4; k++)
        for (int m = 0; m < 2; m++) {
          std::vector<int> p(11);
          for (int i = 0; i < 4; i++) p[i] = m ? (k + 4 - i) % 4 : (k + i) % 4;
          for (int i = 4; i < 11; i++) p[i] = rest[i - 4];
          std::vector<int> im;
          for (int t : D[row]) im.push_back(G.tid[p[G.tv[t][0]]][p[G.tv[t][1]]][p[G.tv[t][2]]]);
          std::sort(im.begin(), im.end());
          if (im == sorted) aut.push_back(p);
        }
    while (std::next_permutation(rest.begin(), rest.end()));
    long long comp = 0, fix = 0;
    for (auto &P : A) {
      if (inter(P.tri, A[row].tri) || (P.leave & A[row].leave)) continue;
      comp++;
      for (auto &p : aut) {
        Pack17 Q{{{0, 0, 0}}, 0};
        for (int t = 0; t < 165; t++) if (tget(P.tri, t)) tset(Q.tri, G.tid[p[G.tv[t][0]]][p[G.tv[t][1]]][p[G.tv[t][2]]]);
        for (int e = 0; e < 55; e++) if (P.leave >> e & 1) Q.leave |= U(1) << G.eid[p[G.ea[e]]][p[G.eb[e]]];
        fix += !memcmp(&Q, &P, sizeof Q);
      }
    }
    printf("C1 = Zeile %d: |Aut| = %zu, vertraegliche C2 = %lld, Faelle bis auf Aut(C1) = %lld (Rest %lld)\n", row,
           aut.size(), comp, fix / (long long)aut.size(), fix % (long long)aut.size());
  }
}
