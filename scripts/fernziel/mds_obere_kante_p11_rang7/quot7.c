/* Obere MDS-Kante p = 11, Halbkreuzproblem: Raeume U ueber dem ungeraden Raum U_odd(3),
 * Regel G (gewichtete Summen) in Koordinaten des Quotienten Q = W / U_odd.
 *
 * Bezeichnungen wie MDS_OBERE_KANTE_P11_RANG6_OPUS.md.  Permutationen normiert l(0)=0, l(1)=1,
 * gepackt (5 Bit je Stelle).  U_odd(3) = { l : l(3+t) + l(3-t) = 2 l(3), t = 1..5 }, dim 5.
 * Quotientensignatur sig(l) = ( l(3+t) + l(3-t) - 2 l(3) )_{t=1..5}, Summe 0, also Q = F_11^4,
 * projektiv PG(3,11) mit 1464 Punkten ("Klassen").  Klasse -1 = U_odd.
 *
 * Aufruf (Regeln ueber REGELN aus D, G, K; Vorgabe G):
 *   quot7 klassen k...                Klassenstatistik; Anker k in U_odd?; Ankerstabilisator in Stab(U_odd)
 *   quot7 ankerliste                  nichtorthogonale Anker mit (X, Y) in einem ungeraden Raum
 *   quot7 deckung k...                Ankerforderungen (550) allein in U_odd(3) gedeckt?
 *   quot7 ziele k [D t]               Stuetzen der Ankerziele: U_odd-intern und je Faser (Lemma Q)
 *   quot7 lokal6 k teil modul         Stufe 1 fuer alle Punkte c (Rang 6), Bahnen unter dem Ankerstabilisator
 *   quot7 lokal7 k teil modul         Stufe 1 (mit STUFE=2: Stufe 2) fuer Geradenbahnen (Rang 7)
 *   quot7 spann2 k c...               Stufe 2 auf dem Spann der Klassen;  quot7 alle k [c...]: Stufe 2, C = alle
 *   quot7 fix k c...                  exakter Fixpunkt in U = U_odd + Spann der Klassen (Rang <= 7)
 *   quot7 fixh k h...                 exakter Fixpunkt in U = {h...}^perp (h als 11 Ziffern 0..A)
 *   quot7 rang6 k von bis             exakter Fixpunkt (langsame Fassung) fuer die Punkte von..bis-1
 *   quot7 rang7 k teil modul [lim]    exakter Fixpunkt fuer Geradenbahnen (RANG7E=e1,e2,... einzeln)
 *   quot7 dichte k R n seed           zufaellige Raeume vom Rang R durch L: ungedeckte Ankerforderungen
 *   quot7 start k R nraum npaar seed o  Anteil sofort an G fallender Paare (o = 1: U ueber U_odd)
 * Stufe 1/2 und exakter Fixpunkt: Bericht MDS_OBERE_KANTE_P11_RANG7_OPUS.md, §3-§4.
 * Exit-Code != 0 bei jedem nicht behandelten Fall (Korrektur K2).
 * Nur libc, C99 (gnu99).  Ausgabe deterministisch; Zeiten nur auf stderr. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define P 11
#define NP 362880
#define ND 55
#define NCL 1464
typedef uint64_t V;
static V ONES, HIGH;
static int inv[P], fact[11];
static int DA[ND], DB[ND];
static void die(const char *m) { fprintf(stderr, "ABBRUCH: %s\n", m); printf("ABBRUCH: %s\n", m); fflush(stdout); exit(3); }

static inline int fld(V x, int i) { return (int)((x >> (5 * i)) & 31); }
static inline V vadd(V x, V y) { V s = x + y, c = ((s + 5 * ONES) & HIGH) >> 4; return s - 11 * c; }
static inline V vmul(V x, int t) { V r = 0; t %= P; if (t < 0) t += P;
  for (; t; t >>= 1, x = vadd(x, x)) if (t & 1) r = vadd(r, x); return r; }
static inline V vsub(V x, V y) { return vadd(x, vmul(y, 10)); }
static inline int fnz(V x) { return __builtin_ctzll(x) / 5; }
static inline V vnorm(V x) { return x ? vmul(x, inv[fld(x, fnz(x))]) : 0; }
static inline int ev(V x, int d) { return (fld(x, DB[d]) - fld(x, DA[d]) + P) % P; }
static int dotp(V x, V y) { int s = 0; for (int i = 0; i < P; i++) s += fld(x, i) * fld(y, i); return s % P; }

/* ---------- Permutationen, Codes, Paarbahnen (Nummerierung wie rang5.c / rang6.c) ---------- */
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
static int rel(V u, V v) { V w = 0; for (int i = 0; i < P; i++) w |= (V)fld(v, i) << (5 * fld(u, i)); return orb[code_of(w)]; }
static int *par;
static int find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void init_all(void) {
  for (int i = 0; i < P; i++) ONES |= (V)1 << (5 * i);
  HIGH = ONES << 4;
  for (int i = 1; i < P; i++) for (int j = 1; j < P; j++) if (i * j % P == 1) inv[i] = j;
  fact[0] = 1; for (int i = 1; i < 11; i++) fact[i] = fact[i - 1] * i;
  int d = 0; for (int a = 0; a < P; a++) for (int b = a + 1; b < P; b++) { DA[d] = a; DB[d] = b; d++; }
  par = malloc(sizeof(int) * NP);
  for (int c = 0; c < NP; c++) { pv[c] = decode(c); par[c] = c; if (code_of(pv[c]) != c) die("Code"); }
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

/* ---------- Quotient W / U_odd(3) ---------- */
static int cls[NP];          /* -1: in U_odd, sonst Klasse 0..1463 */
static int8_t alp[NP];       /* sig(z) = alp * csig[cls] */
static int csig[NCL][5];     /* Klassenvertreter, erste Nichtnull = 1 */
static int cid[161051];      /* normierter Signaturcode -> Klasse */
static int fsz[NCL], *fmem[NCL];
static int nodd, oddl[400];
static void sig_of(V x, int *s) { int c = fld(x, 3); for (int t = 1; t <= 5; t++) s[t - 1] = (fld(x, (3 + t) % P) + fld(x, (3 - t + P) % P) + 2 * (P - c)) % P; }
static int scode(const int *s) { int c = 0; for (int i = 4; i >= 0; i--) c = c * 11 + s[i]; return c; }
static void init_quot(void) {
  int n = 0;
  for (int c = 0; c < 161051; c++) cid[c] = -1;
  for (int c = 1; c < 161051; c++) { int s[5], x = c, sum = 0; for (int i = 0; i < 5; i++) { s[i] = x % 11; x /= 11; sum += s[i]; }
    if (sum % P) continue; int f = 0; while (!s[f]) f++; if (s[f] != 1) continue;
    for (int i = 0; i < 5; i++) csig[n][i] = s[i]; cid[c] = n++; }
  if (n != NCL) die("Klassenzahl");
  nodd = 0; memset(fsz, 0, sizeof fsz);
  for (int c = 0; c < NP; c++) { int s[5]; sig_of(pv[c], s); int f = 0; while (f < 5 && !s[f]) f++;
    if (f == 5) { cls[c] = -1; alp[c] = 0; if (nodd >= 400) die("U_odd"); oddl[nodd++] = c; continue; }
    int a = s[f], l = inv[a], t[5]; for (int i = 0; i < 5; i++) t[i] = s[i] * l % P;
    int k = cid[scode(t)]; if (k < 0) die("Signatur"); cls[c] = k; alp[c] = (int8_t)a; fsz[k]++; }
  for (int k = 0; k < NCL; k++) { fmem[k] = malloc(sizeof(int) * (fsz[k] + 1)); fsz[k] = 0; }
  for (int c = 0; c < NP; c++) if (cls[c] >= 0) fmem[cls[c]][fsz[cls[c]]++] = c;
}
/* Klassenindizes des von m Quotientenvektoren (je 5 Koordinaten, Summe 0) aufgespannten projektiven Raums */
static int span_classes(int (*g)[5], int m, int *out) {
  int n = 0; static char seen[NCL]; memset(seen, 0, sizeof seen);
  int tot = 1; for (int i = 0; i < m; i++) tot *= P;
  for (int c = 1; c < tot; c++) { int s[5] = { 0 }, x = c;
    for (int i = 0; i < m; i++) { int a = x % P; x /= P; for (int j = 0; j < 5; j++) s[j] = (s[j] + a * g[i][j]) % P; }
    int f = 0; while (f < 5 && !s[f]) f++; if (f == 5) continue;
    int l = inv[s[f]]; for (int j = 0; j < 5; j++) s[j] = s[j] * l % P;
    int k = cid[scode(s)]; if (k < 0) die("span"); if (!seen[k]) { seen[k] = 1; out[n++] = k; } }
  return n;
}

/* ---------- Anker ---------- */
static V X, Y; static int K; static char cand[NP];
static int pair_ok(int i, int j) { return dotp(pv[i], pv[j]) == 0 || rel(pv[i], pv[j]) >= K; }
static void anchor_setup(int k) {
  K = k; X = pv[0]; Y = pv[rep[k]];
  for (int c = 0; c < NP; c++) { V z = pv[c];
    cand[c] = (c != 0 && c != rep[k] && (dotp(X, z) == 0 || orb[c] >= k) && (dotp(Y, z) == 0 || rel(Y, z) >= k)); }
}
/* Stellenpermutationen sg mit sg(U_odd) = U_odd und {X, Y} projektiv fest; Wirkung auf die Klassen */
static int nst, stp[64][P], stcl[64][NCL];
static int apply_perm(int c, const int *sg) { int z[P]; for (int i = 0; i < P; i++) z[i] = fld(pv[c], sg[i]); return code_of(normal_arr(z)); }
static void anchor_stab(void) {
  nst = 0; int y[P]; for (int i = 0; i < P; i++) y[i] = fld(Y, i);
  for (int sw = 0; sw < 2; sw++) for (int a = 1; a < P; a++) for (int b = 0; b < P; b++) {
    int sg[P]; for (int i = 0; i < P; i++) sg[i] = sw ? (a * y[i] + b) % P : (a * i + b) % P;
    int cx = apply_perm(0, sg), cy = apply_perm(rep[K], sg);
    if (!((cx == 0 && cy == rep[K]) || (cx == rep[K] && cy == 0))) continue;
    int ok = 1; for (int i = 0; i < nodd && ok; i++) ok = cls[apply_perm(oddl[i], sg)] == -1;
    if (!ok) continue;
    if (nst >= 64) die("Stabilisator");
    memcpy(stp[nst], sg, sizeof sg);
    for (int k = 0; k < NCL; k++) { int r = fmem[k][0]; stcl[nst][k] = cls[apply_perm(r, sg)];
      for (int i = 1; i < fsz[k]; i++) if (cls[apply_perm(fmem[k][i], sg)] != stcl[nst][k]) die("Klassenwirkung"); }
    nst++;
  }
}

/* ---------- Fixpunkt ---------- */
typedef struct { V *k; int *v; unsigned *s; unsigned cur; size_t n; } TH;
static TH th;
static void th_init(TH *h, size_t n) { h->n = n; h->k = malloc(n * 8); h->v = malloc(n * sizeof(int)); h->s = calloc(n, sizeof(unsigned)); h->cur = 1; }
static inline void th_clear(TH *h) { h->cur++; if (!h->cur) { memset(h->s, 0, h->n * sizeof(unsigned)); h->cur = 1; } }
static inline size_t th_slot(const TH *h, V key) { size_t i = (size_t)((key * 0x9E3779B97F4A7C15ULL) >> 20) & (h->n - 1);
  while (h->s[i] == h->cur && h->k[i] != key) i = (i + 1) & (h->n - 1); return i; }
static inline int th_get(const TH *h, V key) { size_t i = th_slot(h, key); return h->s[i] == h->cur ? h->v[i] : -1; }
static inline void th_put(TH *h, V key, int v) { size_t i = th_slot(h, key); h->k[i] = key; h->v[i] = v; h->s[i] = h->cur; }
static int rule_d = 0, rule_g = 1, rule_k = 0;
#define MAXN 10000
#define MAXP 10500
static char *ALIVE;
#define AL(i, j) ALIVE[(size_t)(i) * MAXN + (j)]
static int Vx[MAXN], nVx; static char vivo[MAXN];
static V *img; static int *cnt;
static long long fp_ops;
/* Ergebnis: 0 Ankerpaar (oder X, Y) faellt; 1 Fixpunkt erreicht.  *runde, *dd, *tt: Ort des Falls */
static int fixpoint(const int *Pl, int nP, int *runde, int *dd, int *tt, int *restpaare) {
  int n = 0;
  for (int i = 0; i < nP; i++) if (Pl[i] == 0 || Pl[i] == rep[K] || cand[Pl[i]]) { if (n >= MAXN) die("MAXN"); Vx[n++] = Pl[i]; }
  if (nP > MAXP) die("MAXP");
  nVx = n;
  int iX = -1, iY = -1;
  for (int i = 0; i < n; i++) { if (Vx[i] == 0) iX = i; if (Vx[i] == rep[K]) iY = i; vivo[i] = 1; }
  if (iX < 0 || iY < 0) die("Anker nicht im Raum");
  for (int i = 0; i < n; i++) { AL(i, i) = 0; for (int j = i + 1; j < n; j++) AL(i, j) = AL(j, i) = (char)pair_ok(Vx[i], Vx[j]); }
  if (!AL(iX, iY)) die("Ankerpaar unzulaessig");
  static V Z[MAXN], PZ[MAXP];
  int changed = 1, round = 0;
  while (changed) {
    changed = 0; round++;
    for (int d = 0; d < ND; d++) {
      int a = DA[d];
      for (int i = 0; i < n; i++) { V z = pv[Vx[i]]; z = vsub(z, vmul(ONES, fld(z, a))); Z[i] = vmul(z, inv[ev(pv[Vx[i]], d)]); }
      for (int i = 0; i < nP; i++) { V z = pv[Pl[i]]; z = vsub(z, vmul(ONES, fld(z, a))); PZ[i] = vmul(z, inv[ev(pv[Pl[i]], d)]); }
      for (int t = 1; t <= 6; t++) {
        if ((t == 1 && !rule_d) || (t > 1 && !rule_g)) continue;
        th_clear(&th);
        for (int i = 0; i < nP; i++) th_put(&th, PZ[i] | (1ULL << 60), 1);
        int nk = 0; size_t ni = 0;
        for (int i = 0; i < n; i++) if (vivo[i]) for (int j = i + 1; j < n; j++) if (AL(i, j))
          for (int o = 0; o < 2; o++) {
            V x = o ? Z[j] : Z[i], yv = o ? Z[i] : Z[j];
            V w = t == 1 ? vsub(x, yv) : vadd(vmul(x, 1 - t + P), vmul(yv, t));
            img[ni++] = w;
            int c = th_get(&th, w); if (c < 0) { c = nk++; if (nk >= (1 << 25)) die("nk"); cnt[c] = 0; th_put(&th, w, c); }
            cnt[c]++;
          }
        fp_ops += (long long)ni;
        int need = (t == 1) ? 2 : (t == 6 ? 3 : 2);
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
        if (!AL(iX, iY)) { *runde = round; *dd = d; *tt = t; *restpaare = -1; return 0; }
      }
    }
    if (rule_k) {
      static int deg[MAXN];
      for (int i = 0; i < n; i++) { deg[i] = 0; if (vivo[i]) for (int j = 0; j < n; j++) if (j != i && vivo[j] && AL(i, j)) deg[i]++; }
      for (int i = 0; i < n; i++) if (vivo[i] && deg[i] < 9) { vivo[i] = 0; changed = 1; for (int j = 0; j < n; j++) AL(i, j) = AL(j, i) = 0; }
      if (!vivo[iX] || !vivo[iY]) { *runde = round; *dd = -1; *tt = 0; *restpaare = -1; return 0; }
    }
  }
  int rp = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) rp += AL(i, j);
  *runde = round; *dd = -1; *tt = 0; *restpaare = rp;
  return 1;
}
/* Permutationsliste von U = U_odd + Fasern der Klassen cl[0..m-1] */
static int build_P(const int *cl, int m, int *Pl) {
  int n = 0; for (int i = 0; i < nodd; i++) Pl[n++] = oddl[i];
  for (int j = 0; j < m; j++) for (int i = 0; i < fsz[cl[j]]; i++) { if (n >= MAXP) die("MAXP"); Pl[n++] = fmem[cl[j]][i]; }
  return n;
}
static void read_rules(void) {
  const char *r = getenv("REGELN"); if (!r) r = "G";
  rule_d = !!strchr(r, 'D'); rule_g = !!strchr(r, 'G'); rule_k = !!strchr(r, 'K');
  if (strspn(r, "DGK") != strlen(r)) die("REGELN nur aus D, G, K");
}
static void alloc_fix(void) {
  ALIVE = malloc((size_t)MAXN * MAXN); img = malloc(sizeof(V) * (size_t)MAXN * MAXN); cnt = malloc(sizeof(int) * (1 << 25));
  th_init(&th, 1 << 25);
  if (!ALIVE || !img || !cnt) die("Speicher");
}

