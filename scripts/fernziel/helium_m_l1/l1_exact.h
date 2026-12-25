/*
 * Exact L1-distance computation to the nearest exact OA(q^(q-2); q-2, q, q)
 * for q = 4 (all 6,912 labeled OAs) and q = 5 (all 298,598,400 labeled OAs).
 *
 * Uniqueness up to isotopy (S_q wr S_q) is verified exhaustively by enum_oas.c.
 *
 * Parameterizations:
 *   q = 4: GF(4) = {0,1,2,3} with x^2 + x + 1 = 0 (2=w, 3=w^2).
 *          Every OA(16; 2, 4, 4) is uniquely given by (pi0, pi1, pi2, pi3) in S_4^4
 *          with pi0(0)=0, pi0(1)=1, pi1(0)=0, solving:
 *            pi0(x0) +   pi1(x1) + 2*pi2(x2) + 3*pi3(x3) = 0  ?
 *          No! Exact parity check equations:
 *            sum_i pi_i(x_i) = 0
 *            sum_i a_i pi_i(x_i) = 0, with (a0,a1,a2,a3) = (0,1,2,3).
 *          Count: 2 * 6 * 24 * 24 = 6,912 (exact bijection!).
 *          (Frobenius x->x^2 swaps a2=2 and a3=3, so fixing (0,1,2,3) covers all.)
 *
 *   q = 5: F_5 = {0,1,2,3,4}.
 *          Every OA(125; 3, 5, 5) is uniquely given by:
 *            (a2, a3, a4) a permutation of {2,3,4} (6 choices; a0=0, a1=1),
 *            (pi0, pi1, pi2, pi3, pi4) in S_5^5 with pi0(0)=0, pi0(1)=1, pi1(0)=0, pi2(0)=0,
 *          solving:
 *            sum_i pi_i(x_i) = 0 (mod 5)
 *            sum_i a_i pi_i(x_i) = 0 (mod 5).
 *          Count: 6 * 6 * 24 * 24 * 120 * 120 = 298,598,400 (exact bijection!).
 *
 * L1-distance: |T △ C_0| = |T| + Q - 2 |T ∩ C_0|.
 * Minimizing |T △ C_0| is equivalent to maximizing |T ∩ C_0|.
 */
#ifndef L1_EXACT_H
#define L1_EXACT_H

#include <stdint.h>
#include <string.h>

/* ---------------- q = 4 exact L1 ---------------- */
static int l1_q4_initialized = 0;
static uint64_t l1_q4_masks[6912][4]; /* 256-bit bitset of each OA(16;2,4,4) */
static uint8_t l1_q4_words[6912][16]; /* word indices 0..255 */

static inline uint8_t gf4_mul(uint8_t a, uint8_t b) {
    static const uint8_t tbl[4][4] = {
        {0, 0, 0, 0},
        {0, 1, 2, 3},
        {0, 2, 3, 1},
        {0, 3, 1, 2}
    };
    return tbl[a][b];
}

