/* Unabhaengige Pruefaufzaehlung (Claude, Orchestrator, 08.12.2026) zu A3 (rho_q exakt).
 * Sucht alle lochfreien S in [q]^3 mit rho(S) < 1, rho = (Z + (3q/n) T)/(qk), n = q+2.
 * Benutzte Kuerzungen (alle bewiesen, siehe Abnahme):
 *  R1: k < 3q(q-1)/(q+3)  (aus Identitaet (I), von Hand nachgerechnet)
 *  Min-Klasse: o.B.d.A. ist x die Ebenenklasse mit kleinstem Z_c; dann 3 Z_x < q k.
 *  x-Permutation: Ebenen x = 0..q-1 kanonisch geordnet (Groesse absteigend, bei Gleichheit Index in der nach (delta,Maske) sortierten Liste aufsteigend).
 *  Optional (Modus sym=1): Ebene 0 (eine groesste x-Ebene) nur als Bahnvertreter unter
 *  Zeilen-/Spaltenpermutation (y-, z-Werte) und Transposition (y<->z); kanon() = min ueber
 *  t in {id,T}, sigma in S_q von g(sigma, t(mask)), g = Spalten absteigend sortiert.
 *  g ist spaltenpermutationsinvariant, S_q Gruppe => kanon klasseninvariant und in der Bahn.
 *  Uebrige Ebenen: Groesse <= m0, untereinander sortiert, ohne Bindung an Ebene 0.
 *  Modus sym=2 (billiger): Ebene 0 nur mit nichtsteigenden Zeilen- und Spaltensummen und
 *  #Zeilen >= #Spalten (stets durch Zeilen-, Spaltenpermutation und ggf. Transposition erreichbar;
 *  Zeilenpermutation aendert Spaltensummen nicht und umgekehrt).
 *  KEIN R3b (Stabilisator-Trick von enum_skel).
 * Aufruf: rho_unabh q [kmax] [breakT] [sym] [a b]  (Schwelle rho < a/b, Standard 1/1; kmax=0 -> R1 zur Schwelle)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int q, n, kmax, breakT = 0, sym = 0;
static long TA = 1, TB = 1;
static long long vals[8192][2]; static int nvals = 0;
static long long kminN = -1, kminD = 1, kcnt = 0;
static long long gcdll(long long a, long long b) { while (b) { long long t = a % b; a = b; b = t; } return a; }
typedef struct { uint64_t mask; int delta; } Sub;
static Sub *subs[40];
static char *iscanon[40];
static int nsubs[40], cap[40];
static uint64_t planeMask[8];
static int planeM[8];
static long long leaves = 0, found = 0, equal1 = 0;
static long long bestNum = -1, bestDen = 1; /* kleinstes rho unter den besuchten Blaettern */

static int delta_of(uint64_t mask) {
    int m = __builtin_popcountll(mask), rows = 0, cols = 0;
    for (int r = 0; r < q; r++) {
        uint64_t rm = ((1ULL << q) - 1) << (r * q);
        if (mask & rm) rows++;
    }
    for (int c = 0; c < q; c++) {
        int has = 0;
        for (int r = 0; r < q; r++) if (mask >> (r * q + c) & 1) has = 1;
        cols += has;
    }
    return q * (m - 1) - (rows * cols - m);
}

static int cmpsub(const void *a, const void *b) {
    const Sub *s = a, *t = b; /* Ordnung nach (delta, mask): beliebige Totalordnung genuegt fuer Kanonizitaet */
    if (s->delta != t->delta) return s->delta - t->delta;
    return s->mask < t->mask ? -1 : s->mask > t->mask;
}

static int maxdelta;
static void gen(int start, int left, uint64_t mask, int m) {
    if (left == 0) {
        int d = delta_of(mask);
        if (d <= maxdelta) {
            if (nsubs[m] == cap[m]) { cap[m] = cap[m] ? 2 * cap[m] : 1024; subs[m] = realloc(subs[m], cap[m] * sizeof(Sub)); }
            subs[m][nsubs[m]].mask = mask; subs[m][nsubs[m]].delta = d; nsubs[m]++;
        }
        return;
    }
    for (int c = start; c <= q * q - left; c++) gen(c + 1, left - 1, mask | (1ULL << c), m);
}


