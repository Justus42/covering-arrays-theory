/* ge_enum.c -- Gegenlese "blinde Ecken" (Nr. 277-280): eigene Aufzaehlung lochfreier
 * Dreischnitte X in [q]^3 (q = 4, 5, 6), |X| = q + k, und eigene Blindzaehlung.
 * Unabhaengig von ca464.js, enum575.c, enum686.c und den Patches geschrieben (nur std-C).
 *
 * Aufruf:  ge_enum q k Smax [lb] [part nparts]
 *   Smax < 0 : vollstaendige Aufzaehlung ohne Beschneidung (nur fuer q = 4 sinnvoll)
 *   Smax >= 0: alle Mengen mit S <= Smax (Beschneidung nur ueber die Identitaet (I'), s. u.)
 *   lb = 0 keine Schranke, 1 Zellminimum, 2 Zellminimum mit Restpunkt-Verfeinerung (Standard 2)
 *   part/nparts: Aufteilung nach dem Index des ersten Ebenenvertreters
 *
 * Symmetriereduktion (Beweis im Bericht, Abschnitt 4.1):
 *   (R1) Achsen: eine Ebene maximaler Groesse unter allen 3q Ebenen ist eine x-Ebene.
 *   (R2) x-Werte: Ebenengroessen x = 0..q-1 nicht steigend; Ebene 0 ist eine maximale Ebene.
 *   (R3) y-, z-Werte: Ebene 0 ist kanonisch unter S_q x S_q (kein y<->z-Tausch benutzt).
 *   (R4) x-Werte: gleich grosse Ebenen mit Index >= 1 haben nicht fallende Masken.
 * Beschneidung (nur Smax >= 0): untere Schranke fuer 2S aus (I'),
 *   2S = 2c0(k) + cr r + cV V1 + cT T  mit cr, cV, cT >= 0;
 *   r waechst monoton; fuer leere Punkte gelegter x-Ebenen ist die Zahl l der belegten
 *   Ebenengeraden endgueltig, nur die x-Gerade (Zelle (y,z)) kann noch belegt werden.
 * Blatt: alles aus der Punktliste neu gezaehlt (Z, r, T, V1, B, A, I, S), Identitaet geprueft.
 * Blindzaehlung punktweise: fuer jeden leeren Punkt w und jede der drei Ebenen durch w.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
static int q, k, m, lbmode = 2; static long Smax;
/* Achsenwahl: ax = 0: (R1) maximale Ebene ist x-Ebene; ax = 1: (R1') x ist die Ebenenklasse mit
 * kleinstem W (W = Summe w(F), w(F) = (q+1)delta_F - q(2n-a-b)), dazu die Schranke
 * 2L = (q+2)(Wx+Wy+Wz) + 3q(q+1)T >= 3(q+2)Wx  (nur q = 5, 6, Smax >= 0). */
static long CKX = -1;  /* Negativkontrolle GE_CK: Konstante vor k im Ziel ueberschreiben */
static int ax = 0; static long wlow[40];
static long wof(int n, int a, int b) { long d = (long)(q + 1) * n - q - (long)a * b; return (q + 1) * d - (long)q * (2 * n - a - b); }
static int QQ;
static long c0x2, cr, cV, cT; /* 2S = c0x2 + cr r + cV V1 + cT T */

static inline int pc(u64 x) { return __builtin_popcountll(x); }

/* ---------- Ebenenmasken: Bit y*q+z ---------- */
static u64 *lst[40]; static long nlst[40];
static void genall(int s) {
    long cap = 1024, n = 0; u64 *a = malloc(cap * sizeof(u64));
    int idx[40]; for (int i = 0; i < s; i++) idx[i] = i;
    if (s == 0) { a[n++] = 0; lst[s] = a; nlst[s] = n; return; }
    for (;;) {
        u64 v = 0; for (int i = 0; i < s; i++) v |= 1ULL << idx[i];
        if (n == cap) { cap *= 2; a = realloc(a, cap * sizeof(u64)); }
        a[n++] = v;
        int i = s - 1; while (i >= 0 && idx[i] == QQ - s + i) i--; if (i < 0) break;
        idx[i]++; for (int j = i + 1; j < s; j++) idx[j] = idx[j - 1] + 1;
    }
    lst[s] = a; nlst[s] = n;  /* aufsteigend erzeugt (lexikographisch in idx), nicht nach Wert sortiert */
}
static int cmpu(const void *x, const void *y) { u64 a = *(const u64 *)x, b = *(const u64 *)y; return a < b ? -1 : a > b; }

