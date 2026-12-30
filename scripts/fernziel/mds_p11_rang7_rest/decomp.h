#pragma once
#include "common.h"
// Alle ungeordneten Zerlegungen w = x + y in Permutationsvektoren mit
// x0 = y0 = 0 (w0 = 0 vorausgesetzt), x < y lexikographisch.
struct Col { V x, y; uint16_t rows[55]; };
static void decomp_rec(const V &w, V &x, int pos, int ux, int uy, vector<pair<V,V>> &out) {
  if (pos == 11) {
    V y;
    for (int i = 0; i < 11; i++) y[i] = md(w[i] - x[i]);
    if (x < y) out.push_back({x, y});
    return;
  }
  int free = 2047 & ~ux;
  while (free) {
    int v = __builtin_ctz(free); free &= free - 1;
    int yv = md(w[pos] - v);
    if (uy >> yv & 1) continue;
    x[pos] = v;
    decomp_rec(w, x, pos + 1, ux | 1 << v, uy | 1 << yv, out);
  }
}
static vector<pair<V,V>> decompose(const V &w) {
  assert(w[0] == 0);
  vector<pair<V,V>> out;
  V x{}; x[0] = 0;
  decomp_rec(w, x, 1, 1, 1, out);
  return out;
}
static inline void colrows(const V &x, const V &y, uint16_t *rows) {
  int d = 0, k = 0;
  for (int i = 0; i < 11; i++)
    for (int j = 0; j < i; j++) {
      int v = md(x[i] - x[j] - y[i] + y[j]);
      rows[k++] = d + min(v, 11 - v);
      d += 6;
    }
}
