/* netz.c -- Netze der Primordnung p mit 3 + K Klassen, die das zyklische 3-Netz
 * (Ankerklassen x = c, y = c, x + y = c ueber Z_p) enthalten. Vollstaendige Aufzaehlung
 * der K weiteren Klassen bis auf die Automorphismengruppe H des Ankernetzes
 * (Translationen, Skalare, Vertauschungen der Ankerklassen; |H| = 6 p^2 (p-1)).
 *
 * Modelle:
 *   Punkt (x, y) hat Index x*p + y (p <= 11, also <= 121 Bits in einem u128).
 *   Eine Linie einer weiteren Klasse ist eine Transversale des Cayleyquadrats von Z_p:
 *   Graph y = h(x) einer Permutation h, fuer die x + h(x) ebenfalls Permutation ist.
 *   Eine weitere Klasse ("Partner") ist eine Zerlegung der p^2 Punkte in p disjunkte Transversalen.
 *   Zwei Klassen sind orthogonal, wenn je zwei ihrer Linien genau einen Punkt teilen.
 *
 * Symmetrie (Begruendung im Bericht, Abschnitt Methode):
 *   H_0 = Stabilisator des Ursprungs = lineare Abbildungen, erzeugt von Skalar s*I,
 *   (x,y) -> (y,x), (x,y) -> (x,-x-y); Ordnung 6(p-1). Bahnen von H_0 auf den Ursprungsgraphen
 *   werden nach absteigender Bahnlaenge nummeriert. Typ einer Linie L an einem Punkt q in L:
 *   Bahnnummer von L - q. minTyp(L) = min_q Typ(L, q). Fuer jedes Netz N sei m(N) das Minimum
 *   der Typen aller Linien der K Klassen an allen Punkten; nach Translation und H_0 enthaelt
 *   ein Bild von N den Bahnvertreter rep(m) als Ursprungslinie, und alle seine Linien haben
 *   minTyp >= m. Daher genuegt fuer jedes o: Netze mit rep(o) im Ursprung (Klasse 1), alle
 *   Linien mit minTyp >= o.
 *
 * Suche je o:
 *   Stufe B (Bueschel): Linien durch den Ursprung g_1 = rep(o), g_2 < ... < g_K (Index),
 *   paarweise nur im Ursprung schneidend. Nach jeder Wahl Vorwaertspruefung: jede offene
 *   Zelle (Punkt, Klasse) braucht eine Kandidatenlinie.
 *   Stufe C (Ergaenzung): MRV-Tiefensuche ueber offene Zellen; Kandidaten der Klasse c sind
 *   Transversalen mit minTyp >= o, disjunkt zu allen Linien von c, mit genau einem
 *   Schnittpunkt mit jeder gewaehlten Linie jeder anderen Klasse (Bitmengen D[u], E[u]).
 *   Jede Loesung ist ein (3+K)-Netz; Ausgabe: K Woerter mit p*p Linienlabels ('a'+j) je Klasse.
 *
 * Aufruf:
 *   netz info  p                      Zaehlungen: Transversalen, Ursprungsgraphen, H_0-Bahnen
 *   netz mates p                      alle Partner (exakte Ueberdeckung), je Ursprungsgraph (nur kleine p)
 *   netz pairs p                      Ursprungsgraph-Paare, die sich nur im Ursprung treffen
 *   netz est   p K S seed [o]         Knuth-Schaetzer (S Stichproben je o), Knoten und Loesungen
 *   netz run   p K threads out [olo ohi]   Volllauf (pthreads), Loesungen nach out; Einheiten (o, g_2) in
 *                                     absteigender o-Reihenfolge, Meldung auf stderr, sobald ein o vollstaendig ist
 *   netz plan  p K S seed N planfile olo ohi [threads]
 *                                     Shard-Plan: Knuth-Schaetzer je Einheit (o, g_2) (S Pfade, Saat je Einheit aus
 *                                     seed, o, g_2), dann LPT-Verteilung auf N Shards; Zeilen "o g2 Schaetzung Shard"
 *   Optionen zu run (an beliebiger Stelle):
 *     --plan=datei --shard=k          nur die Einheiten, die der Plan der Shard k zuweist (Plan wird gegen die
 *                                     Einheitenmenge fuer olo..ohi geprueft: jede genau einmal)
 *     --journal=datei                 je fertige Einheit "S o g2 <Woerter>" je Loesung, dann "U o g2 Knoten Loesungen
 *                                     Sekunden"; Wiederaufnahme: erledigte Einheiten werden uebersprungen
 *     --stichprobe=a/m                nur Einheiten mit Listenindex i, i mod m = a
 *   Option fuer alle Modi: --zaehl=alt|bit|liste (Vorgabe liste). Gleicher Suchbaum in allen drei Wegen:
 *     alt   Einzelzaehlung der Kandidaten je Punkt, Pools als Bitmengen ueber alle Transversalen (wie bis 21.12.)
 *     bit   Bitebenen-Zaehler (bit-sliced) je Klasse, Pools als Bitmengen
 *     liste Bitebenen-Zaehler, Pools der Ergaenzungsphase als aufsteigende Indexlisten
 *   netz trans p K out                Teilergebnis: nur Partner mit nichttrivialer Translationssymmetrie
 *   netz fix   p K out h_1 .. h_K     Kontrolle: Suche ab festem Bueschel (ohne Symmetrie, ohne Typschranke)
 * std-only C (gcc, __int128, pthreads).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <math.h>
#include <pthread.h>
#include <unistd.h>

typedef unsigned __int128 u128;
typedef uint64_t u64;
static int P, NP, nT, KC, W;
static u128 *Tm;
static unsigned char (*Th)[16];
static u128 FULL;
static int nO, *Oidx, *posO;  /* Ursprungsgraphen */
static int *orbitOf;          /* je Transversale durch 0: Bahnnummer; sonst -1 */
static int *repOf;            /* je Bahn: Vertreter (Transversalenindex) */
static int *orbSize;
static int nOrb;
static int *minType;          /* je Transversale */
static u64 *Dm, *Em, *PtM;    /* Bitmengen: D[u] disjunkt, E[u] genau ein Schnittpunkt, Pt[q] Linien durch q */

static inline u128 bit(int i) { return ((u128)1) << i; }
static inline int pc(u128 m) { return __builtin_popcountll((u64)m) + __builtin_popcountll((u64)(m >> 64)); }
static inline int ctz128(u128 m) { u64 lo = (u64)m; return lo ? __builtin_ctzll(lo) : 64 + __builtin_ctzll((u64)(m >> 64)); }

