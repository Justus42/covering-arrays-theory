/*
 * add49.c: Fast Lemma-DD solver for additive matrix arcs over partial spread sets.
 *
 * Given m matrices sigma_0, ..., sigma_{m-1} in M_2(F_p) with invertible pairwise
 * differences, searches for C_0, ..., C_{m-1} in M_2(F_p) with C_0 = C_1 = 0,
 * C_2 = I such that for all distinct i, j, k:
 *   det(C_k - M_{ijk}) != 0,
 * where M_{ijk} = C_i + (C_j - C_i) * (sigma_i - sigma_j)^{-1} * (sigma_i - sigma_k).
 *
 * Equivalent to z2add.c: no nonzero (x, t, y) hits 3 classes.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define MAXP 7
#define MAXQ 49
#define MAXC 2401
#define MAXM 49
#define MAXW 40 /* padded multiple of 4 for SIMD auto-vectorization; 38 needed for 2401 */

typedef struct {
    uint8_t a, b, c, d; /* [[a, b], [c, d]] */
} Mat;

static int p, q, nc, m, nw;
static int invp[MAXP];
static Mat sig[MAXM];
static int class_id[MAXM];
static Mat diff_sig[MAXM][MAXM];     /* sigma_i - sigma_j */
static Mat inv_diff_sig[MAXM][MAXM]; /* (sigma_i - sigma_j)^{-1} */

/* non_sing[M][w]: bit c is 1 iff det(C_c - M) != 0 */
static uint64_t non_sing[MAXC][MAXW] __attribute__((aligned(32)));
static uint64_t full_mask[MAXW] __attribute__((aligned(32)));
static Mat mats[MAXC];

/* Search state */
static uint64_t domst[MAXM + 1][MAXM][MAXW] __attribute__((aligned(32)));
static int asg[MAXM];          /* assigned matrix index, or -1 */
static int order_seq[MAXM];    /* assigned class indices in order */
static int n_asg;

/* Statistics & instrumentation */
static unsigned long long hist[MAXM + 1];
static unsigned long long wipe_hist[MAXM + 1];
static unsigned long long wipe_r0_1[MAXM + 1];    /* |tmp|==1, last_c == M (rank 0) */
static unsigned long long wipe_r1_1[MAXM + 1];    /* |tmp|==1, rank(last_c-M)==1 */
static unsigned long long wipe_r0_m[MAXM + 1];    /* |tmp|>1, M in tmp */
static unsigned long long wipe_r1_m[MAXM + 1];    /* |tmp|>1, M not in tmp */
static unsigned long long wipe_tdir[MAXP + 1];    /* unique kernel dir for r1_1 */
static unsigned long long wipe_class[MAXM];
static unsigned long long wipe_sum_sz[MAXM + 1];  /* sum of |tmp| at each wipe depth */
static unsigned long long wipe_max_sz[MAXM + 1];  /* max |tmp| at each wipe depth */
static unsigned long long nodes, sols;
static unsigned long long maxsol = 0, nodelimit = 0;
static double timelimit = 0.0;
static double t_start = 0.0;
static int stopped = 0; /* 0=done, 1=nodelimit, 2=maxsol, 3=timelimit */
static int progress = 0;
static int fixed_order = 0;
static int inst_mode = 1;
static int max_depth_reached = 0;
static unsigned long long c3_filter_count = 0;
static uint64_t c3_allowed[MAXW];
static int use_c3_filter = 0;
static int sub_idx = -1, sub_total = 0;
static int pre_fix_k[MAXM], pre_fix_c[MAXM], n_pre_fix = 0;
static int show_samples = 0;
static int samples_printed = 0;

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static inline int mat_idx(int a, int b, int c, int d) {
    return ((a * p + b) * p + c) * p + d;
}

static inline Mat mat_sub(Mat x, Mat y) {
    Mat r;
    int a = x.a - y.a; if (a < 0) a += p;
    int b = x.b - y.b; if (b < 0) b += p;
    int c = x.c - y.c; if (c < 0) c += p;
    int d = x.d - y.d; if (d < 0) d += p;
    r.a = (uint8_t)a; r.b = (uint8_t)b; r.c = (uint8_t)c; r.d = (uint8_t)d;
    return r;
}

