/* spreads.c -- Staerke 5, (P4) bei p = 5 (Opus).
 *
 * Teil 1: alle Spreizmengen von PG(3,p) mit 0, I (und oo) aufzaehlen,
 *         nach PGL(4,p) klassifizieren (Bahnabschaelung + Massenformel),
 *         Automorphismengruppen und Bahnen auf Paaren fehlender Geraden.
 * Teil 2: fuer jede Klasse P = Spreizung minus zwei Geraden alle Lifts zu
 *         q-Pseudo-Boegen K in PG(5,p) (je drei Komponenten direkt) mit
 *         K/E3 = P suchen (Constraint-Suche, exakt, ohne Zufall).
 *
 * Nur C-Standardbibliothek. Aufruf:  ./spreads p [--teil N]
 *   p in {3,5}.  --teil N: nur die ersten N Paarklassen je nichtdesargues-
 *   scher Spreizung (Teilpruefung).
 * Ausgabe deterministisch (keine Zeiten auf stdout).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXNM 625
#define W 10                      /* 64-bit-Woerter je Bitmenge (>= 625 Bits) */
typedef struct { uint64_t w[W]; } bs_t;

static int P, Q, NM, IDM;         /* p, q = p^2, p^4 Matrizen, Index von I */
static int mdet[MAXNM], minv_[MAXNM];
static short madd[MAXNM][MAXNM], msub[MAXNM][MAXNM], mmul[MAXNM][MAXNM];
static bs_t TR[MAXNM];            /* TR[M] = M + {singulaere Matrizen} */

static int md(int x) { x %= P; return x < 0 ? x + P : x; }
static int enc(int a, int b, int c, int d) { return a + P*(b + P*(c + P*d)); }
static void dec(int m, int *a, int *b, int *c, int *d) {
  *a = m % P; m /= P; *b = m % P; m /= P; *c = m % P; m /= P; *d = m; }
static int finv(int x) { for (int y = 1; y < P; y++) if (md(x*y) == 1) return y; return 0; }

static void init_tables(void) {
  NM = P*P*P*P; Q = P*P; IDM = enc(1,0,0,1);
  for (int m = 0; m < NM; m++) {
    int a,b,c,d; dec(m,&a,&b,&c,&d);
    mdet[m] = md(a*d - b*c);
  }
  for (int m = 0; m < NM; m++) for (int n = 0; n < NM; n++) {
    int a,b,c,d,e,f,g,h; dec(m,&a,&b,&c,&d); dec(n,&e,&f,&g,&h);
    madd[m][n] = enc(md(a+e),md(b+f),md(c+g),md(d+h));
    msub[m][n] = enc(md(a-e),md(b-f),md(c-g),md(d-h));
    mmul[m][n] = enc(md(a*e+b*g),md(a*f+b*h),md(c*e+d*g),md(c*f+d*h));
  }
  for (int m = 0; m < NM; m++) {
    minv_[m] = -1;
    if (mdet[m]) { int a,b,c,d; dec(m,&a,&b,&c,&d); int di = finv(mdet[m]);
      minv_[m] = enc(md(d*di), md(-b*di), md(-c*di), md(a*di)); }
  }
  for (int m = 0; m < NM; m++) { memset(&TR[m], 0, sizeof(bs_t));
    for (int n = 0; n < NM; n++) if (mdet[msub[n][m]] == 0) TR[m].w[n>>6] |= 1ULL << (n&63); }
}
static int popc(const bs_t *s) { int c = 0; for (int i = 0; i < W; i++) c += __builtin_popcountll(s->w[i]); return c; }

/* ---------------- Teil 1a: Spreizmengen mit 0 und I ----------------
 * Eine Spreizmenge S (mit oo) enthaelt zu jedem Vektor v in F_p^2 genau eine Matrix mit erster
 * Spalte v (die Punkte (e1, y) liegen auf genau einer Geraden).  Mit 0 und I sind die ersten
 * Spalten 0 und e1 vergeben; fuer die uebrigen q-2 Vektoren v wird die zweite Spalte w gewaehlt.
 * Exakte Tiefensuche mit Vorwaertspruefung (kleinster Bereich zuerst). */
