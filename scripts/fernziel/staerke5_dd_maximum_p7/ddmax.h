/* Exakte Russian-Doll-Suche nach dem DD-Maximum eines markierten Graphsatzes.
   Knoten = Kanten (d,a), d aus der D-Klasse (42), a aus dem Graphsatz (48), B = a d.
   Zulaessig: verschiedene d, verschiedene a, det(B_i - B_j) != 0, DD fuer alle Dreier
   (ueber DD-A: det(a_k - (F + E d_k^-1)) != 0, F = (B_j-B_i)(d_j-d_i)^-1, E = B_i - F d_i).
   Russian Doll ueber die Reihenfolge der d: f[i] = Maximum mit d-Positionen >= i.
   Vollstaendig: jede Auswahl wird in aufsteigender d-Reihenfolge genau einmal aufgezaehlt;
   gestrichen wird nur, was eine Paar- oder DD-Bedingung verletzt oder per Schranke
   (Tiefe + offene Domaenen, Tiefe + f[j], Tiefe + |Vereinigung der a|) nicht mehr > best kann. */
#include "common.h"
static M2 SA[64]; static int nA;
static uint64_t badmask[NM];
static M2 Dinv[64];
static int ord[64];                 /* Position -> Index in DC */
static int fdoll[65];
typedef struct { int d, a; M2 B; } Edge;
static Edge chosen[64], bestsol[64];
static int best, stopflag, goal;
static long long nodes;
static void rd_rec(uint64_t *dom, const int *open, int nopen, int depth) {
  nodes++;
  for (int t = 0; t < nopen; t++) {
    if (stopflag) return;
    int j = open[t];
    if (depth + (nopen - t) <= best) return;
    if (depth + fdoll[j] <= best) return;
    uint64_t un = 0; for (int q = t; q < nopen; q++) un |= dom[open[q]];
    if (depth + __builtin_popcountll(un) <= best) return;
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
      uint64_t nd[64]; int open2[64], n2 = 0;
      int rem = nopen - t - 1;
      for (int q = t + 1; q < nopen; q++) {
        int k = open[q];
        if (depth + 1 + n2 + (nopen - q) <= best) break;
        uint64_t v = dom[k] & ~(1ULL << a) & ~badmask[menc(mmul(B, Dinv[ord[k]]))];
        for (int e = 0; e < depth && v; e++)
          v &= ~badmask[menc(madd(Fs[e], mmul(Es[e], Dinv[ord[k]])))];
        if (v) { nd[k] = v; open2[n2++] = k; }
      }
      (void)rem;
      chosen[depth].d = j; chosen[depth].a = a; chosen[depth].B = B;
      if (depth + 1 > best) {
        best = depth + 1; memcpy(bestsol, chosen, sizeof(Edge) * best);
        if (best >= goal) { stopflag = 1; return; }
      }
      if (n2 && depth + 1 + n2 > best) rd_rec(nd, open2, n2, depth + 1);
    }
  }
}
static void setup_A(const M2 *A, int n) {
  nA = n; for (int i = 0; i < n; i++) SA[i] = A[i];
  for (int e = 0; e < NM; e++) { badmask[e] = 0; M2 T = mdec(e);
    for (int i = 0; i < n; i++) if (!mdet(msub(SA[i], T))) badmask[e] |= 1ULL << i; }
  for (int k = 0; k < nD; k++) Dinv[k] = minvm(DC[k]);
}
/* volles Russian Doll; liefert Maximum, Zeuge in bestsol (Positionen -> ord) */
static int npos;   /* Anzahl Positionen (Teilmenge der D-Klasse ueber ord) */
static int ddmax_full(long long *nodesOut, int verbose) {
  uint64_t full = (nA == 64) ? ~0ULL : ((1ULL << nA) - 1);
  if (!npos) npos = nD;
  int nD = npos;
  fdoll[nD] = 0; nodes = 0;
  Edge keep[64]; int keepn = 0;
  for (int i = nD - 1; i >= 0; i--) {
    best = fdoll[i + 1]; goal = fdoll[i + 1] + 1; stopflag = 0;
    /* Auswahl mit erstem d an Position i */
    uint64_t dom[64]; int open[64], no = 0;
    open[no++] = i; dom[i] = full;
    for (int k = i + 1; k < nD; k++) { dom[k] = full; open[no++] = k; }
    /* nur Zweig t = 0 (erstes Element = i): rd_rec iteriert ueber t, also eigener Einstieg */
    {
      int j = i; M2 Dj = DC[ord[j]]; uint64_t m = dom[j];
      while (m && !stopflag) {
        int a = __builtin_ctzll(m); m &= m - 1;
        M2 B = mmul(SA[a], Dj);
        uint64_t nd[64]; int open2[64], n2 = 0;
        for (int q = 1; q < no; q++) { int k = open[q];
          uint64_t v = full & ~(1ULL << a) & ~badmask[menc(mmul(B, Dinv[ord[k]]))];
          if (v) { nd[k] = v; open2[n2++] = k; } }
        chosen[0].d = j; chosen[0].a = a; chosen[0].B = B;
        if (1 > best) { best = 1; memcpy(bestsol, chosen, sizeof(Edge)); if (best >= goal) { stopflag = 1; break; } }
        if (n2 && 1 + n2 > best) rd_rec(nd, open2, n2, 1);
      }
    }
    fdoll[i] = best;
    if (best > keepn) { keepn = best; memcpy(keep, bestsol, sizeof(Edge) * best); }
    if (verbose) { fprintf(stderr, "  f[%d] = %d  (Knoten %lld)\n", i, fdoll[i], nodes); }
  }
  memcpy(bestsol, keep, sizeof(Edge) * keepn);
  *nodesOut = nodes;
  return fdoll[0];
}
/* unabhaengige Pruefung eines Zeugen: Mitgliedschaft, Paare, alle Dreier per 6x6-Rang */
static int verify_witness(const Edge *E, int n) {
  for (int i = 0; i < n; i++) {
    M2 Di = DC[ord[E[i].d]];
    if (!meq(E[i].B, mmul(SA[E[i].a], Di))) return 0;
    if (mtr(Di) != 0 || mdet(Di) != RHO) return 0;
    for (int j = 0; j < i; j++) {
      if (E[i].d == E[j].d || E[i].a == E[j].a) return 0;
      if (!mdet(msub(E[i].B, E[j].B)) || !mdet(msub(SA[E[i].a], SA[E[j].a]))) return 0;
      for (int k = 0; k < j; k++) {
        M2 D[3] = { Di, DC[ord[E[j].d]], DC[ord[E[k].d]] }, B[3] = { E[i].B, E[j].B, E[k].B };
        if (!dd6(D, B)) return 0;
      }
    }
  }
  return 1;
}
