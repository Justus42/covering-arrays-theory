/* lift7.c -- Staerke 5, (P4) bei p = 7: Machbarkeit der Methode aus Satz P5 (Opus).
 *
 * Gegeben eine Spreizung S von PG(3,p) (Katalog von Mathon-Royle, Datei catalogue49.txt),
 * zwei fehlende Geraden {i,j} und drei weitere Geraden (werden oo = E2, 0 = E1, I = Delta).
 * Gesucht: alle q-Pseudo-Boegen K in PG(5,p) mit K/E3 = S \ {i,j} (Lift-Problem aus
 * STAERKE5_P4_P5_OPUS.md §4): B_t in M_2(F_p) fuer die q-4 Graphen A_t, so dass je drei
 * Komponenten von {E1,E2,E3,Delta,(x,A_t x,B_t x)} F_p^6 aufspannen.
 *
 * Nur C-Standardbibliothek.  Aufrufe (Ausgabe deterministisch, Zeiten nur auf stderr):
 *   lift7 gruppen KATALOG [ID ...]          Aut(S) auf den 50 Geraden, |G|, Paarbahnen
 *   lift7 paare KATALOG ID                   Vertreter der Paarbahnen von ID
 *   lift7 suche KATALOG ID i j [a b c] [--knoten N]
 *                                            exakte Lift-Suche (MRV), Abbruch nach N Knoten
 *   lift7 knuth KATALOG ID i j [a b c] --proben N --seed S
 *                                            Knuth-Schaetzer fuer die Baumgroesse
 *   lift7 roh P DATEI                        Lift-Suche auf rohen Matrixlisten (Kontrolle p = 5)
 *   lift7 kegel KATALOG                      Positiv-/Negativkontrolle Pseudo-Kegelschnitt
 *   lift7 regulaer KATALOG [ID ...]          max |S cap R| ueber regulaere Spreizungen R (D34)
 *   lift7 roh P DATEI [PROBEN]               wie roh, mit PROBEN: Knuth-Schaetzer
 * Die Geradennummern: 0 = oo (x = 0), 1 = Nullmatrix, 2..49 = Katalogmatrizen in Dateireihenfolge.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXNM 2401
#define W 38
typedef struct { uint64_t w[W]; } bs_t;

static int P, Q, NM, IDM, NW;
static int mdet[MAXNM], minv_[MAXNM];
static short *madd, *msub, *mmul;
#define ADD(a,b) madd[(a)*NM+(b)]
#define SUB(a,b) msub[(a)*NM+(b)]
#define MUL(a,b) mmul[(a)*NM+(b)]
static bs_t TR[MAXNM];

static int md(int x) { x %= P; return x < 0 ? x + P : x; }
static int enc(int a, int b, int c, int d) { return a + P*(b + P*(c + P*d)); }
static void dec(int m, int *a, int *b, int *c, int *d) { *a = m % P; m /= P; *b = m % P; m /= P; *c = m % P; m /= P; *d = m; }
static int finv(int x) { for (int y = 1; y < P; y++) if (md(x*y) == 1) return y; return 0; }

static void init_tables(int p) {
  P = p; Q = P*P; NM = Q*Q; IDM = enc(1,0,0,1); NW = (NM + 63) / 64;
  madd = malloc(sizeof(short)*NM*NM); msub = malloc(sizeof(short)*NM*NM); mmul = malloc(sizeof(short)*NM*NM);
  for (int m = 0; m < NM; m++) { int a,b,c,d; dec(m,&a,&b,&c,&d); mdet[m] = md(a*d - b*c); }
  for (int m = 0; m < NM; m++) { int a,b,c,d; dec(m,&a,&b,&c,&d);
    for (int n = 0; n < NM; n++) { int e,f,g,h; dec(n,&e,&f,&g,&h);
      ADD(m,n) = enc(md(a+e),md(b+f),md(c+g),md(d+h));
      SUB(m,n) = enc(md(a-e),md(b-f),md(c-g),md(d-h));
      MUL(m,n) = enc(md(a*e+b*g),md(a*f+b*h),md(c*e+d*g),md(c*f+d*h)); } }
  for (int m = 0; m < NM; m++) { minv_[m] = -1;
    if (mdet[m]) { int a,b,c,d; dec(m,&a,&b,&c,&d); int di = finv(mdet[m]); minv_[m] = enc(md(d*di), md(-b*di), md(-c*di), md(a*di)); } }
  for (int m = 0; m < NM; m++) { memset(&TR[m], 0, sizeof(bs_t));
    for (int n = 0; n < NM; n++) if (mdet[SUB(n,m)] == 0) TR[m].w[n>>6] |= 1ULL << (n&63); }
}
static int popc(const bs_t *s) { int c = 0; for (int i = 0; i < NW; i++) c += __builtin_popcountll(s->w[i]); return c; }

/* ---------------- Katalog ---------------- */
#define NL 50
typedef struct { char id[8]; int m[NL]; } spread_t;   /* m[0] = -1 (oo), m[1] = 0, m[2..49] */
static spread_t *cat; static int ncat;
static void load_catalogue(const char *fn) {
  FILE *f = fopen(fn, "r"); if (!f) { perror(fn); exit(1); }
  cat = malloc(sizeof(spread_t)*1400); ncat = 0; char tok[32];
  while (fscanf(f, "%31s", tok) == 1) {
    spread_t *s = &cat[ncat++]; strncpy(s->id, tok, 7); s->id[7] = 0; s->m[0] = -1; s->m[1] = 0;
    for (int i = 0; i < 48; i++) { if (fscanf(f, "%31s", tok) != 1 || strlen(tok) != 4) { fprintf(stderr, "Format\n"); exit(1); }
      int a = tok[0]-'0', b = tok[1]-'0', c = tok[2]-'0', d = tok[3]-'0';
      /* Katalog: Zeilenform y = xA, A = (a b; c d).  Spaltenform (u, A^T u). */
      s->m[2+i] = enc(a, c, b, d); }
  }
  fclose(f);
}
static int find_id(const char *id) { for (int i = 0; i < ncat; i++) if (!strcmp(cat[i].id, id)) return i; fprintf(stderr, "ID %s fehlt\n", id); exit(1); }