static inline Mat mat_add(Mat x, Mat y) {
    Mat r;
    int a = x.a + y.a; if (a >= p) a -= p;
    int b = x.b + y.b; if (b >= p) b -= p;
    int c = x.c + y.c; if (c >= p) c -= p;
    int d = x.d + y.d; if (d >= p) d -= p;
    r.a = (uint8_t)a; r.b = (uint8_t)b; r.c = (uint8_t)c; r.d = (uint8_t)d;
    return r;
}

static inline Mat mat_mul(Mat x, Mat y) {
    Mat r;
    r.a = (uint8_t)((x.a * y.a + x.b * y.c) % p);
    r.b = (uint8_t)((x.a * y.b + x.b * y.d) % p);
    r.c = (uint8_t)((x.c * y.a + x.d * y.c) % p);
    r.d = (uint8_t)((x.c * y.b + x.d * y.d) % p);
    return r;
}

static inline int mat_det(Mat x) {
    int v = (x.a * x.d - x.b * x.c) % p;
    return v < 0 ? v + p : v;
}

static Mat mat_inv(Mat x) {
    int det = mat_det(x);
    if (det == 0) {
        fprintf(stderr, "ERROR: singular matrix in mat_inv\n");
        exit(2);
    }
    int id = invp[det];
    Mat r;
    r.a = (uint8_t)((x.d * id) % p);
    r.b = (uint8_t)(((p - x.b) * id) % p);
    r.c = (uint8_t)(((p - x.c) * id) % p);
    r.d = (uint8_t)((x.a * id) % p);
    return r;
}

static void init_tables(void) {
    nc = q * q;
    nw = (nc + 63) / 64;
    if (nw > MAXW) { fprintf(stderr, "MAXW too small\n"); exit(2); }
    for (int a = 1; a < p; a++) {
        for (int b = 1; b < p; b++) {
            if ((a * b) % p == 1) { invp[a] = b; break; }
        }
    }
    for (int idx = 0; idx < nc; idx++) {
        int d = idx % p, c = (idx / p) % p, b = (idx / (p * p)) % p, a = idx / (p * p * p);
        mats[idx] = (Mat){(uint8_t)a, (uint8_t)b, (uint8_t)c, (uint8_t)d};
    }
    memset(full_mask, 0, sizeof(full_mask));
    for (int idx = 0; idx < nc; idx++) {
        full_mask[idx >> 6] |= 1ULL << (idx & 63);
    }
    for (int mi = 0; mi < nc; mi++) {
        Mat M = mats[mi];
        memset(non_sing[mi], 0, sizeof(non_sing[mi]));
        for (int ci = 0; ci < nc; ci++) {
            Mat D = mat_sub(mats[ci], M);
            if (mat_det(D) != 0) {
                non_sing[mi][ci >> 6] |= 1ULL << (ci & 63);
            }
        }
    }
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < m; j++) {
            if (i == j) continue;
            diff_sig[i][j] = mat_sub(sig[i], sig[j]);
            inv_diff_sig[i][j] = mat_inv(diff_sig[i][j]);
        }
    }
}

/* Kernel direction tt in 0..p of singular nonzero matrix D: t * D = 0 */
static int kernel_tdir(Mat D) {
    if (D.a == 0 && D.b == 0 && D.c == 0 && D.d == 0) return -1;
    for (int s = 0; s < p; s++) {
        if ((D.a + s * D.c) % p == 0 && (D.b + s * D.d) % p == 0) return s;
    }
    if (D.c == 0 && D.d == 0) return p;
    fprintf(stderr, "ERROR: kernel_tdir failed\n");
    return -1;
}

static inline int popc_mask(const uint64_t *d) {
    int s = 0;
    for (int w = 0; w < nw; w++) s += __builtin_popcountll(d[w]);
    return s;
}

static inline int first_bit(const uint64_t *d) {
    for (int w = 0; w < nw; w++) {
        if (d[w]) return (w << 6) + __builtin_ctzll(d[w]);
    }
    return -1;
}

