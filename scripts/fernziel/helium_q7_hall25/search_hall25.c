/*
 * search_hall25.c -- Exact exhaustive backtracking solver for non-inherited
 * 24-arcs in Hall(25), Type IIb (625, {0, 1}) and Type Ib (625, {0, 650}).
 *
 * Uses exact incidence matrix J[651][651] and symmetry-reduced canonical
 * 3-secant triples from prep_hall25.py.
 *
 * Propagation:
 *   Each visible affine line L_k (k = 0..K-1, K=23 for IIb, K=24 for Ib)
 *   has 25 affine points stored in a single uint32_t bitmask dom[k].
 *   When assigning point p on L_i:
 *     - For each already-assigned point q (including u_pt if IIb):
 *       line ell = J[p][q] forbids all other points on ell across every
 *       unassigned visible line L_k (single bitwise AND per unassigned line!).
 *     - Minimum Remaining Values (MRV) branching picks the unassigned line
 *       with the smallest popcount(dom[k]), tie-breaking by max conflict count.
 *   Bonus fast lookahead (enabled via --lc):
 *     - For each candidate p in dom[k], check that placing p leaves NO empty
 *       domain (single-step forward check / domain wiping) -> catches dead ends
 *       1 level earlier with tiny cost!
 *
 * Compile: gcc -O3 -Wall -Wextra search_hall25.c -o search_hall25
 * Usage:   ./search_hall25 <hall25_data.txt> <task_idx|all> <sol_out> [shard] [nshards] [max_nodes_per_rep]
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
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static int g_N, g_Q;
static int g_lines[MAX_N][Q + 1];
static int g_J[MAX_N][MAX_N];

/* Active problem setup */
static int g_K;                  /* 23 (IIb) or 24 (Ib) */
static int g_vis_lines[MAX_K];
static int g_vis_pts[MAX_K][Q];  /* point IDs on each visible line (affine only) */
static int g_pt_to_line[MAX_N];  /* -1 if not on a visible line, else 0..K-1 */
static int g_pt_to_pos[MAX_N];   /* 0..24 position inside visible line */
static uint32_t g_line_mask[MAX_N][MAX_K]; /* line_mask[ell][k] = bitmask of visible points of ell on line k */

/* Exact search state */
static int g_assigned_pts[MAX_K + 4];
static int g_n_assigned = 0;
static uint8_t g_line_done[MAX_K];
static int g_chosen_pt[MAX_K];

static uint64_t g_nodes = 0;
static uint64_t g_max_nodes = 0;
static int g_aborted = 0;
static uint64_t g_sols_rep = 0;
static FILE *g_sol_fp = NULL;
static int g_cur_task = 0;
static int g_cur_u = -1;
static int g_cur_rep = 0;
static const char *g_cur_kind = "";
static const char *g_cur_d = "";
static int g_enable_lc = 0;

static void build_masks(int K, const int vis_idx[]) {
    g_K = K;
    for (int p = 0; p < g_N; p++) { g_pt_to_line[p] = -1; g_pt_to_pos[p] = -1; }
    for (int k = 0; k < K; k++) {
        g_vis_lines[k] = vis_idx[k];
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
        if (pos != Q) { fprintf(stderr, "Bad visible line %d pos=%d\n", vis_idx[k], pos); exit(1); }
    }
    memset(g_line_mask, 0, sizeof(g_line_mask));
    for (int ell = 0; ell < g_N; ell++) {
        for (int i = 0; i <= Q; i++) {
            int p = g_lines[ell][i];
            int k = g_pt_to_line[p];
            if (k >= 0) {
                g_line_mask[ell][k] |= (1u << g_pt_to_pos[p]);
            }
        }
    }
}

/* Check if placing point p (on unassigned line pick_k) wipes any other unassigned line */
static inline int would_wipe(int p, const uint32_t dom[MAX_K], int pick_k) {
    uint32_t wipe[MAX_K];
    for (int k = 0; k < g_K; k++) wipe[k] = 0;
    for (int i = 0; i < g_n_assigned; i++) {
        int q = g_assigned_pts[i];
        int ell = g_J[p][q];
        const uint32_t *lm = g_line_mask[ell];
        for (int k = 0; k < g_K; k++) {
            if (!g_line_done[k] && k != pick_k) wipe[k] |= lm[k];
        }
    }
    for (int k = 0; k < g_K; k++) {
        if (!g_line_done[k] && k != pick_k) {
            if ((dom[k] & ~wipe[k]) == 0) return 1;
        }
    }
    return 0;
}