/* ---------- Deckung der Ankerforderungen innerhalb von U_odd ---------- */
static void deckung(int k) {
  anchor_setup(k);
  if (cls[0] != -1 || cls[rep[k]] != -1) { printf("Anker %d: Ankerpaar nicht in U_odd(3)\n", k); return; }
  int mind = 1 << 30, nreq = 0, ncov = 0;
  for (int d = 0; d < ND; d++) {
    V Zo[400]; char vx[400]; int no = 0;
    for (int i = 0; i < nodd; i++) { int c = oddl[i]; vx[no] = (c == 0 || c == rep[k] || cand[c]); V z = pv[c]; z = vsub(z, vmul(ONES, fld(z, DA[d]))); Zo[no++] = vmul(z, inv[ev(pv[c], d)]); }
    V x0 = X, y0 = Y; x0 = vmul(vsub(x0, vmul(ONES, fld(x0, DA[d]))), inv[ev(X, d)]); y0 = vmul(vsub(y0, vmul(ONES, fld(y0, DA[d]))), inv[ev(Y, d)]);
    for (int t = 1; t < P; t++) {
      V w = t == 1 ? vsub(x0, y0) : vadd(vmul(x0, 1 - t + P), vmul(y0, t));
      int c = 0;
      for (int i = 0; i < no; i++) if (vx[i]) for (int j = 0; j < no; j++) if (j != i && vx[j]) {
        V u = t == 1 ? vsub(Zo[i], Zo[j]) : vadd(vmul(Zo[i], 1 - t + P), vmul(Zo[j], t));
        if (u == w && pair_ok(oddl[i], oddl[j])) c++; }
      int need = t == 1 ? 2 : (2 * t % P == 1 ? 3 : 2);
      nreq++; if (c >= need) ncov++; if (c - need < mind) mind = c - need;
    }
  }
  printf("Anker %d: Ankerforderungen (55 D x 10 Punkte) in U_odd gedeckt: %d von %d, kleinster Ueberschuss %d\n", k, ncov, nreq, mind);
}