static int hbuf[16];
static void tenum(int x, int usedy, int useds) {
    if (x == P) {
        u128 m = 0;
        for (int i = 0; i < P; i++) { m |= bit(i * P + hbuf[i]); Th[nT][i] = (unsigned char)hbuf[i]; }
        Tm[nT++] = m; return;
    }
    for (int y = 0; y < P; y++) {
        int s = (x + y) % P;
        if ((usedy >> y & 1) || (useds >> s & 1)) continue;
        hbuf[x] = y; tenum(x + 1, usedy | 1 << y, useds | 1 << s);
    }
}

static int HS; static u128 *hk; static int *hv;
static u64 hmix(u128 m) { u64 a = (u64)m, b = (u64)(m >> 64); a ^= b * 0x9E3779B97F4A7C15ULL; a ^= a >> 31; a *= 0xBF58476D1CE4E5B9ULL; a ^= a >> 29; return a; }
static void hput(u128 m, int v) { u64 i = hmix(m) & (HS - 1); while (hv[i] >= 0) i = (i + 1) & (HS - 1); hk[i] = m; hv[i] = v; }
static int hget(u128 m) { u64 i = hmix(m) & (HS - 1); while (hv[i] >= 0) { if (hk[i] == m) return hv[i]; i = (i + 1) & (HS - 1); } return -1; }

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
static u128 mapmask(const int *A, u128 m, int tx, int ty) {
    u128 r = 0;
    while (m) { int b = ctz128(m); m &= m - 1; int x = b / P, y = b % P; int X = ((A[0]*x + A[1]*y + tx) % P + P) % P, Y = ((A[2]*x + A[3]*y + ty) % P + P) % P; r |= bit(X * P + Y); }
    return r;
}

static void setup(int p, int bits) {
    P = p; NP = P * P; FULL = 0; for (int i = 0; i < NP; i++) FULL |= bit(i);
    Tm = malloc(sizeof(u128) * 200000); Th = malloc(16 * 200000); nT = 0; tenum(0, 0, 0);
    HS = 1; while (HS < 4 * nT) HS <<= 1; hk = malloc(sizeof(u128) * HS); hv = malloc(sizeof(int) * HS);
    for (int i = 0; i < HS; i++) hv[i] = -1;
    for (int t = 0; t < nT; t++) hput(Tm[t], t);
    Oidx = malloc(sizeof(int) * nT); posO = malloc(sizeof(int) * nT); nO = 0;
    for (int t = 0; t < nT; t++) { posO[t] = -1; if (Tm[t] & 1) { posO[t] = nO; Oidx[nO++] = t; } }
    build_group();
    /* Bahnen auf Ursprungsgraphen, dann Umnummerierung nach absteigender Laenge (stabil) */
    int *tmpOrb = malloc(sizeof(int) * nT); for (int t = 0; t < nT; t++) tmpOrb[t] = -1;
    int nTmp = 0; int *tmpRep = malloc(sizeof(int) * nO), *tmpSize = calloc(nO, sizeof(int));
    for (int i = 0; i < nO; i++) { int u = Oidx[i]; if (tmpOrb[u] >= 0) continue; tmpRep[nTmp] = u;
        for (int g = 0; g < nG; g++) { int t = hget(mapmask(G[g], Tm[u], 0, 0)); if (t < 0 || posO[t] < 0) { fprintf(stderr, "Bildfehler\n"); exit(2); } if (tmpOrb[t] < 0) { tmpOrb[t] = nTmp; tmpSize[nTmp]++; } }
        nTmp++; }
    int *perm = malloc(sizeof(int) * nTmp); for (int i = 0; i < nTmp; i++) perm[i] = i;
    for (int a = 1; a < nTmp; a++) { int v = perm[a], b = a; while (b > 0 && tmpSize[perm[b - 1]] < tmpSize[v]) { perm[b] = perm[b - 1]; b--; } perm[b] = v; }
    int *inv = malloc(sizeof(int) * nTmp); for (int i = 0; i < nTmp; i++) inv[perm[i]] = i;
    nOrb = nTmp; orbitOf = malloc(sizeof(int) * nT); repOf = malloc(sizeof(int) * nOrb); orbSize = malloc(sizeof(int) * nOrb);
    for (int t = 0; t < nT; t++) orbitOf[t] = tmpOrb[t] < 0 ? -1 : inv[tmpOrb[t]];
    for (int i = 0; i < nOrb; i++) { repOf[i] = tmpRep[perm[i]]; orbSize[i] = tmpSize[perm[i]]; }
    free(tmpOrb); free(tmpRep); free(tmpSize); free(perm); free(inv);
    /* minTyp */
    minType = malloc(sizeof(int) * nT);
    int id[4] = {1, 0, 0, 1};
    for (int t = 0; t < nT; t++) { int mn = 1 << 30; u128 m = Tm[t];
        while (m) { int b = ctz128(m); m &= m - 1; int x = b / P, y = b % P; int s = hget(mapmask(id, Tm[t], P - x, P - y)); if (s < 0 || orbitOf[s] < 0) { fprintf(stderr, "Translationsfehler\n"); exit(2); } if (orbitOf[s] < mn) mn = orbitOf[s]; }
        minType[t] = mn; }
    if (!bits) return;
    W = (nT + 63) / 64;
    Dm = calloc((size_t)nT * W, 8); Em = calloc((size_t)nT * W, 8); PtM = calloc((size_t)NP * W, 8);
    for (int a = 0; a < nT; a++) {
        for (int b = 0; b < nT; b++) { int k = pc(Tm[a] & Tm[b]); if (k == 0) Dm[(size_t)a * W + b / 64] |= 1ULL << (b % 64); else if (k == 1) Em[(size_t)a * W + b / 64] |= 1ULL << (b % 64); }
        u128 m = Tm[a]; while (m) { int q = ctz128(m); m &= m - 1; PtM[(size_t)q * W + a / 64] |= 1ULL << (a % 64); }
    }
}