static inline void l1_q4_init(void) {
    if (l1_q4_initialized) return;
    int p4[24][4], np4 = 0;
    for (int a=0;a<4;a++) for (int b=0;b<4;b++) if (b!=a)
    for (int c=0;c<4;c++) if (c!=a&&c!=b) {
        p4[np4][0]=a; p4[np4][1]=b; p4[np4][2]=c; p4[np4][3]=6-a-b-c;
        np4++;
    }
    int p3[6][3] = {{1,2,3},{1,3,2},{2,1,3},{2,3,1},{3,1,2},{3,2,1}};
    int p2[2][2] = {{2,3},{3,2}};
    int idx = 0;
    for (int i0 = 0; i0 < 2; i0++) {
        uint8_t pi0[4] = {0, 1, (uint8_t)p2[i0][0], (uint8_t)p2[i0][1]};
        for (int i1 = 0; i1 < 6; i1++) {
            uint8_t pi1[4] = {0, (uint8_t)p3[i1][0], (uint8_t)p3[i1][1], (uint8_t)p3[i1][2]};
            for (int i2 = 0; i2 < 24; i2++) {
                uint8_t pi2[4] = {(uint8_t)p4[i2][0], (uint8_t)p4[i2][1], (uint8_t)p4[i2][2], (uint8_t)p4[i2][3]};
                for (int i3 = 0; i3 < 24; i3++) {
                    uint8_t pi3[4] = {(uint8_t)p4[i3][0], (uint8_t)p4[i3][1], (uint8_t)p4[i3][2], (uint8_t)p4[i3][3]};
                    /* Inverse of pi2, pi3 */
                    uint8_t inv2[4], inv3[4];
                    for (int v=0;v<4;v++) { inv2[pi2[v]] = (uint8_t)v; inv3[pi3[v]] = (uint8_t)v; }
                    l1_q4_masks[idx][0] = l1_q4_masks[idx][1] = l1_q4_masks[idx][2] = l1_q4_masks[idx][3] = 0;
                    int wc = 0;
                    for (int x0 = 0; x0 < 4; x0++) {
                        uint8_t y0 = pi0[x0];
                        for (int x1 = 0; x1 < 4; x1++) {
                            uint8_t y1 = pi1[x1];
                            /* Solve: y2 ^ y3 = y0 ^ y1, 2*y2 ^ 3*y3 = y1
                               From eq1: y3 = y0 ^ y1 ^ y2.
                               Substitute in eq2: 2*y2 ^ 3*y2 ^ 3*(y0^y1) = y1
                               Since 2^3 = 1: y2 = y1 ^ 3*(y0^y1) = 3*y0 ^ 2*y1
                               And y3 = y0 ^ y1 ^ y2 = 2*y0 ^ 3*y1. */
                            uint8_t y2 = (uint8_t)(gf4_mul(3, y0) ^ gf4_mul(2, y1));
                            uint8_t y3 = (uint8_t)(gf4_mul(2, y0) ^ gf4_mul(3, y1));
                            int x2 = inv2[y2];
                            int x3 = inv3[y3];
                            int w = (x0 << 6) | (x1 << 4) | (x2 << 2) | x3;
                            l1_q4_masks[idx][w >> 6] |= (1ULL << (w & 63));
                            l1_q4_words[idx][wc++] = (uint8_t)w;
                        }
                    }
                    idx++;
                }
            }
        }
    }
    l1_q4_initialized = 1;
}

/* Exact max overlap |T ∩ C_0| over all 6,912 OA(16;2,4,4).
   If stop_if_gt >= 0, returns early as soon as an overlap > stop_if_gt is found.
   If best_oa_idx != NULL, stores the index of the achieving OA. */
static inline int max_overlap_q4(const uint64_t tmask[4], int stop_if_gt, int *best_oa_idx) {
    l1_q4_init();
    int best = -1;
    int bi = 0;
    for (int i = 0; i < 6912; i++) {
        int ov = __builtin_popcountll(tmask[0] & l1_q4_masks[i][0])
               + __builtin_popcountll(tmask[1] & l1_q4_masks[i][1])
               + __builtin_popcountll(tmask[2] & l1_q4_masks[i][2])
               + __builtin_popcountll(tmask[3] & l1_q4_masks[i][3]);
        if (ov > best) {
            best = ov;
            bi = i;
            if (stop_if_gt >= 0 && best > stop_if_gt) break;
        }
    }
    if (best_oa_idx) *best_oa_idx = bi;
    return best;
}

static inline int l1_dist_q4(const uint64_t tmask[4], int tsize, int *best_oa_idx) {
    int ov = max_overlap_q4(tmask, -1, best_oa_idx);
    return tsize + 16 - 2 * ov;
}

/* ---------------- q = 5 exact L1 ---------------- */
static int l1_q5_initialized = 0;
static uint8_t l1_q5_p5[120][5];
static uint8_t l1_q5_outer_a[6][5];
static uint8_t l1_q5_outer_invdet[6]; /* (a4 - a3)^(-1) mod 5 */
static uint8_t l1_q5_pi0[6][5];
static uint8_t l1_q5_pi1[24][5];
static uint8_t l1_q5_pi2[24][5];

/* Precomputed: for each outer index 0..20735, the solver uses exact (a, pi0, pi1, pi2).
   Even better: inside a loop over (a, pi0, pi1, pi2), computing s3, s4 for each word takes ~5 ops. */