static int perm[8];
static uint64_t best;
static uint64_t gfun(uint64_t mask) { /* Zeilenpermutation perm anwenden, Spalten absteigend sortieren */
    int col[8];
    for (int c = 0; c < q; c++) { int v = 0; for (int r = 0; r < q; r++) if (mask >> (r * q + c) & 1) v |= 1 << perm[r]; col[c] = v; }
    for (int i = 1; i < q; i++) { int v = col[i], j = i; while (j > 0 && col[j - 1] < v) { col[j] = col[j - 1]; j--; } col[j] = v; }
    uint64_t out = 0;
    for (int c = 0; c < q; c++) for (int r = 0; r < q; r++) if (col[c] >> r & 1) out |= 1ULL << (r * q + c);
    return out;
}
static void permrec(int i, int used, uint64_t mask) {
    if (i == q) { uint64_t g = gfun(mask); if (g < best) best = g; return; }
    for (int v = 0; v < q; v++) if (!(used >> v & 1)) { perm[i] = v; permrec(i + 1, used | 1 << v, mask); }
}
static uint64_t transpose(uint64_t mask) {
    uint64_t o = 0;
    for (int r = 0; r < q; r++) for (int c = 0; c < q; c++) if (mask >> (r * q + c) & 1) o |= 1ULL << (c * q + r);
    return o;
}
static int normal2(uint64_t mask) {
    int rs[8] = {0}, cs[8] = {0}, a = 0, b = 0;
    for (int r = 0; r < q; r++) for (int c = 0; c < q; c++) if (mask >> (r * q + c) & 1) { rs[r]++; cs[c]++; }
    for (int i = 0; i < q; i++) { a += rs[i] > 0; b += cs[i] > 0; }
    for (int i = 1; i < q; i++) if (rs[i] > rs[i - 1] || cs[i] > cs[i - 1]) return 0;
    return a >= b;
}
static uint64_t kanon(uint64_t mask) {
    best = ~0ULL; permrec(0, 0, mask); permrec(0, 0, transpose(mask)); return best;
}

static int curk, bound;

static void evaluate(int Zx) {
    leaves++;
    int ycov = 0, zcov = 0;
    static int occX[8][8], occY[8][8], occZ[8][8], inS[8][8][8];
    memset(occX, 0, sizeof occX); memset(occY, 0, sizeof occY); memset(occZ, 0, sizeof occZ); memset(inS, 0, sizeof inS);
    for (int x = 0; x < q; x++) {
        uint64_t m = planeMask[x];
        while (m) {
            int c = __builtin_ctzll(m); m &= m - 1;
            int y = c / q, z = c % q;
            inS[x][y][z] = 1; occX[y][z] = 1; occY[x][z] = 1; occZ[x][y] = 1;
            ycov |= 1 << y; zcov |= 1 << z;
        }
    }
    if (ycov != (1 << q) - 1 || zcov != (1 << q) - 1) return;
    int Z = Zx;
    for (int y = 0; y < q; y++) { /* Ebene y = const: freie Achsen x, z */
        int m = 0, a = 0, b = 0, ax[8] = {0}, bz[8] = {0};
        for (int x = 0; x < q; x++) for (int z = 0; z < q; z++) if (inS[x][y][z]) { m++; ax[x] = 1; bz[z] = 1; }
        for (int i = 0; i < q; i++) { a += ax[i]; b += bz[i]; }
        Z += q * (m - 1) - (a * b - m);
    }
    for (int z = 0; z < q; z++) {
        int m = 0, a = 0, b = 0, ax[8] = {0}, by[8] = {0};
        for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) if (inS[x][y][z]) { m++; ax[x] = 1; by[y] = 1; }
        for (int i = 0; i < q; i++) { a += ax[i]; b += by[i]; }
        Z += q * (m - 1) - (a * b - m);
    }
    int T = 0;
    if (!breakT)
        for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++)
            if (!inS[x][y][z] && occX[y][z] && occY[x][z] && occZ[x][y]) T++;
    long long num = (long long)n * Z + 3LL * q * T, den = (long long)n * q * curk; /* rho = num/den */
    if (bestNum < 0 || num * bestDen < bestNum * den) { bestNum = num; bestDen = den; }
    if (num * TB < TA * den) {
        long long g = gcdll(num, den), u = num / g, v = den / g; int seen = 0;
        for (int i = 0; i < nvals; i++) if (vals[i][0] == u && vals[i][1] == v) { seen = 1; break; }
        kcnt++; if (kminN < 0 || num * kminD < kminN * den) { kminN = num; kminD = den; }
        if (!seen && nvals < 8192) { vals[nvals][0] = u; vals[nvals][1] = v; nvals++; }
    }
    if (num < den) {
        found++;
        if (found <= 5) {
            printf("  FUND k=%d rho=%lld/%lld:", curk, num, den);
            for (int x = 0; x < q; x++) { uint64_t m = planeMask[x]; while (m) { int c = __builtin_ctzll(m); m &= m - 1; printf(" (%d,%d,%d)", x, c / q, c % q); } }
            printf("\n");
        }
    } else if (num == den) equal1++;
}

