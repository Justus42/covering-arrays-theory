/* Gemeinsame Algebra fuer DD-Maximum p = 7 (C99, nur libc).
   Zeilenvektoren, Graph y = x M, Matrixkodierung ((a p + b) p + c) p + d. */
#ifndef COMMON_H
#define COMMON_H
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define P 7
#define NM 2401
typedef struct { int a, b, c, d; } M2;
static int md(int x) { x %= P; return x < 0 ? x + P : x; }
static int minv(int x) { x = md(x); for (int y = 1; y < P; y++) if (x * y % P == 1) return y; return 0; }
static M2 mk(int a, int b, int c, int d) { M2 r = { md(a), md(b), md(c), md(d) }; return r; }
static M2 madd(M2 x, M2 y) { return mk(x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d); }
static M2 msub(M2 x, M2 y) { return mk(x.a - y.a, x.b - y.b, x.c - y.c, x.d - y.d); }
static M2 msc(M2 x, int s) { return mk(s * x.a, s * x.b, s * x.c, s * x.d); }
static M2 mmul(M2 x, M2 y) { return mk(x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d, x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d); }
static int mdet(M2 x) { return md(x.a * x.d - x.b * x.c); }
static int mtr(M2 x) { return md(x.a + x.d); }
static M2 minvm(M2 x) { int k = minv(mdet(x)); return mk(k * x.d, -k * x.b, -k * x.c, k * x.a); }
static int menc(M2 x) { return ((x.a * P + x.b) * P + x.c) * P + x.d; }
static M2 mdec(int e) { M2 r; r.d = e % P; e /= P; r.c = e % P; e /= P; r.b = e % P; e /= P; r.a = e; return r; }
static int meq(M2 x, M2 y) { return x.a == y.a && x.b == y.b && x.c == y.c && x.d == y.d; }
static const M2 ID = { 1, 0, 0, 1 }, ZERO = { 0, 0, 0, 0 };

/* Rang ueber F_p (zerstoert m) */
static int rankmat(int r, int c, int *m) {
  int rk = 0;
  for (int col = 0; col < c && rk < r; col++) {
    int piv = -1;
    for (int i = rk; i < r; i++) if (m[i * c + col]) { piv = i; break; }
    if (piv < 0) continue;
    for (int j = 0; j < c; j++) { int t = m[rk * c + j]; m[rk * c + j] = m[piv * c + j]; m[piv * c + j] = t; }
    int iv = minv(m[rk * c + col]);
    for (int j = 0; j < c; j++) m[rk * c + j] = m[rk * c + j] * iv % P;
    for (int i = 0; i < r; i++) if (i != rk && m[i * c + col]) {
      int f = m[i * c + col];
      for (int j = 0; j < c; j++) m[i * c + j] = md(m[i * c + j] - f * m[rk * c + j]);
    }
    rk++;
  }
  return rk;
}
/* DD direkt: System x D_i + y - u B_i = 0 (i=1,2,3) nur trivial loesbar <=> 6x6-Rang 6 */
static int dd6(const M2 *D, const M2 *B) {
  int m[36];
  for (int i = 0; i < 3; i++) {
    M2 blk[3] = { D[i], ID, msc(B[i], -1) };
    for (int r = 0; r < 3; r++) {
      m[(2 * r) * 6 + 2 * i] = blk[r].a; m[(2 * r) * 6 + 2 * i + 1] = blk[r].b;
      m[(2 * r + 1) * 6 + 2 * i] = blk[r].c; m[(2 * r + 1) * 6 + 2 * i + 1] = blk[r].d;
    }
  }
  return rankmat(6, 6, m) == 6;
}

/* D-Klasse: Spur 0, det rho = -mu, mu = 1/3 = 5 Nichtquadrat (wie Dot) */
static int MU, RHO, nD;
static M2 DC[64];
static void make_D(void) {
  MU = minv(3); RHO = md(-MU); nD = 0;
  for (int e = 0; e < NM; e++) { M2 x = mdec(e); if (mtr(x) == 0 && mdet(x) == RHO) DC[nD++] = x; }
}

