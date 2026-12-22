/* netz13.c -- wie p11_zyklisch/netz.c (Zaehlweg liste), aber fuer p <= 13 und K <= 6:
 * Netze der Primordnung p mit 3 + K Klassen, die das zyklische 3-Netz (Ankerklassen x = c, y = c, x + y = c)
 * enthalten; Aufzaehlung der K weiteren Klassen bis auf H (Translationen, Skalare, Vertauschungen der Anker).
 *
 * Unterschiede zu netz.c (Suchbaum gleich, siehe Bericht P13_MACHBARKEIT_OPUS.md §2):
 *   - Punktmengen als 256-Bit-Vektoren (p^2 <= 169), Punkt (x, y) hat weiter Index x*p + y.
 *   - Keine Bitmatrizen D[u], E[u] ueber alle Transversalen (bei p = 13 je etwa 130 GB). Alle Pools, auch in der
 *     Bueschelphase, sind aufsteigende Indexlisten mit mitgefuehrter Punktmaske; "disjunkt" und "genau ein
 *     Schnittpunkt" werden direkt mit popcount auf der Maske geprueft.
 *   - Bueschelphase: Kandidaten fuer g_{j+1} und der neue Pool werden aus zwei mitgefuehrten Listen gefiltert
 *     (Ursprungslinien bzw. Nicht-Ursprungslinien, die jede gewaehlte Ursprungslinie genau einmal treffen).
 *     Mengen, Reihenfolge, MRV-Wahl und Zufallsverbrauch im Schaetzer sind dieselben wie in netz.c.
 *   - Die Wurzellisten haengen nur von o ab und werden je Thread zwischengespeichert.
 *   - Option --knotenlimit=N: Einheit nach N Knoten abbrechen (nur Durchsatzmessung; Journalzeile "A ...").
 *
 * Aufruf:
 *   netz13 info  p                         Transversalen, Ursprungsgraphen, H_0-Bahnen, H-Bahnen (minTyp), Einheiten je o
 *   netz13 pairs p                         Ursprungsgraph-Paare, die sich nur im Ursprung treffen
 *   netz13 est   p K S seed [o] [--detail] Knuth-Schaetzer (S Pfade je o), wie netz.c est; --detail: je o Zeile "D" mit
 *                                          Bueschelzahlen je Stufe, Knoten mit >= 1 voller Klasse, Knoten je Tiefe
 *   netz13 einh  p K S seed m olo ohi [threads]
 *                                          Knuth-Schaetzer je Einheit (o, g_2) fuer jede m-te Einheit (Listenindex i,
 *                                          i mod m = 0, je o; mit --g2=a,b,.. nur diese), Saat je Einheit wie netz.c plan;
 *                                          Zeilen "E o g2 Schaetzung_Knoten SE Schaetzung_Arbeit"
 *   netz13 run   p K threads out [olo ohi] [--plan=f --shard=k] [--journal=f] [--stichprobe=a/m] [--knotenlimit=N]
 *   netz13 plan  p K S seed N planfile olo ohi [threads]      wie netz.c plan
 * std-only C (gcc, Vektorerweiterung, pthreads).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <math.h>
#include <pthread.h>
#include <unistd.h>

typedef uint64_t u64;
typedef u64 v4 __attribute__((vector_size(32), aligned(32)));
static inline int nz(v4 a) { return (a[0] | a[1] | a[2] | a[3]) != 0; }
static inline int eqv(v4 a, v4 b) { v4 d = a ^ b; return !nz(d); }
static inline int pc(v4 a) { return __builtin_popcountll(a[0]) + __builtin_popcountll(a[1]) + __builtin_popcountll(a[2]) + __builtin_popcountll(a[3]); }
static inline int ctzv(v4 a) { for (int i = 0; i < 4; i++) if (a[i]) return 64 * i + __builtin_ctzll(a[i]); return 256; }
static inline int has(v4 a, int b) { return (int)((a[b >> 6] >> (b & 63)) & 1); }
static inline v4 bitv(int b) { v4 r = {0, 0, 0, 0}; r[b >> 6] = 1ULL << (b & 63); return r; }
/* genau ein gemeinsamer Punkt */
static inline int one(v4 a) { int n = pc(a); return n == 1; }

#define MAXP 13
#define MAXK 6
static int P, NP, nT, KC;
static v4 *Tm; static unsigned char (*Th)[16]; static v4 FULL;
static int nO, *Oidx, *posO, *orbitOf, *repOf, *orbSize, nOrb, *minType;

static int hbuf[16]; static int capT;
static void tenum2(int x, int usedy, int useds);

/* Hash: Schluessel = h als Zahl zur Basis p */
static u64 HS; static u64 *hk; static int *hv;
static u64 keyOf(const unsigned char *h) { u64 k = 0; for (int x = P - 1; x >= 0; x--) k = k * (u64)P + h[x]; return k; }
static u64 hmix(u64 a) { a ^= a >> 31; a *= 0xBF58476D1CE4E5B9ULL; a ^= a >> 29; a *= 0x94D049BB133111EBULL; a ^= a >> 32; return a; }
static void hput(u64 k, int v) { u64 i = hmix(k) & (HS - 1); while (hv[i] >= 0) i = (i + 1) & (HS - 1); hk[i] = k; hv[i] = v; }
static int hget(u64 k) { u64 i = hmix(k) & (HS - 1); while (hv[i] >= 0) { if (hk[i] == k) return hv[i]; i = (i + 1) & (HS - 1); } return -1; }

