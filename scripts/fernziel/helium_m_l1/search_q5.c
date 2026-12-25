/*
 * Multi-strategy Simulated Annealing / Local Search for q = 5
 * geradeneinfache blockierende Schichten T in [5]^5, |T| = 125 + c.
 *
 * Strategy:
 *   - Uses fast O(1) incremental tracking of holes, d1_pairs, and overlap with a
 *     dynamic pool of reference OA(125; 3, 5, 5)s (starting with C_RS + every closer OA
 *     found by exact max_overlap_q5!).
 *   - Uses EXACT Edmonds' Blossom matching M(T) = nu(G_2(T)) on valid / near-valid states,
 *     and ALWAYS verifies exact M(T) and exact L1_D(T) (over all 298,598,400 labeled OAs)
 *     before recording any Pareto witness!
 *   - Supports multiple initializations:
 *       0: C_RS + c extra words
 *       1: C_RS with random r words removed and replaced by d1-free rays/words
 *       2: C_RS with a slice twist (symbol shift on 1 coord in x0 in S)
 *       3: random d1-free set of size 125 + c
 *       4: splice of two distinct OAs (C_0 and shifted/permuted C_1)
 *
 * Compile: gcc -O3 -Wall -Wextra search_q5.c -lm -o search_q5
 * Usage:   ./search_q5 <c_min> <c_max> <secs_per_c> <seed> <outdir> [d_mode]
 *          d_mode: 0 = full sweep (default), 1 = push D high, 2 = high M with D >= D_min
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
#define MAX_C 30
#define MAX_D 290
#define MAX_REF_OAS 256

/* Fast xorshift64 RNG */
static uint64_t rng_state;
static inline uint64_t rng_u64(void) {
    uint64_t x = rng_state;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    rng_state = x;
    return x;
}
static inline int rng_int(int bound) {
    return (int)(rng_u64() % (uint64_t)bound);
}
static inline double rng_d(void) {
    return (rng_u64() >> 11) * (1.0 / 9007199254740992.0);
}

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

/* Precomputed tables for [5]^5 */
static uint8_t word_coord[Q5_N][5];
static uint16_t d1_list[Q5_N][20];
static uint16_t d2_list[Q5_N][160];
static uint8_t fiber_id[Q5_N][10];
static uint8_t pair_i[10] = {0,0,0,0,1,1,1,2,2,3};
static uint8_t pair_j[10] = {1,2,3,4,2,3,4,3,4,4};
static uint16_t base_oa[125]; /* RS OA(125; 3, 5, 5) */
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
        for (int j = 4; j >= 0; j--) {
            word_coord[w][j] = (uint8_t)(v % 5);
            v /= 5;
        }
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
        /* d1 neighbors */
        for (int i = 0; i < 5; i++) {
            uint8_t b[5];
            memcpy(b, a, 5);
            for (int s = 0; s < 5; s++) {
                if (s == a[i]) continue;
                b[i] = (uint8_t)s;
                d1_list[w][c1++] = (uint16_t)encode5(b);
            }
        }
        /* d2 neighbors */
        for (int i = 0; i < 5; i++) {
            for (int j = i + 1; j < 5; j++) {
                uint8_t b[5];
                memcpy(b, a, 5);
                for (int si = 0; si < 5; si++) {
                    if (si == a[i]) continue;
                    b[i] = (uint8_t)si;
                    for (int sj = 0; sj < 5; sj++) {
                        if (sj == a[j]) continue;
                        b[j] = (uint8_t)sj;
                        d2_list[w][c2++] = (uint16_t)encode5(b);
                    }
                }
            }
        }
    }
    int oi = 0;
    for (int w = 0; w < Q5_N; w++) {
        const uint8_t *a = word_coord[w];
        int s0 = (a[0] + a[1] + a[2] + a[3] + a[4]) % 5;
        int s1 = (a[1] + 2*a[2] + 3*a[3] + 4*a[4]) % 5;
        if (s0 == 0 && s1 == 0) {
            base_oa[oi++] = (uint16_t)w;
            is_base_oa[w] = 1;
        }
    }
    l1_q5_init();
}

/* Dynamic pool of reference OAs for O(1) upper-bound tracking of D(T) */
static uint8_t ref_in_oa[MAX_REF_OAS][Q5_N];
static int n_ref_oas = 0;

