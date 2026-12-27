/* Gegenlese Astra §4: Paarbahnen unabhaengig zaehlen (Union-Find statt
   Erstauftreten), Orthogonalitaet, Isotropie, Permutationsfreiheit der
   Ankergeraden bei nichtorthogonalen Paaren. p = 11, C99, nur libc. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define P 11
static int inv[P];
/* normierte Permutationen y: y(0)=0, y(1)=1; Index ueber Rang in 9! */
static int fact[11];
static int code(const int *y) { /* Lehmer-Code der Positionen 2..10 auf Werte 2..10 */
  int used[P] = {0}, c = 0;
  for (int i = 2; i < P; i++) {
    int r = 0;
    for (int v = 2; v < y[i]; v++) if (!used[v]) r++;
    used[y[i]] = 1;
    c += r * fact[P - 1 - i];
  }
  return c;
}
static void decode(int c, int *y) {
  int used[P] = {0};
  y[0] = 0; y[1] = 1;
  for (int i = 2; i < P; i++) {
    int r = c / fact[P - 1 - i]; c %= fact[P - 1 - i];
    for (int v = 2; v < P; v++) if (!used[v]) { if (r == 0) { y[i] = v; used[v] = 1; break; } r--; }
  }
}
static void normal(int *z) { /* z mod Konstanten und Skalar: z(0)=0, z(1)=1 */
  int c = z[0];
  for (int i = 0; i < P; i++) z[i] = (z[i] - c + P) % P;
  int s = inv[z[1]];
  for (int i = 0; i < P; i++) z[i] = z[i] * s % P;
}
static int *par;
static int find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void unite(int a, int b) { a = find(a); b = find(b); if (a != b) par[a < b ? b : a] = a < b ? a : b; }
int main(void) {
  for (int i = 1; i < P; i++) for (int j = 1; j < P; j++) if (i * j % P == 1) inv[i] = j;
  fact[0] = 1; for (int i = 1; i < 11; i++) fact[i] = fact[i - 1] * i;
  int n = fact[9];
  par = malloc(sizeof(int) * n);
  for (int i = 0; i < n; i++) par[i] = i;
  int y[P], z[P];
  long isoFail = 0, lineFail = 0;
  for (int c = 0; c < n; c++) {
    decode(c, y);
    if (code(y) != c) { puts("code error"); return 1; }
    /* Isotropie */
    int s = 0; for (int i = 0; i < P; i++) s += y[i] * y[i]; if (s % P) isoFail++;
    /* Erzeuger: i -> i+1, i -> 2i (2 erzeugt F_11^*), Inversion */
    for (int g = 0; g < 3; g++) {
      for (int i = 0; i < P; i++) {
        if (g == 0) z[i] = y[(i + 1) % P];
        else if (g == 1) z[i] = y[2 * i % P];
        else z[y[i]] = i;
      }
      normal(z);
      unite(c, code(z));
    }
  }
  /* Bahnen zaehlen; Identitaet (c=0) ist die Diagonale */
  long orbits = 0, orth = 0, non = 0, orthPts = 0;
  int *sz = calloc(n, sizeof(int));
  for (int c = 0; c < n; c++) sz[find(c)]++;
  for (int c = 0; c < n; c++) if (find(c) == c) {
    orbits++;
    if (c == 0) continue;
    decode(c, y);
    int d = 0; for (int i = 0; i < P; i++) d += i * y[i];
    if (d % P == 0) { orth++; orthPts += sz[c]; } else non++;
  }
  /* Ankergerade: fuer jede nichtorthogonale y ist X+t y (t=1..10) keine Permutation */
  for (int c = 1; c < n; c++) {
    decode(c, y);
    int d = 0; for (int i = 0; i < P; i++) d += i * y[i];
    if (d % P == 0) continue;
    for (int t = 1; t < P; t++) {
      int seen = 0;
      for (int i = 0; i < P; i++) seen |= 1 << ((i + t * y[i]) % P);
      if (seen == (1 << P) - 1) lineFail++;
    }
  }
  printf("normierte Permutationen %d (= 9!)\n", n);
  printf("Isotropie verletzt %ld\n", isoFail);
  printf("Paarbahnen ohne Diagonale %ld: orthogonal %ld, nichtorthogonal %ld\n", orbits - 1, orth, non);
  printf("Punkte in orthogonalen Bahnen %ld\n", orthPts);
  printf("Permutationen X+ty auf nichtorthogonalen Ankergeraden %ld\n", lineFail);
  return 0;
}