static inline void l1_q5_init(void) {
    if (l1_q5_initialized) return;
    static const uint8_t inv5[5] = {0, 1, 3, 2, 4};
    int np5 = 0;
    for (int a=0;a<5;a++) for (int b=0;b<5;b++) if (b!=a)
    for (int c=0;c<5;c++) if (c!=a&&c!=b)
    for (int d=0;d<5;d++) if (d!=a&&d!=b&&d!=c) {
        int e = 10-a-b-c-d;
        l1_q5_p5[np5][0]=(uint8_t)a; l1_q5_p5[np5][1]=(uint8_t)b;
        l1_q5_p5[np5][2]=(uint8_t)c; l1_q5_p5[np5][3]=(uint8_t)d;
        l1_q5_p5[np5][4]=(uint8_t)e;
        np5++;
    }
    int pa[6][3] = {{2,3,4},{2,4,3},{3,2,4},{3,4,2},{4,2,3},{4,3,2}};
    for (int i=0;i<6;i++) {
        l1_q5_outer_a[i][0] = 0;
        l1_q5_outer_a[i][1] = 1;
        l1_q5_outer_a[i][2] = (uint8_t)pa[i][0];
        l1_q5_outer_a[i][3] = (uint8_t)pa[i][1];
        l1_q5_outer_a[i][4] = (uint8_t)pa[i][2];
        int det = (pa[i][2] - pa[i][1] + 5) % 5;
        l1_q5_outer_invdet[i] = inv5[det];
    }
    int p3[6][3] = {{2,3,4},{2,4,3},{3,2,4},{3,4,2},{4,2,3},{4,3,2}};
    for (int i=0;i<6;i++) {
        l1_q5_pi0[i][0]=0; l1_q5_pi0[i][1]=1;
        l1_q5_pi0[i][2]=(uint8_t)p3[i][0];
        l1_q5_pi0[i][3]=(uint8_t)p3[i][1];
        l1_q5_pi0[i][4]=(uint8_t)p3[i][2];
    }
    int np4 = 0;
    for (int a=1;a<5;a++) for (int b=1;b<5;b++) if (b!=a)
    for (int c=1;c<5;c++) if (c!=a&&c!=b) {
        int d = 10-a-b-c;
        l1_q5_pi1[np4][0]=0; l1_q5_pi1[np4][1]=(uint8_t)a;
        l1_q5_pi1[np4][2]=(uint8_t)b; l1_q5_pi1[np4][3]=(uint8_t)c; l1_q5_pi1[np4][4]=(uint8_t)d;
        l1_q5_pi2[np4][0]=0; l1_q5_pi2[np4][1]=(uint8_t)a;
        l1_q5_pi2[np4][2]=(uint8_t)b; l1_q5_pi2[np4][3]=(uint8_t)c; l1_q5_pi2[np4][4]=(uint8_t)d;
        np4++;
    }
    l1_q5_initialized = 1;
}

/* Exact 5x5 max-weight permutation sum over S_5 (120 perms) */
static inline int best_perm5_sum(const uint8_t c[5][5]) {
    int best = 0;
    for (int i = 0; i < 120; i++) {
        const uint8_t *p = l1_q5_p5[i];
        int s = c[0][p[0]] + c[1][p[1]] + c[2][p[2]] + c[3][p[3]] + c[4][p[4]];
        if (s > best) best = s;
    }
    return best;
}

static inline int best_perm5_sum_arg(const uint8_t c[5][5], uint8_t out_p[5]) {
    int best = -1;
    for (int i = 0; i < 120; i++) {
        const uint8_t *p = l1_q5_p5[i];
        int s = c[0][p[0]] + c[1][p[1]] + c[2][p[2]] + c[3][p[3]] + c[4][p[4]];
        if (s > best) {
            best = s;
            memcpy(out_p, p, 5);
        }
    }
    return best;
}

typedef struct {
    int overlap;
    uint8_t a[5];
    uint8_t pi[5][5];
} Q5BestOA;