/* ---------- Partner (exakte Ueberdeckung) ---------- */
static long long mcount;
static void mcover(u128 cov, const int *L, int n) {
    if (cov == FULL) { mcount++; return; }
    int cnt[128]; memset(cnt, 0, sizeof cnt);
    for (int i = 0; i < n; i++) { u128 m = Tm[L[i]]; while (m) { cnt[ctz128(m)]++; m &= m - 1; } }
    int best = -1, bc = 1 << 30;
    for (int q = 0; q < NP; q++) if (!((cov >> q) & 1) && cnt[q] < bc) { bc = cnt[q]; best = q; }
    if (bc == 0) return;
    int *NL = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i < n; i++) { int t = L[i]; if (!((Tm[t] >> best) & 1)) continue; int k = 0; for (int j = 0; j < n; j++) if (!(Tm[L[j]] & Tm[t])) NL[k++] = L[j]; mcover(cov | Tm[t], NL, k); }
    free(NL);
}

/* ---------- Suche ---------- */
#define MAXK 5
#define MAXDEPTH 64
typedef struct {
    u64 *pool[MAXK]; u128 cov[MAXK]; int lines[MAXK][16]; int nl[MAXK];
} State;

typedef struct {
    u64 *stack; int top;      /* Pools: Stapel von Bitmengen */
    long long nodes, sols, bund[MAXK + 1];
    FILE *out; char *buf; size_t blen, bcap;
    int est; double w, eNodes, eSols, eB[MAXK + 1];
    u64 rng; int o; const u64 *R;
    int *lstack; size_t ltop;  /* Kandidatenlisten (Zaehlweg liste): Stapelspeicher */
} Ctx;

static u64 *newset(Ctx *x) { u64 *r = x->stack + (size_t)x->top * W; x->top++; if (x->top > MAXDEPTH * (MAXK + 1)) { fprintf(stderr, "Stapel voll\n"); exit(3); } return r; }
static u64 xr(Ctx *x) { x->rng ^= x->rng << 13; x->rng ^= x->rng >> 7; x->rng ^= x->rng << 17; return x->rng; }

static void emit_lines(Ctx *x, int (*lines)[16], const int *nls);
static void emit(Ctx *x, const State *s) { emit_lines(x, (int (*)[16])s->lines, s->nl); }
static void emit_lines(Ctx *x, int (*lines)[16], const int *nls) {
    x->sols++;
    if (x->est) { x->eSols += x->w; return; }
    char line[1024]; int pos = 0;
    for (int c = 0; c < KC; c++) {
        int idx[16], nl = nls[c];
        for (int j = 0; j < nl; j++) idx[j] = lines[c][j];
        for (int a = 0; a < nl; a++) for (int b = a + 1; b < nl; b++) if (ctz128(Tm[idx[b]]) < ctz128(Tm[idx[a]])) { int t = idx[a]; idx[a] = idx[b]; idx[b] = t; }
        unsigned char lab[128];
        for (int j = 0; j < nl; j++) { u128 m = Tm[idx[j]]; while (m) { lab[ctz128(m)] = (unsigned char)j; m &= m - 1; } }
        for (int q = 0; q < NP; q++) line[pos++] = (char)('a' + lab[q]);
        line[pos++] = c + 1 < KC ? ' ' : '\n';
    }
    if (x->blen + pos + 1 > x->bcap) { x->bcap = 2 * (x->bcap + pos + 1); x->buf = realloc(x->buf, x->bcap); }
    memcpy(x->buf + x->blen, line, pos); x->blen += pos;
}

/* MRV ueber offene Zellen der Klassen 0..k-1; Rueckgabe minimale Kandidatenzahl.
 * Gewaehlt wird die erste Klasse c (aufsteigend) mit kleinster Zahl, darin der kleinste Punkt q mit dieser Zahl;
 * Rueckgabe 0 sofort, sobald eine Zelle ohne Kandidat gefunden ist. Beide Zaehlwege (alt: Einzelzaehlung je Punkt,
 * bit: Bitebenen-Zaehler) liefern dieselbe Wahl (c, q) und denselben Rueckgabewert. */
static int ZMODE = 2;  /* --zaehl=alt (0), bit (1) oder liste (2, Vorgabe) */
static int mrv_alt(const State *s, int k, int *bc, int *bp) {
    int best = 1 << 30; *bc = -1; *bp = -1;
    for (int c = 0; c < k; c++) {
        if (s->cov[c] == FULL) continue;
        int cnt[128]; memset(cnt, 0, sizeof cnt);
        u128 opn = FULL & ~s->cov[c];
        for (int wd = 0; wd < W; wd++) { u64 v = s->pool[c][wd]; while (v) { int t = wd * 64 + __builtin_ctzll(v); v &= v - 1; u128 m = Tm[t] & opn; while (m) { cnt[ctz128(m)]++; m &= m - 1; } } }
        u128 o = opn;
        while (o) { int q = ctz128(o); o &= o - 1; if (cnt[q] < best) { best = cnt[q]; *bc = c; *bp = q; if (best == 0) return 0; } }
    }
    return best;
}
/* Bitweise Zaehlung: pl[i] = Bit i des Zaehlers aller Punkte (u128 je Ebene). Zwei Linien werden mit einem
 * Volladdierer auf Ebene 0 zugleich addiert (Uebertrag zweier Ebenen-0-Bits laeuft in Ebene 1 weiter). */
#define NPL 20
static inline void addc(u128 *pl, int *npl, u128 carry, int i) {
    while (carry) { if (i == *npl) { pl[(*npl)++] = carry; return; } u128 t = pl[i] & carry; pl[i] ^= carry; carry = t; i++; }
}
static int mrv_bit(const State *s, int k, int *bc, int *bp) {
    int best = 1 << 30; *bc = -1; *bp = -1;
    for (int c = 0; c < k; c++) {
        if (s->cov[c] == FULL) continue;
        u128 opn = FULL & ~s->cov[c];
        u128 pl[NPL]; int npl = 0; u128 pend = 0; int hp = 0;
        const u64 *pool = s->pool[c];
        for (int wd = 0; wd < W; wd++) { u64 v = pool[wd]; while (v) { int t = wd * 64 + __builtin_ctzll(v); v &= v - 1;
            u128 m = Tm[t] & opn;
            if (!hp) { pend = m; hp = 1; continue; }
            hp = 0;
            if (npl == 0) { pl[0] = pend ^ m; u128 cy = pend & m; npl = 1; addc(pl, &npl, cy, 1); continue; }
            u128 a = pl[0]; u128 sum = a ^ pend ^ m; u128 cy = (a & pend) | (a & m) | (pend & m); pl[0] = sum; addc(pl, &npl, cy, 1); } }
        if (hp) addc(pl, &npl, pend, 0);
        /* Minimum ueber die offenen Punkte, von der hoechsten Ebene abwaerts */
        u128 S = opn; int val = 0;
        for (int i = npl - 1; i >= 0; i--) { u128 z = S & ~pl[i]; if (z) S = z; else val |= 1 << i; }
        if (val < best) { best = val; *bc = c; *bp = ctz128(S); if (best == 0) return 0; }
    }
    return best;
}
static inline int mrv(const State *s, int k, int *bc, int *bp) { return ZMODE ? mrv_bit(s, k, bc, bp) : mrv_alt(s, k, bc, bp); }

