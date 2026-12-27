/* Gegenlese Astra §4.2: unabhaengige Raumerzeugung fuer einzelne
   nichtorthogonale Ankerpaare (X = id, y = Bahnvertreter k), p = 11.
   Anders als rank.cpp: keine Streichung kleinerer Bahnnummern, kein
   Bloomfilter, exakte Linienabdeckung statt Vorfilter, eigene Quotientenkoordinaten.  Tests: Breite (alle 55 D,
   alle v = e_j - e_k), danach gemeinsamer Fixpunkt aus Differenzregel,
   gewichteten Summen (alle 55 D, t = 2..10) und (S).  C99, nur libc. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define P 11
typedef struct { int8_t v[P]; } Vec;
static int inv[P], fact[11];
static int nPts; static Vec *pts;
static uint64_t enc(const Vec *x) { uint64_t e = 0; for (int i = 0; i < P; i++) e = e * P + x->v[i]; return e; }
static void decode(int c, int *y) {
  int used[P] = { 0 }; y[0] = 0; y[1] = 1;
  for (int i = 2; i < P; i++) { int r = c / fact[P - 1 - i]; c %= fact[P - 1 - i];
    for (int v = 2; v < P; v++) if (!used[v]) { if (r == 0) { y[i] = v; used[v] = 1; break; } r--; } }
}
static int code(const int *y) {
  int used[P] = { 0 }, c = 0;
  for (int i = 2; i < P; i++) { int r = 0; for (int v = 2; v < y[i]; v++) if (!used[v]) r++; used[y[i]] = 1; c += r * fact[P - 1 - i]; }
  return c;
}
static void normal(int *z) { int c = z[0]; for (int i = 0; i < P; i++) z[i] = (z[i] - c + P) % P;
  int s = inv[z[1]]; for (int i = 0; i < P; i++) z[i] = z[i] * s % P; }
static int *par;
static int find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void unite(int a, int b) { a = find(a); b = find(b); if (a != b) { if (a < b) par[b] = a; else par[a] = b; } }
/* ---- Hashtabelle uint64 -> int, Leeren per Zeitstempel ---- */
typedef struct { uint64_t *k; int *v; unsigned *st; unsigned cur; size_t n; } HT;
static void ht_init(HT *h, size_t n) { h->n = n; h->k = malloc(n * 8); h->v = malloc(n * sizeof(int));
  h->st = calloc(n, sizeof(unsigned)); h->cur = 1; }
