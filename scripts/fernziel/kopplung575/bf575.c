/* bf575.c -- second, independent implementation: exact minimum per k of
 *     F(S) = (q+1)(q+2) Z + 3q(q+1) T - 2q(q+2) r      ( = (q+1)(q+2) * (Z + alpha T - beta r) )
 * over all hole-free S in [q]^3 with |S| = q + k, for k = 1..KMAX, computed directly from the
 * 3D point set (lines, planes and outer points counted from scratch, no plane formulas, no
 * pruning by bounds). Reduction only by symmetry:
 *   x-planes sorted by size (non-increasing); the first plane is the smallest mask of its orbit
 *   under (S_q on y) x (S_q on z) x <y<->z> (orbits by union-find over ALL masks of that size,
 *   generators: two transpositions/cycles per axis and the swap); among the following planes,
 *   equal sizes in non-decreasing mask order (permutation of x-values fixing the first plane).
 * Usage: ./bf575 q KMAX [KMIN [part nparts]]   (split on the pair (P1, P2); a part's minimum is
 *        only a minimum over that part -- combine the parts by taking the minimum)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int q, QQ, KMAX;
static u64 *msk[40]; static int nm[40]; static u64 *rep[40]; static int nrep[40];
static long long best[64], cnt[64], ties[64]; static u64 wit[64][8];
static u64 pl[8]; static int occ[8][8][8];
static u64 ALLROW; static long long part = 0, nparts = 1, topc = 0;
static u64 rowsof(u64 P) { u64 r = 0; for (int c = 0; c < QQ; c++) if (P >> c & 1) r |= 1ULL << (c / q); return r; }
static u64 colsof(u64 P) { u64 r = 0; for (int c = 0; c < QQ; c++) if (P >> c & 1) r |= 1ULL << (c % q); return r; }

static void evalset(int k) {
    memset(occ, 0, sizeof occ);
    for (int x = 0; x < q; x++) for (int c = 0; c < QQ; c++) if (pl[x] >> c & 1) occ[x][c / q][c % q] = 1;
    /* planes non-empty in y and z (x non-empty by construction) */
    long Z = 0;
    for (int d = 0; d < 3; d++) for (int v = 0; v < q; v++) {
        int m = 0, ua[8] = {0}, ub[8] = {0};
        for (int s = 0; s < q; s++) for (int t = 0; t < q; t++) {
            int x, y, z; if (d == 0) { x = v; y = s; z = t; } else if (d == 1) { x = s; y = v; z = t; } else { x = s; y = t; z = v; }
            if (occ[x][y][z]) { m++; ua[s] = 1; ub[t] = 1; }
        }
        if (!m) return;
        int a = 0, b = 0; for (int s = 0; s < q; s++) { a += ua[s]; b += ub[s]; }
        Z += (long)q * (m - 1) - ((long)a * b - m);
    }
    long r = 0; int lx[8][8] = {{0}}, ly[8][8] = {{0}}, lz[8][8] = {{0}};
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) if (occ[x][y][z]) { lx[y][z]++; ly[x][z]++; lz[x][y]++; }
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
        if (lx[a][b] > 1) r += lx[a][b] - 1;
        if (ly[a][b] > 1) r += ly[a][b] - 1;
        if (lz[a][b] > 1) r += lz[a][b] - 1;
    }
    long T = 0;
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) for (int z = 0; z < q; z++)
        if (!occ[x][y][z] && lx[y][z] && ly[x][z] && lz[x][y]) T++;
    long F = (long)(q + 1) * (q + 2) * Z + 3L * q * (q + 1) * T - 2L * q * (q + 2) * r;
    cnt[k]++;
    if (F < best[k]) { best[k] = F; ties[k] = 0; memcpy(wit[k], pl, sizeof pl); }
    if (F == best[k]) ties[k]++;
}
static int prof[8];
static void rec(int i, int k, int previdx) {
    if (i == q) {   /* cheap pre-check: all y- and z-planes hit (the full count re-checks) */
        u64 ry = 0, cz = 0; for (int x = 0; x < q; x++) { ry |= rowsof(pl[x]); cz |= colsof(pl[x]); }
        if (ry != ALLROW || cz != ALLROW) return;
        evalset(k); return;
    }
    int m = prof[i];
    if (i == 0) { for (int t = 0; t < nrep[m]; t++) { pl[0] = rep[m][t]; rec(1, k, 0); } return; }
    int start = (i >= 2 && prof[i] == prof[i - 1]) ? previdx : 0;
    for (int t = start; t < nm[m]; t++) {
        if (i == 1 && (topc++ % nparts) != part) continue;     /* split on (P1, P2) */
        pl[i] = msk[m][t]; rec(i + 1, k, t);
    }
}
static void parts(int i, int maxm, int rem, int k) {
    if (i == q) { if (rem == 0) { rec(0, k, 0); } return; }
    int left = q - i;               /* each remaining plane >= 1 */
    for (int m = maxm; m >= 1; m--) { if (rem - m < left - 1) continue; if (m * left < rem) break; prof[i] = m; parts(i + 1, m, rem - m, k); }
}
static int fnd(int *p, int x) { while (p[x] != x) x = p[x] = p[p[x]]; return x; }
static int idx_of(int m, u64 P) { int lo = 0, hi = nm[m] - 1; while (lo <= hi) { int md = (lo + hi) / 2; if (msk[m][md] == P) return md; if (msk[m][md] < P) lo = md + 1; else hi = md - 1; } return -1; }
int main(int argc, char **argv) {
    q = atoi(argv[1]); KMAX = atoi(argv[2]); QQ = q * q; ALLROW = (1ULL << q) - 1;
    int KMIN = argc > 3 ? atoi(argv[3]) : 1;
    if (argc > 5) { part = atoll(argv[4]); nparts = atoll(argv[5]); }
    for (int m = 1; m <= KMAX + 1; m++) {
        long cap = 1; for (int i = 0; i < m; i++) cap = cap * (QQ - i) / (i + 1);
        msk[m] = malloc(sizeof(u64) * cap); nm[m] = 0;
        u64 P = (1ULL << m) - 1;
        while (P < (1ULL << QQ)) { msk[m][nm[m]++] = P; u64 c = P & -P, r = P + c; P = (((r ^ P) >> 2) / c) | r; }
        int *par = malloc(sizeof(int) * nm[m]); for (int i = 0; i < nm[m]; i++) par[i] = i;
        for (int i = 0; i < nm[m]; i++) for (int g = 0; g < 5; g++) {
            u64 P0 = msk[m][i], R = 0;
            for (int c = 0; c < QQ; c++) if (P0 >> c & 1) {
                int y = c / q, z = c % q, yy = y, zz = z;
                if (g == 0) yy = (y == 0) ? 1 : (y == 1) ? 0 : y;
                if (g == 1) yy = (y + 1) % q;
                if (g == 2) zz = (z == 0) ? 1 : (z == 1) ? 0 : z;
                if (g == 3) zz = (z + 1) % q;
                if (g == 4) { yy = z; zz = y; }
                R |= 1ULL << (yy * q + zz);
            }
            int a = fnd(par, i), b = fnd(par, idx_of(m, R)); if (a != b) { if (a < b) par[b] = a; else par[a] = b; }
        }
        rep[m] = malloc(sizeof(u64) * nm[m]); nrep[m] = 0;
        for (int i = 0; i < nm[m]; i++) if (fnd(par, i) == i) rep[m][nrep[m]++] = msk[m][i];
        free(par);
        printf("size %d: masks %d orbits %d\n", m, nm[m], nrep[m]); fflush(stdout);
    }
    for (int k = KMIN; k <= KMAX; k++) {
        best[k] = 1L << 60;
        parts(0, k + 1, q + k, k);
        printf("k=%d sets %lld min F=%lld (F/((q+1)(q+2)k) = %.6f) ties(reduced) %lld witness:", k, cnt[k], best[k],
               (double)best[k] / ((q + 1) * (q + 2) * k), ties[k]);
        for (int x = 0; x < q; x++) { printf(" ["); for (int c = 0; c < QQ; c++) if (wit[k][x] >> c & 1) printf("(%d,%d)", c / q, c % q); printf("]"); }
        printf("\n"); fflush(stdout);
    }
    return 0;
}