/* ---------------- lineare Algebra ---------------- */
typedef struct { int v[4][2]; } line_t;
static line_t mkline(int m) { line_t L; if (m < 0) { int t[4][2] = {{0,0},{0,0},{1,0},{0,1}}; memcpy(L.v, t, sizeof t); return L; }
  int a,b,c,d; dec(m,&a,&b,&c,&d); int t[4][2] = {{1,0},{0,1},{a,b},{c,d}}; memcpy(L.v, t, sizeof t); return L; }
static int inv4(int A[4][4], int R[4][4]) {
  int M[4][8]; for (int i = 0; i < 4; i++) for (int j = 0; j < 8; j++) M[i][j] = j < 4 ? md(A[i][j]) : (j-4 == i);
  for (int c = 0; c < 4; c++) { int piv = -1; for (int r = c; r < 4; r++) if (M[r][c]) { piv = r; break; } if (piv < 0) return 0;
    if (piv != c) for (int j = 0; j < 8; j++) { int t = M[c][j]; M[c][j] = M[piv][j]; M[piv][j] = t; }
    int iv = finv(M[c][c]); for (int j = 0; j < 8; j++) M[c][j] = md(M[c][j]*iv);
    for (int r = 0; r < 4; r++) if (r != c && M[r][c]) { int f = M[r][c]; for (int j = 0; j < 8; j++) M[r][j] = md(M[r][j] - f*M[c][j]); } }
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) R[i][j] = M[i][j+4];
  return 1; }
/* g mit g(a) = oo, g(b) = 0, g(c) = I; out[l] = Matrix von g(l), out[a] = -1 */
static int normalize(const line_t *ls, int n, int a, int b, int c, int *out) {
  int Qm[4][4], Qi[4][4];
  for (int i = 0; i < 4; i++) { Qm[i][0] = ls[b].v[i][0]; Qm[i][1] = ls[b].v[i][1]; Qm[i][2] = ls[a].v[i][0]; Qm[i][3] = ls[a].v[i][1]; }
  if (!inv4(Qm, Qi)) return 0;
  int X[2][2], Y[2][2];
  for (int j = 0; j < 2; j++) for (int i = 0; i < 2; i++) { int sx = 0, sy = 0;
    for (int k = 0; k < 4; k++) { sx += Qi[i][k]*ls[c].v[k][j]; sy += Qi[i+2][k]*ls[c].v[k][j]; } X[i][j] = md(sx); Y[i][j] = md(sy); }
  int xm = enc(X[0][0],X[0][1],X[1][0],X[1][1]), ym = enc(Y[0][0],Y[0][1],Y[1][0],Y[1][1]);
  if (!mdet[xm] || !mdet[ym]) return 0;
  int xi = minv_[xm], yi = minv_[ym];
  for (int l = 0; l < n; l++) {
    if (l == a) { out[l] = -1; continue; }
    int U[2][2], V[2][2];
    for (int j = 0; j < 2; j++) for (int i = 0; i < 2; i++) { int su = 0, sv = 0;
      for (int k = 0; k < 4; k++) { su += Qi[i][k]*ls[l].v[k][j]; sv += Qi[i+2][k]*ls[l].v[k][j]; } U[i][j] = md(su); V[i][j] = md(sv); }
    int um = MUL(xi, enc(U[0][0],U[0][1],U[1][0],U[1][1])), vm = MUL(yi, enc(V[0][0],V[0][1],V[1][0],V[1][1]));
    if (!mdet[um]) return 0;
    out[l] = MUL(vm, minv_[um]);
  }
  return 1;
}
static int nh; static int hs[MAXNM], hsi[MAXNM];
static void init_pgl2(void) { nh = 0;
  for (int m = 0; m < NM; m++) if (mdet[m]) { int a,b,c,d; dec(m,&a,&b,&c,&d); int f = a ? a : (b ? b : (c ? c : d)); if (f == 1) { hs[nh] = m; hsi[nh] = minv_[m]; nh++; } } }
