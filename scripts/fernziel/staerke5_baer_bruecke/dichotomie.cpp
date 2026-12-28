// Check of Lemma D (dichotomy, from Ball-Lavrauw Thm 39): for an arc K in PG(2,q), q odd,
// |K| = q+2-t >= 2t+2, every point P outside K lies on at most 2t tangents or on |K| tangents (free).
// Test arcs: conic of PG(2,49) minus s random points (t = s+1), s = 1..15, several draws each.
// Also: parity tau(P) = |K| (mod 2) and the count sum_{P on an external line} tau(P) = |K| t.
#include "geo.h"
using namespace geo;

int main() {
  init_plane();
  std::vector<int> C;
  for (int t = 0; t < Q; t++) C.push_back(pidx(V3{1, t, MUL[t][t]}));
  C.push_back(pidx(V3{0, 0, 1}));
  Rng rng(427413);
  printf("Lemma D an Kegelschnitt minus s Punkten (q = 49): s, |K|, t, 2t, Ziehungen, freie Punkte (min-max),\n");
  printf("  max tau ausserhalb freier Punkte, Verletzungen 2t < tau < |K|, Paritaetsfehler, Summenprobe externe Gerade\n");
  for (int s = 1; s <= 15; s++) {
    int draws = 4, fmin = 1 << 30, fmax = 0, taumax = 0, viol = 0, parity = 0, sumok = 0, sumtests = 0;
    for (int d = 0; d < draws; d++) {
      std::vector<int> K = C;
      for (int r = 0; r < s; r++) K.erase(K.begin() + rng.below((int)K.size()));
      int n = (int)K.size(), t = Q + 2 - n;
      if (n < 2 * t + 2) { printf("Voraussetzung verletzt\n"); return 1; }
      ArcInfo ai = analyse(K);
      if (!ai.arc) { printf("kein Bogen\n"); return 1; }
      std::vector<char> inK(NPT, 0);
      for (int p : K) inK[p] = 1;
      int nf = 0;
      for (int p = 0; p < NPT; p++) {
        if (inK[p]) continue;
        int tau = ai.tau[p];
        if (tau == n) nf++;
        else {
          taumax = std::max(taumax, tau);
          if (tau > 2 * t) viol++;
        }
        if ((tau - n) % 2) parity++;
      }
      fmin = std::min(fmin, nf); fmax = std::max(fmax, nf);
      // external lines: sum of tau over their points equals |K| t
      for (int l = 0; l < NPT; l++)
        if (ai.cnt[l] == 0) {
          long sm = 0;
          for (int i = 0; i < Q + 1; i++) sm += ai.tau[ON[l][i]];
          sumtests++; sumok += sm == (long)n * t;
          if (sumtests > 200 * (d + 1)) break;
        }
    }
    int n = Q + 1 - s, t = s + 1;
    printf("  s=%2d |K|=%2d t=%2d 2t=%2d  %d  frei %d-%d  max tau %2d  Verl. %d  Paritaet %d  Summe %d/%d\n",
           s, n, t, 2 * t, draws, fmin, fmax, taumax, viol, parity, sumok, sumtests);
  }
  return 0;
}
