/* Exhaustive enumeration of all 2^27 subsets S of [3]^3 (Gate 0 (b), task A3).
 * Cell index c = 9x + 3y + z.  For each S with all 9 planes hit and k = |S| - 3 >= 1:
 *   L_i = cells whose axis line in direction i contains a point of S,
 *   X = |L0&L1&~S| + |L0&L2&~S| + |L1&L2&~S|,  T = |L0&L1&L2&~S|,
 *   rho(S) = (n(3qk - X) + 3qT) / (nqk),  q = 3, n = 5.
 * Prints min rho overall and per k (exact fractions), number of minimisers, first minimiser.
 * Build: cc -O2 -o enum_q3 enum_q3.c
 */
#include <stdio.h>
#include <stdint.h>

#define FULL 0x7FFFFFFu

static uint32_t pat_y0, pat_z0; /* cells with y = 0, cells with z = 0 */

int main(void) {
    const long q = 3, n = 5;
    for (int x = 0; x < 3; x++)
        for (int y = 0; y < 3; y++)
            for (int z = 0; z < 3; z++) {
                int c = 9 * x + 3 * y + z;
                if (y == 0) pat_y0 |= 1u << c;
                if (z == 0) pat_z0 |= 1u << c;
            }
    long bestN = 1, bestD = 0; /* +infinity */
    long kN[25], kD[25], kCnt[25];
    uint32_t kWit[25];
    for (int k = 0; k < 25; k++) { kN[k] = 1; kD[k] = 0; kCnt[k] = 0; kWit[k] = 0; }
    long cnt = 0, valid = 0;
    uint32_t wit = 0;
    for (uint32_t S = 0; S <= FULL; S++) {
        /* planes */
        int ok = 1;
        for (int v = 0; v < 3 && ok; v++) {
            if (!((S >> (9 * v)) & 511u)) ok = 0;
            if (!(S & (pat_y0 << (3 * v)))) ok = 0;
            if (!(S & (pat_z0 << v))) ok = 0;
        }
        if (!ok) continue;
        int sz = __builtin_popcount(S);
        long k = sz - q;
        if (k < 1) continue;
        valid++;
        uint32_t c0 = (S | (S >> 9) | (S >> 18)) & 511u;
        uint32_t L0 = c0 | (c0 << 9) | (c0 << 18);
        uint32_t c1 = (S | (S >> 3) | (S >> 6)) & pat_y0;
        uint32_t L1 = c1 | (c1 << 3) | (c1 << 6);
        uint32_t c2 = (S | (S >> 1) | (S >> 2)) & pat_z0;
        uint32_t L2 = c2 | (c2 << 1) | (c2 << 2);
        uint32_t out = ~S & FULL;
        long X = __builtin_popcount(L0 & L1 & out) + __builtin_popcount(L0 & L2 & out)
               + __builtin_popcount(L1 & L2 & out);
        long T = __builtin_popcount(L0 & L1 & L2 & out);
        long N = n * (3 * q * k - X) + 3 * q * T;
        long D = n * q * k;
        /* compare N/D with best */
        if (bestD == 0 || N * bestD < bestN * D) { bestN = N; bestD = D; cnt = 1; wit = S; }
        else if (N * bestD == bestN * D) cnt++;
        if (kD[k] == 0 || N * kD[k] < kN[k] * D) { kN[k] = N; kD[k] = D; kCnt[k] = 1; kWit[k] = S; }
        else if (N * kD[k] == kN[k] * D) kCnt[k]++;
        if (S == FULL) break;
    }
    printf("q=3 subsets with e=0, k>=1: %ld\n", valid);
    printf("min rho = %ld/%ld, minimisers %ld, first mask 0x%07x, cells:", bestN, bestD, cnt, wit);
    for (int c = 0; c < 27; c++) if (wit >> c & 1) printf(" (%d,%d,%d)", c / 9, c / 3 % 3, c % 3);
    printf("\n");
    for (int k = 1; k <= 24; k++)
        if (kD[k]) {
            printf("k=%d min %ld/%ld count %ld mask 0x%07x\n", k, kN[k], kD[k], kCnt[k], kWit[k]);
        }
    return 0;
}