static void child(Ctx *x, const State *s, State *t, int c, int u, int k) {
    const u64 *D = Dm + (size_t)u * W, *E = Em + (size_t)u * W;
    for (int d = 0; d < k; d++) {
        u64 *np = newset(x); const u64 *op = s->pool[d]; const u64 *F = d == c ? D : E;
        for (int wd = 0; wd < W; wd++) np[wd] = op[wd] & F[wd];
        t->pool[d] = np; t->cov[d] = s->cov[d]; t->nl[d] = s->nl[d]; memcpy(t->lines[d], s->lines[d], sizeof(int) * s->nl[d]);
    }
    t->cov[c] |= Tm[u]; t->lines[c][t->nl[c]++] = u;
}

/* ---------- Zaehlweg liste: Pools als aufsteigende Indexlisten statt Bitmengen ueber alle nT Transversalen.
 * Gleiche Kandidatenmengen, gleiche Reihenfolge, gleiche MRV-Wahl (Bitebenen-Zaehler wie mrv_bit), also derselbe
 * Suchbaum (Knoten, Loesungen) wie alt und bit; Kosten je Knoten proportional zur Poolgroesse statt zu W. */
typedef struct { int *lst[MAXK]; int n[MAXK]; u128 cov[MAXK]; int lines[MAXK][16]; int nl[MAXK]; } LState;
static void ctx_init(Ctx *x) {
    x->stack = malloc((size_t)MAXDEPTH * (MAXK + 1) * W * 8);
    x->lstack = malloc(sizeof(int) * (size_t)(MAXDEPTH + 2) * MAXK * nT); x->ltop = 0;
}
static int mrv_list(const LState *s, int *bc, int *bp) {
    int best = 1 << 30; *bc = -1; *bp = -1;
    for (int c = 0; c < KC; c++) {
        if (s->cov[c] == FULL) continue;
        u128 opn = FULL & ~s->cov[c];
        u128 pl[NPL]; int npl = 0; u128 pend = 0; int hp = 0;
        const int *L = s->lst[c]; int n = s->n[c];
        for (int i = 0; i < n; i++) {
            u128 m = Tm[L[i]] & opn;
            if (!hp) { pend = m; hp = 1; continue; }
            hp = 0;
            if (npl == 0) { pl[0] = pend ^ m; u128 cy = pend & m; npl = 1; addc(pl, &npl, cy, 1); continue; }
            u128 a = pl[0]; u128 sum = a ^ pend ^ m; u128 cy = (a & pend) | (a & m) | (pend & m); pl[0] = sum; addc(pl, &npl, cy, 1); }
        if (hp) addc(pl, &npl, pend, 0);
        u128 S = opn; int val = 0;
        for (int i = npl - 1; i >= 0; i--) { u128 z = S & ~pl[i]; if (z) S = z; else val |= 1 << i; }
        if (val < best) { best = val; *bc = c; *bp = ctz128(S); if (best == 0) return 0; }
    }
    return best;
}
static void stageCL(Ctx *x, const LState *s) {
    x->nodes++; if (x->est) x->eNodes += x->w;
    int c, q, b = mrv_list(s, &c, &q);
    if (c < 0) { emit_lines(x, (int (*)[16])s->lines, s->nl); return; }
    if (b == 0) return;
    size_t ltop = x->ltop;
    int pick = x->est ? (int)(xr(x) % b) : -1, seen = 0;
    if (x->est) x->w *= b;
    const int *Lc = s->lst[c]; int nc = s->n[c];
    for (int i = 0; i < nc; i++) { int u = Lc[i]; if (!((Tm[u] >> q) & 1)) continue;
        if (x->est && seen++ != pick) continue;
        LState t;
        const u64 *D = Dm + (size_t)u * W, *E = Em + (size_t)u * W;
        for (int d = 0; d < KC; d++) {
            const u64 *F = d == c ? D : E; const int *L = s->lst[d]; int n = s->n[d];
            int *nl = x->lstack + x->ltop; int k = 0;
            for (int j = 0; j < n; j++) { int v = L[j]; nl[k] = v; k += (int)((F[v >> 6] >> (v & 63)) & 1); }
            t.lst[d] = nl; t.n[d] = k; x->ltop += (size_t)k;
            t.cov[d] = s->cov[d]; t.nl[d] = s->nl[d]; memcpy(t.lines[d], s->lines[d], sizeof(int) * s->nl[d]);
        }
        t.cov[c] |= Tm[u]; t.lines[c][t.nl[c]++] = u;
        stageCL(x, &t); x->ltop = ltop;
        if (x->est) return; }
}

static void stageC_bits(Ctx *x, const State *s);
static void stageC(Ctx *x, const State *s) {
    if (ZMODE != 2) { stageC_bits(x, s); return; }
    LState t; size_t ltop = x->ltop;
    for (int d = 0; d < KC; d++) {
        int *nl = x->lstack + x->ltop; int k = 0;
        for (int wd = 0; wd < W; wd++) { u64 v = s->pool[d][wd]; while (v) { nl[k++] = wd * 64 + __builtin_ctzll(v); v &= v - 1; } }
        t.lst[d] = nl; t.n[d] = k; x->ltop += (size_t)k;
        t.cov[d] = s->cov[d]; t.nl[d] = s->nl[d]; memcpy(t.lines[d], s->lines[d], sizeof(int) * s->nl[d]);
    }
    stageCL(x, &t); x->ltop = ltop;
}

static void stageC_bits(Ctx *x, const State *s) {
    x->nodes++; if (x->est) x->eNodes += x->w;
    int c, q, b = mrv(s, KC, &c, &q);
    if (c < 0) { emit(x, s); return; }
    if (b == 0) return;
    int top = x->top;
    const u64 *pq = PtM + (size_t)q * W;
    int pick = x->est ? (int)(xr(x) % b) : -1, seen = 0;
    if (x->est) x->w *= b;
    for (int wd = 0; wd < W; wd++) { u64 v = s->pool[c][wd] & pq[wd];
        while (v) { int u = wd * 64 + __builtin_ctzll(v); v &= v - 1;
            if (x->est && seen++ != pick) continue;
            State t; child(x, s, &t, c, u, KC); stageC_bits(x, &t); x->top = top;
            if (x->est) return; } }
}