static int nsp = 0, capsp = 0; static short *sps = NULL;   /* je Q Eintraege, sortiert */
static int colv[64], ncolv;        /* erste Spalten (Vektorindex 0..Q-1) der Variablen */
static int chosen[64];             /* Matrixindex je Variable, -1 = frei */
static uint32_t cdom[64][64];      /* cdom[Tiefe][Variable]: erlaubte zweite Spalten (Bits 0..Q-1) */
static int mat_vw(int v, int w) { return enc(v % P, w % P, v / P, w / P); }   /* Spalten v=(a,c), w=(b,d) */
static void add_spread(void) {
  if (nsp == capsp) { capsp = capsp ? 2*capsp : 1024; sps = realloc(sps, (size_t)capsp*Q*sizeof(short)); }
  short *s = sps + (size_t)nsp*Q; s[0] = 0; s[1] = IDM;
  for (int i = 0; i < ncolv; i++) s[2+i] = chosen[i];
  for (int i = 1; i < Q; i++) for (int j = i; j > 0 && s[j-1] > s[j]; j--) { short t = s[j]; s[j] = s[j-1]; s[j-1] = t; }
  nsp++;
}
static void colsearch(int depth) {
  if (depth == ncolv) { add_spread(); return; }
  int best = -1, bc = 99;
  for (int i = 0; i < ncolv; i++) if (chosen[i] < 0) { int c = __builtin_popcount(cdom[depth][i]); if (c < bc) { bc = c; best = i; } }
  if (bc == 0) return;
  uint32_t x = cdom[depth][best];
  while (x) { int w = __builtin_ctz(x); x &= x-1;
    int M = mat_vw(colv[best], w); chosen[best] = M; int ok = 1;
    for (int i = 0; i < ncolv && ok; i++) if (chosen[i] < 0) {
      uint32_t d = cdom[depth][i], nd = 0;
      while (d) { int w2 = __builtin_ctz(d); d &= d-1; if (mdet[msub[mat_vw(colv[i], w2)][M]]) nd |= 1u << w2; }
      if (!nd) ok = 0; cdom[depth+1][i] = nd; }
    if (ok) colsearch(depth+1);
    chosen[best] = -1; }
}
static int ncand;
static void enum_spreads(void) {
  ncand = 0; for (int m = 0; m < NM; m++) if (mdet[m] && mdet[msub[m][IDM]]) ncand++;
  ncolv = 0; for (int v = 0; v < Q; v++) if (v != 0 && v != 1) colv[ncolv++] = v;   /* v = a + P*c; 0 = (0,0), 1 = e1 */
  for (int i = 0; i < ncolv; i++) { chosen[i] = -1; cdom[0][i] = 0;
    for (int w = 0; w < Q; w++) { int M = mat_vw(colv[i], w); if (mdet[M] && mdet[msub[M][IDM]]) cdom[0][i] |= 1u << w; } }
  colsearch(0);
}

/* ---------------- Hash der Spreizmengen ---------------- */
static int hcap; static int *htab; static int *cls;
static uint64_t hsh(const short *s) { uint64_t h = 1469598103934665603ULL; for (int i = 0; i < Q; i++) { h ^= (uint64_t)s[i]; h *= 1099511628211ULL; } return h; }
static void hinit(void) { hcap = 1; while (hcap < 4*nsp) hcap <<= 1; htab = malloc(sizeof(int)*hcap); for (int i = 0; i < hcap; i++) htab[i] = -1;
  for (int k = 0; k < nsp; k++) { uint64_t h = hsh(sps + (size_t)k*Q) & (hcap-1); while (htab[h] >= 0) h = (h+1) & (hcap-1); htab[h] = k; } }
static int hfind(const short *s) { uint64_t h = hsh(s) & (hcap-1);
  while (htab[h] >= 0) { if (!memcmp(sps + (size_t)htab[h]*Q, s, Q*sizeof(short))) return htab[h]; h = (h+1) & (hcap-1); } return -1; }

/* ---------------- lineare Algebra 4x4 ---------------- */
typedef struct { int v[4][2]; } line_t;     /* Spalten: Basis einer Geraden (2-Raum in F_p^4) */
static line_t mkline(int m) { line_t L; if (m < 0) { int t[4][2] = {{0,0},{0,0},{1,0},{0,1}}; memcpy(L.v, t, sizeof t); return L; }
  int a,b,c,d; dec(m,&a,&b,&c,&d); int t[4][2] = {{1,0},{0,1},{a,b},{c,d}}; memcpy(L.v, t, sizeof t); return L; }
