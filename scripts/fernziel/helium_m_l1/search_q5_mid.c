/*
 * Midpoint-of-two-OAs + LNS/SA search for q = 5.
 * Specifically tests the breakthrough structure found in q5_c15_D065_M39:
 *   Pick a permutation pi in S_5 (with 2, 3, 4, or 5 non-fixed points) on one coordinate
 *   (or on 2 coordinates!), giving C_1 = pi(C_0) at distance |C_0 △ C_1| = 2 * 25 * m.
 *   Start T from a d1-free half-and-half split of (C_0 ∪ C_1), add hole fillers up to
 *   |T| = 125 + c, and run SA + 2-swap to eliminate holes/d1 and maximize M(T) and D(T)!
 *
 * Also supports starting from a general saved witness file!
 *
 * Compile: gcc -O3 -Wall -Wextra search_q5_mid.c -lm -o search_q5_mid
 * Usage:   ./search_q5_mid <c> <secs> <seed> <outdir> <perm_kind>
 *          perm_kind: 0 = mixed (2-cycle, 3-cycle, 2+2, 4-cycle, 5-cycle, 2-coord)
 *                     2 = 2-cycle (swap 2 slices, |C0△C1|=100, start D~50)
 *                     3 = 3-cycle (3 slices, |C0△C1|=150, start D~75)
 *                     4 = 2+2 (4 slices, |C0△C1|=200, start D~100)
 *                     5 = 5-cycle (5 slices, |C0△C1|=250, start D~125)
 *                     6 = 2-coord swap (|C0△C1|=160..200)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include "blossom.h"
#include "l1_exact.h"

#define Q5_N 3125
#define Q5_Q 125
#define MAX_W 160
#define MAX_D 290
#define MAX_REF_OAS 512

static uint64_t rng_state;
static inline uint64_t rng_u64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rng_state = x;
    return x;
}
static inline int rng_int(int b) { return (int)(rng_u64() % (uint64_t)b); }
static inline double rng_d(void) { return (rng_u64() >> 11) * (1.0 / 9007199254740992.0); }
static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static uint8_t word_coord[Q5_N][5];
static uint16_t d1_list[Q5_N][20];
static uint16_t d2_list[Q5_N][160];
static uint8_t fiber_id[Q5_N][10];
static uint8_t pair_i[10] = {0,0,0,0,1,1,1,2,2,3};
static uint8_t pair_j[10] = {1,2,3,4,2,3,4,3,4,4};
static uint16_t base_oa[125];
static uint8_t is_base_oa[Q5_N];

static inline int encode5(const uint8_t w[5]) {
    return (((w[0]*5 + w[1])*5 + w[2])*5 + w[3])*5 + w[4];
}
static inline int dist5(int a, int b) {
    const uint8_t *wa = word_coord[a], *wb = word_coord[b];
    return (wa[0]!=wb[0]) + (wa[1]!=wb[1]) + (wa[2]!=wb[2]) + (wa[3]!=wb[3]) + (wa[4]!=wb[4]);
}

static void precompute_q5(void) {
    for (int w = 0; w < Q5_N; w++) {
        int v = w;
        for (int j = 4; j >= 0; j--) { word_coord[w][j] = (uint8_t)(v % 5); v /= 5; }
        for (int p = 0; p < 10; p++) {
            int idx = 0;
            for (int k = 0; k < 5; k++) {
                if (k == pair_i[p] || k == pair_j[p]) continue;
                idx = idx * 5 + word_coord[w][k];
            }
            fiber_id[w][p] = (uint8_t)idx;
        }
    }
    for (int w = 0; w < Q5_N; w++) {
        int c1 = 0, c2 = 0;
        const uint8_t *a = word_coord[w];
        for (int i = 0; i < 5; i++) {
            uint8_t b[5]; memcpy(b, a, 5);
            for (int s = 0; s < 5; s++) if (s != a[i]) {
                b[i] = (uint8_t)s; d1_list[w][c1++] = (uint16_t)encode5(b);
            }
        }
        for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) {
            uint8_t b[5]; memcpy(b, a, 5);
            for (int si = 0; si < 5; si++) if (si != a[i]) {
                b[i] = (uint8_t)si;
                for (int sj = 0; sj < 5; sj++) if (sj != a[j]) {
                    b[j] = (uint8_t)sj; d2_list[w][c2++] = (uint16_t)encode5(b);
                }
            }
        }
    }
    int oi = 0;
    for (int w = 0; w < Q5_N; w++) {
        const uint8_t *a = word_coord[w];
        if ((a[0]+a[1]+a[2]+a[3]+a[4])%5 == 0 && (a[1]+2*a[2]+3*a[3]+4*a[4])%5 == 0) {
            base_oa[oi++] = (uint16_t)w;
            is_base_oa[w] = 1;
        }
    }
    l1_q5_init();
}

static uint8_t ref_in_oa[MAX_REF_OAS][Q5_N];
static int n_ref_oas = 0, ref_ptr = 2;

static void ref_reset_pair(const uint8_t c1_mask[Q5_N]) {
    n_ref_oas = 2;
    memcpy(ref_in_oa[0], is_base_oa, Q5_N);
    memcpy(ref_in_oa[1], c1_mask, Q5_N);
    ref_ptr = 2;
}

static int ref_add_best(const Q5BestOA *boa) {
    uint8_t arr[Q5_N];
    for (int w = 0; w < Q5_N; w++) {
        const uint8_t *c = word_coord[w];
        int s0 = 0, s1 = 0;
        for (int j = 0; j < 5; j++) { int y = boa->pi[j][c[j]]; s0 += y; s1 += boa->a[j] * y; }
        arr[w] = (uint8_t)((s0 % 5 == 0) && (s1 % 5 == 0));
    }
    for (int r = 0; r < n_ref_oas; r++) if (memcmp(ref_in_oa[r], arr, Q5_N) == 0) return r;
    int idx = (n_ref_oas < MAX_REF_OAS) ? n_ref_oas++ : ref_ptr++;
    if (ref_ptr >= MAX_REF_OAS) ref_ptr = 2;
    memcpy(ref_in_oa[idx], arr, Q5_N);
    return idx;
}

typedef struct {
    int n;
    uint16_t words[MAX_W];
    int pos[Q5_N];
    uint8_t fcnt[10][125];
    int holes, d1_pairs, edges2;
    uint8_t d1_deg[Q5_N];
    int ref_ov[MAX_REF_OAS];
    int ref_synced;
} State5;

static void s5_sync(State5 *s) {
    for (int r = 0; r < n_ref_oas; r++) {
        int ov = 0;
        for (int i = 0; i < s->n; i++) ov += ref_in_oa[r][s->words[i]];
        s->ref_ov[r] = ov;
    }
    s->ref_synced = n_ref_oas;
}
static inline int s5_max_ref_ov(State5 *s) {
    if (s->ref_synced != n_ref_oas) s5_sync(s);
    int m = 0;
    for (int r = 0; r < n_ref_oas; r++) if (s->ref_ov[r] > m) m = s->ref_ov[r];
    return m;
}
static void s5_clear(State5 *s) {
    s->n = 0;
    for (int i = 0; i < Q5_N; i++) { s->pos[i] = -1; s->d1_deg[i] = 0; }
    memset(s->fcnt, 0, sizeof(s->fcnt));
    s->holes = 1250; s->d1_pairs = 0; s->edges2 = 0;
    memset(s->ref_ov, 0, sizeof(s->ref_ov));
    s->ref_synced = n_ref_oas;
}
static inline void s5_add(State5 *s, int w) {
    s->pos[w] = s->n; s->words[s->n++] = (uint16_t)w;
    for (int p = 0; p < 10; p++) { int f = fiber_id[w][p]; if (s->fcnt[p][f]==0) s->holes--; s->fcnt[p][f]++; }
    s->d1_pairs += s->d1_deg[w];
    for (int k = 0; k < 20; k++) s->d1_deg[d1_list[w][k]]++;
    for (int k = 0; k < 160; k++) if (s->pos[d2_list[w][k]] >= 0) s->edges2++;
    for (int r = 0; r < s->ref_synced; r++) s->ref_ov[r] += ref_in_oa[r][w];
}
static inline void s5_remove(State5 *s, int w) {
    int idx = s->pos[w], last = s->words[--s->n];
    s->words[idx] = (uint16_t)last; s->pos[last] = idx; s->pos[w] = -1;
    for (int p = 0; p < 10; p++) { int f = fiber_id[w][p]; s->fcnt[p][f]--; if (s->fcnt[p][f]==0) s->holes++; }
    for (int k = 0; k < 20; k++) s->d1_deg[d1_list[w][k]]--;
    s->d1_pairs -= s->d1_deg[w];
    for (int k = 0; k < 160; k++) if (s->pos[d2_list[w][k]] >= 0) s->edges2--;
    for (int r = 0; r < s->ref_synced; r++) s->ref_ov[r] -= ref_in_oa[r][w];
}

static int s5_matching(const State5 *s) {
    uint8_t adj_deg[BL_MAXN], adj[BL_MAXN][BL_MAXN];
    int n = s->n;
    for (int i = 0; i < n; i++) adj_deg[i] = 0;
    for (int i = 0; i < n; i++) {
        int wi = s->words[i];
        for (int j = i + 1; j < n; j++) {
            if (dist5(wi, s->words[j]) == 2) {
                adj[i][adj_deg[i]++] = (uint8_t)j;
                adj[j][adj_deg[j]++] = (uint8_t)i;
            }
        }
    }
    return blossom_max_matching(n, adj_deg, adj, NULL);
}

static int64_t l1_calls = 0;
static int s5_exact_l1(State5 *s) {
    l1_calls++;
    uint8_t ws[MAX_W][5];
    for (int i = 0; i < s->n; i++) memcpy(ws[i], word_coord[s->words[i]], 5);
    Q5BestOA boa; memset(&boa, 0, sizeof(boa));
    int start_best = s5_max_ref_ov(s);
    int ov = max_overlap_q5(ws, s->n, -1, start_best, &boa);
    if (ov > start_best && boa.overlap == ov) {
        ref_add_best(&boa);
        s5_sync(s);
    }
    return s->n + 125 - 2 * ov;
}

static int pick_hole_filler(const State5 *s, int avoid_d1) {
    int empty_p[128], empty_f[128], ne = 0;
    for (int p = 0; p < 10 && ne < 128; p++)
        for (int f = 0; f < 125 && ne < 128; f++)
            if (s->fcnt[p][f] == 0) { empty_p[ne] = p; empty_f[ne] = f; ne++; }
    if (ne == 0) { int w; do { w = rng_int(Q5_N); } while (s->pos[w] >= 0); return w; }
    int k = rng_int(ne), p = empty_p[k], f = empty_f[k];
    int i_free = pair_i[p], j_free = pair_j[p];
    uint8_t base_w[5]; int ff = f;
    for (int col = 4; col >= 0; col--) {
        if (col == i_free || col == j_free) continue;
        base_w[col] = (uint8_t)(ff % 5); ff /= 5;
    }
    int best_w = -1, best_sc = -1000000;
    for (int pass = 0; pass < (avoid_d1 ? 2 : 1); pass++) {
        for (int si = 0; si < 5; si++) {
            base_w[i_free] = (uint8_t)si;
            for (int sj = 0; sj < 5; sj++) {
                base_w[j_free] = (uint8_t)sj;
                int w = encode5(base_w);
                if (s->pos[w] >= 0) continue;
                if (pass == 0 && avoid_d1 && s->d1_deg[w] > 0) continue;
                int gain = 0;
                for (int q = 0; q < 10; q++) if (s->fcnt[q][fiber_id[w][q]] == 0) gain++;
                int sc = gain * 16 - s->d1_deg[w] * 40 + rng_int(6);
                if (sc > best_sc) { best_sc = sc; best_w = w; }
            }
        }
        if (best_w >= 0) break;
    }
    return (best_w >= 0) ? best_w : rng_int(Q5_N);
}

static void build_midpoint(State5 *s, int target_n, int kind, int frac_c0_pct, uint8_t c1_mask[Q5_N]) {
    /* Build C1 = perm(C0) */
    uint8_t p[5][5];
    for (int col = 0; col < 5; col++) for (int v = 0; v < 5; v++) p[col][v] = (uint8_t)v;
    int col = rng_int(5);
    if (kind == 2) {
        p[col][0] = 1; p[col][1] = 0;
    } else if (kind == 3) {
        p[col][0] = 1; p[col][1] = 2; p[col][2] = 0;
    } else if (kind == 4) {
        p[col][0] = 1; p[col][1] = 0; p[col][2] = 3; p[col][3] = 2;
    } else if (kind == 5) {
        for (int v = 0; v < 5; v++) p[col][v] = (uint8_t)((v + 1) % 5);
    } else {
        int col2 = (col + 1 + rng_int(4)) % 5;
        p[col][0] = 1; p[col][1] = 0;
        p[col2][0] = 1; p[col2][1] = 0;
    }
    memset(c1_mask, 0, Q5_N);
    uint16_t c1_words[125];
    for (int i = 0; i < 125; i++) {
        const uint8_t *a = word_coord[base_oa[i]];
        uint8_t b[5];
        for (int j = 0; j < 5; j++) b[j] = p[j][a[j]];
        int bw = encode5(b);
        c1_words[i] = (uint16_t)bw;
        c1_mask[bw] = 1;
    }
    ref_reset_pair(c1_mask);
    s5_clear(s);
    /* First add all common words C0 ∩ C1 */
    for (int i = 0; i < 125; i++) {
        int w = base_oa[i];
        if (c1_mask[w]) s5_add(s, w);
    }
    /* Now randomly pick d1-free words from C0 \ C1 and C1 \ C0 with prob frac_c0_pct */
    int idx0[125], n0 = 0, idx1[125], n1 = 0;
    for (int i = 0; i < 125; i++) if (!c1_mask[base_oa[i]]) idx0[n0++] = base_oa[i];
    for (int i = 0; i < 125; i++) if (!is_base_oa[c1_words[i]]) idx1[n1++] = c1_words[i];
    for (int i = n0 - 1; i > 0; i--) { int j = rng_int(i+1); int t = idx0[i]; idx0[i] = idx0[j]; idx0[j] = t; }
    for (int i = n1 - 1; i > 0; i--) { int j = rng_int(i+1); int t = idx1[i]; idx1[i] = idx1[j]; idx1[j] = t; }
    int p0 = 0, p1 = 0;
    while (s->n < 125 && (p0 < n0 || p1 < n1)) {
        int take0 = (rng_int(100) < frac_c0_pct);
        if (take0 && p0 < n0) {
            int w = idx0[p0++];
            if (s->pos[w] < 0 && s->d1_deg[w] == 0) s5_add(s, w);
        } else if (p1 < n1) {
            int w = idx1[p1++];
            if (s->pos[w] < 0 && s->d1_deg[w] == 0) s5_add(s, w);
        } else if (p0 < n0) {
            int w = idx0[p0++];
            if (s->pos[w] < 0 && s->d1_deg[w] == 0) s5_add(s, w);
        }
    }
    /* Restrict remaining additions? Prefer hole fillers staying in the active slices! */
    while (s->n < target_n) {
        int w = pick_hole_filler(s, 1);
        s5_add(s, w);
    }
}

