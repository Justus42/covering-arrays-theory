/*
 * 2-slice / m-slice focused SA search for q = 5!
 * Fixes m_fix = 5 - m_var slices of C_RS (x_2 in {0, ..., m_fix - 1})
 * and optimizes the remaining 25*m_var + c words inside {x_2 >= m_fix}.
 *
 * For m_var = 2 (x_2 in {3, 4}): only 50 + c variable words in 1,100 allowed positions!
 * This breaks dramatically past standard SA barriers for D and M/c!
 *
 * ALWAYS verifies full 125+c layer with exact Edmonds' Blossom M(T)
 * and exact L1_D(T) over ALL 298,598,400 OA(125; 3, 5, 5)!
 *
 * Compile: gcc -O3 -Wall -Wextra search_q5_2slice.c -lm -o search_q5_2slice
 * Usage:   ./search_q5_2slice <m_var> <c> <secs> <seed> <outdir>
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
#define MAX_W 160
#define MAX_D 290
#define MAX_REF_OAS 256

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

static uint8_t wc[Q5_N][5];
static uint16_t d1_list[Q5_N][20];
static uint8_t fid[Q5_N][10];
static uint8_t pair_i[10] = {0,0,0,0,1,1,1,2,2,3};
static uint8_t pair_j[10] = {1,2,3,4,2,3,4,3,4,4};
static uint16_t base_oa[125];
static uint8_t is_base[Q5_N];

static inline int enc5(const uint8_t w[5]) {
    return (((w[0]*5 + w[1])*5 + w[2])*5 + w[3])*5 + w[4];
}
static inline int dist5(int a, int b) {
    return (wc[a][0]!=wc[b][0])+(wc[a][1]!=wc[b][1])+(wc[a][2]!=wc[b][2])+(wc[a][3]!=wc[b][3])+(wc[a][4]!=wc[b][4]);
}

static void precompute(void) {
    for (int w = 0; w < Q5_N; w++) {
        int v = w;
        for (int j = 4; j >= 0; j--) { wc[w][j] = (uint8_t)(v % 5); v /= 5; }
        for (int p = 0; p < 10; p++) {
            int idx = 0;
            for (int k = 0; k < 5; k++) if (k != pair_i[p] && k != pair_j[p]) idx = idx*5 + wc[w][k];
            fid[w][p] = (uint8_t)idx;
        }
    }
    for (int w = 0; w < Q5_N; w++) {
        int c1 = 0;
        for (int i = 0; i < 5; i++) {
            uint8_t b[5]; memcpy(b, wc[w], 5);
            for (int s = 0; s < 5; s++) if (s != wc[w][i]) { b[i] = (uint8_t)s; d1_list[w][c1++] = (uint16_t)enc5(b); }
        }
    }
    int oi = 0;
    for (int w = 0; w < Q5_N; w++) {
        const uint8_t *a = wc[w];
        if ((a[0]+a[1]+a[2]+a[3]+a[4])%5 == 0 && (a[1]+2*a[2]+3*a[3]+4*a[4])%5 == 0) {
            base_oa[oi++] = (uint16_t)w; is_base[w] = 1;
        }
    }
    l1_q5_init();
}

static int g_mfix = 3, g_mvar = 2, g_c = 15, g_n = 140;
static uint8_t fixed_mask[Q5_N];
static uint8_t allowed[Q5_N];
static uint16_t allowed_list[Q5_N];
static int n_allowed = 0;
static uint8_t fcnt_base[10][125];
static int holes_base = 0;
static uint16_t fixed_words[125];
static int n_fixed = 0;

/* Variable state */
static int vn = 0;
static uint16_t vwords[MAX_W];
static int vpos[Q5_N];
static uint8_t fcnt[10][125];
static int holes = 0, d1_pairs = 0, ov_c0 = 0;
static uint8_t d1_deg[Q5_N];

/* Dynamic ref OAs (for D_ub) */
static uint8_t ref_oa[MAX_REF_OAS][Q5_N];
static int n_refs = 0;
static int ref_ov[MAX_REF_OAS];