/*
 * Exact max overlap |T ∩ C_0| over all 298,598,400 OA(125; 3, 5, 5).
 * Words are passed as words[0..n-1][0..4] in 0..4.
 * If stop_if_gt >= 0, returns immediately once an overlap > stop_if_gt is found.
 * If hint != NULL and hint->overlap >= 0, starts best from checking hint?
 *   (No: caller can pass stop_if_gt, or we just check one initial guess.)
 * To make this blazing fast:
 *   - For fixed (a, pi0, pi1, pi2), precompute s3[i] and s4[i] for each word i.
 *   - Actually, group words by (t3, s3) into a packed list? Even simpler:
 *     c3[t3][s3] count and c4[t4][s4] count.
 *   - Tight cheap upper bound: ub3 = sum_x max_y c3[x][y], ub4 = sum_x max_y c4[x][y].
 *     If ub3 <= target || ub4 <= target, skip! (Kills >99% of outer loop!)
 *   - Even better: if we compute best_perm5_sum(c3) and best_perm5_sum(c4), if either <= target, skip!
 *   - For surviving outer iterations, precompute a 5x5x5x5 table? No, just iterate over
 *     pi3 in S_5 where sum c3[x][pi3[x]] > target, and compute exact c4_f[t4][s4] using
 *     a precomputed bucket array: bucket[t3][s3] -> (t4, s4) list!
 *     Even simpler: uint8_t hist4[5][5][5][5] -> 625 bytes, memset? No, iterating 145 words
 *     for the tiny fraction of pi3 that pass c3_sum > target is tiny!
 */
