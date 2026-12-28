/* Obere MDS-Kante p = 11, Halbkreuzproblem: Rang 5 des aktiven Spanns.
 *
 * Raumerzeugung (Begruendung im Bericht MDS_OBERE_KANTE_P11_RANG5_OPUS.md, §3):
 *   Anker (X, y) = nichtorthogonales aktives Paar kleinster Bahnnummer k
 *   (der total isotrope Fall entfaellt fuer Rang 5, Witt-Index 4).
 *   Kandidaten z: (z orthogonal zu X oder Bahn(X,z) >= k) und dasselbe fuer y.
 *   Gruppen = Bilder modulo L = <X,y>.  Jede Gruppe traegt eine 550-Bit-Maske
 *   der Forderungen (D, m), D eine der 55 Normierungen, m einer der zehn
 *   Nichtpermutationspunkte von L: Differenzregel bzw. gewichtete Summe des
 *   Ankers an m in der Normierung D, erfuellt durch ein Kandidatenpaar der Gruppe.
 *   U/L ist eine projektive Ebene im Quotienten; ihre Gruppen muessen alle 550
 *   Forderungen decken.  Erzeugung: seltenste Forderung -> a, seltenste fehlende
 *   -> b (Gerade ab), seltenste dann noch fehlende -> c (Ebene abc).  Deckt
 *   schon die Gerade alles, wird c ueber die Breitenschranke bestimmt (>= 6
 *   Kandidaten in einer Klasse modulo <L,a,b>); deckt schon a alles, wird
 *   abgebrochen und gemeldet (tritt nicht auf).
 * Pruefung je Kandidatenraum: Fixpunkt aus iterierter Differenzregel, gewichteten
 * Summen (alle 55 D, t = 2..10), Summenregel (S), Grad >= 9; danach volle
 * Breite (alle Auswertungen, alle D) auf den Ueberlebenden.
 *
 * Aufruf:  rang5 run <rest> <modul>     alle Anker k mit k % modul == rest
 *          rang5 anker k1 k2 ...         einzelne Anker (mit Pruefung)
 *          rang5 schaetz k1 k2 ...       nur Erzeugung, keine Pruefung
 *          rang5 kontrolle k n seed      gepflanzte Positivkontrollen
 *          rang5 selbsttest              Formel- und Zerlegungskontrollen
 * Nur libc, C99 (gnu99).  Ausgabe auf stdout deterministisch, Zeiten auf stderr. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define P 11
#define NP 362880
#define ND 55
#define NR 550
#define NW 9
typedef uint64_t V;
static V ONES, HIGH;
static int inv[P], fact[11];
static int DA[ND], DB[ND];

static inline int fld(V x, int i) { return (int)((x >> (5 * i)) & 31); }
static inline V vadd(V x, V y) { V s = x + y, c = ((s + 5 * ONES) & HIGH) >> 4; return s - 11 * c; }
static inline V vmul(V x, int t) { V r = 0; t %= P; if (t < 0) t += P;
  for (; t; t >>= 1, x = vadd(x, x)) if (t & 1) r = vadd(r, x); return r; }
static inline V vsub(V x, V y) { return vadd(x, vmul(y, 10)); }
static inline int fnz(V x) { return __builtin_ctzll(x) / 5; }
static inline V vnorm(V x) { return x ? vmul(x, inv[fld(x, fnz(x))]) : 0; }
static inline int ev(V x, int d) { return (fld(x, DB[d]) - fld(x, DA[d]) + P) % P; }
static int dotp(V x, V y) { int s = 0; for (int i = 0; i < P; i++) s += fld(x, i) * fld(y, i); return s % P; }

/* ---------- Permutationen, Codes, Bahnen ---------- */
static V pv[NP];
static int orb[NP], rep[2000], nOrb, nonorth[2000];
static int code_of(V w) {
  int used = 0, c = 0;
  for (int i = 2; i < P; i++) { int v = fld(w, i), r = 0;
    for (int u = 2; u < v; u++) if (!(used >> u & 1)) r++;
    used |= 1 << v; c += r * fact[P - 1 - i]; }
  return c;
}
static V decode(int c) {
  int used = 0; V w = (V)1 << 5;
  for (int i = 2; i < P; i++) { int r = c / fact[P - 1 - i]; c %= fact[P - 1 - i];
    for (int v = 2; v < P; v++) if (!(used >> v & 1)) { if (r == 0) { used |= 1 << v; w |= (V)v << (5 * i); break; } r--; } }
  return w;
}
static V normal_arr(int *z) { int c = z[0]; for (int i = 0; i < P; i++) z[i] = (z[i] - c + P) % P;
  int s = inv[z[1]]; V w = 0; for (int i = 0; i < P; i++) w |= (V)(z[i] * s % P) << (5 * i); return w; }
/* Bahn des Paares (u, v) zweier normierter Permutationen: Bahn von v o u^{-1} */
static int rel(V u, V v) { V w = 0; for (int i = 0; i < P; i++) w |= (V)fld(v, i) << (5 * fld(u, i)); return orb[code_of(w)]; }
static int isperm(V x) { int seen = 0; for (int i = 0; i < P; i++) seen |= 1 << fld(x, i); return seen == 2047; }
static int *par;
static int find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void init_all(void) {
  for (int i = 0; i < P; i++) ONES |= (V)1 << (5 * i);
  HIGH = ONES << 4;
  for (int i = 1; i < P; i++) for (int j = 1; j < P; j++) if (i * j % P == 1) inv[i] = j;
  fact[0] = 1; for (int i = 1; i < 11; i++) fact[i] = fact[i - 1] * i;
  int d = 0; for (int a = 0; a < P; a++) for (int b = a + 1; b < P; b++) { DA[d] = a; DB[d] = b; d++; }
  par = malloc(sizeof(int) * NP);
  for (int c = 0; c < NP; c++) { pv[c] = decode(c); par[c] = c; if (code_of(pv[c]) != c) { puts("Code"); exit(1); } }
  int y[P], z[P];
  for (int c = 0; c < NP; c++) {
    for (int i = 0; i < P; i++) y[i] = fld(pv[c], i);
    for (int g = 0; g < 3; g++) {
      for (int i = 0; i < P; i++) { if (g == 0) z[i] = y[(i + 1) % P]; else if (g == 1) z[i] = y[2 * i % P]; else z[y[i]] = i; }
      int a = find(c), b = find(code_of(normal_arr(z)));
      if (a != b) { if (a < b) par[b] = a; else par[a] = b; }
    }
  }
  nOrb = 0;
  for (int c = 0; c < NP; c++) if (find(c) == c) { rep[nOrb] = c; orb[c] = nOrb++; }
  for (int c = 0; c < NP; c++) orb[c] = orb[find(c)];
  for (int k = 0; k < nOrb; k++) nonorth[k] = dotp(pv[0], pv[rep[k]]) != 0;
  free(par);
}

