/* Exhaustive enumeration for q = 4 (task A3): every S subset of [4]^3 with all 12 planes hit
 * and 1 <= k = |S| - 4 <= KMAX (default 5; identity (I) in the report shows that k >= 6 forces
 * rho(S) >= 1, since 3(q+1)k - 3q(q-1) >= 2qk  <=>  k >= 3q(q-1)/(q+3) = 36/7).
 *
 * Cell index c = 16x + 4y + z (64-bit mask). S is the union of its x-planes P_0..P_3 (16-bit
 * patterns over (y,z)). Reduction (only value permutations and the axis swap y<->z):
 *   - x-values permuted so that |P_0| >= |P_1|, |P_2|, |P_3| (P_0 a largest plane),
 *   - (y,z)-value permutations and y<->z swap applied so that P_0 is the minimum of its orbit.
 * Every S has an image of this form with the same rho. P_1..P_3 run over all nonempty patterns
 * with |P_i| <= |P_0| and total size <= 4 + KMAX.
 * Output: min rho per k and overall (exact integers N/D), counts of minimisers in the reduced
 * enumeration, first minimiser.  Build: cc -O2 -o enum_q4 enum_q4.c ; run: ./enum_q4 [KMAX]
 * Control modes:  ./enum_q4 KMAX full [dump]  brute force over all subsets of size 5..4+KMAX (no
 *                 reduction; 'dump' prints every S with rho = 1);
 *                 ./enum_q4 0 eval      read 64-bit masks (hex) from stdin, print "X T" per mask.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

static const uint64_t Y0 = 0x000F000F000F000FULL; /* cells with y = 0 */
static const uint64_t Z0 = 0x1111111111111111ULL; /* cells with z = 0 */

static int perms[24][4];

static void evalS(uint64_t S, long *X, long *T) {
    uint64_t c0 = (S | S >> 16 | S >> 32 | S >> 48) & 0xFFFFULL;
    uint64_t L0 = c0 * 0x0001000100010001ULL;
    uint64_t c1 = (S | S >> 4 | S >> 8 | S >> 12) & Y0;
    uint64_t L1 = c1 | c1 << 4 | c1 << 8 | c1 << 12;
    uint64_t c2 = (S | S >> 1 | S >> 2 | S >> 3) & Z0;
    uint64_t L2 = c2 * 0xFULL;
    uint64_t out = ~S;
    *X = __builtin_popcountll(L0 & L1 & out) + __builtin_popcountll(L0 & L2 & out)
       + __builtin_popcountll(L1 & L2 & out);
    *T = __builtin_popcountll(L0 & L1 & L2 & out);
}

static int planes_ok(uint64_t S) {
    for (int v = 0; v < 4; v++)
        if (!(S & (0xFFFFULL << (16 * v))) || !(S & (Y0 << (4 * v))) || !(S & (Z0 << v))) return 0;
    return 1;
}

static uint16_t apply(uint16_t P, const int *py, const int *pz, int tr) {
    uint16_t R = 0;
    for (int y = 0; y < 4; y++)
        for (int z = 0; z < 4; z++)
            if (P >> (4 * y + z) & 1) {
                int ny = py[y], nz = pz[z];
                if (tr) { int t = ny; ny = nz; nz = t; }
                R |= (uint16_t)(1u << (4 * ny + nz));
            }
    return R;
}