static int scal(int m, int l) { int a,b,c,d; dec(m,&a,&b,&c,&d); return enc(md(l*a),md(l*b),md(l*c),md(l*d)); }
static int is_field_set(const int *ms, int n) {
  int N = -1; for (int i = 0; i < n; i++) if (ms[i] >= 0) { int a,b,c,d; dec(ms[i],&a,&b,&c,&d); if (b || c || a != d) { N = ms[i]; break; } }
  if (N < 0) return 1;
  { int a,b,c,d; dec(N,&a,&b,&c,&d); int tr = md(a+d), de = mdet[N]; for (int x = 0; x < P; x++) if (md(x*x - tr*x + de) == 0) return 0; }
  for (int i = 0; i < n; i++) if (ms[i] >= 0 && MUL(ms[i],N) != MUL(N,ms[i])) return 0;
  return 1;
}

/* ---------------- Automorphismengruppe ---------------- */
static int *gperm; static int ngrp, capgrp;
/* Paarinvariante: Histogramm der Skalarklassen (Reguli durch a, b) + Klassengroesse je Gerade */
static void pair_inv(const line_t *ls, int a, int b, uint64_t *h, int *csz) {
  int c = (a != 2 && b != 2) ? 2 : ((a != 3 && b != 3) ? 3 : 4);
  int out[NL]; if (!normalize(ls, NL, a, b, c, out)) { fprintf(stderr, "Norm pair_inv\n"); exit(1); }
  int key[NL]; for (int l = 0; l < NL; l++) if (l != a && l != b) { int mn = out[l]; for (int x = 2; x < P; x++) { int s = scal(out[l], x); if (s < mn) mn = s; } key[l] = mn; }
  int hist[NL+1] = {0};
  for (int l = 0; l < NL; l++) if (l != a && l != b) { int c2 = 0; for (int k = 0; k < NL; k++) if (k != a && k != b && key[k] == key[l]) c2++; csz[l] = c2; hist[c2]++; }
  csz[a] = csz[b] = 0;
  uint64_t x = 1469598103934665603ULL; for (int i = 0; i <= NL; i++) { x ^= (uint64_t)hist[i]; x *= 1099511628211ULL; } *h = x;
}
static void compute_group(const spread_t *s) {
  line_t ls[NL]; for (int l = 0; l < NL; l++) ls[l] = mkline(s->m[l]);
  static uint64_t ph[NL][NL]; static int pc[NL][NL][NL];
  for (int a = 0; a < NL; a++) for (int b = 0; b < NL; b++) if (a != b) pair_inv(ls, a, b, &ph[a][b], pc[a][b]);
  int out[NL]; if (!normalize(ls, NL, 0, 1, 2, out)) { fprintf(stderr, "Norm\n"); exit(1); }
  bs_t base; memset(&base, 0, sizeof base); for (int l = 1; l < NL; l++) base.w[out[l]>>6] |= 1ULL << (out[l]&63);
  int inv_base[MAXNM]; for (int m = 0; m < NM; m++) inv_base[m] = -1; for (int l = 1; l < NL; l++) inv_base[out[l]] = l;
  ngrp = 0;
  for (int a = 0; a < NL; a++) for (int b = 0; b < NL; b++) if (b != a && ph[a][b] == ph[0][1])
    for (int c = 0; c < NL; c++) if (c != a && c != b && pc[a][b][c] == pc[0][1][2]) {
      int o2[NL]; if (!normalize(ls, NL, a, b, c, o2)) { fprintf(stderr, "Norm2\n"); exit(1); }
      for (int hi = 0; hi < nh; hi++) {
        int ok = 1; for (int l = 0; l < NL && ok; l++) if (l != a) { int m = MUL(MUL(hs[hi], o2[l]), hsi[hi]); if (!((base.w[m>>6] >> (m&63)) & 1)) ok = 0; }
        if (!ok) continue;
        /* Automorphismus: Gerade l -> Basisgerade mit gleicher Matrix; a -> 0 (oo) */
        if (ngrp == capgrp) { capgrp = capgrp ? 2*capgrp : 64; gperm = realloc(gperm, sizeof(int)*NL*capgrp); }
        int *pm = gperm + (size_t)NL*ngrp; /* pm = Bild unter g^{-1}: Gerade l der Spreizung geht auf Basisgerade */
        for (int l = 0; l < NL; l++) pm[l] = (l == a) ? 0 : inv_base[MUL(MUL(hs[hi], o2[l]), hsi[hi])];
        ngrp++;
      }
    }
}
static int porb[NL][NL]; static int npo; static int prep[NL*NL][2]; static int posz[NL*NL];
static void pair_orbits(void) {
  for (int i = 0; i < NL; i++) for (int j = 0; j < NL; j++) porb[i][j] = -1;
  npo = 0;
  for (int i = 0; i < NL; i++) for (int j = i+1; j < NL; j++) if (porb[i][j] < 0) {
    prep[npo][0] = i; prep[npo][1] = j; posz[npo] = 0;
    for (int g = 0; g < ngrp; g++) { int *pm = gperm + (size_t)NL*g; int u = pm[i], v = pm[j];
      if (porb[u][v] < 0) { porb[u][v] = porb[v][u] = npo; posz[npo]++; } }
    npo++; }
}

