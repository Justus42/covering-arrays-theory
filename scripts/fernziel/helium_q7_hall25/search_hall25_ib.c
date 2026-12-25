/*
 * search_hall25_ib.c -- Enhanced exact exhaustive solver for Hall(25)
 * non-inherited 24-arcs in Type Ib (625, {0, 650}) (and usable for Type IIb too!).
 *
 * Sound constraint propagation fixed-point loop at every node:
 *   1. Singleton unit propagation (|dom[k]| == 1 -> assign immediately).
 *   2. Common-conflict elimination for |dom[a]| in {2, 3, 4}:
 *        if a point r on line L_k is killed by EVERY candidate in dom[a],
 *        remove r from dom[k].
 *   3. Failed-literal probing (optional, controlled by max_probe_dom):
 *        if assigning candidate p in dom[a] wipes some other line L_b,
 *        remove p from dom[a].
 *
 * MRV branching with tie-breaking on earliest line.
 *
 * Compile: gcc -O3 -Wall -Wextra search_hall25_ib.c -o search_hall25_ib
 * Usage:   ./search_hall25_ib <data.txt> <task_idx> <sol_out> [shard] [nshards] [max_nodes] [probe_dom]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAX_N 651
#define MAX_K 24
#define Q 25

static double now_sec(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static int g_N, g_Q, g_K;
static int g_lines[MAX_N][Q + 1];
static int g_J[MAX_N][MAX_N];
static int g_vis_pts[MAX_K][Q];
static int g_pt_to_line[MAX_N], g_pt_to_pos[MAX_N];
static uint32_t g_line_mask[MAX_N][MAX_K];

static uint64_t g_nodes = 0, g_max_nodes = 0;
static int g_aborted = 0, g_probe_dom = 25;
static uint64_t g_sols_rep = 0;
static FILE *g_sol_fp = NULL;
static int g_cur_task = 0, g_cur_u = -1, g_cur_rep = 0;
static const char *g_cur_kind = "", *g_cur_d = "";

static void build_masks(int K, const int vis_idx[]) {
    g_K = K;
    for (int p = 0; p < g_N; p++) { g_pt_to_line[p] = -1; g_pt_to_pos[p] = -1; }
    for (int k = 0; k < K; k++) {
        int pos = 0;
        for (int i = 0; i <= Q; i++) {
            int p = g_lines[vis_idx[k]][i];
            if (p < Q * Q) {
                g_vis_pts[k][pos] = p;
                g_pt_to_line[p] = k;
                g_pt_to_pos[p] = pos;
                pos++;
            }
        }
    }
    memset(g_line_mask, 0, sizeof(g_line_mask));
    for (int ell = 0; ell < g_N; ell++) {
        for (int i = 0; i <= Q; i++) {
            int k = g_pt_to_line[g_lines[ell][i]];
            if (k >= 0) g_line_mask[ell][k] |= (1u << g_pt_to_pos[g_lines[ell][i]]);
        }
    }
}

/* Compute exact kill bitmask across unassigned lines caused by placing p */
static inline void compute_kill(int p, const int assigned[], int n_ass,
                                const uint8_t done[], uint32_t kill[MAX_K]) {
    for (int k = 0; k < g_K; k++) kill[k] = 0;
    for (int i = 0; i < n_ass; i++) {
        const uint32_t *lm = g_line_mask[g_J[p][assigned[i]]];
        for (int k = 0; k < g_K; k++) {
            if (!done[k]) kill[k] |= lm[k];
        }
    }
}

/* Assign point p on line lk and forward-check against currently assigned points */
static inline int assign_and_fc(int lk, int p, int assigned[], int *n_ass,
                                uint8_t done[], int chosen[], uint32_t dom[]) {
    for (int i = 0; i < *n_ass; i++) {
        const uint32_t *lm = g_line_mask[g_J[p][assigned[i]]];
        for (int k = 0; k < g_K; k++) {
            if (!done[k] && k != lk) {
                dom[k] &= ~lm[k];
                if (dom[k] == 0) return 0;
            }
        }
    }
    done[lk] = 1;
    chosen[lk] = p;
    assigned[(*n_ass)++] = p;
    return 1;
}