/* ---------- Hashtabellen ---------- */
typedef struct { V *k; int *v; size_t n; } HT;   /* Schluessel != 0 */
static void ht_init(HT *h, size_t n) { h->n = n; h->k = calloc(n, 8); h->v = malloc(n * sizeof(int)); }
static void ht_free(HT *h) { free(h->k); free(h->v); }
static inline size_t ht_slot(const HT *h, V key) { size_t i = (size_t)((key * 0x9E3779B97F4A7C15ULL) >> 23) & (h->n - 1);
  while (h->k[i] && h->k[i] != key) i = (i + 1) & (h->n - 1); return i; }
static inline int ht_get(const HT *h, V key) { size_t i = ht_slot(h, key); return h->k[i] ? h->v[i] : -1; }
static inline void ht_put(HT *h, V key, int v) { size_t i = ht_slot(h, key); h->k[i] = key; h->v[i] = v; }
static void ht_clear(HT *h) { memset(h->k, 0, h->n * 8); }
/* Menge von Unterraumschluesseln (bis zu 3 Zeilen) */
typedef struct { V r[3]; } SK;
typedef struct { SK *k; char *u; size_t n, cnt; } SS;
static void ss_init(SS *s, size_t n) { s->n = n; s->cnt = 0; s->k = malloc(n * sizeof(SK)); s->u = calloc(n, 1); }
static void ss_free(SS *s) { free(s->k); free(s->u); }
static int ss_add(SS *s, SK key) {     /* 1 = neu */
  if (2 * s->cnt >= s->n) { SS t; ss_init(&t, 2 * s->n); for (size_t i = 0; i < s->n; i++) if (s->u[i]) ss_add(&t, s->k[i]); ss_free(s); *s = t; }
  V h = key.r[0] * 0x9E3779B97F4A7C15ULL ^ key.r[1] * 0xC2B2AE3D27D4EB4FULL ^ key.r[2] * 0x165667B19E3779F9ULL;
  size_t i = (size_t)(h >> 20) & (s->n - 1);
  while (s->u[i]) { if (!memcmp(&s->k[i], &key, sizeof key)) return 0; i = (i + 1) & (s->n - 1); }
  s->u[i] = 1; s->k[i] = key; s->cnt++; return 1;
}
/* reduzierte Stufenform von n <= 3 Vektoren; liefert Rang */
static int rref(V *r, int n) {
  int m = 0;
  for (int i = 0; i < n; i++) {
    V x = r[i];
    for (int j = 0; j < m; j++) { int c = fld(x, fnz(r[j])); if (c) x = vsub(x, vmul(r[j], c)); }
    if (!x) continue;
    x = vnorm(x); int pv0 = fnz(x);
    for (int j = 0; j < m; j++) { int c = fld(r[j], pv0); if (c) r[j] = vsub(r[j], vmul(x, c)); }
    r[m++] = x;
  }
  for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) if (fnz(r[j]) < fnz(r[i])) { V t = r[i]; r[i] = r[j]; r[j] = t; }
  return m;
}
static SK skey(V a, V b, V c, int n) { V r[3] = { a, b, c }; SK k = { { 0, 0, 0 } }; int m = rref(r, n); for (int i = 0; i < m; i++) k.r[i] = r[i]; return k; }

/* ---------- Ankerdaten ---------- */
static V X, Y, E1, E2; static int p2, c2, K;
static char cand[NP];
static V qk[NP]; static int8_t qa[NP], qr[NP], qs[NP];
static int grp[NP], gnext[NP];
static int nG; static V *gkey; static int *ghead, *gsize, *gcand;
static HT gh;                 /* alle Gruppen */
static int nM; static int *mgrp; static uint64_t (*mmask)[NW]; static HT mh;   /* maskierte Gruppen */
static int *pool[NR], npool[NR];
static uint64_t REQ[NW];
static int xi[ND], eta[ND];
static int pair_ok(V u, V v) { return dotp(u, v) == 0 || rel(u, v) >= K; }