/* Stufe B: Klasse j bekommt Ursprungsgraph mit Index > prev; R = Restriktionsmenge (minTyp >= o) */
static void stageB(Ctx *x, const State *s, int j, int prev, int onlyU) {
    x->nodes++; x->bund[j]++; if (x->est) { x->eNodes += x->w; x->eB[j] += x->w; }
    if (j == KC) { stageC(x, s); return; }
    int top = x->top; const u64 *Rmask = x->R;
    u64 *cand = newset(x); const u64 *O = PtM; /* Linien durch Punkt 0 */
    for (int wd = 0; wd < W; wd++) { u64 v = O[wd] & Rmask[wd]; for (int d = 0; d < j; d++) v &= Em[(size_t)s->lines[d][0] * W + wd]; cand[wd] = v; }
    /* nur Index > prev */
    for (int wd = 0; wd < W; wd++) { if ((wd + 1) * 64 <= prev + 1) cand[wd] = 0; else if (wd * 64 <= prev) cand[wd] &= ~0ULL << ((prev + 1) - wd * 64); }
    if (onlyU >= 0) { int has = (cand[onlyU / 64] >> (onlyU % 64)) & 1; memset(cand, 0, sizeof(u64) * W); if (has) cand[onlyU / 64] = 1ULL << (onlyU % 64); }
    int nc = 0; for (int wd = 0; wd < W; wd++) nc += __builtin_popcountll(cand[wd]);
    if (nc == 0) { x->top = top; return; }
    int pick = x->est ? (int)(xr(x) % nc) : -1, seen = 0;
    if (x->est) x->w *= nc;
    for (int wd = 0; wd < W; wd++) { u64 v = cand[wd];
        while (v) { int u = wd * 64 + __builtin_ctzll(v); v &= v - 1;
            if (x->est && seen++ != pick) continue;
            if (onlyU >= 0 && u != onlyU) continue;
            int top2 = x->top; State t;
            for (int d = 0; d < j; d++) { u64 *np = newset(x); const u64 *E = Em + (size_t)u * W; for (int k = 0; k < W; k++) np[k] = s->pool[d][k] & E[k];
                t.pool[d] = np; t.cov[d] = s->cov[d]; t.nl[d] = s->nl[d]; memcpy(t.lines[d], s->lines[d], sizeof(int) * s->nl[d]); }
            u64 *np = newset(x); const u64 *D = Dm + (size_t)u * W;
            for (int k = 0; k < W; k++) { u64 v2 = Rmask[k] & D[k]; for (int d = 0; d < j; d++) v2 &= Em[(size_t)s->lines[d][0] * W + k]; np[k] = v2; }
            t.pool[j] = np; t.cov[j] = Tm[u]; t.nl[j] = 1; t.lines[j][0] = u;
            int bc, bp; int b = mrv(&t, j + 1, &bc, &bp);
            if (b > 0 || bc < 0) stageB(x, &t, j + 1, u, -1);
            x->top = top2;
            if (x->est) { x->top = top; return; }
        } }
    x->top = top;
}

static u64 **Rsets; /* je o */
static const char *optPlan, *optJournal; static int optShard = -1, optSA = 0, optSM = 1;
static void build_R(void) {
    Rsets = malloc(sizeof(u64 *) * nOrb);
    for (int o = 0; o < nOrb; o++) { Rsets[o] = calloc(W, 8); for (int t = 0; t < nT; t++) if (minType[t] >= o) Rsets[o][t / 64] |= 1ULL << (t % 64); }
}

/* Wurzel fuer o, optional nur g_2 = onlyG2 */
static void root(Ctx *x, int o, int onlyG2) {
    int g1 = repOf[o];
    if (minType[g1] < o) return;
    x->R = Rsets[o]; const u64 *Rmask = x->R;
    State s; memset(&s, 0, sizeof s);
    int top = x->top; u64 *np = newset(x); const u64 *D = Dm + (size_t)g1 * W;
    for (int k = 0; k < W; k++) np[k] = Rmask[k] & D[k];
    s.pool[0] = np; s.cov[0] = Tm[g1]; s.nl[0] = 1; s.lines[0][0] = g1;
    x->nodes++; x->bund[0]++;
    if (KC == 1) { stageC(x, &s); x->top = top; return; }
    stageB(x, &s, 1, -1, onlyG2);
    x->top = top;
}

/* ---------- Thread-Pool fuer run und plan ---------- */
typedef struct { int o, g2; double est; int shard; } Unit;
static Unit *units; static int nUnits; static int nextUnit; static int leftPerO[1024]; static long long nodesPerO[1024], solsPerO[1024]; static pthread_mutex_t mu = PTHREAD_MUTEX_INITIALIZER;
static FILE *gout, *gjour; static long long totNodes, totSols, totB[MAXK + 1]; static time_t t0; static int nDone0;
static double now_s(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }
static void *worker(void *arg) {
    (void)arg; Ctx x; memset(&x, 0, sizeof x); ctx_init(&x);
    for (;;) {
        pthread_mutex_lock(&mu); int i = nextUnit++; pthread_mutex_unlock(&mu);
        if (i >= nUnits) break;
        long long n0 = x.nodes, s0 = x.sols; double ts = now_s();
        x.top = 0; root(&x, units[i].o, units[i].g2);
        double dt = now_s() - ts;
        pthread_mutex_lock(&mu);
        { int o = units[i].o; nodesPerO[o] += x.nodes - n0; solsPerO[o] += x.sols - s0;
          if (--leftPerO[o] == 0) fprintf(stderr, "[%ld s] o=%d vollstaendig: Knoten %lld Loesungen %lld\n", (long)(time(NULL) - t0), o, nodesPerO[o], solsPerO[o]); }
        if (gjour) {
            /* Journal: erst die Loesungen der Einheit ("S o g2 <Woerter>"), dann die Abschlusszeile "U o g2 Knoten Loesungen Sekunden" */
            size_t st = 0;
            while (st < x.blen) { size_t e = st; while (x.buf[e] != '\n') e++; fprintf(gjour, "S %d %d ", units[i].o, units[i].g2); fwrite(x.buf + st, 1, e - st + 1, gjour); st = e + 1; }
            fprintf(gjour, "U %d %d %lld %lld %.3f\n", units[i].o, units[i].g2, x.nodes - n0, x.sols - s0, dt); fflush(gjour);
        }
        if (x.blen) { fwrite(x.buf, 1, x.blen, gout); fflush(gout); x.blen = 0; }
        if ((i + 1) % 200 == 0) { fprintf(stderr, "[%ld s] Einheit %d/%d (o=%d)\n", (long)(time(NULL) - t0), nDone0 + i + 1, nDone0 + nUnits, units[i].o); }
        pthread_mutex_unlock(&mu);
    }
    pthread_mutex_lock(&mu); totNodes += x.nodes; totSols += x.sols; for (int j = 0; j <= MAXK; j++) totB[j] += x.bund[j]; pthread_mutex_unlock(&mu);
    return NULL;
}

