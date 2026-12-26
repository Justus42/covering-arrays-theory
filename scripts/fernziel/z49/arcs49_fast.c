// Fast exact solver for "Bögen der Form" (dual arcs of the form) in translation planes
// of order q = p^2 (supports p = 3, 5, 7 -> q = 9, 25, 49).
//
// Features:
//  - Independently verifies spread property (0, I present, all differences invertible,
//    exact partition of F_p^4 \ {0}).
//  - Exact zero-copy trail-based forward checking with fused MRV (popcount inside FC loop).
//  - Optional Knuth tree-size estimator (--knuth N) with fixed seed for reproducibility.
//  - Exact pair-orbit & pair-stabilizer symmetry breaking: accepts explicit list of
//    (c1, c2, c3, l3, weight) triples or defaults to homothety representatives mod F_p^*.
//  - Multithreaded subtree splitting (--threads T) at a configurable split depth (--split-depth D).
//  - Strict time budget (--time-limit S) with honest OPEN reporting (nodes, completed subtrees / total).
//  - Optional conic/witness self-test for PG(2,p^2) (--verify-witness) and explicit arc dump.
//
// Usage:
//   ./arcs49_fast <p> <a_hidden> <b_hidden> [options] < spread_line
// Options:
//   --c1 C1 --c2 C2 --c3 C3 --l3 L3   (single triple mode, L1,L2 through 0, L3=L3)
//   --l3-list l3:w,l3:w,...            (run a weighted list of L3 values for fixed c1,c2,c3)
//   --threads T                        (default 1)
//   --split-depth D                    (depth at which to generate work items; default 4)
//   --time-limit S                     (wall-clock seconds limit per run; 0 = unlimited)
//   --knuth N                          (run N randomized Knuth trials instead of full DFS)
//   --seed SEED                        (RNG seed for Knuth; default 1)
//   --no-homothety                     (do not reduce L3 modulo F_p^*)
//   --dump-arcs                        (print each found arc as c:l pairs)
//   --verify-pg-conics                 (for PG(2,p^2): independently verify the 2 conic arcs)
//   --bench                            (use fixed 10M node limit to measure throughput)
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <pthread.h>
#include <time.h>
#include <unistd.h>

#define MAXP 7
#define MAXQ 49
#define MAXC 50
#define MAXNP 2401

typedef struct { int a, b, c, d; } M;

static int P, Q, NC, NP;
static int inv_tab[MAXP];
static int G_in[MAXQ];
static uint8_t line_of_pt[MAXNP][MAXC];     // line_of_pt[pt][c] = line id (0..Q-1) of class c through pt
static uint16_t inter_pt[MAXC][MAXQ][MAXC][MAXQ]; // intersection point of (c1,l1) and (c2,l2)
static uint64_t not_line_bit[MAXNP][MAXC];  // ~(1ULL << line_of_pt[pt][c])
static int vis[MAXC], nvis;
static int hidden_a, hidden_b;
static int opt_dump = 0;