/* ---------------- Lift-Suche ---------------- */
#define MAXV 48
static int nv; static int Am[MAXV+2], Bm[MAXV+2], assigned[MAXV+2];
static long long nodes, nsol, nodelimit; static int maxdepth, aborted; static long long depthcnt[MAXV+2];
static bs_t dom[MAXV+2][MAXV+2];

/* Kinder eines Knotens: Vorwaertspruefung fuer Wert B der Variable best; 1 falls alle Bereiche nichtleer */
static int fwd(int depth, int best, int B) {
  for (int t = 2; t < nv+2; t++) if (!assigned[t] && t != best) {
    bs_t d = dom[depth][t];
    for (int i = 0; i < NW; i++) d.w[i] &= ~TR[B].w[i];
    int At = Am[t];
    for (int r = 0; r < nv+2; r++) if (assigned[r]) {
      int X = SUB(Am[best], Am[r]);
      int M = ADD(Bm[r], MUL(MUL(SUB(B, Bm[r]), minv_[X]), SUB(At, Am[r])));
      const uint64_t *tr = TR[M].w; for (int i = 0; i < NW; i++) d.w[i] &= ~tr[i];
    }
    int nz = 0; for (int i = 0; i < NW; i++) nz |= d.w[i] != 0; if (!nz) return 0;
    dom[depth+1][t] = d;
  }
  return 1;
}
static int pick(int depth) { int best = -1, bc = 1 << 30;
  for (int t = 2; t < nv+2; t++) if (!assigned[t]) { int c = popc(&dom[depth][t]); if (c < bc) { bc = c; best = t; } }
  return best; }
static void search(int depth) {
  nodes++; if (depth > maxdepth) maxdepth = depth; depthcnt[depth]++;
  if (nodelimit && nodes >= nodelimit) { aborted = 1; return; }
  if (depth == nv) { nsol++; return; }
  int best = pick(depth);
  for (int wi = 0; wi < NW && !aborted; wi++) { uint64_t x = dom[depth][best].w[wi];
    while (x && !aborted) { int bit = __builtin_ctzll(x); x &= x-1; int B = wi*64 + bit;
      if (fwd(depth, best, B)) { Bm[best] = B; assigned[best] = 1; search(depth+1); assigned[best] = 0; } } }
}
static void lift_init(const int *gm, int n) {
  nv = n; Am[0] = 0; Bm[0] = 0; Am[1] = IDM; Bm[1] = IDM; assigned[0] = assigned[1] = 1;
  for (int t = 0; t < nv; t++) { Am[2+t] = gm[t]; assigned[2+t] = 0; }
  for (int t = 2; t < nv+2; t++) { bs_t d; memset(&d, 0, sizeof d);
    for (int m = 0; m < NM; m++) d.w[m>>6] |= 1ULL << (m&63);
    for (int i = 0; i < NW; i++) d.w[i] &= ~(TR[0].w[i] | TR[IDM].w[i] | TR[Am[t]].w[i]);
    dom[0][t] = d; }
  nodes = 0; nsol = 0; maxdepth = 0; aborted = 0; for (int i = 0; i <= nv; i++) depthcnt[i] = 0;
}

/* Knuth-Schaetzer: Zufallspfad, Produkt der Verzweigungen */
static uint64_t rng = 88172645463325252ULL;
static uint64_t xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static double est_level[MAXV+2]; static long long probe_depth[MAXV+2];
static void knuth_probe(void) {
  double prod = 1; int depth = 0;
  static int kids[MAXNM];
  for (;;) {
    est_level[depth] += prod;
    if (depth == nv) break;
    int best = pick(depth); int nk = 0;
    for (int wi = 0; wi < NW; wi++) { uint64_t x = dom[depth][best].w[wi];
      while (x) { int bit = __builtin_ctzll(x); x &= x-1; int B = wi*64 + bit; if (fwd(depth, best, B)) kids[nk++] = B; } }
    if (!nk) break;
    int B = kids[xr() % nk]; fwd(depth, best, B); Bm[best] = B; assigned[best] = 1;
    prod *= nk; depth++;
  }
  probe_depth[depth]++;
  for (int t = 2; t < nv+2; t++) assigned[t] = 0;
}