static int nG; static int G[512][4];
static void mmul(const int *A, const int *B, int *C) { C[0] = (A[0]*B[0] + A[1]*B[2]) % P; C[1] = (A[0]*B[1] + A[1]*B[3]) % P; C[2] = (A[2]*B[0] + A[3]*B[2]) % P; C[3] = (A[2]*B[1] + A[3]*B[3]) % P; }
static int gfind(const int *A) { for (int i = 0; i < nG; i++) if (!memcmp(G[i], A, sizeof(int) * 4)) return i; return -1; }
static int primroot(void) { for (int g = 2; g < P; g++) { int x = 1, ord = 0; do { x = x * g % P; ord++; } while (x != 1); if (ord == P - 1) return g; } return 1; }
static void build_group(void) {
    int pr = primroot();
    int gens[3][4] = {{pr, 0, 0, pr}, {0, 1, 1, 0}, {1, 0, P - 1, P - 1}};
    int id[4] = {1, 0, 0, 1}; nG = 0; memcpy(G[nG++], id, sizeof id);
    for (int i = 0; i < nG; i++) for (int j = 0; j < 3; j++) { int C[4]; mmul(gens[j], G[i], C); if (gfind(C) < 0) memcpy(G[nG++], C, sizeof C); }
}
/* Bild der Transversale t unter v -> A v + (tx, ty); Rueckgabe Transversalenindex oder -1 */
static int mapT(const int *A, int t, int tx, int ty) {
    unsigned char h[16]; int seen = 0;
    for (int x = 0; x < P; x++) { int y = Th[t][x];
        int X = ((A[0]*x + A[1]*y + tx) % P + P) % P, Y = ((A[2]*x + A[3]*y + ty) % P + P) % P;
        if (seen >> X & 1) return -1;
        seen |= 1 << X; h[X] = (unsigned char)Y; }
    return hget(keyOf(h));
}

static void setup(int p) {
    if (p > MAXP) { fprintf(stderr, "p <= %d\n", MAXP); exit(1); }
    P = p; NP = P * P; FULL = (v4){0, 0, 0, 0}; for (int i = 0; i < NP; i++) FULL |= bitv(i);
    nT = 0; capT = 1 << 16; Tm = aligned_alloc(32, sizeof(v4) * (size_t)capT); Th = malloc(16 * (size_t)capT);
    tenum2(0, 0, 0);
    HS = 1; while (HS < 4 * (u64)nT) HS <<= 1; hk = malloc(sizeof(u64) * HS); hv = malloc(sizeof(int) * HS);
    for (u64 i = 0; i < HS; i++) hv[i] = -1;
    for (int t = 0; t < nT; t++) hput(keyOf(Th[t]), t);
    Oidx = malloc(sizeof(int) * nT); posO = malloc(sizeof(int) * nT); nO = 0;
    for (int t = 0; t < nT; t++) { posO[t] = -1; if (has(Tm[t], 0)) { posO[t] = nO; Oidx[nO++] = t; } }
    build_group();
    int *tmpOrb = malloc(sizeof(int) * nT); for (int t = 0; t < nT; t++) tmpOrb[t] = -1;
    int nTmp = 0; int *tmpRep = malloc(sizeof(int) * nO), *tmpSize = calloc(nO, sizeof(int));
    for (int i = 0; i < nO; i++) { int u = Oidx[i]; if (tmpOrb[u] >= 0) continue; tmpRep[nTmp] = u;
        for (int g = 0; g < nG; g++) { int t = mapT(G[g], u, 0, 0); if (t < 0 || posO[t] < 0) { fprintf(stderr, "Bildfehler\n"); exit(2); } if (tmpOrb[t] < 0) { tmpOrb[t] = nTmp; tmpSize[nTmp]++; } }
        nTmp++; }
    int *perm = malloc(sizeof(int) * nTmp); for (int i = 0; i < nTmp; i++) perm[i] = i;
    for (int a = 1; a < nTmp; a++) { int v = perm[a], b = a; while (b > 0 && tmpSize[perm[b - 1]] < tmpSize[v]) { perm[b] = perm[b - 1]; b--; } perm[b] = v; }
    int *inv = malloc(sizeof(int) * nTmp); for (int i = 0; i < nTmp; i++) inv[perm[i]] = i;
    nOrb = nTmp; orbitOf = malloc(sizeof(int) * nT); repOf = malloc(sizeof(int) * nOrb); orbSize = malloc(sizeof(int) * nOrb);
    for (int t = 0; t < nT; t++) orbitOf[t] = tmpOrb[t] < 0 ? -1 : inv[tmpOrb[t]];
    for (int i = 0; i < nOrb; i++) { repOf[i] = tmpRep[perm[i]]; orbSize[i] = tmpSize[perm[i]]; }
    free(tmpOrb); free(tmpRep); free(tmpSize); free(perm); free(inv);
    minType = malloc(sizeof(int) * nT);
    int id[4] = {1, 0, 0, 1};
    for (int t = 0; t < nT; t++) { int mn = 1 << 30;
        for (int x = 0; x < P; x++) { int y = Th[t][x]; int s = mapT(id, t, P - x, P - y); if (s < 0 || orbitOf[s] < 0) { fprintf(stderr, "Translationsfehler\n"); exit(2); } if (orbitOf[s] < mn) mn = orbitOf[s]; }
        minType[t] = mn; }
}
/* Aufzaehlung (Reihenfolge wie netz.c tenum) mit ausgerichtetem Wachstum */
static void tenum2(int x, int usedy, int useds) {
    if (x == P) {
        if (nT == capT) { int nc = 2 * capT; v4 *nm = aligned_alloc(32, sizeof(v4) * (size_t)nc); memcpy(nm, Tm, sizeof(v4) * (size_t)nT); free(Tm); Tm = nm; Th = realloc(Th, 16 * (size_t)nc); capT = nc; }
        v4 m = {0, 0, 0, 0};
        for (int i = 0; i < P; i++) { m |= bitv(i * P + hbuf[i]); Th[nT][i] = (unsigned char)hbuf[i]; }
        for (int i = P; i < 16; i++) Th[nT][i] = 0;
        Tm[nT++] = m; return;
    }
    for (int y = 0; y < P; y++) {
        int s = (x + y) % P;
        if ((usedy >> y & 1) || (useds >> s & 1)) continue;
        hbuf[x] = y; tenum2(x + 1, usedy | 1 << y, useds | 1 << s);
    }
}