static inline int max_overlap_q5(const uint8_t words[][5], int n, int stop_if_gt,
                                 int start_best, Q5BestOA *best_oa) {
    l1_q5_init();
    int best = start_best; /* threshold to strictly beat: we want ov > best */
    if (best < 0) best = 0;
    int target = (stop_if_gt >= 0) ? stop_if_gt : best;
    /* Wait: if stop_if_gt >= 0, we only care whether there exists an OA with ov > stop_if_gt.
       If stop_if_gt < 0, we want the true max ov > 0 (starting from start_best). */

    /* Extract coords into SoA arrays for cache/speed */
    uint8_t w0[256], w1[256], w2[256], w3[256], w4[256];
    for (int i = 0; i < n; i++) {
        w0[i] = words[i][0]; w1[i] = words[i][1]; w2[i] = words[i][2];
        w3[i] = words[i][3]; w4[i] = words[i][4];
    }

    /* Precompute (t0, t1, t2) -> word counts? There are 125 triples, and n <= 160!
       Even better: pack (t0,t1,t2) counts into per-triple lookup? No, wait:
       For each (ai, i0, i1), only w2 changes in the innermost outer loop!
       Precompute u01[i] = (pi0[w0[i]] + pi1[w1[i]]) % 5,
                  v01[i] = (pi1[w1[i]]) (since a0=0, a1=1!) */
    uint8_t mod5[15];
    for (int i = 0; i < 15; i++) mod5[i] = (uint8_t)(i % 5);

    /* Wait: s3, s4 from (u, v):
       y3 + y4 = -u
       a3*y3 + a4*y4 = -v
       y3 = (-a4*(-u) + (-v)) * inv(a4 - a3) = (a4*u - v) * invdet
       y4 = (-u - y3) mod 5.
       Notice we can compute c3 and c4 from the 25*5? No, even faster:
       For a given (ai, i0, i1), group words by w2? Or just precompute for each word:
       u01[i], v01[i].
       And for fixed (a, pi0, pi1, pi2), compute:
         s3[i] = ((a4 * (u01[i] + pi2[w2[i]]) - (v01[i] + a2*pi2[w2[i]])) * invdet) mod 5
               = (c01[i] + d2[w2[i]]) mod 5 !
       WHOA!! Look at that algebraic factorization:
         u = u01 + pi2[t2]
         v = v01 + a2*pi2[t2]
         a4*u - v = (a4*u01 - v01) + (a4 - a2)*pi2[t2]
         s3 = ((a4*u01 - v01)*invdet + (a4 - a2)*invdet*pi2[t2]) mod 5
         s4 = (-(u01 + pi2[t2]) - s3) mod 5
            = ((-u01)*1 - s3_01 + (-1 - (a4-a2)*invdet)*pi2[t2]) mod 5 !
       So s3_01[i] and s4_01[i] depend ONLY on (ai, i0, i1)!
       And d3_2[x], d4_2[x] are 5-element arrays!
       AND we can count (w3, s3) and (w4, s4) by iterating over the 5×25? No, just a flat loop over n words
       with 2 table lookups and 2 adds mod 5! */
    for (int ai = 0; ai < 6; ai++) {
        int a2 = l1_q5_outer_a[ai][2];
        int a3 = l1_q5_outer_a[ai][3];
        int a4 = l1_q5_outer_a[ai][4];
        int invdet = l1_q5_outer_invdet[ai];
        int k3 = ((a2 - a4 + 5) * invdet) % 5;
        int k4 = (9 - k3) % 5;

        for (int i0 = 0; i0 < 6; i0++) {
            const uint8_t *pi0 = l1_q5_pi0[i0];
            uint8_t s3_0[256], s4_0[256];
            for (int i = 0; i < n; i++) {
                int y0 = pi0[w0[i]];
                int t3 = ((5 - a4) * y0 * invdet) % 5;
                int t4 = (10 - y0 - t3) % 5;
                s3_0[i] = (uint8_t)t3;
                s4_0[i] = (uint8_t)t4;
            }
            /* Coefficients for pi1[w1] */
            int k3_1 = ((1 - a4 + 5) * invdet) % 5;
            int k4_1 = (9 - k3_1) % 5;

            for (int i1 = 0; i1 < 24; i1++) {
                const uint8_t *pi1 = l1_q5_pi1[i1];
                uint8_t d3_1[5], d4_1[5];
                for (int v = 0; v < 5; v++) {
                    d3_1[v] = (uint8_t)((k3_1 * pi1[v]) % 5);
                    d4_1[v] = (uint8_t)((k4_1 * pi1[v]) % 5);
                }
                uint8_t s3_01[256], s4_01[256];
                /* Also precompute per-(w2) histogram of (w3, s3_01) and (w4, s4_01)!!
                   5 * 25 = 125 bytes each -> wait: iterating over 5 values of w2 and summing
                   shifted histograms? Even faster: pack (w3, s3_01) into h3[w2][w3][s] (125 bytes),
                   and h4[w2][w4][s] (125 bytes)! Wait, that's 125 entries vs n<=145 entries.
                   With the flat loop over n words, it's already just ~145 additions! */
                uint8_t h3[5][5][5];
                uint8_t h4[5][5][5];
                memset(h3, 0, sizeof(h3));
                memset(h4, 0, sizeof(h4));
                for (int i = 0; i < n; i++) {
                    uint8_t a = mod5[s3_0[i] + d3_1[w1[i]]];
                    uint8_t b = mod5[s4_0[i] + d4_1[w1[i]]];
                    s3_01[i] = a;
                    s4_01[i] = b;
                    h3[w2[i]][w3[i]][a]++;
                    h4[w2[i]][w4[i]][b]++;
                }

                for (int i2 = 0; i2 < 24; i2++) {
                    const uint8_t *pi2 = l1_q5_pi2[i2];
                    int s3_shift[5], s4_shift[5];
                    for (int v = 0; v < 5; v++) {
                        s3_shift[v] = (k3 * pi2[v]) % 5;
                        s4_shift[v] = (k4 * pi2[v]) % 5;
                    }
                    /* Build c3[5][5] by shifting h3[v][x][s] -> c3[x][s + s3_shift[v]] */
                    uint8_t c3[5][5];
                    memset(c3, 0, sizeof(c3));
                    for (int v = 0; v < 5; v++) {
                        int sh = s3_shift[v];
                        for (int x = 0; x < 5; x++) {
                            const uint8_t *src = h3[v][x];
                            uint8_t *dst = c3[x];
                            dst[mod5[0 + sh]] += src[0];
                            dst[mod5[1 + sh]] += src[1];
                            dst[mod5[2 + sh]] += src[2];
                            dst[mod5[3 + sh]] += src[3];
                            dst[mod5[4 + sh]] += src[4];
                        }
                    }
                    /* Cheap upper bound on c3 */
                    int ub3 = 0;
                    for (int x = 0; x < 5; x++) {
                        uint8_t m = c3[x][0];
                        if (c3[x][1] > m) m = c3[x][1];
                        if (c3[x][2] > m) m = c3[x][2];
                        if (c3[x][3] > m) m = c3[x][3];
                        if (c3[x][4] > m) m = c3[x][4];
                        ub3 += m;
                    }
                    if (ub3 <= target) continue;

                    /* Build c4[5][5] */
                    uint8_t c4[5][5];
                    memset(c4, 0, sizeof(c4));
                    for (int v = 0; v < 5; v++) {
                        int sh = s4_shift[v];
                        for (int x = 0; x < 5; x++) {
                            const uint8_t *src = h4[v][x];
                            uint8_t *dst = c4[x];
                            dst[mod5[0 + sh]] += src[0];
                            dst[mod5[1 + sh]] += src[1];
                            dst[mod5[2 + sh]] += src[2];
                            dst[mod5[3 + sh]] += src[3];
                            dst[mod5[4 + sh]] += src[4];
                        }
                    }
                    int ub4 = 0;
                    for (int x = 0; x < 5; x++) {
                        uint8_t m = c4[x][0];
                        if (c4[x][1] > m) m = c4[x][1];
                        if (c4[x][2] > m) m = c4[x][2];
                        if (c4[x][3] > m) m = c4[x][3];
                        if (c4[x][4] > m) m = c4[x][4];
                        ub4 += m;
                    }
                    if (ub4 <= target) continue;

                    /* Exact max over pi3 */
                    int s3_arr[256];
                    int s4_arr[256];
                    int computed_s = 0;

                    for (int i3 = 0; i3 < 120; i3++) {
                        const uint8_t *pi3 = l1_q5_p5[i3];
                        int m3 = c3[0][pi3[0]] + c3[1][pi3[1]] + c3[2][pi3[2]]
                               + c3[3][pi3[3]] + c3[4][pi3[4]];
                        if (m3 <= target) continue;

                        if (!computed_s) {
                            for (int i = 0; i < n; i++) {
                                s3_arr[i] = mod5[s3_01[i] + s3_shift[w2[i]]];
                                s4_arr[i] = mod5[s4_01[i] + s4_shift[w2[i]]];
                            }
                            computed_s = 1;
                        }
                        uint8_t cf4[5][5];
                        memset(cf4, 0, sizeof(cf4));
                        for (int i = 0; i < n; i++) {
                            if (pi3[w3[i]] == s3_arr[i]) {
                                cf4[w4[i]][s4_arr[i]]++;
                            }
                        }
                        /* Quick ub on cf4 */
                        int ubcf4 = 0;
                        for (int x = 0; x < 5; x++) {
                            uint8_t m = cf4[x][0];
                            if (cf4[x][1] > m) m = cf4[x][1];
                            if (cf4[x][2] > m) m = cf4[x][2];
                            if (cf4[x][3] > m) m = cf4[x][3];
                            if (cf4[x][4] > m) m = cf4[x][4];
                            ubcf4 += m;
                        }
                        if (ubcf4 <= target) continue;

                        uint8_t p4_best[5];
                        int ov = best_oa ? best_perm5_sum_arg(cf4, p4_best) : best_perm5_sum(cf4);
                        if (ov > target) {
                            best = ov;
                            if (stop_if_gt < 0) target = best;
                            if (best_oa) {
                                best_oa->overlap = ov;
                                memcpy(best_oa->a, l1_q5_outer_a[ai], 5);
                                memcpy(best_oa->pi[0], pi0, 5);
                                memcpy(best_oa->pi[1], pi1, 5);
                                memcpy(best_oa->pi[2], pi2, 5);
                                memcpy(best_oa->pi[3], pi3, 5);
                                memcpy(best_oa->pi[4], p4_best, 5);
                            }
                            if (stop_if_gt >= 0) return ov;
                        }
                    }
                    (void)a3;
                }
            }
        }
    }
    return best;
}

#endif