/* F_49 = F_7[t], t^2 = 3; Multiplikation x -> x a als Matrix; tau = Frobenius */
#define NSF 3
static M2 fieldmat(int a0, int a1) { return mk(a0, a1, NSF * a1, a0); }
static int fnorm(int a0, int a1) { return md(a0 * a0 - NSF * a1 * a1); }
static const M2 TAU = { 1, 0, 0, 6 };

/* Spreizungen als Liste von 2x4-Zeilenraeumen */
typedef struct { int r[2][4]; } Line;
#define NS 50
typedef struct { Line c[NS]; int n; } Spread;
static Line graph_line(M2 m) { Line l = { { { 1, 0, m.a, m.b }, { 0, 1, m.c, m.d } } }; return l; }
static Line inf_line(void) { Line l = { { { 0, 0, 1, 0 }, { 0, 0, 0, 1 } } }; return l; }
static Spread spread_from_set(const M2 *A, int n) {   /* inf, 0, Graphen */
  Spread s; s.n = 0; s.c[s.n++] = inf_line(); s.c[s.n++] = graph_line(ZERO);
  for (int i = 0; i < n; i++) s.c[s.n++] = graph_line(A[i]);
  return s;
}
static Spread andre(int mask) {               /* Bit j-1 <-> Norm j gewechselt */
  M2 A[48]; int n = 0;
  for (int a0 = 0; a0 < P; a0++) for (int a1 = 0; a1 < P; a1++) {
    if (!a0 && !a1) continue;
    int nn = fnorm(a0, a1); M2 m = fieldmat(a0, a1);
    if (mask >> (nn - 1) & 1) m = mmul(TAU, m);
    A[n++] = m;
  }
  return spread_from_set(A, n);
}
static M2 G48[64]; static int nG;
static void make_G(void) {   /* Dot §2.2 */
  M2 i = mk(0, 1, -1, 0), j = mk(3, 2, 2, -3), k = mmul(i, j);
  M2 h = msc(madd(madd(ID, i), madd(j, k)), minv(2));
  M2 s = msc(madd(i, j), minv(3));
  M2 gen[4] = { i, j, h, s };
  nG = 0; G48[nG++] = ID;
  for (int q = 0; q < nG; q++) for (int g = 0; g < 4; g++) {
    M2 x = mmul(G48[q], gen[g]); int seen = 0;
    for (int r = 0; r < nG; r++) if (meq(G48[r], x)) seen = 1;
    if (!seen) G48[nG++] = x;
  }
}
static int is_spread(const Spread *s) {
  for (int i = 0; i < s->n; i++) for (int j = 0; j < i; j++) {
    int m[16];
    for (int k = 0; k < 2; k++) for (int t = 0; t < 4; t++) { m[k * 4 + t] = s->c[i].r[k][t]; m[(2 + k) * 4 + t] = s->c[j].r[k][t]; }
    if (rankmat(4, 4, m) != 4) return 0;
  }
  return 1;
}
static int inv4(int A[4][4], int C[4][4]) {
  int B[4][8];
  for (int i = 0; i < 4; i++) for (int j = 0; j < 8; j++) B[i][j] = j < 4 ? A[i][j] : (j - 4 == i);
  for (int c = 0; c < 4; c++) {
    int piv = -1; for (int i = c; i < 4; i++) if (B[i][c]) { piv = i; break; }
    if (piv < 0) return 0;
    for (int j = 0; j < 8; j++) { int t = B[c][j]; B[c][j] = B[piv][j]; B[piv][j] = t; }
    int iv = minv(B[c][c]); for (int j = 0; j < 8; j++) B[c][j] = B[c][j] * iv % P;
    for (int i = 0; i < 4; i++) if (i != c && B[i][c]) { int f = B[i][c]; for (int j = 0; j < 8; j++) B[i][j] = md(B[i][j] - f * B[c][j]); }
  }
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) C[i][j] = B[i][4 + j];
  return 1;
}
/* Markierung: Komponente first -> x=0 (inf), second -> y=0; Graphmatrizen der uebrigen 48 */
static int marked_graphs(const Spread *s, int first, int second, M2 *out) {
  int Q[4][4], Qi[4][4];
  for (int t = 0; t < 4; t++) { Q[0][t] = s->c[second].r[0][t]; Q[1][t] = s->c[second].r[1][t];
                                Q[2][t] = s->c[first].r[0][t];  Q[3][t] = s->c[first].r[1][t]; }
  if (!inv4(Q, Qi)) return -1;
  int n = 0;
  for (int c = 0; c < s->n; c++) {
    if (c == first || c == second) continue;
    int w[2][4];
    for (int k = 0; k < 2; k++) for (int t = 0; t < 4; t++) {
      int acc = 0; for (int u = 0; u < 4; u++) acc += s->c[c].r[k][u] * Qi[u][t]; w[k][t] = md(acc);
    }
    M2 Aa = mk(w[0][0], w[0][1], w[1][0], w[1][1]), Ab = mk(w[0][2], w[0][3], w[1][2], w[1][3]);
    if (!mdet(Aa) || !mdet(Ab)) return -2;
    out[n++] = mmul(minvm(Aa), Ab);
  }
  return n;
}

