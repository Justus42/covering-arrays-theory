/*
 * Multi-strategy Simulated Annealing / Local Search for q = 4
 * geradeneinfache blockierende Schichten T in [4]^4, |T| = 16 + c.
 *
 * Uses EXACT Edmonds' Blossom matching M(T) = nu(G_2(T))
 * and EXACT L1-distance D(T) = min_{C_0} |T △ C_0| over all 6,912 OA(16; 2, 4, 4).
 *
 * Tracks the full Pareto front: for each c in [c_min, c_max] and each D,
 * stores the valid layer with maximum exact M(T).
 *
 * Compile: gcc -O3 -Wall -Wextra search_q4.c -lm -o search_q4
 * Usage:   ./search_q4 <c_min> <c_max> <seconds_per_c> <seed> <outdir>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include "blossom.h"
#include "l1_exact.h"

#define Q4_N 256
#define Q4_Q 16
#define MAX_C 24
#define MAX_D 80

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

/* Precomputed Hamming distances and fiber IDs for [4]^4 */
static uint8_t dist4[Q4_N][Q4_N];
static uint8_t d1_list[Q4_N][12]; /* 4 * 3 = 12 distance-1 neighbors */
static uint8_t d2_list[Q4_N][54]; /* C(4,2) * 9 = 54 distance-2 neighbors */
static uint8_t fiber_id[Q4_N][6]; /* 6 projections -> 0..15 */
static uint8_t pair_i[6] = {0, 0, 0, 1, 1, 2};
static uint8_t pair_j[6] = {1, 2, 3, 2, 3, 3};

static void precompute_q4(void) {
    uint8_t words[Q4_N][4];
    for (int w = 0; w < Q4_N; w++) {
        words[w][0] = (uint8_t)((w >> 6) & 3);
        words[w][1] = (uint8_t)((w >> 4) & 3);
        words[w][2] = (uint8_t)((w >> 2) & 3);
        words[w][3] = (uint8_t)(w & 3);
        for (int p = 0; p < 6; p++) {
            int idx = 0;
            for (int k = 0; k < 4; k++) {
                if (k == pair_i[p] || k == pair_j[p]) continue;
                idx = (idx << 2) | words[w][k];
            }
            fiber_id[w][p] = (uint8_t)idx;
        }
    }
    for (int a = 0; a < Q4_N; a++) {
        int c1 = 0, c2 = 0;
        for (int b = 0; b < Q4_N; b++) {
            int d = (words[a][0]!=words[b][0]) + (words[a][1]!=words[b][1])
                  + (words[a][2]!=words[b][2]) + (words[a][3]!=words[b][3]);
            dist4[a][b] = (uint8_t)d;
            if (d == 1) d1_list[a][c1++] = (uint8_t)b;
            else if (d == 2) d2_list[a][c2++] = (uint8_t)b;
        }
    }
    l1_q4_init();
}

typedef struct {
    int n;
    uint8_t words[64];
    int pos[Q4_N];          /* -1 if absent, else index in words[] */
    uint64_t mask[4];
    uint8_t fcnt[6][16];
    int holes;
    int d1_pairs;
    int edges2;
    uint8_t d1_deg[Q4_N];   /* number of current words at dist 1 from each w */
} State4;

static void state_clear(State4 *s) {
    s->n = 0;
    for (int i = 0; i < Q4_N; i++) { s->pos[i] = -1; s->d1_deg[i] = 0; }
    memset(s->mask, 0, sizeof(s->mask));
    memset(s->fcnt, 0, sizeof(s->fcnt));
    s->holes = 6 * 16;
    s->d1_pairs = 0;
    s->edges2 = 0;
}

static void state_add(State4 *s, int w) {
    s->pos[w] = s->n;
    s->words[s->n++] = (uint8_t)w;
    s->mask[w >> 6] |= (1ULL << (w & 63));
    for (int p = 0; p < 6; p++) {
        int f = fiber_id[w][p];
        if (s->fcnt[p][f] == 0) s->holes--;
        s->fcnt[p][f]++;
    }
    s->d1_pairs += s->d1_deg[w];
    for (int k = 0; k < 12; k++) s->d1_deg[d1_list[w][k]]++;
    for (int k = 0; k < 54; k++) {
        if (s->pos[d2_list[w][k]] >= 0) s->edges2++;
    }
}