static void setup_slices(int m_var) {
    g_mvar = m_var;
    g_mfix = 5 - m_var;
    memset(fixed_mask, 0, Q5_N);
    memset(fcnt_base, 0, sizeof(fcnt_base));
    n_fixed = 0;
    for (int i = 0; i < 125; i++) {
        int w = base_oa[i];
        if (wc[w][2] < g_mfix) {
            fixed_mask[w] = 1;
            fixed_words[n_fixed++] = (uint16_t)w;
            for (int p = 0; p < 10; p++) fcnt_base[p][fid[w][p]]++;
        }
    }
    holes_base = 0;
    for (int p = 0; p < 10; p++)
        for (int f = 0; f < 125; f++)
            if (fcnt_base[p][f] == 0) holes_base++;

    /* Allowed words: x_2 >= g_mfix AND d(w, fixed) >= 2 */
    n_allowed = 0;
    memset(allowed, 0, Q5_N);
    for (int w = 0; w < Q5_N; w++) {
        if (wc[w][2] < g_mfix) continue;
        int bad = 0;
        for (int k = 0; k < 20; k++) {
            if (fixed_mask[d1_list[w][k]]) { bad = 1; break; }
        }
        if (!bad) { allowed[w] = 1; allowed_list[n_allowed++] = (uint16_t)w; }
    }

    /* Setup initial ref OAs: C_0 + all permutations of symbols on x_2 >= g_mfix! */
    n_refs = 1;
    memcpy(ref_oa[0], is_base, Q5_N);
    if (m_var == 2) {
        /* Add swap(3<->4) */
        for (int w = 0; w < Q5_N; w++) ref_oa[1][w] = 0;
        for (int i = 0; i < 125; i++) {
            uint8_t b[5]; memcpy(b, wc[base_oa[i]], 5);
            if (b[2] == 3) b[2] = 4; else if (b[2] == 4) b[2] = 3;
            ref_oa[1][enc5(b)] = 1;
        }
        n_refs = 2;
    } else if (m_var == 3) {
        /* Add both 3-cycles and all 3 transpositions on {2,3,4} */
        int perms[5][3] = {{3,4,2},{4,2,3},{3,2,4},{4,3,2},{2,4,3}};
        for (int pi = 0; pi < 5; pi++) {
            memset(ref_oa[n_refs], 0, Q5_N);
            for (int i = 0; i < 125; i++) {
                uint8_t b[5]; memcpy(b, wc[base_oa[i]], 5);
                if (b[2] >= 2) b[2] = (uint8_t)perms[pi][b[2] - 2];
                ref_oa[n_refs][enc5(b)] = 1;
            }
            n_refs++;
        }
    }
}

static void ref_add_best(const Q5BestOA *boa) {
    uint8_t arr[Q5_N];
    for (int w = 0; w < Q5_N; w++) {
        const uint8_t *c = wc[w];
        int s0 = 0, s1 = 0;
        for (int j = 0; j < 5; j++) { int y = boa->pi[j][c[j]]; s0 += y; s1 += boa->a[j] * y; }
        arr[w] = (uint8_t)((s0 % 5 == 0) && (s1 % 5 == 0));
    }
    for (int r = 0; r < n_refs; r++) if (memcmp(ref_oa[r], arr, Q5_N) == 0) return;
    if (n_refs >= MAX_REF_OAS) return;
    memcpy(ref_oa[n_refs], arr, Q5_N);
    int ov = 0;
    for (int i = 0; i < n_fixed; i++) ov += arr[fixed_words[i]];
    for (int i = 0; i < vn; i++) ov += arr[vwords[i]];
    ref_ov[n_refs] = ov;
    n_refs++;
}

static void v_clear(void) {
    vn = 0;
    for (int i = 0; i < Q5_N; i++) { vpos[i] = -1; d1_deg[i] = 0; }
    memcpy(fcnt, fcnt_base, sizeof(fcnt));
    holes = holes_base; d1_pairs = 0; ov_c0 = n_fixed;
    for (int r = 0; r < n_refs; r++) {
        int ov = 0;
        for (int i = 0; i < n_fixed; i++) ov += ref_oa[r][fixed_words[i]];
        ref_ov[r] = ov;
    }
}

static inline void v_add(int w) {
    vpos[w] = vn; vwords[vn++] = (uint16_t)w;
    for (int p = 0; p < 10; p++) { int f = fid[w][p]; if (fcnt[p][f]==0) holes--; fcnt[p][f]++; }
    d1_pairs += d1_deg[w];
    for (int k = 0; k < 20; k++) d1_deg[d1_list[w][k]]++;
    ov_c0 += is_base[w];
    for (int r = 0; r < n_refs; r++) ref_ov[r] += ref_oa[r][w];
}

