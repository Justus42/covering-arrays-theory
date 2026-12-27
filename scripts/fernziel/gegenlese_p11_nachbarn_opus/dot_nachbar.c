/* Gegenlese Dot (Staerke 5, Einzelnachbartest, p = 7).
   Eigene Umsetzung, C99, nur libc.  Zeilenvektoren, Graph y = x M.
   Teile:
     A  Grundalgebra: D-Klasse, F_49, Andre-Spreizungen, Fastkoerpergruppe G
     B  Kontrollen: Bad-Zaehlung, DD-A gegen 6x6-Rang, symmetrischer Uebertrag,
        Vorzeichen-/Basisinvarianz
     C  vollstaendige Einzelnachbarsuche OHNE Symmetriereduktion fuer
        Stichproben-Markierungen (Ziel 41 = hoechstens eine Auslassung)
     D  Positivkontrollen der Suche (kleines Ziel, Loesung per 6x6-Rang geprueft)
     E  Normalisatortraeger p = 5, 7 (Dot §2.1, Maxima 14 / 24)            */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int p = 7;
typedef struct { int a, b, c, d; } M2;          /* Zeilen (a b), (c d) */
static int md(int x) { x %= p; return x < 0 ? x + p : x; }
static int minv(int x) { x = md(x); for (int y = 1; y < p; y++) if (x * y % p == 1) return y; return 0; }
static M2 mk(int a, int b, int c, int d) { M2 r = { md(a), md(b), md(c), md(d) }; return r; }
static M2 madd(M2 x, M2 y) { return mk(x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d); }
static M2 msub(M2 x, M2 y) { return mk(x.a - y.a, x.b - y.b, x.c - y.c, x.d - y.d); }
static M2 msc(M2 x, int s) { return mk(s * x.a, s * x.b, s * x.c, s * x.d); }
static M2 mmul(M2 x, M2 y) { return mk(x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d, x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d); }
static int mdet(M2 x) { return md(x.a * x.d - x.b * x.c); }
static int mtr(M2 x) { return md(x.a + x.d); }
static M2 minvm(M2 x) { int k = minv(mdet(x)); return mk(k * x.d, -k * x.b, -k * x.c, k * x.a); }
static int menc(M2 x) { return ((x.a * p + x.b) * p + x.c) * p + x.d; }
static M2 mdec(int e) { M2 r; r.d = e % p; e /= p; r.c = e % p; e /= p; r.b = e % p; e /= p; r.a = e; return r; }
static int meq(M2 x, M2 y) { return x.a == y.a && x.b == y.b && x.c == y.c && x.d == y.d; }
static const M2 ID = { 1, 0, 0, 1 }, ZERO = { 0, 0, 0, 0 };

/* ---------- Rang einer kleinen Matrix ueber F_p ---------- */
static int rankmat(int r, int c, int *m) {
  int rk = 0;
  for (int col = 0; col < c && rk < r; col++) {
    int piv = -1;
    for (int i = rk; i < r; i++) if (m[i * c + col]) { piv = i; break; }
    if (piv < 0) continue;
    for (int j = 0; j < c; j++) { int t = m[rk * c + j]; m[rk * c + j] = m[piv * c + j]; m[piv * c + j] = t; }
    int iv = minv(m[rk * c + col]);
    for (int j = 0; j < c; j++) m[rk * c + j] = m[rk * c + j] * iv % p;
    for (int i = 0; i < r; i++) if (i != rk && m[i * c + col]) {
      int f = m[i * c + col];
      for (int j = 0; j < c; j++) m[i * c + j] = md(m[i * c + j] - f * m[rk * c + j]);
    }
    rk++;
  }
  return rk;
}
/* DD direkt: System x D_i + y - u B_i = 0 (i = 1,2,3) hat nur die triviale Loesung */
static int dd6(M2 *D, M2 *B) {
  int m[36];
  for (int i = 0; i < 3; i++) {
    M2 blk[3] = { D[i], ID, msc(B[i], -1) };
    for (int r = 0; r < 3; r++) {       /* Zeilenblock r = Unbekannte x,y,u */
      m[(2 * r) * 6 + 2 * i] = blk[r].a; m[(2 * r) * 6 + 2 * i + 1] = blk[r].b;
      m[(2 * r + 1) * 6 + 2 * i] = blk[r].c; m[(2 * r + 1) * 6 + 2 * i + 1] = blk[r].d;
    }
  }
  return rankmat(6, 6, m) == 6;
}
/* DD ueber Dots Eliminationsform (DD-A) */
static int ddA(M2 Ai, M2 Di, M2 Aj, M2 Dj, M2 Ak, M2 Dk) {
  M2 Bi = mmul(Ai, Di), Bj = mmul(Aj, Dj);
  M2 F = mmul(msub(Bj, Bi), minvm(msub(Dj, Di)));
  M2 E = msub(Bi, mmul(F, Di));
  return mdet(msub(Ak, madd(F, mmul(E, minvm(Dk))))) != 0;
}