/* ---------- Stuetzen der Ankerziele: U_odd-intern und je Faser (Lemma Q) ---------- */
static V *NZ;          /* normierte Permutationen an D (alle NP) */
static TH gh;          /* normierter Vektor -> Permutationscode */
static void norm_all(int d) {
  for (int c = 0; c < NP; c++) { V z = pv[c]; z = vsub(z, vmul(ONES, fld(z, DA[d]))); NZ[c] = vmul(z, inv[ev(pv[c], d)]); }
  th_clear(&gh); for (int c = 0; c < NP; c++) th_put(&gh, NZ[c], c);
}
static int ok_vertex(int c) { return c == 0 || c == rep[K] || cand[c]; }
static void ziele(int k, int dsel, int tsel) {
  anchor_setup(k);
  NZ = malloc(sizeof(V) * NP); th_init(&gh, 1 << 20);
  static int fc[NCL];
  long long totf = 0; int mnc = 1 << 30, mxc = 0, mno = 1 << 30;
  for (int d = 0; d < ND; d++) {
    if (dsel >= 0 && d != dsel) continue;
    norm_all(d);
    for (int t = 1; t < P; t++) {
      if (tsel >= 0 && t != tsel) continue;
      V w = t == 1 ? vsub(NZ[0], NZ[rep[k]]) : vadd(vmul(NZ[0], 1 - t + P), vmul(NZ[rep[k]], t));
      memset(fc, 0, sizeof fc); int nodds = 0, nf = 0, ncl = 0;
      for (int c = 0; c < NP; c++) { if (!ok_vertex(c)) continue;
        V y = t == 1 ? vsub(NZ[c], w) : vmul(vsub(w, vmul(NZ[c], 1 - t + P)), inv[t]);
        int j = th_get(&gh, y); if (j < 0 || j == c || !ok_vertex(j) || !pair_ok(c, j)) continue;
        if (cls[c] != cls[j]) die("Lemma Q verletzt");
        if (cls[c] < 0) nodds++; else { if (!fc[cls[c]]) ncl++; fc[cls[c]]++; nf++; } }
      totf += ncl; if (ncl < mnc) mnc = ncl; if (ncl > mxc) mxc = ncl; if (nodds < mno) mno = nodds;
      if (dsel >= 0) { printf("Ziel D=%d t=%d: U_odd-Stuetzen (geordnet, inkl. Anker) %d, Faserstuetzen %d in %d Klassen:", d, t, nodds, nf, ncl);
        for (int c = 0; c < NCL; c++) if (fc[c]) printf(" %d:%d", c, fc[c]); printf("\n"); }
    }
  }
  printf("Anker %d: Klassen (von 1464) mit Faserstuetze je Ankerziel: min %d, max %d, Mittel %.2f; U_odd-Stuetzen (geordnet, inkl. Anker) min %d\n", k, mnc, mxc, (double)totf / (dsel >= 0 ? 1 : 550), mno);
}

/* ---------- Dichte: zufaellige Raeume U vom Rang R mit L = <X, Y> in U (U = H^perp, H in L^perp) ---------- */
static uint64_t rs = 88172645463325252ULL;
static uint64_t xr(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void dichte(int k, int R, int ns, int seed) {
  anchor_setup(k); rs ^= (uint64_t)seed * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 10; i++) xr();
  int m = 9 - R; static int Pl[NP]; static V Zn[NP]; TH vh; th_init(&vh, 1 << 20);
  int hist[552] = { 0 }; double sumP = 0, sumC = 0, sumS = 0; long long nsup = 0;
  for (int s = 0; s < ns; s++) {
    int h[8][P]; int got = 0;
    while (got < m) {
      int x[P], sum = 0; for (int i = 0; i < P - 1; i++) { x[i] = (int)(xr() % P); sum += x[i]; } x[P - 1] = (P - sum % P) % P;
      int a = 0, b = 0; for (int i = 0; i < P; i++) { a += x[i] * fld(X, i); b += x[i] * fld(Y, i); }
      if (a % P || b % P) continue;
      /* Unabhaengigkeit modulo Konstanten: Rang von (h_0..h_got, 1) pruefen */
      int M[9][P], r = 0; for (int j = 0; j < got; j++) memcpy(M[j], h[j], sizeof M[j]); memcpy(M[got], x, sizeof x); for (int i = 0; i < P; i++) M[got + 1][i] = 1;
      int rows = got + 2;
      for (int col = 0; col < P && r < rows; col++) { int pr = -1; for (int i = r; i < rows; i++) if (M[i][col] % P) { pr = i; break; } if (pr < 0) continue;
        int tmp[P]; memcpy(tmp, M[pr], sizeof tmp); memcpy(M[pr], M[r], sizeof tmp); memcpy(M[r], tmp, sizeof tmp);
        int iv = inv[M[r][col] % P]; for (int i = 0; i < P; i++) M[r][i] = M[r][i] * iv % P;
        for (int i = 0; i < rows; i++) if (i != r && M[i][col] % P) { int f = M[i][col] % P; for (int q = 0; q < P; q++) M[i][q] = ((M[i][q] - f * M[r][q]) % P + P) % P; }
        r++; }
      if (r < rows) continue;
      memcpy(h[got++], x, sizeof x);
    }
    int n = 0, nc = 0;
    for (int c = 0; c < NP; c++) { int ok = 1; for (int j = 0; j < m && ok; j++) { int a = 0; for (int i = 0; i < P; i++) a += h[j][i] * fld(pv[c], i); ok = a % P == 0; }
      if (ok) { Pl[n++] = c; nc += ok_vertex(c); } }
    if (!ok_vertex(0) || !ok_vertex(rep[k])) die("Anker");
    int unc = 0;
    for (int d = 0; d < ND; d++) {
      th_clear(&vh); int nv = 0; static int vl[NP];
      for (int i = 0; i < n; i++) if (ok_vertex(Pl[i])) { int c = Pl[i]; V z = pv[c]; z = vsub(z, vmul(ONES, fld(z, DA[d]))); Zn[nv] = vmul(z, inv[ev(pv[c], d)]); th_put(&vh, Zn[nv], nv); vl[nv++] = c; }
      V x0 = vmul(vsub(X, vmul(ONES, fld(X, DA[d]))), inv[ev(X, d)]), y0 = vmul(vsub(Y, vmul(ONES, fld(Y, DA[d]))), inv[ev(Y, d)]);
      for (int t = 1; t < P; t++) {
        V w = t == 1 ? vsub(x0, y0) : vadd(vmul(x0, 1 - t + P), vmul(y0, t));
        int cntp = 0;
        for (int i = 0; i < nv; i++) { V y = t == 1 ? vsub(Zn[i], w) : vmul(vsub(w, vmul(Zn[i], 1 - t + P)), inv[t]);
          int j = th_get(&vh, y); if (j < 0 || j == i) continue; if ((vl[i] == 0 && vl[j] == rep[k]) || (vl[i] == rep[k] && vl[j] == 0)) continue;
          if (pair_ok(vl[i], vl[j])) cntp++; }
        nsup += cntp; if (!cntp) unc++;
      }
    }
    hist[unc]++; sumP += n; sumC += nc;
    if (unc == 0) { int inu = 1; for (int i = 0; i < nodd && inu; i++) { int ok = 1; for (int j = 0; j < m && ok; j++) { int a = 0; for (int q = 0; q < P; q++) a += h[j][q] * fld(pv[oddl[i]], q); ok = a % P == 0; } inu = ok; }
      printf("  DECKT ALLES: Stichprobe %d, |P| %d, U_odd(3) in U: %s, h =", s, n, inu ? "ja" : "nein");
      for (int j = 0; j < m; j++) { printf(" "); for (int q = 0; q < P; q++) printf("%c", "0123456789A"[h[j][q]]); } printf("\n"); }
  }
  (void)sumS;
  printf("Dichte Anker %d, Rang %d, %d Stichproben (Seed %d): mittlere |P| %.1f, Ecken %.1f, mittlere Stuetzen je Ankerforderung %.2f\n", k, R, ns, seed, sumP / ns, sumC / ns, (double)nsup / ns / 550);
  printf("  ungedeckte Ankerforderungen (Anzahl: Raeume):"); for (int i = 0; i < 552; i++) if (hist[i]) printf(" %d:%d", i, hist[i]); printf("\n");
}