/* ---------- Suche ---------- */
typedef struct { int n; v4 *m; int *i; } List;   /* aufsteigende Indizes mit Masken */
typedef struct { List L[MAXK]; v4 cov[MAXK]; int lines[MAXK][16]; int nl[MAXK]; } St;

typedef struct {
    v4 *sm; int *si; size_t top, cap;      /* Listenstapel */
    long long nodes, sols, bund[MAXK + 1];
    char *buf; size_t blen, bcap;
    int est; double w, eNodes, eSols, eB[MAXK + 1];
    u64 rng; int o;
    long long limit, n0; int abort;
    double eD[200], eComp;
    double work, eWork;  /* Arbeit = bearbeitete Listeneintraege (Filter und MRV-Zaehlung); eWork: Schaetzer */ /* Schaetzer-Detail: Knoten je Tiefe (Zahl gewaehlter Linien), Knoten mit >= 1 vollstaendigen Klasse */
    /* Wurzellisten je o (Zwischenspeicher): pool0, NC (Nicht-Ursprung, trifft g1 einmal), OC (Ursprung, trifft g1 nur in 0) */
    int cacheO; List r0, rNC, rOC; size_t rcap;
} Ctx;

static void lalloc(Ctx *x, List *l, size_t n) {
    if (x->top + n > x->cap) { fprintf(stderr, "Listenstapel voll (%zu + %zu > %zu)\n", x->top, n, x->cap); exit(3); }
    l->m = x->sm + x->top; l->i = x->si + x->top; l->n = 0;
}
static void lcommit(Ctx *x, List *l) { x->top += (size_t)l->n; }
static void ctx_init(Ctx *x) {
    x->cap = (size_t)8 << 20; x->sm = aligned_alloc(32, sizeof(v4) * x->cap); x->si = malloc(sizeof(int) * x->cap); x->top = 0;
    x->cacheO = -1; x->rcap = (size_t)nT;
    x->r0.m = aligned_alloc(32, sizeof(v4) * x->rcap); x->r0.i = malloc(sizeof(int) * x->rcap);
    x->rNC.m = aligned_alloc(32, sizeof(v4) * x->rcap); x->rNC.i = malloc(sizeof(int) * x->rcap);
    x->rOC.m = aligned_alloc(32, sizeof(v4) * (size_t)nO); x->rOC.i = malloc(sizeof(int) * (size_t)nO);
    if (!x->sm || !x->si || !x->r0.m || !x->rNC.m || !x->rOC.m) { fprintf(stderr, "Speicher\n"); exit(2); }
}
static u64 xr(Ctx *x) { x->rng ^= x->rng << 13; x->rng ^= x->rng >> 7; x->rng ^= x->rng << 17; return x->rng; }

static void emit(Ctx *x, const St *s) {
    x->sols++;
    if (x->est) { x->eSols += x->w; return; }
    char line[2048]; int pos = 0;
    for (int c = 0; c < KC; c++) {
        int idx[16], nl = s->nl[c];
        for (int j = 0; j < nl; j++) idx[j] = s->lines[c][j];
        for (int a = 0; a < nl; a++) for (int b = a + 1; b < nl; b++) if (ctzv(Tm[idx[b]]) < ctzv(Tm[idx[a]])) { int t = idx[a]; idx[a] = idx[b]; idx[b] = t; }
        unsigned char lab[256];
        for (int j = 0; j < nl; j++) { v4 m = Tm[idx[j]]; for (int q = 0; q < NP; q++) if (has(m, q)) lab[q] = (unsigned char)j; }
        for (int q = 0; q < NP; q++) line[pos++] = (char)('a' + lab[q]);
        line[pos++] = c + 1 < KC ? ' ' : '\n';
    }
    if (x->blen + pos + 1 > x->bcap) { x->bcap = 2 * (x->bcap + pos + 1); x->buf = realloc(x->buf, x->bcap); }
    memcpy(x->buf + x->blen, line, pos); x->blen += pos;
}

/* Bitebenen-Zaehler wie netz.c mrv_bit/mrv_list: erste Klasse mit kleinster Zahl, darin kleinster Punkt */
#define NPL 24
static inline void addc(v4 *pl, int *npl, v4 carry, int i) {
    while (nz(carry)) { if (i == *npl) { pl[(*npl)++] = carry; return; } v4 t = pl[i] & carry; pl[i] ^= carry; carry = t; i++; }
}
static int mrv0(const St *s, int k, int *bc, int *bp) {
    int best = 1 << 30; *bc = -1; *bp = -1;
    for (int c = 0; c < k; c++) {
        if (eqv(s->cov[c], FULL)) continue;
        v4 opn = FULL & ~s->cov[c];
        v4 pl[NPL]; int npl = 0; v4 pend = {0, 0, 0, 0}; int hp = 0;
        const v4 *M = s->L[c].m; int n = s->L[c].n;
        for (int i = 0; i < n; i++) {
            v4 m = M[i] & opn;
            if (!hp) { pend = m; hp = 1; continue; }
            hp = 0;
            if (npl == 0) { pl[0] = pend ^ m; v4 cy = pend & m; npl = 1; addc(pl, &npl, cy, 1); continue; }
            v4 a = pl[0]; v4 sum = a ^ pend ^ m; v4 cy = (a & pend) | (a & m) | (pend & m); pl[0] = sum; addc(pl, &npl, cy, 1); }
        if (hp) addc(pl, &npl, pend, 0);
        v4 S = opn; int val = 0;
        for (int i = npl - 1; i >= 0; i--) { v4 z = S & ~pl[i]; if (nz(z)) S = z; else val |= 1 << i; }
        if (val < best) { best = val; *bc = c; *bp = ctzv(S); if (best == 0) return 0; }
    }
    return best;
}