static void anchor_setup(int k) {
  K = k; X = pv[0]; Y = pv[rep[k]];
  V h = vsub(Y, X); p2 = fnz(h); c2 = fld(h, p2); E2 = vmul(h, inv[c2]);
  E1 = vsub(X, vmul(E2, fld(X, p2)));
  for (int d = 0; d < ND; d++) { xi[d] = ev(X, d); eta[d] = ev(Y, d); }
  ht_clear(&gh); nG = 0;
  for (int c = 0; c < NP; c++) {
    V z = pv[c];
    cand[c] = (c != 0 && c != rep[k] && (dotp(X, z) == 0 || orb[c] >= k) && (dotp(Y, z) == 0 || rel(Y, z) >= k));
    if (c == 0 || c == rep[k]) { grp[c] = -1; continue; }
    V w = vsub(vsub(z, vmul(E1, fld(z, 1))), vmul(E2, fld(z, p2)));
    if (!w) { puts("Permutation in L"); exit(1); }
    int al = fld(w, fnz(w)); V q = vmul(w, inv[al]);
    int ga = (fld(z, p2) - fld(z, 1) * fld(X, p2) % P + 2 * P) % P * inv[c2] % P, be = (fld(z, 1) - ga + P) % P;
    qk[c] = q; qa[c] = al; qr[c] = be * inv[al] % P; qs[c] = ga * inv[al] % P;
    int g = ht_get(&gh, q);
    if (g < 0) { g = nG++; gkey[g] = q; ghead[g] = -1; gsize[g] = 0; gcand[g] = 0; ht_put(&gh, q, g); }
    grp[c] = g; gnext[c] = ghead[g]; ghead[g] = c; gsize[g]++; gcand[g] += cand[c];
  }
}
/* Forderungsmaske eines Kandidatenpaares (i, j) derselben Gruppe */
static int pair_mask(int ci, int cj, int g, uint64_t *m) {
  int r1 = qr[ci], s1 = qs[ci], r2 = qr[cj], s2 = qs[cj];
  if (r1 == r2 || s1 == s2) return 0;
  int t = (s1 - s2 + P) * inv[(r1 - r2 + P) % P] % P;
  V q = gkey[g]; int any = 0;
  for (int d = 0; d < ND; d++) {
    int de = (ev(q, d) + r2 * xi[d] + s2 * eta[d]) % P;
    if (de == eta[d] * (s2 - s1 + P) % P || de == xi[d] * (r2 - r1 + P) % P) {
      int b = d * 10 + t - 1; m[b >> 6] |= 1ULL << (b & 63); any = 1; }
  }
  return any;
}
static void build_masks(void) {
  nM = 0; ht_clear(&mh);
  for (int g = 0; g < nG; g++) {
    if (gcand[g] < 2) continue;
    uint64_t m[NW] = { 0 }; int any = 0;
    for (int i = ghead[g]; i >= 0; i = gnext[i]) if (cand[i])
      for (int j = gnext[i]; j >= 0; j = gnext[j]) if (cand[j] && pair_ok(pv[i], pv[j]))
        any |= pair_mask(i, j, g, m);
    if (!any) continue;
    mgrp[nM] = g; memcpy(mmask[nM], m, sizeof m); ht_put(&mh, gkey[g], nM); nM++;
  }
  for (int r = 0; r < NR; r++) npool[r] = 0;
  for (int i = 0; i < nM; i++) for (int r = 0; r < NR; r++) if (mmask[i][r >> 6] >> (r & 63) & 1) npool[r]++;
  for (int r = 0; r < NR; r++) { pool[r] = realloc(pool[r], sizeof(int) * (npool[r] + 1)); npool[r] = 0; }
  for (int i = 0; i < nM; i++) for (int r = 0; r < NR; r++) if (mmask[i][r >> 6] >> (r & 63) & 1) pool[r][npool[r]++] = i;
}
static int covers(const uint64_t *u) { for (int w = 0; w < NW; w++) if ((u[w] & REQ[w]) != REQ[w]) return 0; return 1; }
static int rarest(const uint64_t *u) {
  int best = -1;
  for (int r = 0; r < NR; r++) if ((REQ[r >> 6] >> (r & 63) & 1) && !(u[r >> 6] >> (r & 63) & 1))
    if (best < 0 || npool[r] < npool[best]) best = r;
  return best;
}
static inline void orm(uint64_t *u, V x) { int i = ht_get(&mh, vnorm(x)); if (i >= 0) for (int w = 0; w < NW; w++) u[w] |= mmask[i][w]; }

/* ---------- Pruefung eines Kandidatenraums ---------- */
typedef struct { long long spaces, small, rank, core, fix, breadth, surv; } Stat;
static Stat st;
static int verbose_surv = 1;
static int UR = 5;   /* Rang des gesuchten Raums (5; 4 fuer die Gegenprobe) */
static V Ubasis[5]; static int Upiv[5];
static int coords(V x, int *co) { for (int i = 0; i < UR; i++) co[i] = fld(x, Upiv[i]); V w = 0;
  for (int i = 0; i < UR; i++) w = vadd(w, vmul(Ubasis[i], co[i])); return w == x; }
/* volle Breite: fuer jedes D und jede Auswertung phi (nicht Vielfaches von D)
   nimmt phi(z/z(D)) auf der Menge S mindestens 7 Werte an */
static int full_breadth(int *S, int n) {
  static int co[512][5];
  for (int i = 0; i < n; i++) if (!coords(pv[S[i]], co[i])) { puts("Koordinaten"); exit(1); }
  for (int d = 0; d < ND; d++) {
    int dv[5] = { 0 }; for (int i = 0; i < UR; i++) dv[i] = ev(Ubasis[i], d);
    int m = 0; while (!dv[m]) m++;
    static int nz[512][5];
    for (int i = 0; i < n; i++) { int s = inv[ev(pv[S[i]], d)]; for (int j = 0; j < UR; j++) nz[i][j] = co[i][j] * s % P; }
    int phi[5], lim = UR == 5 ? 161051 : 14641;
    for (int code = 1; code < lim; code++) {
      int c = code; for (int j = 0; j < UR; j++) { phi[j] = c % P; c /= P; }
      if (phi[m]) continue;
      int f = 0; while (!phi[f]) f++;
      if (phi[f] != 1) continue;
      int seen = 0;
      for (int i = 0; i < n && __builtin_popcount(seen) < 7; i++) {
        int v = 0; for (int j = 0; j < UR; j++) v += phi[j] * nz[i][j];
        seen |= 1 << (v % P);
      }
      if (__builtin_popcount(seen) < 7) return 0;
    }
  }
  return 1;
}
/* Zaehltabelle mit Zeitstempel (kein Leeren noetig) */
typedef struct { V *k; int *v; unsigned *s; unsigned cur; size_t n; } TH;
static TH th;
static void th_init(TH *h, size_t n) { h->n = n; h->k = malloc(n * 8); h->v = malloc(n * sizeof(int)); h->s = calloc(n, sizeof(unsigned)); h->cur = 1; }
static inline void th_clear(TH *h) { h->cur++; }
static inline size_t th_slot(const TH *h, V key) { size_t i = (size_t)((key * 0x9E3779B97F4A7C15ULL) >> 23) & (h->n - 1);
  while (h->s[i] == h->cur && h->k[i] != key) i = (i + 1) & (h->n - 1); return i; }