static void rec(int i, int remK, int dsum, int prevM, int prevIdx) {
    if (i == q) { if (remK == 0) evaluate(dsum); return; }
    int left = q - i;
    for (int m = prevM; m >= 1; m--) {
        if (m - 1 > remK) continue;
        if ((long)(left) * (m - 1) < remK) break; /* Rest kann remK nicht mehr aufnehmen */
        int start = (m == prevM && prevIdx >= 0) ? prevIdx : 0;
        for (int j = start; j < nsubs[m]; j++) {
            int d = subs[m][j].delta;
            if (3 * TB * (dsum + d) >= TA * q * curk) break; /* Min-Klasse: 3 b Z_x < a q k; Liste nach delta sortiert */
            planeMask[i] = subs[m][j].mask; planeM[i] = m;
            rec(i + 1, remK - (m - 1), dsum + d, m, j);
        }
    }
}

int main(int argc, char **argv) {
    q = atoi(argv[1]); n = q + 2;
    int kR1 = (3 * q * (q - 1) - 1) / (q + 3); /* groesstes k mit k(q+3) < 3q(q-1) */
    if (argc > 6) { TA = atol(argv[5]); TB = atol(argv[6]); }
    { long c = 3 * (q + 1) * TB - 2 * q * TA, r = 3L * q * (q - 1) * TB; kR1 = c > 0 ? (int)((r - 1) / c) : 99; }
    kmax = (argc > 2 && atoi(argv[2]) > 0) ? atoi(argv[2]) : kR1;
    breakT = argc > 3 ? atoi(argv[3]) : 0;
    sym = argc > 4 ? atoi(argv[4]) : 0;
    maxdelta = (int)((TA * q * kmax - 1) / (3 * TB));
    for (int m = 1; m <= kmax + 1 && m <= q * q; m++) gen(0, m, 0, m);
    for (int m = 1; m <= kmax + 1; m++) if (nsubs[m]) qsort(subs[m], nsubs[m], sizeof(Sub), cmpsub);
    long long nreps = 0;
    if (sym) for (int m = 2; m <= kmax + 1; m++) {
        iscanon[m] = calloc(nsubs[m] + 1, 1);
        for (int j = 0; j < nsubs[m]; j++) { iscanon[m][j] = (sym == 2) ? normal2(subs[m][j].mask) : (kanon(subs[m][j].mask) == subs[m][j].mask); nreps += iscanon[m][j]; }
    }
    printf("q=%d n=%d kmax=%d (R1: %d) breakT=%d sym=%d reps=%lld\n", q, n, kmax, kR1, breakT, sym, nreps);
    fflush(stdout);
    for (curk = 1; curk <= kmax; curk++) {
        long long l0 = leaves, f0 = found, e0 = equal1; kminN = -1; kcnt = 0;
        if (!sym) rec(0, curk, 0, curk + 1, 0);
        else for (int m0 = curk + 1; m0 >= 2; m0--) {
            if ((long)q * (m0 - 1) < curk) break;
            for (int j = 0; j < nsubs[m0]; j++) {
                int d = subs[m0][j].delta;
                if (3 * TB * d >= TA * q * curk) break;
                if (!iscanon[m0][j]) continue;
                planeMask[0] = subs[m0][j].mask; planeM[0] = m0;
                rec(1, curk - (m0 - 1), d, m0, -1);
            }
        }
        printf("k=%d: Blaetter %lld, rho<1: %lld, rho=1: %lld, unter Schwelle %lld, min %lld/%lld\n", curk, leaves - l0, found - f0, equal1 - e0, kcnt, kminN, kminD);
        fflush(stdout);
    }
    printf("GESAMT q=%d: Blaetter %lld, rho<1 gefunden: %lld, rho=1: %lld, kleinstes rho besucht = %lld/%lld\n",
           q, leaves, found, equal1, bestNum, bestDen);
    printf("WERTE rho < %ld/%ld (%d verschieden):", TA, TB, nvals);
    for (int i = 0; i < nvals; i++) printf(" %lld/%lld", vals[i][0], vals[i][1]);
    printf("\n");
    return 0;
}
