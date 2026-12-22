/* rim.c  N  -- classify "rims" for q = N+1 (N even, N <= 8).
 * A rim is a proper edge colouring r of K_N (vertices 0..N-1) with N colours
 * in which every colour class has N/2 or N/2-1 edges (Satz R1 in
 * T4_CUBES_OPUS.md: the values c_P(A*), c_P(AB*) on the objects through the
 * other anchor *).  Normalised: r(0,B) = B-1 (B = 1..N-1), so the colour
 * missing at 0 is N-1.  Enumerates all normalised rims, then splits them into
 * orbits of S_N (vertices) x S_N (colours) by applying all N! vertex
 * permutations to an unvisited rim and re-normalising.
 * Output: one line per orbit: "rep <orbit size> <edge colours (i<j, i>=1)>"
 * and a summary line.  Only N = 6, 8 are used (memory: 8 bytes per rim).  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int N, NE, E[64][2];
static int col[12][12];
static unsigned used[12];
static int sz[12];
static uint64_t *codes; static size_t ncodes = 0, cap = 0;
static uint64_t enc(int c[12][12]) {   /* edges among 1..N-1, 3 bits (N <= 8) */
  uint64_t x = 0;
  for (int i = 0; i < NE; i++) x = (x << 3) | (uint64_t)c[E[i][0]][E[i][1]];
  return x;
}
static void rec(int i) {
  if (i == NE) {
    for (int c = 0; c < N; c++) if (sz[c] < N / 2 - 1) return;
    if (ncodes == cap) { cap = cap ? 2 * cap : 1 << 20; codes = realloc(codes, cap * 8); }
    codes[ncodes++] = enc(col);
    return;
  }
  int a = E[i][0], b = E[i][1];
  for (int c = 0; c < N; c++) {
    if ((used[a] | used[b]) >> c & 1) continue;
    used[a] |= 1u << c; used[b] |= 1u << c; sz[c]++; col[a][b] = col[b][a] = c;
    rec(i + 1);
    used[a] &= ~(1u << c); used[b] &= ~(1u << c); sz[c]--;
  }
}
static int cmp(const void *x, const void *y) {
  uint64_t a = *(const uint64_t *)x, b = *(const uint64_t *)y;
  return a < b ? -1 : a > b;
}
static void decode(uint64_t x, int c[12][12]) {
  for (int B = 1; B < N; B++) c[0][B] = c[B][0] = B - 1;
  for (int i = NE - 1; i >= 0; i--) { int v = x & 7; x >>= 3; c[E[i][0]][E[i][1]] = c[E[i][1]][E[i][0]] = v; }
}
static long long find(uint64_t x) {
  size_t lo = 0, hi = ncodes;
  while (lo < hi) { size_t m = (lo + hi) / 2; if (codes[m] < x) lo = m + 1; else hi = m; }
  return (lo < ncodes && codes[lo] == x) ? (long long)lo : -1;
}
int main(int argc, char **argv) {
  N = atoi(argv[1]);
  for (int a = 1; a < N; a++) for (int b = a + 1; b < N; b++) { E[NE][0] = a; E[NE][1] = b; NE++; }
  for (int B = 1; B < N; B++) { col[0][B] = col[B][0] = B - 1; used[0] |= 1u << (B - 1); used[B] |= 1u << (B - 1); sz[B - 1]++; }
  rec(0);
  qsort(codes, ncodes, 8, cmp);
  fprintf(stderr, "normalised rims: %zu\n", ncodes);
  unsigned char *vis = calloc(ncodes, 1);
  int perm[12], c[12][12], d[12][12];
  long long total = 0, norb = 0;
  for (size_t s = 0; s < ncodes; s++) {
    if (vis[s]) continue;
    decode(codes[s], c);
    long long orb = 0;
    for (int i = 0; i < N; i++) perm[i] = i;
    for (;;) {   /* image under vertex permutation perm: new vertex perm[v] = old v */
      int inv[12]; for (int v = 0; v < N; v++) inv[perm[v]] = v;
      /* colour renaming: colour of edge (new 0, new B) -> B-1 */
      int ren[12]; int o0 = inv[0];
      for (int B = 1; B < N; B++) ren[c[o0][inv[B]]] = B - 1;
      { unsigned seen = 0; for (int B = 1; B < N; B++) seen |= 1u << c[o0][inv[B]];
        for (int k = 0; k < N; k++) if (!(seen >> k & 1)) ren[k] = N - 1; }
      for (int x = 0; x < N; x++) for (int y = 0; y < N; y++) if (x != y) d[x][y] = ren[c[inv[x]][inv[y]]];
      long long k = find(enc(d));
      if (k < 0) { fprintf(stderr, "image not found\n"); return 1; }
      if (!vis[k]) { vis[k] = 1; orb++; }
      /* next permutation */
      int i = N - 2; while (i >= 0 && perm[i] > perm[i + 1]) i--;
      if (i < 0) break;
      int j = N - 1; while (perm[j] < perm[i]) j--;
      int t = perm[i]; perm[i] = perm[j]; perm[j] = t;
      for (int a = i + 1, b = N - 1; a < b; a++, b--) { t = perm[a]; perm[a] = perm[b]; perm[b] = t; }
    }
    norb++; total += orb;
    printf("rep %lld", orb);
    for (int i = 0; i < NE; i++) printf(" %d", c[E[i][0]][E[i][1]]);
    printf("\n");
  }
  printf("summary N=%d normalised=%zu orbits=%lld sum_orbit_sizes=%lld\n", N, ncodes, norb, total);
  return total == (long long)ncodes ? 0 : 1;
}