static void record_wipe(int depth, int k, const uint64_t *tmp, int mi, int i_cls, int j_cls) {
    int sz = popc_mask(tmp);
    wipe_hist[depth]++;
    wipe_class[k]++;
    wipe_sum_sz[depth] += (unsigned long long)sz;
    if ((unsigned long long)sz > wipe_max_sz[depth]) wipe_max_sz[depth] = (unsigned long long)sz;

    int has_m = (int)((tmp[mi >> 6] >> (mi & 63)) & 1ULL);
    if (sz == 1) {
        int ci = first_bit(tmp);
        if (ci == mi) {
            wipe_r0_1[depth]++;
        } else {
            wipe_r1_1[depth]++;
            int td = kernel_tdir(mat_sub(mats[ci], mats[mi]));
            if (td >= 0 && td <= p) wipe_tdir[td]++;
        }
        if (show_samples && samples_printed < show_samples) {
            samples_printed++;
            int td = (ci == mi) ? -1 : kernel_tdir(mat_sub(mats[ci], mats[mi]));
            fprintf(stderr, "  SAMPLE_WIPE depth=%d k=%d(cls=%d) trigger=(i=%d,j=%d) sz=1 last_c=%d M=%d type=%s tdir=%d\n",
                    depth, k, class_id[k], i_cls, j_cls, ci, mi, td < 0 ? "r0_1" : "r1_1", td);
        }
    } else {
        if (has_m) wipe_r0_m[depth]++;
        else wipe_r1_m[depth]++;
        if (show_samples && samples_printed < show_samples) {
            samples_printed++;
            fprintf(stderr, "  SAMPLE_WIPE depth=%d k=%d(cls=%d) trigger=(i=%d,j=%d) sz=%d M=%d type=%s\n",
                    depth, k, class_id[k], i_cls, j_cls, sz, mi, has_m ? "r0_multi" : "r1_multi");
        }
    }
}

/* Copy only unassigned domains from lvl-1 to lvl, then place j = cj */
static int place_step(int lvl, int j, int cj, int depth) {
    Mat Cj = mats[cj];
    Mat Ci_arr[MAXM], Eij_arr[MAXM];
    int i_arr[MAXM];
    int prev = n_asg;
    for (int idx = 0; idx < prev; idx++) {
        int i = order_seq[idx];
        i_arr[idx] = i;
        Ci_arr[idx] = mats[asg[i]];
        Mat dC = mat_sub(Cj, Ci_arr[idx]);
        Eij_arr[idx] = mat_mul(dC, inv_diff_sig[i][j]);
    }

    asg[j] = cj;
    order_seq[n_asg++] = j;
    if (depth > max_depth_reached) max_depth_reached = depth;

    for (int k = 0; k < m; k++) {
        if (asg[k] >= 0) continue;
        uint64_t *dst = domst[lvl][k];
        const uint64_t *src = domst[lvl - 1][k];
        for (int w = 0; w < nw; w++) dst[w] = src[w];

        for (int idx = 0; idx < prev; idx++) {
            int i = i_arr[idx];
            Mat M = mat_add(Ci_arr[idx], mat_mul(Eij_arr[idx], diff_sig[i][k]));
            int mi = mat_idx(M.a, M.b, M.c, M.d);
            const uint64_t *ns = non_sing[mi];
            uint64_t any = 0;
            for (int w = 0; w < nw; w++) {
                uint64_t nv = dst[w] & ns[w];
                dst[w] = nv;
                any |= nv;
            }
            if (!any) {
                if (inst_mode) {
                    uint64_t tmp[MAXW];
                    for (int w = 0; w < nw; w++) tmp[w] = src[w];
                    for (int p2 = 0; p2 < idx; p2++) {
                        int i2 = i_arr[p2];
                        Mat M2 = mat_add(Ci_arr[p2], mat_mul(Eij_arr[p2], diff_sig[i2][k]));
                        int m2 = mat_idx(M2.a, M2.b, M2.c, M2.d);
                        for (int w = 0; w < nw; w++) tmp[w] &= non_sing[m2][w];
                    }
                    record_wipe(depth, k, tmp, mi, i, j);
                }
                return 0;
            }
        }
    }
    return 1;
}