/* Sound fixed-point propagation loop; returns 0 on contradiction, 1 if consistent */
static int propagate(int assigned[], int *n_ass, uint8_t done[], int chosen[], uint32_t dom[], int depth_flag) {
    int changed = 1;
    while (changed) {
        changed = 0;
        /* 1. Unit propagation (singletons) */
        for (int k = 0; k < g_K; k++) {
            if (done[k]) continue;
            uint32_t m = dom[k];
            if (m == 0) return 0;
            if ((m & (m - 1)) == 0) {
                int p = g_vis_pts[k][__builtin_ctz(m)];
                if (!assign_and_fc(k, p, assigned, n_ass, done, chosen, dom)) return 0;
                changed = 1;
            }
        }
        if (changed) continue;

        /* 2. Common-kill + failed-literal probing on small domains */
        int pmax = depth_flag ? g_probe_dom : 4;
        if (pmax < 2) continue;
        for (int a = 0; a < g_K; a++) {
            if (done[a]) continue;
            int cnt = __builtin_popcount(dom[a]);
            if (cnt > pmax) continue;
            uint32_t m = dom[a];
            uint32_t common[MAX_K];
            int first = 1;
            uint32_t kill[MAX_K];
            while (m) {
                int pos = __builtin_ctz(m);
                m &= m - 1;
                int p = g_vis_pts[a][pos];
                compute_kill(p, assigned, *n_ass, done, kill);
                int wipes = 0;
                for (int k = 0; k < g_K; k++) {
                    if (!done[k] && k != a && (dom[k] & ~kill[k]) == 0) {
                        wipes = 1; break;
                    }
                }
                if (wipes) {
                    /* Failed literal! p cannot be chosen */
                    dom[a] &= ~(1u << pos);
                    if (dom[a] == 0) return 0;
                    changed = 1;
                } else {
                    if (first) {
                        for (int k = 0; k < g_K; k++) common[k] = kill[k];
                        first = 0;
                    } else {
                        for (int k = 0; k < g_K; k++) common[k] &= kill[k];
                    }
                }
            }
            if (first) return 0; /* all candidates wiped! */
            /* Apply common-kill intersection */
            for (int k = 0; k < g_K; k++) {
                if (!done[k] && k != a && common[k]) {
                    uint32_t nd = dom[k] & ~common[k];
                    if (nd != dom[k]) {
                        if (nd == 0) return 0;
                        dom[k] = nd;
                        changed = 1;
                    }
                }
            }
            if (changed) break; /* restart to immediately unit-propagate! */
        }
    }
    return 1;
}

static void dfs(int depth, const uint32_t in_dom[], const int in_ass[], int in_nass,
                const uint8_t in_done[], const int in_chosen[]) {
    if (g_max_nodes && g_nodes >= g_max_nodes) { g_aborted = 1; return; }
    g_nodes++;

    uint32_t dom[MAX_K];
    int assigned[MAX_K + 4];
    uint8_t done[MAX_K];
    int chosen[MAX_K];
    memcpy(dom, in_dom, sizeof(uint32_t) * g_K);
    memcpy(assigned, in_ass, sizeof(int) * in_nass);
    int n_ass = in_nass;
    memcpy(done, in_done, sizeof(uint8_t) * g_K);
    memcpy(chosen, in_chosen, sizeof(int) * g_K);

    /* Full probing near top or on small domains */
    if (!propagate(assigned, &n_ass, done, chosen, dom, depth <= 8)) return;

    /* Count remaining unassigned lines & pick MRV */
    int pick_k = -1, best_c = Q + 1, rem = 0;
    for (int k = 0; k < g_K; k++) {
        if (done[k]) continue;
        rem++;
        int c = __builtin_popcount(dom[k]);
        if (c == 0) return;
        if (c < best_c) { best_c = c; pick_k = k; }
    }
    if (rem == 0) {
        g_sols_rep++;
        if (g_sol_fp) {
            fprintf(g_sol_fp, "SOL task=%d kind=%s u=%d d=%s rep=%d",
                    g_cur_task, g_cur_kind, g_cur_u, g_cur_d, g_cur_rep);
            for (int k = 0; k < g_K; k++) fprintf(g_sol_fp, " %d", chosen[k]);
            fprintf(g_sol_fp, "\n");
            fflush(g_sol_fp);
        }
        return;
    }

    uint32_t cand = dom[pick_k];
    while (cand && !g_aborted) {
        int pos = __builtin_ctz(cand);
        cand &= cand - 1;
        int p = g_vis_pts[pick_k][pos];

        uint32_t ndom[MAX_K];
        int nass_arr[MAX_K + 4];
        uint8_t ndone[MAX_K];
        int nchosen[MAX_K];
        memcpy(ndom, dom, sizeof(uint32_t) * g_K);
        memcpy(nass_arr, assigned, sizeof(int) * n_ass);
        int nn = n_ass;
        memcpy(ndone, done, sizeof(uint8_t) * g_K);
        memcpy(nchosen, chosen, sizeof(int) * g_K);

        if (assign_and_fc(pick_k, p, nass_arr, &nn, ndone, nchosen, ndom)) {
            dfs(depth + 1, ndom, nass_arr, nn, ndone, nchosen);
        }
    }
}

typedef struct {
    char kind[8], d_str[8];
    int u_pt, u_orb_len, d_orb_len, nreps, nval;
    int *p1, *p2, *p3, *rlen;
} Task;