/* ---------- kanonische erste Ebene unter S_q x S_q ---------- */
static int perms[720][6], nperm;
static void genperms(void) {
    int p[6]; for (int i = 0; i < q; i++) p[i] = i; nperm = 0;
    for (;;) {
        memcpy(perms[nperm++], p, sizeof p);
        int i = q - 2; while (i >= 0 && p[i] >= p[i + 1]) i--; if (i < 0) break;
        int j = q - 1; while (p[j] <= p[i]) j--; int t = p[i]; p[i] = p[j]; p[j] = t;
        for (int l = i + 1, r = q - 1; l < r; l++, r--) { t = p[l]; p[l] = p[r]; p[r] = t; }
    }
}
static unsigned char colmap[720][64];
static u64 *reps[40]; static long nreps[40];
/* Zeilentupel r[0..q-1] (z-Masken), nicht fallend; kanonisch, wenn fuer jede Spaltenpermutation
 * das sortierte Bildtupel lexikographisch >= r ist (Zeilenpermutationen = Sortieren). */
static int is_canon(const int *r) {
    for (int p = 1; p < nperm; p++) {
        int v[6]; for (int y = 0; y < q; y++) v[y] = colmap[p][r[y]];
        for (int i = 1; i < q; i++) { int x = v[i], j = i - 1; while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; } v[j + 1] = x; }
        for (int y = 0; y < q; y++) { if (v[y] < r[y]) return 0; if (v[y] > r[y]) break; }
    }
    return 1;
}
static void reprec(int s, int y, int lo, int left, int *r, long *cap) {
    if (y == q) {
        if (left) return;
        if (!is_canon(r)) return;
        u64 v = 0; for (int i = 0; i < q; i++) v |= (u64)r[i] << (i * q);
        if (nreps[s] == *cap) { *cap *= 2; reps[s] = realloc(reps[s], *cap * sizeof(u64)); }
        reps[s][nreps[s]++] = v; return;
    }
    for (int v = lo; v < (1 << q); v++) {
        int c = pc(v); if (c > left) continue; if (left - c > (q - 1 - y) * q) continue;
        r[y] = v; reprec(s, y + 1, v, left - c, r, cap);
    }
}
static void genreps(int s) { long cap = 1024; int r[6]; reps[s] = malloc(cap * sizeof(u64)); nreps[s] = 0; reprec(s, 0, 0, s, r, &cap); }

/* ---------- Zustand ---------- */
static int sz[8], remafter[8];
typedef struct { unsigned char cnt[36], e0[36], e1[36], e2[36]; int rin; unsigned char ny[6], nz[6]; int ys, zs; long W; } St;
static int rowof(u64 M, int y) { return (int)((M >> (y * q)) & ((1u << q) - 1)); }
static void add(St *s, u64 M) {
    int rows = 0, cols = 0, n = pc(M);
    for (int y = 0; y < q; y++) { int rw = rowof(M, y); if (rw) rows |= 1 << y; cols |= rw; }
    for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) {
        int c = y * q + z;
        if (M >> c & 1) { s->cnt[c]++; s->ny[y]++; s->nz[z]++; continue; }
        int l = (rows >> y & 1) + (cols >> z & 1);
        if (l == 0) s->e0[c]++; else if (l == 1) s->e1[c]++; else s->e2[c]++;
    }
    s->rin += (n - pc(rows)) + (n - pc(cols));
    s->W += wof(n, pc(rows), pc(cols));
    s->ys |= rows; s->zs |= cols;
}
/* zulaessige Fortsetzung moeglich? (Lochfreiheit: fehlende y-/z-Werte <= Restpunkte; (R1): keine
 * y- oder z-Ebene schon groesser als Ebene 0).  Beide Bedingungen sind monoton, also sicher. */
static int feasible(const St *s, int j) {
    if (q - pc(s->ys) > j || q - pc(s->zs) > j) return 0;
    if (ax == 0) { for (int i = 0; i < q; i++) if (s->ny[i] > sz[0] || s->nz[i] > sz[0]) return 0; }
    else if (Smax >= 0) {
        long rest = 0; for (int i = q - 1, left = j; left > 0; i--) { rest += wlow[sz[i]]; left -= sz[i]; }
        long Lmax = Smax + (q == 5 ? 105L : 168L) * k;           /* L = S + H q k */
        if (3L * (q + 2) * (s->W + rest) > 2 * Lmax) return 0;
    }
    return 1;
}
/* untere Schranke fuer 2S; j = noch zu setzende Punkte */
static long lb2S(const St *s, int j) {
    long v = c0x2; long xr = 0; long gain[36]; int ng = 0;
    for (int c = 0; c < QQ; c++) {
        long in = cV * s->e0[c] + cT * s->e2[c], out = cV * s->e1[c];
        if (s->cnt[c]) { xr += s->cnt[c] - 1; v += in; }
        else if (lbmode == 1) v += in < out ? in : out;
        else { v += out; if (out > in) gain[ng++] = out - in; }
    }
    v += cr * (s->rin + xr);
    if (lbmode == 2 && ng) {
        if (j >= ng) { for (int i = 0; i < ng; i++) v -= gain[i]; }
        else for (int t = 0; t < j; t++) { int b = 0; for (int i = 1; i < ng; i++) if (gain[i] > gain[b]) b = i; v -= gain[b]; gain[b] = -1; }
    }
    return v;
}