static void dfs(int depth, uint32_t dom[MAX_K]) {
    if (g_max_nodes && g_nodes >= g_max_nodes) { g_aborted = 1; return; }
    g_nodes++;

    if (depth == g_K) {
        g_sols_rep++;
        if (g_sol_fp) {
            fprintf(g_sol_fp, "SOL task=%d kind=%s u=%d d=%s rep=%d",
                    g_cur_task, g_cur_kind, g_cur_u, g_cur_d, g_cur_rep);
            for (int k = 0; k < g_K; k++) fprintf(g_sol_fp, " %d", g_chosen_pt[k]);
            fprintf(g_sol_fp, "\n");
            fflush(g_sol_fp);
        }
        return;
    }

    /* MRV selection */
    int pick_k = -1, best_c = Q + 1;
    for (int k = 0; k < g_K; k++) {
        if (g_line_done[k]) continue;
        int c = __builtin_popcount(dom[k]);
        if (c == 0) return;
        if (c < best_c) {
            best_c = c;
            pick_k = k;
            if (c == 1) break;
        }
    }

    uint32_t cand = dom[pick_k];
    /* Optional 1-step forward-checking filter on MRV line (and singleton forcing!) */
    if (g_enable_lc && best_c > 1 && depth <= g_K - 2) {
        uint32_t filt = cand;
        while (filt) {
            int pos = __builtin_ctz(filt);
            filt &= filt - 1;
            int p = g_vis_pts[pick_k][pos];
            if (would_wipe(p, dom, pick_k)) {
                cand &= ~(1u << pos);
            }
        }
        if (cand == 0) return;
    }

    g_line_done[pick_k] = 1;
    while (cand && !g_aborted) {
        int pos = __builtin_ctz(cand);
        cand &= cand - 1;
        int p = g_vis_pts[pick_k][pos];

        uint32_t ndom[MAX_K];
        for (int k = 0; k < g_K; k++) ndom[k] = dom[k];

        int dead = 0;
        for (int i = 0; i < g_n_assigned; i++) {
            int q = g_assigned_pts[i];
            int ell = g_J[p][q];
            const uint32_t *lm = g_line_mask[ell];
            for (int k = 0; k < g_K; k++) {
                if (!g_line_done[k]) {
                    ndom[k] &= ~lm[k];
                    if (ndom[k] == 0) { dead = 1; break; }
                }
            }
            if (dead) break;
        }

        if (!dead) {
            g_chosen_pt[pick_k] = p;
            g_assigned_pts[g_n_assigned++] = p;
            dfs(depth + 1, ndom);
            g_n_assigned--;
        }
    }
    g_line_done[pick_k] = 0;
}

typedef struct {
    char kind[8];
    int u_pt, u_orb_len, d_orb_len, nreps, nval;
    char d_str[8];
    int *p1, *p2, *p3, *rlen;
} Task;

