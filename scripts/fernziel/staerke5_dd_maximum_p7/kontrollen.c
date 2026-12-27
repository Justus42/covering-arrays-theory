/* Kontrollen: D-Klasse, Spreizungen, DD-A gegen 6x6-Rang, Invarianz unter (P,Q,s),
   Steigungslemma (Teil 3): DD(i,j,k) <=> det(S_k - S_j) != 0 <=> det(T_k - T_j) != 0 mit
   S_k = (B_k - B_i)(D_k - D_i)^-1 und T_k = (A_k - A_i)(D_k - D_i)^-1. */
#include "rds.h"
static uint64_t rs = 20261227;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static M2 rinv(void) { M2 x; do x = mdec(rnd() % NM); while (!mdet(x)); return x; }
int main(void) {
  make_D();
  printf("D-Klasse: |D| = %d, mu = %d, rho = %d\n", nD, MU, RHO);
  int bad = 0;
  for (int k = 0; k < nD; k++) { if (!meq(mmul(DC[k], DC[k]), msc(ID, MU))) bad++;
    for (int l = 0; l < k; l++) if (!mdet(msub(DC[k], DC[l]))) bad++; }
  printf("D^2 = mu I, Differenzen invertierbar: Fehler %d\n", bad);
  const char *typ[] = { "andre:0", "andre:1", "andre:3", "andre:5", "andre:7", "andre:11", "andre:12", "andre:13", "nearfield" };
  for (int t = 0; t < 9; t++) { Spread S = load_spread(typ[t]); printf("%s: Spreizung mit %d Komponenten, gueltig %d\n", typ[t], S.n, is_spread(&S)); }
  make_G();
  { int metab = 1; /* Fastkoerpergruppe: Ordnung, det 1, scharf transitiv */
    int dbad = 0, sing = 0; for (int q = 0; q < nG; q++) { if (mdet(G48[q]) != 1) dbad++; for (int r = 0; r < q; r++) if (!mdet(msub(G48[q], G48[r]))) sing++; }
    printf("Fastkoerpergruppe: Ordnung %d, det!=1 %d, singulaere Differenzen %d\n", nG, dbad, sing); (void)metab; }
  /* DD-A gegen 6x6, Steigungslemma, Invarianz */
  int N = 20000, agree = 0, pos = 0, slS = 0, slT = 0, inv = 0, sgn = 0, sym = 0;
  for (int it = 0; it < N; it++) {
    int k3[3]; k3[0] = rnd() % nD; do k3[1] = rnd() % nD; while (k3[1] == k3[0]); do k3[2] = rnd() % nD; while (k3[2] == k3[0] || k3[2] == k3[1]);
    M2 D[3], A[3], B[3];
    for (int u = 0; u < 3; u++) { D[u] = DC[k3[u]]; A[u] = rinv(); B[u] = mmul(A[u], D[u]); }
    int r6 = dd6(D, B);
    M2 F = mmul(msub(B[1], B[0]), minvm(msub(D[1], D[0]))), E = msub(B[0], mmul(F, D[0]));
    int rA = mdet(msub(A[2], madd(F, mmul(E, minvm(D[2]))))) != 0;
    agree += (r6 == rA); pos += r6;
    M2 S1 = mmul(msub(B[1], B[0]), minvm(msub(D[1], D[0]))), S2 = mmul(msub(B[2], B[0]), minvm(msub(D[2], D[0])));
    M2 T1 = mmul(msub(A[1], A[0]), minvm(msub(D[1], D[0]))), T2 = mmul(msub(A[2], A[0]), minvm(msub(D[2], D[0])));
    slS += ((mdet(msub(S2, S1)) != 0) == r6);
    slT += ((mdet(msub(T2, T1)) != 0) == r6);
    M2 Pm = rinv(), Q = rinv(), Dq[3], Bq[3], Dm[3], Bm[3], Bs[3];
    for (int u = 0; u < 3; u++) { Dq[u] = mmul(mmul(minvm(Q), D[u]), Q); Bq[u] = mmul(mmul(Pm, B[u]), Q);
      Dm[u] = msc(D[u], -1); Bm[u] = msc(B[u], -1); Bs[u] = msc(A[u], MU); }
    inv += (dd6(Dq, Bq) == r6); sgn += (dd6(Dm, Bm) == r6); sym += (dd6(D, Bs) == r6);
  }
  printf("Zufallsdreier %d (DD positiv %d): DD-A = 6x6 %d, Steigung S %d, Steigung T %d\n", N, pos, agree, slS, slT);
  printf("Invarianz: (P,Q)-Basiswechsel %d, Vorzeichen (-D,-B) %d, Uebertrag (B,muA,D) %d\n", inv, sgn, sym);
  return 0;
}