static int inv4(int A[4][4], int R[4][4]) {  /* 1 falls invertierbar */
  int M[4][8]; for (int i = 0; i < 4; i++) for (int j = 0; j < 8; j++) M[i][j] = j < 4 ? md(A[i][j]) : (j-4 == i);
  for (int c = 0; c < 4; c++) { int piv = -1; for (int r = c; r < 4; r++) if (M[r][c]) { piv = r; break; } if (piv < 0) return 0;
    if (piv != c) for (int j = 0; j < 8; j++) { int t = M[c][j]; M[c][j] = M[piv][j]; M[piv][j] = t; }
    int iv = finv(M[c][c]); for (int j = 0; j < 8; j++) M[c][j] = md(M[c][j]*iv);
    for (int r = 0; r < 4; r++) if (r != c && M[r][c]) { int f = M[r][c]; for (int j = 0; j < 8; j++) M[r][j] = md(M[r][j] - f*M[c][j]); } }
  for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) R[i][j] = M[i][j+4]; return 1; }
/* Normierung: g mit g(a) = oo, g(b) = 0, g(c) = I.  Gibt fuer jede Gerade L die Matrix N (oder -1 fuer a). */
static int normalize(const line_t *ls, int n, int a, int b, int c, int *out) {
  int Qm[4][4], Qi[4][4];
  for (int i = 0; i < 4; i++) { Qm[i][0] = ls[b].v[i][0]; Qm[i][1] = ls[b].v[i][1]; Qm[i][2] = ls[a].v[i][0]; Qm[i][3] = ls[a].v[i][1]; }
  if (!inv4(Qm, Qi)) return 0;
  int X[2][2], Y[2][2];           /* Koordinaten von c in Basis [b a] */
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
    int um = mmul[xi][enc(U[0][0],U[0][1],U[1][0],U[1][1])], vm = mmul[yi][enc(V[0][0],V[0][1],V[1][0],V[1][1])];
    if (!mdet[um]) return 0;
    out[l] = mmul[vm][minv_[um]];
  }
  return 1;
}

/* PGL(2,p)-Vertreter */
static int nh; static int hs[MAXNM], hsi[MAXNM];
static void init_pgl2(void) { nh = 0;
  for (int m = 0; m < NM; m++) if (mdet[m]) { int a,b,c,d; dec(m,&a,&b,&c,&d); int f = a ? a : (b ? b : (c ? c : d)); if (f == 1) { hs[nh] = m; hsi[nh] = minv_[m]; nh++; } } }

static void sort_short(short *s, int n) { for (int i = 1; i < n; i++) for (int j = i; j > 0 && s[j-1] > s[j]; j--) { short t = s[j]; s[j] = s[j-1]; s[j-1] = t; } }

/* ---------------- Teil 1b: Klassifikation ---------------- */
#define MAXTYPES 64
static int ntypes = 0, trep[MAXTYPES]; static long tcount[MAXTYPES], taut[MAXTYPES]; static int tdes[MAXTYPES];
static int *tperm[MAXTYPES]; static int tnperm[MAXTYPES];   /* Permutationen der Q+1 Geraden (ohne Kern-Duplikate) */

