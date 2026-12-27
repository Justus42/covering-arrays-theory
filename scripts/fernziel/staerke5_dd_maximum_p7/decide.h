/* Entscheidung "gibt es eine zulaessige Auswahl der Groesse >= t?" (vollstaendig).
   Verzweigung: offenes d mit kleinster Domaene; Zweige = jedes zulaessige a, und "d auslassen".
   Schnitt: Tiefe + (offene d mit nichtleerer Domaene) < t, oder Tiefe + |Vereinigung der a| < t.
   Domaenen werden exakt mit Paar- und DD-A-Verboten gefiltert (notwendige Verbote). */
#include "ddmax.h"
static int dtarget; static long long dnodes, dcap; static int dfound, dcapped;
static Edge dsol[64];
static void dec_rec(const uint64_t *dom, const int *open, int nopen, int depth) {
  if (dfound || dcapped) return;
  if (dcap && dnodes >= dcap) { dcapped = 1; return; }
  dnodes++;
  if (depth >= dtarget) { dfound = 1; memcpy(dsol, chosen, sizeof(Edge) * depth); return; }
  if (depth + nopen < dtarget) return;
  uint64_t un = 0; for (int q = 0; q < nopen; q++) un |= dom[open[q]];
  if (depth + __builtin_popcountll(un) < dtarget) return;
  int bq = 0;
  for (int q = 1; q < nopen; q++) if (__builtin_popcountll(dom[open[q]]) < __builtin_popcountll(dom[open[bq]])) bq = q;
  int j = open[bq];
  int rest[64], nrest = 0;
  for (int q = 0; q < nopen; q++) if (q != bq) rest[nrest++] = open[q];
  M2 Dj = DC[ord[j]];
  uint64_t m = dom[j];
  while (m) {
    int a = __builtin_ctzll(m); m &= m - 1;
    M2 B = mmul(SA[a], Dj);
    M2 Fs[64], Es[64];
    for (int e = 0; e < depth; e++) {
      Fs[e] = mmul(msub(B, chosen[e].B), minvm(msub(Dj, DC[ord[chosen[e].d]])));
      Es[e] = msub(B, mmul(Fs[e], Dj));
    }
    uint64_t nd[64]; int open2[64], n2 = 0, dead = 0;
    for (int q = 0; q < nrest; q++) {
      int k = rest[q];
      uint64_t v = dom[k] & ~(1ULL << a) & ~badmask[menc(mmul(B, Dinv[ord[k]]))];
      for (int e = 0; e < depth && v; e++)
        v &= ~badmask[menc(madd(Fs[e], mmul(Es[e], Dinv[ord[k]])))];
      if (v) { nd[k] = v; open2[n2++] = k; } else dead++;
      if (depth + 1 + (nrest - dead) < dtarget) break;
    }
    if (depth + 1 + n2 + 0 < dtarget && depth + 1 < dtarget) continue;
    chosen[depth].d = j; chosen[depth].a = a; chosen[depth].B = B;
    dec_rec(nd, open2, n2, depth + 1);
    if (dfound || dcapped) return;
  }
  /* d auslassen */
  dec_rec(dom, rest, nrest, depth);
}
/* Rueckgabe: 1 gefunden, 0 sicher keine, -1 Knotengrenze */
static int decide_t(int t, const uint64_t *dom0, const int *open0, int nopen0, long long cap, long long *nodesOut) {
  dtarget = t; dnodes = 0; dcap = cap; dfound = 0; dcapped = 0;
  dec_rec(dom0, open0, nopen0, 0);
  *nodesOut = dnodes;
  return dfound ? 1 : (dcapped ? -1 : 0);
}