/* ---------- Zufall (deterministisch) ---------- */
static uint64_t rs = 20261227;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

/* ---------- D-Klasse ---------- */
static int mu, rho;
static M2 DC[64]; static int nD;
static void make_D(void) {
  int ns = 2;
  for (;; ns++) { int sq = 0; for (int y = 1; y < p; y++) if (y * y % p == ns) sq = 1; if (!sq) break; }
  mu = minv(ns);                                 /* wie Dot: mu = 1/ns, Nichtquadrat */
  rho = md(-mu);
  nD = 0;
  for (int e = 0; e < p * p * p * p; e++) { M2 x = mdec(e); if (mtr(x) == 0 && mdet(x) == rho) DC[nD++] = x; }
}

/* ---------- F_{p^2} = F_p[t], t^2 = ns ---------- */
static int ns_field;
static M2 fieldmat(int a0, int a1) { return mk(a0, a1, ns_field * a1, a0); }  /* x -> x a */
static int fnorm(int a0, int a1) { return md(a0 * a0 - ns_field * a1 * a1); }
static M2 TAU;                                                         /* x -> x^p */

/* ---------- Spreizungen: Liste von Komponenten als 2x4-Zeilenraeume ---------- */
typedef struct { int r[2][4]; } Line;
static Line graph_line(M2 m) { Line l = { { { 1, 0, m.a, m.b }, { 0, 1, m.c, m.d } } }; return l; }
static Line inf_line(void) { Line l = { { { 0, 0, 1, 0 }, { 0, 0, 0, 1 } } }; return l; }
#define NS 50
typedef struct { Line c[NS]; int n; } Spread;
static Spread andre(int mask) {               /* Bit j-1 <-> Norm j wird gewechselt */
  Spread s; s.n = 0;
  s.c[s.n++] = inf_line(); s.c[s.n++] = graph_line(ZERO);
  for (int a0 = 0; a0 < p; a0++) for (int a1 = 0; a1 < p; a1++) {
    if (!a0 && !a1) continue;
    int n = fnorm(a0, a1);
    M2 m = fieldmat(a0, a1);
    if (mask >> (n - 1) & 1) m = mmul(TAU, m);
    s.c[s.n++] = graph_line(m);
  }
  return s;
}
static M2 G48[64]; static int nG;
static int is_spread(Spread *s) {           /* paarweise komplementaer, 4x4-Rang */
  for (int i = 0; i < s->n; i++) for (int j = 0; j < i; j++) {
    int m[16];
    for (int k = 0; k < 2; k++) for (int t = 0; t < 4; t++) { m[k * 4 + t] = s->c[i].r[k][t]; m[(2 + k) * 4 + t] = s->c[j].r[k][t]; }
    if (rankmat(4, 4, m) != 4) return 0;
  }
  return 1;
}
static void make_G(void) {
  /* Dot §2.2: i, j, h=(I+i+j+k)/2, s=(i+j)/3 ueber F_7 */
  M2 i = mk(0, 1, -1, 0), j = mk(3, 2, 2, -3), k = mmul(i, j);
  M2 h = msc(madd(madd(ID, i), madd(j, k)), minv(2));
  M2 s = msc(madd(i, j), minv(3));
  M2 gen[4] = { i, j, h, s };
  nG = 0; G48[nG++] = ID;
  for (int q = 0; q < nG; q++) for (int g = 0; g < 4; g++) {
    M2 x = mmul(G48[q], gen[g]); int seen = 0;
    for (int r = 0; r < nG; r++) if (meq(G48[r], x)) seen = 1;
    if (!seen) { if (nG >= 64) { puts("G zu gross"); exit(1); } G48[nG++] = x; }
  }
}
static Spread nearfield_spread(void) {
  Spread s; s.n = 0;
  s.c[s.n++] = inf_line(); s.c[s.n++] = graph_line(ZERO);
  for (int q = 0; q < nG; q++) s.c[s.n++] = graph_line(G48[q]);
  return s;
}
/* metazyklisch: zyklischer Normalteiler N mit zyklischem Quotienten */
static int gidx(M2 x) { for (int r = 0; r < nG; r++) if (meq(G48[r], x)) return r; return -1; }
static int metacyclic(void) {
  for (int g = 0; g < nG; g++) {
    int inN[64] = { 0 }, nN = 0; M2 x = ID;
    do { inN[gidx(x)] = 1; nN++; x = mmul(x, G48[g]); } while (!meq(x, ID));
    int normal = 1;
    for (int y = 0; y < nG && normal; y++) {
      M2 c = mmul(mmul(minvm(G48[y]), G48[g]), G48[y]);
      if (!inN[gidx(c)]) normal = 0;
    }
    if (!normal) continue;
    for (int y = 0; y < nG; y++) {          /* Ordnung von yN in G/N */
      int ord = 1; M2 z = G48[y];
      while (!inN[gidx(z)]) { z = mmul(z, G48[y]); ord++; }
      if (ord * nN == nG) return 1;
    }
  }
  return 0;
}

