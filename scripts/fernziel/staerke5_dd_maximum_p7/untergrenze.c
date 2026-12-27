/* Untergrenze (Heuristik, nur Zeugen): lokale Suche mit Tabu, je markierter Klasse.
   Jeder ausgegebene Zeuge wird per 6x6-Rang aller Dreier geprueft (rverify).
   Aufruf: untergrenze <typ> <iterationen> <seed> < Klassenliste */
#include "rds.h"
static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int run_ls(long iters, Edge *Best) {
  Edge S[64]; int ns = 0, nb = 0; static long tabu[64][64]; memset(tabu, 0, sizeof tabu);
  for (long it = 1; it < iters; it++) {
    int used[64] = { 0 }; for (int i = 0; i < ns; i++) used[S[i].d] = 1;
    static int cand[4096]; int nc = 0;
    for (int k = 0; k < nD; k++) { if (used[k]) continue;
      uint64_t v = (1ULL << rnA) - 1;
      for (int i = 0; i < ns && v; i++) v &= ~(1ULL << S[i].a) & ~rbad[menc(mmul(S[i].B, RDinv[k]))];
      for (int i = 0; i < ns && v; i++) for (int j = 0; j < i && v; j++) {
        M2 F = mmul(msub(S[j].B, S[i].B), minvm(msub(DC[S[j].d], DC[S[i].d])));
        M2 E = msub(S[i].B, mmul(F, DC[S[i].d]));
        v &= ~rbad[menc(madd(F, mmul(E, RDinv[k])))];
      }
      while (v) { int a = __builtin_ctzll(v); v &= v - 1; if (tabu[k][a] < it) cand[nc++] = k * 64 + a; }
    }
    if (nc) { int c = cand[rnd() % nc]; S[ns].d = c / 64; S[ns].a = c % 64; S[ns].B = mmul(RA[c % 64], DC[c / 64]); ns++; }
    else if (ns) { int i = rnd() % ns; tabu[S[i].d][S[i].a] = it + 5 + rnd() % 10; S[i] = S[--ns]; }
    if (ns > nb) { nb = ns; memcpy(Best, S, sizeof(Edge) * ns); }
  }
  return nb;
}
int main(int argc, char **argv) {
  make_D();
  Spread S = load_spread(argv[1]);
  long iters = atol(argv[2]); uint64_t seed = atoll(argv[3]);
  char line[512]; int mn = 99, mx = 0;
  while (fgets(line, sizeof line, stdin)) {
    int r, f, s; if (sscanf(line, "klasse %d vertreter %d %d", &r, &f, &s) != 3) continue;
    M2 A[64]; int n = marked_graphs(&S, f, s, A); rsetup(A, n);
    rs = seed * 1000003ULL + r * 7919ULL + 1;
    Edge W[64]; int m = run_ls(iters, W);
    if (!rverify(W, m)) { puts("FEHLER Zeuge"); return 1; }
    printf("%s klasse %d marke (%d,%d): Untergrenze %d, Zeuge:", argv[1], r, f, s, m);
    for (int i = 0; i < m; i++) printf(" %d/%d", menc(DC[W[i].d]), menc(RA[W[i].a]));
    printf("\n"); fflush(stdout);
    if (m < mn) mn = m;
    if (m > mx) mx = m;
  }
  printf("%s: Untergrenzen min %d max %d\n", argv[1], mn, mx);
  return 0;
}