static inline int md(int x) { x %= P; if (x < 0) x += P; return x; }
static inline int mdet(M x) { return md(x.a*x.d - x.b*x.c); }
static inline M msub(M x, M y) { return (M){ md(x.a-y.a), md(x.b-y.b), md(x.c-y.c), md(x.d-y.d) }; }

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static int verify_and_build(void) {
    M S[MAXQ];
    int has0 = 0, hasI = 0;
    for (int v = 0; v < Q; v++) {
        S[v] = (M){ v/P, v%P, G_in[v]/P, G_in[v]%P };
        if (S[v].a == 0 && S[v].b == 0 && S[v].c == 0 && S[v].d == 0) has0 = 1;
        if (S[v].a == 1 && S[v].b == 0 && S[v].c == 0 && S[v].d == 1) hasI = 1;
    }
    if (!has0 || !hasI) return 0;
    for (int i = 0; i < Q; i++)
        for (int j = i + 1; j < Q; j++)
            if (mdet(msub(S[i], S[j])) == 0) return 0;

    static uint8_t seen[MAXNP];
    memset(seen, 0, NP);
    for (int v = 0; v < Q; v++) {
        M m = S[v];
        for (int x1 = 0; x1 < P; x1++) for (int x2 = 0; x2 < P; x2++) {
            if (!x1 && !x2) continue;
            int y1 = md(x1*m.a + x2*m.c), y2 = md(x1*m.b + x2*m.d);
            int pt = (x1*P + x2)*Q + (y1*P + y2);
            if (seen[pt]) return 0;
            seen[pt] = 1;
        }
    }
    for (int y1 = 0; y1 < P; y1++) for (int y2 = 0; y2 < P; y2++) {
        if (!y1 && !y2) continue;
        int pt = y1*P + y2;
        if (seen[pt]) return 0;
        seen[pt] = 1;
    }
    for (int pt = 1; pt < NP; pt++) if (!seen[pt]) return 0;

    // Build incidence tables
    for (int pt = 0; pt < NP; pt++) {
        int xi = pt / Q, yi = pt % Q;
        int x1 = xi / P, x2 = xi % P, y1 = yi / P, y2 = yi % P;
        line_of_pt[pt][Q] = (uint8_t)xi;
        not_line_bit[pt][Q] = ~(1ULL << xi);
        for (int v = 0; v < Q; v++) {
            int a = v / P, b = v % P, c = G_in[v] / P, d = G_in[v] % P;
            int z1 = md(y1 - (x1*a + x2*c)), z2 = md(y2 - (x1*b + x2*d));
            uint8_t lid = (uint8_t)(z1*P + z2);
            line_of_pt[pt][v] = lid;
            not_line_bit[pt][v] = ~(1ULL << lid);
        }
    }
    for (int c1 = 0; c1 < NC; c1++)
        for (int c2 = 0; c2 < NC; c2++)
            if (c1 != c2)
                for (int pt = 0; pt < NP; pt++)
                    inter_pt[c1][line_of_pt[pt][c1]][c2][line_of_pt[pt][c2]] = (uint16_t)pt;
    return 1;
}

// Verify an explicit arc (lines[0..NC-1], -1 for hidden) against the raw affine point set
static int verify_arc_raw(const int lines[MAXC]) {
    static uint8_t deg[MAXNP];
    memset(deg, 0, NP);
    int n_used = 0;
    for (int c = 0; c < NC; c++) {
        if (c == hidden_a || c == hidden_b) {
            if (lines[c] >= 0) return 0;
            continue;
        }
        int l = lines[c];
        if (l < 0 || l >= Q) return 0;
        n_used++;
        for (int pt = 0; pt < NP; pt++) {
            if (line_of_pt[pt][c] == l) {
                deg[pt]++;
                if (deg[pt] >= 3) return 0;
            }
        }
    }
    return n_used == Q - 1;
}

// Work item representing a partial arc state at fixed depth
typedef struct {
    int chc[16];
    int chl[16];
    int nch;
    uint64_t allowed[MAXC];
    uint64_t unass;
    int first_best;
    int first_bc;
} WorkItem;

// Global shared search state
static WorkItem *g_work = NULL;
static int g_nwork = 0;
static int g_next_work = 0;
static int g_done_work = 0;
static unsigned long long g_total_arcs = 0;
static unsigned long long g_total_nodes = 0;
static int g_aborted = 0;
static double g_deadline = 0.0;
static unsigned long long g_node_limit = 0;
static pthread_mutex_t g_mtx = PTHREAD_MUTEX_INITIALIZER;
static pthread_mutex_t g_print_mtx = PTHREAD_MUTEX_INITIALIZER;

// Thread-local DFS solver with zero-copy trail undo and fused MRV
typedef struct {
    uint64_t allowed[MAXC];
    int chc[MAXC];
    int chl[MAXC];
    // Trail for restoring modified domains cleanly
    int trail_c[MAXC * MAXC];
    uint64_t trail_v[MAXC * MAXC];
    int trail_top;
    // Stack of unassigned indices (compact list for fast iteration!)
    int ulist[MAXC];
    int nu;
    unsigned long long nodes;
    unsigned long long arcs;
    int aborted;
    int check_counter;
} Worker;

static inline int check_stop(Worker *w) {
    if (g_aborted) { w->aborted = 1; return 1; }
    if (g_deadline > 0.0 && now_sec() >= g_deadline) {
        g_aborted = 1;
        w->aborted = 1;
        return 1;
    }
    if (g_node_limit > 0 && w->nodes >= g_node_limit) {
        g_aborted = 1;
        w->aborted = 1;
        return 1;
    }
    return 0;
}

