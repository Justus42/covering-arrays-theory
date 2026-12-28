/* Obere MDS-Kante p = 11, Halbkreuzproblem: Rang 6 des aktiven Spanns ueber Dreierrahmen.
 *
 * Erzeugung (Begruendung im Bericht MDS_OBERE_KANTE_P11_RANG6_OPUS.md, §3):
 *   Anker (X, y) = nichtorthogonales aktives Paar kleinster Bahnnummer k (wie Rang 5).
 *   Stufe 1: Unter den 550 Forderungen (D, m) des Ankers sei r0 die mit den wenigsten
 *     erfuellenden Kandidatenpaaren.  Ein tatsaechlich aktives Paar (u, v) erfuellt r0;
 *     die Schleife laeuft ueber ALLE Kandidatenpaare, die r0 erfuellen (nicht ueber Gruppen).
 *   Stufe 2 (Rahmen): pi = <X, y, u> enthaelt v; X, y, u, v sind ein Viereck in der Ebene pi.
 *     Jedes nichtorthogonale Rahmenpaar (a, b) stellt seine 550 Forderungen; das erfuellende
 *     Paar liegt entweder ganz in pi (dann intern geprueft) oder ganz ausserhalb, beide Punkte
 *     in derselben Gruppe modulo pi.  Gruppen = Bilder in P(W/pi) = PG(5,11); Maske bis 3300 Bit.
 *   Stufe 3: U/pi ist bei Rang 6 eine Ebene, bei Rang 5 eine Gerade im Quotienten.  Suche wie
 *     bei Rang 5: seltenste Forderung -> a, seltenste fehlende -> b, (Rang 6:) seltenste dann
 *     fehlende -> c.  Deckt eine Hyperebene <pi, ...> von U schon alles, wird der letzte Punkt
 *     ueber die Breitenschranke (>= 6 Kandidaten einer Klasse) bestimmt.
 *   Pruefung wie Rang 5 (D, G, S, Grad >= 9), zusaetzlich muessen alle sechs Rahmenpaare
 *     ueberleben; danach Rang und volle Breite.
 *
 * Aufruf:  rang6 run <rest> <modul> [R]   alle Anker k mit Index % modul == rest (R = 6 oder 5)
 *          rang6 anker R k1 k2 ...         einzelne Anker
 *          rang6 schaetz R k1 k2 ...       nur Erzeugung
 *          rang6 stichprobe R step         jede step-te nichtorthogonale Bahn, nur Erzeugung
 *          rang6 kontrolle R k n seed [v]  gepflanzte Positivkontrollen (v: 0 Ebene/Gerade, 1 Hyperebene, 2 Gruppe)
 *          rang6 selbsttest                Zerlegung modulo pi, Rahmenformel gegen direkte Rechnung
 *          rang6 raum R k u v              Rahmen (u, v) (Permutationscodes) einzeln, mit Pruefung
 * Nur libc, C99 (gnu99).  Ausgabe auf stdout deterministisch, Zeiten auf stderr. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define P 11
#define NP 362880
#define ND 55
#define NR1 550
#define NFP 6
#define NR (NFP * NR1)
#define NW ((NR + 63) / 64)
typedef uint64_t V;
static V ONES, HIGH;
static int inv[P], fact[11];
static uint8_t MUL[P][P];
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
static inline int md(int x) { x %= P; return x < 0 ? x + P : x; }

/* ---------- Permutationen, Codes, Bahnen (wie rang5.c) ---------- */
static V pv[NP];
static int8_t EV[NP][ND];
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
static int rel(V u, V v) { V w = 0; for (int i = 0; i < P; i++) w |= (V)fld(v, i) << (5 * fld(u, i)); return orb[code_of(w)]; }
static int *par;
static int find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void init_all(void) {
  for (int i = 0; i < P; i++) ONES |= (V)1 << (5 * i);
  HIGH = ONES << 4;
  for (int i = 1; i < P; i++) for (int j = 1; j < P; j++) if (i * j % P == 1) inv[i] = j;
  for (int i = 0; i < P; i++) for (int j = 0; j < P; j++) MUL[i][j] = (uint8_t)(i * j % P);
  fact[0] = 1; for (int i = 1; i < 11; i++) fact[i] = fact[i - 1] * i;
  int d = 0; for (int a = 0; a < P; a++) for (int b = a + 1; b < P; b++) { DA[d] = a; DB[d] = b; d++; }
  par = malloc(sizeof(int) * NP);
  for (int c = 0; c < NP; c++) { pv[c] = decode(c); par[c] = c; if (code_of(pv[c]) != c) { puts("Code"); exit(1); }
    for (int e = 0; e < ND; e++) EV[c][e] = (int8_t)ev(pv[c], e); }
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
/* Menge von Unterraumschluesseln (bis zu 6 Zeilen) */
typedef struct { V r[6]; } SK;
typedef struct { SK *k; char *u; size_t n, cnt; } SS;
static void ss_init(SS *s, size_t n) { s->n = n; s->cnt = 0; s->k = malloc(n * sizeof(SK)); s->u = calloc(n, 1); }
static void ss_free(SS *s) { free(s->k); free(s->u); }
static int ss_add(SS *s, SK key) {     /* 1 = neu */
  if (2 * s->cnt >= s->n) { SS t; ss_init(&t, 2 * s->n); for (size_t i = 0; i < s->n; i++) if (s->u[i]) ss_add(&t, s->k[i]); ss_free(s); *s = t; }
  V h = 0; for (int j = 0; j < 6; j++) h = (h ^ key.r[j]) * 0x9E3779B97F4A7C15ULL + (V)j;
  size_t i = (size_t)(h >> 20) & (s->n - 1);
  while (s->u[i]) { if (!memcmp(&s->k[i], &key, sizeof key)) return 0; i = (i + 1) & (s->n - 1); }
  s->u[i] = 1; s->k[i] = key; s->cnt++; return 1;
}
/* reduzierte Stufenform von n <= 6 Vektoren; liefert Rang */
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
static SK skeyv(const V *v, int n) { V r[6]; SK k; memset(&k, 0, sizeof k); for (int i = 0; i < n; i++) r[i] = v[i];
  int m = rref(r, n); for (int i = 0; i < m; i++) k.r[i] = r[i]; return k; }

/* ---------- Ankerdaten (wie rang5.c) ---------- */
static V X, Y, E1, E2; static int p2, c2, K;
static char cand[NP];
static V qk[NP]; static int8_t qa[NP], qr[NP], qs[NP];
static int grp[NP], gnext[NP];
static int nG; static V *gkey; static int *ghead, *gsize, *gcand;
static HT gh;
static int xi[ND], eta[ND];
static int pair_ok(V u, V v) { return dotp(u, v) == 0 || rel(u, v) >= K; }
static int pair_okc(int i, int j) { return pair_ok(pv[i], pv[j]); }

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
/* Forderungsmaske (550 Bit) eines Kandidatenpaares derselben Gruppe modulo L (Formel aus Rang 5, Lemma F b) */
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
/* Stufe 1: seltenste Ankerforderung nach Paaren; Liste der erfuellenden Kandidatenpaare */
static int npr, *pri, *prj, R0, npair_r0;
static long long n_anchor_pairs;
static void anchor_pairs(void) {
  static int cnt[NR1];
  memset(cnt, 0, sizeof cnt); n_anchor_pairs = 0;
  for (int pass = 0; pass < 2; pass++) {
    if (pass == 1) { R0 = 0; for (int r = 1; r < NR1; r++) if (cnt[r] < cnt[R0]) R0 = r; npair_r0 = cnt[R0]; npr = 0;
      if (cnt[R0] == 0) return; }
    for (int g = 0; g < nG; g++) {
      if (gcand[g] < 2) continue;
      for (int i = ghead[g]; i >= 0; i = gnext[i]) if (cand[i])
        for (int j = gnext[i]; j >= 0; j = gnext[j]) if (cand[j] && pair_okc(i, j)) {
          uint64_t m[(NR1 + 63) / 64] = { 0 };
          if (!pair_mask(i, j, g, m)) continue;
          if (pass == 0) { n_anchor_pairs++; for (int r = 0; r < NR1; r++) cnt[r] += m[r >> 6] >> (r & 63) & 1; }
          else if (m[R0 >> 6] >> (R0 & 63) & 1) { pri[npr] = i; prj[npr] = j; npr++; }
        }
    }
  }
}


/* ---------- Stabilisator des Ankerpaares {X, Y} in S_11 (Stellenpermutationen) ---------- */
static int nstab, stabp[256][P];
static int apply_perm(int c, const int *sg) {   /* Index der normierten Permutation z o sg */
  int z[P]; for (int i = 0; i < P; i++) z[i] = fld(pv[c], sg[i]); return code_of(normal_arr(z)); }
static void anchor_stab(void) {
  nstab = 0; int y[P]; for (int i = 0; i < P; i++) y[i] = fld(Y, i);
  for (int sw = 0; sw < 2; sw++) for (int a = 1; a < P; a++) for (int b = 0; b < P; b++) {
    int sg[P]; for (int i = 0; i < P; i++) sg[i] = sw ? (a * y[i] + b) % P : (a * i + b) % P;
    int cx = apply_perm(0, sg), cy = apply_perm(rep[K], sg);
    if ((cx == 0 && cy == rep[K]) || (cx == rep[K] && cy == 0)) { if (nstab >= 256) { puts("stab"); exit(1); } memcpy(stabp[nstab++], sg, sizeof sg); }
  }
}
/* ---------- Rahmen ---------- */
/* Punkte von pi in Koordinaten bzgl. (X, Y, u); Normierung: erste Nichtnull = 1 */
static int npt[1331], nlam[1331], ptc[133][3];
static void init_pts(void) {
  int n = 0;
  for (int c = 1; c < 1331; c++) { int a[3] = { c / 121, c / 11 % 11, c % 11 }; int f = 0; while (!a[f]) f++;
    int l = inv[a[f]]; int b[3]; for (int i = 0; i < 3; i++) b[i] = a[i] * l % P;
    int cc = b[0] * 121 + b[1] * 11 + b[2];
    if (cc == c) { ptc[n][0] = b[0]; ptc[n][1] = b[1]; ptc[n][2] = b[2]; n++; }
    nlam[c] = l; }
  for (int c = 1; c < 1331; c++) { int a[3] = { c / 121, c / 11 % 11, c % 11 }; int l = nlam[c];
    int cc = a[0] * l % P * 121 + a[1] * l % P * 11 + a[2] * l % P;
    for (int i = 0; i < 133; i++) if (ptc[i][0] * 121 + ptc[i][1] * 11 + ptc[i][2] == cc) npt[c] = i; }
  if (n != 133) { puts("Punkte"); exit(1); }
}
static inline int ccode(const int *a) { return a[0] * 121 + a[1] * 11 + a[2]; }

static int FI[4];               /* Rahmenpunkte als Permutationsindizes: X, Y, u, v */
static int FC[4][3];            /* ihre Koordinaten */
static int fpa[NFP], fpb[NFP], fpon[NFP];   /* Rahmenpaare (Punktindizes 0..3), nichtorthogonal? */
static int nonfp;
typedef struct { int fp, t, al, be; int bev[ND]; } ENT;   /* bev[d] = be * b(D) */
static ENT ent[133][6]; static int nent[133];
static V PIB[3]; static int PIP[3]; static int PIM[3][3];   /* Stufenbasis von pi, Pivots, Koordinaten der Basiszeilen */
static int8_t prho[NP], pc[NP][3];   /* z = prho * g(z) + pc . (X, Y, u) */
static V pkey[NP];                    /* g(z) normiert, 0 falls z in pi */
static HT pgh; static int npg; static V *pgkey; static int *pghead, *pgnext, *pgsize, *pgcand;
static int inpi[64], ninpi; static int inpi_all[4096], ninpi_all;
static int nM; static int *mgrp; static uint64_t (*mmask)[NW]; static HT mh;
static int *pool[NR], npool[NR];
static uint64_t REQ[NW], ISAT[NW];
static int frame_iu, frame_iv;

/* Koordinaten von x (Vektor in pi) bzgl. (X, Y, u) */
static void pi_coords(V x, int *co) {
  int a[3]; for (int i = 0; i < 3; i++) a[i] = fld(x, PIP[i]);
  for (int j = 0; j < 3; j++) { int s = 0; for (int i = 0; i < 3; i++) s += a[i] * PIM[i][j]; co[j] = s % P; }
}
/* Loese x = sum c_j B_j fuer Basis B (3 Vektoren), Ergebnis in Koordinaten; Brute force reicht nicht: Gauss */
static int solve3(const V *B, V x, int *c) {
  /* ueber die 11 Stellen: Gleichungssystem 11 x 3, eindeutig falls B unabhaengig */
  int M[11][4];
  for (int i = 0; i < P; i++) { for (int j = 0; j < 3; j++) M[i][j] = fld(B[j], i); M[i][3] = fld(x, i); }
  int row = 0, piv[3];
  for (int col = 0; col < 3; col++) {
    int r = row; while (r < P && !M[r][col]) r++;
    if (r == P) return 0;
    for (int j = 0; j < 4; j++) { int t = M[r][j]; M[r][j] = M[row][j]; M[row][j] = t; }
    int iv = inv[M[row][col]]; for (int j = 0; j < 4; j++) M[row][j] = M[row][j] * iv % P;
    for (int r2 = 0; r2 < P; r2++) if (r2 != row && M[r2][col]) { int f = M[r2][col]; for (int j = 0; j < 4; j++) M[r2][j] = md(M[r2][j] - f * M[row][j]); }
    piv[col] = row++;
  }
  for (int r = row; r < P; r++) if (M[r][3]) return 0;
  for (int j = 0; j < 3; j++) c[j] = M[piv[j]][3];
  return 1;
}

/* bewertet ein Paar (z1, z2), dessen Gerade pi im Punkt m = gam*z1 + del*z2 (Koordinaten mc) trifft */
static long long eval_calls;
static inline int eval_pair(int z1, int z2, const int *mc, int gam, int del, uint64_t *mask, const uint64_t *filter) {
  int c = ccode(mc); if (!c) return 0;
  int pi = npt[c], l = nlam[c]; int g1 = gam * l % P, d1 = del * l % P;
  int any = 0; eval_calls++;
  for (int e = 0; e < nent[pi]; e++) {
    const ENT *E = &ent[pi][e];
    int a = FI[fpa[E->fp]], b = FI[fpb[E->fp]];
    if ((a == z1 && b == z2) || (a == z2 && b == z1)) continue;
    int base = E->fp * NR1 + E->t - 1;
    const int8_t *e1 = EV[z1], *e2 = EV[z2];
    const uint8_t *m1 = MUL[g1], *m2 = MUL[d1];
    for (int d = 0; d < ND; d++) {
      int bv = E->bev[d];
      if (bv == m1[(int)e1[d]] || bv == m2[(int)e2[d]]) {
        int bit = base + d * 10;
        if (filter && !(filter[bit >> 6] >> (bit & 63) & 1)) continue;
        mask[bit >> 6] |= 1ULL << (bit & 63); any = 1; }
    }
  }
  return any;
}

static long long st_symskip, st_frames, st_dead0, st_lines, st_linefull, st_afull, st_hfull, st_spaces, st_classes;
static int RANK = 6;
static int progress = 0;
static int frame_setup(int iu, int iv, int force) {
  frame_iu = iu; frame_iv = iv;
  FI[0] = 0; FI[1] = rep[K]; FI[2] = iu; FI[3] = iv;
  /* Stufenbasis von pi */
  V B[3] = { X, Y, pv[iu] }; V R[3] = { X, Y, pv[iu] };
  if (rref(R, 3) != 3) { puts("pi"); exit(1); }
  for (int i = 0; i < 3; i++) { PIB[i] = R[i]; PIP[i] = fnz(R[i]); int c[3]; if (!solve3(B, R[i], c)) { puts("solve"); exit(1); } for (int j = 0; j < 3; j++) PIM[i][j] = c[j]; }
  /* Zerlegung aller Permutationen */
  ht_clear(&pgh); npg = 0; ninpi = 0; ninpi_all = 0;
  static V NEG[3][P]; for (int i = 0; i < 3; i++) for (int f = 0; f < P; f++) NEG[i][f] = vmul(PIB[i], P - f);
  for (int c = 0; c < NP; c++) {
    V z = pv[c]; V w = z;
    int a3[3]; for (int i = 0; i < 3; i++) a3[i] = fld(z, PIP[i]);
    for (int i = 0; i < 3; i++) if (a3[i]) w = vadd(w, NEG[i][a3[i]]);
    int co[3]; for (int j = 0; j < 3; j++) co[j] = (a3[0] * PIM[0][j] + a3[1] * PIM[1][j] + a3[2] * PIM[2][j]) % P;
    pc[c][0] = co[0]; pc[c][1] = co[1]; pc[c][2] = co[2];
    if (!w) { pkey[c] = 0; prho[c] = 0;
      if (ninpi_all >= 4096) { puts("inpi"); exit(1); }
      inpi_all[ninpi_all++] = c;
      if (c == 0 || c == rep[K] || cand[c]) { if (ninpi >= 64) { puts("inpi64"); exit(1); } inpi[ninpi++] = c; }
      continue; }
    int r = fld(w, fnz(w)); V g = vmul(w, inv[r]);
    pkey[c] = g; prho[c] = r;
    int gi = ht_get(&pgh, g);
    if (gi < 0) { gi = npg++; pgkey[gi] = g; pghead[gi] = -1; pgsize[gi] = 0; pgcand[gi] = 0; ht_put(&pgh, g, gi); }
    pgnext[c] = pghead[gi]; pghead[gi] = c; pgsize[gi]++; pgcand[gi] += cand[c];
  }
  for (int i = 0; i < 4; i++) for (int j = 0; j < 3; j++) FC[i][j] = pc[FI[i]][j];
  if (pkey[iv] != 0) { puts("v nicht in pi"); exit(1); }
  /* Rahmenpaare */
  int s = 0; nonfp = 0;
  for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) { fpa[s] = a; fpb[s] = b; fpon[s] = dotp(pv[FI[a]], pv[FI[b]]) != 0; nonfp += fpon[s]; s++; }
  /* Eintraege je Punkt von pi: Rahmengeraden durch m mit m = al a + be b */
  for (int m = 0; m < 133; m++) {
    nent[m] = 0;
    for (int f = 0; f < NFP; f++) { if (!fpon[f]) continue;
      const int *A = FC[fpa[f]], *Bc = FC[fpb[f]];
      for (int al = 1; al < P; al++) for (int be = 1; be < P; be++) {
        int x[3]; for (int i = 0; i < 3; i++) x[i] = (al * A[i] + be * Bc[i]) % P;
        if (x[0] == ptc[m][0] && x[1] == ptc[m][1] && x[2] == ptc[m][2]) {
          ENT *E = &ent[m][nent[m]++]; if (nent[m] > 6) { puts("ent"); exit(1); }
          E->fp = f; E->t = be * inv[al] % P; E->al = al; E->be = be;
          for (int d = 0; d < ND; d++) E->bev[d] = be * EV[FI[fpb[f]]][d] % P;
        } } }
  }
  /* interne Paare: beide Punkte in pi */
  memset(ISAT, 0, sizeof ISAT); memset(REQ, 0, sizeof REQ);
  for (int f = 0; f < NFP; f++) if (fpon[f]) for (int r = 0; r < NR1; r++) { int b = f * NR1 + r; REQ[b >> 6] |= 1ULL << (b & 63); }
  for (int i = 0; i < ninpi; i++) for (int j = i + 1; j < ninpi; j++) {
    int z1 = inpi[i], z2 = inpi[j];
    if (!pair_okc(z1, z2)) continue;
    for (int t = 1; t < P; t++) { int mc[3]; for (int q = 0; q < 3; q++) mc[q] = (pc[z1][q] + t * pc[z2][q]) % P;
      eval_pair(z1, z2, mc, 1, t, ISAT, NULL); }
  }
  for (int w = 0; w < NW; w++) REQ[w] &= ~ISAT[w];
  /* aeussere Gruppen: Masken */
  nM = 0; ht_clear(&mh);
  for (int g = 0; g < npg; g++) {
    if (pgcand[g] < 2) continue;
    uint64_t m[NW] = { 0 }; int any = 0;
    for (int i = pghead[g]; i >= 0; i = pgnext[i]) if (cand[i])
      for (int j = pgnext[i]; j >= 0; j = pgnext[j]) if (cand[j] && pair_okc(i, j)) {
        int gam = inv[prho[i]], del = P - inv[prho[j]];
        int mc[3]; for (int q = 0; q < 3; q++) mc[q] = (gam * pc[i][q] + del * pc[j][q]) % P;
        any |= eval_pair(i, j, mc, gam, del, m, REQ);
      }
    if (!any) continue;
    mgrp[nM] = g; memcpy(mmask[nM], m, sizeof m); ht_put(&mh, pgkey[g], nM); nM++;
  }
  for (int r = 0; r < NR; r++) npool[r] = 0;
  for (int i = 0; i < nM; i++) for (int w = 0; w < NW; w++) { uint64_t x = mmask[i][w]; while (x) { int b = __builtin_ctzll(x); x &= x - 1; npool[w * 64 + b]++; } }
  int dead = 0;
  for (int r = 0; r < NR; r++) if ((REQ[r >> 6] >> (r & 63) & 1) && npool[r] == 0) dead = 1;
  if (dead && !force) return 0;
  for (int r = 0; r < NR; r++) { pool[r] = realloc(pool[r], sizeof(int) * (npool[r] + 1)); npool[r] = 0; }
  for (int i = 0; i < nM; i++) for (int w = 0; w < NW; w++) { uint64_t x = mmask[i][w]; while (x) { int b = __builtin_ctzll(x); x &= x - 1; pool[w * 64 + b][npool[w * 64 + b]++] = i; } }
  return !dead;
}
static int covers(const uint64_t *u) { for (int w = 0; w < NW; w++) if ((u[w] & REQ[w]) != REQ[w]) return 0; return 1; }
static int rarest(const uint64_t *u) {
  int best = -1;
  for (int w = 0; w < NW; w++) { uint64_t x = REQ[w] & ~u[w];
    while (x) { int r = w * 64 + __builtin_ctzll(x); x &= x - 1; if (best < 0 || npool[r] < npool[best]) best = r; } }
  return best;
}
static inline void orm(uint64_t *u, V x) { int i = ht_get(&mh, vnorm(x)); if (i >= 0) for (int w = 0; w < NW; w++) u[w] |= mmask[i][w]; }