static void state_remove(State4 *s, int w) {
    int idx = s->pos[w];
    int last = s->words[--s->n];
    s->words[idx] = (uint8_t)last;
    s->pos[last] = idx;
    s->pos[w] = -1;
    s->mask[w >> 6] &= ~(1ULL << (w & 63));
    for (int p = 0; p < 6; p++) {
        int f = fiber_id[w][p];
        s->fcnt[p][f]--;
        if (s->fcnt[p][f] == 0) s->holes++;
    }
    for (int k = 0; k < 12; k++) s->d1_deg[d1_list[w][k]]--;
    s->d1_pairs -= s->d1_deg[w];
    for (int k = 0; k < 54; k++) {
        if (s->pos[d2_list[w][k]] >= 0) s->edges2--;
    }
}

static int state_matching(const State4 *s) {
    uint8_t adj_deg[BL_MAXN];
    uint8_t adj[BL_MAXN][BL_MAXN];
    int n = s->n;
    for (int i = 0; i < n; i++) adj_deg[i] = 0;
    for (int i = 0; i < n; i++) {
        int wi = s->words[i];
        for (int j = i + 1; j < n; j++) {
            if (dist4[wi][s->words[j]] == 2) {
                adj[i][adj_deg[i]++] = (uint8_t)j;
                adj[j][adj_deg[j]++] = (uint8_t)i;
            }
        }
    }
    return blossom_max_matching(n, adj_deg, adj, NULL);
}

static int best_M[MAX_C + 1][MAX_D + 1];
static uint8_t best_W[MAX_C + 1][MAX_D + 1][64];
static int best_any_D[MAX_C + 1];
static int best_any_M[MAX_C + 1];

static void record_state(const State4 *s, int c, int M, int D) {
    if (s->holes != 0 || s->d1_pairs != 0) return;
    if (c < 0 || c > MAX_C || D < 0 || D > MAX_D) return;
    if (M > best_M[c][D]) {
        best_M[c][D] = M;
        memcpy(best_W[c][D], s->words, (size_t)s->n);
    }
    if (D > best_any_D[c]) best_any_D[c] = D;
    if (M > best_any_M[c]) best_any_M[c] = M;
}

