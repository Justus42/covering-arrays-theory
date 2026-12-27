/* Teil 3: Relaxation "nur Dreier durch feste Basiskanten".
   Basis = die ersten b Kanten einer zulaessigen Auswahl (b = 1, 2). Gesucht: grosse Mengen weiterer Kanten,
   paarweise zulaessig (verschiedene d, a; B-Differenz invertierbar), DD nur fuer Dreier, die eine
   Basiskante enthalten. Nach dem Steigungslemma heisst das: fuer jede Basiskante i sind die Steigungen
   S^i_k = (B_k - B_i)(D_k - D_i)^-1 paarweise entfernt. Lokale Suche (nur Untergrenze, Zeuge geprueft).
   Aufruf: basisrelax <typ> <erste> <zweite> <b> <iter> <seed> */
#include "rds.h"
static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int nb; static Edge base[4];
static int compat(const Edge *x, const Edge *y) {   /* Paar + DD mit jeder Basiskante */
  if (x->d == y->d || x->a == y->a) return 0;
  if (!mdet(msub(x->B, y->B))) return 0;
  for (int i = 0; i < nb; i++) {
    M2 D3[3] = { DC[base[i].d], DC[x->d], DC[y->d] }, B3[3] = { base[i].B, x->B, y->B };
    if (!dd6(D3, B3)) return 0;
  }
  return 1;
}
int main(int argc, char **argv) {
  make_D();
  Spread S = load_spread(argv[1]);
  int f = atoi(argv[2]), s = atoi(argv[3]); nb = atoi(argv[4]); long iters = atol(argv[5]); rs = atoll(argv[6]) + 99;
  M2 A[64]; int n = marked_graphs(&S, f, s, A); rsetup(A, n);
  /* Basis: Kanten (0,0), (1, erste zulaessige a) */
  base[0].d = 0; base[0].a = 0; base[0].B = mmul(RA[0], DC[0]);
  if (nb > 1) { for (int a = 1; a < n; a++) { Edge e = { 1, a, mmul(RA[a], DC[1]) }; if (mdet(msub(e.B, base[0].B))) { base[1] = e; break; } } }
  /* Kandidaten: mit allen Basiskanten paarweise zulaessig und (bei b=2) DD mit dem Basispaar */
  static Edge C[4096]; int nc = 0;
  for (int d = 0; d < nD; d++) for (int a = 0; a < n; a++) {
    Edge e = { d, a, mmul(RA[a], DC[d]) }; int ok = 1;
    for (int i = 0; i < nb && ok; i++) { if (e.d == base[i].d || e.a == base[i].a || !mdet(msub(e.B, base[i].B))) ok = 0; }
    if (ok && nb == 2) { M2 D3[3] = { DC[base[0].d], DC[base[1].d], DC[d] }, B3[3] = { base[0].B, base[1].B, e.B }; if (!dd6(D3, B3)) ok = 0; }
    if (ok) C[nc++] = e; }
  /* Adjazenz als Bitsets */
  int W = (nc + 63) / 64; uint64_t *adj = calloc((size_t)nc * W, 8);
  for (int x = 0; x < nc; x++) for (int y = 0; y < x; y++) if (compat(&C[x], &C[y])) { adj[(size_t)x * W + y / 64] |= 1ULL << (y % 64); adj[(size_t)y * W + x / 64] |= 1ULL << (x % 64); }
  /* lokale Suche fuer grosse Clique */
  int *cur = malloc(sizeof(int) * nc), ncur = 0, *bestc = malloc(sizeof(int) * nc), nbest = 0;
  long *tabu = calloc(nc, sizeof(long));
  for (long it = 1; it < iters; it++) {
    static int cand[4096]; int nca = 0;
    for (int x = 0; x < nc; x++) { if (tabu[x] >= it) continue; int ok = 1;
      for (int q = 0; q < ncur && ok; q++) { int y = cur[q]; if (y == x || !(adj[(size_t)x * W + y / 64] >> (y % 64) & 1)) ok = 0; }
      if (ok) cand[nca++] = x; }
    if (nca) cur[ncur++] = cand[rnd() % nca];
    else if (ncur) { int q = rnd() % ncur; tabu[cur[q]] = it + 3 + rnd() % 7; cur[q] = cur[--ncur]; }
    if (ncur > nbest) { nbest = ncur; memcpy(bestc, cur, sizeof(int) * ncur); }
  }
  /* Pruefung: alle Paare, alle Dreier mit Basiskante per 6x6 */
  int ok = 1;
  for (int q = 0; q < nbest; q++) for (int r = 0; r < q; r++) if (!compat(&C[bestc[q]], &C[bestc[r]])) ok = 0;
  /* wie viele Dreier ohne Basiskante verletzen DD? */
  long viol = 0, tot = 0;
  for (int q = 0; q < nbest; q++) for (int r = 0; r < q; r++) for (int t = 0; t < r; t++) {
    M2 D3[3] = { DC[C[bestc[q]].d], DC[C[bestc[r]].d], DC[C[bestc[t]].d] }, B3[3] = { C[bestc[q]].B, C[bestc[r]].B, C[bestc[t]].B };
    tot++; if (!dd6(D3, B3)) viol++; }
  printf("%s Marke (%d,%d), %d Basiskante(n): Kandidaten %d, Relaxationsauswahl %d weitere Kanten (also %d mit Basis), geprueft %s; Dreier ohne Basiskante: %ld, davon DD-verletzt %ld\n",
         argv[1], f, s, nb, nc, nbest, nbest + nb, ok ? "ja" : "NEIN", tot, viol);
  return 0;
}