/* ---------- Reiner U_odd-Fixpunkt mit Faserblockade (Folgerung aus Lemma Q) ----------
 * Loeschbar sind nur Paare in U_odd.  Ziele liegen in U_odd; nach Lemma Q stuetzen sie im Raum
 * U = U_odd + Fasern(C) ausser U_odd-Paaren nur Paare derselben Faser c in C.  Diese werden als
 * unloeschbar gezaehlt.  Faellt das Ankerpaar, so faellt es im exakten Fixpunkt jedes solchen U. */
static TH fh;                       /* (w, t) -> Faserstuetzen */
static int fcn[1 << 22], nfk;
static int ovx[400], no;            /* U_odd-Ecken */
static void odd_vertices(void) { no = 0; for (int i = 0; i < nodd; i++) if (ok_vertex(oddl[i])) ovx[no++] = oddl[i]; }
static char *fpok[NCL];             /* pair_ok fuer Faserpaare (Kandidaten), je Klasse fsz^2 */
static void fiber_pairs(int c) {
  if (fpok[c]) return; int n = fsz[c]; fpok[c] = malloc((size_t)n * n);
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { int a = fmem[c][i], b = fmem[c][j];
    fpok[c][i * n + j] = (char)(i != j && ok_vertex(a) && ok_vertex(b) && (i > j ? fpok[c][j * n + i] : pair_ok(a, b))); }
}
static long long lk_stat_rounds;
static int lokal_fix(const int *C, int nC, int *runde, int *dd, int *tt) {
  int n = no;
  static char A[400][400]; static V Z[400], PZ[400];
  int iX = -1, iY = -1;
  for (int i = 0; i < n; i++) { if (ovx[i] == 0) iX = i; if (ovx[i] == rep[K]) iY = i; }
  for (int i = 0; i < n; i++) { A[i][i] = 0; for (int j = i + 1; j < n; j++) A[i][j] = A[j][i] = (char)pair_ok(ovx[i], ovx[j]); }
  for (int j = 0; j < nC; j++) fiber_pairs(C[j]);
  /* Faserstuetzen je D vorberechnen: Tabelle je D waere gross; daher D-weise neu (Kosten ~ Faserpaare) */
  int changed = 1, round = 0;
  static V FZ[800]; static int8_t rho[800];
  while (changed) {
    changed = 0; round++;
    for (int d = 0; d < ND; d++) {
      int a = DA[d];
      for (int i = 0; i < n; i++) { V z = pv[ovx[i]]; z = vsub(z, vmul(ONES, fld(z, a))); Z[i] = vmul(z, inv[ev(pv[ovx[i]], d)]); }
      for (int i = 0; i < nodd; i++) { V z = pv[oddl[i]]; z = vsub(z, vmul(ONES, fld(z, a))); PZ[i] = vmul(z, inv[ev(pv[oddl[i]], d)]); }
      th_clear(&fh); nfk = 0;
      for (int j = 0; j < nC; j++) { int c = C[j], m = fsz[c];
        for (int i = 0; i < m; i++) { int u = fmem[c][i]; V z = pv[u]; z = vsub(z, vmul(ONES, fld(z, a))); int e = ev(pv[u], d); FZ[i] = vmul(z, inv[e]); rho[i] = (int8_t)(alp[u] * inv[e] % P); }
        for (int i = 0; i < m; i++) for (int l = 0; l < m; l++) if (fpok[c][i * m + l]) {
          int ru = rho[i], rv = rho[l], t; V w;
          if (ru == rv) { if (!rule_d) continue; t = 1; w = vsub(FZ[i], FZ[l]); }
          else { t = ru * inv[(ru - rv + P) % P] % P; if (t > 6) continue; w = vadd(vmul(FZ[i], 1 - t + P), vmul(FZ[l], t)); }
          V key = w | ((V)t << 56); int k = th_get(&fh, key);
          if (k < 0) { k = nfk++; if (nfk >= (1 << 22)) die("nfk"); fcn[k] = 0; th_put(&fh, key, k); }
          fcn[k]++; } }
      for (int t = 1; t <= 6; t++) {
        if ((t == 1 && !rule_d) || (t > 1 && !rule_g)) continue;
        th_clear(&th);
        for (int i = 0; i < nodd; i++) th_put(&th, PZ[i] | (1ULL << 60), 1);
        int nk = 0;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (A[i][j]) for (int o = 0; o < 2; o++) {
          V x = o ? Z[j] : Z[i], yv = o ? Z[i] : Z[j];
          V w = t == 1 ? vsub(x, yv) : vadd(vmul(x, 1 - t + P), vmul(yv, t));
          int c = th_get(&th, w); if (c < 0) { c = nk++; cnt[c] = 0; th_put(&th, w, c); } cnt[c]++; }
        int need = (t == 1) ? 2 : (t == 6 ? 3 : 2);
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (A[i][j]) {
          int bad = 0;
          for (int o = 0; o < 2 && !bad; o++) {
            V x = o ? Z[j] : Z[i], yv = o ? Z[i] : Z[j];
            V w = t == 1 ? vsub(x, yv) : vadd(vmul(x, 1 - t + P), vmul(yv, t));
            if (t > 1 && th_get(&th, w | (1ULL << 60)) >= 0) continue;
            int f = th_get(&fh, w | ((V)t << 56)); int tot = cnt[th_get(&th, w)] + (f >= 0 ? fcn[f] : 0);
            if (tot < need) bad = 1; }
          if (bad) { A[i][j] = A[j][i] = 0; changed = 1; }
        }
        if (!A[iX][iY]) { *runde = round; *dd = d; *tt = t; lk_stat_rounds += round; return 0; }
      }
    }
  }
  *runde = round; *dd = -1; *tt = 0; lk_stat_rounds += round;
  return 1;
}
/* Geraden von PG(3,11) als sortierte Klassenlisten; Bahnen unter dem Ankerstabilisator */
static int line_cls(int c1, int c2, int *out) { int g[2][5]; memcpy(g[0], csig[c1], sizeof g[0]); memcpy(g[1], csig[c2], sizeof g[1]);
  int n = span_classes(g, 2, out); for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (out[j] < out[i]) { int t = out[i]; out[i] = out[j]; out[j] = t; } return n; }
static int cmp12(const void *a, const void *b) { return memcmp(a, b, 12 * sizeof(int)); }
static int nlines; static int (*lines)[12];
static void all_lines(void) {
  lines = malloc(sizeof(int[12]) * 20000); nlines = 0;
  for (int c1 = 0; c1 < NCL; c1++) for (int c2 = c1 + 1; c2 < NCL; c2++) { int l[12]; if (line_cls(c1, c2, l) != 12) die("Gerade");
      if (l[0] == c1 && l[1] == c2) { if (nlines >= 20000) die("Geraden"); memcpy(lines[nlines++], l, sizeof l); } }
  if (nlines != 16226) die("Geradenzahl");
}
/* kanonischer Vertreter: kleinste Bildliste unter dem Stabilisator */
static int is_canon(const int *l) {
  for (int s = 1; s < nst; s++) { int m[12]; for (int i = 0; i < 12; i++) m[i] = stcl[s][l[i]];
    for (int i = 0; i < 12; i++) for (int j = i + 1; j < 12; j++) if (m[j] < m[i]) { int t = m[i]; m[i] = m[j]; m[j] = t; }
    if (memcmp(m, l, sizeof m) < 0) return 0; }
  return 1;
}

