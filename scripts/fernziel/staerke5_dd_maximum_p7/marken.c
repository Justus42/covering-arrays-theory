/* Markierungsklassen einer Spreizung: alle 50*49 geordneten Marken (erste -> x=0, zweite -> y=0),
   kanonische Form des Graphsatzes unter A -> P A Q (P,Q in GL(2,7)), d.h. Bahnen der vollen
   linearen Automorphismengruppe auf geordneten Komponentenpaaren.
   Aufruf: marken <typ>  mit typ = andre:<maske> | nearfield
   Ausgabe: je Klasse Vertreter (erste,zweite), Bahngroesse, Fingerabdruck der kanonischen Form. */
#include "common.h"
static uint64_t fnv(const int *x, int n) { uint64_t h = 1469598103934665603ULL; for (int i = 0; i < n; i++) { h ^= (uint64_t)x[i]; h *= 1099511628211ULL; } return h; }
int main(int argc, char **argv) {
  make_PGL();
  Spread S = load_spread(argv[1]);
  static int can[2450][48]; static int fi[2450], se[2450]; int nm = 0;
  for (int f = 0; f < S.n; f++) for (int s = 0; s < S.n; s++) if (f != s) {
    M2 A[64]; int n = marked_graphs(&S, f, s, A);
    if (n != 48) { puts("Markierungsfehler"); return 1; }
    canon(A, n, can[nm]); fi[nm] = f; se[nm] = s; nm++;
  }
  int ncl = 0, rep[2450], sz[2450];
  for (int i = 0; i < nm; i++) {
    int c = -1;
    for (int r = 0; r < ncl && c < 0; r++) if (!memcmp(can[rep[r]], can[i], sizeof(int) * 48)) c = r;
    if (c < 0) { c = ncl++; rep[c] = i; sz[c] = 0; }
    sz[c]++;
  }
  printf("%s: %d Marken, %d Klassen\n", argv[1], nm, ncl);
  for (int r = 0; r < ncl; r++)
    printf("klasse %d vertreter %d %d bahn %d fp %016llx\n", r, fi[rep[r]], se[rep[r]], sz[r], (unsigned long long)fnv(can[rep[r]], 48));
  return 0;
}