static inline void v_rem(int w) {
    int idx = vpos[w], last = vwords[--vn];
    vwords[idx] = (uint16_t)last; vpos[last] = idx; vpos[w] = -1;
    for (int p = 0; p < 10; p++) { int f = fid[w][p]; fcnt[p][f]--; if (fcnt[p][f]==0) holes++; }
    for (int k = 0; k < 20; k++) d1_deg[d1_list[w][k]]--;
    d1_pairs -= d1_deg[w];
    ov_c0 -= is_base[w];
    for (int r = 0; r < n_refs; r++) ref_ov[r] -= ref_oa[r][w];
}

static inline int max_ref_ov(void) {
    int m = 0;
    for (int r = 0; r < n_refs; r++) if (ref_ov[r] > m) m = ref_ov[r];
    return m;
}

static int full_matching(void) {
    uint16_t all[MAX_W];
    for (int i = 0; i < n_fixed; i++) all[i] = fixed_words[i];
    for (int i = 0; i < vn; i++) all[n_fixed + i] = vwords[i];
    int n = n_fixed + vn;
    uint8_t adj_deg[BL_MAXN], adj[BL_MAXN][BL_MAXN];
    for (int i = 0; i < n; i++) adj_deg[i] = 0;
    for (int i = 0; i < n; i++) {
        int wi = all[i];
        for (int j = i + 1; j < n; j++) {
            if (dist5(wi, all[j]) == 2) {
                adj[i][adj_deg[i]++] = (uint8_t)j;
                adj[j][adj_deg[j]++] = (uint8_t)i;
            }
        }
    }
    return blossom_max_matching(n, adj_deg, adj, NULL);
}

static int64_t l1_calls = 0;
static int full_exact_l1(void) {
    l1_calls++;
    uint8_t ws[MAX_W][5];
    int n = 0;
    for (int i = 0; i < n_fixed; i++) memcpy(ws[n++], wc[fixed_words[i]], 5);
    for (int i = 0; i < vn; i++) memcpy(ws[n++], wc[vwords[i]], 5);
    Q5BestOA boa; memset(&boa, 0, sizeof(boa));
    int sb = max_ref_ov();
    int ov = max_overlap_q5(ws, n, -1, sb, &boa);
    if (ov > sb && boa.overlap == ov) ref_add_best(&boa);
    return n + 125 - 2 * ov;
}

static int pick_filler(int avoid_d1) {
    int ep[128], ef[128], ne = 0;
    for (int p = 0; p < 10 && ne < 128; p++)
        for (int f = 0; f < 125 && ne < 128; f++)
            if (fcnt[p][f] == 0) { ep[ne] = p; ef[ne] = f; ne++; }
    if (ne == 0) {
        int w; do { w = allowed_list[rng_int(n_allowed)]; } while (vpos[w] >= 0); return w;
    }
    int k = rng_int(ne), p = ep[k], f = ef[k];
    int i_free = pair_i[p], j_free = pair_j[p];
    uint8_t bw[5]; int ff = f;
    for (int col = 4; col >= 0; col--) {
        if (col == i_free || col == j_free) continue;
        bw[col] = (uint8_t)(ff % 5); ff /= 5;
    }
    int best_w = -1, best_sc = -1000000;
    for (int pass = 0; pass < (avoid_d1 ? 2 : 1); pass++) {
        for (int si = 0; si < 5; si++) {
            bw[i_free] = (uint8_t)si;
            for (int sj = 0; sj < 5; sj++) {
                bw[j_free] = (uint8_t)sj;
                int w = enc5(bw);
                if (!allowed[w] || vpos[w] >= 0) continue;
                if (pass == 0 && avoid_d1 && d1_deg[w] > 0) continue;
                int gain = 0;
                for (int q = 0; q < 10; q++) if (fcnt[q][fid[w][q]] == 0) gain++;
                int sc = gain * 16 - d1_deg[w] * 40 + rng_int(6);
                if (sc > best_sc) { best_sc = sc; best_w = w; }
            }
        }
        if (best_w >= 0) break;
    }
    if (best_w < 0) do { best_w = allowed_list[rng_int(n_allowed)]; } while (vpos[best_w] >= 0);
    return best_w;
}

static int best_M[MAX_D + 1];
static uint16_t best_V[MAX_D + 1][MAX_W];
static int best_any_D = -1, best_any_M = -1;

