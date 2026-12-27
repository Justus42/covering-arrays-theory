/* Russian-Doll-Suche mit festem Praefix (k feste Kanten).
   Positionen 0..np-1 -> DC-Index pord[]; Startdomaenen pdom[] (bereits mit allen Paar- und
   DD-Verboten gegen das Praefix gefiltert). g[i] = Maximum zusaetzlicher Kanten mit Positionen >= i.
   Vollstaendig: Aufzaehlung in aufsteigender Positionsreihenfolge; Schnitt nur durch verletzte
   Bedingungen oder Schranken (zusaetzlich + offene Positionen, + g[j], + |Vereinigung a|) <= best. */
#include "common.h"
typedef struct { int d, a; M2 B; } Edge;   /* d = DC-Index */
static M2 RA[64]; static int rnA;
static uint64_t rbad[NM];
static M2 RDinv[64];
static Edge rch[64];                 /* Praefix + aktuelle Kanten */
static int rk;                        /* Praefixlaenge */
static int pord[64], rnp, rg[65];
static int rbest, rgoal, rstop;
static Edge rbestsol[64];
static long long rnodes;
static void rsetup(const M2 *A, int n) {
  rnA = n; for (int i = 0; i < n; i++) RA[i] = A[i];
  for (int e = 0; e < NM; e++) { rbad[e] = 0; M2 T = mdec(e);
    for (int i = 0; i < n; i++) if (!mdet(msub(RA[i], T))) rbad[e] |= 1ULL << i; }
  for (int k = 0; k < nD; k++) RDinv[k] = minvm(DC[k]);
}
/* Domaene von DC-Index dk nach neuer Kante (Index e in rch, mit allen frueheren 0..e-1) filtern */
static uint64_t rfilter(uint64_t v, int e, int dk) {
  Edge *n = &rch[e];
  v &= ~(1ULL << n->a) & ~rbad[menc(mmul(n->B, RDinv[dk]))];
  M2 Dn = DC[n->d];
  for (int f = 0; f < e && v; f++) {
    M2 F = mmul(msub(n->B, rch[f].B), minvm(msub(Dn, DC[rch[f].d])));
    M2 E = msub(n->B, mmul(F, Dn));
    v &= ~rbad[menc(madd(F, mmul(E, RDinv[dk])))];
  }
  return v;
}
static void rrec(uint64_t *dom, const int *open, int nopen, int depth) {   /* depth = Anzahl rch */
  rnodes++;
  int add = depth - rk;
  for (int t = 0; t < nopen; t++) {
    if (rstop) return;
    int j = open[t];
    if (add + (nopen - t) <= rbest) return;
    if (add + rg[j] <= rbest) return;
    uint64_t un = 0; for (int q = t; q < nopen; q++) un |= dom[open[q]];
    if (add + __builtin_popcountll(un) <= rbest) return;
    int dj = pord[j]; M2 Dj = DC[dj];
    uint64_t m = dom[j];
    while (m) {
      int a = __builtin_ctzll(m); m &= m - 1;
      rch[depth].d = dj; rch[depth].a = a; rch[depth].B = mmul(RA[a], Dj);
      uint64_t nd[64]; int open2[64], n2 = 0;
      for (int q = t + 1; q < nopen; q++) {
        if (add + 1 + n2 + (nopen - q) <= rbest) break;
        int k = open[q];
        uint64_t v = rfilter(dom[k], depth, pord[k]);
        if (v) { nd[k] = v; open2[n2++] = k; }
      }
      if (add + 1 > rbest) {
        rbest = add + 1; memcpy(rbestsol, rch, sizeof(Edge) * (depth + 1));
        if (rbest >= rgoal) { rstop = 1; return; }
      }
      if (n2 && add + 1 + n2 > rbest) rrec(nd, open2, n2, depth + 1);
      if (rstop) return;
    }
  }
}
/* volles RDS ueber np Positionen; Rueckgabe Maximum zusaetzlicher Kanten (Zeuge: rbestsol, Laenge rk+max),
   -1 bei Zeitlimit (dann rlast = letzte fertige Position, rg[rlast] gueltig). */
static int rlast;
static double (*rclock)(void); static double rtlimit, rtstart;
static int rds_run(const uint64_t *pdom, int np, int verbose) {
  rnp = np; rg[np] = 0; rnodes = 0;
  Edge keep[64]; int keepn = 0; memcpy(keep, rch, sizeof(Edge) * rk);
  for (int i = np - 1; i >= 0; i--) {
    rbest = rg[i + 1]; rgoal = rg[i + 1] + 1; rstop = 0;
    int open[64], no = 0; uint64_t dom[64];
    for (int k = i; k < np; k++) { dom[k] = pdom[k]; if (pdom[k]) open[no++] = k; }
    if (no && open[0] == i) {
      /* nur Auswahlen mit erster Position i: rrec mit nur t = 0 erzwingen */
      int dj = pord[i]; M2 Dj = DC[dj]; uint64_t m = dom[i];
      while (m && !rstop) {
        int a = __builtin_ctzll(m); m &= m - 1;
        rch[rk].d = dj; rch[rk].a = a; rch[rk].B = mmul(RA[a], Dj);
        uint64_t nd[64]; int open2[64], n2 = 0;
        for (int q = 1; q < no; q++) { int k = open[q]; uint64_t v = rfilter(dom[k], rk, pord[k]); if (v) { nd[k] = v; open2[n2++] = k; } }
        if (1 > rbest) { rbest = 1; memcpy(rbestsol, rch, sizeof(Edge) * (rk + 1)); if (rbest >= rgoal) { rstop = 1; break; } }
        if (n2 && 1 + n2 > rbest) rrec(nd, open2, n2, rk + 1);
      }
    }
    rg[i] = rbest;
    if (rbest > keepn) { keepn = rbest; memcpy(keep, rbestsol, sizeof(Edge) * (rk + rbest)); }
    rlast = i;
    if (verbose) { fprintf(stderr, "      g[%d] = %d (Knoten %lld)\n", i, rg[i], rnodes); fflush(stderr); }
    if (rtlimit > 0 && rclock() - rtstart > rtlimit && i > 0) { memcpy(rbestsol, keep, sizeof(Edge) * (rk + keepn)); return -1; }
  }
  memcpy(rbestsol, keep, sizeof(Edge) * (rk + keepn));
  return rg[0];
}
/* unabhaengige Pruefung: Mitgliedschaft, Verschiedenheit, Paare, alle Dreier per 6x6-Rang */
static int rverify(const Edge *E, int n) {
  for (int i = 0; i < n; i++) {
    M2 Di = DC[E[i].d];
    if (mtr(Di) != 0 || mdet(Di) != RHO) return 0;
    if (!meq(E[i].B, mmul(RA[E[i].a], Di))) return 0;
    for (int j = 0; j < i; j++) {
      if (E[i].d == E[j].d || E[i].a == E[j].a) return 0;
      if (!mdet(msub(E[i].B, E[j].B)) || !mdet(msub(RA[E[i].a], RA[E[j].a]))) return 0;
      for (int k = 0; k < j; k++) {
        M2 D[3] = { Di, DC[E[j].d], DC[E[k].d] }, B[3] = { E[i].B, E[j].B, E[k].B };
        if (!dd6(D, B)) return 0;
      }
    }
  }
  return 1;
}
