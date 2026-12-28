/* Schnelle, baumgleiche Fassung von staerke5_dd_maximum_p7/decide.h (Ziel-t-Entscheidung).
   Gleiche Verzweigung (offenes d mit kleinster Domaene, Zweige je a, dann "d auslassen"),
   gleiche Schnitte, gleiche Reihenfolge -> identische Knotenzahlen (Kontrolle in run_all.sh).
   Neu ist nur die Arithmetik: eine 2x2-Matrix wird als Zeilenpaar (r1, r2), r = 7a + b, gefuehrt;
   menc(X) = 49 r1 + r2; Produkt mit fester Matrix N zeilenweise per Tabelle rm[N][r];
   Summe/Differenz zeilenweise per Tabelle. Alle Tabellen werden aus common.h-Routinen erzeugt. */
#include "../staerke5_dd_maximum_p7/ddmax.h"
typedef struct { uint8_t r1, r2; } RM;
static uint8_t ADD[49][49], SUB[49][49];
static uint8_t RMdinv[64][49];          /* Zeile * Dinv[k] */
static uint8_t RMd[64][49];             /* Zeile * D[k] */
static uint8_t RMid[64][64][49];        /* Zeile * (D[j]-D[e])^-1 */
static RM SB[64][64];                   /* B = SA[a] * D[j] */
static int rowmul(int r, M2 N) { int x = r / 7, y = r % 7; return md(x * N.a + y * N.c) * 7 + md(x * N.b + y * N.d); }
static RM toRM(M2 X) { RM r = { (uint8_t)(X.a * 7 + X.b), (uint8_t)(X.c * 7 + X.d) }; return r; }
static void fast_setup(void) {
  for (int r = 0; r < 49; r++) for (int s = 0; s < 49; s++) {
    ADD[r][s] = md(r / 7 + s / 7) * 7 + md(r % 7 + s % 7);
    SUB[r][s] = md(r / 7 - s / 7) * 7 + md(r % 7 - s % 7);
  }
  for (int k = 0; k < nD; k++) for (int r = 0; r < 49; r++) { RMdinv[k][r] = rowmul(r, Dinv[k]); RMd[k][r] = rowmul(r, DC[k]); }
  for (int j = 0; j < nD; j++) for (int e = 0; e < nD; e++) if (j != e) {
    M2 iv = minvm(msub(DC[j], DC[e]));
    for (int r = 0; r < 49; r++) RMid[j][e][r] = rowmul(r, iv);
  }
}
static void fast_setupA(void) {
  for (int a = 0; a < nA; a++) for (int j = 0; j < nD; j++) SB[a][j] = toRM(mmul(SA[a], DC[j]));
}
typedef struct { int d, a; RM B; } FEdge;
static FEdge fch[64];
static int ftarget; static long long fnodes, fcap; static int ffound, fcapped;
static FEdge fsol[64];
/* Vorzeichensymmetrie sigma: (d,a) -> (-d,a) erhaelt Paar- und DD-Bedingung (x -> -x, u -> -u im
   6x6-System; det(-X) = det X fuer 2x2). SYM=1: an der Wurzel wird d0 = DC[ord[0]] ohne Auslassen
   gesetzt und fuer den Partner -d0 nur a > a(d0) zugelassen (Normierung, siehe Bericht §3). */
static int USE_SYM = 0, SYMP = -1;
static void f_rec(const uint64_t *dom, const int *open, int nopen, int depth) {
  if (ffound || fcapped) return;
  if (fcap && fnodes >= fcap) { fcapped = 1; return; }
  fnodes++;
  if (depth >= ftarget) { ffound = 1; memcpy(fsol, fch, sizeof(FEdge) * depth); return; }
  if (depth + nopen < ftarget) return;
  uint64_t un = 0; for (int q = 0; q < nopen; q++) un |= dom[open[q]];
  if (depth + __builtin_popcountll(un) < ftarget) return;
  int bq = 0, bc = __builtin_popcountll(dom[open[0]]);
  for (int q = 1; q < nopen; q++) { int c = __builtin_popcountll(dom[open[q]]); if (c < bc) { bc = c; bq = q; } }
  int j = open[bq];
  int rest[64], nrest = 0;
  for (int q = 0; q < nopen; q++) if (q != bq) rest[nrest++] = open[q];
  int dj = ord[j];
  int symroot = (USE_SYM && depth == 0);
  if (symroot) j = open[bq = 0], dj = ord[j];
  if (symroot) { nrest = 0; for (int q = 1; q < nopen; q++) rest[nrest++] = open[q]; }
  uint64_t m = dom[j];
  while (m) {
    int a = __builtin_ctzll(m); m &= m - 1;
    RM B = SB[a][dj];
    RM F[64], E[64];
    for (int e = 0; e < depth; e++) {
      int de = ord[fch[e].d];
      int s1 = SUB[B.r1][fch[e].B.r1], s2 = SUB[B.r2][fch[e].B.r2];
      F[e].r1 = RMid[dj][de][s1]; F[e].r2 = RMid[dj][de][s2];
      E[e].r1 = SUB[B.r1][RMd[dj][F[e].r1]]; E[e].r2 = SUB[B.r2][RMd[dj][F[e].r2]];
    }
    uint64_t nd[64]; int open2[64], n2 = 0, dead = 0;
    uint64_t abit = ~(1ULL << a);
    for (int q = 0; q < nrest; q++) {
      int k = rest[q], dk = ord[k];
      const uint8_t *rk = RMdinv[dk];
      uint64_t v = dom[k] & abit & ~badmask[rk[B.r1] * 49 + rk[B.r2]];
      if (symroot && k == SYMP) v &= ~((2ULL << a) - 1);
      for (int e = 0; e < depth && v; e++)
        v &= ~badmask[ADD[F[e].r1][rk[E[e].r1]] * 49 + ADD[F[e].r2][rk[E[e].r2]]];
      if (v) { nd[k] = v; open2[n2++] = k; } else dead++;
      if (depth + 1 + (nrest - dead) < ftarget) break;
    }
    if (depth + 1 + n2 < ftarget && depth + 1 < ftarget) continue;
    fch[depth].d = j; fch[depth].a = a; fch[depth].B = B;
    f_rec(nd, open2, n2, depth + 1);
    if (ffound || fcapped) return;
  }
  if (symroot) return;               /* Normierung: d0 wird benutzt */
  f_rec(dom, rest, nrest, depth);   /* d auslassen */
}
static int fdecide(int t, const uint64_t *dom0, const int *open0, int nopen0, long long cap, long long *nodesOut) {
  if (USE_SYM) { SYMP = -1; M2 m0 = msc(DC[ord[0]], -1);
    for (int k = 0; k < nD; k++) if (meq(DC[ord[k]], m0)) SYMP = k;
    if (SYMP < 0 || open0[0] != 0 || nopen0 != nD) { fprintf(stderr, "SYM: Voraussetzung verletzt\n"); exit(3); } }
  ftarget = t; fnodes = 0; fcap = cap; ffound = 0; fcapped = 0;
  f_rec(dom0, open0, nopen0, 0);
  *nodesOut = fnodes;
  return ffound ? 1 : (fcapped ? -1 : 0);
}
/* Zeuge in Edge-Form fuer verify_witness (6x6-Rang aller Dreier, aus ddmax.h) */
static void fsol_edges(Edge *out, int n) {
  for (int i = 0; i < n; i++) { out[i].d = fsol[i].d; out[i].a = fsol[i].a; out[i].B = mmul(SA[fsol[i].a], DC[ord[fsol[i].d]]); }
}