/* ---------- Pruefung eines Kandidatenraums ---------- */
typedef struct { long long spaces, small, rank, fix, frame, core, breadth, surv; } Stat;
static Stat st;
static int UR = 6;
static V Ubasis[6]; static int Upiv[6];
static int coords(V x, int *co) { for (int i = 0; i < UR; i++) co[i] = fld(x, Upiv[i]); V w = 0;
  for (int i = 0; i < UR; i++) w = vadd(w, vmul(Ubasis[i], co[i])); return w == x; }
#define MAXN 2048
#define MAXP 8192
static int full_breadth(int *S, int n) {
  static int co[MAXN][6], nz[MAXN][6];
  for (int i = 0; i < n; i++) if (!coords(pv[S[i]], co[i])) { puts("Koordinaten"); exit(1); }
  int lim = 1; for (int i = 0; i < UR; i++) lim *= P;
  for (int d = 0; d < ND; d++) {
    int dv[6] = { 0 }; for (int i = 0; i < UR; i++) dv[i] = ev(Ubasis[i], d);
    int m = 0; while (!dv[m]) m++;
    for (int i = 0; i < n; i++) { int s = inv[ev(pv[S[i]], d)]; for (int j = 0; j < UR; j++) nz[i][j] = co[i][j] * s % P; }
    int phi[6];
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
typedef struct { V *k; int *v; unsigned *s; unsigned cur; size_t n; } TH;
static TH th;
static void th_init(TH *h, size_t n) { h->n = n; h->k = malloc(n * 8); h->v = malloc(n * sizeof(int)); h->s = calloc(n, sizeof(unsigned)); h->cur = 1; }
static inline void th_clear(TH *h) { h->cur++; }
static inline size_t th_slot(const TH *h, V key) { size_t i = (size_t)((key * 0x9E3779B97F4A7C15ULL) >> 23) & (h->n - 1);
  while (h->s[i] == h->cur && h->k[i] != key) i = (i + 1) & (h->n - 1); return i; }
static inline int th_get(const TH *h, V key) { size_t i = th_slot(h, key); return h->s[i] == h->cur ? h->v[i] : -1; }
static inline void th_put(TH *h, V key, int v) { size_t i = th_slot(h, key); h->k[i] = key; h->v[i] = v; h->s[i] = h->cur; }
static int rule_d = 1, rule_s = 1, rule_S = 1, rule_k = 1;
/* Ergebnis-Cache je Anker: Raum -> Fixpunkt-Ueberlebende (Paare) */
typedef struct { SK key; int res; int n; int *vx; char *al; } CE;
static CE *cache; static int ncache, capcache;
static void cache_clear(void) { for (int i = 0; i < ncache; i++) { free(cache[i].vx); free(cache[i].al); } ncache = 0; }
static char *ALIVE;   /* MAXN x MAXN */
#define AL(i, j) ALIVE[(size_t)(i) * MAXN + (j)]
static int Vx[MAXN], nVx; static char vivo[MAXN];
static int fixpoint(int *Pl, int nP) {
  /* 0: X, Y oder Paar (X,Y) faellt; 1: Fixpunkt erreicht; -1 klein, -2 Rang */
  int n = 0;
  for (int i = 0; i < nP; i++) if (Pl[i] == 0 || Pl[i] == rep[K] || cand[Pl[i]]) { if (n >= MAXN) { puts("zu gross"); exit(1); } Vx[n++] = Pl[i]; }
  nVx = n;
  if (n < 10) return -1;
  { V r[6]; int m = 0;
    for (int i = 0; i < n && m < UR; i++) { V x = pv[Vx[i]];
      for (int j = 0; j < m; j++) { int c = fld(x, Upiv[j]); if (c) x = vsub(x, vmul(r[j], c)); }
      if (!x) continue; x = vnorm(x); int pp = fnz(x);
      for (int j = 0; j < m; j++) { int c = fld(r[j], pp); if (c) r[j] = vsub(r[j], vmul(x, c)); }
      Upiv[m] = pp; r[m++] = x; }
    if (m < UR) return -2;
    for (int i = 0; i < UR; i++) Ubasis[i] = r[i];
  }
  static int deg[MAXN];
  if (progress) fprintf(stderr, "    Fixpunkt: |P| %d, Ecken %d\n", nP, n);
  int iX = -1, iY = -1;
  for (int i = 0; i < n; i++) { if (Vx[i] == 0) iX = i; if (Vx[i] == rep[K]) iY = i; vivo[i] = 1; }
  for (int i = 0; i < n; i++) { AL(i, i) = 0; for (int j = i + 1; j < n; j++) AL(i, j) = AL(j, i) = (char)pair_okc(Vx[i], Vx[j]); }
  static V Pn[MAXP], Z[MAXN], PZ[MAXP]; static V *img; static int *cnt;
  if (!img) { img = malloc(sizeof(V) * (size_t)MAXN * MAXN); cnt = malloc(sizeof(int) * (1 << 22)); }
  for (int i = 0; i < nP; i++) Pn[i] = pv[Pl[i]];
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
        for (int i = 0; i < nP; i++) th_put(&th, PZ[i] | (1ULL << 60), 1);
        int nk = 0; size_t ni = 0;
        for (int i = 0; i < n; i++) if (vivo[i]) for (int j = i + 1; j < n; j++) if (AL(i, j))
          for (int o = 0; o < 2; o++) {
            V x = o ? Z[j] : Z[i], yv = o ? Z[i] : Z[j];
            V w = t == 1 ? vsub(x, yv) : vadd(vmul(x, 1 - t + P), vmul(yv, t));
            img[ni++] = w;
            int c = th_get(&th, w); if (c < 0) { c = nk++; if (nk >= (1 << 22)) { puts("nk"); exit(1); } cnt[c] = 0; th_put(&th, w, c); }
            cnt[c]++;
          }
        int need = (t == 1) ? 2 : ((2 * t) % P == 1 ? 3 : 2);
        ni = 0;
        for (int i = 0; i < n; i++) if (vivo[i]) for (int j = i + 1; j < n; j++) if (AL(i, j)) {
          int bad = 0;
          for (int o = 0; o < 2; o++) {
            V w = img[ni++];
            if (t > 1 && th_get(&th, w | (1ULL << 60)) >= 0) continue;
            if (cnt[th_get(&th, w)] < need) bad = 1;
          }
          if (bad) { AL(i, j) = AL(j, i) = 0; changed = 1; }
        }
        if (!AL(iX, iY)) return 0;   /* frueher Abbruch: Ankerpaar gefallen */
      }
    }
    for (; rule_S;) {
      th_clear(&th);
      for (int i = 0; i < nP; i++) th_put(&th, Pn[i] | (1ULL << 60), 1);
      int nk = 0, kill = 0;
      for (int pass = 0; pass < 2; pass++)
        for (int i = 0; i < n; i++) if (vivo[i]) for (int j = i + 1; j < n; j++) if (AL(i, j)) {
          int dead = 0;
          for (int t = 1; t < P; t++) {
            V w = vnorm(vadd(pv[Vx[i]], vmul(pv[Vx[j]], t)));
            if (th_get(&th, w | (1ULL << 60)) >= 0) continue;
            int c = th_get(&th, w);
            if (pass == 0) { if (c < 0) { c = nk++; if (nk >= (1 << 22)) { puts("nk"); exit(1); } cnt[c] = 0; th_put(&th, w, c); } cnt[c]++; }
            else if (cnt[c] == 1) dead = 1;
          }
          if (pass == 1 && dead) { AL(i, j) = AL(j, i) = 0; kill = 1; }
        }
      if (!kill) break;
      changed = 1;
    }
    if (rule_k) {
      for (int i = 0; i < n; i++) { deg[i] = 0; if (vivo[i]) for (int j = 0; j < n; j++) if (j != i && vivo[j] && AL(i, j)) deg[i]++; }
      for (int i = 0; i < n; i++) if (vivo[i] && deg[i] < 9) { vivo[i] = 0; changed = 1;
        for (int j = 0; j < n; j++) AL(i, j) = AL(j, i) = 0; }
    }
    if (!vivo[iX] || !vivo[iY] || !AL(iX, iY)) return 0;
  }
  return 1;
}
static int verbose_surv = 1;
/* prueft den Raum U (Permutationsliste Pl) fuer den aktuellen Rahmen */
static int test_space(int *Pl, int nP, SK ukey) {
  st.spaces++;
  int ci = -1;
  for (int i = 0; i < ncache; i++) if (!memcmp(&cache[i].key, &ukey, sizeof ukey)) { ci = i; break; }
  int res, n;
  if (ci < 0) {
    clock_t tq = clock();
    res = fixpoint(Pl, nP); n = nVx;
    if (progress) fprintf(stderr, "    Test: |P| %d, Ecken %d, Ergebnis %d, %.2f s\n", nP, n, res, (double)(clock() - tq) / CLOCKS_PER_SEC);
    if (ncache == capcache) { capcache = capcache ? 2 * capcache : 16; cache = realloc(cache, sizeof(CE) * capcache); }
    CE *e = &cache[ncache++]; e->key = ukey; e->res = res; e->n = n; e->vx = malloc(sizeof(int) * (n + 1)); e->al = malloc((size_t)n * n + 1);
    memcpy(e->vx, Vx, sizeof(int) * n);
    for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) e->al[(size_t)i * n + j] = res == 1 ? AL(i, j) : 0;
    for (int i = 0; i < n; i++) if (res == 1 && !vivo[i]) for (int j = 0; j < n; j++) e->al[(size_t)i * n + j] = 0;
    ci = ncache - 1;
    printf("  RAUM %d Rahmen [%d %d] |P| %d Ecken %d Y %d U", K, frame_iu, frame_iv, nP, n, rep[K]);
    for (int i = 0; i < UR; i++) printf(" %014llx", (unsigned long long)ukey.r[i]);
    printf(": %s\n", res == 0 ? "Anker faellt" : res == 1 ? "Anker bleibt" : res == -1 ? "klein" : "Rang");
    if (getenv("PERMLISTE")) { printf("  PERM"); for (int i = 0; i < nP; i++) printf(" %d", Pl[i]); printf("\n"); }
  }
  CE *e = &cache[ci]; res = e->res; n = e->n;
  if (res == -1) { st.small++; return 0; }
  if (res == -2) { st.rank++; return 0; }
  if (res == 0) { st.fix++; return 0; }
  if (!(rule_d && rule_s && rule_S && rule_k)) { int lp = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) lp += e->al[(size_t)i * n + j];
    printf("  Regeln %s%s%s%s: Restpaare %d\n", rule_d ? "D" : "", rule_s ? "G" : "", rule_S ? "S" : "", rule_k ? "K" : "", lp); return 0; }
  /* Rahmenpaare muessen ueberleben */
  int idx[4]; for (int f = 0; f < 4; f++) { idx[f] = -1; for (int i = 0; i < n; i++) if (e->vx[i] == FI[f]) idx[f] = i; if (idx[f] < 0) { puts("Rahmen fehlt"); exit(1); } }
  for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) if (!e->al[(size_t)idx[a] * n + idx[b]]) { st.frame++; return 0; }
  static int S[MAXN]; int ns = 0;
  for (int i = 0; i < n; i++) { int deg = 0; for (int j = 0; j < n; j++) deg += e->al[(size_t)i * n + j]; if (deg) S[ns++] = e->vx[i]; }
  if (ns < 10) { st.core++; return 0; }
  { V r[6]; int m = 0;
    for (int i = 0; i < ns && m < UR; i++) { V x = pv[S[i]];
      for (int j = 0; j < m; j++) { int c = fld(x, fnz(r[j])); if (c) x = vsub(x, vmul(r[j], c)); }
      if (x) { x = vnorm(x); for (int j = 0; j < m; j++) { int c = fld(r[j], fnz(x)); if (c) r[j] = vsub(r[j], vmul(x, c)); } r[m++] = x; } }
    if (m < UR) { st.core++; return 0; } }
  /* Ubasis neu setzen (Cache) */
  { V r[6]; int m = 0; for (int i = 0; i < ns && m < UR; i++) { V x = pv[S[i]];
      for (int j = 0; j < m; j++) { int c = fld(x, Upiv[j]); if (c) x = vsub(x, vmul(r[j], c)); }
      if (!x) continue; x = vnorm(x); int pp = fnz(x);
      for (int j = 0; j < m; j++) { int c = fld(r[j], pp); if (c) r[j] = vsub(r[j], vmul(x, c)); }
      Upiv[m] = pp; r[m++] = x; }
    for (int i = 0; i < UR; i++) Ubasis[i] = r[i]; }
  if (!full_breadth(S, ns)) { st.breadth++; return 0; }
  st.surv++;
  if (verbose_surv) { printf("  UEBERLEBENDER Anker %d Rahmen [%d %d]: |P| = %d, Ueberlebende %d:", K, frame_iu, frame_iv, nP, ns);
    for (int i = 0; i < ns; i++) printf(" %d", S[i]); printf("\n"); }
  return 1;
}