/* ---------- Markierung: erste Marke -> x=0, zweite -> y=0 ---------- */
static int inv4(int A[4][4], int C[4][4]) {
  int B[4][8];
  for (int i = 0; i < 4; i++) for (int j = 0; j < 8; j++) B[i][j] = j < 4 ? A[i][j] : (j - 4 == i);
  for (int c = 0; c < 4; c++) {
    int piv = -1; for (int i = c; i < 4; i++) if (B[i][c]) { piv = i; break; }
    if (piv < 0) return 0;
    for (int j = 0; j < 8; j++) { int t = B[c][j]; B[c][j] = B[piv][j]; B[piv][j] = t; }
    int iv = minv(B[c][c]); for (int j = 0; j < 8; j++) B[c][j] = B[c][j] * iv % p;
    for (int i = 0; i < 4; i++) if (i != c && B[i][c]) { int f = B[i][c]; for (int j = 0; j < 8; j++) B[i][j] = md(B[i][j] - f * B[c][j]); }
  }
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) C[i][j] = B[i][4 + j];
  return 1;
}
/* Graphmatrizen aller uebrigen Komponenten in den Koordinaten der Marke */
static int marked_graphs(Spread *s, int first, int second, M2 *out) {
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

/* ---------- Einzelnachbarsuche, keine Symmetriereduktion ---------- */
static M2 SA[64]; static int nA;
static uint64_t *badmask;          /* fuer jede Zielmatrix T: a mit det(a-T)=0 */
static M2 Dinv[64];
typedef struct { int d, a; M2 B; } Edge;
static long long nodes, nodecap = 0; static int maxdepth, allowed, found;
static Edge chosen[64], sol[64]; static int nsol;
static int depthcount[64];
static void rec(uint64_t *dom, int *open, int nopen, int omitted, int depth) {
  if (found) return;
  if (nodecap && nodes >= nodecap) return;
  nodes++;
  if (depth > maxdepth) maxdepth = depth;
  depthcount[depth]++;
  /* Ziel erreicht? */
  if (depth + omitted >= nD && depth >= nD - allowed) { found = 1; nsol = depth; memcpy(sol, chosen, sizeof(Edge) * depth); return; }
  if (depth >= nD - allowed) { found = 1; nsol = depth; memcpy(sol, chosen, sizeof(Edge) * depth); return; }
  /* kleinste Domaene */
  int best = -1;
  for (int q = 0; q < nopen; q++) { int k = open[q];
    if (best < 0 || __builtin_popcountll(dom[k]) < __builtin_popcountll(dom[best])) best = k; }
  if (best < 0) return;
  int rest[64], nrest = 0;
  for (int q = 0; q < nopen; q++) if (open[q] != best) rest[nrest++] = open[q];
  uint64_t m = dom[best];
  while (m) {
    int a = __builtin_ctzll(m); m &= m - 1;
    M2 B = mmul(SA[a], DC[best]);
    M2 Fs[64], Es[64];
    for (int e = 0; e < depth; e++) {
      Fs[e] = mmul(msub(B, chosen[e].B), minvm(msub(DC[best], DC[chosen[e].d])));
      Es[e] = msub(B, mmul(Fs[e], DC[best]));
    }
    uint64_t nd[64]; int empty = 0, ok = 1;
    for (int q = 0; q < nrest && ok; q++) {
      int k = rest[q];
      uint64_t v = dom[k] & ~(1ULL << a) & ~badmask[menc(mmul(B, Dinv[k]))];
      for (int e = 0; e < depth && v; e++)
        v &= ~badmask[menc(madd(Fs[e], mmul(Es[e], Dinv[k])))];
      nd[k] = v;
      if (!v && ++empty + omitted > allowed) ok = 0;
    }
    if (!ok) continue;
    uint64_t dom2[64]; int open2[64], n2 = 0, om2 = omitted;
    for (int q = 0; q < nrest; q++) { int k = rest[q]; dom2[k] = nd[k]; if (nd[k]) open2[n2++] = k; else om2++; }
    chosen[depth].d = best; chosen[depth].a = a; chosen[depth].B = B;
    rec(dom2, open2, n2, om2, depth + 1);
    if (found) return;
  }
  /* Auslassung von best */
  if (omitted < allowed) rec(dom, rest, nrest, omitted + 1, depth);
}
/* Loesung unabhaengig pruefen: Mitgliedschaft, Paare, alle Dreier per 6x6-Rang */
static int verify(Edge *E, int n) {
  for (int i = 0; i < n; i++) {
    if (!meq(E[i].B, mmul(SA[E[i].a], DC[E[i].d]))) return 0;
    for (int j = 0; j < i; j++) {
      if (E[i].d == E[j].d || E[i].a == E[j].a) return 0;
      if (!mdet(msub(E[i].B, E[j].B)) || !mdet(msub(SA[E[i].a], SA[E[j].a]))) return 0;
      for (int k = 0; k < j; k++) {
        M2 D[3] = { DC[E[i].d], DC[E[j].d], DC[E[k].d] }, B[3] = { E[i].B, E[j].B, E[k].B };
        if (!dd6(D, B)) return 0;
      }
    }
  }
  return 1;
}
static int search(M2 *A, int n, int target, long long *nodesOut, int *maxd) {
  nA = n; for (int i = 0; i < n; i++) SA[i] = A[i];
  int NM = p * p * p * p;
  for (int e = 0; e < NM; e++) { badmask[e] = 0; M2 T = mdec(e);
    for (int i = 0; i < n; i++) if (!mdet(msub(SA[i], T))) badmask[e] |= 1ULL << i; }
  for (int k = 0; k < nD; k++) Dinv[k] = minvm(DC[k]);
  uint64_t dom[64]; int open[64];
  for (int k = 0; k < nD; k++) { dom[k] = (n == 64) ? ~0ULL : ((1ULL << n) - 1); open[k] = k; }
  allowed = nD - target; nodes = 0; maxdepth = 0; found = 0; nsol = 0;
  memset(depthcount, 0, sizeof depthcount);
  rec(dom, open, nD, 0, 0);
  *nodesOut = nodes; *maxd = maxdepth;
  if (found && !verify(sol, nsol)) { puts("FEHLER: Loesung besteht 6x6-Pruefung nicht"); exit(1); }
  return found;
}

/* ---------- E: Normalisatortraeger ---------- */
static int normalizers(int prime) {
  p = prime; make_D();
  ns_field = 2; for (;; ns_field++) { int sq = 0; for (int y = 1; y < p; y++) if (y * y % p == ns_field) sq = 1; if (!sq) break; }
  TAU = mk(1, 0, 0, -1);
  M2 N[256]; int nN = 0;
  for (int a0 = 0; a0 < p; a0++) for (int a1 = 0; a1 < p; a1++) if (a0 || a1) {
    N[nN++] = fieldmat(a0, a1); N[nN++] = mmul(TAU, fieldmat(a0, a1)); }
  int NM = p * p * p * p;
  char *inNN = calloc(NM, 1), *seen = calloc(NM, 1), *inS = calloc(NM, 1);
  /* Nebenklassenvertreter g von GL2 / N(K) */
  M2 reps[64]; int nr = 0;
  for (int e = 0; e < NM; e++) { M2 g = mdec(e); if (!mdet(g) || seen[e]) continue;
    reps[nr++] = g; for (int q = 0; q < nN; q++) seen[menc(mmul(g, N[q]))] = 1; }
  int best = 0;
  for (int r = 0; r < nr; r++) {
    M2 g = reps[r], gi = minvm(g);
    memset(inNN, 0, NM);                   /* N g N g^-1 */
    for (int u = 0; u < nN; u++) for (int v = 0; v < nN; v++)
      inNN[menc(mmul(mmul(N[u], g), mmul(N[v], gi)))] = 1;
    int list[2401 * 2], nl = 0;
    for (int e = 0; e < NM; e++) if (inNN[e]) list[nl++] = e;
    for (int z = 0; z < NM; z++) { M2 Z = mdec(z); if (!mdet(Z)) continue;
      int cnt = 0;
      for (int k = 0; k < nD; k++) {        /* D in N g N g^-1 Z  <=>  D Z^-1 in N g N g^-1 */
        if (inNN[menc(mmul(DC[k], minvm(Z)))]) cnt++; }
      if (cnt > best) best = cnt; }
    (void)list; (void)nl;
  }
  printf("Normalisatortraeger p=%d: Nebenklassen %d, |N(K)|=%d, |D|=%d, Maximum verschiedener D = %d\n", p, nr, nN, nD, best);
  free(inNN); free(seen); free(inS);
  return best;
}

int main(void) {
  /* ===== E zuerst (setzt p um) ===== */
  normalizers(5);
  normalizers(7);
  p = 7; make_D();
  ns_field = 3; TAU = mk(1, 0, 0, -1);
  printf("p=%d mu=%d rho=%d |D|=%d\n", p, mu, rho, nD);
  int bad = 0;
  for (int k = 0; k < nD; k++) { M2 s = mmul(DC[k], DC[k]); if (!meq(s, msc(ID, mu))) bad++; }
  for (int k = 0; k < nD; k++) for (int l = 0; l < k; l++) if (!mdet(msub(DC[k], DC[l]))) bad++;
  printf("D^2=mu I und paarweise invertierbare Differenzen: Fehler %d\n", bad);
  badmask = malloc(sizeof(uint64_t) * 2401);
  /* ===== A: Andre-Spreizungen ===== */
  int okS = 0;
  for (int mask = 0; mask < 64; mask++) { Spread s = andre(mask); okS += is_spread(&s); }
  printf("Andre-Masken mit gueltiger Spreizung: %d/64\n", okS);
  /* Normformel det(M_a - tau M_b) = N(a) - N(b) (bis auf Vorzeichen) */
  int nf = 0, nfb = 0;
  for (int a0 = 0; a0 < p; a0++) for (int a1 = 0; a1 < p; a1++) for (int b0 = 0; b0 < p; b0++) for (int b1 = 0; b1 < p; b1++) {
    int d = mdet(msub(fieldmat(a0, a1), mmul(TAU, fieldmat(b0, b1))));
    int z = md(fnorm(a0, a1) - fnorm(b0, b1));
    nf++; if (!(d == z || d == md(-z))) nfb++; }
  printf("Normformel det(M_a - tau M_b) = +-(N(a)-N(b)): %d Faelle, Abweichungen %d\n", nf, nfb);
  /* Fastkoerpergruppe */
  make_G();
  int dbad = 0, fp = 0;
  for (int q = 0; q < nG; q++) { if (mdet(G48[q]) != 1) dbad++;
    for (int r = 0; r < q; r++) if (!mdet(msub(G48[q], G48[r]))) fp++; }
  printf("Gruppe G: Ordnung %d, det!=1: %d, singulaere Differenzen: %d, metazyklisch: %s\n",
         nG, dbad, fp, metacyclic() ? "ja" : "nein");
  /* Dickson-Fastkoerper = Andre-Wechsel der Nichtquadratnormen 3,5,6: Graphmenge abgeschlossen? */
  {
    int mask = (1 << 2) | (1 << 4) | (1 << 5);
    Spread s = andre(mask); M2 A[49]; int n = 0;
    for (int c = 1; c < s.n; c++) { Line *l = &s.c[c]; M2 m = mk(l->r[0][2], l->r[0][3], l->r[1][2], l->r[1][3]); if (mdet(m)) A[n++] = m; }
    int closed = 1;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { M2 x = mmul(A[i], A[j]); int in = 0; for (int k = 0; k < n; k++) if (meq(A[k], x)) in = 1; if (!in) closed = 0; }
    printf("Maske {3,5,6}: Graphmenge (48) multiplikativ abgeschlossen (Fastkoerper): %s\n", closed ? "ja" : "nein");
    int mask2 = 1 | 2 | 8;  /* {1,2,4} Quadrate */
    Spread s2 = andre(mask2); n = 0;
    for (int c = 1; c < s2.n; c++) { Line *l = &s2.c[c]; M2 m = mk(l->r[0][2], l->r[0][3], l->r[1][2], l->r[1][3]); if (mdet(m)) A[n++] = m; }
    closed = 1;
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { M2 x = mmul(A[i], A[j]); int in = 0; for (int k = 0; k < n; k++) if (meq(A[k], x)) in = 1; if (!in) closed = 0; }
    printf("Maske {1,2,4}: Graphmenge multiplikativ abgeschlossen: %s\n", closed ? "ja" : "nein");
  }
  /* ===== B: Kontrollen ===== */
  {
    Spread s = andre(3); M2 A[49]; int n = 0;   /* volle Graphmenge inkl. 0 */
    for (int c = 1; c < s.n; c++) { Line *l = &s.c[c]; A[n++] = mk(l->r[0][2], l->r[0][3], l->r[1][2], l->r[1][3]); }
    int hist[64] = { 0 };
    for (int e = 0; e < 2401; e++) { M2 T = mdec(e); int c = 0; for (int i = 0; i < n; i++) if (!mdet(msub(A[i], T))) c++; hist[c]++; }
    printf("Bad-Zaehlung (Andre {1,2}, 49 Graphen):");
    for (int c = 0; c < 64; c++) if (hist[c]) printf(" Groesse %d: %d", c, hist[c]);
    printf("\n");
  }
  {
    int agree = 0, pos = 0, neg = 0, sym = 0, sign = 0, basis = 0, total = 2000;
    for (int t = 0; t < total; t++) {
      int ki = rnd() % nD, kj, kk; do kj = rnd() % nD; while (kj == ki); do kk = rnd() % nD; while (kk == ki || kk == kj);
      M2 A[3], D[3] = { DC[ki], DC[kj], DC[kk] }, B[3];
      for (int u = 0; u < 3; u++) { do A[u] = mdec(rnd() % 2401); while (!mdet(A[u])); B[u] = mmul(A[u], D[u]); }
      int r6 = dd6(D, B), ra = ddA(A[0], D[0], A[1], D[1], A[2], D[2]);
      agree += (r6 == ra); pos += r6; neg += !r6;
      /* symmetrischer Uebertrag: (A,B,D) -> (B, mu A, D) */
      M2 B2[3]; for (int u = 0; u < 3; u++) B2[u] = msc(A[u], mu);
      for (int u = 0; u < 3; u++) if (!meq(mmul(B[u], D[u]), B2[u])) { puts("Uebertrag B D != mu A"); exit(1); }
      sym += (dd6(D, B2) == r6);
      /* Vorzeichen: (D,B) -> (-D,-B) */
      M2 Dm[3], Bm[3]; for (int u = 0; u < 3; u++) { Dm[u] = msc(D[u], -1); Bm[u] = msc(B[u], -1); }
      sign += (dd6(Dm, Bm) == r6);
      /* Basiswechsel: A -> P A Q, D -> Q^-1 D Q, B -> P B Q */
      M2 P, Q; do P = mdec(rnd() % 2401); while (!mdet(P)); do Q = mdec(rnd() % 2401); while (!mdet(Q));
      M2 Dq[3], Bq[3]; for (int u = 0; u < 3; u++) { Dq[u] = mmul(mmul(minvm(Q), D[u]), Q); Bq[u] = mmul(mmul(P, B[u]), Q); }
      basis += (dd6(Dq, Bq) == r6);
    }
    printf("DD-A gegen 6x6-Rang: %d Dreier, uebereinstimmend %d (DD positiv %d, negativ %d)\n", total, agree, pos, neg);
    printf("Invarianz von DD: Uebertrag (B,muA,D) %d/%d, Vorzeichen %d/%d, Basiswechsel %d/%d\n", sym, total, sign, total, basis, total);
  }
  /* ===== C/D: Einzelnachbarsuche ===== */
  struct { const char *name; int kind; int mask; int f, s; } cases[] = {
    /* kind 0: Andre(mask), kind 1: ausserg. Fastkoerper. Indizes: 0 = x=0 (inf), 1 = y=0, 2.. Graphen */
    { "regulaer, Marke (inf,0)", 0, 0, 0, 1 },
    { "Hall {1}, (inf,0)", 0, 1, 0, 1 },
    { "Hall {1}, beide im Gegenregulus", 0, 1, -1, -1 },
    { "Hall {1}, eine im Gegenregulus", 0, 1, -2, -2 },
    { "Hall {1}, keine im Gegenregulus", 0, 1, -3, -3 },
    { "Hall {1}, (0, Gegenregulus)", 0, 1, -4, -4 },
    { "Hall {1}, zufaellig", 0, 1, -9, -9 },
    { "Dickson {3,5,6}, (inf,0)", 0, 52, 0, 1 },
    { "Dickson {3,5,6}, zufaellig", 0, 52, -9, -9 },
    { "Dickson {3,5,6}, zufaellig", 0, 52, -9, -9 },
    { "ausserg. Fastkoerper, (inf,0)", 1, 0, 0, 1 },
    { "ausserg. Fastkoerper, (0,inf)", 1, 0, 1, 0 },
    { "ausserg. Fastkoerper, zufaellig", 1, 0, -9, -9 },
    { "ausserg. Fastkoerper, zufaellig", 1, 0, -9, -9 },
    { "ausserg. Fastkoerper, zufaellig", 1, 0, -9, -9 },
    { "Andre {1,2}, (0, Graph)", 0, 3, 1, -5 },
    { "Andre {1,2}, (Graph, inf)", 0, 3, -5, 0 },
    { "Andre {3,4}, (inf, Graph)", 0, 12, 0, -5 },
    { "Andre {1,3,4}, (Graph, 0)", 0, 13, -5, 1 },
    { "Andre {1,2,3}, (0, inf)", 0, 7, 1, 0 },
    { "Andre {1,3}, (inf, Graph)", 0, 5, 0, -5 },
    { "Andre {1,2}, keine Originalachse (ueber Dot hinaus)", 0, 3, -3, -3 },
    { "Andre {3,4}, keine Originalachse (ueber Dot hinaus)", 0, 12, -3, -3 },
    { "Andre {1,3,4}, keine Originalachse (ueber Dot hinaus)", 0, 13, -3, -3 },
  };
  int nc = sizeof cases / sizeof cases[0];
  long long totalNodes = 0; int positives = 0;
  for (int c = 0; c < nc; c++) {
    Spread s = cases[c].kind ? nearfield_spread() : andre(cases[c].mask);
    if (!is_spread(&s)) { printf("keine Spreizung: %s\n", cases[c].name); return 1; }
    int f = cases[c].f, g = cases[c].s, n = s.n;
    /* Gegenregulus bei Hall {1}: tau M_a mit N(a)=1 sind die Indizes mit gewechselter Norm */
    int inR[NS] = { 0 }, nR = 0;
    if (cases[c].kind == 0 && cases[c].mask == 1) {
      int idx = 2;
      for (int a0 = 0; a0 < p; a0++) for (int a1 = 0; a1 < p; a1++) { if (!a0 && !a1) continue; if (fnorm(a0, a1) == 1) { inR[idx] = 1; nR++; } idx++; }
    }
    int isOrig[NS] = { 0 }; isOrig[0] = isOrig[1] = 1;
    for (int tries = 0;; tries++) {
      int F = f, S = g;
      if (f == -1) { do F = rnd() % n; while (!inR[F]); do S = rnd() % n; while (!inR[S] || S == F); }
      if (f == -2) { do F = rnd() % n; while (!inR[F]); do S = rnd() % n; while (inR[S] || S < 2); }
      if (f == -3) { do F = rnd() % n; while (inR[F] || F < 2); do S = rnd() % n; while (inR[S] || S < 2 || S == F); }
      if (f == -4) { F = 1; do S = rnd() % n; while (!inR[S]); }
      if (f == -9) { F = rnd() % n; do S = rnd() % n; while (S == F); }
      if (f == -5) { do F = rnd() % n; while (F < 2); }
      if (g == -5) { do S = rnd() % n; while (S < 2); }
      (void)isOrig; (void)tries;
      M2 A[64]; int na = marked_graphs(&s, F, S, A);
      if (na != 48) { printf("Markierungsfehler %d\n", na); return 1; }
      for (int i = 0; i < na; i++) for (int j = 0; j < i; j++) if (!mdet(msub(A[i], A[j]))) { puts("A nicht komplementaer"); return 1; }
      long long nn; int md_;
      int res = search(A, na, 41, &nn, &md_);
      totalNodes += nn; positives += res;
      printf("%-50s Marke (%2d,%2d): Knoten %9lld, max. Tiefe %d, positive 41-Auswahl: %s\n",
             cases[c].name, F, S, nn, md_, res ? "JA" : "nein");
      fflush(stdout);
      break;
    }
  }
  printf("Summe Einzelnachbarsuche: %d Markierungen, %lld Knoten, positive %d\n", nc, totalNodes, positives);
  /* Positivkontrollen: Ziel klein, Loesung muss gefunden und per 6x6 bestaetigt werden */
  {
    Spread s1 = andre(1), s2 = nearfield_spread();
    Spread *ss[2] = { &s1, &s2 };
    const char *nm[2] = { "Hall {1}", "ausserg. Fastkoerper" };
    for (int w = 0; w < 2; w++) for (int target = 4; target <= 6; target++) {
      M2 A[64]; marked_graphs(ss[w], 0, 1, A);
      long long nn; int md_;
      int res = search(A, 48, target, &nn, &md_);
      printf("Positivkontrolle %s (inf,0), Ziel %d: %s (Knoten %lld), Auswahl 6x6-geprueft\n", nm[w], target, res ? "gefunden" : "KEINE", nn);
    }
  }
  /* Positivkontrolle mit DD bei groesserem Ziel (erste Loesung genuegt) */
  {
    Spread s1 = andre(1);
    nodecap = 50000000;
    for (int target = 8; target <= 10; target += 2) {
      M2 A[64]; marked_graphs(&s1, 0, 1, A);
      long long nn; int md_;
      int res = search(A, 48, target, &nn, &md_);
      printf("Positivkontrolle mit DD Hall {1} (inf,0), Ziel %d: %s (Knoten %lld)%s\n", target,
             res ? "gefunden, 6x6-geprueft" : "keine", nn, nodes >= nodecap ? " [Knotengrenze]" : "");
    }
    nodecap = 0;
  }
  return 0;
}