/* ---------- Blatt ---------- */
static u64 pk[8];
static long long nleaf, nfull, nred, nunder, nviol, nviol6, neq;
static long best = 1L << 60, best6 = 1L << 60, minS = 1L << 60; static u64 bestw[8];
static long beq_I = -1, beq_A = -1, beq_B = -1; static int eqmixed = 0;
static long wI, wA, wB, wS;
/* Invariantenmenge (GE_SIG=1): verschiedene Tupel (S,Z,r,T,V1,B,A,I) unter allen gezaehlten Mengen.
 * Vergleich reduziert <-> GE_BRUTE prueft, dass die Reduktion keine Invariantenklasse verliert. */
static int sigon; static u64 *sigtab; static long sigcap = 1 << 22, nsig; static u64 sigsum;
static void sigadd(long S, long Z, long r, long T, long V1, long B, long A, long I) {
    u64 h = 1469598103934665603ULL; long v[8] = {S, Z, r, T, V1, B, A, I};
    for (int i = 0; i < 8; i++) { h ^= (u64)v[i] + 0x9e3779b97f4a7c15ULL; h *= 1099511628211ULL; h ^= h >> 29; }
    if (!h) h = 1;
    if (!sigtab) sigtab = calloc(sigcap, sizeof(u64));
    long p = h & (sigcap - 1);
    while (sigtab[p]) { if (sigtab[p] == h) return; p = (p + 1) & (sigcap - 1); }
    sigtab[p] = h; nsig++; sigsum += h * 0x2545F4914F6CDD1DULL;
}