/* ---------- Suche im Quotienten W/pi ---------- */
static int no_test = 0;
static SS seenL, seenP;
static SK planted; static int planted_hit, planted_on;
static int in_span_rows(V x, const SK *k) {
  for (int j = 0; j < 6; j++) if (k->r[j]) { int cc = fld(x, fnz(k->r[j])); if (cc) x = vsub(x, vmul(k->r[j], cc)); }
  return x == 0;
}
static void collect_and_test(const V *q, int nq) {
  /* alle Permutationen von U = <pi, q_1..q_nq> */
  static int Pl[MAXP]; int nP = 0;
  for (int i = 0; i < ninpi_all; i++) Pl[nP++] = inpi_all[i];
  V rows[6]; for (int i = 0; i < nq; i++) rows[i] = q[i];
  int m = rref(rows, nq);
  if (m != nq) { puts("Quotientenrang"); exit(1); }
  long long tot = 1; for (int i = 0; i < nq; i++) tot *= P;
  for (long long c = 1; c < tot; c++) {
    long long cc = c; int co[6]; int f = -1;
    for (int i = 0; i < nq; i++) { co[i] = cc % P; cc /= P; }
    for (int i = nq - 1; i >= 0; i--) if (co[i]) { f = i; break; }
    if (co[f] != 1) continue;
    V x = 0; for (int i = 0; i < nq; i++) if (co[i]) x = vadd(x, vmul(rows[i], co[i]));
    int g = ht_get(&pgh, vnorm(x)); if (g < 0) continue;
    for (int l = pghead[g]; l >= 0; l = pgnext[l]) { if (nP >= MAXP) { puts("nP"); exit(1); } Pl[nP++] = l; }
  }
  if (no_test) return;
  V ub[6]; ub[0] = X; ub[1] = Y; ub[2] = pv[frame_iu]; for (int i = 0; i < nq; i++) ub[3 + i] = q[i];
  SK uk = skeyv(ub, 3 + nq);
  test_space(Pl, nP, uk);
}
static SS seenU; static long long st_uniq;
static void space_found(const V *q, int nq) {
  SK k = skeyv(q, nq);
  if (planted_on && !memcmp(&k, &planted, sizeof k)) planted_hit = 1;
  if (!ss_add(&seenP, k)) return;
  st_spaces++;
  if (!planted_on) { V ub[6]; ub[0] = X; ub[1] = Y; ub[2] = pv[frame_iu]; for (int i = 0; i < nq; i++) ub[3 + i] = q[i]; if (ss_add(&seenU, skeyv(ub, 3 + nq))) st_uniq++; }
  if (!planted_on) collect_and_test(q, nq);
}
/* Hyperebene H = <pi, h_1..h_nh> von U deckt alles: letzter Punkt aus Klassen modulo H mit >= 6 Kandidaten */
static void hyper_full(const V *h, int nh, int code) {
  st_hfull++;
  SK hk = skeyv(h, nh);
  if (planted_on) { int in = 1; for (int i = 0; i < nh; i++) if (!in_span_rows(hk.r[i], &planted)) in = 0; if (in) planted_hit = code; return; }
  if (no_test) return;
  HT eh; ht_init(&eh, 1 << 20); int *ecnt = calloc(NP, sizeof(int)); int ne = 0;
  for (int c = 1; c < NP; c++) { if (!cand[c] || !pkey[c]) continue;
    V z = pkey[c]; for (int j = 0; j < nh; j++) { int cc = fld(z, fnz(hk.r[j])); if (cc) z = vsub(z, vmul(hk.r[j], cc)); }
    if (!z) continue;
    z = vnorm(z); int e = ht_get(&eh, z); if (e < 0) { e = ne++; ht_put(&eh, z, e); }
    if (++ecnt[e] == 6) { st_classes++; V q[6]; for (int i = 0; i < nh; i++) q[i] = hk.r[i]; q[nh] = pkey[c]; space_found(q, nh + 1); }
  }
  ht_free(&eh); free(ecnt);
}
/* letzte Stufe: alle c mit <rows, c> deckt alles (rows im Quotienten, u = Vereinigung der Masken auf <rows>).
   Exakt: Forderung r ist gedeckt, wenn r in u liegt oder eine Gruppe aus pool(r) in <rows, c> \ <rows> liegt,
   d.h. denselben Schluessel modulo <rows> hat wie c.  Schnitt der Schluesselmengen ueber die seltensten
   fehlenden Forderungen, danach direkte Maskenpruefung jedes verbliebenen c. */