/* Alle Einheiten (o, g_2) fuer o = ohi..olo, in dieser festen Reihenfolge (wie im Teillauf) */
static void make_units(int olo, int ohi) {
    units = malloc(sizeof(Unit) * (size_t)(nOrb * nO + 1)); nUnits = 0;
    for (int o = ohi; o >= olo; o--) {
        if (minType[repOf[o]] < o) continue;
        if (KC == 1) { units[nUnits].o = o; units[nUnits].g2 = -1; nUnits++; continue; }
        for (int i = 0; i < nO; i++) { int u = Oidx[i]; if (minType[u] < o) continue; if (pc(Tm[u] & Tm[repOf[o]]) != 1) continue; units[nUnits].o = o; units[nUnits].g2 = u; nUnits++; }
    }
    for (int i = 0; i < nUnits; i++) units[i].est = 0, units[i].shard = -1;
}

/* plan: Knuth-Schaetzer je Einheit (Saat je Einheit aus seed, o, g_2: unabhaengig von der Thread-Reihenfolge) */
static int planS; static u64 planSeed;
static void *plan_worker(void *arg) {
    (void)arg; Ctx x; memset(&x, 0, sizeof x); ctx_init(&x); x.est = 1;
    for (;;) {
        pthread_mutex_lock(&mu); int i = nextUnit++; pthread_mutex_unlock(&mu);
        if (i >= nUnits) break;
        x.rng = (planSeed * 0x9E3779B97F4A7C15ULL) ^ ((u64)(units[i].o + 1) * 0xBF58476D1CE4E5B9ULL) ^ ((u64)(units[i].g2 + 2) * 0x94D049BB133111EBULL) ^ 12345;
        if (!x.rng) x.rng = 1;
        double sn = 0;
        for (int r = 0; r < planS; r++) { x.w = 1; x.eNodes = 0; x.eSols = 0; x.top = 0; root(&x, units[i].o, units[i].g2); sn += x.eNodes; }
        units[i].est = sn / planS;
    }
    return NULL;
}
static int cmp_est_desc(const void *a, const void *b) {
    const Unit *u = a, *v = b;
    if (u->est != v->est) return u->est < v->est ? 1 : -1;
    if (u->o != v->o) return u->o - v->o;
    return u->g2 - v->g2;
}

static void write_clique(FILE *out, int (*Pl)[16], const int *Q, int n) {
    for (int u = 0; u < n; u++) {
        unsigned char lab[128];
        for (int t = 0; t < P; t++) { u128 m = Tm[Pl[Q[u]][t]]; while (m) { lab[ctz128(m)] = (unsigned char)t; m &= m - 1; } }
        for (int q = 0; q < NP; q++) fputc('a' + lab[q], out);
        fputc(u + 1 < n ? ' ' : '\n', out);
    }
}

/* ---------- Teilergebnis: translationsinvariante Partner ---------- */
/* Partner, die unter einer Translation v != 0 invariant sind: {g + t v}, g Ursprungsgraph, der jede Gerade
 * der Richtung v genau einmal trifft. Richtungen v = (0,1) und (1,m), m = 0..p-1. */
static int trans_mode(const char *outname) {
    int maxP = 20 * nO; int (*Pl)[16] = malloc(sizeof(int[16]) * maxP); int nP = 0;
    int *dirOf = malloc(sizeof(int) * maxP);
    int id[4] = {1, 0, 0, 1};
    for (int dir = 0; dir <= P; dir++) {
        int vx = dir == P ? 0 : 1, vy = dir == P ? 1 : dir;
        for (int i = 0; i < nO; i++) {
            int g = Oidx[i]; int L[16]; int ok = 1;
            for (int t = 0; t < P && ok; t++) { int s = hget(mapmask(id, Tm[g], t * vx % P, t * vy % P)); if (s < 0) { ok = 0; break; } L[t] = s; }
            if (!ok) continue;
            u128 un = 0; for (int t = 0; t < P; t++) { if (un & Tm[L[t]]) ok = 0; un |= Tm[L[t]]; }
            if (!ok) continue;
            /* kanonisch sortieren nach kleinstem Punkt; Dublettenpruefung */
            for (int a = 0; a < P; a++) for (int b = a + 1; b < P; b++) if (ctz128(Tm[L[b]]) < ctz128(Tm[L[a]])) { int z = L[a]; L[a] = L[b]; L[b] = z; }
            int dup = -1; for (int q = 0; q < nP && dup < 0; q++) if (!memcmp(Pl[q], L, sizeof(int) * P)) dup = q;
            if (dup >= 0) continue;
            memcpy(Pl[nP], L, sizeof(int) * P); dirOf[nP] = dir; nP++;
        }
    }
    int perDir[32] = {0}; for (int q = 0; q < nP; q++) perDir[dirOf[q]]++;
    printf("Translationsinvariante Partner: %d (je Richtung bei erster Fundstelle:", nP);
    for (int d = 0; d <= P; d++) { if (d == P) printf(" (0,1):%d", perDir[d]); else printf(" (1,%d):%d", d, perDir[d]); } printf(")\n");
    /* Orthogonalitaet: A_q = Schnitt der E[L] ueber L in q */
    u64 *A = malloc((size_t)nP * W * 8);
    for (int q = 0; q < nP; q++) { u64 *a = A + (size_t)q * W; for (int k = 0; k < W; k++) { u64 v = ~0ULL; for (int t = 0; t < P; t++) v &= Em[(size_t)Pl[q][t] * W + k]; a[k] = v; } }
    int **adj = malloc(sizeof(int *) * nP); int *deg = calloc(nP, sizeof(int)); long long nEdges = 0;
    for (int q = 0; q < nP; q++) adj[q] = NULL;
    int *tmp = malloc(sizeof(int) * nP);
    for (int q = 0; q < nP; q++) { int k = 0; const u64 *a = A + (size_t)q * W;
        for (int r = q + 1; r < nP; r++) { int ok = 1; for (int t = 0; t < P && ok; t++) { int L = Pl[r][t]; if (!((a[L / 64] >> (L % 64)) & 1)) ok = 0; } if (ok) tmp[k++] = r; }
        adj[q] = malloc(sizeof(int) * (k + 1)); memcpy(adj[q], tmp, sizeof(int) * k); deg[q] = k; nEdges += k; }
    /* Kontrolle Symmetrie der Relation an Stichproben */
    printf("Orthogonale Paare: %lld\n", nEdges);
    FILE *out = fopen(outname, "w"); long long cl[6] = {0};
    char *n1 = calloc(nP, 1), *n2 = calloc(nP, 1);   /* Nachbar von a bzw. von a und b */
    int Q[4];
    for (int a = 0; a < nP; a++) {
        cl[1]++; Q[0] = a;
        if (KC == 1) { write_clique(out, Pl, Q, 1); continue; }
        for (int z = 0; z < deg[a]; z++) n1[adj[a][z]] = 1;
        for (int ib = 0; ib < deg[a]; ib++) {
            int b = adj[a][ib]; cl[2]++; Q[1] = b;
            if (KC == 2) { write_clique(out, Pl, Q, 2); continue; }
            for (int z = 0; z < deg[b]; z++) if (n1[adj[b][z]]) n2[adj[b][z]] = 1;
            for (int ic = 0; ic < deg[b]; ic++) {
                int c = adj[b][ic]; if (!n1[c]) continue;
                cl[3]++; Q[2] = c;
                if (KC == 3) { write_clique(out, Pl, Q, 3); continue; }
                for (int id2 = 0; id2 < deg[c]; id2++) {
                    int d = adj[c][id2]; if (!n2[d]) continue;
                    cl[4]++; Q[3] = d;
                    if (KC == 4) write_clique(out, Pl, Q, 4);
                }
            }
            for (int z = 0; z < deg[b]; z++) n2[adj[b][z]] = 0;
        }
        for (int z = 0; z < deg[a]; z++) n1[adj[a][z]] = 0;
    }
    fclose(out);
    printf("Cliquen orthogonaler translationsinvarianter Partner (Groesse bis K=%d): 1:%lld 2:%lld 3:%lld 4:%lld; Cliquen der Groesse K = (3+K)-Netze mit Ankern nach Datei\n", KC, cl[1], cl[2], cl[3], cl[4]);
    return 0;
}