static int mrv(Ctx *x, const St *s, int k, int *bc, int *bp) {
    double e = 0; for (int c = 0; c < k; c++) e += s->L[c].n;
    x->work += e; if (x->est) x->eWork += x->w * e;   /* obere Schranke: mrv0 kann frueh mit 0 enden */
    return mrv0(s, k, bc, bp);
}
/* Filter: mode 0 = disjunkt zu um, mode 1 = genau ein Schnittpunkt; optional nur Indizes > after */
static void lfilter(Ctx *x, const List *src, List *dst, v4 um, int mode, int after) {
    lalloc(x, dst, (size_t)src->n); int k = 0;
    x->work += src->n; if (x->est) x->eWork += x->w * src->n;
    const v4 *M = src->m; const int *I = src->i; int n = src->n;
    if (mode == 0) { for (int j = 0; j < n; j++) { v4 a = M[j] & um; dst->m[k] = M[j]; dst->i[k] = I[j]; k += !nz(a); } }
    else { for (int j = 0; j < n; j++) { v4 a = M[j] & um; dst->m[k] = M[j]; dst->i[k] = I[j]; k += (pc(a) == 1) & (I[j] > after); } }
    dst->n = k; lcommit(x, dst);
}

static void detail(Ctx *x, const St *s, int k) {   /* k = Zahl belegter Klassen in s */
    int d = 0, comp = 0; for (int c = 0; c < k; c++) { d += s->nl[c]; comp |= s->nl[c] == P; }
    x->eD[d] += x->w; if (comp) x->eComp += x->w;
}
static int optDetail;
static void stageC(Ctx *x, const St *s) {
    x->nodes++; if (x->est) { x->eNodes += x->w; if (optDetail) detail(x, s, KC); }
    if (x->limit && x->nodes - x->n0 >= x->limit) { x->abort = 1; return; }
    int c, q, b = mrv(x, s, KC, &c, &q);
    if (c < 0) { emit(x, s); return; }
    if (b == 0) return;
    size_t top = x->top;
    int pick = x->est ? (int)(xr(x) % b) : -1, seen = 0;
    if (x->est) x->w *= b;
    const List *Lc = &s->L[c];
    for (int i = 0; i < Lc->n; i++) { if (!has(Lc->m[i], q)) continue;
        if (x->est && seen++ != pick) continue;
        int u = Lc->i[i]; v4 um = Lc->m[i];
        St t;
        for (int d = 0; d < KC; d++) {
            lfilter(x, &s->L[d], &t.L[d], um, d == c ? 0 : 1, -1);
            t.cov[d] = s->cov[d]; t.nl[d] = s->nl[d]; memcpy(t.lines[d], s->lines[d], sizeof(int) * s->nl[d]);
        }
        t.cov[c] |= um; t.lines[c][t.nl[c]++] = u;
        stageC(x, &t); x->top = top;
        if (x->est || x->abort) return; }
}

/* Bueschelphase: Klasse j bekommt Ursprungslinie aus OC (Index > prev); NC = Nicht-Ursprungslinien mit minTyp >= o,
 * die jede gewaehlte Ursprungslinie genau einmal treffen. Gleiche Mengen wie netz.c stageB. */
static void stageB(Ctx *x, const St *s, int j, int prev, int onlyU, const List *NC, const List *OC) {
    x->nodes++; x->bund[j]++; if (x->est) { x->eNodes += x->w; x->eB[j] += x->w; if (optDetail) detail(x, s, j); }
    if (x->limit && x->nodes - x->n0 >= x->limit) { x->abort = 1; return; }
    if (j == KC) { stageC(x, s); return; }
    int st = 0; while (st < OC->n && OC->i[st] <= prev) st++;
    int nc = 0;
    if (onlyU >= 0) { for (int i = st; i < OC->n; i++) if (OC->i[i] == onlyU) nc = 1; }
    else nc = OC->n - st;
    if (nc == 0) return;
    int pick = x->est ? (int)(xr(x) % nc) : -1, seen = 0;
    if (x->est) x->w *= nc;
    size_t top = x->top;
    for (int i = st; i < OC->n; i++) {
        int u = OC->i[i]; v4 um = OC->m[i];
        if (onlyU >= 0 && u != onlyU) continue;
        if (x->est && seen++ != pick) continue;
        St t;
        for (int d = 0; d < j; d++) { lfilter(x, &s->L[d], &t.L[d], um, 1, -1); t.cov[d] = s->cov[d]; t.nl[d] = s->nl[d]; memcpy(t.lines[d], s->lines[d], sizeof(int) * s->nl[d]); }
        lfilter(x, NC, &t.L[j], um, 0, -1);
        t.cov[j] = um; t.nl[j] = 1; t.lines[j][0] = u;
        int bc, bp; int b = mrv(x, &t, j + 1, &bc, &bp);
        if (b > 0 || bc < 0) {
            List NC2, OC2;
            if (j + 1 < KC) { lfilter(x, NC, &NC2, um, 1, -1); lfilter(x, OC, &OC2, um, 1, u); }
            else { NC2.n = 0; OC2.n = 0; }
            stageB(x, &t, j + 1, u, -1, &NC2, &OC2);
        }
        x->top = top;
        if (x->est || x->abort) return;
    }
}