static int is_field_set(const int *ms, int n) {  /* alle (nicht -1) in einem Koerper F_p[N] */
  int N = -1; for (int i = 0; i < n; i++) if (ms[i] >= 0) { int a,b,c,d; dec(ms[i],&a,&b,&c,&d); if (b || c || a != d) { N = ms[i]; break; } }
  if (N < 0) return 1;
  { int a,b,c,d; dec(N,&a,&b,&c,&d); int tr = md(a+d), de = mdet[N]; /* irreduzibel? */
    for (int x = 0; x < P; x++) if (md(x*x - tr*x + de) == 0) return 0; }
  for (int i = 0; i < n; i++) if (ms[i] >= 0 && mmul[ms[i]][N] != mmul[N][ms[i]]) return 0;
  return 1;
}
static void classify(void) {
  cls = malloc(sizeof(int)*nsp); for (int i = 0; i < nsp; i++) cls[i] = -1;
  int nl = Q+1; line_t ls[64]; int out[64]; short buf[64];
  for (int k = 0; k < nsp; k++) if (cls[k] < 0) {
    int t = ntypes++; trep[t] = k; tcount[t] = 0; taut[t] = 0;
    const short *s = sps + (size_t)k*Q;
    ls[0] = mkline(-1); for (int i = 0; i < Q; i++) ls[1+i] = mkline(s[i]);
    int l0 = 1, lI = -1; for (int i = 0; i < Q; i++) if (s[i] == IDM) lI = 1+i;   /* s[0] = 0 */
    int cap = 1024; tperm[t] = malloc(sizeof(int)*nl*cap); tnperm[t] = 0;
    { int ms[64]; for (int i = 0; i < Q; i++) ms[i] = s[i]; tdes[t] = is_field_set(ms, Q); }
    for (int a = 0; a < nl; a++) for (int b = 0; b < nl; b++) if (b != a) for (int c = 0; c < nl; c++) if (c != a && c != b) {
      if (!normalize(ls, nl, a, b, c, out)) { fprintf(stderr, "Normierung gescheitert\n"); exit(1); }
      for (int hi = 0; hi < nh; hi++) {
        int n = 0; for (int l = 0; l < nl; l++) if (l != a) buf[n++] = (short)mmul[mmul[hs[hi]][out[l]]][hsi[hi]];
        sort_short(buf, n);
        int id = hfind(buf); if (id < 0) { fprintf(stderr, "Bild nicht in Liste\n"); exit(1); }
        if (cls[id] < 0) { cls[id] = t; tcount[t]++; } else if (cls[id] != t) { fprintf(stderr, "Klassenkonflikt\n"); exit(1); }
        if (id == k) { taut[t]++;
          int perm[64]; perm[a] = 0;
          for (int l = 0; l < nl; l++) if (l != a) { int m = mmul[mmul[hs[hi]][out[l]]][hsi[hi]]; int j; for (j = 0; j < Q; j++) if (s[j] == m) break; perm[l] = 1+j; }
          if (tnperm[t] == cap) { cap *= 2; tperm[t] = realloc(tperm[t], sizeof(int)*nl*cap); }
          memcpy(tperm[t] + (size_t)tnperm[t]*nl, perm, sizeof(int)*nl); tnperm[t]++;
        }
      }
    }
    (void)l0; (void)lI;
  }
}

/* ---------------- Teil 2: Lifts zu q-Pseudo-Boegen in PG(5,p) ---------------- */
#define MAXV 32
static int nv;                    /* Zahl der Graphenvariablen (q-4) */
static int Am[MAXV+2], Bm[MAXV+2];/* Index 0: E1 (A=B=0), 1: Delta (A=B=I), 2..: Graphen */
static int assigned[MAXV+2];
static long nodes, nsol; static long solmax_print = 5; static int maxdepth; static long depthcnt[MAXV+2];
static long sols_alldes = 0, sols_somenondes = 0, sols_allnondes = 0;

/* Verifikation und Desargues-Test aller Projektionen eines Bogens K (Q Geraden in F^6). */
typedef struct { int v[6][2]; } l6_t;
static int rank_mod(int rows, int cols, int M[][12]) {
  int r = 0; for (int c = 0; c < cols && r < rows; c++) { int piv = -1; for (int i = r; i < rows; i++) if (md(M[i][c])) { piv = i; break; } if (piv < 0) continue;
    for (int j = 0; j < cols; j++) { int t = M[r][j]; M[r][j] = M[piv][j]; M[piv][j] = t; }
    int iv = finv(md(M[r][c])); for (int j = 0; j < cols; j++) M[r][j] = md(M[r][j]*iv);
    for (int i = 0; i < rows; i++) if (i != r && md(M[i][c])) { int f = md(M[i][c]); for (int j = 0; j < cols; j++) M[i][j] = md(M[i][j] - f*M[r][j]); } r++; }
  return r; }
static int check_arc(l6_t *K, int n) {   /* je drei Komponenten direkt */
  for (int i = 0; i < n; i++) for (int j = i+1; j < n; j++) for (int k = j+1; k < n; k++) {
    int M[6][12]; for (int r = 0; r < 6; r++) { M[r][0] = K[i].v[r][0]; M[r][1] = K[i].v[r][1]; M[r][2] = K[j].v[r][0]; M[r][3] = K[j].v[r][1]; M[r][4] = K[k].v[r][0]; M[r][5] = K[k].v[r][1]; }
    if (rank_mod(6, 6, M) != 6) return 0; }
  return 1; }