static void ht_clear(HT *h) { h->cur++; }
static void ht_free(HT *h) { free(h->k); free(h->v); free(h->st); }
static size_t ht_slot(HT *h, uint64_t key) {
  size_t i = ((key * 0x9E3779B97F4A7C15ULL) >> 20) % h->n;
  while (h->st[i] == h->cur && h->k[i] != key) i = (i + 1) % h->n;
  return i;
}
static int ht_get(HT *h, uint64_t key) { size_t i = ht_slot(h, key); return h->st[i] == h->cur ? h->v[i] : -1; }
static void ht_put(HT *h, uint64_t key, int val) { size_t i = ht_slot(h, key); h->k[i] = key; h->v[i] = val; h->st[i] = h->cur; }
/* ---- Quotient modulo L = <X, y> ---- */
static Vec X, Y, Hh; static int qpos;
static int first_nz(const Vec *x) { for (int i = 0; i < P; i++) if (x->v[i]) return i; return -1; }
static void vnorm(Vec *x) { int f = first_nz(x); if (f < 0) return; int s = inv[x->v[f]]; for (int i = 0; i < P; i++) x->v[i] = x->v[i] * s % P; }
static Vec reduceL(const Vec *z) { /* eliminiert Position 1 mit X, Position qpos mit h */
  Vec w = *z; int c = w.v[1];
  for (int i = 0; i < P; i++) w.v[i] = (w.v[i] - c * X.v[i] + 11 * P) % P;
  c = w.v[qpos];
  for (int i = 0; i < P; i++) w.v[i] = (w.v[i] - c * Hh.v[i] + 11 * P) % P;
  return w;
}
/* Gruppen */
static int nGroups; static Vec *gkey; static int *gmask, *ghead, *gnext; static int *gR, *gS;
static HT gh;
/* ---- Tests ---- */
static long long cand, passBreadth, passAll;
static uint64_t fps[4096]; static int nfps;
static int breadth(Vec *L, int n) {
  for (int a = 0; a < P; a++) for (int b = a + 1; b < P; b++)
    for (int j = 0; j < P; j++) for (int k = 0; k < P; k++) if (j != k) {
      int mask = 0;
      for (int i = 0; i < n; i++) mask |= 1 << ((L[i].v[j] - L[i].v[k] + P) * inv[(L[i].v[b] - L[i].v[a] + P) % P] % P);
      if ((mask & (mask - 1)) && __builtin_popcount(mask) < (P + 3) / 2) return 0;
    }
  return 1;
}
static HT th;
static int fixpoint(Vec *L, int n) {
  /* alive[i][j] fuer i<j */
  static char alive[64][64]; static Vec Z[64]; static int cnt[1 << 16];
  if (n > 64) { puts("n>64"); exit(1); }
  memset(alive, 0, sizeof alive);
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) alive[i][j] = 1;
  /* Menge P projektiv fuer (S) */
  int changed = 1;
  while (changed) {
    changed = 0;
    for (int a = 0; a < P; a++) for (int b = a + 1; b < P; b++) {
      for (int i = 0; i < n; i++) { int s = inv[(L[i].v[b] - L[i].v[a] + P) % P];
        for (int t = 0; t < P; t++) Z[i].v[t] = ((L[i].v[t] - L[i].v[a] + P) * s) % P; }
      ht_clear(&th);
      for (int i = 0; i < n; i++) ht_put(&th, enc(&Z[i]), 1000000);
      for (int t = 1; t < P; t++) {   /* t = 1: Differenzregel (Kennung), sonst gewichtete Summe */
        /* zaehlen */
        int nk = 0;
        HT *h = &th;
        /* separate Zaehltabelle: Schluessel mit Kennung t im obersten Byte */
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (alive[i][j]) {
          for (int o = 0; o < 2; o++) {
            Vec w; const Vec *x = o ? &Z[j] : &Z[i], *y = o ? &Z[i] : &Z[j];
            for (int q = 0; q < P; q++) w.v[q] = t == 1 ? (x->v[q] - y->v[q] + P) % P : ((1 - t + P) * x->v[q] + t * y->v[q]) % P;
            uint64_t k = enc(&w) | ((uint64_t)t << 56);
            int c = ht_get(h, k); if (c < 0) { c = nk++; if (nk >= (1 << 16)) { puts("nk"); exit(1); } cnt[c] = 0; ht_put(h, k, c); }
            cnt[c]++;
          }
        }
        int need = (t == 1) ? 2 : ((2 * t) % P == 1 ? 3 : 2);
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (alive[i][j]) {
          for (int o = 0; o < 2; o++) {
            Vec w; const Vec *x = o ? &Z[j] : &Z[i], *y = o ? &Z[i] : &Z[j];
            for (int q = 0; q < P; q++) w.v[q] = t == 1 ? (x->v[q] - y->v[q] + P) % P : ((1 - t + P) * x->v[q] + t * y->v[q]) % P;
            if (t > 1 && ht_get(h, enc(&w)) == 1000000) continue;    /* in P: erlaubt */
            int c = ht_get(h, enc(&w) | ((uint64_t)t << 56));
            if (cnt[c] < need) { alive[i][j] = 0; changed = 1; break; }
          }
        }
        /* Zaehlschluessel entfernen: Tabelle fuer naechstes t neu aufbauen */
        ht_clear(&th);
        for (int i = 0; i < n; i++) ht_put(&th, enc(&Z[i]), 1000000);
      }
    }
    /* (S): Punkte auf Paargeraden ausserhalb P brauchen ein zweites Paar */
    for (;;) {
      ht_clear(&th);
      for (int i = 0; i < n; i++) for (int s = 1; s < P; s++) { Vec w; for (int q = 0; q < P; q++) w.v[q] = L[i].v[q] * s % P; ht_put(&th, enc(&w), 1000000); }
      static int cS[1 << 16]; int nk = 0; int kill = 0;
      for (int pass = 0; pass < 2; pass++)
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (alive[i][j]) {
          int dead = 0;
          for (int t = 1; t < P; t++) {
            Vec w; for (int q = 0; q < P; q++) w.v[q] = (L[i].v[q] + t * L[j].v[q]) % P; vnorm(&w);
            uint64_t k = enc(&w); int c = ht_get(&th, k);
            if (c == 1000000) continue;
            if (pass == 0) { if (c < 0) { c = nk++; cS[c] = 0; ht_put(&th, k, c); } cS[c]++; }
            else if (cS[c] == 1) dead = 1;
          }
          if (pass == 1 && dead) { alive[i][j] = 0; kill = 1; changed = 1; }
        }
      if (!kill) break;
    }
    if (!alive[0][1]) return 0;
  }
  int deg[64] = { 0 }, total = 0;
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (alive[i][j]) { deg[i]++; deg[j]++; }
  for (int i = 0; i < n; i++) if (deg[i] >= 9) total++;
  return alive[0][1] && total >= 10 && deg[0] >= 9 && deg[1] >= 9;
}
static void test_line(int a, int b, int full) {
  static Vec L[400]; int n = 0;
  L[n++] = X; L[n++] = Y;
  int seen[12], ns = 0;
  for (int t = -1; t < P; t++) {      /* t=-1: b selbst, t=0..10: a + t b */
    Vec w;
    for (int q = 0; q < P; q++) w.v[q] = t < 0 ? gkey[b].v[q] : (gkey[a].v[q] + t * gkey[b].v[q]) % P;
    vnorm(&w);
    int g = ht_get(&gh, enc(&w));
    if (g < 0) continue;
    seen[ns++] = g;
    for (int l = ghead[g]; l >= 0; l = gnext[l]) { if (n >= 400) { puts("n"); exit(1); } L[n++] = pts[l]; }
  }
  int cover = 0; for (int i = 0; i < ns; i++) cover |= gmask[seen[i]];
  if (!full && cover != 1023) return;
  if (n < 10) return;
  /* Duplikate: Linie nur beim kleinsten Paar (min1,min2) maskierter Gruppen zaehlen */
  cand++;
  if (n > 64) { cand--; printf("  Linie mit %d Punkten > 64 uebersprungen (FEHLER)\n", n); exit(1); }
  if (!breadth(L, n)) return;
  passBreadth++;
  if (n >= 40) {          /* Fingerabdruck (reihenfolgeunabhaengig) fuer den Abgleich mit rank.cpp */
    uint64_t fp = 0; for (int i = 0; i < n; i++) fp ^= enc(&L[i]) * 0x9E3779B97F4A7C15ULL;
    for (int i = 0; i < nfps; i++) if (fps[i] == fp) return;   /* Mehrfachbesuch */
    if (nfps < 4096) fps[nfps++] = fp;
    printf("  Breite besteht: %d Richtungen, Fingerabdruck %016llx\n", n, (unsigned long long)fp);
  }
  if (fixpoint(L, n)) { passAll++; printf("  UEBERLEBENDER Raum, %d Richtungen\n", n); }
}
int main(int argc, char **argv) {
  for (int i = 1; i < P; i++) for (int j = 1; j < P; j++) if (i * j % P == 1) inv[i] = j;
  fact[0] = 1; for (int i = 1; i < 11; i++) fact[i] = fact[i - 1] * i;
  nPts = fact[9]; pts = malloc(sizeof(Vec) * nPts); par = malloc(sizeof(int) * nPts);
  int y[P], z[P];
  for (int c = 0; c < nPts; c++) { par[c] = c; decode(c, y); for (int i = 0; i < P; i++) pts[c].v[i] = y[i]; }
  for (int c = 0; c < nPts; c++) { decode(c, y);
    for (int g = 0; g < 3; g++) { for (int i = 0; i < P; i++) { if (g == 0) z[i] = y[(i + 1) % P]; else if (g == 1) z[i] = y[2 * i % P]; else z[y[i]] = i; }
      normal(z); unite(c, code(z)); } }
  int *orbitNo = malloc(sizeof(int) * nPts), nOrb = 0, *rep = malloc(sizeof(int) * nPts);
  for (int c = 0; c < nPts; c++) if (find(c) == c) { orbitNo[c] = nOrb; rep[nOrb++] = c; }
  ht_init(&gh, 1 << 20); ht_init(&th, 1 << 17);
  gkey = malloc(sizeof(Vec) * nPts); gmask = malloc(sizeof(int) * nPts); ghead = malloc(sizeof(int) * nPts);
  gnext = malloc(sizeof(int) * nPts); gR = malloc(sizeof(int) * nPts); gS = malloc(sizeof(int) * nPts);
  for (int i = 0; i < P; i++) X.v[i] = i;
  for (int ai = 1; ai < argc; ai++) {
    int k;
    if (argv[ai][0] == 'p') {   /* p<Permutation als 11 Ziffern-Liste, Komma-getrennt> */
      int yy[P]; char *s = argv[ai] + 1; for (int i = 0; i < P; i++) { yy[i] = strtol(s, &s, 10); if (*s == ',') s++; }
      k = orbitNo[find(code(yy))];
    } else k = atoi(argv[ai]);
    decode(rep[k], y); for (int i = 0; i < P; i++) Y.v[i] = y[i];
    int d = 0; for (int i = 0; i < P; i++) d += i * y[i];
    if (d % P == 0) { printf("Bahn %d ist orthogonal, uebersprungen\n", k); continue; }
    for (int i = 0; i < P; i++) Hh.v[i] = (Y.v[i] - X.v[i] + P) % P;
    vnorm(&Hh); qpos = first_nz(&Hh);
    ht_clear(&gh); nGroups = 0;
    for (int c = 0; c < nPts; c++) {
      if (c == 0 || c == rep[k]) continue;
      Vec w = reduceL(&pts[c]);
      int f = first_nz(&w); if (f < 0) { puts("Permutation in L"); return 1; }
      int alpha = w.v[f]; vnorm(&w);
      /* z - alpha q = beta X + gamma y; Pos. 1: beta + gamma; Pos. qpos: beta X + gamma Y */
      Vec rest; for (int q = 0; q < P; q++) rest.v[q] = (pts[c].v[q] - alpha * w.v[q] + 11 * P) % P;
      int r1 = rest.v[1], r2 = rest.v[qpos];
      /* beta + gamma = r1, beta*X[qpos] + gamma*Y[qpos] = r2 */
      int det = (Y.v[qpos] - X.v[qpos] + P) % P;
      int gamma = (r2 - r1 * X.v[qpos] % P + 2 * P) % P * inv[det] % P, beta = (r1 - gamma + P) % P;
      for (int q = 0; q < P; q++) if (rest.v[q] != (beta * X.v[q] + gamma * Y.v[q]) % P) { puts("Zerlegung falsch"); return 1; }
      int rr = beta * inv[alpha] % P, ss = gamma * inv[alpha] % P;
      uint64_t key = enc(&w); int g = ht_get(&gh, key);
      if (g < 0) { g = nGroups++; gkey[g] = w; gmask[g] = 0; ghead[g] = -1; ht_put(&gh, key, g); }
      for (int l = ghead[g]; l >= 0; l = gnext[l])
        if (rr != gR[l] && ss != gS[l]) {
          int t = (ss - gS[l] + P) * inv[(rr - gR[l] + P) % P] % P;
          gmask[g] |= 1 << (t - 1);
        }
      gR[c] = rr; gS[c] = ss; gnext[c] = ghead[g]; ghead[g] = c;
    }
    int nMasked = 0, *masked = malloc(sizeof(int) * nGroups), nFull = 0;
    int *poolv[10], npool[10] = { 0 };
    for (int j = 0; j < 10; j++) poolv[j] = malloc(sizeof(int) * nGroups);
    for (int g = 0; g < nGroups; g++) if (gmask[g]) { masked[nMasked++] = g; if (gmask[g] == 1023) nFull++;
      for (int j = 0; j < 10; j++) if (gmask[g] >> j & 1) poolv[j][npool[j]++] = g; }
    int best = 0; for (int j = 1; j < 10; j++) if (npool[j] < npool[best]) best = j;
    int *pool = poolv[best], nPool = npool[best];
    cand = passBreadth = passAll = 0; nfps = 0;
    HT lines; ht_init(&lines, 1 << 24);
    long long joins = 0;
    for (int ia = 0; ia < nPool; ia++) {
      int a = pool[ia];
      int second = -1;      /* fehlendes Bit mit kleinstem Pool; die wahre Linie enthaelt eine Gruppe daraus */
      for (int j = 0; j < 10; j++) if (!(gmask[a] >> j & 1) && (second < 0 || npool[j] < npool[second])) second = j;
      for (int ib = 0; second >= 0 && ib < npool[second]; ib++) {
        int b = poolv[second][ib]; if (b == a) continue;
        /* kanonische Linienkennung: zwei kleinste maskierte Gruppen auf der Linie */
        int m1 = 1 << 30, m2 = 1 << 30;
        for (int t = -1; t < P; t++) { Vec w;
          for (int q = 0; q < P; q++) w.v[q] = t < 0 ? gkey[b].v[q] : (gkey[a].v[q] + t * gkey[b].v[q]) % P;
          vnorm(&w); int g = ht_get(&gh, enc(&w));
          if (g >= 0 && gmask[g]) { if (g < m1) { m2 = m1; m1 = g; } else if (g < m2 && g != m1) m2 = g; } }
        uint64_t lk = (uint64_t)m1 * nPts + m2;
        if (ht_get(&lines, lk) >= 0) continue;
        ht_put(&lines, lk, 1); joins++;
        test_line(a, b, 0);
      }
      if (gmask[a] == 1023) {   /* volle Maske: Erweiterung modulo <L,a> mit >= 6 Richtungen */
        HT ext; ht_init(&ext, 1 << 20);
        int *cntE = calloc(nPts, sizeof(int)); int ne = 0;
        int pa = first_nz(&gkey[a]);
        for (int c = 1; c < nPts; c++) {
          if (c == rep[k]) continue;
          Vec w = reduceL(&pts[c]); vnorm(&w);
          if (enc(&w) == enc(&gkey[a])) continue;
          int cc = w.v[pa]; for (int q = 0; q < P; q++) w.v[q] = (w.v[q] - cc * gkey[a].v[q] + 11 * P) % P;
          vnorm(&w);
          int e = ht_get(&ext, enc(&w)); if (e < 0) { e = ne++; ht_put(&ext, enc(&w), e); }
          if (++cntE[e] == 6) { Vec bb = reduceL(&pts[c]); vnorm(&bb);
            int g = ht_get(&gh, enc(&bb)); test_line(a, g, 1); joins++; }
        }
        free(cntE); ht_free(&ext);
      }
    }
    printf("Bahn %d (y =", k); for (int i = 0; i < P; i++) printf(" %d", Y.v[i]);
    printf("): Gruppen %d, maskiert %d, kleinster Pool %d, voll %d, Linien %lld, Kandidaten>=10 %lld, Breite besteht %lld, Fixpunkt besteht %lld\n",
           nGroups, nMasked, nPool, nFull, joins, cand, passBreadth, passAll);
    fflush(stdout);
    free(masked); for (int j = 0; j < 10; j++) free(poolv[j]); ht_free(&lines);
  }
  return 0;
}
