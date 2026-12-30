/*
 * Fast independent enumerator for all k-arcs in PG(2, p) (5 <= p <= 19)
 * containing the standard frame (1,0,0), (0,1,0), (0,0,1), (1,1,1),
 * using x-slice backtracking and 320-bit collinearity masks.
 * Standard C only (no external libraries).
 *
 * Compile: gcc -O3 -Wall -Wextra -o check_pg2_fast check_pg2_fast.c
 * Usage:   ./check_pg2_fast p k   (e.g. 7 6, 11 10, 13 12, 17 16, 19 18)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MAX_P 21
#define MAX_PTS 320 /* (19-2)*(19-3) = 272 <= 320 */
#define NW 5

typedef struct {
    uint64_t w[NW];
} mask320;

static int P, K, NEED;
static int NVALS; /* P - 2 */
static int NC;    /* (P-2)*(P-3) */
static int CX[MAX_PTS], CY[MAX_PTS];
static int SE1[MAX_PTS], S111[MAX_PTS];
static int X_START[MAX_P], X_END[MAX_P];

static mask320 *COL_MASK = NULL;
static long long TOTAL = 0, CONIC = 0, NON_CONIC = 0;

static int mod_inv(int a, int p) {
    int t = 0, nt = 1, r = p, nr = (a % p + p) % p;
    while (nr != 0) {
        int q = r / nr;
        int tmp = t - q * nt; t = nt; nt = tmp;
        tmp = r - q * nr; r = nr; nr = tmp;
    }
    if (t < 0) t += p;
    return t;
}

static int is_on_conic(const int *chosen, int n) {
    /* First 4 arc points are e1, e2, e3, (1,1,1); chosen[0] is the 5th point (1, x, y). */
    int x = CX[chosen[0]];
    int y = CY[chosen[0]];
    /* Equation a*Y*Z + b*Z*X + c*X*Y = 0 through (1, x, y):
     * (a, b, c) = (y - x, x*(1 - y), y*(x - 1)). */
    int a = (y - x + P) % P;
    int b = (x * ((1 - y + P) % P)) % P;
    int c = (y * ((x - 1 + P) % P)) % P;
    for (int i = 1; i < n; i++) {
        int px = CX[chosen[i]];
        int py = CY[chosen[i]];
        int val = (a * px * py + b * py + c * px) % P;
        if (val != 0) return 0;
    }
    return 1;
}

static int CHOSEN[MAX_P];

static void rec(int xi, int depth, uint32_t used_y, uint32_t used_s1, uint32_t used_s2, mask320 forb) {
    int need = NEED - depth;
    if (need == 0) {
        TOTAL++;
        if (is_on_conic(CHOSEN, NEED)) {
            CONIC++;
        } else {
            NON_CONIC++;
        }
        return;
    }
    int rem_x = NVALS - xi;
    if (rem_x < need) return;

    int s = X_START[xi], e = X_END[xi];
    for (int idx = s; idx < e; idx++) {
        if ((forb.w[idx >> 6] >> (idx & 63)) & 1ULL) continue;
        int y = CY[idx];
        if ((used_y >> y) & 1U) continue;
        int a1 = SE1[idx];
        if ((used_s1 >> a1) & 1U) continue;
        int a2 = S111[idx];
        if ((used_s2 >> a2) & 1U) continue;

        mask320 nf = forb;
        for (int j = 0; j < depth; j++) {
            const mask320 *m = &COL_MASK[(size_t)CHOSEN[j] * NC + idx];
            for (int w = 0; w < NW; w++) nf.w[w] |= m->w[w];
        }
        CHOSEN[depth] = idx;
        rec(xi + 1, depth + 1, used_y | (1U << y), used_s1 | (1U << a1), used_s2 | (1U << a2), nf);
    }

    if (rem_x - 1 >= need) {
        rec(xi + 1, depth, used_y, used_s1, used_s2, forb);
    }
}

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Usage: %s p k\n", argv[0]);
        return 1;
    }
    P = atoi(argv[1]);
    K = atoi(argv[2]);
    if (P < 5 || P > 19 || K < 5 || K > P + 1) {
        fprintf(stderr, "Supported: 5 <= p <= 19, 5 <= k <= p+1\n");
        return 1;
    }
    NVALS = P - 2;
    NEED = K - 4;
    NC = 0;
    for (int xi = 0; xi < NVALS; xi++) {
        int x = xi + 2;
        X_START[xi] = NC;
        for (int y = 2; y < P; y++) {
            if (y == x) continue;
            CX[NC] = x;
            CY[NC] = y;
            SE1[NC] = (y * mod_inv(x, P)) % P;
            S111[NC] = ((y - 1) * mod_inv(x - 1, P)) % P;
            NC++;
        }
        X_END[xi] = NC;
    }
    if (NC > MAX_PTS) {
        fprintf(stderr, "Too many candidate points: %d\n", NC);
        return 1;
    }
    COL_MASK = calloc((size_t)NC * NC, sizeof(mask320));
    if (!COL_MASK) {
        fprintf(stderr, "OOM\n");
        return 1;
    }
    for (int i = 0; i < NC; i++) {
        int x1 = CX[i], y1 = CY[i];
        for (int j = i + 1; j < NC; j++) {
            int x2 = CX[j], y2 = CY[j];
            if (x1 == x2) continue;
            int l0 = ((x1 * y2 - y1 * x2) % P + P) % P;
            int l1 = ((y1 - y2) % P + P) % P;
            int l2 = ((x2 - x1) % P + P) % P;
            mask320 *m = &COL_MASK[(size_t)i * NC + j];
            for (int r = j + 1; r < NC; r++) {
                if (CX[r] == x2) continue;
                int v = (l0 + l1 * CX[r] + l2 * CY[r]) % P;
                if (v == 0) {
                    m->w[r >> 6] |= 1ULL << (r & 63);
                }
            }
        }
    }
    mask320 zero = {{0, 0, 0, 0, 0}};
    rec(0, 0, 0, 0, 0, zero);
    printf("C-PG2 p=%d k=%d: gesamt=%lld, konisch=%lld, nicht_konisch=%lld\n",
           P, K, TOTAL, CONIC, NON_CONIC);
    free(COL_MASK);
    return 0;
}