static void root_lists(Ctx *x, int o) {
    if (x->cacheO == o) return;
    int g1 = repOf[o]; v4 gm = Tm[g1];
    int a = 0, b = 0, c = 0;
    for (int t = 0; t < nT; t++) { if (minType[t] < o) continue; v4 m = Tm[t]; v4 in = m & gm;
        if (!nz(in)) { x->r0.m[a] = m; x->r0.i[a++] = t; }
        else if (pc(in) == 1) { if (has(m, 0)) { x->rOC.m[c] = m; x->rOC.i[c++] = t; } else { x->rNC.m[b] = m; x->rNC.i[b++] = t; } } }
    x->r0.n = a; x->rNC.n = b; x->rOC.n = c; x->cacheO = o;
}
static void root(Ctx *x, int o, int onlyG2) {
    int g1 = repOf[o];
    if (minType[g1] < o) return;
    root_lists(x, o);
    St s; memset(&s, 0, sizeof s);
    s.L[0] = x->r0; s.cov[0] = Tm[g1]; s.nl[0] = 1; s.lines[0][0] = g1;
    x->nodes++; x->bund[0]++;
    if (KC == 1) { stageC(x, &s); return; }
    stageB(x, &s, 1, -1, onlyG2, &x->rNC, &x->rOC);
}

/* ---------- Einheiten, Threads ---------- */
typedef struct { int o, g2; double est, se, work; int shard; } Unit;
static Unit *units; static int nUnits, nextUnit; static long long *nodesPerO, *solsPerO; static int *leftPerO;
static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static FILE *gout, *gjour; static long long totNodes, totSols, totB[MAXK + 1], totAbort; static double totWork; static time_t t0; static int nDone0;
static long long optLimit; static const char *optG2; static const char *optPlan, *optJournal; static int optShard = -1, optSA = 0, optSM = 1;
static double now_s(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }
static void *worker(void *arg) {
    (void)arg; Ctx x; memset(&x, 0, sizeof x); ctx_init(&x); x.limit = optLimit;
    for (;;) {
        pthread_mutex_lock(&mu); int i = nextUnit++; pthread_mutex_unlock(&mu);
        if (i >= nUnits) break;
        long long n0 = x.nodes, s0 = x.sols; double ts = now_s();
        x.top = 0; x.n0 = n0; x.abort = 0; root(&x, units[i].o, units[i].g2);
        double dt = now_s() - ts;
        pthread_mutex_lock(&mu);
        { int o = units[i].o; nodesPerO[o] += x.nodes - n0; solsPerO[o] += x.sols - s0;
          if (--leftPerO[o] == 0) fprintf(stderr, "[%ld s] o=%d vollstaendig: Knoten %lld Loesungen %lld\n", (long)(time(NULL) - t0), o, nodesPerO[o], solsPerO[o]); }
        if (x.abort) totAbort++;
        if (gjour) {
            size_t st = 0;
            while (st < x.blen) { size_t e = st; while (x.buf[e] != '\n') e++; fprintf(gjour, "S %d %d ", units[i].o, units[i].g2); fwrite(x.buf + st, 1, e - st + 1, gjour); st = e + 1; }
            fprintf(gjour, "%c %d %d %lld %lld %.3f\n", x.abort ? 'A' : 'U', units[i].o, units[i].g2, x.nodes - n0, x.sols - s0, dt); fflush(gjour);
        }
        if (x.blen) { fwrite(x.buf, 1, x.blen, gout); fflush(gout); x.blen = 0; }
        if ((i + 1) % 200 == 0) fprintf(stderr, "[%ld s] Einheit %d/%d (o=%d)\n", (long)(time(NULL) - t0), nDone0 + i + 1, nDone0 + nUnits, units[i].o);
        pthread_mutex_unlock(&mu);
    }
    pthread_mutex_lock(&mu); totNodes += x.nodes; totSols += x.sols; totWork += x.work; for (int j = 0; j <= MAXK; j++) totB[j] += x.bund[j]; pthread_mutex_unlock(&mu);
    return NULL;
}
static void make_units(int olo, int ohi) {
    units = malloc(sizeof(Unit) * ((size_t)(ohi - olo + 1) * nO + 1)); nUnits = 0;
    for (int o = ohi; o >= olo; o--) {
        if (minType[repOf[o]] < o) continue;
        if (KC == 1) { units[nUnits].o = o; units[nUnits].g2 = -1; nUnits++; continue; }
        v4 gm = Tm[repOf[o]];
        for (int i = 0; i < nO; i++) { int u = Oidx[i]; if (minType[u] < o) continue; if (pc(Tm[u] & gm) != 1) continue; units[nUnits].o = o; units[nUnits].g2 = u; nUnits++; }
    }
    for (int i = 0; i < nUnits; i++) units[i].est = 0, units[i].se = 0, units[i].shard = -1;
}
static int planS; static u64 planSeed;
static void *plan_worker(void *arg) {
    (void)arg; Ctx x; memset(&x, 0, sizeof x); ctx_init(&x); x.est = 1;
    for (;;) {
        pthread_mutex_lock(&mu); int i = nextUnit++; pthread_mutex_unlock(&mu);
        if (i >= nUnits) break;
        x.rng = (planSeed * 0x9E3779B97F4A7C15ULL) ^ ((u64)(units[i].o + 1) * 0xBF58476D1CE4E5B9ULL) ^ ((u64)(units[i].g2 + 2) * 0x94D049BB133111EBULL) ^ 12345;
        if (!x.rng) x.rng = 1;
        double sn = 0, sn2 = 0, sw = 0;
        for (int r = 0; r < planS; r++) { x.w = 1; x.eNodes = 0; x.eSols = 0; x.eWork = 0; x.top = 0; root(&x, units[i].o, units[i].g2); sn += x.eNodes; sn2 += x.eNodes * x.eNodes; sw += x.eWork; }
        units[i].est = sn / planS; units[i].work = sw / planS; units[i].se = sqrt(fmax(0, sn2 / planS - units[i].est * units[i].est) / planS);
    }
    return NULL;
}
static int cmp_est_desc(const void *a, const void *b) {
    const Unit *u = a, *v = b;
    if (u->est != v->est) return u->est < v->est ? 1 : -1;
    if (u->o != v->o) return u->o - v->o;
    return u->g2 - v->g2;
}