static inline int th_get(const TH *h, V key) { size_t i = th_slot(h, key); return h->s[i] == h->cur ? h->v[i] : -1; }
static inline void th_put(TH *h, V key, int v) { size_t i = th_slot(h, key); h->k[i] = key; h->v[i] = v; h->s[i] = h->cur; }
static int rule_d = 1, rule_s = 1, rule_S = 1, rule_k = 1;   /* Regelauswahl fuer Einzelanalysen */
static int last_pairs;
static int test_space(int *Pl, int nP) {
  st.spaces++;
  printf("  RAUM %d", K); for (int i = 0; i < nP; i++) printf(" %d", Pl[i]); printf("\n");
  static int Vx[512]; int n = 0;
  for (int i = 0; i < nP; i++) if (Pl[i] == 0 || Pl[i] == rep[K] || cand[Pl[i]]) Vx[n++] = Pl[i];
  if (n > 512 || nP > 4096) { puts("zu gross"); exit(1); }
  if (n < 10) { st.small++; return 0; }
  /* Rang der Kandidaten = UR */
  { V r[5]; int m = 0;
    for (int i = 0; i < n && m < UR; i++) { V x = pv[Vx[i]];
      for (int j = 0; j < m; j++) { int c = fld(x, Upiv[j]); if (c) x = vsub(x, vmul(r[j], c)); }
      if (!x) continue; x = vnorm(x); int pp = fnz(x);
      for (int j = 0; j < m; j++) { int c = fld(r[j], pp); if (c) r[j] = vsub(r[j], vmul(x, c)); }
      Upiv[m] = pp; r[m++] = x; }
    if (m < UR) { st.rank++; return 0; }
    for (int i = 0; i < UR; i++) Ubasis[i] = r[i];
  }
  static char alive[512][512]; static int deg[512]; static char vivo[512];
  int iX = -1, iY = -1;
  for (int i = 0; i < n; i++) { if (Vx[i] == 0) iX = i; if (Vx[i] == rep[K]) iY = i; vivo[i] = 1; }
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) alive[i][j] = alive[j][i] = (char)pair_ok(pv[Vx[i]], pv[Vx[j]]);
  /* projektive Permutationsmenge von U (alle, nicht nur Kandidaten) */
  static V Pn[4096]; for (int i = 0; i < nP; i++) Pn[i] = pv[Pl[i]];
  static V Z[512], PZ[4096]; static V img[512 * 512 * 2]; static int cnt[1 << 18];
  int changed = 1;
  while (changed) {
    changed = 0;
    for (int d = 0; d < ND; d++) {
      int a = DA[d];
      for (int i = 0; i < n; i++) { V z = pv[Vx[i]]; z = vsub(z, vmul(ONES, fld(z, a))); Z[i] = vmul(z, inv[ev(pv[Vx[i]], d)]); }
      for (int i = 0; i < nP; i++) { V z = Pn[i]; z = vsub(z, vmul(ONES, fld(z, a))); PZ[i] = vmul(z, inv[ev(Pn[i], d)]); }
      for (int t = 1; t < P; t++) {
        if ((t == 1 && !rule_d) || (t > 1 && !rule_s)) continue;
        th_clear(&th);
        for (int i = 0; i < nP; i++) th_put(&th, PZ[i] | (1ULL << 60), 1);   /* Marke: in P */
        int nk = 0, ni = 0;
        for (int i = 0; i < n; i++) if (vivo[i]) for (int j = i + 1; j < n; j++) if (alive[i][j])
          for (int o = 0; o < 2; o++) {
            V x = o ? Z[j] : Z[i], yv = o ? Z[i] : Z[j];
            V w = t == 1 ? vsub(x, yv) : vadd(vmul(x, 1 - t + P), vmul(yv, t));
            img[ni++] = w;
            int c = th_get(&th, w); if (c < 0) { c = nk++; if (nk >= (1 << 18)) { puts("nk"); exit(1); } cnt[c] = 0; th_put(&th, w, c); }
            cnt[c]++;
          }
        int need = (t == 1) ? 2 : ((2 * t) % P == 1 ? 3 : 2);
        ni = 0;
        for (int i = 0; i < n; i++) if (vivo[i]) for (int j = i + 1; j < n; j++) if (alive[i][j]) {
          int bad = 0;
          for (int o = 0; o < 2; o++) {
            V w = img[ni++];
            if (t > 1 && th_get(&th, w | (1ULL << 60)) >= 0) continue;
            if (cnt[th_get(&th, w)] < need) bad = 1;
          }
          if (bad) { alive[i][j] = alive[j][i] = 0; changed = 1; }
        }
      }
    }
    /* (S) bis zum Fixpunkt */
    for (; rule_S;) {
      th_clear(&th);
      for (int i = 0; i < nP; i++) th_put(&th, Pn[i] | (1ULL << 60), 1);
      int nk = 0, kill = 0;
      for (int pass = 0; pass < 2; pass++)
        for (int i = 0; i < n; i++) if (vivo[i]) for (int j = i + 1; j < n; j++) if (alive[i][j]) {
          int dead = 0;
          for (int t = 1; t < P; t++) {
            V w = vnorm(vadd(pv[Vx[i]], vmul(pv[Vx[j]], t)));
            if (th_get(&th, w | (1ULL << 60)) >= 0) continue;
            int c = th_get(&th, w);
            if (pass == 0) { if (c < 0) { c = nk++; cnt[c] = 0; th_put(&th, w, c); } cnt[c]++; }
            else if (cnt[c] == 1) dead = 1;
          }
          if (pass == 1 && dead) { alive[i][j] = alive[j][i] = 0; kill = 1; }
        }
      if (!kill) break;
      changed = 1;
    }
    /* Grad >= 9 (|A| >= 10, A ist Clique) */
    /* Korrektur nach Gegenlese Dot (Nachtrag 312, A.4): Gradberechnung UND Loeschung nur bei rule_k */
    if (rule_k) {
      for (int i = 0; i < n; i++) { deg[i] = 0; if (vivo[i]) for (int j = 0; j < n; j++) if (j != i && vivo[j] && alive[i][j]) deg[i]++; }
      for (int i = 0; i < n; i++) if (vivo[i] && deg[i] < 9) { vivo[i] = 0; changed = 1;
        for (int j = 0; j < n; j++) alive[i][j] = alive[j][i] = 0; }
    }
    if (!vivo[iX] || !vivo[iY] || !alive[iX][iY]) { st.fix++; return 0; }
  }
  last_pairs = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) last_pairs += alive[i][j];
  if (!(rule_d && rule_s && rule_S && rule_k)) { printf("  Regeln %s%s%s%s: Restpaare %d\n", rule_d ? "D" : "", rule_s ? "G" : "", rule_S ? "S" : "", rule_k ? "K" : "", last_pairs); return 0; }
  static int S[512]; int ns = 0;
  for (int i = 0; i < n; i++) if (vivo[i]) S[ns++] = Vx[i];
  if (ns < 10) { st.core++; return 0; }
  { V r[5]; int m = 0;     /* Rang der Ueberlebenden */
    for (int i = 0; i < ns && m < UR; i++) { V x = pv[S[i]];
      for (int j = 0; j < m; j++) { int c = fld(x, fnz(r[j])); if (c) x = vsub(x, vmul(r[j], c)); }
      if (x) { x = vnorm(x); for (int j = 0; j < m; j++) { int c = fld(r[j], fnz(x)); if (c) r[j] = vsub(r[j], vmul(x, c)); } r[m++] = x; } }
    if (m < UR) { st.core++; return 0; } }
  if (!full_breadth(S, ns)) { st.breadth++; return 0; }
  st.surv++;
  if (verbose_surv) {
    printf("  UEBERLEBENDER Anker %d: |P| = %d, Kandidaten %d, Ueberlebende %d:", K, nP, n, ns);
    for (int i = 0; i < ns; i++) printf(" %llu", (unsigned long long)pv[S[i]]);
    printf("\n");
  }
  return 1;
}