static int solve_rep(int u_pt, int p1, int p2, int p3, int is_iib) {
    uint32_t dom[MAX_K];
    uint32_t full = (1u << Q) - 1;
    for (int k = 0; k < g_K; k++) { dom[k] = full; g_line_done[k] = 0; g_chosen_pt[k] = -1; }
    g_n_assigned = 0;
    g_nodes = 0;
    g_aborted = 0;
    g_sols_rep = 0;

    int init_pts[4];
    int n_init = 0;
    if (is_iib) init_pts[n_init++] = u_pt;
    init_pts[n_init++] = p1;
    init_pts[n_init++] = p2;
    init_pts[n_init++] = p3;

    /* Assign initial points */
    int depth = 0;
    for (int i = 0; i < n_init; i++) {
        int p = init_pts[i];
        int lk = g_pt_to_line[p];
        if (lk >= 0) {
            if (g_line_done[lk]) return 0; /* two points on same visible line */
            if (!(dom[lk] & (1u << g_pt_to_pos[p]))) return 0;
            g_line_done[lk] = 1;
            g_chosen_pt[lk] = p;
            depth++;
        }
        /* Propagate against all previously added init_pts */
        for (int j = 0; j < g_n_assigned; j++) {
            int ell = g_J[p][g_assigned_pts[j]];
            for (int k = 0; k < g_K; k++) {
                if (!g_line_done[k]) {
                    dom[k] &= ~g_line_mask[ell][k];
                    if (dom[k] == 0) return 0;
                }
            }
        }
        g_assigned_pts[g_n_assigned++] = p;
    }

    dfs(depth, dom);
    return g_aborted ? -1 : (int)g_sols_rep;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "Usage: %s <data.txt> <task_idx|all> <sol_out> [shard] [nshards] [max_nodes] [lc=0|1]\n", argv[0]);
        return 1;
    }
    const char *data_path = argv[1];
    const char *task_sel = argv[2];
    const char *sol_path = argv[3];
    int shard = (argc > 4) ? atoi(argv[4]) : 0;
    int nshards = (argc > 5) ? atoi(argv[5]) : 1;
    g_max_nodes = (argc > 6) ? strtoull(argv[6], NULL, 10) : 0ULL;
    g_enable_lc = (argc > 7) ? atoi(argv[7]) : 0;

    FILE *fp = fopen(data_path, "r");
    if (!fp) { perror("fopen data"); return 1; }
    if (fscanf(fp, "%d %d", &g_N, &g_Q) != 2 || g_N != MAX_N || g_Q != Q) {
        fprintf(stderr, "Bad header\n"); return 1;
    }
    memset(g_J, -1, sizeof(g_J));
    for (int li = 0; li < g_N; li++) {
        for (int i = 0; i <= Q; i++) {
            if (fscanf(fp, "%d", &g_lines[li][i]) != 1) { fprintf(stderr, "Bad line %d\n", li); return 1; }
        }
        for (int i = 0; i <= Q; i++) {
            for (int j = i + 1; j <= Q; j++) {
                g_J[g_lines[li][i]][g_lines[li][j]] = li;
                g_J[g_lines[li][j]][g_lines[li][i]] = li;
            }
        }
    }
    int k_iib, vis_iib[23];
    if (fscanf(fp, "%d", &k_iib) != 1 || k_iib != 23) return 1;
    for (int i = 0; i < 23; i++) if (fscanf(fp, "%d", &vis_iib[i]) != 1) return 1;
    int k_ib, vis_ib[24];
    if (fscanf(fp, "%d", &k_ib) != 1 || k_ib != 24) return 1;
    for (int i = 0; i < 24; i++) if (fscanf(fp, "%d", &vis_ib[i]) != 1) return 1;

    int ntasks;
    if (fscanf(fp, "%d", &ntasks) != 1) return 1;
    Task *tasks = (Task *)calloc((size_t)ntasks, sizeof(Task));
    for (int t = 0; t < ntasks; t++) {
        Task *tk = &tasks[t];
        if (fscanf(fp, "%7s %d %d %7s %d %d %d",
                   tk->kind, &tk->u_pt, &tk->u_orb_len, tk->d_str, &tk->d_orb_len, &tk->nreps, &tk->nval) != 7) {
            fprintf(stderr, "Bad task header %d\n", t); return 1;
        }
        tk->p1 = (int *)malloc((size_t)tk->nreps * sizeof(int));
        tk->p2 = (int *)malloc((size_t)tk->nreps * sizeof(int));
        tk->p3 = (int *)malloc((size_t)tk->nreps * sizeof(int));
        tk->rlen = (int *)malloc((size_t)tk->nreps * sizeof(int));
        for (int r = 0; r < tk->nreps; r++) {
            if (fscanf(fp, "%d %d %d %d", &tk->p1[r], &tk->p2[r], &tk->p3[r], &tk->rlen[r]) != 4) return 1;
        }
    }
    fclose(fp);

    g_sol_fp = fopen(sol_path, "w");
    if (!g_sol_fp) { perror("fopen sol"); return 1; }

    int t_start = 0, t_end = ntasks;
    if (strcmp(task_sel, "all") != 0) {
        t_start = atoi(task_sel);
        t_end = t_start + 1;
    }

    double t_all = now_sec();
    for (int t = t_start; t < t_end; t++) {
        Task *tk = &tasks[t];
        int is_iib = (strcmp(tk->kind, "IIb") == 0);
        if (is_iib) build_masks(23, vis_iib);
        else build_masks(24, vis_ib);

        g_cur_task = t;
        g_cur_u = tk->u_pt;
        g_cur_kind = tk->kind;
        g_cur_d = tk->d_str;

        double tt = now_sec();
        uint64_t tot_nodes = 0;
        int tot_sols = 0, tot_aborted = 0, tot_done = 0;
        for (int r = shard; r < tk->nreps; r += nshards) {
            g_cur_rep = r;
            int rc = solve_rep(tk->u_pt, tk->p1[r], tk->p2[r], tk->p3[r], is_iib);
            tot_nodes += g_nodes;
            if (rc < 0) tot_aborted++;
            else { tot_sols += rc; tot_done++; }
        }
        double dt = now_sec() - tt;
        printf("TASK %2d %-3s u=%3d (orb=%d) d=%-3s (orb=%d) shard=%d/%d: done=%d aborted=%d sols=%d nodes=%llu time=%.3fs (%.0f n/s) lc=%d\n",
               t, tk->kind, tk->u_pt, tk->u_orb_len, tk->d_str, tk->d_orb_len,
               shard, nshards, tot_done, tot_aborted, tot_sols,
               (unsigned long long)tot_nodes, dt, dt > 0 ? tot_nodes / dt : 0.0, g_enable_lc);
        fflush(stdout);
    }
    fclose(g_sol_fp);
    printf("TOTAL time=%.3fs\n", now_sec() - t_all);
    return 0;
}