static void leaf(void) {
    nleaf++;
    unsigned char P[6][6][6]; memset(P, 0, sizeof P);
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) P[x][y][z] = (pk[x] >> (y * q + z)) & 1;
    int lx[6][6] = {{0}}, ly[6][6] = {{0}}, lz[6][6] = {{0}}; /* lx[y][z]: Punkte auf der x-Geraden (.,y,z) */
    int nx[6] = {0}, ny[6] = {0}, nz[6] = {0};
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) if (P[x][y][z]) {
        lx[y][z]++; ly[x][z]++; lz[x][y]++; nx[x]++; ny[y]++; nz[z]++; }
    for (int i = 0; i < q; i++) if (!ny[i] || !nz[i]) return;   /* Loch */
    nfull++;
    if (ax == 0) { for (int i = 0; i < q; i++) if (ny[i] > sz[0] || nz[i] > sz[0]) return; /* (R1) */ }
    /* Ebenen: d = 0 (x fest), 1 (y fest), 2 (z fest); a, b = belegte Werte der beiden freien Achsen */
    int pn[3][6], pa[3][6], pb[3][6], good[3][6];
    for (int d = 0; d < 3; d++) for (int v = 0; v < q; v++) {
        int ua = 0, ub = 0, n = 0;
        for (int s = 0; s < q; s++) for (int t = 0; t < q; t++) {
            int on = d == 0 ? P[v][s][t] : d == 1 ? P[s][v][t] : P[s][t][v];
            if (on) { n++; ua |= 1 << s; ub |= 1 << t; }
        }
        pn[d][v] = n; pa[d][v] = pc(ua); pb[d][v] = pc(ub);
        good[d][v] = n >= 2 && n <= q - 1 && pa[d][v] == n && pb[d][v] == n;
    }
    if (ax == 1) { long Wc[3] = {0, 0, 0};
        for (int d = 0; d < 3; d++) for (int v = 0; v < q; v++) Wc[d] += wof(pn[d][v], pa[d][v], pb[d][v]);
        if (Wc[0] > Wc[1] || Wc[0] > Wc[2]) return; }                                  /* (R1') */
    nred++;
    long Z = 0, r = 0, T = 0, V1 = 0, B = 0, A = 0, I = 0;
    for (int d = 0; d < 3; d++) for (int v = 0; v < q; v++) Z += (q + 1) * pn[d][v] - q - pa[d][v] * pb[d][v];
    for (int s = 0; s < q; s++) for (int t = 0; t < q; t++) {
        if (lx[s][t] > 1) r += lx[s][t] - 1;
        if (ly[s][t] > 1) r += ly[s][t] - 1;
        if (lz[s][t] > 1) r += lz[s][t] - 1; }
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) {
        if (P[x][y][z]) continue;
        int ox = lx[y][z] > 0, oy = ly[x][z] > 0, oz = lz[x][y] > 0; /* belegte Geraden durch w */
        int D = ox + oy + oz; if (D == 1) V1++; if (D == 3) T++;
        int any = 0;
        /* Ebene x = const durch w: freie Achsen y, z; Ebenengeraden durch w: y-Gerade (oy) und z-Gerade (oz) */
        if (good[0][x] && !oy && !oz) { B++; any = 1; if (ox) A++; }
        if (good[1][y] && !ox && !oz) { B++; any = 1; if (oy) A++; }
        if (good[2][z] && !ox && !oy) { B++; any = 1; if (oz) A++; }
        if (any && D == 0) I++;
    }
    long S;
    if (q == 4) S = 5 * Z + 10 * T - 8 * r - 20 * k;
    else if (q == 5) S = 21 * Z + 45 * T - 35 * r - 105 * k;
    else S = 28 * Z + 63 * T - 48 * r - 168 * k;
    if (2 * S != c0x2 + cr * r + cV * V1 + cT * T) { fprintf(stderr, "Identitaet verletzt\n"); exit(2); }
    if (A > V1 || A > B || S < 0) { fprintf(stderr, "A<=V1, A<=B oder S>=0 verletzt\n"); exit(2); }
    if (Smax >= 0 && S > Smax) return;
    nunder++;
    if (sigon) sigadd(S, Z, r, T, V1, B, A, I);
    if (S < minS) minS = S;
    long t, t6 = 0;
    long ck = CKX >= 0 ? CKX : (q == 4 ? 1 : q == 5 ? 95 : 135);
    if (q == 4) t = B - 4 * A + 2 * S - ck * k;
    else if (q == 5) t = 15 * (I - 4 * A) + 9 * S - ck * k;
    else { t = 10 * (I - 5 * A) + 9 * S - ck * k; t6 = 10 * (I - 5 * A) + 6 * S - ck * k; }
    if (t < 0) nviol++;
    if (q == 6) { if (t6 < 0) nviol6++; if (t6 < best6) best6 = t6; }
    if (S == 0) {
        neq++;
        if (beq_I < 0) { beq_I = I; beq_A = A; beq_B = B; }
        else if (beq_I != I || beq_A != A || beq_B != B) eqmixed = 1;
    }
    if (t < best) { best = t; memcpy(bestw, pk, sizeof pk); wI = I; wA = A; wB = B; wS = S; }
}