/* ---------- Kontrolle: Suche ab festem Bueschel, ohne Symmetrie ---------- */
static int fix_mode(int argc, char **argv) {
    /* argv: fix p K out h_1 ... h_K  (h als Ziffernfolge 0..9, A = 10) */
    FILE *out = fopen(argv[4], "w"); int g[MAXK];
    for (int c = 0; c < KC; c++) { const char *h = argv[5 + c]; u128 m = 0; for (int x = 0; x < P; x++) { int y = h[x] >= 'A' ? h[x] - 'A' + 10 : h[x] - '0'; m |= bit(x * P + y); } g[c] = hget(m); if (g[c] < 0) { fprintf(stderr, "keine Transversale: %s\n", h); return 1; } }
    (void)argc;
    Ctx x; memset(&x, 0, sizeof x); ctx_init(&x);
    State s; memset(&s, 0, sizeof s);
    for (int c = 0; c < KC; c++) { u64 *np = newset(&x); for (int k = 0; k < W; k++) { u64 v = Dm[(size_t)g[c] * W + k]; for (int d = 0; d < KC; d++) if (d != c) v &= Em[(size_t)g[d] * W + k]; np[k] = v; }
        s.pool[c] = np; s.cov[c] = Tm[g[c]]; s.nl[c] = 1; s.lines[c][0] = g[c];
        for (int d = 0; d < c; d++) if (pc(Tm[g[c]] & Tm[g[d]]) != 1) { fprintf(stderr, "Bueschel unzulaessig\n"); return 1; } }
    stageC(&x, &s);
    if (x.blen) fwrite(x.buf, 1, x.blen, out);
    fclose(out);
    printf("fix p=%d K=%d: Knoten %lld Loesungen %lld\n", P, KC, x.nodes, x.sols);
    return 0;
}

