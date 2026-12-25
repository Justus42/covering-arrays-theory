/*
 * sa_hall25_ib.c -- High-speed Simulated Annealing / min-conflicts hunter
 * for non-inherited 24-arcs in Hall(25) Type Ib (625, {0, 650})
 * (and optionally Type IIb at any u).
 *
 * Fixes a non-collinear 3-secant (p1, p2, p3) on a PG(2,25)-line through D
 * (e.g. x=0 for Type Ib), guaranteeing that ANY energy-0 state is a
 * genuinely NON-INHERITED 24-arc in Hall(25)!
 *
 * Compile: gcc -O3 -Wall -Wextra sa_hall25_ib.c -lm -o sa_hall25_ib
 * Usage:   ./sa_hall25_ib <data.txt> <task_idx> <secs> <seed> <sol_out>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>

#define MAX_N 651
#define MAX_K 24
#define Q 25

static uint64_t rng_state;
static inline uint64_t rng_u64(void) {
    uint64_t x = rng_state; x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rng_state = x; return x;
}
static inline int rng_int(int b) { return (int)(rng_u64() % (uint64_t)b); }
static inline double rng_d(void) { return (rng_u64() >> 11) * (1.0 / 9007199254740992.0); }
static double now_sec(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static int g_N, g_Q, g_K;
static int g_lines[MAX_N][Q + 1];
static int g_J[MAX_N][MAX_N];
static int g_vis_pts[MAX_K][Q];
static int g_pt_to_line[MAX_N];

typedef struct {
    char kind[8], d_str[8];
    int u_pt, u_orb_len, d_orb_len, nreps, nval;
    int *p1, *p2, *p3, *rlen;
} Task;

/* Excess collinearity penalty: sum over lines ell of C(cnt[ell], 3) */
static inline int pen_add(int c) { return c >= 2 ? (c * (c - 1)) / 2 : 0; }