/* ---------- Stufe 2: U_odd-Ziel-Fixpunkt ----------
 * Loeschbar: U_odd-Paare (alle ihre Ziele liegen in U_odd) und Faserpaare {u, v} einer Klasse c in C,
 * diese aber nur ueber ihre U_odd-Ziele (je D genau ein t, Lemma Q c).  Nach Lemma Q b stuetzen
 * U_odd-Ziele nur U_odd-Paare und Faserpaare: die Zaehlung ist exakt bis auf Faserpaare aus Klassen
 * in C ausserhalb des Raums (zusaetzliche, also vorsichtige Stuetzen). */
static int s2_nfp; static int *s2_u, *s2_v; static char *s2_al; static int8_t *s2_t; static V *s2_w;
static long long s2_del_odd, s2_del_fib;
static int stufe2_fix(const int *C, int nC, int *runde, int *dd, int *tt) {
  int n = no;
  static char A[400][400]; static V Z[400], PZ[400];
  int iX = -1, iY = -1;
  for (int i = 0; i < n; i++) { if (ovx[i] == 0) iX = i; if (ovx[i] == rep[K]) iY = i; }
  for (int i = 0; i < n; i++) { A[i][i] = 0; for (int j = i + 1; j < n; j++) A[i][j] = A[j][i] = (char)pair_ok(ovx[i], ovx[j]); }
  /* Faserpaare sammeln */
  long long tot = 0; for (int j = 0; j < nC; j++) { fiber_pairs(C[j]); tot += (long long)fsz[C[j]] * fsz[C[j]] / 2; }
  if (s2_u) { free(s2_u); free(s2_v); free(s2_al); free(s2_t); free(s2_w); }
  s2_u = malloc(sizeof(int) * tot); s2_v = malloc(sizeof(int) * tot); s2_al = malloc(tot); s2_t = malloc(tot); s2_w = malloc(sizeof(V) * tot);
  s2_nfp = 0;
  for (int j = 0; j < nC; j++) { int c = C[j], m = fsz[c];
    for (int i = 0; i < m; i++) for (int l = i + 1; l < m; l++) if (fpok[c][i * m + l]) { s2_u[s2_nfp] = fmem[c][i]; s2_v[s2_nfp] = fmem[c][l]; s2_al[s2_nfp] = 1; s2_nfp++; } }
  s2_del_odd = s2_del_fib = 0;
  int changed = 1, round = 0;
  while (changed) {
    changed = 0; round++;
    for (int d = 0; d < ND; d++) {
      int a = DA[d];
      for (int i = 0; i < n; i++) { V z = pv[ovx[i]]; z = vsub(z, vmul(ONES, fld(z, a))); Z[i] = vmul(z, inv[ev(pv[ovx[i]], d)]); }
      for (int i = 0; i < nodd; i++) { V z = pv[oddl[i]]; z = vsub(z, vmul(ONES, fld(z, a))); PZ[i] = vmul(z, inv[ev(pv[oddl[i]], d)]); }
      /* U_odd-Ziel jedes lebenden Faserpaares an D: kanonisches t in 1..6 (1 = Differenz), w */
      for (int q = 0; q < s2_nfp; q++) { if (!s2_al[q]) continue;
        int u = s2_u[q], v = s2_v[q], eu = ev(pv[u], d), evv = ev(pv[v], d);
        int ru = alp[u] * inv[eu] % P, rv = alp[v] * inv[evv] % P;
        V zu = vmul(vsub(pv[u], vmul(ONES, fld(pv[u], a))), inv[eu]), zv = vmul(vsub(pv[v], vmul(ONES, fld(pv[v], a))), inv[evv]);
        if (ru == rv) { s2_t[q] = rule_d ? 1 : 0; s2_w[q] = vsub(zu, zv); continue; }
        int t = ru * inv[(ru - rv + P) % P] % P;
        if (t > 6) { t = (1 - t + P) % P; V tmp = zu; zu = zv; zv = tmp; }
        s2_t[q] = (int8_t)(rule_g ? t : 0); s2_w[q] = vadd(vmul(zu, 1 - t + P), vmul(zv, t)); }
      for (int t = 1; t <= 6; t++) {
        if ((t == 1 && !rule_d) || (t > 1 && !rule_g)) continue;
        th_clear(&th);
        for (int i = 0; i < nodd; i++) th_put(&th, PZ[i] | (1ULL << 60), 1);
        int nk = 0;
#define CNT(wv, mult) { int c_ = th_get(&th, (wv)); if (c_ < 0) { c_ = nk++; if (nk >= (1 << 25)) die("nk"); cnt[c_] = 0; th_put(&th, (wv), c_); } cnt[c_] += (mult); }
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (A[i][j]) for (int o = 0; o < 2; o++) {
          V x = o ? Z[j] : Z[i], yv = o ? Z[i] : Z[j];
          V w = t == 1 ? vsub(x, yv) : vadd(vmul(x, 1 - t + P), vmul(yv, t)); CNT(w, 1) }
        for (int q = 0; q < s2_nfp; q++) if (s2_al[q] && s2_t[q] == t) {
          if (t == 1) { CNT(s2_w[q], 1) V m = vmul(s2_w[q], 10); CNT(m, 1) } else CNT(s2_w[q], t == 6 ? 2 : 1) }
#undef CNT
        int need = (t == 1) ? 2 : (t == 6 ? 3 : 2);
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (A[i][j]) {
          int bad = 0;
          for (int o = 0; o < 2 && !bad; o++) {
            V x = o ? Z[j] : Z[i], yv = o ? Z[i] : Z[j];
            V w = t == 1 ? vsub(x, yv) : vadd(vmul(x, 1 - t + P), vmul(yv, t));
            if (t > 1 && th_get(&th, w | (1ULL << 60)) >= 0) continue;
            if (cnt[th_get(&th, w)] < need) bad = 1; }
          if (bad) { A[i][j] = A[j][i] = 0; changed = 1; s2_del_odd++; }
        }
        for (int q = 0; q < s2_nfp; q++) if (s2_al[q] && s2_t[q] == t) {
          V w = s2_w[q];
          if (t > 1 && th_get(&th, w | (1ULL << 60)) >= 0) continue;
          int bad = cnt[th_get(&th, w)] < need;
          if (t == 1 && !bad) bad = cnt[th_get(&th, vmul(w, 10))] < need;
          if (bad) { s2_al[q] = 0; changed = 1; s2_del_fib++; }
        }
        if (!A[iX][iY]) { *runde = round; *dd = d; *tt = t; return 0; }
      }
    }
  }
  *runde = round; *dd = -1; *tt = 0;
  return 1;
}

/* Raum U = {h_1, ..., h_m}^perp (h als Ziffernfolgen 0..A), exakter Fixpunkt */
static int parse_h(const char *a, int *h) { if (strlen(a) != P) return 0; int sum = 0; for (int i = 0; i < P; i++) { char c = a[i]; h[i] = c == 'A' ? 10 : c - '0'; if (h[i] < 0 || h[i] > 10) return 0; sum += h[i]; } return sum % P == 0; }

/* ---------- Schneller exakter Fixpunkt (Regeln G, D, K) fuer Rang <= 8: direkte Indizierung ----------
 * Je D (a = DA, b = DB): U_a = { z in U : z(a) = 0 } hat Dimension r; reduzierte Stufenform mit b als
 * erstem Pivot.  Ein Vektor w in U_a ist durch seine Werte an den uebrigen r-1 Pivots und w(b) bestimmt.
 * Ziele der Regel G haben w(b) = 1, die der Differenzregel w(b) = 0: Index = Ziffern an den r-1 Pivots. */
