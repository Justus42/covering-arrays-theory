/* KATALOG-BILLIG Gate 0: Rohzaehlung ohne jede Reduktion, q = 4.
 * Zaehlt alle S in [4]^3 mit |S| = 4 + k, alle 12 Ebenen getroffen, rho(S) < a/b,
 * getrennt nach dem Wert von rho. Zelle c = 16x + 4y + z.
 * X = #(Aussenpunkt, Paar belegter Achsgeraden) = V_2 + 3 V_3, T = V_3, Z = 3qk - X,
 * rho = (nZ + 3qT)/(nqk), n = 6.  Aufruf: raw_q4 k a b PART NPARTS
 * (PART/NPARTS teilt nach dem kleinsten Element c0: c0 % NPARTS == PART).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef uint64_t u64;
static int K, s; static long A, B;
static long cnt[2000];   /* nach Zaehler N bei festem D = 6*4*K */
static long total = 0, holefree = 0;

static u64 XP[4], YP[4], ZP[4];

static void eval(u64 S) {
    for (int v = 0; v < 4; v++) if (!(S & XP[v]) || !(S & YP[v]) || !(S & ZP[v])) return;
    holefree++;
    /* belegte Geraden je Richtung, auf alle Zellen der Geraden ausgedehnt */
    u64 c0 = (S | S >> 16 | S >> 32 | S >> 48) & 0xFFFFULL;
    u64 lx = c0 * 0x0001000100010001ULL;
    u64 c1 = (S | S >> 4 | S >> 8 | S >> 12) & 0x000F000F000F000FULL;
    u64 ly = c1 | c1 << 4 | c1 << 8 | c1 << 12;
    u64 c2 = (S | S >> 1 | S >> 2 | S >> 3) & 0x1111111111111111ULL;
    u64 lz = c2 * 0xFULL;
    u64 out = ~S;
    long X = __builtin_popcountll(lx & ly & out) + __builtin_popcountll(lx & lz & out) + __builtin_popcountll(ly & lz & out);
    long T = __builtin_popcountll(lx & ly & lz & out);
    long Z = 3L * 4 * K - X;
    long N = 6 * Z + 12 * T, D = 6L * 4 * K;
    if (B * N < A * D) { cnt[N]++; total++; }
}

static void rec(int start, int left, u64 S) {
    if (!left) { eval(S); return; }
    for (int c = start; c <= 64 - left; c++) rec(c + 1, left - 1, S | 1ULL << c);
}

int main(int argc, char **argv) {
    K = atoi(argv[1]); A = atol(argv[2]); B = atol(argv[3]);
    int part = atoi(argv[4]), np = atoi(argv[5]);
    s = 4 + K;
    for (int v = 0; v < 4; v++) {
        XP[v] = YP[v] = ZP[v] = 0;
        for (int c = 0; c < 64; c++) {
            if ((c >> 4) == v) XP[v] |= 1ULL << c;
            if (((c >> 2) & 3) == v) YP[v] |= 1ULL << c;
            if ((c & 3) == v) ZP[v] |= 1ULL << c;
        }
    }
    for (int c0 = 0; c0 <= 64 - s; c0++) if (c0 % np == part) rec(c0 + 1, s - 1, 1ULL << c0);
    printf("raw q=4 k=%d rho<%ld/%ld part %d/%d: lochfrei %ld, unter Schwelle %ld; nach rho (N/D, D=%d):", K, A, B, part, np, holefree, total, 24 * K);
    for (int N = 0; N < 2000; N++) if (cnt[N]) printf(" %d:%ld", N, cnt[N]);
    printf("\n");
    return 0;
}