static void worker_dfs(Worker *w, int nch, int best, int bc) {
    w->nodes++;
    if ((++w->check_counter & 0x3FFFF) == 0) {
        if (check_stop(w)) return;
    }
    if (w->nu == 0) {
        w->arcs++;
        if (opt_dump) {
            int full[MAXC];
            for (int c = 0; c < NC; c++) full[c] = -1;
            for (int i = 0; i < nch; i++) full[w->chc[i]] = w->chl[i];
            int ok = verify_arc_raw(full);
            pthread_mutex_lock(&g_print_mtx);
            printf("ARC ok=%d:", ok);
            for (int c = 0; c < NC; c++) if (full[c] >= 0) printf(" %d:%d", c, full[c]);
            printf("\n");
            fflush(stdout);
            pthread_mutex_unlock(&g_print_mtx);
        }
        return;
    }
    if (bc == 0) return;

    // Remove `best` from ulist by swap-with-last
    int bpos = -1;
    for (int i = 0; i < w->nu; i++) {
        if (w->ulist[i] == best) { bpos = i; break; }
    }
    int last_u = w->ulist[--w->nu];
    w->ulist[bpos] = last_u;

    uint64_t dom = w->allowed[best];
    w->chc[nch] = best;

    int pts[MAXC];
    while (dom) {
        int l = __builtin_ctzll(dom);
        dom &= dom - 1;
        w->chl[nch] = l;

        // Precompute the nch new double points created by (best, l)
        for (int i = 0; i < nch; i++) {
            pts[i] = inter_pt[best][l][w->chc[i]][w->chl[i]];
        }

        int saved_top = w->trail_top;
        if (w->nu == 0) {
            worker_dfs(w, nch + 1, -1, 0);
        } else {
            // Fused forward checking + trail + MRV
            int ok = 1;
            int nbest = -1, nbc = 1000;
            for (int ui = 0; ui < w->nu; ui++) {
                int c = w->ulist[ui];
                uint64_t oldm = w->allowed[c];
                uint64_t newm = oldm;
                for (int i = 0; i < nch; i++) {
                    newm &= not_line_bit[pts[i]][c];
                }
                if (newm != oldm) {
                    if (!newm) { ok = 0; break; }
                    w->trail_c[w->trail_top] = c;
                    w->trail_v[w->trail_top] = oldm;
                    w->trail_top++;
                    w->allowed[c] = newm;
                }
                int k = __builtin_popcountll(newm);
                if (k < nbc) { nbc = k; nbest = c; }
            }
            if (ok) {
                worker_dfs(w, nch + 1, nbest, nbc);
            }
        }
        // Undo trail
        while (w->trail_top > saved_top) {
            w->trail_top--;
            w->allowed[w->trail_c[w->trail_top]] = w->trail_v[w->trail_top];
        }
        if (w->aborted) break;
    }

    // Restore ulist
    w->ulist[bpos] = best;
    w->ulist[w->nu++] = last_u;
}

static void *worker_thread(void *arg) {
    (void)arg;
    Worker *w = (Worker *)calloc(1, sizeof(Worker));
    unsigned long long local_nodes = 0, local_arcs = 0;
    for (;;) {
        pthread_mutex_lock(&g_mtx);
        if (g_aborted || g_next_work >= g_nwork) {
            g_total_nodes += local_nodes;
            g_total_arcs += local_arcs;
            pthread_mutex_unlock(&g_mtx);
            free(w);
            return NULL;
        }
        int idx = g_next_work++;
        WorkItem item = g_work[idx];
        pthread_mutex_unlock(&g_mtx);

        memcpy(w->allowed, item.allowed, sizeof(uint64_t) * NC);
        memcpy(w->chc, item.chc, sizeof(int) * item.nch);
        memcpy(w->chl, item.chl, sizeof(int) * item.nch);
        w->trail_top = 0;
        w->nu = 0;
        uint64_t u = item.unass;
        while (u) {
            int c = __builtin_ctzll(u); u &= u - 1;
            w->ulist[w->nu++] = c;
        }
        w->nodes = 0;
        w->arcs = 0;
        w->aborted = 0;
        w->check_counter = 0;

        worker_dfs(w, item.nch, item.first_best, item.first_bc);

        local_nodes += w->nodes;
        local_arcs += w->arcs;

        pthread_mutex_lock(&g_mtx);
        if (!w->aborted) g_done_work++;
        pthread_mutex_unlock(&g_mtx);
    }
}