static uint16_t *FC; static uint8_t *FEX; static int *FIMG;
static uint32_t T1[32768], T2[32768], T3[32]; static V (*MK)[P];
static void init_tabs(void) {
  for (int v = 0; v < 32768; v++) { int d0 = v & 31, d1 = v >> 5 & 31, d2 = v >> 10 & 31;
    T1[v] = (d0 < P && d1 < P && d2 < P) ? (uint32_t)(d0 + 11 * d1 + 121 * d2) : 0;
    T2[v] = (d0 < P && d1 < P && d2 < P) ? (uint32_t)(1331 * (d0 + 11 * d1 + 121 * d2)) : 0; }
  for (int v = 0; v < 32; v++) T3[v] = v < P ? (uint32_t)(1771561 * v) : 0;
  MK = malloc(sizeof(V) * P * MAXN);
}
static int fixpoint_fast(const int *Pl, int nP, int r, int *runde, int *dd, int *tt, int *restpaare) {
  int n = 0;
  for (int i = 0; i < nP; i++) if (Pl[i] == 0 || Pl[i] == rep[K] || cand[Pl[i]]) { if (n >= MAXN) die("MAXN"); Vx[n++] = Pl[i]; }
  if (r > 8 || r < 2) die("Rang");
  size_t tab = 1; for (int i = 0; i < r - 1; i++) tab *= P;
  if (!FC) { init_tabs(); FC = calloc((size_t)19487171, 2); FEX = calloc((size_t)19487171 / 8 + 1, 1); FIMG = malloc(sizeof(int) * (size_t)MAXN * MAXN); if (!FC || !FEX || !FIMG) die("Speicher"); }
  nVx = n;
  int iX = -1, iY = -1;
  for (int i = 0; i < n; i++) { if (Vx[i] == 0) iX = i; if (Vx[i] == rep[K]) iY = i; vivo[i] = 1; }
  if (iX < 0 || iY < 0) die("Anker nicht im Raum");
  for (int i = 0; i < n; i++) { AL(i, i) = 0; for (int j = i + 1; j < n; j++) AL(i, j) = AL(j, i) = (char)pair_ok(Vx[i], Vx[j]); }
  static V Z[MAXN], PZ[MAXP];
  int changed = 1, round = 0;
  while (changed) {
    changed = 0; round++;
    for (int d = 0; d < ND; d++) {
      int a = DA[d], b = DB[d];
      for (int i = 0; i < n; i++) { V z = pv[Vx[i]]; z = vsub(z, vmul(ONES, fld(z, a))); Z[i] = vmul(z, inv[ev(pv[Vx[i]], d)]); }
      for (int i = 0; i < nP; i++) { V z = pv[Pl[i]]; z = vsub(z, vmul(ONES, fld(z, a))); PZ[i] = vmul(z, inv[ev(pv[Pl[i]], d)]); }
      /* Stufenform von U_a mit b zuerst */
      V B[9]; int piv[9], m = 0;
      { int order[P], no2 = 0; order[no2++] = b; for (int c = 0; c < P; c++) if (c != b) order[no2++] = c;
        V rows[MAXP > 0 ? 1 : 1]; (void)rows;
        for (int i = 0; i < nP && m < r; i++) { V x = PZ[i];
          for (int j = 0; j < m; j++) { int c = fld(x, piv[j]); if (c) x = vsub(x, vmul(B[j], c)); }
          if (!x) continue;
          int pc = -1; for (int q = 0; q < P; q++) if (fld(x, order[q])) { pc = order[q]; break; }
          x = vmul(x, inv[fld(x, pc)]);
          for (int j = 0; j < m; j++) { int c = fld(B[j], pc); if (c) B[j] = vsub(B[j], vmul(x, c)); }
          B[m] = x; piv[m++] = pc; }
        if (m != r) die("Rang von U_a");
        int hasb = 0; for (int j = 0; j < m; j++) hasb |= piv[j] == b; if (!hasb) die("b kein Pivot"); }
      int pp[8], np2 = 0; for (int j = 0; j < m; j++) if (piv[j] != b) pp[np2++] = piv[j];
      /* gepackte Pivotziffern aller Vielfachen s * Z[i]; Index ueber die festen Tabellen T1, T2, T3 */
#define PK(w) ({ V w_ = (w), p_ = 0; for (int q_ = 0; q_ < np2; q_++) p_ |= (V)fld(w_, pp[q_]) << (5 * q_); p_; })
#define IX(p) ((size_t)T1[(p) & 0x7fff] + T2[((p) >> 15) & 0x7fff] + T3[((p) >> 30) & 31])
      for (int i = 0; i < n; i++) { V p0 = PK(Z[i]); for (int sc = 0; sc < P; sc++) MK[i][sc] = vmul(p0, sc); }
      for (int i = 0; i < nP; i++) { size_t ix = IX(PK(PZ[i])); FEX[ix >> 3] |= (uint8_t)(1 << (ix & 7)); }
      for (int t = 1; t <= 6; t++) {
        if ((t == 1 && !rule_d) || (t > 1 && !rule_g)) continue;
        int s1 = (1 - t + P) % P;
        size_t ni = 0;
        for (int i = 0; i < n; i++) if (vivo[i]) { const char *ali = &AL(i, 0); V xi1 = MK[i][s1], xit = MK[i][t];
          for (int j = i + 1; j < n; j++) if (ali[j]) {
            size_t i1 = IX(vadd(xi1, MK[j][t])), i2 = IX(vadd(MK[j][s1], xit));
            FIMG[ni++] = (int)i1; FC[i1]++; FIMG[ni++] = (int)i2; FC[i2]++; } }
        fp_ops += (long long)ni;
        int need = (t == 1) ? 2 : (t == 6 ? 3 : 2);
        size_t nj = 0;
        for (int i = 0; i < n; i++) if (vivo[i]) for (int j = i + 1; j < n; j++) if (AL(i, j)) {
          int bad = 0;
          for (int o = 0; o < 2; o++) {
            int ix = FIMG[nj++];
            if (t > 1 && (FEX[ix >> 3] >> (ix & 7) & 1)) continue;
            if (FC[ix] < need) bad = 1;
          }
          if (bad) { AL(i, j) = AL(j, i) = 0; changed = 1; }
        }
        for (size_t q = 0; q < ni; q++) FC[FIMG[q]] = 0;
        if (!AL(iX, iY)) { for (int i = 0; i < nP; i++) { size_t ix = IX(PK(PZ[i])); FEX[ix >> 3] = 0; } *runde = round; *dd = d; *tt = t; *restpaare = -1; return 0; }
      }
      for (int i = 0; i < nP; i++) { size_t ix = IX(PK(PZ[i])); FEX[ix >> 3] = 0; }
#undef PK
#undef IX
    }
    if (rule_k) {
      static int deg[MAXN];
      for (int i = 0; i < n; i++) { deg[i] = 0; if (vivo[i]) for (int j = 0; j < n; j++) if (j != i && vivo[j] && AL(i, j)) deg[i]++; }
      for (int i = 0; i < n; i++) if (vivo[i] && deg[i] < 9) { vivo[i] = 0; changed = 1; for (int j = 0; j < n; j++) AL(i, j) = AL(j, i) = 0; }
      if (!vivo[iX] || !vivo[iY]) { *runde = round; *dd = -1; *tt = 0; *restpaare = -1; return 0; }
    }
  }
  int rp = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) rp += AL(i, j);
  *runde = round; *dd = -1; *tt = 0; *restpaare = rp;
  return 1;
}

/* ---------- Startdichte: Anteil der Paare, die im vollen Paarsystem sofort an G fallen ----------
 * Zufaellige Raeume U vom Rang R durch L = <X, Y> (wie dichte); je Raum npairs zufaellige zulaessige
 * Kandidatenpaare; ein Paar faellt sofort, wenn ein G-Ziel (alle D, t = 2..6, beide Ordnungen) ausserhalb
 * P_D zu wenige Darstellungen durch zulaessige Paare hat.  Zusaetzlich das Ankerpaar selbst. */