static void init_state(State4 *s, int target_n, int mode) {
    state_clear(s);
    if (mode == 0) {
        /* Start from a random OA(16;2,4,4) + random extra words (avoiding d1 if possible) */
        int oi = rng_int(6912);
        for (int i = 0; i < 16; i++) state_add(s, l1_q4_words[oi][i]);
        while (s->n < target_n) {
            int tries = 0, pick = -1;
            while (tries++ < 200) {
                int w = rng_int(Q4_N);
                if (s->pos[w] < 0 && s->d1_deg[w] == 0) { pick = w; break; }
            }
            if (pick < 0) {
                do { pick = rng_int(Q4_N); } while (s->pos[pick] >= 0);
            }
            state_add(s, pick);
        }
    } else if (mode == 1) {
        /* Start from random d1-free set of size target_n */
        while (s->n < target_n) {
            int tries = 0, pick = -1;
            while (tries++ < 200) {
                int w = rng_int(Q4_N);
                if (s->pos[w] < 0 && s->d1_deg[w] == 0) { pick = w; break; }
            }
            if (pick < 0) {
                do { pick = rng_int(Q4_N); } while (s->pos[pick] >= 0);
            }
            state_add(s, pick);
        }
    } else if (mode == 3) {
        /* Midpoint of two OAs C0 and C1 = swap(col: a<->b)(C0) */
        int oi = rng_int(6912);
        int col = rng_int(4);
        int shift = 6 - 2 * col;
        int a = rng_int(4), b = (a + 1 + rng_int(3)) % 4;
        uint8_t oa0[16], oa1[16];
        memcpy(oa0, l1_q4_words[oi], 16);
        for (int i = 0; i < 16; i++) {
            int w = oa0[i], v = (w >> shift) & 3;
            if (v == a) w ^= ((a ^ b) << shift);
            else if (v == b) w ^= ((a ^ b) << shift);
            oa1[i] = (uint8_t)w;
        }
        /* Keep common words, then randomly add d1-free words from oa0 and oa1 */
        for (int i = 0; i < 16; i++) {
            int w = oa0[i], v = (w >> shift) & 3;
            if (v != a && v != b) state_add(s, w);
        }
        int p0[16], n0 = 0, p1[16], n1 = 0;
        for (int i = 0; i < 16; i++) {
            int v = (oa0[i] >> shift) & 3;
            if (v == a || v == b) p0[n0++] = oa0[i];
            int v1 = (oa1[i] >> shift) & 3;
            if (v1 == a || v1 == b) p1[n1++] = oa1[i];
        }
        for (int i = n0 - 1; i > 0; i--) { int j = rng_int(i+1); int t = p0[i]; p0[i] = p0[j]; p0[j] = t; }
        for (int i = n1 - 1; i > 0; i--) { int j = rng_int(i+1); int t = p1[i]; p1[i] = p1[j]; p1[j] = t; }
        int i0 = 0, i1 = 0;
        while (s->n < 16 && (i0 < n0 || i1 < n1)) {
            if (rng_d() < 0.5 && i0 < n0) {
                int w = p0[i0++];
                if (s->pos[w] < 0 && s->d1_deg[w] == 0) state_add(s, w);
            } else if (i1 < n1) {
                int w = p1[i1++];
                if (s->pos[w] < 0 && s->d1_deg[w] == 0) state_add(s, w);
            } else {
                int w = p0[i0++];
                if (s->pos[w] < 0 && s->d1_deg[w] == 0) state_add(s, w);
            }
        }
        while (s->n < target_n) {
            int tries = 0, pick = -1;
            while (tries++ < 200) {
                int w = rng_int(Q4_N);
                if (s->pos[w] < 0 && s->d1_deg[w] == 0) { pick = w; break; }
            }
            if (pick < 0) do { pick = rng_int(Q4_N); } while (s->pos[pick] >= 0);
            state_add(s, pick);
        }
    } else {
        /* Star-perturbed OA: remove r words from random OA, add their rays, fill rest */
        int oi = rng_int(6912);
        uint8_t oa[16];
        memcpy(oa, l1_q4_words[oi], 16);
        /* Shuffle oa */
        for (int i = 15; i > 0; i--) {
            int j = rng_int(i + 1);
            uint8_t t = oa[i]; oa[i] = oa[j]; oa[j] = t;
        }
        int r = 1 + rng_int(8);
        for (int i = r; i < 16; i++) state_add(s, oa[i]);
        for (int i = 0; i < r && s->n < target_n; i++) {
            int center = oa[i];
            /* Pick up to 3 distance-1 neighbors of center that have d1_deg==0 */
            for (int k = 0; k < 12 && s->n < target_n; k++) {
                int v = d1_list[center][k];
                if (s->pos[v] < 0 && s->d1_deg[v] == 0) {
                    /* Avoid adding two on same axis of center */
                    int diff_pos = 0;
                    for (int ax = 0; ax < 4; ax++) {
                        if (((center >> (6 - 2*ax)) & 3) != ((v >> (6 - 2*ax)) & 3)) diff_pos = ax;
                    }
                    (void)diff_pos;
                    if (rng_d() < 0.6) state_add(s, v);
                }
            }
        }
        while (s->n < target_n) {
            int tries = 0, pick = -1;
            while (tries++ < 200) {
                int w = rng_int(Q4_N);
                if (s->pos[w] < 0 && s->d1_deg[w] == 0) { pick = w; break; }
            }
            if (pick < 0) {
                do { pick = rng_int(Q4_N); } while (s->pos[pick] >= 0);
            }
            state_add(s, pick);
        }
    }
}