int main(int argc, char **argv) {
    const long q = 4, n = 6;
    int KMAX = argc > 1 ? atoi(argv[1]) : 5;
    if (argc > 2 && argv[2][0] == 'e') {
        unsigned long long M;
        while (scanf("%llx", &M) == 1) { long X, T; evalS((uint64_t)M, &X, &T); printf("%ld %ld\n", X, T); }
        return 0;
    }
    if (argc > 2 && argv[2][0] == 'f') {
        int dump = argc > 3;   /* './enum_q4 KMAX full dump': print every S with rho = 1 */
        long bN[32] = {0}, bD[32] = {0}, nm[32] = {0}, tot = 0;
        for (int sz = 5; sz <= 4 + KMAX; sz++) {
            int c[16];
            for (int i = 0; i < sz; i++) c[i] = i;
            while (1) {
                uint64_t S = 0;
                for (int i = 0; i < sz; i++) S |= 1ULL << c[i];
                if (planes_ok(S)) {
                    long X, T, k = sz - q; evalS(S, &X, &T); tot++;
                    long N = n * (3 * q * k - X) + 3 * q * T, D = n * q * k;
                    if (bD[k] == 0 || N * bD[k] < bN[k] * D) { bN[k] = N; bD[k] = D; nm[k] = 1; }
                    else if (N * bD[k] == bN[k] * D) nm[k]++;
                    if (dump && N == D) printf("rho1 k=%ld 0x%016llx\n", k, (unsigned long long)S);
                }
                int i = sz - 1;
                while (i >= 0 && c[i] == 64 - sz + i) i--;
                if (i < 0) break;
                c[i]++;
                for (int j = i + 1; j < sz; j++) c[j] = c[j - 1] + 1;
            }
        }
        printf("q=4 FULL brute force KMAX=%d, sets with e=0: %ld\n", KMAX, tot);
        for (int k = 1; k <= KMAX; k++) printf("k=%d min rho = %ld/%ld minimisers %ld\n", k, bN[k], bD[k], nm[k]);
        return 0;
    }
    int np = 0, a[4] = {0, 1, 2, 3};
    /* all 24 permutations */
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) for (int k = 0; k < 4; k++) for (int l = 0; l < 4; l++)
        if (i != j && i != k && i != l && j != k && j != l && k != l) {
            perms[np][0] = i; perms[np][1] = j; perms[np][2] = k; perms[np][3] = l; np++;
        }
    (void)a;
    /* canonical patterns */
    static uint8_t canon[65536];
    int ncanon = 0;
    for (uint32_t P = 1; P < 65536; P++) {
        uint16_t mn = (uint16_t)P;
        for (int s = 0; s < 24; s++) for (int t = 0; t < 24; t++) for (int tr = 0; tr < 2; tr++) {
            uint16_t R = apply((uint16_t)P, perms[s], perms[t], tr);
            if (R < mn) mn = R;
        }
        canon[P] = (mn == P);
        ncanon += canon[P];
    }
    /* patterns by size */
    static uint16_t bysz[17][13000];
    int cnt[17] = {0};
    for (uint32_t P = 1; P < 65536; P++) { int m = __builtin_popcount(P); bysz[m][cnt[m]++] = (uint16_t)P; }
    long bestN[32], bestD[32], nmin[32];
    uint64_t wit[32];
    for (int k = 0; k < 32; k++) { bestD[k] = 0; nmin[k] = 0; bestN[k] = 0; wit[k] = 0; }
    long evaluated = 0;
    int maxsz = (int)q + KMAX;
    for (int m0 = 1; m0 <= maxsz - 3 && m0 <= 16; m0++)
    for (int i0 = 0; i0 < cnt[m0]; i0++) {
        uint16_t P0 = bysz[m0][i0];
        if (!canon[P0]) continue;
        for (int m1 = 1; m1 <= m0 && m0 + m1 <= maxsz - 2; m1++)
        for (int m2 = 1; m2 <= m0 && m0 + m1 + m2 <= maxsz - 1; m2++)
        for (int m3 = 1; m3 <= m0 && m0 + m1 + m2 + m3 <= maxsz; m3++) {
            long k = m0 + m1 + m2 + m3 - q;
            if (k < 1) continue;
            for (int i1 = 0; i1 < cnt[m1]; i1++)
            for (int i2 = 0; i2 < cnt[m2]; i2++) {
                uint64_t S12 = (uint64_t)P0 | ((uint64_t)bysz[m1][i1] << 16) | ((uint64_t)bysz[m2][i2] << 32);
                for (int i3 = 0; i3 < cnt[m3]; i3++) {
                    uint64_t S = S12 | ((uint64_t)bysz[m3][i3] << 48);
                    if (!planes_ok(S)) continue;
                    evaluated++;
                    long X, T;
                    evalS(S, &X, &T);
                    long N = n * (3 * q * k - X) + 3 * q * T, D = n * q * k;
                    if (bestD[k] == 0 || N * bestD[k] < bestN[k] * D) { bestN[k] = N; bestD[k] = D; nmin[k] = 1; wit[k] = S; }
                    else if (N * bestD[k] == bestN[k] * D) nmin[k]++;
                }
            }
        }
    }
    printf("q=4 KMAX=%d canonical P_0 patterns %d, evaluated sets (e=0) %ld\n", KMAX, ncanon, evaluated);
    long gN = 0, gD = 0; int gk = -1;
    for (int k = 1; k <= KMAX; k++) if (bestD[k]) {
        printf("k=%d min rho = %ld/%ld minimisers(reduced) %ld mask 0x%016llx cells:", k, bestN[k], bestD[k], nmin[k],
               (unsigned long long)wit[k]);
        for (int c = 0; c < 64; c++) if (wit[k] >> c & 1) printf(" (%d,%d,%d)", c / 16, c / 4 % 4, c % 4);
        printf("\n");
        if (gD == 0 || bestN[k] * gD < gN * bestD[k]) { gN = bestN[k]; gD = bestD[k]; gk = k; }
    }
    printf("overall min rho (k<=%d) = %ld/%ld at k=%d\n", KMAX, gN, gD, gk);
    return 0;
}