static inline void unplace_step(int j) {
    asg[j] = -1;
    n_asg--;
}

/* Independent verifier matching z2add.c: checks all nonzero (x, t) */
static int verify_sol(void) {
    for (int x1 = 0; x1 < p; x1++)
    for (int x2 = 0; x2 < p; x2++)
    for (int t1 = 0; t1 < p; t1++)
    for (int t2 = 0; t2 < p; t2++) {
        if (!x1 && !x2 && !t1 && !t2) continue;
        unsigned char h[MAXQ];
        memset(h, 0, q);
        for (int j = 0; j < m; j++) {
            Mat C = mats[asg[j]];
            Mat S = sig[j];
            int y1 = (x1 * S.a + x2 * S.c + t1 * C.a + t2 * C.c) % p;
            int y2 = (x1 * S.b + x2 * S.d + t1 * C.b + t2 * C.d) % p;
            if (++h[y1 * p + y2] >= 3) return 0;
        }
    }
    return 1;
}

static void dfs(int lvl, int depth) {
    if (stopped) return;
    hist[depth]++;
    nodes++;
    if (nodelimit && nodes > nodelimit) { stopped = 1; return; }
    if (timelimit > 0.0 && (nodes & 4095ULL) == 0) {
        if (now_sec() - t_start >= timelimit) { stopped = 3; return; }
    }
    if (depth == m) {
        if (!verify_sol()) {
            fprintf(stderr, "ERROR: VERIFY FAIL at node %llu\n", nodes);
            exit(3);
        }
        sols++;
        if (sols <= 8) {
            printf("sol");
            for (int j = 0; j < m; j++) printf(" %d", asg[j]);
            printf("\n");
            fflush(stdout);
        }
        if (maxsol && sols >= maxsol) stopped = 2;
        return;
    }

    int best = -1, bc = 1 << 30;
    if (fixed_order) {
        for (int k = 0; k < m; k++) {
            if (asg[k] < 0) { best = k; bc = popc_mask(domst[lvl][k]); break; }
        }
    } else {
        for (int k = 0; k < m; k++) {
            if (asg[k] < 0) {
                int cnt = popc_mask(domst[lvl][k]);
                if (cnt < bc) { bc = cnt; best = k; }
            }
        }
    }
    if (bc == 0) return;

    uint64_t dd[MAXW];
    memcpy(dd, domst[lvl][best], sizeof(uint64_t) * nw);
    if (depth == 3 && use_c3_filter) {
        for (int w = 0; w < nw; w++) dd[w] &= c3_allowed[w];
    }
    int tot = popc_mask(dd);
    int idx = 0;
    for (int w = 0; w < nw; w++) {
        uint64_t word = dd[w];
        while (word) {
            int b = __builtin_ctzll(word);
            word &= word - 1;
            int c = (w << 6) + b;
            if (depth == 3 && sub_total > 0 && (idx % sub_total) != sub_idx) {
                idx++;
                continue;
            }
            if (place_step(lvl + 1, best, c, depth + 1)) {
                dfs(lvl + 1, depth + 1);
            }
            unplace_step(best);
            if (progress && depth == 3) {
                fprintf(stderr, "  branch %d/%d (k=%d c=%d) nodes=%llu sols=%llu maxd=%d t=%.2fs\n",
                        idx + 1, tot, best, c, nodes, sols, max_depth_reached, now_sec() - t_start);
            }
            idx++;
            if (stopped) return;
        }
    }
}

/* Knuth randomized tree-size estimator (sampling DFS with MRV) */
static uint64_t rng_state;
static uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    rng_state = x;
    return x;
}