static int ordr[NR], nordr;
static void make_order(void) {
  nordr = 0; for (int r = 0; r < NR; r++) if (REQ[r >> 6] >> (r & 63) & 1) ordr[nordr++] = r;
  /* aufsteigend nach Poolgroesse, stabil */
  for (int i = 1; i < nordr; i++) { int x = ordr[i], j = i - 1; while (j >= 0 && npool[ordr[j]] > npool[x]) { ordr[j + 1] = ordr[j]; j--; } ordr[j + 1] = x; }
}
#define MKN (1 << 16)
static V mk_key[MKN]; static unsigned mk_st[MKN], mk_cur = 1;
static inline size_t mk_slot(V key) { size_t i = (size_t)((key * 0x9E3779B97F4A7C15ULL) >> 40) & (MKN - 1);
  while (mk_st[i] == mk_cur && mk_key[i] != key) i = (i + 1) & (MKN - 1); return i; }
static long long st_final, st_finalc;
static void space_found(const V *q, int nq);
static void final_level(const V *rows, int nr, const uint64_t *u) {
  st_final++;
  SK hk = skeyv(rows, nr);
  V NEGR[6][P]; int PV[6]; for (int j = 0; j < nr; j++) { PV[j] = fnz(hk.r[j]); for (int c = 0; c < P; c++) NEGR[j][c] = vmul(hk.r[j], P - c); }
  int npts = 1; for (int j = 0; j < nr; j++) npts *= P;   /* Punkte von <rows, c> ausserhalb <rows> */
  static V ck[MKN], crep[MKN]; int nc = 0, first = 1, oi = 0;
  /* Schnittstufen, solange billiger als die Einzelpruefung */
  for (; oi < nordr; oi++) {
    int r = ordr[oi]; if (u[r >> 6] >> (r & 63) & 1) continue;
    if (!first && npool[r] > nc * npts) break;
    mk_cur++; if (!mk_cur) { memset(mk_st, 0, sizeof mk_st); mk_cur = 1; }
    for (int pi_ = 0; pi_ < npool[r]; pi_++) {
      V z = pgkey[mgrp[pool[r][pi_]]], z0 = z;
      for (int j = 0; j < nr; j++) { int cc = fld(z, PV[j]); if (cc) z = vadd(z, NEGR[j][cc]); }
      if (!z) { puts("Gruppe im Unterraum trotz fehlender Forderung"); exit(1); }
      z = vnorm(z);
      size_t sl = mk_slot(z);
      if (mk_st[sl] != mk_cur) { mk_st[sl] = mk_cur; mk_key[sl] = z; if (first) { if (nc >= MKN) { puts("MKN"); exit(1); } ck[nc] = z; crep[nc] = z0; nc++; } }
    }
    if (!first) { int m = 0; for (int i = 0; i < nc; i++) { size_t sl = mk_slot(ck[i]); if (mk_st[sl] == mk_cur) { ck[m] = ck[i]; crep[m] = crep[i]; m++; } } nc = m; }
    first = 0;
    if (!nc) return;
  }
  if (first) { puts("final_level ohne fehlende Forderung"); exit(1); }
  /* Einzelpruefung der verbliebenen c: Gruppen von <rows, c> \ <rows>, restliche Forderungen bitweise */
  static int gi[1331];
  for (int i = 0; i < nc; i++) {
    st_finalc++;
    V c = crep[i]; int ng = 0;
    for (int code = 0; code < npts; code++) { int cc = code; V x = c; for (int j = 0; j < nr; j++) { int f = cc % P; cc /= P; if (f) x = vadd(x, NEGR[j][P - f]); }
      int g = ht_get(&mh, vnorm(x)); if (g >= 0) gi[ng++] = g; }
    int ok = 1;
    for (int o2 = oi; o2 < nordr && ok; o2++) {
      int r = ordr[o2]; if (u[r >> 6] >> (r & 63) & 1) continue;
      int w = r >> 6; uint64_t bit = 1ULL << (r & 63), any = 0;
      for (int q = 0; q < ng && !any; q++) any = mmask[gi[q]][w] & bit;
      if (!any) ok = 0;
    }
    if (!ok) continue;
    /* Sicherheitspruefung mit voller Vereinigung */
    uint64_t wv[NW]; memcpy(wv, u, sizeof wv);
    for (int q = 0; q < ng; q++) for (int w = 0; w < NW; w++) wv[w] |= mmask[gi[q]][w];
    if (!covers(wv)) { puts("Einzelpruefung widerspruechlich"); exit(1); }
    V qv[6]; for (int j = 0; j < nr; j++) qv[j] = rows[j]; qv[nr] = c; space_found(qv, nr + 1);
  }
}
static void search(void) {
  uint64_t zero[NW] = { 0 };
  int r0 = rarest(zero);
  if (r0 < 0) { /* alle Forderungen intern erfuellt: nicht behandelt */
    printf("  Rahmen ohne aeussere Forderung (Anker %d) -- nicht behandelt\n", K); exit(2); }
  for (int ia = 0; ia < npool[r0]; ia++) {
    int ai = pool[r0][ia]; V a = pgkey[mgrp[ai]];
    if (covers(mmask[ai])) {
      st_afull++;
      if (RANK == 5) { V h[1] = { a }; hyper_full(h, 1, 3); continue; }
      if (planted_on) { if (in_span_rows(a, &planted)) planted_hit = 3; continue; }
      printf("  Maske einer Gruppe voll (Anker %d, Rang 6) -- nicht behandelt\n", K); exit(2); }
    if (RANK == 5) { V h[1] = { a }; final_level(h, 1, mmask[ai]); continue; }
    int r1 = rarest(mmask[ai]);
    for (int ib = 0; ib < npool[r1]; ib++) {
      int bi = pool[r1][ib]; V b = pgkey[mgrp[bi]];
      V ab[2] = { a, b };
      if (!ss_add(&seenL, skeyv(ab, 2))) continue;
      st_lines++;
      uint64_t u[NW]; memcpy(u, mmask[ai], sizeof u);
      for (int t = 1; t < P; t++) orm(u, vadd(a, vmul(b, t)));
      orm(u, b);
      if (covers(u)) { st_linefull++; hyper_full(ab, 2, 2); continue; }
      final_level(ab, 2, u);
    }
  }
}