/* Teilspreizung aus Spreizung s ohne Paar (i,j), Achsen a,b,c (Geradennummern in s) */
static int build_partial(const spread_t *s, int i, int j, int a, int b, int c, int *gm) {
  line_t ls[NL]; for (int l = 0; l < NL; l++) ls[l] = mkline(s->m[l]);
  int out[NL]; if (!normalize(ls, NL, a, b, c, out)) return -1;
  int n = 0; for (int l = 0; l < NL; l++) if (l != i && l != j && l != a && l != b && l != c) gm[n++] = out[l];
  return n;
}
static void default_axes(int i, int j, int *a, int *b, int *c) { int k = 0, r[3];
  for (int l = 0; l < NL && k < 3; l++) if (l != i && l != j) r[k++] = l; *a = r[0]; *b = r[1]; *c = r[2]; }


/* ---------------- Positivkontrolle: Pseudo-Kegelschnitt aus PG(2,49) ----------------
 * F_49 = F_7[w], w^2 = -1.  Kegelschnitt {(1,t,t^2)} u {(0,0,1)}; Punkt (a,b,c) -> 2-Raum
 * <v, w v> in F_7^6.  49 Elemente (Punkt t = 2 weggelassen).  Unabhaengige Pruefung aller
 * Tripel per 6x6-Rang, dann Normalform E1 = (1,0,0), E2 = (0,0,1), E3 = t=1, Delta = t=w,
 * dann erzwungener Pfad durch die Suche (jeder bekannte Wert muss im Bereich liegen und die
 * Vorwaertspruefung bestehen).  Negativkontrolle: ein B-Wert gestoert -> Ablehnung. */
typedef struct { int a, b; } f49;
static f49 fm(f49 x, f49 y) { f49 r = { md(x.a*y.a - x.b*y.b), md(x.a*y.b + x.b*y.a) }; return r; }
static int rank6(int M[6][6]) { int A[6][12]; for (int i = 0; i < 6; i++) for (int j = 0; j < 12; j++) A[i][j] = j < 6 ? md(M[i][j]) : 0;
  int r = 0; for (int c = 0; c < 6 && r < 6; c++) { int piv = -1; for (int i = r; i < 6; i++) if (A[i][c]) { piv = i; break; } if (piv < 0) continue;
    for (int j = 0; j < 6; j++) { int t = A[r][j]; A[r][j] = A[piv][j]; A[piv][j] = t; }
    int iv = finv(A[r][c]); for (int j = 0; j < 6; j++) A[r][j] = md(A[r][j]*iv);
    for (int i = 0; i < 6; i++) if (i != r && A[i][c]) { int fct = A[i][c]; for (int j = 0; j < 6; j++) A[i][j] = md(A[i][j] - fct*A[r][j]); } r++; }
  return r; }
static int inv6(int M[6][6], int R[6][6]) { int A[6][12]; for (int i = 0; i < 6; i++) for (int j = 0; j < 12; j++) A[i][j] = j < 6 ? md(M[i][j]) : (j-6 == i);
  for (int c = 0; c < 6; c++) { int piv = -1; for (int i = c; i < 6; i++) if (A[i][c]) { piv = i; break; } if (piv < 0) return 0;
    for (int j = 0; j < 12; j++) { int t = A[c][j]; A[c][j] = A[piv][j]; A[piv][j] = t; }
    int iv = finv(A[c][c]); for (int j = 0; j < 12; j++) A[c][j] = md(A[c][j]*iv);
    for (int i = 0; i < 6; i++) if (i != c && A[i][c]) { int fct = A[i][c]; for (int j = 0; j < 12; j++) A[i][j] = md(A[i][j] - fct*A[c][j]); } }
  for (int i = 0; i < 6; i++) for (int j = 0; j < 6; j++) R[i][j] = A[i][j+6]; return 1; }