/* ---------- Suche ---------- */
static long long nprune;
static void dfs(int i, const St *s) {
    if (i == q) { leaf(); return; }
    u64 *L = lst[sz[i]]; long n = nlst[sz[i]];
    for (long t = 0; t < n; t++) {
        u64 M = L[t];
        if (i >= 2 && sz[i] == sz[i - 1] && M < pk[i - 1]) continue;   /* (R4); Liste ist sortiert */
        St s2 = *s; add(&s2, M);
        if (!feasible(&s2, remafter[i])) continue;
        if (Smax >= 0 && lbmode && lb2S(&s2, remafter[i]) > 2 * Smax) { nprune++; continue; }
        pk[i] = M; dfs(i + 1, &s2);
    }
}
static int part = 0, nparts = 1; static long long repctr;
static void profile(void) {
    remafter[q - 1] = 0; for (int i = q - 2; i >= 0; i--) remafter[i] = remafter[i + 1] + sz[i + 1];
    int s0 = sz[0];
    for (long t = 0; t < nreps[s0]; t++) {
        if (nparts > 1 && (repctr++ % nparts) != part) continue;
        St s; memset(&s, 0, sizeof s); add(&s, reps[s0][t]);
        if (!feasible(&s, remafter[0])) continue;
        if (Smax >= 0 && lbmode && lb2S(&s, remafter[0]) > 2 * Smax) { nprune++; continue; }
        pk[0] = reps[s0][t]; dfs(1, &s);
    }
}
/* Kontrollmodus GE_BRUTE=1: alle m-Teilmengen von [q]^3 ohne jede Reduktion (nur q = 4, kleine k) */
static void brute(void) {
    int N = q * QQ, idx[16]; for (int i = 0; i < m; i++) idx[i] = i;
    sz[0] = 99;   /* (R1) aus */
    for (;;) {
        for (int x = 0; x < q; x++) pk[x] = 0;
        for (int i = 0; i < m; i++) pk[idx[i] / QQ] |= 1ULL << (idx[i] % QQ);
        int okx = 1, ys = 0, zs = 0;
        for (int x = 0; x < q; x++) { if (!pk[x]) { okx = 0; break; } for (int y = 0; y < q; y++) { int rw = rowof(pk[x], y); if (rw) ys |= 1 << y; zs |= rw; } }
        if (okx && ys == (1 << q) - 1 && zs == (1 << q) - 1) leaf();
        int i = m - 1; while (i >= 0 && idx[i] == N - m + i) i--; if (i < 0) break;
        idx[i]++; for (int j = i + 1; j < m; j++) idx[j] = idx[j - 1] + 1;
    }
}
static void partitions(int i, int left, int mx) {
    if (i == q) { if (!left) profile(); return; }
    for (int n = mx < left - (q - 1 - i) ? mx : left - (q - 1 - i); n >= 1; n--) { sz[i] = n; partitions(i + 1, left - n, n); }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: ge_enum q k Smax [lb] [part nparts]\n"); return 1; }
    q = atoi(argv[1]); k = atoi(argv[2]); Smax = atol(argv[3]);
    if (argc > 4) lbmode = atoi(argv[4]);
    if (argc > 6) { part = atoi(argv[5]); nparts = atoi(argv[6]); }
    if (getenv("GE_AX")) ax = atoi(getenv("GE_AX"));
    if (getenv("GE_CK")) CKX = atol(getenv("GE_CK"));
    if (q < 4 || q > 6 || k < 0) return 1;
    QQ = q * q; m = q + k;
    if (q == 4) { c0x2 = 35L * k - 180; cr = 4; cV = 5; cT = 5; }
    else if (q == 5) { c0x2 = 168L * k - 1260; cr = 35; cV = 21; cT = 27; }
    else { c0x2 = 252L * k - 2520; cr = 72; cV = 28; cT = 42; }
    genperms();
    /* w(F) >= 0 erschoepfend ueber alle zulaessigen (n,a,b): max(a,b) <= n <= a b, a,b <= q */
    for (int n = 1; n <= QQ; n++) { wlow[n] = 1L << 40;
        for (int a = 1; a <= q; a++) for (int b = 1; b <= q; b++) if (a <= n && b <= n && n <= a * b) { long w = wof(n, a, b); if (w < wlow[n]) wlow[n] = w; }
        if (wlow[n] < 0) { fprintf(stderr, "w < 0 bei n=%d\n", n); return 2; } }
    for (int p = 0; p < nperm; p++) for (int v = 0; v < (1 << q); v++) { int o = 0; for (int z = 0; z < q; z++) if (v >> z & 1) o |= 1 << perms[p][z]; colmap[p][v] = o; }
    int s1max = (m - (q - 2)) / 2;     /* Ebene 1 <= Ebene 0, Ebenen 2.. >= 1 Punkt */
    for (int s = 1; s <= s1max; s++) { genall(s); qsort(lst[s], nlst[s], sizeof(u64), cmpu); }
    for (int s = (m + q - 1) / q; s <= m - (q - 1); s++) genreps(s);
    sigon = getenv("GE_SIG") != NULL;
    if (getenv("GE_BRUTE")) brute(); else partitions(0, m, m);
    printf("GE ax=%d q=%d k=%d Smax=%ld lb=%d part=%d/%d leaves=%lld full=%lld red=%lld under=%lld prune=%lld viol=%lld min=%ld minS=%ld",
           ax, q, k, Smax, lbmode, part, nparts, nleaf, nfull, nred, nunder, nprune, nviol, nunder ? best : -1, nunder ? minS : -1);
    if (q == 6) printf(" viol35=%lld min35=%ld", nviol6, nunder ? best6 : -1);
    if (sigon) printf(" sig=%ld/%016llx", nsig, (unsigned long long)sigsum);
    printf(" eqS0=%lld", neq); if (neq) printf(" eqIAB=%ld/%ld/%ld%s", beq_I, beq_A, beq_B, eqmixed ? "(gemischt)" : "");
    if (nunder) { printf(" wit(I,A,B,S)=%ld,%ld,%ld,%ld planes", wI, wA, wB, wS); for (int i = 0; i < q; i++) printf(" %llx", (unsigned long long)bestw[i]); }
    printf("\n");
    return 0;
}