static void run_knuth(int samples, uint64_t seed) {
    rng_state = seed ? seed : 1ULL;
    double sum_est = 0.0;
    double sum_log = 0.0;
    double d_sum[MAXM + 1];
    double w_sum[MAXM + 1];
    unsigned long long k_wipe_d[MAXM + 1];
    unsigned long long k_wipe_r0[MAXM + 1];
    unsigned long long k_wipe_r1[MAXM + 1];
    int k_max_d = 0;
    int k_min_d = m + 1;
    memset(d_sum, 0, sizeof(d_sum));
    memset(w_sum, 0, sizeof(w_sum));
    memset(k_wipe_d, 0, sizeof(k_wipe_d));
    memset(k_wipe_r0, 0, sizeof(k_wipe_r0));
    memset(k_wipe_r1, 0, sizeof(k_wipe_r1));

    for (int s = 0; s < samples; s++) {
        /* Reset to after depth 3 */
        for (int k = 0; k < m; k++) {
            asg[k] = -1;
            memcpy(domst[0][k], full_mask, sizeof(uint64_t) * nw);
        }
        n_asg = 0;
        int I = mat_idx(1, 0, 0, 1);
        int ok = 1;
        int saved_inst = inst_mode;
        inst_mode = 0;
        ok = ok && place_step(1, 0, 0, 1);
        ok = ok && place_step(2, 1, 0, 2);
        ok = ok && place_step(3, 2, I, 3);
        inst_mode = saved_inst;
        if (!ok) continue;

        double weight = 1.0;
        double est = 1.0;
        int depth = 3;
        int lvl = 3;
        while (depth < m) {
            d_sum[depth] += weight;
            int best = -1, bc = 1 << 30;
            if (fixed_order) {
                for (int k = 0; k < m; k++) if (asg[k] < 0) { best = k; bc = popc_mask(domst[lvl][k]); break; }
            } else {
                for (int k = 0; k < m; k++) if (asg[k] < 0) {
                    int cnt = popc_mask(domst[lvl][k]);
                    if (cnt < bc) { bc = cnt; best = k; }
                }
            }
            if (bc == 0) break;
            /* Pick random element from domst[lvl][best] */
            int pick = (int)(xorshift64() % (uint64_t)bc);
            int c = -1, seen = 0;
            for (int w = 0; w < nw && c < 0; w++) {
                uint64_t word = domst[lvl][best][w];
                int pc = __builtin_popcountll(word);
                if (seen + pc > pick) {
                    while (word) {
                        int b = __builtin_ctzll(word);
                        word &= word - 1;
                        if (seen == pick) { c = (w << 6) + b; break; }
                        seen++;
                    }
                } else {
                    seen += pc;
                }
            }
            weight *= (double)bc;
            est += weight;
            unsigned long long before_r0 = wipe_r0_1[depth + 1] + wipe_r0_m[depth + 1];
            unsigned long long before_r1 = wipe_r1_1[depth + 1] + wipe_r1_m[depth + 1];
            int ok2 = place_step(lvl + 1, best, c, depth + 1);
            if (!ok2) {
                k_wipe_d[depth + 1]++;
                k_wipe_r0[depth + 1] += ((wipe_r0_1[depth + 1] + wipe_r0_m[depth + 1]) - before_r0);
                k_wipe_r1[depth + 1] += ((wipe_r1_1[depth + 1] + wipe_r1_m[depth + 1]) - before_r1);
                w_sum[depth + 1] += weight;
                if (depth + 1 > k_max_d) k_max_d = depth + 1;
                if (depth + 1 < k_min_d) k_min_d = depth + 1;
                break;
            }
            depth++;
            lvl++;
        }
        if (depth == m) {
            d_sum[depth] += weight;
            k_max_d = m;
        }
        sum_est += est;
        if (est > 0) sum_log += (est);
    }
    (void)sum_log;
    printf("KNUTH samples=%d seed=%llu mean_nodes=%.4e min_wipe=%d max_wipe=%d\n",
           samples, (unsigned long long)seed, sum_est / samples, k_min_d, k_max_d);
    printf("KNUTH_DEPTHS");
    for (int d = 3; d <= m; d++) {
        if (d_sum[d] > 0) printf(" %d:%.3e", d, d_sum[d] / samples);
    }
    printf("\n");
    printf("KNUTH_WIPES");
    for (int d = 4; d <= m; d++) {
        if (k_wipe_d[d] > 0) printf(" %d:%llu(r0=%llu,r1=%llu)", d, k_wipe_d[d], k_wipe_r0[d], k_wipe_r1[d]);
    }
    printf("\n");
}