int main(int argc, char **argv) {
    { int k = 1; for (int i = 1; i < argc; i++) {
        const char *a = argv[i];
        if (!strncmp(a, "--plan=", 7)) optPlan = a + 7;
        else if (!strncmp(a, "--shard=", 8)) optShard = atoi(a + 8);
        else if (!strncmp(a, "--journal=", 10)) optJournal = a + 10;
        else if (!strncmp(a, "--knotenlimit=", 14)) optLimit = atoll(a + 14);
        else if (!strcmp(a, "--detail")) optDetail = 1;
        else if (!strncmp(a, "--g2=", 5)) optG2 = a + 5;
        else if (!strncmp(a, "--stichprobe=", 13)) { if (sscanf(a + 13, "%d/%d", &optSA, &optSM) != 2 || optSM < 1) { fprintf(stderr, "--stichprobe=a/m\n"); return 1; } }
        else if (!strncmp(a, "--zaehl=", 8)) { if (strcmp(a + 8, "liste")) { fprintf(stderr, "netz13 kennt nur --zaehl=liste\n"); return 1; } }
        else if (!strncmp(a, "--", 2)) { fprintf(stderr, "unbekannte Option %s\n", a); return 1; }
        else argv[k++] = argv[i]; }
      argc = k; argv[argc] = NULL; }
    if (argc < 3) { fprintf(stderr, "Aufruf siehe Kopf\n"); return 1; }
    const char *mode = argv[1]; int p = atoi(argv[2]);
    double ts0 = now_s(); setup(p);
    fprintf(stderr, "Vorberechnung %.1f s\n", now_s() - ts0);
    nodesPerO = calloc(nOrb + 1, sizeof(long long)); solsPerO = calloc(nOrb + 1, sizeof(long long)); leftPerO = calloc(nOrb + 1, sizeof(int));
    if (!strcmp(mode, "info")) {
        int nlin = 0; for (int i = 0; i < nO; i++) { int u = Oidx[i], lin = 1; for (int x = 0; x < P; x++) if (Th[u][x] != (Th[u][1] * x) % P) lin = 0; nlin += lin; }
        printf("p=%d Transversalen=%d Ursprung=%d davon linear=%d |H_0|=%d Bahnen(H_0)=%d\n", P, nT, nO, nlin, nG, nOrb);
        int *lenCnt = calloc(nG + 1, sizeof(int)); for (int o = 0; o < nOrb; o++) lenCnt[orbSize[o]]++;
        printf("Bahnlaengen (Laenge^Anzahl):"); for (int l = nG; l >= 1; l--) if (lenCnt[l]) printf(" %d^%d", l, lenCnt[l]); printf("\n");
        long long *cntMin = calloc(nOrb, sizeof(long long)); for (int t = 0; t < nT; t++) cntMin[minType[t]]++;
        int nH = 0; for (int o = 0; o < nOrb; o++) if (cntMin[o]) nH++;
        printf("H-Bahnen auf Transversalen (= Werte von minTyp): %d\n", nH);
        printf("# o  H-Bahngroesse  H_0-Bahnlaenge(o)  Einheiten(g_2)  Vertreter h(0..p-1)\n");
        for (int o = 0; o < nOrb; o++) { if (!cntMin[o]) continue; if (minType[repOf[o]] != o) { printf("WARNUNG o=%d\n", o); continue; }
            int ne = 0; v4 gm = Tm[repOf[o]]; for (int i = 0; i < nO; i++) { int u = Oidx[i]; if (minType[u] >= o && pc(Tm[u] & gm) == 1) ne++; }
            printf("o %d %lld %d %d ", o, cntMin[o], orbSize[o], ne); for (int x = 0; x < P; x++) printf("%c", "0123456789ABC"[Th[repOf[o]][x]]); printf("\n"); }
        return 0;
    }
    if (!strcmp(mode, "pairs")) {
        long long np = 0; for (int i = 0; i < nO; i++) { v4 a = Tm[Oidx[i]]; for (int j = i + 1; j < nO; j++) np += pc(a & Tm[Oidx[j]]) == 1; }
        printf("Paare von Ursprungsgraphen mit Schnitt nur im Ursprung: %lld von %lld\n", np, (long long)nO * (nO - 1) / 2); return 0;
    }
    if (argc < 4) return 1;
    KC = atoi(argv[3]); if (KC < 1 || KC > MAXK) { fprintf(stderr, "K <= %d\n", MAXK); return 1; }
    if (!strcmp(mode, "est")) {
        int S = atoi(argv[4]); u64 seed = (u64)atoll(argv[5]);
        int olo = 0, ohi = nOrb - 1; if (argc > 6) olo = ohi = atoi(argv[6]);
        Ctx x; memset(&x, 0, sizeof x); ctx_init(&x); x.est = 1;
        x.rng = seed * 0x9E3779B97F4A7C15ULL + 12345;
        double total = 0, totVar = 0, totSol = 0, totBu[MAXK + 1] = {0};
        double c0 = now_s(); long long n0 = x.nodes;
        for (int o = olo; o <= ohi; o++) {
            double sn = 0, sn2 = 0, ss = 0, sb[MAXK + 1] = {0}; memset(x.eD, 0, sizeof x.eD); x.eComp = 0; x.eWork = 0;
            for (int r = 0; r < S; r++) { x.w = 1; x.eNodes = 0; x.eSols = 0; for (int j = 0; j <= MAXK; j++) x.eB[j] = 0; x.top = 0; root(&x, o, -1);
                sn += x.eNodes; sn2 += x.eNodes * x.eNodes; ss += x.eSols; for (int j = 0; j <= KC; j++) sb[j] += x.eB[j]; }
            double m = sn / S, var = fmax(0, sn2 / S - m * m) / S;
            total += m; totVar += var; totSol += ss / S; for (int j = 0; j <= KC; j++) totBu[j] += sb[j] / S;
            if (olo == ohi || argc > 6) printf("o=%d: Knoten %.4g (SE %.2g) Loesungen %.3g\n", o, m, sqrt(var), ss / S);
            else printf("  o=%2d (Laenge %2d, minTyp(rep)=%d): Knoten %.4g (SE %.2g)  Bueschel K: %.3g\n", o, orbSize[o], minType[repOf[o]], m, sqrt(var), sb[KC] / S);
            if (optDetail) { printf("D o=%d Bueschel", o); for (int j = 1; j <= KC; j++) printf(" %.4g", sb[j] / S);
                printf(" | Arbeit %.4g | ab_voller_Klasse %.4g | Tiefe", x.eWork / S, x.eComp / S); for (int d = 0; d < 200; d++) if (x.eD[d] > 0) printf(" %d:%.3g", d, x.eD[d] / S); printf("\n"); }
        }
        double sec = now_s() - c0;
        printf("p=%d K=%d S=%d je o: Summe Knoten %.4g (SE %.2g), Loesungen %.4g, Bueschel j=1..K:", P, KC, S, total, sqrt(totVar), totSol);
        for (int j = 1; j <= KC; j++) printf(" %.3g", totBu[j]);
        printf("  Zeit je Knoten %.3g us\n", 1e6 * sec / (double)(x.nodes - n0 > 0 ? x.nodes - n0 : 1));
        return 0;
    }
    if (!strcmp(mode, "plan") || !strcmp(mode, "einh")) {
        int isPlan = !strcmp(mode, "plan");
        if (argc < (isPlan ? 10 : 9)) { fprintf(stderr, "netz13 plan p K S seed N planfile olo ohi [threads] | einh p K S seed m olo ohi [threads]\n"); return 1; }
        planS = atoi(argv[4]); planSeed = (u64)atoll(argv[5]);
        int N = 0, m = 1, olo, ohi, threads; const char *pf = NULL;
        if (isPlan) { N = atoi(argv[6]); pf = argv[7]; olo = atoi(argv[8]); ohi = atoi(argv[9]); threads = argc > 10 ? atoi(argv[10]) : 4; }
        else { m = atoi(argv[6]); olo = atoi(argv[7]); ohi = atoi(argv[8]); threads = argc > 9 ? atoi(argv[9]) : 4; }
        make_units(olo, ohi);
        int *cntO = calloc(nOrb, sizeof(int));
        if (!isPlan) { /* jede m-te Einheit je o; mit --g2=a,b,... nur diese g_2 */
            int k = 0, last = -1, ii = 0; for (int i = 0; i < nUnits; i++) { if (units[i].o != last) { last = units[i].o; ii = 0; } cntO[units[i].o]++;
                int take = ii++ % m == 0;
                if (optG2) { take = 0; char buf[4096]; snprintf(buf, sizeof buf, ",%s,", optG2); char key[32]; snprintf(key, sizeof key, ",%d,", units[i].g2); take = strstr(buf, key) != NULL; }
                if (take) units[k++] = units[i]; } nUnits = k; }
        t0 = time(NULL); nextUnit = 0;
        pthread_t th[64]; for (int i = 0; i < threads; i++) pthread_create(&th[i], NULL, plan_worker, NULL);
        for (int i = 0; i < threads; i++) pthread_join(th[i], NULL);
        if (!isPlan) {
            printf("# einh p=%d K=%d S=%d seed=%llu m=%d o=%d..%d Stichprobe=%d Zeit %ld s\n", P, KC, planS, (unsigned long long)planSeed, m, olo, ohi, nUnits, (long)(time(NULL) - t0));
            printf("# Zeilen: E o g2 Schaetzung_Knoten SE Schaetzung_Arbeit ; N o Einheiten_gesamt\n");
            for (int o = ohi; o >= olo; o--) if (cntO[o]) printf("N %d %d\n", o, cntO[o]);
            for (int i = 0; i < nUnits; i++) printf("E %d %d %.6g %.3g %.6g\n", units[i].o, units[i].g2, units[i].est, units[i].se, units[i].work);
            return 0;
        }
        qsort(units, nUnits, sizeof(Unit), cmp_est_desc);
        double *load = calloc(N, sizeof(double)); int *cntS = calloc(N, sizeof(int)); double tot = 0;
        for (int i = 0; i < nUnits; i++) { int bk = 0; for (int k = 1; k < N; k++) if (load[k] < load[bk]) bk = k; units[i].shard = bk; load[bk] += units[i].est; cntS[bk]++; tot += units[i].est; }
        FILE *f = fopen(pf, "w");
        fprintf(f, "# netz plan p=%d K=%d S=%d seed=%llu N=%d o=%d..%d Einheiten=%d Summe_Schaetzung=%.6g\n", P, KC, planS, (unsigned long long)planSeed, N, olo, ohi, nUnits, tot);
        fprintf(f, "# Spalten: o g2 Schaetzung_Knoten Shard\n");
        for (int i = 0; i < nUnits; i++) fprintf(f, "%d %d %.6g %d\n", units[i].o, units[i].g2, units[i].est, units[i].shard);
        fclose(f);
        printf("Plan p=%d K=%d o=%d..%d: Einheiten %d, Schaetzung gesamt %.4g Knoten, N=%d Shards, Planzeit %ld s\n", P, KC, olo, ohi, nUnits, tot, N, (long)(time(NULL) - t0));
        for (int k = 0; k < N; k++) printf("  Shard %d: Einheiten %d, Schaetzung %.4g Knoten (%.1f%%)\n", k, cntS[k], load[k], 100 * load[k] / tot);
        return 0;
    }
    if (!strcmp(mode, "run")) {
        int threads = atoi(argv[4]); const char *outname = argv[5];
        int olo = 0, ohi = nOrb - 1; if (argc > 7) { olo = atoi(argv[6]); ohi = atoi(argv[7]); }
        if (optPlan) {
            if (optShard < 0) { fprintf(stderr, "--plan braucht --shard=k\n"); return 1; }
            make_units(olo, ohi); int nAll = nUnits; Unit *all = units;
            char *isU = calloc((size_t)(nOrb + 1) * nT, 1);
            for (int i = 0; i < nAll; i++) isU[(size_t)all[i].o * nT + all[i].g2] = 1;
            FILE *f = fopen(optPlan, "r"); if (!f) { fprintf(stderr, "Plan fehlt: %s\n", optPlan); return 1; }
            units = malloc(sizeof(Unit) * (size_t)(nAll + 1)); nUnits = 0; char line[512]; int nPlan = 0;
            while (fgets(line, sizeof line, f)) { if (line[0] == '#') continue; Unit u; if (sscanf(line, "%d %d %lf %d", &u.o, &u.g2, &u.est, &u.shard) != 4) continue;
                nPlan++;
                if (u.o < olo || u.o > ohi || u.g2 < 0 || u.g2 >= nT || isU[(size_t)u.o * nT + u.g2] != 1) { fprintf(stderr, "Plan: Einheit (%d, %d) ausserhalb von o=%d..%d oder doppelt\n", u.o, u.g2, olo, ohi); return 1; }
                isU[(size_t)u.o * nT + u.g2] = 2;
                if (u.shard == optShard) units[nUnits++] = u; }
            fclose(f);
            if (nPlan != nAll) { fprintf(stderr, "Plan deckt %d von %d Einheiten ab\n", nPlan, nAll); return 1; }
            free(isU); free(all);
        } else make_units(olo, ohi);
        if (optSM > 1) { int k = 0; for (int i = 0; i < nUnits; i++) if (i % optSM == optSA) units[k++] = units[i]; nUnits = k; }
        if (optJournal) {
            FILE *j = fopen(optJournal, "r"); long keep = 0; int nd = 0;
            char *done = calloc((size_t)(nOrb + 1) * nT, 1);
            if (j) { static char ln[16384]; long pos = 0;
                while (fgets(ln, sizeof ln, j)) { size_t L = strlen(ln); pos += (long)L; if (L == 0 || ln[L - 1] != '\n') break;
                    int o, g; if (ln[0] == 'U' && sscanf(ln + 2, "%d %d", &o, &g) == 2) { if (g < 0 || g >= nT || done[(size_t)o * nT + g]) { fprintf(stderr, "Journal: Einheit doppelt (%d, %d)\n", o, g); return 1; } done[(size_t)o * nT + g] = 1; nd++; keep = pos; } }
                fclose(j);
                if (truncate(optJournal, keep) != 0) { perror("truncate"); return 1; } }
            int k = 0; for (int i = 0; i < nUnits; i++) if (!done[(size_t)units[i].o * nT + units[i].g2]) units[k++] = units[i];
            if (nd + k != nUnits) { fprintf(stderr, "Journal enthaelt Einheiten, die nicht zu diesem Lauf gehoeren (%d erledigt, %d offen, %d gesamt)\n", nd, k, nUnits); return 1; }
            nDone0 = nd; nUnits = k; free(done);
            fprintf(stderr, "Journal %s: %d Einheiten erledigt, %d offen\n", optJournal, nd, nUnits);
            gjour = fopen(optJournal, "a");
            gout = fopen(outname, nd ? "a" : "w");
        } else gout = fopen(outname, "w");
        for (int i = 0; i < nUnits; i++) leftPerO[units[i].o]++;
        t0 = time(NULL); double w0 = now_s();
        pthread_t th[64]; for (int i = 0; i < threads; i++) pthread_create(&th[i], NULL, worker, NULL);
        for (int i = 0; i < threads; i++) pthread_join(th[i], NULL);
        fclose(gout); if (gjour) fclose(gjour);
        double wall = now_s() - w0;
        printf("p=%d K=%d o=%d..%d Einheiten %d: Knoten %lld Loesungen %lld Bueschel", P, KC, olo, ohi, nUnits, totNodes, totSols);
        for (int j = 1; j <= KC; j++) printf(" B%d=%lld", j, totB[j]);
        printf("  Wanduhr %ld s, Threads %d\n", (long)(time(NULL) - t0), threads);
        fprintf(stderr, "Arbeit %.4g Listeneintraege, %.3g ns je Eintrag und Thread (Wanduhr x Threads / Arbeit)\n", totWork, totWork > 0 ? 1e9 * wall * threads / totWork : 0);
        if (optLimit) printf("Knotenlimit %lld: abgebrochene Einheiten %lld (Zahlen dieser Einheiten unvollstaendig)\n", optLimit, totAbort);
        fprintf(stderr, "Zaehlweg liste (netz13), Wanduhr %.2f s, Durchsatz %.4g Knoten/s\n", wall, wall > 0 ? totNodes / wall : 0);
        return 0;
    }
    return 1;
}