static void save_witnesses(int c, const char *outdir) {
    /* Save Pareto-undominated (D, M) witnesses for this c */
    int n = 16 + c;
    /* Find Pareto front: largest M for D' >= D */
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
            snprintf(path, sizeof(path), "%s/q4_c%02d_D%02d_M%02d.txt", outdir, c, d, best_M[c][d]);
            FILE *fp = fopen(path, "w");
            if (!fp) { perror("fopen"); exit(1); }
            /* Sort words for canonical output */
            uint8_t sorted[64];
            memcpy(sorted, best_W[c][d], (size_t)n);
            for (int i = 0; i < n; i++)
                for (int j = i + 1; j < n; j++)
                    if (sorted[j] < sorted[i]) { uint8_t t = sorted[i]; sorted[i] = sorted[j]; sorted[j] = t; }
            for (int i = 0; i < n; i++) {
                int w = sorted[i];
                fprintf(fp, "%d %d %d %d\n", (w>>6)&3, (w>>4)&3, (w>>2)&3, w&3);
            }
            fclose(fp);
        }
    }
}

int main(int argc, char **argv) {
    int c_min = (argc > 1) ? atoi(argv[1]) : 2;
    int c_max = (argc > 2) ? atoi(argv[2]) : 16;
    double secs_per_c = (argc > 3) ? atof(argv[3]) : 5.0;
    uint64_t seed = (argc > 4) ? strtoull(argv[4], NULL, 10) : 20261225ULL;
    const char *outdir = (argc > 5) ? argv[5] : "witnesses";

    rng_state = seed ? seed : 1ULL;
    precompute_q4();
    memset(best_M, -1, sizeof(best_M));
    memset(best_any_D, -1, sizeof(best_any_D));
    memset(best_any_M, -1, sizeof(best_any_M));

    double t_start = now_sec();

    for (int c = c_min; c <= c_max; c++) {
        int n = 16 + c;
        double tc0 = now_sec();
        int64_t total_steps = 0;
        int64_t valid_evals = 0;
        int run = 0;

        /* Diverse weight schedules to cover the full (D, M) Pareto front */
        while (now_sec() - tc0 < secs_per_c) {
            State4 s;
            int mode = run % 4;
            init_state(&s, n, mode);

            /* Choose target profile for this restart:
               - some runs maximize M freely
               - some runs maximize M + alpha * D (sweeping alpha)
               - some runs maximize D strongly (to push max feasible D!)
               - some runs enforce a hard minimum D_target! */
            int sched = run % 12;
            double w_M = 1.0, w_D = 0.0;
            int D_req = 0;
            if (sched == 0) { w_M = 1.0; w_D = 0.0; }
            else if (sched == 1) { w_M = 1.0; w_D = 0.15; }
            else if (sched == 2) { w_M = 1.0; w_D = 0.35; }
            else if (sched == 3) { w_M = 1.0; w_D = 0.70; }
            else if (sched == 4) { w_M = 1.0; w_D = 1.20; }
            else if (sched == 5) { w_M = 0.2; w_D = 2.00; }
            else if (sched == 6) { w_M = 0.0; w_D = 3.00; }
            else {
                w_M = 1.0; w_D = 0.10;
                int lo = c + 2;
                int hi = (best_any_D[c] > lo) ? best_any_D[c] + 8 : c + 28;
                D_req = lo + rng_int(hi - lo + 1);
                if ((D_req & 1) != (c & 1)) D_req++;
            }

            double w_h = 8.0, w_d1 = 10.0;
            int cur_M = state_matching(&s);
            int cur_D = l1_dist_q4(s.mask, n, NULL);
            if (s.holes == 0 && s.d1_pairs == 0) {
                record_state(&s, c, cur_M, cur_D);
                valid_evals++;
            }
            double cur_obj = w_M * cur_M + w_D * cur_D
                           - w_h * s.holes - w_d1 * s.d1_pairs
                           - (cur_D < D_req ? 1.5 * (D_req - cur_D) : 0.0);

            int steps_per_run = 4000;
            double T0 = 1.8, T1 = 0.04;
            for (int step = 0; step < steps_per_run; step++) {
                double frac = (double)step / steps_per_run;
                double temp = T0 * pow(T1 / T0, frac);
                /* Ramp penalty upward */
                double pen_mult = 0.6 + 1.4 * frac;
                if (step == 0 || (step & 255) == 0) {
                    cur_obj = w_M * cur_M + w_D * cur_D
                            - (w_h * pen_mult) * s.holes - (w_d1 * pen_mult) * s.d1_pairs
                            - (cur_D < D_req ? (1.5 * pen_mult) * (D_req - cur_D) : 0.0);
                }

                /* Choose 1-swap (80%) or 2-swap (20%) */
                int is_2swap = (rng_d() < 0.20);
                int r1 = s.words[rng_int(n)];
                int a1;
                do { a1 = rng_int(Q4_N); } while (s.pos[a1] >= 0);

                int r2 = -1, a2 = -1;
                int old_holes = s.holes, old_d1 = s.d1_pairs;

                state_remove(&s, r1);
                state_add(&s, a1);
                if (is_2swap) {
                    r2 = s.words[rng_int(n)];
                    do { a2 = rng_int(Q4_N); } while (s.pos[a2] >= 0);
                    state_remove(&s, r2);
                    state_add(&s, a2);
                }

                /* Fast reject if penalty explodes too badly */
                double pen_diff = (w_h * pen_mult) * (s.holes - old_holes)
                                + (w_d1 * pen_mult) * (s.d1_pairs - old_d1);
                if (pen_diff > 18.0 && rng_d() > 0.01) {
                    if (is_2swap) { state_remove(&s, a2); state_add(&s, r2); }
                    state_remove(&s, a1); state_add(&s, r1);
                    total_steps++;
                    continue;
                }

                int new_M = (s.holes <= 2 && s.d1_pairs <= 1) ? state_matching(&s) : state_matching(&s);
                int new_D = l1_dist_q4(s.mask, n, NULL);
                if (s.holes == 0 && s.d1_pairs == 0) {
                    record_state(&s, c, new_M, new_D);
                    valid_evals++;
                }

                double new_obj = w_M * new_M + w_D * new_D
                               - (w_h * pen_mult) * s.holes - (w_d1 * pen_mult) * s.d1_pairs
                               - (new_D < D_req ? (1.5 * pen_mult) * (D_req - new_D) : 0.0);
                double delta = new_obj - cur_obj;
                if (delta >= 0.0 || rng_d() < exp(delta / temp)) {
                    cur_M = new_M;
                    cur_D = new_D;
                    cur_obj = new_obj;
                } else {
                    if (is_2swap) { state_remove(&s, a2); state_add(&s, r2); }
                    state_remove(&s, a1); state_add(&s, r1);
                }
                total_steps++;
            }
            run++;
        }

        double dt = now_sec() - tc0;
        printf("=== q=4 c=%d (|T|=%d) runs=%d steps=%lld valid=%lld time=%.2fs (%.0f steps/s) max_M=%d (M/c=%.4f) max_D=%d ===\n",
               c, n, run, (long long)total_steps, (long long)valid_evals, dt, total_steps / dt,
               best_any_M[c], (double)best_any_M[c] / c, best_any_D[c]);
        printf("  D  | max_M | M/c     | ub=(c+D)/(2c) | Pareto?\n");
        int suffix_max = -1;
        int is_pareto[MAX_D + 1];
        memset(is_pareto, 0, sizeof(is_pareto));
        for (int d = MAX_D; d >= 0; d--) {
            if (best_M[c][d] > suffix_max) { suffix_max = best_M[c][d]; is_pareto[d] = 1; }
        }
        for (int d = 0; d <= MAX_D; d++) {
            if (best_M[c][d] >= 0) {
                printf("  %2d | %5d | %.5f | %.5f       | %s\n",
                       d, best_M[c][d], (double)best_M[c][d] / c,
                       (double)(c + d) / (2.0 * c), is_pareto[d] ? "*" : "");
            }
        }
        fflush(stdout);
        save_witnesses(c, outdir);
    }

    printf("\nTOTAL_TIME=%.2fs\n", now_sec() - t_start);
    return 0;
}