static void ref_clear_and_add_base(void) {
    n_ref_oas = 1;
    memcpy(ref_in_oa[0], is_base_oa, Q5_N);
}

static int ref_add_from_best(const Q5BestOA *boa) {
    if (n_ref_oas >= MAX_REF_OAS) {
        /* Replace oldest non-base OA round-robin? Simple: skip if full */
        return -1;
    }
    int idx = n_ref_oas;
    uint8_t *arr = ref_in_oa[idx];
    for (int w = 0; w < Q5_N; w++) {
        const uint8_t *c = word_coord[w];
        int s0 = 0, s1 = 0;
        for (int j = 0; j < 5; j++) {
            int y = boa->pi[j][c[j]];
            s0 += y;
            s1 += boa->a[j] * y;
        }
        arr[w] = (uint8_t)((s0 % 5 == 0) && (s1 % 5 == 0));
    }
    /* Avoid duplicates */
    for (int r = 0; r < n_ref_oas; r++) {
        if (memcmp(ref_in_oa[r], arr, Q5_N) == 0) return r;
    }
    n_ref_oas++;
    return idx;
}

typedef struct {
    int n;
    uint16_t words[MAX_W];
    int pos[Q5_N];
    uint8_t fcnt[10][125];
    int holes;
    int d1_pairs;
    int edges2;
    uint8_t d1_deg[Q5_N];
    int ref_ov[MAX_REF_OAS];
    uint8_t ref_synced;
} State5;

static void s5_recompute_ref_ov(State5 *s) {
    for (int r = 0; r < n_ref_oas; r++) {
        int ov = 0;
        for (int i = 0; i < s->n; i++) ov += ref_in_oa[r][s->words[i]];
        s->ref_ov[r] = ov;
    }
    s->ref_synced = (uint8_t)n_ref_oas;
}

static int s5_max_ref_ov(State5 *s) {
    if (s->ref_synced != n_ref_oas) s5_recompute_ref_ov(s);
    int m = 0;
    for (int r = 0; r < n_ref_oas; r++) if (s->ref_ov[r] > m) m = s->ref_ov[r];
    return m;
}

static void s5_clear(State5 *s) {
    s->n = 0;
    for (int i = 0; i < Q5_N; i++) { s->pos[i] = -1; s->d1_deg[i] = 0; }
    memset(s->fcnt, 0, sizeof(s->fcnt));
    s->holes = 10 * 125;
    s->d1_pairs = 0;
    s->edges2 = 0;
    memset(s->ref_ov, 0, sizeof(s->ref_ov));
    s->ref_synced = (uint8_t)n_ref_oas;
}

static void s5_add(State5 *s, int w) {
    s->pos[w] = s->n;
    s->words[s->n++] = (uint16_t)w;
    for (int p = 0; p < 10; p++) {
        int f = fiber_id[w][p];
        if (s->fcnt[p][f] == 0) s->holes--;
        s->fcnt[p][f]++;
    }
    s->d1_pairs += s->d1_deg[w];
    for (int k = 0; k < 20; k++) s->d1_deg[d1_list[w][k]]++;
    for (int k = 0; k < 160; k++) {
        if (s->pos[d2_list[w][k]] >= 0) s->edges2++;
    }
    for (int r = 0; r < s->ref_synced; r++) s->ref_ov[r] += ref_in_oa[r][w];
}

static void s5_remove(State5 *s, int w) {
    int idx = s->pos[w];
    int last = s->words[--s->n];
    s->words[idx] = (uint16_t)last;
    s->pos[last] = idx;
    s->pos[w] = -1;
    for (int p = 0; p < 10; p++) {
        int f = fiber_id[w][p];
        s->fcnt[p][f]--;
        if (s->fcnt[p][f] == 0) s->holes++;
    }
    for (int k = 0; k < 20; k++) s->d1_deg[d1_list[w][k]]--;
    s->d1_pairs -= s->d1_deg[w];
    for (int k = 0; k < 160; k++) {
        if (s->pos[d2_list[w][k]] >= 0) s->edges2--;
    }
    for (int r = 0; r < s->ref_synced; r++) s->ref_ov[r] -= ref_in_oa[r][w];
}