/* ---------- Suche ---------- */
typedef struct { long long lines, planes, linefull, afull, cplanes, ufull; } SStat;
static SStat ss;
static int no_test = 0, est6 = 0; static long long sum6;
static SS seenL, seenP;
static SK planted; static int planted_hit;
static int in_planted(V x) {   /* liegt x im Spann der gepflanzten Zeilen? */
  for (int j = 0; j < 3; j++) if (planted.r[j]) { int cc = fld(x, fnz(planted.r[j])); if (cc) x = vsub(x, vmul(planted.r[j], cc)); }
  return x == 0;
}
static int collect_and_test(V a, V b, V c) {
  /* alle Permutationen von U = <X, y, a, b, c> */
  static int Pl[4096]; int nP = 0;
  Pl[nP++] = 0; Pl[nP++] = rep[K];
  V pts[133]; int np = 0;
  for (int t = 0; t < P; t++) pts[np++] = vadd(a, vmul(b, t));
  pts[np++] = b;
  for (int s = 0; s < P; s++) for (int t = 0; t < P; t++) pts[np++] = vadd(c, vadd(vmul(a, s), vmul(b, t)));
  for (int i = 0; i < np; i++) { int g = ht_get(&gh, vnorm(pts[i])); if (g < 0) continue;
    for (int l = ghead[g]; l >= 0; l = gnext[l]) { if (nP >= 4096) { puts("nP"); exit(1); } Pl[nP++] = l; } }
  if (no_test) return 0;
  return test_space(Pl, nP);
}
static void collect4(V a, V b) {
  static int Pl[4096]; int nP = 0;
  Pl[nP++] = 0; Pl[nP++] = rep[K];
  for (int t = 0; t <= P; t++) { V x = t < P ? vadd(a, vmul(b, t)) : b; int g = ht_get(&gh, vnorm(x)); if (g < 0) continue;
    for (int l = ghead[g]; l >= 0; l = gnext[l]) Pl[nP++] = l; }
  if (!no_test) test_space(Pl, nP);
}
static void plane_found(V a, V b, V c) {
  SK k = skey(a, b, c, 3);
  if (!memcmp(&k, &planted, sizeof k)) planted_hit = 1;
  if (!ss_add(&seenP, k)) return;
  ss.cplanes++;
  collect_and_test(a, b, c);
}
/* Gerade ab deckt alles: c aus Klassen modulo <L,a,b> mit >= 6 Kandidaten */
static long long lf_tests;
static void line_full(V a, V b) {
  V r[2] = { a, b }; rref(r, 2);
  if (planted.r[0]) { /* Kontrolle: Gerade in der gepflanzten Ebene? */
    V q[3] = { planted.r[0], planted.r[1], planted.r[2] };
    V x = r[0], y2 = r[1]; int in = 1;
    for (int u = 0; u < 2; u++) { V z = u ? y2 : x; for (int j = 0; j < 3; j++) { int cc = fld(z, fnz(q[j])); if (cc) z = vsub(z, vmul(q[j], cc)); } if (z) in = 0; }
    if (in) planted_hit = 2;
    return;
  }
  if (no_test) return;
  HT eh; ht_init(&eh, 1 << 20); int *ecnt = calloc(NP, sizeof(int)); int ne = 0;
  for (int c = 1; c < NP; c++) { if (!cand[c]) continue;
    V z = qk[c]; for (int j = 0; j < 2; j++) { int cc = fld(z, fnz(r[j])); if (cc) z = vsub(z, vmul(r[j], cc)); }
    if (!z) continue;
    z = vnorm(z); int e = ht_get(&eh, z); if (e < 0) { e = ne++; ht_put(&eh, z, e); }
    if (++ecnt[e] == 6) { lf_tests++; plane_found(a, b, qk[c]); }
  }
  ht_free(&eh); free(ecnt);
}
static void search(void) {
  memset(&ss, 0, sizeof ss);
  uint64_t zero[NW] = { 0 };
  int r0 = rarest(zero);
  if (r0 < 0 || npool[r0] == 0) return;
  for (int ia = 0; ia < npool[r0]; ia++) {
    int ai = pool[r0][ia]; V a = gkey[mgrp[ai]];
    if (covers(mmask[ai])) {
      ss.afull++;
      if (planted.r[0]) { if (in_planted(a)) planted_hit = 3; continue; }
      printf("  Maske einer Gruppe voll (Anker %d) -- nicht behandelt\n", K); exit(2); }
    int r1 = rarest(mmask[ai]);
    for (int ib = 0; ib < npool[r1]; ib++) {
      int bi = pool[r1][ib]; V b = gkey[mgrp[bi]];
      if (!ss_add(&seenL, skey(a, b, 0, 2))) continue;
      ss.lines++;
      uint64_t u[NW]; memcpy(u, mmask[ai], sizeof u);
      for (int t = 1; t < P; t++) orm(u, vadd(a, vmul(b, t)));
      orm(u, b);
      if (covers(u)) { ss.linefull++; line_full(a, b); continue; }
      int r2 = rarest(u);
      V span[121]; for (int s = 0; s < P; s++) for (int t = 0; t < P; t++) span[s * P + t] = vadd(vmul(a, s), vmul(b, t));
      for (int ic = 0; ic < npool[r2]; ic++) {
        V c = gkey[mgrp[pool[r2][ic]]];
        uint64_t w[NW]; memcpy(w, u, sizeof w);
        for (int i = 0; i < 121; i++) orm(w, vadd(c, span[i]));
        ss.planes++;
        if (covers(w)) plane_found(a, b, c);
        else if (est6 && (ss.planes & 63) == 0) { int r3 = rarest(w); sum6 += 64LL * npool[r3]; }
      }
    }
  }
}