static int gen_space(int k, int m, int (*h)[P]) {
  int got = 0;
  while (got < m) {
    int x[P], sum = 0; for (int i = 0; i < P - 1; i++) { x[i] = (int)(xr() % P); sum += x[i]; } x[P - 1] = (P - sum % P) % P;
    int a = 0, b = 0; for (int i = 0; i < P; i++) { a += x[i] * fld(X, i); b += x[i] * fld(Y, i); }
    if (a % P || b % P) continue;
    int M[10][P], r = 0; for (int j = 0; j < got; j++) memcpy(M[j], h[j], sizeof M[j]); memcpy(M[got], x, sizeof x); for (int i = 0; i < P; i++) M[got + 1][i] = 1;
    int rows = got + 2;
    for (int col = 0; col < P && r < rows; col++) { int pr = -1; for (int i = r; i < rows; i++) if (M[i][col] % P) { pr = i; break; } if (pr < 0) continue;
      int tmp[P]; memcpy(tmp, M[pr], sizeof tmp); memcpy(M[pr], M[r], sizeof tmp); memcpy(M[r], tmp, sizeof tmp);
      int iv = inv[M[r][col] % P]; for (int i = 0; i < P; i++) M[r][i] = M[r][i] * iv % P;
      for (int i = 0; i < rows; i++) if (i != r && M[i][col] % P) { int f = M[i][col] % P; for (int q = 0; q < P; q++) M[i][q] = ((M[i][q] - f * M[r][q]) % P + P) % P; }
      r++; }
    if (r < rows) continue;
    memcpy(h[got++], x, sizeof x);
  }
  return got;
}
static void startdichte(int k, int R, int nsp, int npairs, int seed, int odd) {
  anchor_setup(k); rs ^= (uint64_t)seed * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 10; i++) xr();
  int m = 9 - R; static int Pl[NP], vl[NP]; static V Zn[NP]; TH vh; th_init(&vh, 1 << 21);
  long long tested = 0, dead = 0, anc_dead = 0; double sumP = 0;
  for (int s = 0; s < nsp; s++) {
    int n = 0, nv = 0;
    if (odd) {   /* U = U_odd + zufaelliger (R-5)-dim Unterraum des Quotienten */
      int g[4][5], cl[NCL]; for (int i = 0; i < R - 5; i++) g[i][0] = -1;
      for (;;) { for (int i = 0; i < R - 5; i++) { int sm = 0; for (int j = 0; j < 4; j++) { g[i][j] = (int)(xr() % P); sm += g[i][j]; } g[i][4] = (P - sm % P) % P; }
        int nc = span_classes(g, R - 5, cl); int want = 0, x = 1; for (int i = 0; i < R - 5; i++) { want += x; x *= P; } if (nc == want) { n = 0; for (int i = 0; i < nodd; i++) Pl[n++] = oddl[i]; for (int j = 0; j < nc; j++) for (int i = 0; i < fsz[cl[j]]; i++) Pl[n++] = fmem[cl[j]][i]; break; } }
    } else {
      int h[8][P]; gen_space(k, m, h);
      for (int c = 0; c < NP; c++) { int ok = 1; for (int j = 0; j < m && ok; j++) { int a = 0; for (int i = 0; i < P; i++) a += h[j][i] * fld(pv[c], i); ok = a % P == 0; } if (ok) Pl[n++] = c; }
    }
    for (int i = 0; i < n; i++) if (ok_vertex(Pl[i])) vl[nv++] = Pl[i];
    sumP += n;
    /* Paare waehlen: Paar 0 = Anker */
    for (int q = 0; q <= npairs; q++) {
      int a, b;
      if (q == 0) { a = 0; b = rep[k]; }
      else { do { a = vl[xr() % nv]; b = vl[xr() % nv]; } while (a == b || !pair_ok(a, b)); }
      int isdead = 0;
      for (int d = 0; d < ND && !isdead; d++) {
        th_clear(&vh);
        for (int i = 0; i < n; i++) { V z = pv[Pl[i]]; z = vsub(z, vmul(ONES, fld(z, DA[d]))); z = vmul(z, inv[ev(pv[Pl[i]], d)]); th_put(&vh, z | (1ULL << 60), -2); }
        for (int i = 0; i < nv; i++) { V z = pv[vl[i]]; z = vsub(z, vmul(ONES, fld(z, DA[d]))); Zn[i] = vmul(z, inv[ev(pv[vl[i]], d)]); th_put(&vh, Zn[i], i); }
        V za = vmul(vsub(pv[a], vmul(ONES, fld(pv[a], DA[d]))), inv[ev(pv[a], d)]), zb = vmul(vsub(pv[b], vmul(ONES, fld(pv[b], DA[d]))), inv[ev(pv[b], d)]);
        for (int t = 2; t <= 6 && !isdead; t++) for (int o = 0; o < 2 && !isdead; o++) {
          V x = o ? zb : za, y = o ? za : zb; V w = vadd(vmul(x, 1 - t + P), vmul(y, t));
          if (th_get(&vh, w | (1ULL << 60)) >= 0) continue;
          int need = t == 6 ? 3 : 2, c = 0;
          for (int i = 0; i < nv && c < need; i++) { V yy = vmul(vsub(w, vmul(Zn[i], 1 - t + P)), inv[t]); int j = th_get(&vh, yy);
            if (j < 0 || j == i) continue; if (pair_ok(vl[i], vl[j])) c++; }
          if (c < need) isdead = 1;
        }
      }
      if (q == 0) anc_dead += isdead; else { tested++; dead += isdead; }
    }
  }
  printf("Startdichte Anker %d, Rang %d, %s, %d Raeume x %d Paare (Seed %d): mittlere |P| %.0f; sofort fallend: %lld von %lld Paaren (%.1f %%), Ankerpaar %lld von %d\n",
         k, R, odd ? "U ueber U_odd" : "zufaellig durch L", nsp, npairs, seed, sumP / nsp, dead, tested, 100.0 * dead / tested, anc_dead, nsp);
}