static int s5_matching(const State5 *s) {
    uint8_t adj_deg[BL_MAXN];
    uint8_t adj[BL_MAXN][BL_MAXN];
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

static int64_t exact_l1_calls = 0;

static int s5_exact_l1(State5 *s, Q5BestOA *boa_out) {
    uint8_t ws[MAX_W][5];
    for (int i = 0; i < s->n; i++) memcpy(ws[i], word_coord[s->words[i]], 5);
    Q5BestOA boa;
    memset(&boa, 0, sizeof(boa));
    int start_best = s5_max_ref_ov(s);
    int ov = max_overlap_q5(ws, s->n, -1, start_best, &boa);
    if (ov > start_best && boa.overlap == ov) {
        ref_add_from_best(&boa);
        s5_recompute_ref_ov(s);
    }
    if (boa_out) *boa_out = boa;
    return s->n + 125 - 2 * ov;
}

/* Generate a random OA(125; 3, 5, 5) into out_words[125] and optionally add to ref pool */
static void gen_random_oa5(uint16_t out_words[125]) {
    uint8_t a[5] = {0, 1, 2, 3, 4};
    /* Shuffle a[2..4] */
    for (int i = 4; i >= 3; i--) {
        int j = 2 + rng_int(i - 1);
        uint8_t t = a[i]; a[i] = a[j]; a[j] = t;
    }
    uint8_t pi[5][5];
    for (int k = 0; k < 5; k++) {
        for (int v = 0; v < 5; v++) pi[k][v] = (uint8_t)v;
        for (int i = 4; i >= 1; i--) {
            int j = rng_int(i + 1);
            uint8_t t = pi[k][i]; pi[k][i] = pi[k][j]; pi[k][j] = t;
        }
    }
    int cnt = 0;
    for (int w = 0; w < Q5_N; w++) {
        const uint8_t *c = word_coord[w];
        int s0 = 0, s1 = 0;
        for (int k = 0; k < 5; k++) {
            int y = pi[k][c[k]];
            s0 += y; s1 += a[k] * y;
        }
        if (s0 % 5 == 0 && s1 % 5 == 0) out_words[cnt++] = (uint16_t)w;
    }
}

/* Helper: pick a word that kills the most holes (greedy sample) */
static int pick_hole_filler(const State5 *s, int avoid_d1) {
    /* Find a random empty fiber */
    int empty_p[100], empty_f[100], ne = 0;
    for (int p = 0; p < 10 && ne < 100; p++) {
        for (int f = 0; f < 125 && ne < 100; f++) {
            if (s->fcnt[p][f] == 0) {
                empty_p[ne] = p; empty_f[ne] = f; ne++;
            }
        }
    }
    if (ne == 0) {
        int w;
        do { w = rng_int(Q5_N); } while (s->pos[w] >= 0);
        return w;
    }
    int k = rng_int(ne);
    int p = empty_p[k], f = empty_f[k];
    int i_free = pair_i[p], j_free = pair_j[p];
    uint8_t base_w[5];
    int ff = f;
    for (int col = 4; col >= 0; col--) {
        if (col == i_free || col == j_free) continue;
        base_w[col] = (uint8_t)(ff % 5);
        ff /= 5;
    }
    /* Try all 25 completions of (i_free, j_free) and pick best */
    int best_w = -1, best_score = -100000;
    for (int si = 0; si < 5; si++) {
        base_w[i_free] = (uint8_t)si;
        for (int sj = 0; sj < 5; sj++) {
            base_w[j_free] = (uint8_t)sj;
            int w = encode5(base_w);
            if (s->pos[w] >= 0) continue;
            if (avoid_d1 && s->d1_deg[w] > 0) continue;
            int gain = 0;
            for (int q = 0; q < 10; q++) if (s->fcnt[q][fiber_id[w][q]] == 0) gain++;
            int sc = gain * 10 - s->d1_deg[w] * 50 + rng_int(4);
            if (sc > best_score) { best_score = sc; best_w = w; }
        }
    }
    if (best_w < 0) {
        /* Fallback allowing d1 */
        for (int si = 0; si < 5; si++) {
            base_w[i_free] = (uint8_t)si;
            for (int sj = 0; sj < 5; sj++) {
                base_w[j_free] = (uint8_t)sj;
                int w = encode5(base_w);
                if (s->pos[w] >= 0) continue;
                int gain = 0;
                for (int q = 0; q < 10; q++) if (s->fcnt[q][fiber_id[w][q]] == 0) gain++;
                int sc = gain * 10 - s->d1_deg[w] * 50 + rng_int(4);
                if (sc > best_score) { best_score = sc; best_w = w; }
            }
        }
    }
    return (best_w >= 0) ? best_w : rng_int(Q5_N);
}

/* Record Pareto best */
static int best_M[MAX_C + 1][MAX_D + 1];
static uint16_t best_W[MAX_C + 1][MAX_D + 1][MAX_W];
static int best_any_D[MAX_C + 1];
static int best_any_M[MAX_C + 1];

static int cmp_u16(const void *a, const void *b) {
    uint16_t x = *(const uint16_t *)a, y = *(const uint16_t *)b;
    return (x > y) - (x < y);
}

static void record_verified(State5 *s, int c, int M, int D) {
    if (s->holes != 0 || s->d1_pairs != 0) return;
    if (c < 0 || c > MAX_C || D < 0 || D > MAX_D) return;
    if (M > best_M[c][D]) {
        best_M[c][D] = M;
        memcpy(best_W[c][D], s->words, (size_t)s->n * sizeof(uint16_t));
        qsort(best_W[c][D], (size_t)s->n, sizeof(uint16_t), cmp_u16);
        if (D > best_any_D[c]) best_any_D[c] = D;
        if (M > best_any_M[c]) best_any_M[c] = M;
        printf("  [NEW] q=5 c=%2d D=%3d M=%2d (M/c=%.4f) ub=(c+D)/(2c)=%.4f refs=%d\n",
               c, D, M, (double)M/c, (double)(c+D)/(2.0*c), n_ref_oas);
        fflush(stdout);
    }
}

static void maybe_verify_and_record(State5 *s, int c, int M) {
    if (s->holes != 0 || s->d1_pairs != 0) return;
    int max_ov_ub = s5_max_ref_ov(s);
    int D_ub = s->n + 125 - 2 * max_ov_ub;
    /* Check if this state can beat ANY best_M[c][d] for d <= D_ub */
    int could_improve = 0;
    for (int d = c; d <= D_ub && d <= MAX_D; d += 2) {
        if (M > best_M[c][d]) { could_improve = 1; break; }
    }
    if (!could_improve) return;
    /* Only compute exact L1 if it can beat the Pareto front (max_M for D' >= d)! */
    int suffix_max = -1;
    int pareto_ok = 0;
    for (int d = MAX_D; d >= 0; d--) {
        if (best_M[c][d] > suffix_max) suffix_max = best_M[c][d];
        if (d <= D_ub && d >= c && ((d & 1) == (c & 1))) {
            if (M > suffix_max) { pareto_ok = 1; break; }
        }
    }
    if (!pareto_ok && D_ub <= best_any_D[c]) return;
    exact_l1_calls++;
    int D = s5_exact_l1(s, NULL);
    record_verified(s, c, M, D);
}

static void init_s5(State5 *s, int target_n, int mode) {
    s5_clear(s);
    if (mode == 0) {
        /* C_RS + c random d1-free words */
        for (int i = 0; i < 125; i++) s5_add(s, base_oa[i]);
        while (s->n < target_n) {
            int tries = 0, pick = -1;
            while (tries++ < 300) {
                int w = rng_int(Q5_N);
                if (s->pos[w] < 0 && s->d1_deg[w] == 0) { pick = w; break; }
            }
            if (pick < 0) {
                do { pick = rng_int(Q5_N); } while (s->pos[pick] >= 0);
            }
            s5_add(s, pick);
        }
    } else if (mode == 1) {
        /* Star-cluster replacement on C_RS: remove r words, add rays/hole-fillers */
        uint16_t oa[125];
        memcpy(oa, base_oa, sizeof(oa));
        for (int i = 124; i > 0; i--) {
            int j = rng_int(i + 1);
            uint16_t t = oa[i]; oa[i] = oa[j]; oa[j] = t;
        }
        int r_choices[] = {2, 3, 4, 5, 7, 10, 15, 20, 30, 45, 60};
        int r = r_choices[rng_int(11)];
        for (int i = r; i < 125; i++) s5_add(s, oa[i]);
        /* First add some distance-1 rays around removed centers */
        int ray_budget = target_n - s->n;
        int added_rays = 0;
        for (int i = 0; i < r && added_rays < ray_budget && s->n < target_n; i++) {
            int center = oa[i];
            int k_add = 1 + rng_int(4);
            int did = 0;
            for (int t = 0; t < 20 && did < k_add && s->n < target_n; t++) {
                int v = d1_list[center][rng_int(20)];
                if (s->pos[v] < 0 && s->d1_deg[v] == 0) {
                    s5_add(s, v); did++; added_rays++;
                }
            }
        }
        while (s->n < target_n) {
            int w = pick_hole_filler(s, 1);
            s5_add(s, w);
        }
    } else if (mode == 2) {
        /* Non-zero shift/twist on a slice of C_RS */
        int twist_col = rng_int(5);
        int shift = 1 + rng_int(4);
        int slice_col = (twist_col + 1 + rng_int(4)) % 5;
        int n_slices = 1 + rng_int(3);
        int cut = n_slices;
        for (int i = 0; i < 125; i++) {
            int w = base_oa[i];
            uint8_t c[5];
            memcpy(c, word_coord[w], 5);
            if (c[slice_col] < cut) {
                c[twist_col] = (uint8_t)((c[twist_col] + shift) % 5);
                w = encode5(c);
            }
            if (s->pos[w] < 0) s5_add(s, w);
        }
        while (s->n < target_n) s5_add(s, pick_hole_filler(s, 1));
    } else if (mode == 3) {
        /* Splice of two distinct OAs: pick k words from base_oa, rest from random OA or filler */
        uint16_t oa2[125];
        gen_random_oa5(oa2);
        int split_col = rng_int(5);
        int cut = 1 + rng_int(4);
        for (int i = 0; i < 125; i++) {
            int w = base_oa[i];
            if (word_coord[w][split_col] < cut && s->pos[w] < 0) s5_add(s, w);
        }
        for (int i = 0; i < 125 && s->n < target_n; i++) {
            int w = oa2[i];
            if (word_coord[w][split_col] >= cut && s->pos[w] < 0 && s->d1_deg[w] == 0) s5_add(s, w);
        }
        while (s->n < target_n) s5_add(s, pick_hole_filler(s, 1));
    } else {
        /* Pure Korang-like partial glue: fix first 2 coords == 0 -> replace with 1 or 2 shifted copies */
        uint8_t c[5];
        int k1 = rng_int(5), k2 = (k1 + 1 + rng_int(4)) % 5;
        int k3 = (k2 + 1 + rng_int(4)) % 5;
        while (k3 == k1) k3 = (k3 + 1) % 5;
        for (int i = 0; i < 125; i++) {
            int w = base_oa[i];
            memcpy(c, word_coord[w], 5);
            if (c[k1] == 0 && c[k2] == 0) {
                uint8_t b[5];
                memcpy(b, c, 5); b[k1] = 1;
                int bw = encode5(b);
                if (s->pos[bw] < 0 && s->n < target_n) s5_add(s, bw);
                memcpy(b, c, 5); b[k2] = 1;
                bw = encode5(b);
                if (s->pos[bw] < 0 && s->n < target_n) s5_add(s, bw);
                memcpy(b, c, 5); b[k3] = (uint8_t)((c[k3] + 1) % 5);
                bw = encode5(b);
                if (s->pos[bw] < 0 && s->n < target_n) s5_add(s, bw);
            } else {
                s5_add(s, w);
            }
        }
        while (s->n < target_n) s5_add(s, pick_hole_filler(s, 1));
        while (s->n > target_n) {
            s5_remove(s, s->words[rng_int(s->n)]);
        }
    }
}

static void save_witnesses_q5(int c, const char *outdir) {
    int n = 125 + c;
    int suffix_max = -1;
    int keep[MAX_D + 1];
    memset(keep, 0, sizeof(keep));
    for (int d = MAX_D; d >= 0; d--) {
        if (best_M[c][d] > suffix_max) {
            suffix_max = best_M[c][d];
            keep[d] = 1;
        }
    }
    for (int d = 0; d <= MAX_D; d++) {
        if (best_M[c][d] >= 0 && keep[d]) {
            char path[512];
            snprintf(path, sizeof(path), "%s/q5_c%02d_D%03d_M%02d.txt", outdir, c, d, best_M[c][d]);
            FILE *fp = fopen(path, "w");
            if (!fp) { perror("fopen"); exit(1); }
            for (int i = 0; i < n; i++) {
                const uint8_t *w = word_coord[best_W[c][d][i]];
                fprintf(fp, "%d %d %d %d %d\n", w[0], w[1], w[2], w[3], w[4]);
            }
            fclose(fp);
        }
    }
}

int main(int argc, char **argv) {
    int c_min = (argc > 1) ? atoi(argv[1]) : 5;
    int c_max = (argc > 2) ? atoi(argv[2]) : 20;
    double secs_per_c = (argc > 3) ? atof(argv[3]) : 10.0;
    uint64_t seed = (argc > 4) ? strtoull(argv[4], NULL, 10) : 20261225ULL;
    const char *outdir = (argc > 5) ? argv[5] : "witnesses";
    int d_mode = (argc > 6) ? atoi(argv[6]) : 0;

    rng_state = seed ? seed : 1ULL;
    precompute_q5();
    ref_clear_and_add_base();
    memset(best_M, -1, sizeof(best_M));
    memset(best_any_D, -1, sizeof(best_any_D));
    memset(best_any_M, -1, sizeof(best_any_M));

    double t_start = now_sec();

    for (int c = c_min; c <= c_max; c++) {
        int n = 125 + c;
        double tc0 = now_sec();
        int64_t total_steps = 0;
        int64_t valid_hits = 0;
        int run = 0;

        /* Keep base OA in ref pool; reset extras per c to keep O(1) tracking fast */
        ref_clear_and_add_base();

        while (now_sec() - tc0 < secs_per_c) {
            State5 s;
            int mode = run % 5;
            if (d_mode == 1 && (run % 2 == 0)) mode = 1 + (run % 3); /* focus far-from-OA starts */
            init_s5(&s, n, mode);

            /* Choose weights */
            int sched = run % 10;
            double w_M = 1.0, w_D = 0.0;
            int D_req = 0;
            if (d_mode == 1) {
                w_M = 0.3 + 0.1 * (sched % 5);
                w_D = 0.8;
            } else {
                if (sched == 0) { w_M = 1.0; w_D = 0.0; }
                else if (sched == 1) { w_M = 1.0; w_D = 0.10; }
                else if (sched == 2) { w_M = 1.0; w_D = 0.25; }
                else if (sched == 3) { w_M = 1.0; w_D = 0.50; }
                else if (sched == 4) { w_M = 1.0; w_D = 1.0; }
                else if (sched == 5) { w_M = 0.2; w_D = 1.0; }
                else {
                    w_M = 1.0; w_D = 0.05;
                    int lo = c + 4;
                    int hi = (best_any_D[c] > lo) ? best_any_D[c] + 10 : c + 60;
                    D_req = lo + rng_int(hi - lo + 1);
                    if ((D_req & 1) != (c & 1)) D_req++;
                }
            }

            /* Fast proxy during SA: edges2 is O(1); compute exact Blossom when holes<=2 && d1<=1
               or every 16 steps when close to valid! */
            int cur_D_ub = n + 125 - 2 * s5_max_ref_ov(&s);
            int cur_M = (s.holes <= 2 && s.d1_pairs <= 1) ? s5_matching(&s) : (s.edges2 / 8);
            if (s.holes == 0 && s.d1_pairs == 0) {
                valid_hits++;
                maybe_verify_and_record(&s, c, cur_M);
            }

            int steps = 12000;
            double T0 = 4.0, T1 = 0.15;
            double cur_obj = 0.0;

            for (int step = 0; step < steps; step++) {
                double frac = (double)step / steps;
                double temp = T0 * pow(T1 / T0, frac);
                double w_h = 6.0 + 18.0 * frac;
                double w_d1 = 10.0 + 25.0 * frac;
                double w_req = 1.0 + 2.0 * frac;

                if (step == 0 || (step & 255) == 0) {
                    cur_D_ub = n + 125 - 2 * s5_max_ref_ov(&s);
                    cur_obj = w_M * cur_M + w_D * cur_D_ub
                            - w_h * s.holes - w_d1 * s.d1_pairs
                            - (cur_D_ub < D_req ? w_req * (D_req - cur_D_ub) : 0.0);
                }

                /* Choose removal word: 50% random, 50% word causing d1 conflict or redundant (0 private fibers) */
                int r1 = -1;
                if (s.d1_pairs > 0 && rng_d() < 0.7) {
                    for (int t = 0; t < 10; t++) {
                        int cand = s.words[rng_int(n)];
                        if (s.d1_deg[cand] > 0) { r1 = cand; break; }
                    }
                }
                if (r1 < 0 && rng_d() < 0.5) {
                    /* Pick a word with lowest private-fiber count among 6 samples */
                    int best_r = s.words[rng_int(n)], best_priv = 11;
                    for (int t = 0; t < 6; t++) {
                        int cand = s.words[rng_int(n)];
                        int priv = 0;
                        for (int p = 0; p < 10; p++) if (s.fcnt[p][fiber_id[cand][p]] == 1) priv++;
                        if (priv < best_priv) { best_priv = priv; best_r = cand; }
                    }
                    r1 = best_r;
                }
                if (r1 < 0) r1 = s.words[rng_int(n)];

                int old_holes = s.holes, old_d1 = s.d1_pairs, old_edges2 = s.edges2;
                s5_remove(&s, r1);

                /* Choose addition word: if holes exist, 75% hole-filler, else random d1-free */
                int a1 = -1;
                if (s.holes > 0 && rng_d() < 0.75) {
                    a1 = pick_hole_filler(&s, 1);
                } else {
                    for (int t = 0; t < 25; t++) {
                        int cand = rng_int(Q5_N);
                        if (s.pos[cand] < 0 && s.d1_deg[cand] == 0) { a1 = cand; break; }
                    }
                    if (a1 < 0) {
                        do { a1 = rng_int(Q5_N); } while (s.pos[a1] >= 0);
                    }
                }
                s5_add(&s, a1);

                /* Early reject on massive penalty jump */
                double dpen = w_h * (s.holes - old_holes) + w_d1 * (s.d1_pairs - old_d1);
                if (dpen > 40.0 && rng_d() > 0.005) {
                    s5_remove(&s, a1);
                    s5_add(&s, r1);
                    total_steps++;
                    continue;
                }

                int new_D_ub = n + 125 - 2 * s5_max_ref_ov(&s);
                int new_M;
                if (s.holes == 0 && s.d1_pairs == 0) {
                    new_M = s5_matching(&s);
                    valid_hits++;
                    maybe_verify_and_record(&s, c, new_M);
                } else if (s.holes <= 2 && s.d1_pairs <= 1 && (step & 3) == 0) {
                    new_M = s5_matching(&s);
                } else {
                    /* Fast monotone proxy tied to old cur_M */
                    new_M = cur_M + (s.edges2 - old_edges2) / 12;
                    if (new_M < 0) new_M = 0;
                    if (new_M > n / 2) new_M = n / 2;
                }

                double new_obj = w_M * new_M + w_D * new_D_ub
                               - w_h * s.holes - w_d1 * s.d1_pairs
                               - (new_D_ub < D_req ? w_req * (D_req - new_D_ub) : 0.0);
                double delta = new_obj - cur_obj;
                if (delta >= 0.0 || rng_d() < exp(delta / temp)) {
                    cur_M = new_M;
                    cur_D_ub = new_D_ub;
                    cur_obj = new_obj;
                } else {
                    s5_remove(&s, a1);
                    s5_add(&s, r1);
                }
                total_steps++;
            }
            run++;
        }

        double dt = now_sec() - tc0;
        printf("=== q=5 c=%d (|T|=%d) runs=%d steps=%lld valid=%lld l1=%lld refs=%d time=%.2fs (%.0f steps/s) max_M=%d (M/c=%.4f) max_D=%d ===\n",
               c, n, run, (long long)total_steps, (long long)valid_hits, (long long)exact_l1_calls, n_ref_oas, dt, total_steps / dt,
               best_any_M[c], (double)best_any_M[c] / c, best_any_D[c]);
        exact_l1_calls = 0;
        printf("  D   | max_M | M/c     | ub=(c+D)/(2c) | Pareto?\n");
        int suffix_max = -1;
        int is_pareto[MAX_D + 1];
        memset(is_pareto, 0, sizeof(is_pareto));
        for (int d = MAX_D; d >= 0; d--) {
            if (best_M[c][d] > suffix_max) { suffix_max = best_M[c][d]; is_pareto[d] = 1; }
        }
        for (int d = 0; d <= MAX_D; d++) {
            if (best_M[c][d] >= 0) {
                printf("  %3d | %5d | %.5f | %.5f       | %s\n",
                       d, best_M[c][d], (double)best_M[c][d] / c,
                       (double)(c + d) / (2.0 * c), is_pareto[d] ? "*" : "");
            }
        }
        fflush(stdout);
        save_witnesses_q5(c, outdir);
    }

    printf("\nTOTAL_TIME=%.2fs\n", now_sec() - t_start);
    return 0;
}