/* Projektion von K[u]: Quotient F^6/K[u] ~ F^4; Bilder als line_t; dann Desargues-Test */
static int proj_desarguesian(l6_t *K, int n, int u) {
  /* Basis von F^6: K[u] plus Ergaenzung; Quotientkoordinaten ueber Projektion */
  int B[6][6]; int cols = 0; int M[6][12];
  B[0][0] = 0; /* dummy */
  for (int r = 0; r < 6; r++) { B[r][0] = K[u].v[r][0]; B[r][1] = K[u].v[r][1]; } cols = 2;
  for (int e = 0; e < 6 && cols < 6; e++) { for (int r = 0; r < 6; r++) B[r][cols] = (r == e);
    for (int r = 0; r < 6; r++) for (int c = 0; c <= cols; c++) M[r][c] = B[r][c];
    if (rank_mod(6, cols+1, M) == cols+1) cols++; }
  /* Inverse von B */
  int A[6][12]; for (int r = 0; r < 6; r++) for (int c = 0; c < 12; c++) A[r][c] = c < 6 ? B[r][c] : (c-6 == r);
  for (int c = 0; c < 6; c++) { int piv = -1; for (int r = c; r < 6; r++) if (md(A[r][c])) { piv = r; break; }
    for (int j = 0; j < 12; j++) { int t = A[c][j]; A[c][j] = A[piv][j]; A[piv][j] = t; }
    int iv = finv(md(A[c][c])); for (int j = 0; j < 12; j++) A[c][j] = md(A[c][j]*iv);
    for (int r = 0; r < 6; r++) if (r != c && md(A[r][c])) { int f = md(A[r][c]); for (int j = 0; j < 12; j++) A[r][j] = md(A[r][j] - f*A[c][j]); } }
  line_t ls[64]; int m = 0;
  for (int l = 0; l < n; l++) if (l != u) {
    for (int j = 0; j < 2; j++) for (int i = 0; i < 4; i++) { int s = 0; for (int k = 0; k < 6; k++) s += A[2+i][6+k]*K[l].v[k][j]; ls[m].v[i][j] = md(s); }
    m++; }
  int out[64]; if (!normalize(ls, m, 0, 1, 2, out)) { fprintf(stderr, "Projektion keine Teilspreizung\n"); exit(1); }
  return is_field_set(out, m);
}

static void report_solution(void) {
  /* K aufbauen: E1, E2, E3, Delta, Graphen */
  l6_t K[64]; int n = 0;
  int z[6][2] = {{0}};
  memcpy(K[n].v, z, sizeof z); K[n].v[0][0] = 1; K[n].v[1][1] = 1; n++;          /* E1 */
  memcpy(K[n].v, z, sizeof z); K[n].v[2][0] = 1; K[n].v[3][1] = 1; n++;          /* E2 */
  memcpy(K[n].v, z, sizeof z); K[n].v[4][0] = 1; K[n].v[5][1] = 1; n++;          /* E3 */
  for (int t = 1; t < nv+2; t++) { int a,b,c,d,e,f,g,h; dec(Am[t],&a,&b,&c,&d); dec(Bm[t],&e,&f,&g,&h);
    int v[6][2] = {{1,0},{0,1},{a,b},{c,d},{e,f},{g,h}}; memcpy(K[n].v, v, sizeof v); n++; }
  if (n != Q) { fprintf(stderr, "Groesse\n"); exit(1); }
  if (!check_arc(K, n)) { fprintf(stderr, "Verifikation gescheitert\n"); exit(1); }
  int nd = 0; for (int u = 0; u < n; u++) nd += proj_desarguesian(K, n, u);
  if (nd == n) sols_alldes++; else if (nd == 0) sols_allnondes++; else sols_somenondes++;
  if (nd < n && solmax_print > 0) { solmax_print--;
    printf("    LOESUNG mit %d/%d desarguesschen Projektionen:", nd, n);
    for (int t = 2; t < nv+2; t++) printf(" %d:%d", Am[t], Bm[t]); printf("\n"); }
}