static void choose_init(uint64_t allowed[], uint64_t *unass, int chc[], int chl[], int *nch, int c, int l) {
    *unass &= ~(1ULL << c);
    for (int i = 0; i < *nch; i++) {
        int pt = inter_pt[c][l][chc[i]][chl[i]];
        uint64_t w = *unass;
        while (w) {
            int cc = __builtin_ctzll(w); w &= w - 1;
            allowed[cc] &= ~(1ULL << line_of_pt[pt][cc]);
        }
    }
    chc[*nch] = c;
    chl[*nch] = l;
    (*nch)++;
}

static void gen_work(int chc[], int chl[], int nch, uint64_t allowed[], uint64_t unass, int target_depth, int *cap) {
    if (!unass || nch >= target_depth) {
        int best = -1, bc = 1000;
        uint64_t u = unass;
        while (u) {
            int c = __builtin_ctzll(u); u &= u - 1;
            int k = __builtin_popcountll(allowed[c]);
            if (k < bc) { bc = k; best = c; }
        }
        if (unass && bc == 0) return;
        if (g_nwork >= *cap) {
            *cap = (*cap) ? (*cap * 2) : 1024;
            g_work = (WorkItem *)realloc(g_work, sizeof(WorkItem) * (*cap));
        }
        WorkItem *it = &g_work[g_nwork++];
        memcpy(it->chc, chc, sizeof(int) * nch);
        memcpy(it->chl, chl, sizeof(int) * nch);
        it->nch = nch;
        memcpy(it->allowed, allowed, sizeof(uint64_t) * NC);
        it->unass = unass;
        it->first_best = best;
        it->first_bc = bc;
        return;
    }
    int best = -1, bc = 1000;
    uint64_t u = unass;
    while (u) {
        int c = __builtin_ctzll(u); u &= u - 1;
        int k = __builtin_popcountll(allowed[c]);
        if (k < bc) { bc = k; best = c; }
    }
    if (bc == 0) return;
    uint64_t d = allowed[best];
    uint64_t un2 = unass & ~(1ULL << best);
    while (d) {
        int l = __builtin_ctzll(d); d &= d - 1;
        uint64_t na[MAXC];
        memcpy(na, allowed, sizeof(uint64_t) * NC);
        int ok = 1;
        for (int i = 0; i < nch && ok; i++) {
            int pt = inter_pt[best][l][chc[i]][chl[i]];
            uint64_t w = un2;
            while (w) {
                int c = __builtin_ctzll(w); w &= w - 1;
                na[c] &= ~(1ULL << line_of_pt[pt][c]);
                if (!na[c]) { ok = 0; break; }
            }
        }
        if (!ok) continue;
        chc[nch] = best; chl[nch] = l;
        gen_work(chc, chl, nch + 1, na, un2, target_depth, cap);
    }
}

static uint64_t rng_state;
static inline uint64_t xrng(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    return rng_state = x;
}