static int best_M[MAX_D + 1];
static uint16_t best_W[MAX_D + 1][MAX_W];
static int best_any_D = -1, best_any_M = -1;
static int g_c = 0, g_n = 0;

static int cmp_u16(const void *a, const void *b) {
    uint16_t x = *(const uint16_t *)a, y = *(const uint16_t *)b;
    return (x > y) - (x < y);
}

static void record_verified(State5 *s, int M, int D) {
    if (s->holes != 0 || s->d1_pairs != 0) return;
    if (D < 0 || D > MAX_D) return;
    if (M > best_M[D]) {
        best_M[D] = M;
        memcpy(best_W[D], s->words, (size_t)s->n * sizeof(uint16_t));
        qsort(best_W[D], (size_t)s->n, sizeof(uint16_t), cmp_u16);
        if (D > best_any_D) best_any_D = D;
        if (M > best_any_M) best_any_M = M;
        printf("  [NEW] q=5 c=%2d D=%3d M=%2d (M/c=%.4f) ub=%.4f refs=%d\n",
               g_c, D, M, (double)M/g_c, (double)(g_c+D)/(2.0*g_c), n_ref_oas);
        fflush(stdout);
    }
}

static void maybe_record(State5 *s, int M) {
    if (s->holes != 0 || s->d1_pairs != 0) return;
    int D_ub = s->n + 125 - 2 * s5_max_ref_ov(s);
    int suffix_max = -1, pareto_ok = 0;
    for (int d = MAX_D; d >= 0; d--) {
        if (best_M[d] > suffix_max) suffix_max = best_M[d];
        if (d <= D_ub && d >= g_c && ((d & 1) == (g_c & 1))) {
            if (M > suffix_max) { pareto_ok = 1; break; }
        }
    }
    if (!pareto_ok && D_ub <= best_any_D) return;
    int D = s5_exact_l1(s);
    record_verified(s, M, D);
}