int main(int argc, char **argv) {
  if (argc < 2) die("Aufruf siehe Kopf");
  init_all(); init_quot(); read_rules();
  if (!strcmp(argv[1], "klassen")) {
    int mn = 1 << 30, mx = 0; long s = 0; for (int k = 0; k < NCL; k++) { if (fsz[k] < mn) mn = fsz[k]; if (fsz[k] > mx) mx = fsz[k]; s += fsz[k]; }
    printf("U_odd(3): %d Permutationen; Klassen %d, Fasergroesse min %d max %d, Summe %ld (gesamt %ld)\n", nodd, NCL, mn, mx, s, s + nodd);
    for (int a = 2; a < argc; a++) { int k = atoi(argv[a]); anchor_setup(k); anchor_stab(); int nc = 0; for (int i = 0; i < nodd; i++) nc += oddl[i] && oddl[i] != rep[k] && cand[oddl[i]];
      printf("Anker %d: X,Y in U_odd: %s; Kandidaten in U_odd %d; Stabilisator(Anker) in Stab(U_odd): %d\n", k, (cls[0] == -1 && cls[rep[k]] == -1) ? "ja" : "nein", nc, nst); }
    return 0;
  }
  if (!strcmp(argv[1], "ziele")) { th_init(&th, 1 << 4); ziele(atoi(argv[2]), argc > 3 ? atoi(argv[3]) : -1, argc > 4 ? atoi(argv[4]) : -1); return 0; }
  if (!strcmp(argv[1], "start")) { th_init(&th, 1 << 4); startdichte(atoi(argv[2]), atoi(argv[3]), atoi(argv[4]), atoi(argv[5]), atoi(argv[6]), argc > 7 && atoi(argv[7])); return 0; }
  if (!strcmp(argv[1], "dichte")) { th_init(&th, 1 << 4); dichte(atoi(argv[2]), atoi(argv[3]), atoi(argv[4]), atoi(argv[5])); return 0; }
  if (!strcmp(argv[1], "ankerliste")) {   /* nichtorthogonale Anker k mit X = id, Y = rep[k] in U_odd(3) */
    int nn = 0; for (int k = 1; k < nOrb; k++) if (nonorth[k] && cls[rep[k]] == -1) { printf(" %d", k); nn++; } printf("\nAnzahl %d\n", nn);
    /* allgemein: Zentren c, um die Y = rep[k] ungerade ist (X = id ist es um jedes Zentrum) */
    int tot = 0; for (int k = 1; k < nOrb; k++) if (nonorth[k]) { int any = 0;
      for (int c = 0; c < P; c++) { int ok = 1; for (int t = 1; t <= 5 && ok; t++) ok = (fld(pv[rep[k]], (c + t) % P) + fld(pv[rep[k]], (c - t + P) % P) - 2 * fld(pv[rep[k]], c) + 3 * P) % P == 0;
        if (ok) { if (!any) printf("Anker %d: Zentren", k); any = 1; printf(" %d", c); } }
      if (any) { printf("\n"); tot++; } }
    printf("nichtorthogonale Anker mit (X, Y) in einem ungeraden Raum U_odd(c): %d\n", tot); return 0; }
  if (!strcmp(argv[1], "deckung")) { for (int a = 2; a < argc; a++) deckung(atoi(argv[a])); return 0; }
  alloc_fix();
  static int Pl[MAXP];
  if (!strcmp(argv[1], "spann2")) {   /* Stufe 2 auf dem Spann der angegebenen Klassen */
    int k = atoi(argv[2]); anchor_setup(k); odd_vertices(); th_init(&fh, 1 << 4);
    int g[8][5], m = 0; for (int a = 3; a < argc && m < 8; a++) memcpy(g[m++], csig[atoi(argv[a])], sizeof g[0]);
    static int C[NCL]; int nC = span_classes(g, m, C);
    clock_t t0 = clock(); int r, d, t, res = stufe2_fix(C, nC, &r, &d, &t);
    printf("Stufe 2, Anker %d, Spann von %d Klassen (%d Klassen): %s runde=%d D=%d t=%d geloescht U_odd %lld Faser %lld von %d\n", k, m, nC, res ? "BLOCKIERT" : "faellt", r, d, t, s2_del_odd, s2_del_fib, s2_nfp);
    fprintf(stderr, "%.1f s\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
  }
  if (!strcmp(argv[1], "alle")) {   /* Stufe 2 mit C = alle Klassen bzw. Liste: gilt fuer jeden Raum U mit Anker */
    int k = atoi(argv[2]); anchor_setup(k); odd_vertices(); th_init(&fh, 1 << 4);
    static int C[NCL]; int nC = 0; if (argc > 3) for (int a = 3; a < argc; a++) C[nC++] = atoi(argv[a]); else for (int c = 0; c < NCL; c++) C[nC++] = c;
    int r, d, t; int res = stufe2_fix(C, nC, &r, &d, &t);
    printf("Stufe 2, Anker %d, %d Klassen: %s runde=%d D=%d t=%d geloescht U_odd %lld Faser %lld von %d\n", k, nC, res ? "BLOCKIERT" : "faellt", r, d, t, s2_del_odd, s2_del_fib, s2_nfp);
    return 0;
  }
  if (!strcmp(argv[1], "lokal6") || !strcmp(argv[1], "lokal7")) {
    int k = atoi(argv[2]), teil = atoi(argv[3]), mod = atoi(argv[4]); anchor_setup(k); anchor_stab(); odd_vertices(); th_init(&fh, 1 << 23);
    if (cls[0] != -1 || cls[rep[k]] != -1) die("Anker nicht in U_odd");
    int r6 = !strcmp(argv[1], "lokal6"), idx = 0, nf = 0, ns = 0, stufe = getenv("STUFE") && atoi(getenv("STUFE")) == 2;
    if (!r6) all_lines();
    int tot = r6 ? NCL : nlines;
    for (int e = 0; e < tot; e++) {
      int one[1] = { e }; const int *C = r6 ? one : lines[e]; int nC = r6 ? 1 : 12;
      if (r6) { int c = e, mn = c; for (int s = 1; s < nst; s++) if (stcl[s][c] < mn) mn = stcl[s][c]; if (mn != c) continue; }
      else if (!is_canon(C)) continue;
      if (idx++ % mod != teil) continue;
      int r, d, t; int res = stufe ? stufe2_fix(C, nC, &r, &d, &t) : lokal_fix(C, nC, &r, &d, &t);
      if (res) ns++; else nf++;
      printf("L%d k=%d e=%d [", r6 ? 6 : 7, k, e); for (int i = 0; i < nC; i++) printf(i ? " %d" : "%d", C[i]);
      printf("] %s runde=%d D=%d t=%d", res ? "BLOCKIERT" : "faellt", r, d, t);
      if (stufe) printf(" geloescht U_odd %lld Faser %lld von %d", s2_del_odd, s2_del_fib, s2_nfp);
      printf("\n"); fflush(stdout);
    }
    printf("Summe lokal%s Anker %d Teil %d/%d: Vertreter %d, Anker faellt %d, blockiert %d\n", r6 ? "6" : "7", k, teil, mod, nf + ns, nf, ns);
    return 0;
  }
  if (!strcmp(argv[1], "rang7")) {   /* alle Geraden von PG(3,11) bis auf den Ankerstabilisator, exakter Fixpunkt */
    int k = atoi(argv[2]), teil = atoi(argv[3]), mod = atoi(argv[4]), lim = argc > 5 ? atoi(argv[5]) : 1 << 30;
    anchor_setup(k); anchor_stab(); if (cls[0] != -1 || cls[rep[k]] != -1) die("Anker nicht in U_odd");
    all_lines(); if (getenv("FORTSCHRITT")) fprintf(stderr, "Geraden %d, %.1f s\n", nlines, (double)clock() / CLOCKS_PER_SEC);
    int idx = 0, nf = 0, ns = 0, done = 0; long long sumorb = 0;
    /* RANG7E: Kommaliste einzelner Geradenindizes e statt teil/modul */
    static char want[20000]; const char *ws = getenv("RANG7E");
    if (ws) { for (const char *q = ws; *q; ) { int e = atoi(q); if (e < 0 || e >= nlines) die("RANG7E"); want[e] = 1; while (*q && *q != ',') q++; if (*q) q++; } }
    for (int e = 0; e < nlines && done < lim; e++) {
      if (!is_canon(lines[e])) continue;
      if (ws) { if (!want[e]) continue; }
      else if (idx++ % mod != teil) continue;
      /* Bahnlaenge */
      int orbn = 0; { int seen[64][12]; for (int s2 = 0; s2 < nst; s2++) { int m2[12]; for (int i = 0; i < 12; i++) m2[i] = stcl[s2][lines[e][i]];
          for (int i = 0; i < 12; i++) for (int j = i + 1; j < 12; j++) if (m2[j] < m2[i]) { int t = m2[i]; m2[i] = m2[j]; m2[j] = t; }
          int dup = 0; for (int q = 0; q < orbn; q++) if (!memcmp(seen[q], m2, sizeof m2)) dup = 1; if (!dup) memcpy(seen[orbn++], m2, sizeof m2); } }
      clock_t t0 = clock(); int n = build_P(lines[e], 12, Pl), r, d, t, rp;
      if (getenv("FORTSCHRITT")) fprintf(stderr, "Gerade e=%d |P|=%d\n", e, n);
      if (getenv("NURSTAT")) { printf("STAT e=%d Bahn %d |P| %d\n", e, orbn, n); done++; continue; }
      int res = fixpoint_fast(Pl, n, 7, &r, &d, &t, &rp);
      done++; sumorb += orbn; if (res) ns++; else nf++;
      printf("R7 k=%d e=%d [%d %d] Bahn %d |P|=%d Ecken=%d %s runde=%d D=%d t=%d rest=%d\n", k, e, lines[e][0], lines[e][1], orbn, n, nVx, res ? "UEBERLEBT" : "faellt", r, d, t, rp);
      fprintf(stderr, "e=%d %.2fs\n", e, (double)(clock() - t0) / CLOCKS_PER_SEC); fflush(stdout);
    }
    printf("Summe rang7 Anker %d Teil %d/%d: Vertreter %d (Geraden %lld), Anker faellt %d, UEBERLEBT %d\n", k, teil, mod, nf + ns, sumorb, nf, ns);
    return 0;
  }
  if (!strcmp(argv[1], "rang6")) {
    int k = atoi(argv[2]), lo = atoi(argv[3]), hi = atoi(argv[4]); anchor_setup(k);
    for (int c = lo; c < hi && c < NCL; c++) {
      clock_t t0 = clock(); int n = build_P(&c, 1, Pl), r, d, t, rp; long long o0 = fp_ops;
      int res = fixpoint(Pl, n, &r, &d, &t, &rp);
      printf("R6 k=%d c=%d |P|=%d Ecken=%d %s runde=%d D=%d t=%d rest=%d\n", k, c, n, nVx, res ? "UEBERLEBT" : "faellt", r, d, t, rp);
      fprintf(stderr, "c=%d %.2fs ops %lld\n", c, (double)(clock() - t0) / CLOCKS_PER_SEC, fp_ops - o0);
      fflush(stdout);
    }
    return 0;
  }
  if (!strcmp(argv[1], "fixh")) {
    int k = atoi(argv[2]); anchor_setup(k); int h[8][P], m = 0;
    for (int a = 3; a < argc && m < 8; a++) if (!parse_h(argv[a], h[m++])) die("h");
    static int Pl2[NP]; int n = 0;
    for (int c = 0; c < NP; c++) { int ok = 1; for (int j = 0; j < m && ok; j++) { int a = 0; for (int i = 0; i < P; i++) a += h[j][i] * fld(pv[c], i); ok = a % P == 0; } if (ok) { if (n >= MAXP) die("MAXP"); Pl2[n++] = c; } }
    clock_t t0 = clock(); int r, d, t, rp; int res = getenv("LANGSAM") ? fixpoint(Pl2, n, &r, &d, &t, &rp) : fixpoint_fast(Pl2, n, 9 - m, &r, &d, &t, &rp);
    printf("fixh k=%d |P|=%d Ecken=%d %s runde=%d D=%d t=%d rest=%d\n", k, n, nVx, res ? "UEBERLEBT" : "faellt", r, d, t, rp);
    fprintf(stderr, "%.1f s ops %lld\n", (double)(clock() - t0) / CLOCKS_PER_SEC, fp_ops);
    return 0;
  }
  if (!strcmp(argv[1], "fix")) {
    int k = atoi(argv[2]); anchor_setup(k); int cl[8], m = 0; for (int a = 3; a < argc && m < 8; a++) cl[m++] = atoi(argv[a]);
    int g[8][5]; for (int i = 0; i < m; i++) memcpy(g[i], csig[cl[i]], sizeof g[i]);
    static int all[NCL]; int na = span_classes(g, m, all);
    clock_t t0 = clock(); int n = build_P(all, na, Pl), r, d, t, rp;
    int rk = 5; { int x = na; while (x > 0) { rk++; x = (x - 1) / P; } }   /* (11^m - 1)/10 Klassen -> Rang 5 + m */
    int res = getenv("LANGSAM") ? fixpoint(Pl, n, &r, &d, &t, &rp) : fixpoint_fast(Pl, n, rk, &r, &d, &t, &rp);
    printf("fix k=%d Klassen im Spann %d |P|=%d Ecken=%d %s runde=%d D=%d t=%d rest=%d\n", k, na, n, nVx, res ? "UEBERLEBT" : "faellt", r, d, t, rp);
    fprintf(stderr, "%.2fs ops %lld\n", (double)(clock() - t0) / CLOCKS_PER_SEC, fp_ops);
    return 0;
  }
  die("unbekannter Modus");
}