int main(int argc, char **argv) {
    /* Optionen --name=wert (an beliebiger Stelle) herausziehen; Rest positionsweise wie bisher */
    { int k = 1; for (int i = 1; i < argc; i++) {
        const char *a = argv[i];
        if (!strncmp(a, "--zaehl=", 8)) { if (!strcmp(a + 8, "alt")) ZMODE = 0; else if (!strcmp(a + 8, "bit")) ZMODE = 1; else if (!strcmp(a + 8, "liste")) ZMODE = 2; else { fprintf(stderr, "--zaehl=alt|bit|liste\n"); return 1; } }
        else if (!strncmp(a, "--plan=", 7)) optPlan = a + 7;
        else if (!strncmp(a, "--shard=", 8)) optShard = atoi(a + 8);
        else if (!strncmp(a, "--journal=", 10)) optJournal = a + 10;
        else if (!strncmp(a, "--stichprobe=", 13)) { if (sscanf(a + 13, "%d/%d", &optSA, &optSM) != 2 || optSM < 1) { fprintf(stderr, "--stichprobe=a/m\n"); return 1; } }
        else if (!strncmp(a, "--", 2)) { fprintf(stderr, "unbekannte Option %s\n", a); return 1; }
        else argv[k++] = argv[i]; }
      argc = k; argv[argc] = NULL; }
    if (argc < 3) { fprintf(stderr, "Aufruf siehe Kopf\n"); return 1; }
    const char *mode = argv[1]; int p = atoi(argv[2]);
    int needBits = !strcmp(mode, "est") || !strcmp(mode, "plan") || !strcmp(mode, "run") || !strcmp(mode, "trans") || !strcmp(mode, "fix");
    time_t ts = time(NULL); setup(p, needBits);
    if (needBits) fprintf(stderr, "Vorberechnung %ld s, W=%d\n", (long)(time(NULL) - ts), W);
    if (!strcmp(mode, "info")) {
        int nlin = 0; for (int i = 0; i < nO; i++) { int u = Oidx[i], lin = 1; for (int x = 0; x < P; x++) if (Th[u][x] != (Th[u][1] * x) % P) lin = 0; nlin += lin; }
        printf("p=%d Transversalen=%d Ursprung=%d davon linear=%d |H_0|=%d Bahnen(H_0)=%d\n", P, nT, nO, nlin, nG, nOrb);
        printf("Bahnen (Nr:Laenge:Vertreter h(0..p-1):minTyp):");
        for (int o = 0; o < nOrb; o++) { printf(" %d:%d:", o, orbSize[o]); for (int x = 0; x < P; x++) printf("%c", "0123456789A"[Th[repOf[o]][x]]); printf(":%d", minType[repOf[o]]); }
        printf("\n");
        long long cntMin[600] = {0}; for (int t = 0; t < nT; t++) cntMin[minType[t]]++;
        printf("Transversalen je minTyp:"); for (int o = 0; o < nOrb; o++) if (cntMin[o]) printf(" %d:%lld", o, cntMin[o]); printf("\n");
        return 0;
    }
    if (!strcmp(mode, "mates")) {
        long long tot = 0; int *L = malloc(sizeof(int) * nT);
        for (int i = 0; i < nO; i++) {
            int u = Oidx[i], k = 0; for (int w = 0; w < nT; w++) if (!(Tm[w] & Tm[u])) L[k++] = w;
            mcount = 0; mcover(Tm[u], L, k); tot += mcount;
            printf("Ursprungsgraph %d (Bahn %d) h=", i, orbitOf[u]); for (int x = 0; x < P; x++) printf("%d", Th[u][x]); printf(" Partner %lld\n", mcount);
        }
        printf("Summe Partner %lld\n", tot); return 0;
    }
    if (!strcmp(mode, "pairs")) {
        long long np = 0; for (int i = 0; i < nO; i++) for (int j = i + 1; j < nO; j++) if (pc(Tm[Oidx[i]] & Tm[Oidx[j]]) == 1) np++;
        printf("Paare von Ursprungsgraphen mit Schnitt nur im Ursprung: %lld von %lld\n", np, (long long)nO * (nO - 1) / 2); return 0;
    }
    if (argc < 4) return 1;
    KC = atoi(argv[3]); if (KC < 1 || KC > MAXK) return 1;
    build_R();
    if (!strcmp(mode, "trans")) return trans_mode(argv[4]);
    if (!strcmp(mode, "fix")) return fix_mode(argc, argv);
    if (!strcmp(mode, "est")) {
        int S = atoi(argv[4]); u64 seed = (u64)atoll(argv[5]);
        int olo = 0, ohi = nOrb - 1; if (argc > 6) olo = ohi = atoi(argv[6]);
        Ctx x; memset(&x, 0, sizeof x); ctx_init(&x); x.est = 1;
        x.rng = seed * 0x9E3779B97F4A7C15ULL + 12345;
        double total = 0, totVar = 0, totSol = 0, totBu[MAXK + 1] = {0};
        clock_t c0 = clock(); long long n0 = x.nodes;
        for (int o = olo; o <= ohi; o++) {
            double sn = 0, sn2 = 0, ss = 0, sb[MAXK + 1] = {0};
            for (int r = 0; r < S; r++) { x.w = 1; x.eNodes = 0; x.eSols = 0; for (int j = 0; j <= MAXK; j++) x.eB[j] = 0; x.top = 0; root(&x, o, -1);
                sn += x.eNodes; sn2 += x.eNodes * x.eNodes; ss += x.eSols; for (int j = 0; j <= KC; j++) sb[j] += x.eB[j]; }
            double m = sn / S, var = fmax(0, sn2 / S - m * m) / S;
            total += m; totVar += var; totSol += ss / S; for (int j = 0; j <= KC; j++) totBu[j] += sb[j] / S;
            if (olo == ohi || argc > 6) printf("o=%d: Knoten %.4g (SE %.2g) Loesungen %.3g\n", o, m, sqrt(var), ss / S);
            else printf("  o=%2d (Laenge %2d, minTyp(rep)=%d): Knoten %.4g (SE %.2g)  Bueschel K: %.3g\n", o, orbSize[o], minType[repOf[o]], m, sqrt(var), sb[KC] / S);
        }
        double sec = (double)(clock() - c0) / CLOCKS_PER_SEC;
        printf("p=%d K=%d S=%d je o: Summe Knoten %.4g (SE %.2g), Loesungen %.4g, Bueschel j=1..K:", P, KC, S, total, sqrt(totVar), totSol);
        for (int j = 1; j <= KC; j++) printf(" %.3g", totBu[j]);
        printf("  Zeit je Knoten %.3g us\n", 1e6 * sec / (double)(x.nodes - n0));
        return 0;
    }
    if (!strcmp(mode, "plan")) {
        /* netz plan p K S seed N planfile olo ohi [threads] */
        if (argc < 10) { fprintf(stderr, "netz plan p K S seed N planfile olo ohi [threads]\n"); return 1; }
        planS = atoi(argv[4]); planSeed = (u64)atoll(argv[5]); int N = atoi(argv[6]); const char *pf = argv[7];
        int olo = atoi(argv[8]), ohi = atoi(argv[9]); int threads = argc > 10 ? atoi(argv[10]) : 4;
        make_units(olo, ohi);
        t0 = time(NULL); nextUnit = 0;
        pthread_t th[64]; for (int i = 0; i < threads; i++) pthread_create(&th[i], NULL, plan_worker, NULL);
        for (int i = 0; i < threads; i++) pthread_join(th[i], NULL);
        /* LPT: absteigend nach Schaetzung (Gleichstand: o, g_2 aufsteigend), jeweils auf die leichteste Shard (Gleichstand: kleinste Nummer) */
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
            /* Einheiten aus dem Plan (nur Shard optShard), in Planreihenfolge (absteigende Schaetzung) */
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
        /* Journal mit Wiederaufnahme: erledigte Einheiten ueberspringen; unvollstaendiger Schwanz wird abgeschnitten */
        if (optJournal) {
            FILE *j = fopen(optJournal, "r"); long keep = 0; int nd = 0;
            char *done = calloc((size_t)(nOrb + 1) * nT, 1);
            if (j) { static char ln[8192]; long pos = 0;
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
        fprintf(stderr, "Zaehlweg %s, Wanduhr %.2f s, Durchsatz %.4g Knoten/s\n", ZMODE == 2 ? "liste" : ZMODE ? "bit" : "alt", wall, wall > 0 ? totNodes / wall : 0);
        return 0;
    }
    return 1;
}