static void save_all(const char *outdir, const char *tag) {
    int suffix_max = -1;
    int keep[MAX_D + 1]; memset(keep, 0, sizeof(keep));
    for (int d = MAX_D; d >= 0; d--) {
        if (best_M[d] > suffix_max) { suffix_max = best_M[d]; keep[d] = 1; }
    }
    for (int d = 0; d <= MAX_D; d++) {
        if (best_M[d] >= 0 && keep[d]) {
            char path[512];
            snprintf(path, sizeof(path), "%s/q5_c%02d_D%03d_M%02d_%s.txt", outdir, g_c, d, best_M[d], tag);
            FILE *fp = fopen(path, "w");
            if (!fp) { perror("fopen"); exit(1); }
            for (int i = 0; i < g_n; i++) {
                const uint8_t *w = word_coord[best_W[d][i]];
                fprintf(fp, "%d %d %d %d %d\n", w[0], w[1], w[2], w[3], w[4]);
            }
            fclose(fp);
        }
    }
}

int main(int argc, char **argv) {
    int c = (argc > 1) ? atoi(argv[1]) : 15;
    double secs = (argc > 2) ? atof(argv[2]) : 20.0;
    uint64_t seed = (argc > 3) ? strtoull(argv[3], NULL, 10) : 20261225ULL;
    const char *outdir = (argc > 4) ? argv[4] : "/tmp/q5_mid";
    int perm_kind = (argc > 5) ? atoi(argv[5]) : 0;

    g_c = c; g_n = 125 + c;
    rng_state = seed ? seed : 1ULL;
    precompute_q5();
    memset(best_M, -1, sizeof(best_M));

    double t0 = now_sec();
    int64_t steps_total = 0, valid_total = 0;
    int run = 0;

    while (now_sec() - t0 < secs) {
        int kinds[] = {2, 3, 4, 5, 6};
        int k = (perm_kind == 0) ? kinds[run % 5] : perm_kind;
        int fracs[] = {50, 60, 70, 80, 50, 40};
        uint8_t c1_mask[Q5_N];
        State5 s;
        build_midpoint(&s, g_n, k, fracs[run % 6], c1_mask);

        if (s.holes == 0 && s.d1_pairs == 0) {
            int m = s5_matching(&s);
            valid_total++;
            maybe_record(&s, m);
        }

        double w_M = (run % 3 == 0) ? 1.5 : 0.8;
        double w_D = (run % 3 == 0) ? 0.3 : 0.8;
        int steps = 30000;
        double T0 = 6.0, T1 = 0.12;
        int cur_D_ub = g_n + 125 - 2 * s5_max_ref_ov(&s);
        int cur_M = s.edges2 / 8;
        double cur_obj = 0.0;

        for (int step = 0; step < steps; step++) {
            double frac = (double)step / steps;
            double temp = T0 * pow(T1 / T0, frac);
            double w_h = 3.0 + 28.0 * frac;
            double w_d1 = 6.0 + 38.0 * frac;

            if (step == 0 || (step & 255) == 0) {
                cur_D_ub = g_n + 125 - 2 * s5_max_ref_ov(&s);
                cur_obj = w_M * cur_M + w_D * cur_D_ub - w_h * s.holes - w_d1 * s.d1_pairs;
            }

            int is2 = (rng_d() < 0.20);
            int rem[2], add[2], n_mv = is2 ? 2 : 1;
            int old_h = s.holes, old_d1 = s.d1_pairs, old_e2 = s.edges2;

            for (int m = 0; m < n_mv; m++) {
                int r = -1;
                if (s.d1_pairs > 0 && rng_d() < 0.75) {
                    for (int t = 0; t < 12; t++) {
                        int cand = s.words[rng_int(s.n)];
                        if (s.d1_deg[cand] > 0) { r = cand; break; }
                    }
                }
                if (r < 0 && rng_d() < 0.55) {
                    int best_r = s.words[rng_int(s.n)], best_priv = 11;
                    for (int t = 0; t < 6; t++) {
                        int cand = s.words[rng_int(s.n)];
                        int priv = 0;
                        for (int p = 0; p < 10; p++) if (s.fcnt[p][fiber_id[cand][p]] == 1) priv++;
                        if (priv < best_priv) { best_priv = priv; best_r = cand; }
                    }
                    r = best_r;
                }
                if (r < 0) r = s.words[rng_int(s.n)];
                rem[m] = r; s5_remove(&s, r);
            }
            for (int m = 0; m < n_mv; m++) {
                int a = -1;
                if (s.holes > 0 && rng_d() < 0.85) a = pick_hole_filler(&s, 1);
                else {
                    for (int t = 0; t < 25; t++) {
                        int cand = rng_int(Q5_N);
                        if (s.pos[cand] < 0 && s.d1_deg[cand] == 0) { a = cand; break; }
                    }
                    if (a < 0) do { a = rng_int(Q5_N); } while (s.pos[a] >= 0);
                }
                add[m] = a; s5_add(&s, a);
            }

            double dpen = w_h * (s.holes - old_h) + w_d1 * (s.d1_pairs - old_d1);
            if (dpen > 60.0 && rng_d() > 0.005) {
                for (int m = n_mv - 1; m >= 0; m--) s5_remove(&s, add[m]);
                for (int m = n_mv - 1; m >= 0; m--) s5_add(&s, rem[m]);
                steps_total++; continue;
            }

            int new_D_ub = g_n + 125 - 2 * s5_max_ref_ov(&s);
            int new_M;
            if (s.holes == 0 && s.d1_pairs == 0) {
                new_M = s5_matching(&s);
                valid_total++;
                maybe_record(&s, new_M);
            } else if (s.holes <= 2 && s.d1_pairs <= 1 && (step & 7) == 0) {
                new_M = s5_matching(&s);
            } else {
                new_M = cur_M + (s.edges2 - old_e2) / 10;
                if (new_M < 0) new_M = 0;
                if (new_M > g_n / 2) new_M = g_n / 2;
            }

            double new_obj = w_M * new_M + w_D * new_D_ub - w_h * s.holes - w_d1 * s.d1_pairs;
            double delta = new_obj - cur_obj;
            if (delta >= 0.0 || rng_d() < exp(delta / temp)) {
                cur_M = new_M; cur_D_ub = new_D_ub; cur_obj = new_obj;
            } else {
                for (int m = n_mv - 1; m >= 0; m--) s5_remove(&s, add[m]);
                for (int m = n_mv - 1; m >= 0; m--) s5_add(&s, rem[m]);
            }
            steps_total++;
        }
        run++;
    }

    double dt = now_sec() - t0;
    printf("=== q=5 MID c=%d (|T|=%d) kind=%d runs=%d steps=%lld valid=%lld l1=%lld time=%.2fs max_M=%d (M/c=%.4f) max_D=%d ===\n",
           c, g_n, perm_kind, run, (long long)steps_total, (long long)valid_total, (long long)l1_calls,
           dt, best_any_M, (double)best_any_M / c, best_any_D);
    int suffix_max = -1; int keep[MAX_D + 1]; memset(keep, 0, sizeof(keep));
    for (int d = MAX_D; d >= 0; d--) if (best_M[d] > suffix_max) { suffix_max = best_M[d]; keep[d] = 1; }
    for (int d = 0; d <= MAX_D; d++) if (best_M[d] >= 0 && keep[d])
        printf("  D=%3d | M=%2d | M/c=%.5f | ub=%.5f\n", d, best_M[d], (double)best_M[d]/c, (double)(c+d)/(2.0*c));
    char tag[32]; snprintf(tag, sizeof(tag), "k%d", perm_kind);
    save_all(outdir, tag);
    return 0;
}
