/* V2 brute force for lift_loecher.py: holes of one puncture of the full lift L_t(R).
 *
 * stdin (whitespace separated integers):
 *   q t c0 m
 *   add table (q*q), mul table (q*q)   -- GF(q) labels 0..q-1 (GeneralGF)
 *   m representatives c d a b
 * Builds every row (P(0..q-1), a, b) of L_t(R) in the order of phase7_lift.lift, deletes
 * column c0, marks the radius-1 ball of every punctured row in a bitmap over GF(q)^(q+1)
 * and prints "rows=<N> holes=<number of unmarked words>". Exact integer arithmetic only.
 * Compile: gcc -O2 -fopenmp v2_brute.c -o v2_brute
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int rd(void) { int v; if (scanf("%d", &v) != 1) { fprintf(stderr, "bad input\n"); exit(2); } return v; }

int main(void)
{
    int q = rd(), t = rd(), c0 = rd(), m = rd();
    int k = q + 2, n = k - 1;
    uint8_t *add = malloc(q * q), *mul = malloc(q * q);
    for (int i = 0; i < q * q; i++) add[i] = (uint8_t)rd();
    for (int i = 0; i < q * q; i++) mul[i] = (uint8_t)rd();
    int (*rep)[4] = malloc(sizeof(int[4]) * m);
    for (int i = 0; i < m; i++) for (int j = 0; j < 4; j++) rep[i][j] = rd();
    /* powers pw[e][x] = x^e, x^0 = 1 */
    int pw[64][256];
    for (int x = 0; x < q; x++) pw[0][x] = 1;
    for (int e = 1; e < t; e++) for (int x = 0; x < q; x++) pw[e][x] = mul[pw[e - 1][x] * q + x];
    /* low part: all (a_0..a_{t-3}) in lexicographic order (last coordinate fastest) */
    uint64_t L = 1; for (int e = 0; e < t - 2; e++) L *= q;
    uint8_t *low = malloc(L * q);
    int co[64];
    for (uint64_t l = 0; l < L; l++) {
        uint64_t z = l;
        for (int e = t - 3; e >= 0; e--) { co[e] = (int)(z % q); z /= q; }
        for (int x = 0; x < q; x++) {
            int s = 0;
            for (int e = 0; e < t - 2; e++) s = add[s * q + mul[co[e] * q + pw[e][x]]];
            low[l * q + x] = (uint8_t)s;
        }
    }
    uint64_t W = 1, wt[64];
    for (int p = 0; p < n; p++) { wt[p] = W; W *= q; }
    uint64_t nbytes = (W + 7) / 8;
    uint8_t *bm = calloc(nbytes, 1);
    if (!bm) { fprintf(stderr, "alloc\n"); return 3; }
    long long rows = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+:rows)
    for (int i = 0; i < m; i++) {
        int c = rep[i][0], d = rep[i][1];
        int hi[256], u[256];
        for (int x = 0; x < q; x++)
            hi[x] = add[mul[c * q + pw[t - 2][x]] * q + mul[d * q + pw[t - 1][x]]];
        for (uint64_t l = 0; l < L; l++) {
            int col = 0;
            for (int x = 0; x < q; x++) { if (x != c0) u[col++] = add[low[l * q + x] * q + hi[x]]; }
            if (q != c0) u[col++] = rep[i][2];
            if (q + 1 != c0) u[col++] = rep[i][3];
            uint64_t base = 0;
            for (int p = 0; p < n; p++) base += (uint64_t)u[p] * wt[p];
            __atomic_fetch_or(&bm[base >> 3], (uint8_t)(1u << (base & 7)), __ATOMIC_RELAXED);
            for (int p = 0; p < n; p++) {
                uint64_t b0 = base - (uint64_t)u[p] * wt[p];
                for (int s = 0; s < q; s++) {
                    if (s == u[p]) continue;
                    uint64_t id = b0 + (uint64_t)s * wt[p];
                    __atomic_fetch_or(&bm[id >> 3], (uint8_t)(1u << (id & 7)), __ATOMIC_RELAXED);
                }
            }
            rows++;
        }
    }
    uint64_t marked = 0;
    for (uint64_t z = 0; z < W; z++) marked += (bm[z >> 3] >> (z & 7)) & 1u;
    printf("rows=%lld holes=%llu\n", rows, (unsigned long long)(W - marked));
    return 0;
}
