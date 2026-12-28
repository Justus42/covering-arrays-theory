/* Markierungsklassen wie staerke5_dd_maximum_p7/marken.c, schneller:
   kanonische Form = min ueber a1 in K, g in PGL(2,7) der sortierten Liste g A a1^-1 g^-1,
   wobei K = {a1 in A : Invariante inv(a1) minimal}. inv(a1) = sortierte Multimenge der
   (Spur, Determinante) von A_j a1^-1, j = 1..48. Unter A -> P A Q wird A_j a1^-1 zu
   P (A_j a1^-1) P^-1 (a1 -> P a1 Q), Spur und Determinante bleiben; K ist also aequivariant,
   und die so definierte Form ist eine Invariante der Bahn (gleiche Form <=> gleiche Bahn,
   Richtung "<=" wie bei marken.c durch Vergleich der Formen). Ausgabeformat wie marken.c.
   Aufruf: marken2 <typ> */
#include "../staerke5_dd_maximum_p7/common.h"
static uint64_t fnv(const int *x, int n) { uint64_t h = 1469598103934665603ULL; for (int i = 0; i < n; i++) { h ^= (uint64_t)x[i]; h *= 1099511628211ULL; } return h; }
static void canon2(const M2 *A, int n, int *out) {
  int inv[64][64], bestinv[64], nk = 0, K[64];
  for (int i = 0; i < n; i++) {
    M2 ai = minvm(A[i]);
    for (int j = 0; j < n; j++) { M2 x = mmul(A[j], ai); inv[i][j] = mtr(x) * P + mdet(x); }
    qsort(inv[i], n, sizeof(int), cmpint);
    if (!nk || lexless(inv[i], bestinv, n)) { memcpy(bestinv, inv[i], sizeof(int) * n); nk = 0; K[nk++] = i; }
    else if (!memcmp(inv[i], bestinv, sizeof(int) * n)) K[nk++] = i;
  }
  int best[64], cur[64], have = 0;
  for (int q = 0; q < nk; q++) {
    M2 ai = minvm(A[K[q]]);
    M2 X[64]; for (int j = 0; j < n; j++) X[j] = mmul(A[j], ai);
    for (int g = 0; g < nPGL; g++) {
      M2 G = PGL[g], Gi = minvm(G);
      for (int j = 0; j < n; j++) cur[j] = menc(mmul(mmul(G, X[j]), Gi));
      qsort(cur, n, sizeof(int), cmpint);
      if (!have || lexless(cur, best, n)) { memcpy(best, cur, sizeof(int) * n); have = 1; }
    }
  }
  memcpy(out, best, sizeof(int) * n);
}
int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "Aufruf: marken2 <typ>\n"); return 2; }
  make_PGL();
  Spread S = load_spread(argv[1]);
  const char *name = getenv("NAME") ? getenv("NAME") : argv[1];
  static int can[2450][48]; static int fi[2450], se[2450]; static uint64_t h[2450]; int nm = 0;
  for (int f = 0; f < S.n; f++) for (int s = 0; s < S.n; s++) if (f != s) {
    M2 A[64]; int n = marked_graphs(&S, f, s, A);
    if (n != 48) { puts("Markierungsfehler"); return 1; }
    canon2(A, n, can[nm]); h[nm] = fnv(can[nm], 48); fi[nm] = f; se[nm] = s; nm++;
  }
  int ncl = 0, rep[2450], sz[2450];
  for (int i = 0; i < nm; i++) {
    int c = -1;
    for (int r = 0; r < ncl && c < 0; r++) if (h[rep[r]] == h[i] && !memcmp(can[rep[r]], can[i], sizeof(int) * 48)) c = r;
    if (c < 0) { c = ncl++; rep[c] = i; sz[c] = 0; }
    sz[c]++;
  }
  printf("%s: %d Marken, %d Klassen\n", name, nm, ncl);
  for (int r = 0; r < ncl; r++)
    printf("klasse %d vertreter %d %d bahn %d fp %016llx\n", r, fi[rep[r]], se[rep[r]], sz[r], (unsigned long long)h[rep[r]]);
  return 0;
}