/* ---------- Ablauf ---------- */
static void alloc_all(void) {
  gkey = malloc(sizeof(V) * NP); ghead = malloc(sizeof(int) * NP); gsize = malloc(sizeof(int) * NP); gcand = malloc(sizeof(int) * NP);
  pgkey = malloc(sizeof(V) * NP); pghead = malloc(sizeof(int) * NP); pgnext = malloc(sizeof(int) * NP); pgsize = malloc(sizeof(int) * NP); pgcand = malloc(sizeof(int) * NP);
  mgrp = malloc(sizeof(int) * NP); mmask = malloc(sizeof(*mmask) * NP);
  pri = malloc(sizeof(int) * NP * 4); prj = malloc(sizeof(int) * NP * 4);
  ht_init(&gh, 1 << 20); ht_init(&mh, 1 << 20); ht_init(&pgh, 1 << 20); th_init(&th, 1 << 23);
  ALIVE = malloc((size_t)MAXN * MAXN);
  init_pts();
}
static long long t_frames_dead, t_nonfp4;

static void run_frame(int iu, int iv) {
  st_frames++;
  if (progress && st_frames % progress == 0) fprintf(stderr, "  Rahmen %lld: tot %lld, Geraden %lld, Endstufen %lld, Raeume %lld, %.1f s\n", st_frames, st_dead0, st_lines, st_final, st_spaces, (double)clock() / CLOCKS_PER_SEC);
  clock_t tf = clock();
  int alive_ = frame_setup(iu, iv, 0);
  if (progress == 1) { int nreq = 0, nint = 0, minp = 1 << 30; for (int r = 0; r < NR; r++) if (REQ[r >> 6] >> (r & 63) & 1) { nreq++; if (npool[r] < minp) minp = npool[r]; }
    for (int w = 0; w < NW; w++) nint += __builtin_popcountll(ISAT[w]);
    fprintf(stderr, "  Rahmen %d %d: nichtorth %d, intern erfuellt %d, Forderungen %d, maskiert %d, min Pool %d, %.3f s\n", iu, iv, nonfp, nint, nreq, nM, minp, (double)(clock() - tf) / CLOCKS_PER_SEC); }
  if (!alive_) { st_dead0++; t_frames_dead++; return; }
  if (nonfp == 4) t_nonfp4++;
  make_order();
  ss_init(&seenL, 1 << 10); ss_init(&seenP, 1 << 8);
  search();
  ss_free(&seenL); ss_free(&seenP);
}
static void run_anchor(int k) {
  clock_t t0 = clock();
  anchor_setup(k); anchor_pairs(); cache_clear(); ss_init(&seenU, 1 << 10);
  long long y0 = st_symskip, u0 = st_uniq, f0 = st_frames, d0 = st_dead0, l0 = st_lines, p0 = st_final, s0 = st_spaces, h0 = st_hfull, a0 = st_afull, n40 = t_nonfp4;
  Stat sa = st;
  if (progress) fprintf(stderr, "Anker %d: r0 %d, %d Paare, Vorbereitung %.1f s\n", k, R0, npair_r0, (double)(clock() - t0) / CLOCKS_PER_SEC);
  int rmax = getenv("RAHMENMAX") ? atoi(getenv("RAHMENMAX")) : 1 << 30;
  /* Symmetrie: Rahmen F wird uebersprungen, wenn ein s aus Stab({X,Y}) F auf einen Rahmen der Liste
     mit kleinerem Schluessel abbildet (dessen Suche ist isomorph). */
  anchor_stab();
  HT fl; ht_init(&fl, 1 << 16);
  for (int i = 0; i < npr; i++) { int a = pri[i] < prj[i] ? pri[i] : prj[i], b = pri[i] ^ prj[i] ^ a; ht_put(&fl, (V)a * NP + b + 1, i); }
  if (npair_r0 > 0) for (int i = 0; i < npr && i < rmax; i++) {
    int a = pri[i] < prj[i] ? pri[i] : prj[i], b = pri[i] ^ prj[i] ^ a, skip = 0;
    V key = (V)a * NP + b + 1;
    for (int t = 0; t < nstab && !skip; t++) { int a2 = apply_perm(a, stabp[t]), b2 = apply_perm(b, stabp[t]); if (a2 > b2) { int x = a2; a2 = b2; b2 = x; }
      V k2 = (V)a2 * NP + b2 + 1; if (k2 < key && ht_get(&fl, k2) >= 0) skip = 1; }
    if (skip) { st_symskip++; continue; }
    long long s1 = st_spaces; run_frame(pri[i], prj[i]);
      if (progress == 1) fprintf(stderr, "    -> Raeume dieses Rahmens %lld\n", st_spaces - s1); }
  ht_free(&fl);
  printf("Anker %4d: Rang %d, Ankerpaare %lld, r0 %d mit %d Paaren, Stabilisator %d, Rahmen %lld (symmetrisch uebersprungen %lld, 4 nichtorth. Paare: %lld), sofort tot %lld, Geraden %lld, Endstufen %lld,"
         " Gruppen voll %lld, Hyperebenen voll %lld, Kandidatenraeume %lld (verschieden %lld) | klein %lld, Rang<R %lld, Fixpunkt %lld, Rahmen %lld, Kern %lld, Breite %lld, UEBERLEBEND %lld\n",
         k, RANK, n_anchor_pairs, R0, npair_r0, nstab, st_frames - f0, st_symskip - y0, t_nonfp4 - n40, st_dead0 - d0, st_lines - l0, st_final - p0, st_afull - a0, st_hfull - h0, st_spaces - s0, st_uniq - u0,
         st.small - sa.small, st.rank - sa.rank, st.fix - sa.fix, st.frame - sa.frame, st.core - sa.core, st.breadth - sa.breadth, st.surv - sa.surv);
  fflush(stdout); ss_free(&seenU);
  fprintf(stderr, "Anker %d: %.2f s\n", k, (double)(clock() - t0) / CLOCKS_PER_SEC);
}