int main(int argc, char **argv) {
    if (argc < 6) return 1;
    FILE *fp = fopen(argv[1], "r"); if (!fp) return 1;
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
    Task *tasks = calloc(nt, sizeof(Task));
    for (int t = 0; t < nt; t++) {
        Task *tk = &tasks[t];
        if (fscanf(fp, "%7s %d %d %7s %d %d %d", tk->kind, &tk->u_pt, &tk->u_orb_len, tk->d_str, &tk->d_orb_len, &tk->nreps, &tk->nval) != 7) return 1;
        tk->p1 = malloc(tk->nreps*sizeof(int)); tk->p2 = malloc(tk->nreps*sizeof(int));
        tk->p3 = malloc(tk->nreps*sizeof(int)); tk->rlen = malloc(tk->nreps*sizeof(int));
        for (int r = 0; r < tk->nreps; r++) if (fscanf(fp, "%d %d %d %d", &tk->p1[r], &tk->p2[r], &tk->p3[r], &tk->rlen[r]) != 4) return 1;
    }
    fclose(fp);

    int tid = atoi(argv[2]);
    double secs = atof(argv[3]);
    rng_state = strtoull(argv[4], NULL, 10);
    FILE *sol_fp = fopen(argv[5], "w"); if (!sol_fp) return 1;

    Task *tk = &tasks[tid];
    int is_iib = (strcmp(tk->kind, "IIb") == 0);
    g_K = is_iib ? 23 : 24;
    const int *vis = is_iib ? vi : vb;
    for (int p = 0; p < g_N; p++) g_pt_to_line[p] = -1;
    for (int k = 0; k < g_K; k++) {
        int pos = 0;
        for (int i = 0; i <= Q; i++) {
            int p = g_lines[vis[k]][i];
            if (p < Q * Q) { g_vis_pts[k][pos++] = p; g_pt_to_line[p] = k; }
        }
    }

    double t0 = now_sec();
    int best_global = 1000000, found = 0, run = 0;
    int64_t total_steps = 0;
    int cnt[MAX_N];

    while (now_sec() - t0 < secs) {
        int rep = run % tk->nreps;
        int chosen[MAX_K];
        uint8_t fixed[MAX_K]; memset(fixed, 0, sizeof(fixed));
        int free_k[MAX_K], nf = 0;

        int p1 = tk->p1[rep], p2 = tk->p2[rep], p3 = tk->p3[rep];
        int l1 = g_pt_to_line[p1], l2 = g_pt_to_line[p2], l3 = g_pt_to_line[p3];
        fixed[l1] = fixed[l2] = fixed[l3] = 1;
        chosen[l1] = p1; chosen[l2] = p2; chosen[l3] = p3;
        for (int k = 0; k < g_K; k++) {
            if (!fixed[k]) {
                chosen[k] = g_vis_pts[k][rng_int(Q)];
                free_k[nf++] = k;
            }
        }
        memset(cnt, 0, sizeof(cnt));
        int extra_n = is_iib ? 1 : 0;
        int pts[MAX_K + 1];
        for (int k = 0; k < g_K; k++) pts[k] = chosen[k];
        if (is_iib) pts[g_K] = tk->u_pt;
        int np = g_K + extra_n;
        /* Count line multiplicities */
        int energy = 0;
        for (int i = 0; i < np; i++) {
            for (int j = i + 1; j < np; j++) {
                int ell = g_J[pts[i]][pts[j]];
                cnt[ell]++;
            }
        }
        /* cnt[ell] = C(m, 2); exact penalty = sum_ell (cnt[ell] - 1 if cnt[ell] > 1 else 0) */
        energy = 0;
        for (int ell = 0; ell < g_N; ell++) {
            if (cnt[ell] > 1) energy += (cnt[ell] - 1);
        }

        double T0 = 2.0, T1 = 0.15;
        int steps = 200000;
        for (int s = 0; s < steps; s++) {
            if (energy < best_global) {
                best_global = energy;
                printf("  [BEST] task=%d rep=%d energy=%d run=%d step=%d t=%.2fs\n",
                       tid, rep, energy, run, s, now_sec() - t0);
                fflush(stdout);
            }
            if (energy == 0) {
                found++;
                fprintf(sol_fp, "SOL task=%d kind=%s u=%d d=%s rep=%d",
                        tid, tk->kind, tk->u_pt, tk->d_str, rep);
                for (int k = 0; k < g_K; k++) fprintf(sol_fp, " %d", chosen[k]);
                fprintf(sol_fp, "\n");
                fflush(sol_fp);
                printf("  *** FOUND NON-INHERITED ARC! task=%d rep=%d total=%d ***\n", tid, rep, found);
                fflush(stdout);
                break;
            }
            double temp = T0 * pow(T1 / T0, (double)s / steps);
            int k = free_k[rng_int(nf)];
            int old_p = chosen[k];
            int new_p = g_vis_pts[k][rng_int(Q)];
            if (new_p == old_p) { total_steps++; continue; }

            int delta = 0;
            /* Remove old_p */
            for (int j = 0; j < np; j++) {
                if (j == k) continue;
                int ell = g_J[old_p][pts[j]];
                if (cnt[ell] > 1) delta--;
                cnt[ell]--;
            }
            /* Add new_p */
            for (int j = 0; j < np; j++) {
                if (j == k) continue;
                int ell = g_J[new_p][pts[j]];
                cnt[ell]++;
                if (cnt[ell] > 1) delta++;
            }

            if (delta <= 0 || rng_d() < exp(-delta / temp)) {
                chosen[k] = new_p;
                pts[k] = new_p;
                energy += delta;
            } else {
                /* Undo */
                for (int j = 0; j < np; j++) {
                    if (j == k) continue;
                    cnt[g_J[new_p][pts[j]]]--;
                    cnt[g_J[old_p][pts[j]]]++;
                }
            }
            total_steps++;
        }
        run++;
    }
    fclose(sol_fp);
    printf("SA DONE task=%d kind=%s u=%d d=%s runs=%d steps=%lld best_energy=%d found=%d time=%.2fs (%.0f s/s)\n",
           tid, tk->kind, tk->u_pt, tk->d_str, run, (long long)total_steps, best_global, found,
           now_sec() - t0, total_steps / (now_sec() - t0));
    return 0;
}