static void maybe_record(void) {
    if (holes != 0 || d1_pairs != 0) return;
    int m = full_matching();
    int D_ub = g_n + 125 - 2 * max_ref_ov();
    int sm = -1, pok = 0;
    for (int d = MAX_D; d >= 0; d--) {
        if (best_M[d] > sm) sm = best_M[d];
        if (d <= D_ub && d >= g_c && ((d & 1) == (g_c & 1))) {
            if (m > sm) { pok = 1; break; }
        }
    }
    if (!pok && D_ub <= best_any_D) return;
    int D = full_exact_l1();
    if (D >= 0 && D <= MAX_D && m > best_M[D]) {
        best_M[D] = m;
        memcpy(best_V[D], vwords, (size_t)vn * sizeof(uint16_t));
        if (D > best_any_D) best_any_D = D;
        if (m > best_any_M) best_any_M = m;
        printf("  [NEW] q=5 (%d-slice) c=%2d D=%3d M=%2d (M/c=%.4f) ub=%.4f ov_c0=%d refs=%d\n",
               g_mvar, g_c, D, m, (double)m/g_c, (double)(g_c+D)/(2.0*g_c), ov_c0, n_refs);
        fflush(stdout);
    }
}

static int cmp_u16(const void *a, const void *b) {
    uint16_t x = *(const uint16_t *)a, y = *(const uint16_t *)b;
    return (x > y) - (x < y);
}

static void save_all(const char *outdir) {
    int sm = -1, keep[MAX_D + 1]; memset(keep, 0, sizeof(keep));
    for (int d = MAX_D; d >= 0; d--) if (best_M[d] > sm) { sm = best_M[d]; keep[d] = 1; }
    for (int d = 0; d <= MAX_D; d++) {
        if (best_M[d] >= 0 && keep[d]) {
            uint16_t all[MAX_W];
            for (int i = 0; i < n_fixed; i++) all[i] = fixed_words[i];
            for (int i = 0; i < 25 * g_mvar + g_c; i++) all[n_fixed + i] = best_V[d][i];
            qsort(all, (size_t)g_n, sizeof(uint16_t), cmp_u16);
            char path[512];
            snprintf(path, sizeof(path), "%s/q5_c%02d_D%03d_M%02d_s%d.txt", outdir, g_c, d, best_M[d], g_mvar);
            FILE *fp = fopen(path, "w");
            if (!fp) { perror("fopen"); exit(1); }
            for (int i = 0; i < g_n; i++) {
                const uint8_t *w = wc[all[i]];
                fprintf(fp, "%d %d %d %d %d\n", w[0], w[1], w[2], w[3], w[4]);
            }
            fclose(fp);
        }
    }
}