static int forced_path(const int *gm, const int *bm, int n) {
  /* bm[k] = bekannter B-Wert der Variable 2+k; folgt der MRV-Wahl der Suche */
  lift_init(gm, n);
  for (int depth = 0; depth < n; depth++) {
    int best = pick(depth); int B = bm[best-2];
    if (!((dom[depth][best].w[B>>6] >> (B&63)) & 1)) return -(depth+1);
    if (!fwd(depth, best, B)) return -(depth+1);
    Bm[best] = B; assigned[best] = 1;
  }
  return n;
}
static int kegel(void) {
  f49 pts[50][3]; int np = 0; f49 one = {1,0}, zero = {0,0};
  for (int t0 = 0; t0 < 7; t0++) for (int t1 = 0; t1 < 7; t1++) { f49 t = {t0,t1}; pts[np][0] = one; pts[np][1] = t; pts[np][2] = fm(t,t); np++; }
  pts[np][0] = zero; pts[np][1] = zero; pts[np][2] = one; np++;
  int vec[50][6][2];   /* Basis je Element: Spalten v, w v */
  for (int i = 0; i < 50; i++) { f49 w = {0,1};
    for (int k = 0; k < 3; k++) { f49 x = pts[i][k], y = fm(w, x);
      vec[i][2*k][0] = x.a; vec[i][2*k+1][0] = x.b; vec[i][2*k][1] = y.a; vec[i][2*k+1][1] = y.b; } }
  /* Index: t = t0 + 7 t1 -> i = 7*t0 + t1; unendlich = 49.  Weglassen: t = 2 (i = 14). */
  int sel[49], ns = 0; for (int i = 0; i < 50; i++) if (i != 14) sel[ns++] = i;
  long bad = 0, tri = 0;
  for (int x = 0; x < 49; x++) for (int y = x+1; y < 49; y++) for (int z = y+1; z < 49; z++) { int M[6][6];
    for (int r = 0; r < 6; r++) { M[r][0] = vec[sel[x]][r][0]; M[r][1] = vec[sel[x]][r][1]; M[r][2] = vec[sel[y]][r][0]; M[r][3] = vec[sel[y]][r][1]; M[r][4] = vec[sel[z]][r][0]; M[r][5] = vec[sel[z]][r][1]; }
    tri++; if (rank6(M) != 6) bad++; }
  printf("Kontrolle Kegelschnitt: %ld Tripel, %ld nicht direkt\n", tri, bad);
  int iE1 = 0, iE2 = 49, iE3 = 7, iD = 1;   /* t = 0, unendlich, t = 1, t = w */
  /* Delta = a + b + c mit a in E1, b in E2, c in E3 */
  int M[6][6], Mi[6][6];
  for (int r = 0; r < 6; r++) { M[r][0] = vec[iE1][r][0]; M[r][1] = vec[iE1][r][1]; M[r][2] = vec[iE2][r][0]; M[r][3] = vec[iE2][r][1]; M[r][4] = vec[iE3][r][0]; M[r][5] = vec[iE3][r][1]; }
  if (!inv6(M, Mi)) { printf("E1+E2+E3 nicht direkt\n"); return 1; }
  int Bas[6][6];
  for (int j = 0; j < 2; j++) { int co[6]; for (int i = 0; i < 6; i++) { int sacc = 0; for (int k = 0; k < 6; k++) sacc += Mi[i][k]*vec[iD][k][j]; co[i] = md(sacc); }
    for (int r = 0; r < 6; r++) { Bas[r][j] = md(co[0]*vec[iE1][r][0] + co[1]*vec[iE1][r][1]);
      Bas[r][2+j] = md(co[2]*vec[iE2][r][0] + co[3]*vec[iE2][r][1]);
      Bas[r][4+j] = md(co[4]*vec[iE3][r][0] + co[5]*vec[iE3][r][1]); } }
  int Bi[6][6]; if (!inv6(Bas, Bi)) { printf("Basis\n"); return 1; }
  int gm[45], bm[45], n = 0; int Aall[49]; int na = 0;
  for (int q = 0; q < 49; q++) { int i = sel[q]; if (i == iE1 || i == iE2 || i == iE3 || i == iD) continue;
    int C[6][2]; for (int j = 0; j < 2; j++) for (int r = 0; r < 6; r++) { int sacc = 0; for (int k = 0; k < 6; k++) sacc += Bi[r][k]*vec[i][k][j]; C[r][j] = md(sacc); }
    int Pm = enc(C[0][0],C[0][1],C[1][0],C[1][1]), Qm = enc(C[2][0],C[2][1],C[3][0],C[3][1]), Rm = enc(C[4][0],C[4][1],C[5][0],C[5][1]);
    if (!mdet[Pm]) { printf("nicht in Normalform\n"); return 1; }
    gm[n] = MUL(Qm, minv_[Pm]); bm[n] = MUL(Rm, minv_[Pm]); Aall[na++] = gm[n]; n++; }
  Aall[na++] = 0; Aall[na++] = IDM;
  printf("Kontrolle Kegelschnitt: Projektion an E3 %s, %d Graphen\n", is_field_set(Aall, na) ? "desarguessch" : "NICHT desarguessch", n);
  int r = forced_path(gm, bm, n);
  printf("Kontrolle Kegelschnitt: erzwungener Pfad erreicht Tiefe %d von %d%s\n", r < 0 ? -r-1 : r, n, r == n ? " (bekannter Lift wird nicht verworfen)" : " FEHLER");
  int rej = 0; uint64_t save = rng; rng = 12345;
  for (int k = 0; k < 20; k++) { int v = xr() % n; int old = bm[v]; int nb; do nb = xr() % NM; while (nb == old); bm[v] = nb;
    if (forced_path(gm, bm, n) != n) rej++; bm[v] = old; }
  rng = save;
  printf("Negativkontrolle: 20 gestoerte B-Werte, verworfen %d\n", rej);
  return (bad == 0 && r == n && rej == 20) ? 0 : 1;
}