/* Kanonische Form eines markierten Graphsatzes A (n=48) unter A -> P A Q:
   min ueber a1 in A, g in PGL(2,7) der sortierten Liste g A a1^-1 g^-1. */
static M2 PGL[400]; static int nPGL;
static void make_PGL(void) {
  char seen[NM] = { 0 }; nPGL = 0;
  for (int e = 0; e < NM; e++) { M2 g = mdec(e); if (!mdet(g) || seen[e]) continue;
    PGL[nPGL++] = g; for (int s = 1; s < P; s++) seen[menc(msc(g, s))] = 1; }
}
static int lexless(const int *x, const int *y, int n) { for (int i = 0; i < n; i++) if (x[i] != y[i]) return x[i] < y[i]; return 0; }
static int cmpint(const void *x, const void *y) { return *(const int *)x - *(const int *)y; }
static void canon(const M2 *A, int n, int *out) {
  int best[64], cur[64], have = 0;
  for (int i = 0; i < n; i++) {
    M2 ai = minvm(A[i]);
    for (int g = 0; g < nPGL; g++) {
      M2 G = PGL[g], Gi = minvm(G);
      for (int j = 0; j < n; j++) cur[j] = menc(mmul(mmul(G, mmul(A[j], ai)), Gi));
      qsort(cur, n, sizeof(int), cmpint);
      if (!have || lexless(cur, best, n)) { memcpy(best, cur, sizeof(int) * n); have = 1; }
    }
  }
  memcpy(out, best, sizeof(int) * n);
}
/* Typ: andre:<maske> | nearfield | datei:<pfad> (50 Zeilen mit je 8 Zahlen, Zeilenraum 2x4) */
static Spread load_spread(const char *t) {
  Spread S; S.n = 0;
  if (!strncmp(t, "andre:", 6)) return andre(atoi(t + 6));
  if (!strcmp(t, "nearfield")) { make_G(); return spread_from_set(G48, nG); }
  if (!strncmp(t, "datei:", 6)) {
    FILE *f = fopen(t + 6, "r"); if (!f) { printf("Datei fehlt: %s\n", t + 6); exit(1); }
    while (S.n < NS) { Line l; int ok = 1;
      for (int k = 0; k < 2 && ok; k++) for (int u = 0; u < 4 && ok; u++) if (fscanf(f, "%d", &l.r[k][u]) != 1) ok = 0;
      if (!ok) break;
      S.c[S.n++] = l;
    }
    fclose(f);
    if (S.n != 50 || !is_spread(&S)) { printf("keine Spreizung: %s\n", t); exit(1); }
    return S;
  }
  printf("unbekannter Typ %s\n", t); exit(1);
}
#endif