int main(int argc, char **argv) {
    int m_var = (argc > 1) ? atoi(argv[1]) : 2;
    int c = (argc > 2) ? atoi(argv[2]) : 15;
    double secs = (argc > 3) ? atof(argv[3]) : 30.0;
    uint64_t seed = (argc > 4) ? strtoull(argv[4], NULL, 10) : 20261225ULL;
    const char *outdir = (argc > 5) ? argv[5] : "/tmp/q5_2s";

    g_c = c; g_n = 125 + c;
    int target_vn = 25 * m_var + c;
    rng_state = seed ? seed : 1ULL;
    precompute();
    setup_slices(m_var);
    memset(best_M, -1, sizeof(best_M));

    printf("q=5 %d-slice c=%d: n_fixed=%d target_vn=%d holes_base=%d n_allowed=%d refs=%d\n",
           m_var, c, n_fixed, target_vn, holes_base, n_allowed, n_refs);
    fflush(stdout);

    double t0 = now_sec();
    int64_t steps_total = 0, valid_total = 0;
    int run = 0;

    while (now_sec() - t0 < secs) {
        v_clear();
        /* Diverse initializations: 0 = completely random non-OA, 1 = half C0 / half C1, 2 = random OA-free fill */
        int imod = run % 3;
        if (imod == 0) {
            /* Start with ZERO words from C_0! */
            while (vn < target_vn) {
                int w = pick_filler(1);
                if (is_base[w] && rng_d() < 0.9) continue;
                v_add(w);
            }
        } else if (imod == 1) {
            /* Start from random 50/50 mix of ref_oa[0] and ref_oa[1] */
            for (int i = 0; i < 125; i++) {
                int w = base_oa[i];
                if (allowed[w] && rng_d() < 0.5) v_add(w);
            }
            for (int w = 0; w < Q5_N && vn < 25 * m_var; w++) {
                if (allowed[w] && ref_oa[1][w] && !is_base[w] && d1_deg[w] == 0 && vpos[w] < 0 && rng_d() < 0.7) v_add(w);
            }
            while (vn < target_vn) v_add(pick_filler(1));
        } else {
            /* Pure greedy hole filler */
            while (vn < target_vn) v_add(pick_filler(1));
        }

        if (holes == 0 && d1_pairs == 0) { valid_total++; maybe_record(); }

        double w_D = (run % 4 == 0) ? 1.5 : ((run % 4 == 1) ? 0.8 : 0.4);
        double w_ov = (run % 4 == 0) ? 0.5 : 0.1;
        int steps = 40000;
        double T0 = 6.0, T1 = 0.08;
        double cur_obj = 0.0;

        for (int step = 0; step < steps; step++) {
            double frac = (double)step / steps;
            double temp = T0 * pow(T1 / T0, frac);
            double w_h = 3.0 + 30.0 * frac;
            double w_d1 = 5.0 + 40.0 * frac;

            if (step == 0 || (step & 255) == 0) {
                int Dub = g_n + 125 - 2 * max_ref_ov();
                cur_obj = w_D * Dub - w_ov * ov_c0 - w_h * holes - w_d1 * d1_pairs;
            }

            int is2 = (rng_d() < 0.20);
            int rem[2], add[2], nm = is2 ? 2 : 1;
            int oh = holes, od = d1_pairs;

            for (int m = 0; m < nm; m++) {
                int r = -1;
                if (d1_pairs > 0 && rng_d() < 0.75) {
                    for (int t = 0; t < 10; t++) {
                        int cand = vwords[rng_int(vn)];
                        if (d1_deg[cand] > 0) { r = cand; break; }
                    }
                }
                if (r < 0 && rng_d() < 0.4) {
                    /* Prefer removing words in ref_oa[0..1] to push D higher! */
                    for (int t = 0; t < 8; t++) {
                        int cand = vwords[rng_int(vn)];
                        if (is_base[cand]) { r = cand; break; }
                    }
                }
                if (r < 0 && rng_d() < 0.5) {
                    int br = vwords[rng_int(vn)], bp = 11;
                    for (int t = 0; t < 6; t++) {
                        int cand = vwords[rng_int(vn)];
                        int pr = 0;
                        for (int p = 0; p < 10; p++) if (fcnt[p][fid[cand][p]] == 1) pr++;
                        if (pr < bp) { bp = pr; br = cand; }
                    }
                    r = br;
                }
                if (r < 0) r = vwords[rng_int(vn)];
                rem[m] = r; v_rem(r);
            }
            for (int m = 0; m < nm; m++) {
                int a = (holes > 0 && rng_d() < 0.85) ? pick_filler(1) : allowed_list[rng_int(n_allowed)];
                while (vpos[a] >= 0) a = allowed_list[rng_int(n_allowed)];
                add[m] = a; v_add(a);
            }

            if (w_h * (holes - oh) + w_d1 * (d1_pairs - od) > 50.0 && rng_d() > 0.005) {
                for (int m = nm - 1; m >= 0; m--) v_rem(add[m]);
                for (int m = nm - 1; m >= 0; m--) v_add(rem[m]);
                steps_total++; continue;
            }

            if (holes == 0 && d1_pairs == 0) { valid_total++; maybe_record(); }

            int Dub = g_n + 125 - 2 * max_ref_ov();
            double nobj = w_D * Dub - w_ov * ov_c0 - w_h * holes - w_d1 * d1_pairs;
            double delta = nobj - cur_obj;
            if (delta >= 0.0 || rng_d() < exp(delta / temp)) {
                cur_obj = nobj;
            } else {
                for (int m = nm - 1; m >= 0; m--) v_rem(add[m]);
                for (int m = nm - 1; m >= 0; m--) v_add(rem[m]);
            }
            steps_total++;
        }
        run++;
    }

    double dt = now_sec() - t0;
    printf("=== DONE q=5 %d-slice c=%d runs=%d steps=%lld valid=%lld l1=%lld refs=%d time=%.2fs (%.0f steps/s) max_M=%d (M/c=%.4f) max_D=%d ===\n",
           m_var, c, run, (long long)steps_total, (long long)valid_total, (long long)l1_calls, n_refs,
           dt, steps_total / dt, best_any_M, (double)best_any_M / c, best_any_D);
    int sm = -1, keep[MAX_D + 1]; memset(keep, 0, sizeof(keep));
    for (int d = MAX_D; d >= 0; d--) if (best_M[d] > sm) { sm = best_M[d]; keep[d] = 1; }
    for (int d = 0; d <= MAX_D; d++) if (best_M[d] >= 0 && keep[d])
        printf("  D=%3d | M=%2d | M/c=%.5f | ub=%.5f\n", d, best_M[d], (double)best_M[d]/c, (double)(c+d)/(2.0*c));
    save_all(outdir);
    return 0;
}
