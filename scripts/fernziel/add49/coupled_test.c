/*
 * coupled_test.c: Test coupling of two quotients N_{XY} and N_{XW} of an additive
 * (q+2, q^5, q-2)_q code over A(Z_T) (Fable Lemma 2, STAERKE5_ADDITIV_FABLE.md).
 *
 * In C_{X} = Z_T + F_p^2(t) + F_p^2(s) (dim 8, length q+1, min distance q-2):
 *   coord Y = s, coord W = t, coord j in J = y - x*sigma_j - t*C_j - s*D_j.
 *
 * Necessary conditions enforced during joint search on (C_j, D_j):
 *   1. C_0 = C_1 = 0, C_2 = I;  D_0 = D_1 = 0, D_2 = I.
 *   2. Lemma DD on C: det(C_k - M^{(C)}_{ijk}) != 0 for all distinct i, j, k.
 *   3. Lemma DD on D: det(D_k - M^{(D)}_{ijk}) != 0 for all distinct i, j, k.
 *   4. x = y = 0 coupling: Q_j = C_j * D_j^{-1} (j >= 2, Q_2 = I) satisfies
 *      det(Q_i - Q_j) != 0 for all 2 <= i < j.
 *   5. Exact 4-zero check on every solution (all nonzero (x, y, t, s) have
 *      <= 3 zeros across {Y, W} union J).
 *
 * Usage:
 *   coupled_test [--mode single|coupled] [--node-limit N] [--time-limit S] [--max-sol K]
 *                [--fix-c k=c ...] [--check-full-c]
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
#define MAXW 40

typedef struct { uint8_t a, b, c, d; } Mat;

static int p, q, nc, m, nw;
static int invp[MAXP];
static Mat sig[MAXM];
static int class_id[MAXM];
static Mat diff_sig[MAXM][MAXM];
static Mat inv_diff_sig[MAXM][MAXM];
static Mat mats[MAXC];
static uint64_t non_sing[MAXC][MAXW] __attribute__((aligned(32)));
static uint64_t full_mask[MAXW] __attribute__((aligned(32)));

static uint64_t domC[MAXM + 1][MAXM][MAXW] __attribute__((aligned(32)));
static uint64_t domD[MAXM + 1][MAXM][MAXW] __attribute__((aligned(32)));
static int asgC[MAXM], asgD[MAXM];
static int order_seq[MAXM], n_asg;
static Mat Qmat[MAXM]; /* C_j * D_j^{-1} for j >= 2 */

static unsigned long long hist[MAXM + 1];
static unsigned long long wipe_c[MAXM + 1], wipe_d[MAXM + 1], wipe_q[MAXM + 1];
static unsigned long long nodes, sols, maxsol = 0, nodelimit = 0;
static double timelimit = 0.0, t_start = 0.0;
static int stopped = 0, max_depth_reached = 0;
static int coupled_mode = 1;
static int fixC_val[MAXM];

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static inline int mat_idx(int a, int b, int c, int d) {
    return ((a * p + b) * p + c) * p + d;
}
static inline Mat mat_sub(Mat x, Mat y) {
    int a = x.a - y.a; if (a < 0) a += p;
    int b = x.b - y.b; if (b < 0) b += p;
    int c = x.c - y.c; if (c < 0) c += p;
    int d = x.d - y.d; if (d < 0) d += p;
    return (Mat){(uint8_t)a, (uint8_t)b, (uint8_t)c, (uint8_t)d};
}
static inline Mat mat_add(Mat x, Mat y) {
    int a = x.a + y.a; if (a >= p) a -= p;
    int b = x.b + y.b; if (b >= p) b -= p;
    int c = x.c + y.c; if (c >= p) c -= p;
    int d = x.d + y.d; if (d >= p) d -= p;
    return (Mat){(uint8_t)a, (uint8_t)b, (uint8_t)c, (uint8_t)d};
}
static inline Mat mat_mul(Mat x, Mat y) {
    return (Mat){
        (uint8_t)((x.a * y.a + x.b * y.c) % p),
        (uint8_t)((x.a * y.b + x.b * y.d) % p),
        (uint8_t)((x.c * y.a + x.d * y.c) % p),
        (uint8_t)((x.c * y.b + x.d * y.d) % p)
    };
}
static inline int mat_det(Mat x) {
    int v = (x.a * x.d - x.b * x.c) % p;
    return v < 0 ? v + p : v;
}
static Mat mat_inv(Mat x) {
    int det = mat_det(x);
    if (!det) { fprintf(stderr, "singular mat_inv\n"); exit(2); }
    int id = invp[det];
    return (Mat){
        (uint8_t)((x.d * id) % p),
        (uint8_t)(((p - x.b) * id) % p),
        (uint8_t)(((p - x.c) * id) % p),
        (uint8_t)((x.a * id) % p)
    };
}
static inline int popc_mask(const uint64_t *d) {
    int s = 0;
    for (int w = 0; w < nw; w++) s += __builtin_popcountll(d[w]);
    return s;
}