static void load_c3_filter(const char *path) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    memset(c3_allowed, 0, sizeof(c3_allowed));
    int c;
    c3_filter_count = 0;
    while (fscanf(f, "%d", &c) == 1) {
        if (c >= 0 && c < nc) {
            c3_allowed[c >> 6] |= 1ULL << (c & 63);
            c3_filter_count++;
        }
    }
    fclose(f);
    use_c3_filter = 1;
}

int main(int argc, char **argv) {
    int knuth_samples = 0;
    uint64_t knuth_seed = 1;
    int bench_only = 0;
    const char *c3_file = NULL;

    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--max-sol") && i + 1 < argc) maxsol = strtoull(argv[++i], 0, 10);
        else if (!strcmp(argv[i], "--node-limit") && i + 1 < argc) nodelimit = strtoull(argv[++i], 0, 10);
        else if (!strcmp(argv[i], "--time-limit") && i + 1 < argc) timelimit = atof(argv[++i]);
        else if (!strcmp(argv[i], "--progress")) progress = 1;
        else if (!strcmp(argv[i], "--fixed-order")) fixed_order = 1;
        else if (!strcmp(argv[i], "--no-inst")) inst_mode = 0;
        else if (!strcmp(argv[i], "--samples") && i + 1 < argc) show_samples = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--knuth") && i + 2 < argc) {
            knuth_samples = atoi(argv[++i]);
            knuth_seed = strtoull(argv[++i], 0, 10);
        } else if (!strcmp(argv[i], "--c3-filter") && i + 1 < argc) c3_file = argv[++i];
        else if (!strcmp(argv[i], "--sub-c3") && i + 2 < argc) {
            sub_idx = atoi(argv[++i]);
            sub_total = atoi(argv[++i]);
        } else if (!strcmp(argv[i], "--fix") && i + 1 < argc) {
            int fk, fc;
            if (sscanf(argv[++i], "%d=%d", &fk, &fc) != 2) {
                fprintf(stderr, "bad --fix format (expected k=c)\n");
                return 2;
            }
            if (n_pre_fix < MAXM) {
                pre_fix_k[n_pre_fix] = fk;
                pre_fix_c[n_pre_fix] = fc;
                n_pre_fix++;
            }
        } else if (!strcmp(argv[i], "--print-c3-dom")) bench_only = 1;
        else {
            fprintf(stderr, "unknown arg: %s\n", argv[i]);
            return 2;
        }
    }

    if (scanf("%d %d", &p, &m) != 2) {
        fprintf(stderr, "bad header\n");
        return 1;
    }
    if (p > MAXP || m > MAXM) {
        fprintf(stderr, "dimensions exceed limits\n");
        return 1;
    }
    q = p * p;
    for (int j = 0; j < m; j++) {
        int a, b, c, d;
        if (scanf("%d %d %d %d %d", &class_id[j], &a, &b, &c, &d) != 5) {
            fprintf(stderr, "bad matrix row %d\n", j);
            return 1;
        }
        sig[j] = (Mat){(uint8_t)a, (uint8_t)b, (uint8_t)c, (uint8_t)d};
    }

    init_tables();
    if (c3_file) load_c3_filter(c3_file);

    if (knuth_samples > 0) {
        t_start = now_sec();
        run_knuth(knuth_samples, knuth_seed);
        printf("elapsed=%.3f\n", now_sec() - t_start);
        return 0;
    }

    for (int k = 0; k < m; k++) {
        asg[k] = -1;
        memcpy(domst[0][k], full_mask, sizeof(uint64_t) * nw);
    }
    n_asg = 0;
    int I = mat_idx(1, 0, 0, 1);

    t_start = now_sec();
    int lvl = 0, depth = 0;
    int ok = place_step(++lvl, 0, 0, ++depth);
    if (ok) ok = place_step(++lvl, 1, 0, ++depth);
    if (ok) ok = place_step(++lvl, 2, I, ++depth);
    for (int f = 0; f < n_pre_fix && ok; f++) {
        int fk = pre_fix_k[f], fc = pre_fix_c[f];
        if (fk < 0 || fk >= m || fc < 0 || fc >= nc) {
            fprintf(stderr, "invalid --fix %d=%d\n", fk, fc);
            return 2;
        }
        if (asg[fk] >= 0) {
            fprintf(stderr, "class %d already assigned\n", fk);
            return 2;
        }
        if (!((domst[lvl][fk][fc >> 6] >> (fc & 63)) & 1ULL)) {
            fprintf(stderr, "NOTE: --fix %d=%d not in domain at depth %d\n", fk, fc, depth);
        }
        ok = place_step(++lvl, fk, fc, ++depth);
    }

    if (bench_only) {
        for (int k = 0; k < m; k++) {
            if (asg[k] < 0) {
                printf("k=%d cls=%d dom=%d\n", k, class_id[k], popc_mask(domst[lvl][k]));
            }
        }
        return 0;
    }

    if (ok) dfs(lvl, depth);
    double elapsed = now_sec() - t_start;

    printf("depths");
    for (int d = 0; d <= m; d++) if (hist[d]) printf(" %d:%llu", d, hist[d]);
    printf("\n");

    if (inst_mode) {
        printf("wipes");
        for (int d = 0; d <= m; d++) if (wipe_hist[d]) printf(" %d:%llu", d, wipe_hist[d]);
        printf("\n");
        printf("wipe_r0_1");
        for (int d = 0; d <= m; d++) if (wipe_r0_1[d]) printf(" %d:%llu", d, wipe_r0_1[d]);
        printf("\n");
        printf("wipe_r1_1");
        for (int d = 0; d <= m; d++) if (wipe_r1_1[d]) printf(" %d:%llu", d, wipe_r1_1[d]);
        printf("\n");
        printf("wipe_r0_m");
        for (int d = 0; d <= m; d++) if (wipe_r0_m[d]) printf(" %d:%llu", d, wipe_r0_m[d]);
        printf("\n");
        printf("wipe_r1_m");
        for (int d = 0; d <= m; d++) if (wipe_r1_m[d]) printf(" %d:%llu", d, wipe_r1_m[d]);
        printf("\n");
        printf("wipe_avg_sz");
        for (int d = 0; d <= m; d++) if (wipe_hist[d]) printf(" %d:%.2f(max=%llu)", d, (double)wipe_sum_sz[d] / wipe_hist[d], wipe_max_sz[d]);
        printf("\n");
        printf("wipe_tdir");
        for (int td = 0; td <= p; td++) if (wipe_tdir[td]) printf(" %d:%llu", td, wipe_tdir[td]);
        printf("\n");
        int top_k[5] = {-1, -1, -1, -1, -1};
        unsigned long long top_v[5] = {0, 0, 0, 0, 0};
        for (int k = 0; k < m; k++) {
            for (int r = 0; r < 5; r++) {
                if (wipe_class[k] > top_v[r]) {
                    for (int s = 4; s > r; s--) { top_v[s] = top_v[s - 1]; top_k[s] = top_k[s - 1]; }
                    top_v[r] = wipe_class[k]; top_k[r] = k;
                    break;
                }
            }
        }
        printf("wipe_top_k");
        for (int r = 0; r < 5; r++) if (top_k[r] >= 0) printf(" %d(cls%d):%llu", top_k[r], class_id[top_k[r]], top_v[r]);
        printf("\n");
    }

    const char *st = stopped == 1 ? "limit" : stopped == 2 ? "stopped" : stopped == 3 ? "timelimit" : "done";
    printf("sols=%llu nodes=%llu max_depth=%d elapsed=%.3f rate=%.1f status=%s\n",
           sols, nodes, max_depth_reached, elapsed, elapsed > 0 ? nodes / elapsed : 0.0, st);
    return 0;
}