/* ---------- Selbsttest ---------- */
static V dnorm(V z, int d) { z = vsub(z, vmul(ONES, fld(z, DA[d]))); return vmul(z, inv[ev(z, d)]); }
/* direkte Regelrechnung: Bits, die das Paar (z1, z2) fuer das Rahmenpaar f erfuellt */
static void direct_bits(int z1, int z2, int f, uint64_t *out) {
  int ia = FI[fpa[f]], ib = FI[fpb[f]];
  if ((ia == z1 && ib == z2) || (ia == z2 && ib == z1)) return;
  V a = pv[ia], b = pv[ib];
  for (int d = 0; d < ND; d++) {
    V u = dnorm(pv[z1], d), v = dnorm(pv[z2], d), ad = dnorm(a, d), bd = dnorm(b, d);
    V df = vsub(ad, bd);
    V targets[12]; int nt = 0;
    if (vsub(u, v) == df || vsub(v, u) == df) targets[nt++] = df;
    for (int sg = 2; sg < P; sg++) {
      V w = vadd(vmul(ad, 1 - sg + P), vmul(bd, sg));
      if (vadd(vmul(u, 1 - sg + P), vmul(v, sg)) == w || vadd(vmul(v, 1 - sg + P), vmul(u, sg)) == w) targets[nt++] = w;
    }
    for (int q = 0; q < nt; q++) {
      V w = targets[q]; w = vnorm(vsub(w, vmul(ONES, fld(w, 0))));
      for (int t = 1; t < P; t++) if (vnorm(vadd(a, vmul(b, t))) == w) { int bit = f * NR1 + d * 10 + t - 1; out[bit >> 6] |= 1ULL << (bit & 63); }
    }
  }
}
static void selftest(void) {
  srand(20261228);
  long long frames = 0, pairs = 0, agree = 0, satbits = 0, ipairs = 0, iagree = 0, recon = 0, f6 = 0, f4 = 0, r550 = 0, r550ok = 0;
  for (int it = 0; it < 30; it++) {
    int k; do k = 1 + rand() % (nOrb - 1); while (!nonorth[k]);
    anchor_setup(k); anchor_pairs();
    if (npair_r0 == 0) { it--; continue; }
    int pi_ = rand() % npr; int iu = pri[pi_], iv = prj[pi_];
    frame_setup(iu, iv, 1); frames++;
    if (nonfp == 6) f6++; else if (nonfp == 4) f4++; else { printf("Rahmen mit %d nichtorth. Paaren\n", nonfp); exit(1); }
    /* Rekonstruktion z = prho g + pc . (X, Y, u) */
    for (int c = 0; c < NP; c++) {
      V w = vadd(vadd(vmul(X, pc[c][0]), vmul(Y, pc[c][1])), vmul(pv[iu], pc[c][2]));
      if (pkey[c]) w = vadd(w, vmul(pkey[c], prho[c]));
      if (w != pv[c]) { printf("Rekonstruktion falsch bei %d\n", c); exit(1); }
      recon++; }
    /* Pruefung der Stufe-1-Forderung: das Rahmenpaar (u, v) erfuellt r0 */
    { uint64_t m[NW] = { 0 }; direct_bits(iu, iv, 0, m); if (!(m[R0 >> 6] >> (R0 & 63) & 1)) { puts("r0 nicht erfuellt"); exit(1); } }
    /* aeussere Paare: Formel gegen direkte Rechnung */
    int done = 0;
    for (int g = 0; g < npg && done < 400; g += 1 + rand() % 50) if (pgsize[g] >= 2) {
      int i = pghead[g], j = pgnext[i];
      uint64_t m[NW] = { 0 }, dd[NW] = { 0 };
      int gam = inv[prho[i]], del = P - inv[prho[j]];
      int mc[3]; for (int q = 0; q < 3; q++) mc[q] = (gam * pc[i][q] + del * pc[j][q]) % P;
      eval_pair(i, j, mc, gam, del, m, NULL);
      for (int f = 0; f < NFP; f++) if (fpon[f]) direct_bits(i, j, f, dd);
      int ok = !memcmp(m, dd, sizeof m); pairs++; agree += ok;
      for (int w = 0; w < NW; w++) satbits += __builtin_popcountll(dd[w]);
      if (!ok) { printf("Abweichung aussen: Anker %d Rahmen %d %d Paar %d %d\n", k, iu, iv, i, j); }
      done++;
    }
    /* Vergleich mit Rang-5-Formel fuer das Ankerpaar (Block 0) an Paaren derselben L-Gruppe */
    for (int g = 0, cntg = 0; g < nG && cntg < 200; g++) if (gsize[g] >= 2) {
      int i = ghead[g], j = gnext[i];
      uint64_t m5[(NR1 + 63) / 64] = { 0 }; pair_mask(i, j, g, m5);
      uint64_t dd[NW] = { 0 }; direct_bits(i, j, 0, dd);
      int ok = 1; for (int r = 0; r < NR1; r++) if (((m5[r >> 6] >> (r & 63)) & 1) != ((dd[r >> 6] >> (r & 63)) & 1)) ok = 0;
      r550++; r550ok += ok; cntg++;
    }
    /* innere Paare */
    for (int a = 0; a < ninpi; a++) for (int b = a + 1; b < ninpi; b++) {
      int z1 = inpi[a], z2 = inpi[b];
      uint64_t m[NW] = { 0 }, dd[NW] = { 0 };
      for (int t = 1; t < P; t++) { int mc[3]; for (int q = 0; q < 3; q++) mc[q] = (pc[z1][q] + t * pc[z2][q]) % P; eval_pair(z1, z2, mc, 1, t, m, NULL); }
      for (int f = 0; f < NFP; f++) if (fpon[f]) direct_bits(z1, z2, f, dd);
      int ok = !memcmp(m, dd, sizeof m); ipairs++; iagree += ok;
      if (!ok) printf("Abweichung innen: Anker %d Rahmen %d %d Paar %d %d\n", k, iu, iv, z1, z2);
    }
  }
  printf("Selbsttest Rahmen: %lld Rahmen (%lld mit 6, %lld mit 4 nichtorthogonalen Paaren), Zerlegung modulo pi %lld/%lld richtig\n", frames, f6, f4, recon, recon);
  printf("Selbsttest Rahmenformel aussen: %lld Paare gegen direkte Regelrechnung (alle nichtorth. Rahmenpaare, alle D), %lld gleich, %lld erfuellte Forderungen\n", pairs, agree, satbits);
  printf("Selbsttest Rahmenformel innen: %lld Paare, %lld gleich\n", ipairs, iagree);
  printf("Selbsttest Ankerblock gegen Rang-5-Formel: %lld Paare, %lld gleich\n", r550, r550ok);
}