/* Gegenprobe Rang 4: U/L ist eine Gerade ab, deren Gruppen alle Forderungen decken */
static void search4(void) {
  memset(&ss, 0, sizeof ss);
  uint64_t zero[NW] = { 0 };
  int r0 = rarest(zero);
  if (r0 < 0 || npool[r0] == 0) return;
  for (int ia = 0; ia < npool[r0]; ia++) {
    int ai = pool[r0][ia]; V a = gkey[mgrp[ai]];
    if (covers(mmask[ai])) {   /* b ueber Breite: >= 6 Kandidaten in einer Klasse modulo <L,a> */
      ss.afull++;
      if (planted.r[0]) { if (in_planted(a)) planted_hit = 3; continue; }
      HT eh; ht_init(&eh, 1 << 20); int *ecnt = calloc(NP, sizeof(int)); int ne = 0; int pa = fnz(a);
      for (int c = 1; c < NP; c++) { if (!cand[c]) continue;
        V z = qk[c]; int cc = fld(z, pa); if (cc) z = vsub(z, vmul(a, cc)); if (!z) continue;
        z = vnorm(z); int e = ht_get(&eh, z); if (e < 0) { e = ne++; ht_put(&eh, z, e); }
        if (++ecnt[e] == 6) { if (ss_add(&seenP, skey(a, qk[c], 0, 2))) { ss.cplanes++; collect4(a, qk[c]); } } }
      ht_free(&eh); free(ecnt); continue;
    }
    int r1 = rarest(mmask[ai]);
    for (int ib = 0; ib < npool[r1]; ib++) {
      V b = gkey[mgrp[pool[r1][ib]]];
      uint64_t u[NW]; memcpy(u, mmask[ai], sizeof u);
      for (int t = 1; t < P; t++) orm(u, vadd(a, vmul(b, t)));
      orm(u, b); ss.lines++;
      if (covers(u) && planted.r[0]) { SK kk = skey(a, b, 0, 2); if (!memcmp(&kk, &planted, sizeof kk)) planted_hit = 1; continue; }
      if (covers(u) && ss_add(&seenP, skey(a, b, 0, 2))) { ss.cplanes++; collect4(a, b); }
    }
  }
}