/* ---------------- Naehe zu regulaeren Spreizungen (fuer D34) ----------------
 * max |S cap R| ueber alle regulaeren Spreizungen R: jede R mit |S cap R| >= 3 enthaelt ein
 * Tripel von S; nach Normierung (a,b,c) -> (oo,0,I) ist R = {oo} u F, F einer der 21
 * Teilkoerper F_7[N] von M_2(F_7). */
static int nfld; static bs_t fld[64];
static void init_fields(void) { nfld = 0;
  for (int N = 0; N < NM; N++) { int a,b,c,d; dec(N,&a,&b,&c,&d); int tr = md(a+d), de = mdet[N]; int irr = 1;
    for (int x = 0; x < P; x++) if (md(x*x - tr*x + de) == 0) irr = 0; if (!irr) continue;
    bs_t F; memset(&F, 0, sizeof F);
    for (int u = 0; u < P; u++) for (int v = 0; v < P; v++) { int m = ADD(scal(IDM,u), scal(N,v)); if (u == 1 && v == 0) m = IDM; if (u == 0 && v == 0) m = 0; F.w[m>>6] |= 1ULL << (m&63); }
    int dup = 0; for (int k = 0; k < nfld; k++) if (!memcmp(&fld[k], &F, sizeof F)) dup = 1;
    if (!dup) fld[nfld++] = F; } }
static int max_regular_overlap(const spread_t *s) {
  line_t ls[NL]; for (int l = 0; l < NL; l++) ls[l] = mkline(s->m[l]); int best = 0;
  for (int a = 0; a < NL; a++) for (int b = a+1; b < NL; b++) for (int c = b+1; c < NL; c++) {
    int out[NL]; if (!normalize(ls, NL, a, b, c, out)) { fprintf(stderr, "Norm reg\n"); exit(1); }
    for (int k = 0; k < nfld; k++) { int cnt = 1; for (int l = 0; l < NL; l++) if (l != a && ((fld[k].w[out[l]>>6] >> (out[l]&63)) & 1)) cnt++; if (cnt > best) best = cnt; } }
  return best;
}