static void init_tables(void) {
    nc = q * q;
    nw = (nc + 63) / 64;
    for (int a = 1; a < p; a++)
        for (int b = 1; b < p; b++)
            if ((a * b) % p == 1) { invp[a] = b; break; }
    for (int idx = 0; idx < nc; idx++) {
        int d = idx % p, c = (idx / p) % p, b = (idx / (p * p)) % p, a = idx / (p * p * p);
        mats[idx] = (Mat){(uint8_t)a, (uint8_t)b, (uint8_t)c, (uint8_t)d};
    }
    memset(full_mask, 0, sizeof(full_mask));
    for (int idx = 0; idx < nc; idx++) full_mask[idx >> 6] |= 1ULL << (idx & 63);
    for (int mi = 0; mi < nc; mi++) {
        memset(non_sing[mi], 0, sizeof(non_sing[mi]));
        for (int ci = 0; ci < nc; ci++)
            if (mat_det(mat_sub(mats[ci], mats[mi])) != 0)
                non_sing[mi][ci >> 6] |= 1ULL << (ci & 63);
    }
    for (int i = 0; i < m; i++)
        for (int j = 0; j < m; j++) {
            if (i == j) continue;
            diff_sig[i][j] = mat_sub(sig[i], sig[j]);
            inv_diff_sig[i][j] = mat_inv(diff_sig[i][j]);
        }
}

static int place_one(uint64_t dom[MAXM + 1][MAXM][MAXW], int asg[MAXM],
                     int lvl, int j, int cj, int prev, int *i_arr) {
    Mat Cj = mats[cj];
    Mat Ci[MAXM], Eij[MAXM];
    for (int idx = 0; idx < prev; idx++) {
        int i = i_arr[idx];
        Ci[idx] = mats[asg[i]];
        Eij[idx] = mat_mul(mat_sub(Cj, Ci[idx]), inv_diff_sig[i][j]);
    }
    asg[j] = cj;
    for (int k = 0; k < m; k++) {
        if (asg[k] >= 0) continue;
        uint64_t *dst = dom[lvl][k];
        const uint64_t *src = dom[lvl - 1][k];
        for (int w = 0; w < nw; w++) dst[w] = src[w];
        for (int idx = 0; idx < prev; idx++) {
            int i = i_arr[idx];
            Mat M = mat_add(Ci[idx], mat_mul(Eij[idx], diff_sig[i][k]));
            int mi = mat_idx(M.a, M.b, M.c, M.d);
            const uint64_t *ns = non_sing[mi];
            uint64_t any = 0;
            for (int w = 0; w < nw; w++) {
                uint64_t nv = dst[w] & ns[w];
                dst[w] = nv;
                any |= nv;
            }
            if (!any) return 0;
        }
    }
    return 1;
}

static int check_q_compat(int j, int cj, int dj, int prev, int *i_arr) {
    /* C_j and D_j must be invertible when j >= 2 */
    if (j >= 2) {
        if (mat_det(mats[cj]) == 0 || mat_det(mats[dj]) == 0) return 0;
        Mat qj = mat_mul(mats[cj], mat_inv(mats[dj]));
        for (int idx = 0; idx < prev; idx++) {
            int i = i_arr[idx];
            if (i < 2) continue;
            if (mat_det(mat_sub(qj, Qmat[i])) == 0) return 0;
        }
        Qmat[j] = qj;
    }
    return 1;
}