static bs_t dom[MAXV+2][MAXV+2];  /* dom[Tiefe][Variable] */
static void search(int depth) {
  nodes++; if (depth > maxdepth) maxdepth = depth; depthcnt[depth]++;
  if (depth == nv) { nsol++; report_solution(); return; }
  /* Variable mit kleinstem Bereich */
  int best = -1, bc = 1 << 30;
  for (int t = 2; t < nv+2; t++) if (!assigned[t]) { int c = popc(&dom[depth][t]); if (c < bc) { bc = c; best = t; } }
  if (bc == 0) return;
  for (int wi = 0; wi < W; wi++) { uint64_t x = dom[depth][best].w[wi];
    while (x) { int bit = __builtin_ctzll(x); x &= x-1; int B = wi*64 + bit;
      Bm[best] = B; assigned[best] = 1;
      int ok = 1;
      for (int t = 2; t < nv+2 && ok; t++) if (!assigned[t]) {
        bs_t d = dom[depth][t];
        /* E2: B_t - B_best singulaer verboten */
        for (int i = 0; i < W; i++) d.w[i] &= ~TR[B].w[i];
        /* Tripel (r, best, t) fuer alle zugewiesenen r (inkl. E1, Delta) */
        for (int r = 0; r < nv+2; r++) if (assigned[r] && r != best) {
          int X = msub[Am[best]][Am[r]];
          int M = madd[Bm[r]][ mmul[ mmul[ msub[B][Bm[r]] ][ minv_[X] ] ][ msub[Am[t]][Am[r]] ] ];
          for (int i = 0; i < W; i++) d.w[i] &= ~TR[M].w[i];
        }
        int c = 0; for (int i = 0; i < W; i++) c |= d.w[i] != 0; if (!c) ok = 0;
        dom[depth+1][t] = d;
      }
      if (ok) search(depth+1);
      assigned[best] = 0;
    } }
}