static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9*ts.tv_nsec; }

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "Aufruf: siehe Kopf\n"); return 1; }
  const char *mode = argv[1];
  if (!strcmp(mode, "roh")) {   /* roh P DATEI: Zeilen "n m1 ... mn" (Matrixindizes wie spreads.c) */
    init_tables(atoi(argv[2])); FILE *f = fopen(argv[3], "r"); int n; int gm[MAXV]; long long tot = 0;
    while (fscanf(f, "%d", &n) == 1) { for (int k = 0; k < n; k++) if (fscanf(f, "%d", &gm[k]) != 1) return 1;
      if (argc > 4) {   /* Knuth-Schaetzer statt exakter Suche: roh P DATEI PROBEN */
        int probes = atoi(argv[4]); for (int d = 0; d <= n; d++) est_level[d] = 0;
        for (int pr = 0; pr < probes; pr++) { lift_init(gm, n); knuth_probe(); }
        double e = 0; for (int d = 0; d <= n; d++) e += est_level[d]/probes;
        printf("roh: Knuth-Schaetzung %.4g Knoten (%d Proben)\n", e, probes); continue; }
      lift_init(gm, n); nodelimit = 0; search(0); tot += nodes;
      printf("roh: Knoten %lld, groesster Teillift %d/%d (%lld Mal), Lifts %lld\n", nodes, maxdepth, nv, depthcnt[maxdepth], nsol); }
    if (argc <= 4) printf("roh: Knoten gesamt %lld\n", tot);
    return 0;
  }
  init_tables(7); init_pgl2(); load_catalogue(argv[2]);
  if (!strcmp(mode, "gruppen")) {
    int from = 0, to = ncat; int ids[2000], nid = 0;
    for (int k = 3; k < argc; k++) ids[nid++] = find_id(argv[k]);
    if (!nid) { for (int k = from; k < to; k++) ids[nid++] = k; }
    long long tot = 0;
    for (int q = 0; q < nid; q++) { const spread_t *s = &cat[ids[q]];
      compute_group(s); pair_orbits(); tot += npo;
      int nlo = 0, seen[NL] = {0}; char buf[512]; int bl = 0; buf[0] = 0;
      for (int l = 0; l < NL; l++) if (!seen[l]) { int sz = 0; for (int g = 0; g < ngrp; g++) { int u = gperm[(size_t)NL*g + l]; if (!seen[u]) { seen[u] = 1; sz++; } } nlo++; bl += snprintf(buf+bl, sizeof buf - bl, " %d", sz); }
      int isdes; { line_t ls[NL]; for (int l = 0; l < NL; l++) ls[l] = mkline(s->m[l]); int o[NL]; normalize(ls, NL, 0, 1, 2, o); isdes = is_field_set(o, NL); }
      printf("%s |G| = %d, Paarbahnen %d, Geradenbahnen%s%s\n", s->id, ngrp, npo, buf, isdes ? " desarguessch" : "");
      fflush(stdout);
    }
    printf("Paarbahnen gesamt: %lld\n", tot);
    return 0;
  }
  if (!strcmp(mode, "paare")) { const spread_t *s = &cat[find_id(argv[3])]; compute_group(s); pair_orbits();
    for (int o = 0; o < npo; o++) printf("%d %d %d\n", prep[o][0], prep[o][1], posz[o]); return 0; }
  if (!strcmp(mode, "suche") || !strcmp(mode, "knuth")) {
    const spread_t *s = &cat[find_id(argv[3])]; int i = atoi(argv[4]), j = atoi(argv[5]); int k = 6;
    int a, b, c; default_axes(i, j, &a, &b, &c);
    if (k+2 < argc && argv[k][0] != '-') { a = atoi(argv[k]); b = atoi(argv[k+1]); c = atoi(argv[k+2]); k += 3; }
    long long lim = 0; int probes = 100; uint64_t seed = 1;
    for (; k < argc; k++) { if (!strcmp(argv[k], "--knoten")) lim = atoll(argv[++k]); else if (!strcmp(argv[k], "--proben")) probes = atoi(argv[++k]); else if (!strcmp(argv[k], "--seed")) seed = strtoull(argv[++k], 0, 10); }
    rng = 88172645463325252ULL ^ (seed * 0x9E3779B97F4A7C15ULL); for (int z = 0; z < 10; z++) xr();
    int gm[MAXV]; int n = build_partial(s, i, j, a, b, c, gm); if (n != 45) { fprintf(stderr, "Teilspreizung\n"); return 1; }
    double t0 = now();
    if (!strcmp(mode, "suche")) {
      lift_init(gm, n); nodelimit = lim; search(0);
      printf("%s Paar (%d,%d) Achsen (%d,%d,%d): Knoten %lld%s, groesster Teillift %d/%d, Lifts %lld\n", s->id, i, j, a, b, c, nodes, aborted ? " (Knotenlimit)" : "", maxdepth, nv, nsol);
      printf("  Knoten je Tiefe:"); for (int d = 0; d <= maxdepth; d++) printf(" %lld", depthcnt[d]); printf("\n");
      double dt = now() - t0; fprintf(stderr, "Zeit %.2f s, %.0f Knoten/s\n", dt, nodes/dt);
    } else if (!strcmp(mode, "knuth")) {
      for (int d = 0; d <= n; d++) { est_level[d] = 0; probe_depth[d] = 0; }
      for (int pr = 0; pr < probes; pr++) { lift_init(gm, n); knuth_probe(); }
      double tot = 0; printf("%s Paar (%d,%d) Achsen (%d,%d,%d), %d Proben, Seed %llu: geschaetzte Knoten je Tiefe:", s->id, i, j, a, b, c, probes, (unsigned long long)seed);
      for (int d = 0; d <= n; d++) { double e = est_level[d]/probes; tot += e; if (e > 0) printf(" %d:%.3g", d, e); }
      printf("\n  Schaetzung Baumgroesse: %.3g Knoten; Endtiefe der Proben:", tot);
      for (int d = 0; d <= n; d++) if (probe_depth[d]) printf(" %d:%lld", d, probe_depth[d]); printf("\n");
      double dt = now() - t0; fprintf(stderr, "Zeit %.2f s\n", dt);
    }
    return 0;
  }
  if (!strcmp(mode, "kegel")) return kegel();
  if (!strcmp(mode, "regulaer")) { init_fields(); printf("Teilkoerper von M_2(F_7): %d\n", nfld); int hist[NL+1] = {0};
    int ids[2000], nid = 0; for (int k = 3; k < argc; k++) ids[nid++] = find_id(argv[k]); if (!nid) for (int k = 0; k < ncat; k++) ids[nid++] = k;
    for (int q = 0; q < nid; q++) { int m = max_regular_overlap(&cat[ids[q]]); hist[m]++; printf("%s max|S cap R| = %d\n", cat[ids[q]].id, m); fflush(stdout); }
    printf("Verteilung max|S cap R|:"); for (int m = 0; m <= NL; m++) if (hist[m]) printf(" %d:%d", m, hist[m]); printf("\n"); return 0; }
  fprintf(stderr, "unbekannter Modus\n"); return 1;
}