/* ---------- gepflanzte Kontrollen ---------- */
static void control(int k, int n, int seed, int variant) {
  srand(seed);
  anchor_setup(k); anchor_pairs();
  if (npair_r0 == 0) { printf("Kontrolle: Anker %d ohne Paare\n", k); return; }
  int tried = 0, found = 0, viaH = 0, viaA = 0, miss = 0;
  no_test = 1; planted_on = 1;
  int dim = RANK - 3;   /* Dimension von U/pi */
  for (int it = 0; it < n; it++) {
    int pi_ = rand() % npr; frame_setup(pri[pi_], prj[pi_], 1);
    /* Masken aller Gruppen neu ohne Filter, damit beliebige Gruppen gewaehlt werden koennen */
    if (nM < 3) { it--; continue; }
    V q[3]; for (int i = 0; i < dim; i++) q[i] = pgkey[mgrp[rand() % nM]];
    SK key = skeyv(q, dim); if (!key.r[dim - 1]) { it--; continue; }
    uint64_t u[NW] = { 0 };
    long long tot = 1; for (int i = 0; i < dim; i++) tot *= P;
    if (variant == 0) { for (long long c = 1; c < tot; c++) { long long cc = c; V x = 0; for (int i = 0; i < dim; i++) { x = vadd(x, vmul(key.r[i], cc % P)); cc /= P; } orm(u, x); } }
    else if (variant == 1) { /* nur Hyperebene: die ersten dim-1 Zeilen */
      long long t2 = tot / P; for (long long c = 1; c < t2; c++) { long long cc = c; V x = 0; for (int i = 0; i < dim - 1; i++) { x = vadd(x, vmul(q[i], cc % P)); cc /= P; } orm(u, x); } }
    else { int i = ht_get(&mh, vnorm(q[0])); memcpy(u, mmask[i], sizeof u); }
    for (int w = 0; w < NW; w++) REQ[w] &= u[w];
    int nreq = 0; for (int w = 0; w < NW; w++) nreq += __builtin_popcountll(REQ[w]);
    if (!nreq) { it--; continue; }
    /* Pools fuer die neue Forderungsmenge */
    make_order();
    planted = key; planted_hit = 0; tried++;
    ss_init(&seenL, 1 << 10); ss_init(&seenP, 1 << 8);
    search();
    ss_free(&seenL); ss_free(&seenP);
    if (planted_hit == 1) found++; else if (planted_hit == 2) viaH++; else if (planted_hit == 3) viaA++;
    else { miss++; printf("Kontrolle: gepflanzter Raum NICHT gefunden (Anker %d, Versuch %d)\n", k, it); }
  }
  planted_on = 0; no_test = 0; memset(&planted, 0, sizeof planted);
  printf("Kontrolle Rang %d, Anker %d, Variante %d: %d gepflanzte Raeume, %d direkt gefunden, %d ueber volle Hyperebene (Gerade), %d ueber volle Gruppe, %d verfehlt\n",
         RANK, k, variant, tried, found, viaH, viaA, miss);
}

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "Aufruf siehe Kopf\n"); return 1; }
  init_all(); alloc_all();
  if (getenv("FORTSCHRITT")) progress = atoi(getenv("FORTSCHRITT"));
  int nn = 0; for (int k = 1; k < nOrb; k++) nn += nonorth[k];
  printf("Paarbahnen %d, nichtorthogonal %d\n", nOrb - 1, nn);
  if (getenv("REGELN")) { const char *r = getenv("REGELN"); rule_d = !!strchr(r, 'D'); rule_s = !!strchr(r, 'G'); rule_S = !!strchr(r, 'S'); rule_k = !!strchr(r, 'K'); }
  if (!strcmp(argv[1], "selbsttest")) { selftest(); return 0; }
  if (!strcmp(argv[1], "stab")) { for (int k = 1; k < nOrb; k++) if (nonorth[k]) { anchor_setup(k); anchor_stab(); printf("%d %d\n", k, nstab); } return 0; }
  if (!strcmp(argv[1], "kontrolle")) { RANK = UR = atoi(argv[2]); control(atoi(argv[3]), atoi(argv[4]), atoi(argv[5]), argc > 6 ? atoi(argv[6]) : 0); return 0; }
  if (!strcmp(argv[1], "stichprobe")) {
    RANK = UR = atoi(argv[2]); int step = atoi(argv[3]), idx = 0; double tot = 0; no_test = 1;
    long long fr = 0, pl = 0, ln = 0, sp = 0;
    for (int k = 1; k < nOrb; k++) if (nonorth[k]) { if (idx++ % step) continue;
      long long f0 = st_frames, p0 = st_final, l0 = st_lines, s0 = st_spaces;
      clock_t t0 = clock(); run_anchor(k); tot += (double)(clock() - t0) / CLOCKS_PER_SEC;
      fr += st_frames - f0; pl += st_final - p0; ln += st_lines - l0; sp += st_spaces - s0; }
    fprintf(stderr, "Stichprobe Rang %d, jede %d-te Bahn: %.1f s, Rahmen %lld, Geraden %lld, Endstufen %lld, Kandidatenraeume %lld; Hochrechnung %.0f CPU-s, %lld Rahmen, %lld Endstufen\n",
            RANK, step, tot, fr, ln, pl, sp, tot * step, fr * step, pl * step);
    return 0; }
  if (!strcmp(argv[1], "raum")) {
    RANK = UR = atoi(argv[2]); int k = atoi(argv[3]); anchor_setup(k); anchor_pairs(); ss_init(&seenU, 1 << 10);
    run_frame(atoi(argv[4]), atoi(argv[5]));
    printf("Summe: Raeume %lld, klein %lld, Rang<R %lld, Fixpunkt %lld, Rahmen %lld, Kern %lld, Breite %lld, UEBERLEBEND %lld\n",
           st.spaces, st.small, st.rank, st.fix, st.frame, st.core, st.breadth, st.surv); return 0; }
  int first = 2;
  if (!strcmp(argv[1], "run")) { RANK = UR = argc > 4 ? atoi(argv[4]) : 6;
    int rest = atoi(argv[2]), mod = atoi(argv[3]), idx = 0;
    for (int k = 1; k < nOrb; k++) if (nonorth[k]) { if (idx++ % mod == rest) run_anchor(k); }
  } else {
    if (!strcmp(argv[1], "schaetz")) no_test = 1;
    RANK = UR = atoi(argv[first]);
    for (int i = first + 1; i < argc; i++) { int k = atoi(argv[i]); if (!nonorth[k]) { printf("Bahn %d orthogonal\n", k); continue; } run_anchor(k); }
  }
  printf("Summe Rang %d: Rahmen %lld (symmetrisch uebersprungen %lld), sofort tot %lld, Geraden %lld, Endstufen %lld, Gruppen voll %lld, Hyperebenen voll %lld, Kandidatenraeume %lld (Besuche %lld)"
         " | klein %lld, Rang<R %lld, Fixpunkt %lld, Rahmen %lld, Kern %lld, Breite %lld, UEBERLEBEND %lld\n",
         RANK, st_frames, st_symskip, st_dead0, st_lines, st_final, st_afull, st_hfull, st_spaces, st.spaces, st.small, st.rank, st.fix, st.frame, st.core, st.breadth, st.surv);
  return 0;
}