/* ---------- Ablauf ---------- */
static void alloc_all(void) {
  gkey = malloc(sizeof(V) * NP); ghead = malloc(sizeof(int) * NP); gsize = malloc(sizeof(int) * NP); gcand = malloc(sizeof(int) * NP);
  mgrp = malloc(sizeof(int) * NP); mmask = malloc(sizeof(*mmask) * NP);
  ht_init(&gh, 1 << 20); ht_init(&mh, 1 << 20); th_init(&th, 1 << 20);
}
static void set_req_all(void) { memset(REQ, 0, sizeof REQ); for (int r = 0; r < NR; r++) REQ[r >> 6] |= 1ULL << (r & 63); }
static void run_anchor(int k) {
  clock_t t0 = clock();
  anchor_setup(k); build_masks();
  int nc = 0; for (int c = 0; c < NP; c++) nc += cand[c];
  set_req_all();
  uint64_t zero[NW] = { 0 }; int r0 = rarest(zero);
  int minp = npool[r0], maxp = 0; long long sump = 0;
  for (int r = 0; r < NR; r++) { if (npool[r] > maxp) maxp = npool[r]; sump += npool[r]; }
  ss_init(&seenL, 1 << 12); ss_init(&seenP, 1 << 10);
  Stat st0 = st; lf_tests = 0;
  if (UR == 5) search(); else search4();
  printf("Anker %4d: Kandidaten %6d, Gruppen %6d, maskiert %6d, Pool min/mittel/max %d/%lld/%d, Geraden %lld, Ebenen %lld,"
         " Gruppen voll %lld, Geraden voll %lld (Klassen>=6: %lld), Kandidatenraeume %lld | klein %lld, Rang<R %lld, Fixpunkt %lld, Kern %lld, Breite %lld, UEBERLEBEND %lld\n",
         k, nc, nG, nM, minp, sump / NR, maxp, ss.lines, ss.planes, ss.afull, ss.linefull, lf_tests, ss.cplanes,
         st.small - st0.small, st.rank - st0.rank, st.fix - st0.fix, st.core - st0.core, st.breadth - st0.breadth, st.surv - st0.surv);
  fflush(stdout);
  fprintf(stderr, "Anker %d: %.2f s\n", k, (double)(clock() - t0) / CLOCKS_PER_SEC);
  ss_free(&seenL); ss_free(&seenP);
}