static int verify_coupled(void) {
    /* Exact check: C alone has <=2 zeros; D alone has <=2 zeros; coupled has <=3 zeros across {Y,W} U J */
    /* Only feasible directly for p <= 5 (q^4 for p=5 is 390625) */
    if (p > 5) {
        /* For p=7, verify C, D individually and Q pairwise differences */
        for (int i = 2; i < m; i++) {
            if (mat_det(mats[asgC[i]]) == 0 || mat_det(mats[asgD[i]]) == 0) return 0;
            Mat qi = mat_mul(mats[asgC[i]], mat_inv(mats[asgD[i]]));
            for (int j = i + 1; j < m; j++) {
                Mat qj = mat_mul(mats[asgC[j]], mat_inv(mats[asgD[j]]));
                if (mat_det(mat_sub(qi, qj)) == 0) return 0;
            }
        }
        return 1;
    }
    for (int t1 = 0; t1 < p; t1++)
    for (int t2 = 0; t2 < p; t2++)
    for (int s1 = 0; s1 < p; s1++)
    for (int s2 = 0; s2 < p; s2++) {
        if (!t1 && !t2 && !s1 && !s2) continue;
        int z_yw = (!t1 && !t2 ? 1 : 0) + (!s1 && !s2 ? 1 : 0);
        int lim = 3 - z_yw; /* max allowed zeros in J */
        /* For each x in F_p^2, count multiplicity of y = x*sig_j + t*C_j + s*D_j */
        for (int x1 = 0; x1 < p; x1++)
        for (int x2 = 0; x2 < p; x2++) {
            unsigned char h[MAXQ];
            memset(h, 0, q);
            for (int j = 0; j < m; j++) {
                Mat S = sig[j], C = mats[asgC[j]], D = mats[asgD[j]];
                int y1 = (x1 * S.a + x2 * S.c + t1 * C.a + t2 * C.c + s1 * D.a + s2 * D.c) % p;
                int y2 = (x1 * S.b + x2 * S.d + t1 * C.b + t2 * C.d + s1 * D.b + s2 * D.d) % p;
                if (++h[y1 * p + y2] > lim) return 0;
            }
        }
    }
    return 1;
}

static void dfs(int lvl, int depth) {
    if (stopped) return;
    hist[depth]++;
    nodes++;
    if (depth > max_depth_reached) max_depth_reached = depth;
    if (nodelimit && nodes > nodelimit) { stopped = 1; return; }
    if (timelimit > 0.0 && (nodes & 1023ULL) == 0 && now_sec() - t_start >= timelimit) {
        stopped = 3; return;
    }
    if (depth == m) {
        if (coupled_mode && !verify_coupled()) {
            /* Valid C and D individually, failed full 4-zero coupling */
            wipe_q[m]++;
            return;
        }
        sols++;
        if (sols <= 4) {
            printf("sol_C"); for (int j = 0; j < m; j++) printf(" %d", asgC[j]); printf("\n");
            if (coupled_mode) {
                printf("sol_D"); for (int j = 0; j < m; j++) printf(" %d", asgD[j]); printf("\n");
            }
            fflush(stdout);
        }
        if (maxsol && sols >= maxsol) stopped = 2;
        return;
    }

    int best = -1, bc = 1 << 30;
    for (int k = 0; k < m; k++) {
        if (asgC[k] < 0) {
            int cnt = popc_mask(domC[lvl][k]);
            if (cnt < bc) { bc = cnt; best = k; }
        }
    }
    if (bc == 0) return;

    int prev = n_asg;
    int i_arr[MAXM];
    for (int i = 0; i < prev; i++) i_arr[i] = order_seq[i];

    uint64_t ddC[MAXW];
    memcpy(ddC, domC[lvl][best], sizeof(uint64_t) * nw);
    for (int w = 0; w < nw; w++) {
        uint64_t wc = ddC[w];
        while (wc) {
            int b = __builtin_ctzll(wc);
            wc &= wc - 1;
            int c = (w << 6) + b;
            if (fixC_val[best] >= 0 && c != fixC_val[best]) continue;

            if (!place_one(domC, asgC, lvl + 1, best, c, prev, i_arr)) {
                wipe_c[depth + 1]++;
                asgC[best] = -1;
                continue;
            }
            if (!coupled_mode) {
                order_seq[n_asg++] = best;
                dfs(lvl + 1, depth + 1);
                n_asg--;
                asgC[best] = -1;
                if (stopped) return;
                continue;
            }
            /* Coupled: choose compatible D_best from domD[lvl][best] */
            uint64_t ddD[MAXW];
            memcpy(ddD, domD[lvl][best], sizeof(uint64_t) * nw);
            for (int w2 = 0; w2 < nw; w2++) {
                uint64_t wd = ddD[w2];
                while (wd) {
                    int b2 = __builtin_ctzll(wd);
                    wd &= wd - 1;
                    int d = (w2 << 6) + b2;
                    if (!check_q_compat(best, c, d, prev, i_arr)) {
                        wipe_q[depth + 1]++;
                        continue;
                    }
                    if (!place_one(domD, asgD, lvl + 1, best, d, prev, i_arr)) {
                        wipe_d[depth + 1]++;
                        asgD[best] = -1;
                        continue;
                    }
                    order_seq[n_asg++] = best;
                    dfs(lvl + 1, depth + 1);
                    n_asg--;
                    asgD[best] = -1;
                    if (stopped) { asgC[best] = -1; return; }
                }
            }
            asgC[best] = -1;
            if (stopped) return;
        }
    }
}