/* Lift-Suche fuer eine Teilspreizung: Matrizenliste (oo implizit = E2, 0 = E1, I = Delta, rest = Graphen) */
static void lift_search(const int *gm) {
  nv = Q-4;
  Am[0] = 0; Bm[0] = 0; Am[1] = IDM; Bm[1] = IDM; assigned[0] = assigned[1] = 1;
  for (int t = 0; t < nv; t++) { Am[2+t] = gm[t]; assigned[2+t] = 0; }
  for (int t = 2; t < nv+2; t++) { bs_t d; for (int i = 0; i < W; i++) d.w[i] = 0;
    for (int m = 0; m < NM; m++) d.w[m>>6] |= 1ULL << (m&63);
    for (int i = 0; i < W; i++) d.w[i] &= ~(TR[0].w[i] | TR[IDM].w[i] | TR[Am[t]].w[i]);
    dom[0][t] = d; }
  nodes = 0; nsol = 0; maxdepth = 0; for (int i = 0; i <= nv; i++) depthcnt[i] = 0;
  search(0);
}

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "Aufruf: spreads p [--teil N]\n"); return 1; }
  P = atoi(argv[1]); if (P != 3 && P != 5) { fprintf(stderr, "p in {3,5}\n"); return 1; }
  int teil = -1; int only[64]; int nonly = 0;
  for (int i = 2; i < argc; i++) { if (!strcmp(argv[i], "--teil") && i+1 < argc) teil = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--typ") && i+1 < argc) only[nonly++] = atoi(argv[++i]); }
  init_tables(); init_pgl2();
  printf("== p = %d, q = %d ==\n", P, Q);
  enum_spreads();
  printf("Kandidaten (M, M-I invertierbar): %d\n", ncand);
  printf("Spreizmengen mit 0, I (oo implizit): %d\n", nsp);
  hinit(); classify();
  int nl = Q+1; long tri = (long)nl*(nl-1)*(nl-2);
  long mass = 0;
  printf("Spreizungstypen von PG(3,%d): %d\n", P, ntypes);
  for (int t = 0; t < ntypes; t++) {
    mass += tcount[t];
    printf("  Typ %2d: |Aut in PGL(4,%d)| = %ld, normierte Mengen = %ld (Massenformel %ld*%d/|Aut| = %ld) %s\n",
      t, P, taut[t], tcount[t], tri, nh, tri*nh/taut[t], tdes[t] ? "desarguessch" : "");
    if (tri*nh % taut[t] || tri*nh/taut[t] != tcount[t]) { printf("MASSENFORMEL VERLETZT\n"); return 1; }
  }
  printf("Summe normierte Mengen = %ld (aufgezaehlt %d)\n", mass, nsp);
  /* Paarbahnen und Lift-Suche */
  long totalP = 0, totnodes = 0, totsol = 0; int gmaxdepth_nd = 0;
  for (int t = 0; t < ntypes; t++) {
    int np_ = tnperm[t]; int *pm = tperm[t];
    int orb[64][64]; for (int i = 0; i < nl; i++) for (int j = 0; j < nl; j++) orb[i][j] = -1;
    int norb = 0; int rep[2048][2];
    for (int i = 0; i < nl; i++) for (int j = i+1; j < nl; j++) if (orb[i][j] < 0) {
      rep[norb][0] = i; rep[norb][1] = j;
      /* Bahn per Abschluss */
      int stack[4096][2], sp = 0; stack[sp][0] = i; stack[sp][1] = j; sp++; orb[i][j] = orb[j][i] = norb;
      while (sp) { sp--; int x = stack[sp][0], y = stack[sp][1];
        for (int g = 0; g < np_; g++) { int u = pm[(size_t)g*nl + x], v = pm[(size_t)g*nl + y];
          if (orb[u][v] < 0) { orb[u][v] = orb[v][u] = norb; stack[sp][0] = u; stack[sp][1] = v; sp++; } } }
      norb++; }
    { int lo[64]; for (int i = 0; i < nl; i++) lo[i] = -1; int nlo = 0, sz[64];
      for (int i = 0; i < nl; i++) if (lo[i] < 0) { sz[nlo] = 0; int st[64], sp2 = 0; st[sp2++] = i; lo[i] = nlo;
        while (sp2) { int x = st[--sp2]; sz[nlo]++; for (int g = 0; g < np_; g++) { int u = pm[(size_t)g*nl + x]; if (lo[u] < 0) { lo[u] = nlo; st[sp2++] = u; } } } nlo++; }
      printf("Typ %2d: Bahnlaengen auf den %d Geraden:", t, nl); for (int i = 0; i < nlo; i++) printf(" %d", sz[i]); printf("\n"); }
    printf("Typ %2d: %d Bahnen auf Paaren fehlender Geraden\n", t, norb);
    const short *s = sps + (size_t)trep[t]*Q;
    line_t ls[64]; ls[0] = mkline(-1); for (int i = 0; i < Q; i++) ls[1+i] = mkline(s[i]);
    int lim = norb; if (teil >= 0 && !tdes[t] && teil < lim) lim = teil;
    if (nonly) { int in = 0; for (int i = 0; i < nonly; i++) in |= only[i] == t; if (!in) lim = 0; }
    for (int o = 0; o < lim; o++) {
      line_t pl[64]; int m = 0; for (int l = 0; l < nl; l++) if (l != rep[o][0] && l != rep[o][1]) pl[m++] = ls[l];
      int out[64]; if (!normalize(pl, m, 0, 1, 2, out)) { fprintf(stderr, "Normierung P\n"); return 1; }
      int gm[64]; for (int l = 3; l < m; l++) gm[l-3] = out[l];
      long s0 = sols_alldes, s1 = sols_somenondes, s2 = sols_allnondes;
      lift_search(gm);
      totalP++; totnodes += nodes; totsol += nsol;
      printf("  Typ %2d Paar (%2d,%2d): Knoten %ld, groesster Teillift %d/%d Graphen (%ld Mal), Lifts %ld (alle Proj. desarg.: %ld, gemischt: %ld, keine desarg.: %ld)\n",
        t, rep[o][0], rep[o][1], nodes, maxdepth, nv, depthcnt[maxdepth], nsol, sols_alldes - s0, sols_somenondes - s1, sols_allnondes - s2);
      if (maxdepth > gmaxdepth_nd && !tdes[t]) gmaxdepth_nd = maxdepth;
      fflush(stdout);
    }
    if (lim < norb) printf("  (Teilpruefung: %d von %d Paarbahnen)\n", lim, norb);
  }
  printf("Paarklassen gerechnet: %ld, Knoten gesamt: %ld, Lifts gesamt: %ld\n", totalP, totnodes, totsol);
  printf("Groesster Teillift ueber nichtdesarguesschen Paarklassen: %d von %d Graphen (Teilbogen aus %d Komponenten)\n", gmaxdepth_nd, Q-4, gmaxdepth_nd+4);
  printf("Lifts mit allen Projektionen desarguessch: %ld; gemischt: %ld; ohne desarguessche Projektion: %ld\n",
    sols_alldes, sols_somenondes, sols_allnondes);
  return 0;
}