/* Selbsttest: Zerlegung z = alpha q + beta X + gamma y; Forderungsformel gegen direkte Rechnung */
static V dnorm(V z, int d) { z = vsub(z, vmul(ONES, fld(z, DA[d]))); return vmul(z, inv[ev(z, d)]); }
static V proj0(V x) { return vnorm(vsub(x, vmul(ONES, fld(x, 0)))); }
static void selftest(void) {
  srand(20261227);
  long long checked = 0, agree = 0, sat = 0;
  for (int rep_i = 0; rep_i < 40; rep_i++) {
    int k; do k = 1 + rand() % (nOrb - 1); while (!nonorth[k]);
    anchor_setup(k);
    for (int c = 1; c < NP; c++) { if (c == rep[k]) continue;
      int g = grp[c]; V back = vadd(vmul(gkey[g], qa[c]), vadd(vmul(X, (qr[c] * qa[c]) % P), vmul(Y, (qs[c] * qa[c]) % P)));
      if (back != pv[c]) { printf("Zerlegung falsch bei %d\n", c); exit(1); } }
    /* Paare aus Gruppen mit >= 2 Elementen */
    int done = 0;
    for (int g = 0; g < nG && done < 300; g++) if (gsize[g] >= 2) {
      int i = ghead[g], j = gnext[i];
      uint64_t m[NW] = { 0 }; pair_mask(i, j, g, m);
      for (int d = 0; d < ND; d++) {
        V u = dnorm(pv[i], d), v = dnorm(pv[j], d), Xd = dnorm(X, d), Yd = dnorm(Y, d);
        uint64_t direct[NW] = { 0 };
        /* Differenz */
        V df = vsub(Xd, Yd);
        if (vsub(u, v) == df || vsub(v, u) == df) {
          for (int t = 1; t < P; t++) if (vnorm(vadd(X, vmul(Y, t))) == proj0(df)) { int b = d * 10 + t - 1; direct[b >> 6] |= 1ULL << (b & 63); } }
        for (int sg = 2; sg < P; sg++) {
          V w = vadd(vmul(Xd, 1 - sg + P), vmul(Yd, sg));
          if (vadd(vmul(u, 1 - sg + P), vmul(v, sg)) == w || vadd(vmul(v, 1 - sg + P), vmul(u, sg)) == w)
            for (int t = 1; t < P; t++) if (vnorm(vadd(X, vmul(Y, t))) == proj0(w)) { int b = d * 10 + t - 1; direct[b >> 6] |= 1ULL << (b & 63); }
        }
        int ok = 1;
        for (int t = 0; t < 10; t++) { int b = d * 10 + t; if (((m[b >> 6] >> (b & 63)) & 1) != ((direct[b >> 6] >> (b & 63)) & 1)) ok = 0;
          sat += (direct[b >> 6] >> (b & 63)) & 1; }
        checked++; agree += ok;
        if (!ok && getenv("DBG") && checked < 2000000) { static int shown = 0; if (shown++ < 8) {
          printf("d=%d (%d,%d) r1 s1 r2 s2 = %d %d %d %d xi %d eta %d phi %d formel:", d, DA[d], DB[d], qr[i], qs[i], qr[j], qs[j], xi[d], eta[d], ev(gkey[g], d));
          for (int t = 0; t < 10; t++) { int b = d * 10 + t; if ((m[b >> 6] >> (b & 63)) & 1) printf(" %d", t + 1); }
          printf(" direkt:"); for (int t = 0; t < 10; t++) { int b = d * 10 + t; if ((direct[b >> 6] >> (b & 63)) & 1) printf(" %d", t + 1); }
          printf(" y="); for (int q = 0; q < P; q++) printf("%d,", fld(Y, q));
          printf(" u="); for (int q = 0; q < P; q++) printf("%d,", fld(pv[i], q));
          printf(" v="); for (int q = 0; q < P; q++) printf("%d,", fld(pv[j], q));
          printf("\n"); } }
      }
      done++;
    }
  }
  printf("Selbsttest Zerlegung: 40 Anker, alle Permutationen zerlegt\n");
  printf("Selbsttest Forderungsformel: %lld (Paar, D) verglichen, %lld gleich, %lld erfuellte Forderungen\n", checked, agree, sat);
}
/* gepflanzte Kontrolle: Forderungsmenge = Vereinigung der Masken einer zufaelligen Ebene */
static int ctl_variant = 0;   /* 0: Forderungen = Vereinigung ueber die Ebene; 1: nur ueber die Gerade AB; 2: nur Maske von A */
static void control(int k, int n, int seed) {
  srand(seed);
  anchor_setup(k); build_masks();
  int found = 0, viaLine = 0, viaA = 0, tried = 0;
  no_test = 1;
  for (int it = 0; it < n; it++) {
    int a = rand() % nM, b = rand() % nM, c = rand() % nM;
    V A = gkey[mgrp[a]], B = gkey[mgrp[b]], C = gkey[mgrp[c]];
    SK key = skey(A, B, C, UR - 2); if (!key.r[UR - 3]) { it--; continue; }
    uint64_t u[NW] = { 0 };
    V r[3] = { key.r[0], key.r[1], key.r[2] };
    if (ctl_variant == 0) {
      for (int x = 0; x < P; x++) for (int y = 0; y < P; y++) for (int z = 0; z < (UR == 5 ? P : 1); z++) if (x || y || z)
        orm(u, vadd(vmul(r[0], x), vadd(vmul(r[1], y), vmul(r[2], z))));
    } else if (ctl_variant == 1) {
      for (int t = 0; t < P; t++) orm(u, vadd(A, vmul(B, t)));
      orm(u, B);
    } else memcpy(u, mmask[a], sizeof u);
    memcpy(REQ, u, sizeof u);
    planted = key; planted_hit = 0; tried++;
    ss_init(&seenL, 1 << 12); ss_init(&seenP, 1 << 10);
    if (UR == 5) search(); else search4();
    ss_free(&seenL); ss_free(&seenP);
    if (planted_hit == 1) found++; else if (planted_hit == 2) viaLine++; else if (planted_hit == 3) viaA++;
    else { printf("Kontrolle: gepflanzte Ebene NICHT gefunden (Anker %d, Versuch %d)\n", k, it); }
  }
  memset(&planted, 0, sizeof planted); no_test = 0;
  printf("Kontrolle Rang %d, Anker %d: %d gepflanzte Raeume, %d direkt gefunden, %d ueber volle Gerade, %d ueber volle Gruppe (Zweig Breite), %d verfehlt\n",
         UR, k, tried, found, viaLine, viaA, tried - found - viaLine - viaA);
}

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "Aufruf siehe Kopf\n"); return 1; }
  init_all(); alloc_all();
  int nn = 0; for (int k = 1; k < nOrb; k++) nn += nonorth[k];
  printf("Paarbahnen %d, nichtorthogonal %d\n", nOrb - 1, nn);
  if (!strcmp(argv[1], "selbsttest")) { selftest(); return 0; }
  if (!strcmp(argv[1], "kontrolle")) { control(atoi(argv[2]), atoi(argv[3]), atoi(argv[4])); return 0; }
  if (!strcmp(argv[1], "kontrolle_gerade")) { ctl_variant = 1; control(atoi(argv[2]), atoi(argv[3]), atoi(argv[4])); return 0; }
  if (!strcmp(argv[1], "kontrolle_gruppe")) { ctl_variant = 2; control(atoi(argv[2]), atoi(argv[3]), atoi(argv[4])); return 0; }
  if (!strcmp(argv[1], "kontrolle4_gruppe")) { UR = 4; ctl_variant = 2; control(atoi(argv[2]), atoi(argv[3]), atoi(argv[4])); return 0; }
  if (!strcmp(argv[1], "kontrolle4")) { UR = 4; control(atoi(argv[2]), atoi(argv[3]), atoi(argv[4])); return 0; }
  if (!strcmp(argv[1], "schaetz")) no_test = 1;
  if (getenv("REGELN")) { const char *r = getenv("REGELN"); rule_d = !!strchr(r, 'D'); rule_s = !!strchr(r, 'G'); rule_S = !!strchr(r, 'S'); rule_k = !!strchr(r, 'K'); }
  if (!strcmp(argv[1], "stichprobe")) {   /* jede step-te nichtorthogonale Bahn, nur Erzeugung; Hochrechnung auf stderr */
    int step = atoi(argv[2]), idx = 0; double tot = 0; long long cp = 0, pl = 0; no_test = 1; est6 = 1;
    for (int k = 1; k < nOrb; k++) if (nonorth[k]) { if (idx++ % step) continue;
      clock_t t0 = clock(); run_anchor(k); tot += (double)(clock() - t0) / CLOCKS_PER_SEC; cp += ss.cplanes; pl += ss.planes; }
    fprintf(stderr, "Stichprobe jede %d-te Bahn: %.1f s, Ebenenpruefungen %lld, Kandidatenraeume %lld; Hochrechnung %.0f CPU-s, %lld Ebenenpruefungen, %lld Kandidatenraeume;"
            " Rang-6-Fortsetzung (Raeume <a,b,c,d>, Stichprobe 1/64): %.3g\n",
            step, tot, pl, cp, tot * step, pl * step, cp * step, (double)sum6 * step);
    return 0; }
  if (!strcmp(argv[1], "rang4")) { UR = 4; for (int k = 1; k < nOrb; k++) if (nonorth[k]) run_anchor(k);
    printf("Summe Rang 4: Raeume %lld, klein %lld, Rang<4 %lld, Fixpunkt %lld, Kern %lld, Breite %lld, UEBERLEBEND %lld\n",
           st.spaces, st.small, st.rank, st.fix, st.core, st.breadth, st.surv); return 0; }
  if (!strcmp(argv[1], "run")) {
    int rest = atoi(argv[2]), mod = atoi(argv[3]);
    for (int k = 1; k < nOrb; k++) if (nonorth[k] && k % mod == rest) run_anchor(k);
  } else for (int i = 2; i < argc; i++) { int k = atoi(argv[i]); if (!nonorth[k]) { printf("Bahn %d orthogonal\n", k); continue; } run_anchor(k); }
  printf("Summe: Raeume %lld, klein %lld, Rang<R %lld, Fixpunkt %lld, Kern %lld, Breite %lld, UEBERLEBEND %lld\n",
         st.spaces, st.small, st.rank, st.fix, st.core, st.breadth, st.surv);
  return 0;
}