int main(int argc, char **argv) {
    for (int i = 0; i < MAXM; i++) fixC_val[i] = -1;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--mode") && i + 1 < argc) {
            i++;
            coupled_mode = !strcmp(argv[i], "coupled");
        } else if (!strcmp(argv[i], "--node-limit") && i + 1 < argc) nodelimit = strtoull(argv[++i], 0, 10);
        else if (!strcmp(argv[i], "--time-limit") && i + 1 < argc) timelimit = atof(argv[++i]);
        else if (!strcmp(argv[i], "--max-sol") && i + 1 < argc) maxsol = strtoull(argv[++i], 0, 10);
        else if (!strcmp(argv[i], "--fix-c") && i + 1 < argc) {
            int fk, fc;
            if (sscanf(argv[++i], "%d=%d", &fk, &fc) == 2 && fk >= 0 && fk < MAXM) fixC_val[fk] = fc;
        } else {
            fprintf(stderr, "unknown arg: %s\n", argv[i]); return 2;
        }
    }
    if (scanf("%d %d", &p, &m) != 2) return 1;
    q = p * p;
    for (int j = 0; j < m; j++) {
        int a, b, c, d;
        if (scanf("%d %d %d %d %d", &class_id[j], &a, &b, &c, &d) != 5) return 1;
        sig[j] = (Mat){(uint8_t)a, (uint8_t)b, (uint8_t)c, (uint8_t)d};
    }
    init_tables();
    for (int k = 0; k < m; k++) {
        asgC[k] = asgD[k] = -1;
        memcpy(domC[0][k], full_mask, sizeof(uint64_t) * nw);
        memcpy(domD[0][k], full_mask, sizeof(uint64_t) * nw);
    }
    n_asg = 0;
    int I = mat_idx(1, 0, 0, 1);
    t_start = now_sec();
    int i_arr[MAXM];
    int ok = place_one(domC, asgC, 1, 0, 0, 0, i_arr);
    if (coupled_mode) ok = ok && place_one(domD, asgD, 1, 0, 0, 0, i_arr);
    order_seq[n_asg++] = 0; i_arr[0] = 0;
    ok = ok && place_one(domC, asgC, 2, 1, 0, 1, i_arr);
    if (coupled_mode) ok = ok && place_one(domD, asgD, 2, 1, 0, 1, i_arr);
    order_seq[n_asg++] = 1; i_arr[1] = 1;
    ok = ok && place_one(domC, asgC, 3, 2, I, 2, i_arr);
    if (coupled_mode) {
        ok = ok && place_one(domD, asgD, 3, 2, I, 2, i_arr);
        Qmat[2] = mats[I];
    }
    order_seq[n_asg++] = 2;
    if (ok) dfs(3, 3);
    double elapsed = now_sec() - t_start;
    printf("mode=%s depths", coupled_mode ? "coupled" : "single");
    for (int d = 0; d <= m; d++) if (hist[d]) printf(" %d:%llu", d, hist[d]);
    printf("\n");
    printf("wipe_c"); for (int d = 0; d <= m; d++) if (wipe_c[d]) printf(" %d:%llu", d, wipe_c[d]); printf("\n");
    printf("wipe_d"); for (int d = 0; d <= m; d++) if (wipe_d[d]) printf(" %d:%llu", d, wipe_d[d]); printf("\n");
    printf("wipe_q"); for (int d = 0; d <= m; d++) if (wipe_q[d]) printf(" %d:%llu", d, wipe_q[d]); printf("\n");
    const char *st = stopped == 1 ? "limit" : stopped == 2 ? "stopped" : stopped == 3 ? "timelimit" : "done";
    printf("sols=%llu nodes=%llu max_depth=%d elapsed=%.3f status=%s\n", sols, nodes, max_depth_reached, elapsed, st);
    return 0;
}