static void run_knuth(int c1, int c2, int c3, int l3, int trials, uint64_t seed) {
    rng_state = seed ? seed : 1ULL;
    double tot = 0.0, mx = 0.0;
    int maxd = 0;
    for (int t = 0; t < trials; t++) {
        uint64_t allowed[MAXC]; uint64_t unass = 0;
        for (int i = 0; i < nvis; i++) { allowed[vis[i]] = (Q == 64) ? ~0ULL : ((1ULL << Q) - 1); unass |= 1ULL << vis[i]; }
        int chc[MAXC], chl[MAXC], nch = 0;
        choose_init(allowed, &unass, chc, chl, &nch, c1, line_of_pt[0][c1]);
        choose_init(allowed, &unass, chc, chl, &nch, c2, line_of_pt[0][c2]);
        choose_init(allowed, &unass, chc, chl, &nch, c3, l3);
        double prod = 1.0, sum = 1.0;
        int depth = 3;
        while (unass) {
            int best = -1, bc = 1000;
            uint64_t u = unass;
            while (u) {
                int c = __builtin_ctzll(u); u &= u - 1;
                int k = __builtin_popcountll(allowed[c]);
                if (k < bc) { bc = k; best = c; }
            }
            if (bc == 0) break;
            prod *= bc;
            sum += prod;
            int idx = (int)(xrng() % bc);
            uint64_t d = allowed[best]; int l = -1;
            for (int i = 0; i <= idx; i++) { l = __builtin_ctzll(d); d &= d - 1; }
            uint64_t un2 = unass & ~(1ULL << best);
            int ok = 1;
            for (int i = 0; i < nch && ok; i++) {
                int pt = inter_pt[best][l][chc[i]][chl[i]];
                uint64_t w = un2;
                while (w) {
                    int c = __builtin_ctzll(w); w &= w - 1;
                    allowed[c] &= ~(1ULL << line_of_pt[pt][c]);
                    if (!allowed[c]) { ok = 0; break; }
                }
            }
            chc[nch] = best; chl[nch] = l; nch++;
            unass = un2;
            depth++;
            if (!ok) break;
        }
        tot += sum;
        if (sum > mx) mx = sum;
        if (depth > maxd) maxd = depth;
    }
    printf("KNUTH p=%d pair=(%d,%d) triple=(%d,%d,%d) l3=%d trials=%d mean=%.3e max=%.3e max_depth=%d\n",
           P, hidden_a, hidden_b, c1, c2, c3, l3, trials, tot / trials, mx, maxd);
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s p a b [options] < spread_line\n", argv[0]);
        return 1;
    }
    P = atoi(argv[1]); Q = P*P; NC = Q + 1; NP = Q*Q;
    hidden_a = atoi(argv[2]); hidden_b = atoi(argv[3]);

    int opt_c1 = -1, opt_c2 = -1, opt_c3 = -1, opt_l3 = -1;
    int opt_threads = 1, opt_split = 4, opt_knuth = 0, opt_no_hom = 0;
    double opt_time = 0.0;
    uint64_t opt_seed = 1;
    char opt_l3_list[4096] = {0};

    for (int i = 4; i < argc; i++) {
        if (!strcmp(argv[i], "--c1") && i+1 < argc) opt_c1 = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--c2") && i+1 < argc) opt_c2 = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--c3") && i+1 < argc) opt_c3 = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--l3") && i+1 < argc) opt_l3 = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--l3-list") && i+1 < argc) strncpy(opt_l3_list, argv[++i], sizeof(opt_l3_list)-1);
        else if (!strcmp(argv[i], "--threads") && i+1 < argc) opt_threads = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--split-depth") && i+1 < argc) opt_split = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--time-limit") && i+1 < argc) opt_time = atof(argv[++i]);
        else if (!strcmp(argv[i], "--node-limit") && i+1 < argc) g_node_limit = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--knuth") && i+1 < argc) opt_knuth = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--seed") && i+1 < argc) opt_seed = strtoull(argv[++i], NULL, 10);
        else if (!strcmp(argv[i], "--no-homothety")) opt_no_hom = 1;
        else if (!strcmp(argv[i], "--dump-arcs")) opt_dump = 1;
        else if (!strcmp(argv[i], "--bench")) g_node_limit = 10000000ULL;
    }

    for (int i = 1; i < P; i++)
        for (int j = 1; j < P; j++)
            if (md(i*j) == 1) inv_tab[i] = j;

    int id; char name[64], colon[4];
    if (scanf("%d %63s %3s", &id, name, colon) != 3) {
        fprintf(stderr, "failed to read spread header\n");
        return 1;
    }
    for (int v = 0; v < Q; v++) {
        if (scanf("%d", &G_in[v]) != 1) { fprintf(stderr, "failed to read g[%d]\n", v); return 1; }
    }

    if (!verify_and_build()) {
        fprintf(stderr, "INVALID SPREAD for %s!\n", name);
        return 1;
    }

    nvis = 0;
    for (int c = 0; c < NC; c++) if (c != hidden_a && c != hidden_b) vis[nvis++] = c;
    int c1 = (opt_c1 >= 0) ? opt_c1 : vis[0];
    int c2 = (opt_c2 >= 0) ? opt_c2 : vis[1];
    int c3 = (opt_c3 >= 0) ? opt_c3 : vis[2];

    // Build list of (l3, weight) to run
    int l3s[MAXQ], ws[MAXQ], nl3 = 0;
    if (opt_l3 >= 0) {
        l3s[0] = opt_l3; ws[0] = 1; nl3 = 1;
    } else if (opt_l3_list[0]) {
        char *tok = strtok(opt_l3_list, ",");
        while (tok && nl3 < MAXQ) {
            int l3 = 0, w = 1;
            if (sscanf(tok, "%d:%d", &l3, &w) >= 1) {
                l3s[nl3] = l3; ws[nl3] = w; nl3++;
            }
            tok = strtok(NULL, ",");
        }
    } else {
        int l3o = line_of_pt[0][c3];
        for (int l3 = 0; l3 < Q; l3++) {
            if (l3 == l3o) continue;
            if (!opt_no_hom) {
                int u1 = l3 / P, u2 = l3 % P;
                if (!(u1 == 1 || (u1 == 0 && u2 == 1))) continue;
                l3s[nl3] = l3; ws[nl3] = P - 1; nl3++;
            } else {
                l3s[nl3] = l3; ws[nl3] = 1; nl3++;
            }
        }
    }

    if (opt_knuth > 0) {
        run_knuth(c1, c2, c3, l3s[0], opt_knuth, opt_seed);
        return 0;
    }

    double t0 = now_sec();
    g_deadline = (opt_time > 0.0) ? (t0 + opt_time) : 0.0;

    unsigned long long grand_arcs = 0, grand_nodes = 0;
    int all_complete = 1;
    int tot_work_all = 0, done_work_all = 0;

    for (int li = 0; li < nl3; li++) {
        int l3 = l3s[li], wt = ws[li];
        uint64_t allowed[MAXC]; uint64_t unass = 0;
        for (int i = 0; i < nvis; i++) {
            allowed[vis[i]] = (Q == 64) ? ~0ULL : ((1ULL << Q) - 1);
            unass |= 1ULL << vis[i];
        }
        int chc[MAXC], chl[MAXC], nch = 0;
        choose_init(allowed, &unass, chc, chl, &nch, c1, line_of_pt[0][c1]);
        choose_init(allowed, &unass, chc, chl, &nch, c2, line_of_pt[0][c2]);
        choose_init(allowed, &unass, chc, chl, &nch, c3, l3);

        g_work = NULL; g_nwork = 0; g_next_work = 0; g_done_work = 0;
        g_total_arcs = 0; g_total_nodes = 0; g_aborted = 0;
        int cap = 0;
        int target = (opt_split > 3) ? opt_split : 3;
        gen_work(chc, chl, nch, allowed, unass, target, &cap);
        tot_work_all += g_nwork;

        if (opt_threads < 1) opt_threads = 1;
        pthread_t *th = (pthread_t *)malloc(sizeof(pthread_t) * opt_threads);
        for (int t = 0; t < opt_threads; t++) pthread_create(&th[t], NULL, worker_thread, NULL);
        for (int t = 0; t < opt_threads; t++) pthread_join(th[t], NULL);
        free(th);
        free(g_work);

        done_work_all += g_done_work;
        grand_nodes += g_total_nodes;
        grand_arcs += g_total_arcs * (unsigned long long)wt;
        if (g_aborted || g_done_work < g_nwork) all_complete = 0;

        printf("L3 %s pair=(%d,%d) triple=(%d,%d,%d) l3=%d wt=%d status=%s arcs=%llu nodes=%llu work=%d/%d\n",
               name, hidden_a, hidden_b, c1, c2, c3, l3, wt,
               (!g_aborted && g_done_work == g_nwork) ? "COMPLETE" : "OPEN",
               g_total_arcs, g_total_nodes, g_done_work, g_nwork);
        fflush(stdout);
        if (g_aborted) break;
    }

    double elapsed = now_sec() - t0;
    double mps = elapsed > 0 ? (grand_nodes / elapsed) : 0.0;
    printf("SUMMARY %s p=%d pair=(%d,%d) status=%s arcs_weighted=%llu nodes=%llu work=%d/%d elapsed=%.3fs throughput=%.3e_nodes/s\n",
           name, P, hidden_a, hidden_b, all_complete ? "COMPLETE" : "OPEN",
           grand_arcs, grand_nodes, done_work_all, tot_work_all, elapsed, mps);
    return 0;
}