static int solve_rep(int u_pt, int p1, int p2, int p3, int is_iib) {
    uint32_t dom[MAX_K];
    uint32_t full = (1u << Q) - 1;
    int assigned[MAX_K + 4], chosen[MAX_K], n_ass = 0;
    uint8_t done[MAX_K];
    for (int k = 0; k < g_K; k++) { dom[k] = full; done[k] = 0; chosen[k] = -1; }
    g_nodes = 0; g_aborted = 0; g_sols_rep = 0;

    int init_pts[4], n_init = 0;
    if (is_iib) init_pts[n_init++] = u_pt;
    init_pts[n_init++] = p1; init_pts[n_init++] = p2; init_pts[n_init++] = p3;

    for (int i = 0; i < n_init; i++) {
        int p = init_pts[i];
        int lk = g_pt_to_line[p];
        if (lk >= 0) {
            if (done[lk] || !(dom[lk] & (1u << g_pt_to_pos[p]))) return 0;
            if (!assign_and_fc(lk, p, assigned, &n_ass, done, chosen, dom)) return 0;
        } else {
            for (int j = 0; j < n_ass; j++) {
                const uint32_t *lm = g_line_mask[g_J[p][assigned[j]]];
                for (int k = 0; k < g_K; k++) if (!done[k]) { dom[k] &= ~lm[k]; if (dom[k] == 0) return 0; }
            }
            assigned[n_ass++] = p;
        }
    }
    dfs(3, dom, assigned, n_ass, done, chosen);
    return g_aborted ? -1 : (int)g_sols_rep;
}

int main(int argc, char **argv) {
    if (argc < 4) return 1;
    FILE *fp = fopen(argv[1], "r"); if (!fp) { perror("fopen"); return 1; }
    if (fscanf(fp, "%d %d", &g_N, &g_Q) != 2) return 1;
    memset(g_J, -1, sizeof(g_J));
    for (int li = 0; li < g_N; li++) {
        for (int i = 0; i <= Q; i++) if (fscanf(fp, "%d", &g_lines[li][i]) != 1) return 1;
        for (int i = 0; i <= Q; i++) for (int j = i + 1; j <= Q; j++)
            g_J[g_lines[li][i]][g_lines[li][j]] = g_J[g_lines[li][j]][g_lines[li][i]] = li;
    }
    int ki, vi[23], kb, vb[24];
    if (fscanf(fp, "%d", &ki) != 1) return 1;
    for (int i = 0; i < 23; i++) if (fscanf(fp, "%d", &vi[i]) != 1) return 1;
    if (fscanf(fp, "%d", &kb) != 1) return 1;
    for (int i = 0; i < 24; i++) if (fscanf(fp, "%d", &vb[i]) != 1) return 1;
    int nt; if (fscanf(fp, "%d", &nt) != 1) return 1;
    Task *tasks = (Task *)calloc((size_t)nt, sizeof(Task));
    for (int t = 0; t < nt; t++) {
        Task *tk = &tasks[t];
        if (fscanf(fp, "%7s %d %d %7s %d %d %d", tk->kind, &tk->u_pt, &tk->u_orb_len, tk->d_str, &tk->d_orb_len, &tk->nreps, &tk->nval) != 7) return 1;
        tk->p1 = malloc(tk->nreps*sizeof(int)); tk->p2 = malloc(tk->nreps*sizeof(int));
        tk->p3 = malloc(tk->nreps*sizeof(int)); tk->rlen = malloc(tk->nreps*sizeof(int));
        for (int r = 0; r < tk->nreps; r++) if (fscanf(fp, "%d %d %d %d", &tk->p1[r], &tk->p2[r], &tk->p3[r], &tk->rlen[r]) != 4) return 1;
    }
    fclose(fp);

    int tid = atoi(argv[2]);
    g_sol_fp = fopen(argv[3], "w"); if (!g_sol_fp) return 1;
    int shard = (argc > 4) ? atoi(argv[4]) : 0;
    int nshards = (argc > 5) ? atoi(argv[5]) : 1;
    g_max_nodes = (argc > 6) ? strtoull(argv[6], NULL, 10) : 0ULL;
    g_probe_dom = (argc > 7) ? atoi(argv[7]) : 25;

    Task *tk = &tasks[tid];
    int is_iib = (strcmp(tk->kind, "IIb") == 0);
    build_masks(is_iib ? 23 : 24, is_iib ? vi : vb);
    g_cur_task = tid; g_cur_u = tk->u_pt; g_cur_kind = tk->kind; g_cur_d = tk->d_str;

    double t0 = now_sec();
    uint64_t tot_n = 0; int tot_s = 0, tot_a = 0, tot_d = 0;
    for (int r = shard; r < tk->nreps; r += nshards) {
        g_cur_rep = r;
        double tr = now_sec();
        int rc = solve_rep(tk->u_pt, tk->p1[r], tk->p2[r], tk->p3[r], is_iib);
        tot_n += g_nodes;
        if (rc < 0) tot_a++; else { tot_s += rc; tot_d++; }
        printf("  rep %2d/%d: rc=%d sols=%llu nodes=%llu time=%.3fs\n",
               r, tk->nreps, rc, (unsigned long long)g_sols_rep, (unsigned long long)g_nodes, now_sec()-tr);
        fflush(stdout);
    }
    printf("TASK %2d %-3s u=%3d d=%-3s shard=%d/%d: done=%d aborted=%d sols=%d nodes=%llu time=%.3fs probe=%d\n",
           tid, tk->kind, tk->u_pt, tk->d_str, shard, nshards, tot_d, tot_a, tot_s,
           (unsigned long long)tot_n, now_sec()-t0, g_probe_dom);
    fclose(g_sol_fp);
    return 0;
}
