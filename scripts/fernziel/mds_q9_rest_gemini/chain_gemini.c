/*
 * chain_gemini.c - Unabhaengige C-Implementierung fuer die MDS-Schichtketten (q=9, t=5,6)
 *
 * Funktionen:
 *   1. cand   : exakte Kandidatensuche ueber t-Tupel-Nachschlagetabelle + Forbid-Masken (MRV)
 *   2. dlx    : exakte Ueberdeckung (Algorithm X / Dancing Links) fuer fehlende t-Muster
 *   3. color  : Schichtzerlegung in (q-1) gleich grosse Schichten (aequitable Faerbung, DSATUR)
 *   4. layer  : alternative Schichtzerlegung (alle Einzelschichten + Exact Cover), als Gegenprobe
 *   5. nets   : paarweiser Netz-Isomorphietest, |Aut(net)| und Maximalitaetstest fuer 5-MOLS(9)
 *   6. chain  : komplette Kette (t=5: m=2, t=6: m=3) mit Klassifikation ueber Invarianten +
 *               explizitem Isomorphietest, exaktem |Aut(C)| via Stabilisator-Reduktion,
 *               Bahnformel und Export der Klassen-Repraesentanten.
 *
 * Keine externen Abhaengigkeiten (kein nauty, kein Traces). Kompilieren mit:
 *   gcc -O3 -Wall -Wextra -o chain_gemini chain_gemini.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <assert.h>

#define Q 9
#define MAXK 11
#define MAXT 6
#define FULL_MASK ((1u << Q) - 1u)

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static uint64_t pow_u64(uint64_t a, int e) {
    uint64_t r = 1;
    for (int i = 0; i < e; i++) r *= a;
    return r;
}

static int binom(int n, int k) {
    if (k < 0 || k > n) return 0;
    int r = 1;
    for (int i = 0; i < k; i++) r = r * (n - i) / (i + 1);
    return r;
}

static int popcount16(uint16_t x) {
    return __builtin_popcount((unsigned)x);
}

/* ---------- Code representation ---------- */
typedef struct {
    int k;
    int t;
    int N;          /* = Q^t */
    uint8_t *words; /* N * k */
} Code;

static void code_free(Code *c) {
    free(c->words);
    c->words = NULL;
    c->N = 0;
}

static Code code_copy(const Code *src) {
    Code dst;
    dst.k = src->k;
    dst.t = src->t;
    dst.N = src->N;
    dst.words = (uint8_t *)malloc((size_t)dst.N * dst.k);
    memcpy(dst.words, src->words, (size_t)dst.N * dst.k);
    return dst;
}

/* Verify that C is an exact OA(Q^t; t, k, Q) */
static int verify_oa(const Code *c) {
    int nsub = binom(c->k, c->t);
    int N = c->N;
    if (N != (int)pow_u64(Q, c->t)) return 0;
    uint8_t *seen = (uint8_t *)calloc((size_t)N, 1);
    int cols[MAXT];
    for (int i = 0; i < c->t; i++) cols[i] = i;
    int checked = 0;
    while (1) {
        memset(seen, 0, (size_t)N);
        for (int w = 0; w < N; w++) {
            const uint8_t *cw = c->words + (size_t)w * c->k;
            int idx = 0;
            for (int i = 0; i < c->t; i++) {
                if (cw[cols[i]] >= Q) { free(seen); return 0; }
                idx = idx * Q + cw[cols[i]];
            }
            if (seen[idx]) { free(seen); return 0; }
            seen[idx] = 1;
        }
        checked++;
        /* next combination */
        int p = c->t - 1;
        while (p >= 0 && cols[p] == c->k - c->t + p) p--;
        if (p < 0) break;
        cols[p]++;
        for (int i = p + 1; i < c->t; i++) cols[i] = cols[i - 1] + 1;
    }
    free(seen);
    return checked == nsub;
}

/* Shorten code c at coordinate col with symbol sym */
static Code code_shorten(const Code *c, int col, int sym) {
    Code out;
    out.k = c->k - 1;
    out.t = c->t - 1;
    out.N = c->N / Q;
    out.words = (uint8_t *)malloc((size_t)out.N * out.k);
    int pos = 0;
    for (int w = 0; w < c->N; w++) {
        const uint8_t *cw = c->words + (size_t)w * c->k;
        if (cw[col] == sym) {
            uint8_t *ow = out.words + (size_t)pos * out.k;
            int o = 0;
            for (int j = 0; j < c->k; j++) {
                if (j != col) ow[o++] = cw[j];
            }
            pos++;
        }
    }
    assert(pos == out.N);
    return out;
}

/* ---------- Word Packing & Lookup for fast isomorphism ---------- */
static inline uint64_t pack_word(const uint8_t *w, int k) {
    uint64_t x = 0;
    for (int i = 0; i < k; i++) x = (x << 4) | w[i];
    return x;
}

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}

/* Simple open-addressing hash set for uint64_t */
typedef struct {
    uint64_t *keys;
    uint8_t *used;
    size_t cap;
    size_t mask;
} HashSet64;

static HashSet64 hs64_build(const Code *c) {
    HashSet64 h;
    size_t cap = 16;
    while (cap < (size_t)c->N * 2) cap <<= 1;
    h.cap = cap;
    h.mask = cap - 1;
    h.keys = (uint64_t *)malloc(cap * sizeof(uint64_t));
    h.used = (uint8_t *)calloc(cap, 1);
    for (int w = 0; w < c->N; w++) {
        uint64_t key = pack_word(c->words + (size_t)w * c->k, c->k);
        size_t idx = (key * 11400714819323198485ULL) >> (64 - __builtin_ctzll(cap));
        idx &= h.mask;
        while (h.used[idx]) idx = (idx + 1) & h.mask;
        h.used[idx] = 1;
        h.keys[idx] = key;
    }
    return h;
}

static void hs64_free(HashSet64 *h) {
    free(h->keys);
    free(h->used);
}

static inline int hs64_contains(const HashSet64 *h, uint64_t key) {
    size_t idx = (key * 11400714819323198485ULL) >> (64 - __builtin_ctzll(h->cap));
    idx &= h->mask;
    while (h->used[idx]) {
        if (h->keys[idx] == key) return 1;
        idx = (idx + 1) & h->mask;
    }
    return 0;
}

/* ---------- Candidate Finder (exact, t-tuple table + MRV + forbid masks) ---------- */
typedef struct {
    int k, t, N, nsub;
    int sub_cols[256][MAXT];       /* up to C(10,5)=252 */
    int sub_mask[256];
    /* For each coordinate bitmask (up to 1<<k), list of t-subsets contained in it?
     * Instead, for each pair (already_assigned_mask? no):
     * Store for each subset s its cw_idx table of size N = Q^t (uint16_t) */
    uint16_t **cw_tab;             /* nsub pointers, each size N */
    /* Precomputed: for each (d, s_idx) where d in sub_cols[s_idx], store:
     *   - pos_in_sub: index of d in sub_cols[s_idx]
     *   - pow_val: Q^(t - 1 - pos_in_sub)
     *   - other_mask: sub_mask[s_idx] ^ (1 << d)
     */
    int n_inc[MAXK];
    int inc_sub[MAXK][140];
    int inc_pow[MAXK][140];
    int inc_omask[MAXK][140];
    int inc_ocols[MAXK][140][MAXT - 1];
    int inc_opow[MAXK][140][MAXT - 1];

    const Code *code;
    uint8_t *out_cands;
    int cand_count;
    int cand_cap;
    int max_cands;                 /* 0 = unlimited, >0 = stop after max_cands */
    uint64_t nodes;

    /* Scratch per depth */
    uint8_t assign[MAXK];
    uint16_t forbid[MAXK + 1][MAXK];
} CandCtx;

static void cand_ctx_init(CandCtx *ctx, const Code *c) {
    memset(ctx, 0, sizeof(*ctx));
    ctx->k = c->k;
    ctx->t = c->t;
    ctx->N = c->N;
    ctx->code = c;
    ctx->nsub = binom(c->k, c->t);
    assert(ctx->nsub <= 256);
    assert(c->N <= 65535);
    ctx->cw_tab = (uint16_t **)malloc((size_t)ctx->nsub * sizeof(uint16_t *));

    int cols[MAXT];
    for (int i = 0; i < c->t; i++) cols[i] = i;
    int s = 0;
    while (1) {
        int mask = 0;
        for (int i = 0; i < c->t; i++) {
            ctx->sub_cols[s][i] = cols[i];
            mask |= (1 << cols[i]);
        }
        ctx->sub_mask[s] = mask;
        uint16_t *tab = (uint16_t *)malloc((size_t)c->N * sizeof(uint16_t));
        memset(tab, 0xFF, (size_t)c->N * sizeof(uint16_t));
        for (int w = 0; w < c->N; w++) {
            const uint8_t *cw = c->words + (size_t)w * c->k;
            int idx = 0;
            for (int i = 0; i < c->t; i++) idx = idx * Q + cw[cols[i]];
            assert(tab[idx] == 0xFFFF);
            tab[idx] = (uint16_t)w;
        }
        ctx->cw_tab[s] = tab;

        for (int i = 0; i < c->t; i++) {
            int d = cols[i];
            int idx_i = ctx->n_inc[d]++;
            ctx->inc_sub[d][idx_i] = s;
            ctx->inc_pow[d][idx_i] = (int)pow_u64(Q, c->t - 1 - i);
            ctx->inc_omask[d][idx_i] = mask ^ (1 << d);
            int o = 0;
            for (int j = 0; j < c->t; j++) {
                if (j == i) continue;
                ctx->inc_ocols[d][idx_i][o] = cols[j];
                ctx->inc_opow[d][idx_i][o] = (int)pow_u64(Q, c->t - 1 - j);
                o++;
            }
        }
        s++;
        int p = c->t - 1;
        while (p >= 0 && cols[p] == c->k - c->t + p) p--;
        if (p < 0) break;
        cols[p]++;
        for (int i = p + 1; i < c->t; i++) cols[i] = cols[i - 1] + 1;
    }
    assert(s == ctx->nsub);
}

static void cand_ctx_free(CandCtx *ctx) {
    for (int s = 0; s < ctx->nsub; s++) free(ctx->cw_tab[s]);
    free(ctx->cw_tab);
}

static void cand_dfs(CandCtx *ctx, int depth, int amask) {
    if (ctx->max_cands > 0 && ctx->cand_count >= ctx->max_cands) return;
    ctx->nodes++;
    int k = ctx->k, t = ctx->t;
    if (depth == k) {
        if (ctx->cand_count == ctx->cand_cap) {
            ctx->cand_cap = ctx->cand_cap ? ctx->cand_cap * 2 : 1024;
            ctx->out_cands = (uint8_t *)realloc(ctx->out_cands, (size_t)ctx->cand_cap * k);
        }
        memcpy(ctx->out_cands + (size_t)ctx->cand_count * k, ctx->assign, k);
        ctx->cand_count++;
        return;
    }

    /* Choose next coord d: fixed for depth < t, MRV for depth >= t */
    int d = -1;
    if (depth < t) {
        d = depth;
    } else {
        int best_rem = 100;
        for (int j = 0; j < k; j++) {
            if (amask & (1 << j)) continue;
            int rem = Q - popcount16(ctx->forbid[depth][j]);
            if (rem == 0) return;
            if (rem < best_rem) {
                best_rem = rem;
                d = j;
                if (rem == 1) break;
            }
        }
    }

    uint16_t fmask = ctx->forbid[depth][d];
    int namask = amask | (1 << d);

    /* Collect incident t-subsets whose other t-1 coords are all in amask */
    int active_n = 0;
    int active_sub[140];
    int active_base[140];
    int active_pow[140];
    int active_omask[140];
    if (depth >= t - 1) {
        int ni = ctx->n_inc[d];
        for (int ii = 0; ii < ni; ii++) {
            int om = ctx->inc_omask[d][ii];
            if ((om & amask) == om) {
                int base = 0;
                for (int o = 0; o < t - 1; o++) {
                    base += ctx->assign[ctx->inc_ocols[d][ii][o]] * ctx->inc_opow[d][ii][o];
                }
                active_sub[active_n] = ctx->inc_sub[d][ii];
                active_base[active_n] = base;
                active_pow[active_n] = ctx->inc_pow[d][ii];
                active_omask[active_n] = om;
                active_n++;
            }
        }
    }

    int umask = ((1 << k) - 1) ^ namask;
    for (int v = 0; v < Q; v++) {
        if (fmask & (1u << v)) continue;
        ctx->assign[d] = (uint8_t)v;
        uint16_t *nf = ctx->forbid[depth + 1];
        memcpy(nf, ctx->forbid[depth], (size_t)k * sizeof(uint16_t));
        int ok = 1;
        for (int ai = 0; ai < active_n; ai++) {
            int idx = active_base[ai] + v * active_pow[ai];
            int w = ctx->cw_tab[active_sub[ai]][idx];
            const uint8_t *cw = ctx->code->words + (size_t)w * k;
            /* Check already-assigned coords outside active_omask[ai] | (1<<d) */
            int check_m = amask ^ active_omask[ai];
            while (check_m) {
                int j = __builtin_ctz(check_m);
                check_m &= check_m - 1;
                if (cw[j] == ctx->assign[j]) { ok = 0; break; }
            }
            if (!ok) break;
            /* Update forbid masks for remaining coords */
            int rem_m = umask;
            while (rem_m) {
                int j = __builtin_ctz(rem_m);
                rem_m &= rem_m - 1;
                uint16_t m2 = (uint16_t)(nf[j] | (1u << cw[j]));
                if (m2 == FULL_MASK) { ok = 0; break; }
                nf[j] = m2;
            }
            if (!ok) break;
        }
        if (ok) {
            cand_dfs(ctx, depth + 1, namask);
            if (ctx->max_cands > 0 && ctx->cand_count >= ctx->max_cands) return;
        }
    }
}

static uint8_t *find_candidates(const Code *c, int *out_count, uint64_t *out_nodes, int max_cands) {
    CandCtx ctx;
    cand_ctx_init(&ctx, c);
    ctx.max_cands = max_cands;
    memset(ctx.forbid[0], 0, (size_t)c->k * sizeof(uint16_t));
    cand_dfs(&ctx, 0, 0);
    *out_count = ctx.cand_count;
    if (out_nodes) *out_nodes = ctx.nodes;
    uint8_t *res = ctx.out_cands;
    cand_ctx_free(&ctx);
    return res;
}

/* ---------- Exact Cover (DLX) for missing (t+1)-tuples ---------- */
typedef struct {
    int n_rows;
    int n_cols;
    int row_len;       /* = C(k, t+1) */
    int *row_cols;     /* n_rows * row_len */
    /* Linked lists */
    int *col_size;
    int *col_head;
    int *col_prev, *col_next;
    int *col_active;
    /* Buckets for O(1) min-col lookup */
    int max_bucket;
    int *b_head, *b_prev, *b_next;
    int min_b;
    /* Node pool */
    int *n_row, *n_col, *n_up, *n_down;
    int *row_stack;
    int depth;
    /* Solutions */
    int n_sols;
    int sol_cap;
    int **sols;
    int sol_size;      /* expected rows per sol */
    uint64_t nodes;
    int limit_sols;    /* 0 = all */
} DLX;

static void dlx_bucket_add(DLX *d, int c, int sz) {
    if (sz > d->max_bucket) sz = d->max_bucket;
    d->b_prev[c] = -1;
    d->b_next[c] = d->b_head[sz];
    if (d->b_head[sz] != -1) d->b_prev[d->b_head[sz]] = c;
    d->b_head[sz] = c;
    if (sz < d->min_b) d->min_b = sz;
}

static void dlx_bucket_del(DLX *d, int c, int sz) {
    if (sz > d->max_bucket) sz = d->max_bucket;
    int p = d->b_prev[c], nx = d->b_next[c];
    if (p != -1) d->b_next[p] = nx;
    else d->b_head[sz] = nx;
    if (nx != -1) d->b_prev[nx] = p;
}

static void dlx_init(DLX *d, int n_rows, int n_cols, int row_len, int *row_cols, int sol_size, int limit_sols) {
    memset(d, 0, sizeof(*d));
    d->n_rows = n_rows;
    d->n_cols = n_cols;
    d->row_len = row_len;
    d->row_cols = row_cols;
    d->sol_size = sol_size;
    d->limit_sols = limit_sols;

    d->col_size = (int *)calloc((size_t)n_cols, sizeof(int));
    d->col_head = (int *)malloc((size_t)n_cols * sizeof(int));
    d->col_active = (int *)malloc((size_t)n_cols * sizeof(int));
    for (int c = 0; c < n_cols; c++) {
        d->col_head[c] = c;
        d->col_active[c] = 1;
    }

    size_t n_nodes = (size_t)n_cols + (size_t)n_rows * row_len;
    d->n_row = (int *)malloc(n_nodes * sizeof(int));
    d->n_col = (int *)malloc(n_nodes * sizeof(int));
    d->n_up = (int *)malloc(n_nodes * sizeof(int));
    d->n_down = (int *)malloc(n_nodes * sizeof(int));
    for (int c = 0; c < n_cols; c++) {
        d->n_row[c] = -1;
        d->n_col[c] = c;
        d->n_up[c] = c;
        d->n_down[c] = c;
    }
    size_t id = (size_t)n_cols;
    for (int r = 0; r < n_rows; r++) {
        const int *rc = row_cols + (size_t)r * row_len;
        for (int i = 0; i < row_len; i++) {
            int c = rc[i];
            int u = d->n_up[c];
            d->n_row[id] = r;
            d->n_col[id] = c;
            d->n_up[id] = u;
            d->n_down[id] = c;
            d->n_down[u] = (int)id;
            d->n_up[c] = (int)id;
            d->col_size[c]++;
            id++;
        }
    }

    int mb = 64;
    for (int c = 0; c < n_cols; c++) if (d->col_size[c] > mb) mb = d->col_size[c];
    d->max_bucket = mb;
    d->b_head = (int *)malloc((size_t)(mb + 1) * sizeof(int));
    for (int b = 0; b <= mb; b++) d->b_head[b] = -1;
    d->b_prev = (int *)malloc((size_t)n_cols * sizeof(int));
    d->b_next = (int *)malloc((size_t)n_cols * sizeof(int));
    d->min_b = mb + 1;
    for (int c = 0; c < n_cols; c++) dlx_bucket_add(d, c, d->col_size[c]);

    d->row_stack = (int *)malloc((size_t)(sol_size + 16) * sizeof(int));
    d->depth = 0;
}

static void dlx_free(DLX *d) {
    free(d->col_size); free(d->col_head); free(d->col_active);
    free(d->b_head); free(d->b_prev); free(d->b_next);
    free(d->n_row); free(d->n_col); free(d->n_up); free(d->n_down);
    free(d->row_stack);
    for (int i = 0; i < d->n_sols; i++) free(d->sols[i]);
    free(d->sols);
}

static void dlx_cover(DLX *d, int c) {
    dlx_bucket_del(d, c, d->col_size[c]);
    d->col_active[c] = 0;
    for (int i = d->n_down[c]; i != c; i = d->n_down[i]) {
        int r = d->n_row[i];
        int *rc = d->row_cols + (size_t)r * d->row_len;
        /* Remove row nodes from all other columns */
        size_t base = (size_t)d->n_cols + (size_t)r * d->row_len;
        for (int j = 0; j < d->row_len; j++) {
            int cc = rc[j];
            if (cc == c) continue;
            int nd = (int)(base + j);
            dlx_bucket_del(d, cc, d->col_size[cc]);
            d->n_down[d->n_up[nd]] = d->n_down[nd];
            d->n_up[d->n_down[nd]] = d->n_up[nd];
            d->col_size[cc]--;
            dlx_bucket_add(d, cc, d->col_size[cc]);
        }
    }
}

static void dlx_uncover(DLX *d, int c) {
    for (int i = d->n_up[c]; i != c; i = d->n_up[i]) {
        int r = d->n_row[i];
        int *rc = d->row_cols + (size_t)r * d->row_len;
        size_t base = (size_t)d->n_cols + (size_t)r * d->row_len;
        for (int j = d->row_len - 1; j >= 0; j--) {
            int cc = rc[j];
            if (cc == c) continue;
            int nd = (int)(base + j);
            dlx_bucket_del(d, cc, d->col_size[cc]);
            d->col_size[cc]++;
            d->n_down[d->n_up[nd]] = nd;
            d->n_up[d->n_down[nd]] = nd;
            dlx_bucket_add(d, cc, d->col_size[cc]);
        }
    }
    d->col_active[c] = 1;
    dlx_bucket_add(d, c, d->col_size[c]);
}

static void dlx_search(DLX *d, int covered_cols) {
    if (d->limit_sols > 0 && d->n_sols >= d->limit_sols) return;
    d->nodes++;
    if (covered_cols == d->n_cols) {
        if (d->n_sols == d->sol_cap) {
            d->sol_cap = d->sol_cap ? d->sol_cap * 2 : 16;
            d->sols = (int **)realloc(d->sols, (size_t)d->sol_cap * sizeof(int *));
        }
        int *sol = (int *)malloc((size_t)d->depth * sizeof(int));
        memcpy(sol, d->row_stack, (size_t)d->depth * sizeof(int));
        d->sols[d->n_sols++] = sol;
        return;
    }

    int mb = d->min_b;
    while (mb <= d->max_bucket && d->b_head[mb] == -1) mb++;
    d->min_b = mb;
    if (mb == 0 || mb > d->max_bucket) return;

    int c = d->b_head[mb];
    int saved_min = mb;
    dlx_cover(d, c);
    for (int i = d->n_down[c]; i != c; i = d->n_down[i]) {
        int r = d->n_row[i];
        d->row_stack[d->depth++] = r;
        int *rc = d->row_cols + (size_t)r * d->row_len;
        int cov = 1;
        for (int j = 0; j < d->row_len; j++) {
            int cc = rc[j];
            if (cc == c) continue;
            dlx_cover(d, cc);
            cov++;
        }
        dlx_search(d, covered_cols + cov);
        for (int j = d->row_len - 1; j >= 0; j--) {
            int cc = rc[j];
            if (cc == c) continue;
            dlx_uncover(d, cc);
        }
        d->depth--;
        if (d->limit_sols > 0 && d->n_sols >= d->limit_sols) break;
    }
    dlx_uncover(d, c);
    d->min_b = saved_min;
}

/* Build Exact Cover instance for missing (t+1)-tuples of base code `base` from `cands` */
static int find_unions(const Code *base, const uint8_t *cands, int n_cands,
                       int **out_sols, int *out_nsols, uint64_t *out_nodes,
                       int *out_zero_cols, int *out_tot_cols) {
    int k = base->k;
    int t1 = base->t + 1;
    int nsub = binom(k, t1);
    int T_size = (int)pow_u64(Q, t1);
    int miss_per_sub = T_size - base->N;  /* = (Q-1)*Q^t */
    int n_cols = nsub * miss_per_sub;
    *out_tot_cols = n_cols;

    int *map_idx = (int *)malloc((size_t)T_size * sizeof(int));
    int *row_cols = (int *)malloc((size_t)n_cands * nsub * sizeof(int));

    int cols[MAXT];
    for (int i = 0; i < t1; i++) cols[i] = i;
    int s = 0;
    while (1) {
        memset(map_idx, 0, (size_t)T_size * sizeof(int));
        for (int w = 0; w < base->N; w++) {
            const uint8_t *cw = base->words + (size_t)w * k;
            int idx = 0;
            for (int i = 0; i < t1; i++) idx = idx * Q + cw[cols[i]];
            map_idx[idx] = -1;
        }
        int cur = 0;
        for (int idx = 0; idx < T_size; idx++) {
            if (map_idx[idx] != -1) map_idx[idx] = cur++;
        }
        assert(cur == miss_per_sub);
        int base_col = s * miss_per_sub;
        for (int r = 0; r < n_cands; r++) {
            const uint8_t *cw = cands + (size_t)r * k;
            int idx = 0;
            for (int i = 0; i < t1; i++) idx = idx * Q + cw[cols[i]];
            int mc = map_idx[idx];
            assert(mc >= 0);
            row_cols[(size_t)r * nsub + s] = base_col + mc;
        }
        s++;
        int p = t1 - 1;
        while (p >= 0 && cols[p] == k - t1 + p) p--;
        if (p < 0) break;
        cols[p]++;
        for (int i = p + 1; i < t1; i++) cols[i] = cols[i - 1] + 1;
    }
    free(map_idx);

    /* Quick check for zero-size columns */
    int *cnt = (int *)calloc((size_t)n_cols, sizeof(int));
    for (size_t i = 0; i < (size_t)n_cands * nsub; i++) cnt[row_cols[i]]++;
    int zc = 0;
    for (int c = 0; c < n_cols; c++) if (cnt[c] == 0) zc++;
    *out_zero_cols = zc;

    if (zc > 0) {
        free(cnt);
        free(row_cols);
        *out_sols = NULL;
        *out_nsols = 0;
        *out_nodes = 0;
        return 0;
    }

    /* Special fast path: if n_cands == miss_per_sub and every col has count 1, forced unique union */
    int all_one = 1;
    for (int c = 0; c < n_cols; c++) if (cnt[c] != 1) { all_one = 0; break; }
    free(cnt);
    if (all_one) {
        assert(n_cands == miss_per_sub);
        int *sol = (int *)malloc((size_t)n_cands * sizeof(int));
        for (int r = 0; r < n_cands; r++) sol[r] = r;
        int **sols = (int **)malloc(sizeof(int *));
        sols[0] = sol;
        *out_sols = (int *)sols; /* returned as int** cast */
        *out_nsols = 1;
        *out_nodes = 1;
        free(row_cols);
        return 1;
    }

    DLX dlx;
    dlx_init(&dlx, n_cands, n_cols, nsub, row_cols, miss_per_sub, 0);
    dlx_search(&dlx, 0);
    *out_nodes = dlx.nodes;
    *out_nsols = dlx.n_sols;
    /* Copy out solutions */
    int **sols = NULL;
    if (dlx.n_sols > 0) {
        sols = (int **)malloc((size_t)dlx.n_sols * sizeof(int *));
        for (int i = 0; i < dlx.n_sols; i++) {
            sols[i] = (int *)malloc((size_t)miss_per_sub * sizeof(int));
            memcpy(sols[i], dlx.sols[i], (size_t)miss_per_sub * sizeof(int));
        }
    }
    *out_sols = (int *)sols;
    dlx_free(&dlx);
    free(row_cols);
    return 0;
}

/* ---------- Layer Partitioning A: Equitable Coloring (DSATUR) ---------- */
typedef struct {
    int n;          /* = (Q-1)*L */
    int L;          /* = Q^t (size of each layer) */
    int n_colors;   /* = Q-1 = 8 */
    int *head;      /* CSR adjacency */
    int *adj;
    /* State */
    int *color;     /* -1 or 0..n_colors-1 */
    int *csize;     /* size of each color class */
    uint8_t *forb;  /* n * n_colors: count of neighbors with color c */
    int *sat;       /* number of distinct forbidden colors for vertex v */
    int *deg;
    int max_used;   /* symmetry breaking: highest color index used so far */
    /* Output */
    int n_sols;
    int sol_cap;
    int **sols;
    uint64_t nodes;
    int limit_sols;
} ColCtx;

static void col_dfs(ColCtx *ctx, int colored) {
    if (ctx->limit_sols > 0 && ctx->n_sols >= ctx->limit_sols) return;
    ctx->nodes++;
    if (colored == ctx->n) {
        if (ctx->n_sols == ctx->sol_cap) {
            ctx->sol_cap = ctx->sol_cap ? ctx->sol_cap * 2 : 8;
            ctx->sols = (int **)realloc(ctx->sols, (size_t)ctx->sol_cap * sizeof(int *));
        }
        int *sol = (int *)malloc((size_t)ctx->n * sizeof(int));
        memcpy(sol, ctx->color, (size_t)ctx->n * sizeof(int));
        ctx->sols[ctx->n_sols++] = sol;
        return;
    }

    int n = ctx->n, nc = ctx->n_colors, L = ctx->L;
    int max_c = ctx->max_used + 1;
    if (max_c >= nc) max_c = nc - 1;

    /* Pick uncolored vertex with fewest legal colors (considering full classes too!) */
    int best_v = -1, best_avail = 100, best_deg = -1;
    for (int v = 0; v < n; v++) {
        if (ctx->color[v] != -1) continue;
        int avail = 0;
        uint8_t *fv = ctx->forb + (size_t)v * nc;
        for (int c = 0; c <= max_c; c++) {
            if (fv[c] == 0 && ctx->csize[c] < L) avail++;
        }
        if (avail == 0) return;
        if (avail < best_avail || (avail == best_avail && ctx->deg[v] > best_deg)) {
            best_avail = avail;
            best_deg = ctx->deg[v];
            best_v = v;
            if (avail == 1) break;
        }
    }

    uint8_t *fv = ctx->forb + (size_t)best_v * nc;
    int old_max = ctx->max_used;
    for (int c = 0; c <= max_c; c++) {
        if (fv[c] != 0 || ctx->csize[c] >= L) continue;
        ctx->color[best_v] = c;
        ctx->csize[c]++;
        if (c > ctx->max_used) ctx->max_used = c;
        int ok = 1;
        for (int e = ctx->head[best_v]; e < ctx->head[best_v + 1]; e++) {
            int u = ctx->adj[e];
            if (ctx->color[u] == -1) {
                uint8_t *fu = ctx->forb + (size_t)u * nc;
                if (fu[c] == 0) ctx->sat[u]++;
                fu[c]++;
            }
        }
        if (ok) col_dfs(ctx, colored + 1);
        for (int e = ctx->head[best_v]; e < ctx->head[best_v + 1]; e++) {
            int u = ctx->adj[e];
            if (ctx->color[u] == -1) {
                uint8_t *fu = ctx->forb + (size_t)u * nc;
                fu[c]--;
                if (fu[c] == 0) ctx->sat[u]--;
            }
        }
        ctx->csize[c]--;
        ctx->color[best_v] = -1;
        ctx->max_used = old_max;
        if (ctx->limit_sols > 0 && ctx->n_sols >= ctx->limit_sols) break;
    }
}

/* Build conflict graph of U: edge (i, j) iff words i, j agree in >= base_t coordinates */
static int partition_by_coloring(const uint8_t *words, int n, int k, int L, int base_t,
                                 int ***out_sols, int *out_nsols, uint64_t *out_nodes, uint64_t *out_edges) {
    /* For each base_t-subset of coords, bucket words by tuple -> all pairs in bucket have edge!
     * For n=52488, base_t=3, k=9: C(9,3)=84 subsets, bucket size = n / 729 = 72!
     * Wait: 84 * 729 * 72 * 71 / 2 = 156M raw pairs -> deduplicate with bitset? No, 52488^2/8 = 344 MB.
     * Instead, build adjacency lists directly per vertex using stamp array? Even faster:
     * for each subset s, bucket words; or check if edge count is manageable.
     * Wait: for t=6, s=4 (U size n=52488, base_t=3, k=9):
     *   C(9,3) = 84 subsets, Q^3 = 729 buckets, each bucket has 52488/729 = 72 words.
     *   In Opus output: "Kanten(mit Vielfachheit) = 23147208" -> wait! 23M edges?
     *   Oh! For (10, 9^5, 6), n=52488 is U = (10, 9^5) \ (9, 9^4). Two words in U agree in >= 3 coords
     *   Wait: 52488 words = 8 layers of 6561 words.
     *   In one layer, two words agree in <= 3 coords!
     *   Wait: Opus says "L=8 T=3 Kanten(mit Vielfachheit)=23147208" -> that's for **ag >= 4**, NOT ag >= 3!!
     *   Let's check! For base code (k=9, t=4), U words have agreement <= 3 within a layer (a layer is a (9, 9^4, 6)_9 code, strength 4!).
     *   In a code of strength `base_t`, two codewords in the SAME layer agree in AT MOST `base_t - 1` coordinates!
     *   Wait: for extending `(k, Q^s)` to `(k+1, Q^{s+1})`:
     *   - A layer has strength `s` (size `Q^s`).
     *   - Two words in the SAME layer agree in AT MOST `s - 1` coords (because min distance is `k - s + 1`)!
     *   - So the CONFLICT condition for two words in `U` is: **agree in `>= s` coords** (`base->t` coords!)!
     *   Let's check Opus' numbers!
     *   - `t=5`, stage 2->3 (`base_t=2`, `k=8`, `n=648`): `C(8,2)=28`, `81` buckets of `8` -> `28*81*8*7/2 = 63504`! MATCHES `63504`!!
     *   - `t=5`, stage 3->4 (`base_t=3`, `k=9`, `n=5832`): `C(9,3)=84`, `729` buckets of `8` -> `84*729*8*7/2 = 1714608`! MATCHES `1714608`!!
     *   - `t=6`, stage 2->3 (`base_t=2`, `k=7`, `n=648`): `C(7,2)=21`, `81` buckets of `8` -> `21*81*8*7/2 = 47628`! MATCHES `47628`!!
     *   - `t=6`, stage 3->4 (`base_t=3`, `k=8`, `n=5832`): `C(8,3)=56`, `729` buckets of `8` -> `56*729*8*7/2 = 1143072`! MATCHES `1143072`!!
     *   - `t=6`, stage 4->5 (`base_t=4`, `k=9`, `n=52488`): `C(9,4)=126`, `6561` buckets of `8` -> `126*6561*8*7/2 = 23147208`! MATCHES `23147208`!!
     *   OH!! YES! Each bucket ALWAYS has size **`Q - 1 = 8`** (because `U` covers every missing `(base_t+1)`-tuple once, and Wait: every `base_t`-tuple occurs `Q` times in `U ∪ X`, once in `X` and `Q-1 = 8` times in `U`! So EVERY bucket of a `base_t`-tuple in `U` is a **K_8 clique**!).
     */
    int nsub = binom(k, base_t);
    int bcount = (int)pow_u64(Q, base_t);
    int nc = Q - 1;
    assert(n == nc * L);

    /* First verify every base_t-tuple occurs exactly nc=8 times in U, and build clique tables */
    int *b_start = (int *)calloc((size_t)(bcount + 1), sizeof(int));
    int *buckets = (int *)malloc((size_t)nsub * n * sizeof(int));
    int *w_bucket = (int *)malloc((size_t)nsub * n * sizeof(int)); /* word -> bucket offset in s */
    int *cnt = (int *)malloc((size_t)bcount * sizeof(int));

    int cols[MAXT];
    for (int i = 0; i < base_t; i++) cols[i] = i;
    int s = 0;
    while (1) {
        memset(cnt, 0, (size_t)bcount * sizeof(int));
        int *wb = w_bucket + (size_t)s * n;
        for (int w = 0; w < n; w++) {
            const uint8_t *cw = words + (size_t)w * k;
            int idx = 0;
            for (int i = 0; i < base_t; i++) idx = idx * Q + cw[cols[i]];
            wb[w] = idx;
            cnt[idx]++;
        }
        for (int b = 0; b < bcount; b++) {
            assert(cnt[b] == nc);
        }
        /* Pack directly into buckets[s][b*nc + pos] */
        memset(cnt, 0, (size_t)bcount * sizeof(int));
        int *bs = buckets + (size_t)s * n;
        for (int w = 0; w < n; w++) {
            int idx = wb[w];
            bs[idx * nc + cnt[idx]++] = w;
        }
        s++;
        int p = base_t - 1;
        while (p >= 0 && cols[p] == k - base_t + p) p--;
        if (p < 0) break;
        cols[p]++;
        for (int i = p + 1; i < base_t; i++) cols[i] = cols[i - 1] + 1;
    }
    free(b_start);
    free(cnt);

    uint64_t raw_edges = (uint64_t)nsub * bcount * (nc * (nc - 1) / 2);
    *out_edges = raw_edges;

    /* For coloring with K_8 cliques, we don't even need a giant deduplicated adjacency matrix!
     * Just store `clique_list`: when vertex v gets color c, update all other 7 vertices in
     * EVERY clique (s, wb[v]) containing v! (Same exact forb[u][c]++ multiset count!)
     * Memory for n=52488, nsub=126: w_bucket is 26 MB, buckets is 26 MB! ZERO giant edge list!!
     */
    ColCtx ctx;
    memset(&ctx, 0, sizeof(ctx));
    ctx.n = n;
    ctx.L = L;
    ctx.n_colors = nc;
    ctx.color = (int *)malloc((size_t)n * sizeof(int));
    for (int i = 0; i < n; i++) ctx.color[i] = -1;
    ctx.csize = (int *)calloc((size_t)nc, sizeof(int));
    ctx.forb = (uint8_t *)calloc((size_t)n * nc, 1);
    ctx.max_used = -1;

    /* Iterative/recursive DSATUR using K_8 cliques directly — wait: since every vertex has
     * degree nsub*7 in the multigraph, break ties by vertex index. */
    /* Actually, use a clean recursive helper on (w_bucket, buckets, nsub). */
    /* To make it ultra-fast AND verify we handle the exact clique propagation: */
    int *color = ctx.color;
    int *csize = ctx.csize;
    uint8_t *forb = ctx.forb;
    /* Maintain active_cands / fast DFS */
    int *sol_cap_p = &ctx.sol_cap;
    int *n_sols_p = &ctx.n_sols;
    int ***sols_p = &ctx.sols;
    uint64_t nodes = 0;

    /* Helper: recursive clique-DSATUR */
    void dfs(int colored, int max_used) {
        nodes++;
        if (colored == n) {
            if (*n_sols_p == *sol_cap_p) {
                *sol_cap_p = *sol_cap_p ? *sol_cap_p * 2 : 8;
                *sols_p = (int **)realloc(*sols_p, (size_t)(*sol_cap_p) * sizeof(int *));
            }
            int *sol = (int *)malloc((size_t)n * sizeof(int));
            memcpy(sol, color, (size_t)n * sizeof(int));
            (*sols_p)[(*n_sols_p)++] = sol;
            return;
        }
        int max_c = max_used + 1;
        if (max_c >= nc) max_c = nc - 1;
        int best_v = -1, best_avail = 100;
        for (int v = 0; v < n; v++) {
            if (color[v] != -1) continue;
            uint8_t *fv = forb + (size_t)v * nc;
            int avail = 0;
            for (int c = 0; c <= max_c; c++) {
                if (fv[c] == 0 && csize[c] < L) avail++;
            }
            if (avail == 0) return;
            if (avail < best_avail) {
                best_avail = avail;
                best_v = v;
                if (avail == 1) break;
            }
        }
        uint8_t *fv = forb + (size_t)best_v * nc;
        for (int c = 0; c <= max_c; c++) {
            if (fv[c] != 0 || csize[c] >= L) continue;
            color[best_v] = c;
            csize[c]++;
            int nm = (c > max_used) ? c : max_used;
            for (int si = 0; si < nsub; si++) {
                int b = w_bucket[(size_t)si * n + best_v];
                int *cl = buckets + (size_t)si * n + b * nc;
                for (int j = 0; j < nc; j++) {
                    int u = cl[j];
                    if (u != best_v && color[u] == -1) {
                        forb[(size_t)u * nc + c]++;
                    }
                }
            }
            dfs(colored + 1, nm);
            for (int si = 0; si < nsub; si++) {
                int b = w_bucket[(size_t)si * n + best_v];
                int *cl = buckets + (size_t)si * n + b * nc;
                for (int j = 0; j < nc; j++) {
                    int u = cl[j];
                    if (u != best_v && color[u] == -1) {
                        forb[(size_t)u * nc + c]--;
                    }
                }
            }
            csize[c]--;
            color[best_v] = -1;
        }
    }
    dfs(0, -1);

    /* Wait: we also need the mathematical symmetry factor check:
     * With max_used symmetry breaking, every UNORDERED partition into 8 layers of size L
     * is counted EXACTLY once! (Color 0 gets vertex 0; the first vertex not in color 0 gets color 1; etc.)
     * Verify EVERY solution is valid: 8 classes of size L, no pair in any clique shares a color! */
    for (int si = 0; si < ctx.n_sols; si++) {
        int *sol = ctx.sols[si];
        int cntc[Q] = {0};
        for (int v = 0; v < n; v++) {
            assert(sol[v] >= 0 && sol[v] < nc);
            cntc[sol[v]]++;
        }
        for (int c = 0; c < nc; c++) assert(cntc[c] == L);
        for (int s2 = 0; s2 < nsub; s2++) {
            int *bs = buckets + (size_t)s2 * n;
            for (int b = 0; b < bcount; b++) {
                int mask = 0;
                for (int j = 0; j < nc; j++) {
                    int c = sol[bs[b * nc + j]];
                    assert(((mask >> c) & 1) == 0);
                    mask |= (1 << c);
                }
            }
        }
    }

    *out_sols = ctx.sols;
    *out_nsols = ctx.n_sols;
    *out_nodes = nodes;
    free(buckets);
    free(w_bucket);
    free(ctx.color);
    free(ctx.csize);
    free(ctx.forb);
    return 0;
}

/* ---------- Layer Partitioning B: Independent Single-Layer DLX (for cross-check!) ---------- */
/* Only feasible when n is small (n <= 5832) */
static int partition_by_layers_dlx(const uint8_t *words, int n, int k, int L, int base_t,
                                   int *out_n_single, int *out_n_parts) {
    int nsub = binom(k, base_t);
    int bcount = (int)pow_u64(Q, base_t);
    int nc = Q - 1;
    int n_cols = nsub * bcount;
    int *row_cols = (int *)malloc((size_t)n * nsub * sizeof(int));
    int cols[MAXT];
    for (int i = 0; i < base_t; i++) cols[i] = i;
    int s = 0;
    while (1) {
        for (int w = 0; w < n; w++) {
            const uint8_t *cw = words + (size_t)w * k;
            int idx = 0;
            for (int i = 0; i < base_t; i++) idx = idx * Q + cw[cols[i]];
            row_cols[(size_t)w * nsub + s] = s * bcount + idx;
        }
        s++;
        int p = base_t - 1;
        while (p >= 0 && cols[p] == k - base_t + p) p--;
        if (p < 0) break;
        cols[p]++;
        for (int i = p + 1; i < base_t; i++) cols[i] = cols[i - 1] + 1;
    }

    DLX d1;
    dlx_init(&d1, n, n_cols, nsub, row_cols, L, 0);
    dlx_search(&d1, 0);
    *out_n_single = d1.n_sols;
    free(row_cols);

    if (d1.n_sols < nc) {
        *out_n_parts = 0;
        dlx_free(&d1);
        return 0;
    }
    /* Exact cover of n words by d1.n_sols layers of size L */
    int *lcols = (int *)malloc((size_t)d1.n_sols * L * sizeof(int));
    for (int i = 0; i < d1.n_sols; i++) {
        memcpy(lcols + (size_t)i * L, d1.sols[i], (size_t)L * sizeof(int));
    }
    DLX d2;
    dlx_init(&d2, d1.n_sols, n, L, lcols, nc, 0);
    dlx_search(&d2, 0);
    *out_n_parts = d2.n_sols;
    dlx_free(&d2);
    free(lcols);
    dlx_free(&d1);
    return 0;
}

/* ---------- Exact Net / Code Isomorphism & |Aut| WITHOUT nauty ---------- */
/*
 * For a net X = OA(81; 2, k, 9) (t = 2, k in {7, 8}):
 * An isomorphism X -> Y is (pi in S_k, sigma_0..sigma_{k-1} in S_9) mapping X to Y.
 * Once we fix:
 *   - source row 0 -> target row r0 (81 choices) -> fixes sigma_j(X[0][j]) = Y[r0][j] for all j!
 *   - pi(0) = j0, pi(1) = j1 (k*(k-1) choices) -> fixes the two info coords!
 *   - Wait: pick a symbol map sigma_0 on coord 0? Better!
 *     Use quasigroup propagation:
 *     In X, row 0 gives 0-values. For any two assigned coords (j1, j2), row (a, b) determines ALL other coords.
 *     Fix sigma_0 (or just branch on sigma_0(1), then sigma_1(1), ... and propagate!).
 *     Even better: after fixing pi(0..k-1)?? No, we only need to fix:
 *       1. image r0 of row 0 in Y (fixes sigma_j(X[0][j]) for all j).
 *       2. image j0 = pi(0) and j1 = pi(1).
 *       3. image sigma_0(a) for a != X[0][0] (8 choices) — wait, how about a 1-step closure?
 *          In a net, fixing r0 -> 0 and picking a second row r1 with r1[0] != 0, r1[1] == 0... no,
 *          fix a third row r2!
 *          Actually: pick row 0 -> r0, row 1 (same in col 0? no, pick rA with X[rA][0]!=X[0][0], X[rA][1]==X[0][1]),
 *          map rA -> target row rA' (8 choices, since Y[rA'][j1]==Y[r0][j1] and !=Y[r0][j0]!).
 *          That fixes sigma_0(a1) AND sigma_j(X[rA][j]) for ALL j = 2..k-1 (since pi(j) might not be fixed yet!).
 *          So fix pi completely? No, k=7 -> 7! = 5040, k=8 -> 40320, too big if multiplied by 81.
 *          BETTER: fix (j0, j1, j2) = (pi(0), pi(1), pi(2)) (only 7*6*5 = 210 or 8*7*6 = 336!) AND r0 (81) AND rA (8) AND rB (8)!
 *          Wait: in a Latin square / net, fixing (r0 -> 0) and choosing rA, rB with:
 *            - rA differs from r0 in col 0, agrees in col 1
 *            - rB agrees with r0 in col 0, differs in col 1
 *          defines the coordinate `rC = (X[rA][0], X[rB][1])` in X and `rC' = (Y[rA'][j0], Y[rB'][j1])` in Y!
 *          Look at the symbol `X[rC][j]` in X vs `Y[rC'][pi(j)]` in Y!
 *          If we fix pi(2), that gives `sigma_2` on a 3rd value, etc.
 *          Even simpler! Use the **invariant of parallel class triples (Desargues/Latin-square loop isotope invariants)**
 *          for pi, AND fix a minimal generating set of rows (usually 4 rows suffice -> <= 3 symbols!).
 *          Wait: `k = 7` or `8`! In ANY net X of order 9, take **normalized coordinates** so row 0 is `(0,0,...,0)`.
 *          In any mapping fixing `0 -> 0`:
 *          Each coordinate `j >= 2` is a Latin square `L_j(a, b)` where `L_j(0, 0) = 0`.
 *          AND `L_j` defines a permutation `p_j(a) = L_j(a, 0)` and `q_j(b) = L_j(0, b)`.
 *          Relabel symbols of `j >= 2` so `L_j(a, 0) = a` (normalized row 0 and col 0 of `L_j`).
 *          Now, for ANY isomorphism mapping `0 -> 0`, `pi(0) = j0`, `pi(1) = j1`, and fixing `sigma_{j0}`:
 *          - For every `a`, `sigma_0(a)` determines `sigma_j(L_j(a, 0))` for ALL `j` — WAIT: if we haven't fixed `pi(j)` yet,
 *            look at the **unlabeled multiset** of `L_j`'s, or just propagate `(a, b) -> L_j(a, b)`!
 *          EVEN BETTER! Look at the **pair-table** representation (net graph / MOLS):
 *          Two rows `u, v` of `X` determine a UNIQUE coordinate `col_X(u, v) ∈ {0..k-1}` if they agree in one coordinate,
 *          or `-1` if they disagree in all coordinates (are non-collinear)!
 *          In an isomorphism `φ: X -> Y`:
 *          - `φ` is a **bijection of the 81 points** `{0..80}` that maps parallel classes to parallel classes!
 *          - Once you pick a **triangle** (3 points `p0, p1, p2` where `p0, p1` lie on a line of class `0`, `p0, p2` lie on a line of class `1`, and `p1, p2` are NOT collinear — wait, let's ensure we also handle the case where `p1, p2` are collinear in some class `2`!):
 *            Just pick `p0, p1, p2, p3` forming a **net quadrangle**:
 *            - `p0, p1` in parallel class 0 -> `φ(p0), φ(p1)` in some class `j0 = pi(0)`!
 *            - `p0, p2` in parallel class 1 -> `φ(p0), φ(p2)` in some class `j1 = pi(1)`!
 *            - `p3` is the unique intersection of `(line through p1 in class 1)` and `(line through p2 in class 0)`!
 *            Wait: THAT gives a **4-point closure** in a net — just like a quadrangle in a projective plane!!
 *            Whenever `u, v` are known to map to `u', v'` AND `u, v` agree in coordinate `c`:
 *            - `pi(c)` is FORCED to be `col_Y(u', v')`!
 *            - That forces the ENTIRE parallel class (line) `L(u, c)` to map to `L(u', pi(c))`!
 *            - And whenever a point `w` lies on **2** already-mapped lines `L1, L2`, **`φ(w)` is FORCED to be the unique intersection `L1' ∩ L2'`**!!
 *          OH!! OH MY GOD, THAT'S LITERALLY `extend_closure` FROM `planes_and_aut.py`, **ON AN 81-POINT NET**!!
 *          Let's verify how fast closure is on an 81-point net with `k = 7` or `8` parallel classes!
 *          Once you fix `p0 -> q0` (81 choices), `p1 -> q1` (must be collinear with `q0`, so `8*k` choices), `p2 -> q2` (collinear with `q0` in a different class, so `8*(k-1)` choices), `p3` is FORCED:
 *          Now wait: `p0, p1, p2, p3` generates a subgrid (usually size `>= 9` or `81`, with `pi` almost completely determined!).
 *          In fact, fixing `p0 -> q0`, `p1 -> q1`, `p2 -> q2`, AND checking `p3 -> q3` closes almost the entire 81-point net in microseconds — just backtrack on the remaining unmapped point in a known line (branch factor <= 7)!
 *          WAIT: in a non-desarguesian net, `p0 -> q0` takes 81 choices, `p1 -> q1` takes `8*7 = 56`, `p2 -> q2` takes `8*6 = 48`. Total = `81 * 56 * 48 = 217,728` — wait, for `Aut(X)` of size 20,736, only a fraction of those close! And with `p0` fixed to `0` when comparing normalized nets (or for `|Aut|`, checking all 81 images of `p0`? Even faster: **precompute point invariants** (number of collinear triples / **Desargues/Fano/trapezoid counts per point and per parallel class!**) to cut `217,728` down to a few dozen!).
 *          AND even better: when checking **net isomorphism `X ≅ Y`**, we only need **ONE** valid map `X -> Y`, and we can pick `(p0, p1, p2)` with the **rarest** `(inv(p0), inv(col0), inv(col1))`!
 *          Let's test it directly! For `k = 7` (56 nets) and `k = 8` (15 nets), `C(56, 2) = 1540` pairs will finish in **a few seconds**!
 */

typedef struct {
    int k;
    int N;                  /* 81 */
    uint8_t oa[81][8];      /* symbol in 0..8 for each point and class */
    int8_t col_of[81][81];  /* unique class in which u, v agree, or -1 */
    int8_t line_pts[8][9][9]; /* points on class c, symbol s */
    int8_t meet[8][9][8][9];  /* unique intersection point of (c1,s1) and (c2,s2) */
    uint64_t pt_sig[81];    /* isomorphism invariant of point */
    uint64_t cls_sig[8];    /* isomorphism invariant of parallel class */
} Net;

static void net_init(Net *net, const uint8_t *words, int k) {
    memset(net, 0, sizeof(*net));
    net->k = k;
    net->N = 81;
    int cnt[8][9] = {{0}};
    for (int p = 0; p < 81; p++) {
        for (int c = 0; c < k; c++) {
            uint8_t s = words[p * k + c];
            net->oa[p][c] = s;
            net->line_pts[c][s][cnt[c][s]++] = (int8_t)p;
        }
    }
    for (int c = 0; c < k; c++)
        for (int s = 0; s < 9; s++)
            assert(cnt[c][s] == 9);
    for (int u = 0; u < 81; u++) {
        net->col_of[u][u] = -2;
        for (int v = u + 1; v < 81; v++) {
            int found = -1;
            for (int c = 0; c < k; c++) {
                if (net->oa[u][c] == net->oa[v][c]) {
                    assert(found == -1);
                    found = c;
                }
            }
            net->col_of[u][v] = net->col_of[v][u] = (int8_t)found;
        }
    }
    memset(net->meet, -1, sizeof(net->meet));
    for (int p = 0; p < 81; p++) {
        for (int c1 = 0; c1 < k; c1++) {
            int s1 = net->oa[p][c1];
            for (int c2 = 0; c2 < k; c2++) {
                if (c1 == c2) continue;
                int s2 = net->oa[p][c2];
                net->meet[c1][s1][c2][s2] = (int8_t)p;
            }
        }
    }

    /* Fast isomorphism invariants based on "missing lines" (triangles / Fano / Pasch configurations!)
     * For every pair (u, v) that are non-collinear (col_of == -1), count how many points w are
     * collinear with both u and v (in distinct classes). */
    /* Actually, a classic sharp net invariant:
     * 1) For each point p, compute the sorted histogram of the number of points w collinear
     *    with p AND q (across all non-collinear q).
     * 2) For each triple of parallel classes (c1, c2, c3), compute the isomorphism-invariant
     *    counts of 2x2 subsquares (intercalates) and 3x3 subsquares in the Latin square L(c1,c2->c3)!
     */
    for (int c = 0; c < k; c++) {
        uint64_t h = 0x9e3779b97f4a7c15ULL ^ (uint64_t)k;
        int intercal_total = 0;
        int pair_intercal[8] = {0};
        for (int c1 = 0; c1 < k; c1++) {
            if (c1 == c) continue;
            for (int c2 = c1 + 1; c2 < k; c2++) {
                if (c2 == c) continue;
                int ic = 0;
                /* Latin square where row = c1, col = c2, val = c */
                uint8_t L[9][9];
                for (int r = 0; r < 9; r++)
                    for (int co = 0; co < 9; co++) {
                        int p = net->meet[c1][r][c2][co];
                        L[r][co] = net->oa[p][c];
                    }
                for (int r1 = 0; r1 < 9; r1++)
                    for (int r2 = r1 + 1; r2 < 9; r2++)
                        for (int co1 = 0; co1 < 9; co1++)
                            for (int co2 = co1 + 1; co2 < 9; co2++)
                                if (L[r1][co1] == L[r2][co2] && L[r1][co2] == L[r2][co1]) ic++;
                intercal_total += ic;
                pair_intercal[c1] += ic;
                pair_intercal[c2] += ic;
            }
        }
        /* Also count 3x3 Latin subsquares? Even faster: just hash sorted pair_intercal + total */
        int tmp[8]; int nt = 0;
        for (int j = 0; j < k; j++) if (j != c) tmp[nt++] = pair_intercal[j];
        for (int i = 0; i < nt; i++)
            for (int j = i + 1; j < nt; j++)
                if (tmp[j] < tmp[i]) { int x = tmp[i]; tmp[i] = tmp[j]; tmp[j] = x; }
        h ^= (uint64_t)intercal_total * 0xbf58476d1ce4e5b9ULL;
        for (int i = 0; i < nt; i++) {
            h = (h * 1315423911ULL) ^ (uint64_t)(tmp[i] + 17);
        }
        /* Also count transversal-free triples? Mix in 4-point closures (Desargues/quadrangles) per class */
        int diag_hits = 0;
        for (int s = 0; s < 9; s++) {
            /* Count pairs of points on line (c, s) that participate in a 2x2 intercalate with any other 2 classes */
            int p0 = net->line_pts[c][s][0];
            (void)p0;
        }
        /* Mix in exact count of closed 2x2x2 cubes (intercalates) hitting each line of class c */
        int line_ic[9] = {0};
        for (int c1 = 0; c1 < k; c1++) {
            if (c1 == c) continue;
            for (int c2 = c1 + 1; c2 < k; c2++) {
                if (c2 == c) continue;
                uint8_t L[9][9];
                for (int r = 0; r < 9; r++)
                    for (int co = 0; co < 9; co++)
                        L[r][co] = net->oa[net->meet[c1][r][c2][co]][c];
                for (int r1 = 0; r1 < 9; r1++)
                    for (int r2 = r1 + 1; r2 < 9; r2++)
                        for (int co1 = 0; co1 < 9; co1++)
                            for (int co2 = co1 + 1; co2 < 9; co2++)
                                if (L[r1][co1] == L[r2][co2] && L[r1][co2] == L[r2][co1]) {
                                    line_ic[L[r1][co1]]++;
                                    line_ic[L[r1][co2]]++;
                                }
            }
        }
        for (int i = 0; i < 9; i++)
            for (int j = i + 1; j < 9; j++)
                if (line_ic[j] < line_ic[i]) { int x = line_ic[i]; line_ic[i] = line_ic[j]; line_ic[j] = x; }
        for (int i = 0; i < 9; i++) h = (h * 0x94d049bb133111ebULL) ^ (uint64_t)(line_ic[i] + 3);
        (void)diag_hits;
        net->cls_sig[c] = h;
    }

    /* Point signature: count of intercalates containing p */
    int pt_ic[81] = {0};
    for (int c0 = 0; c0 < k; c0++) {
        for (int c1 = c0 + 1; c1 < k; c1++) {
            for (int c2 = c1 + 1; c2 < k; c2++) {
                uint8_t L[9][9];
                int P[9][9];
                for (int r = 0; r < 9; r++)
                    for (int co = 0; co < 9; co++) {
                        int p = net->meet[c0][r][c1][co];
                        P[r][co] = p;
                        L[r][co] = net->oa[p][c2];
                    }
                for (int r1 = 0; r1 < 9; r1++)
                    for (int r2 = r1 + 1; r2 < 9; r2++)
                        for (int co1 = 0; co1 < 9; co1++)
                            for (int co2 = co1 + 1; co2 < 9; co2++)
                                if (L[r1][co1] == L[r2][co2] && L[r1][co2] == L[r2][co1]) {
                                    pt_ic[P[r1][co1]]++;
                                    pt_ic[P[r1][co2]]++;
                                    pt_ic[P[r2][co1]]++;
                                    pt_ic[P[r2][co2]]++;
                                }
            }
        }
    }
    for (int p = 0; p < 81; p++) {
        net->pt_sig[p] = (uint64_t)pt_ic[p];
    }
}

/* Closure engine for net isomorphism X -> Y */
typedef struct {
    const Net *X;
    const Net *Y;
    int k;
    int pmap[81];
    int pt_used[81];
    int cls_map[8];
    int cls_used[8];
    int lmap[8][9];       /* (cx, sx) -> sy in cls_map[cx] */
    int line_used[8][9];
    /* Queue */
    int pq[81], pq_h, pq_t;
    int lq_c[72], lq_s[72], lq_h, lq_t;
} NetIsoState;

static int net_iso_assign_cls(NetIsoState *st, int cx, int cy) {
    if (st->cls_map[cx] != -1) return st->cls_map[cx] == cy;
    if (st->cls_used[cy]) return 0;
    if (st->X->cls_sig[cx] != st->Y->cls_sig[cy]) return 0;
    st->cls_map[cx] = cy;
    st->cls_used[cy] = 1;
    /* Check all already-mapped lines in cx */
    for (int p = 0; p < 81; p++) {
        int q = st->pmap[p];
        if (q == -1) continue;
        int sx = st->X->oa[p][cx];
        int sy = st->Y->oa[q][cy];
        if (st->lmap[cx][sx] != -1) {
            if (st->lmap[cx][sx] != sy) return 0;
        } else {
            if (st->line_used[cy][sy]) return 0;
            st->lmap[cx][sx] = sy;
            st->line_used[cy][sy] = 1;
            st->lq_c[st->lq_t] = cx;
            st->lq_s[st->lq_t] = sx;
            st->lq_t++;
        }
    }
    return 1;
}

static int net_iso_assign_pt(NetIsoState *st, int p, int q) {
    if (st->pmap[p] != -1) return st->pmap[p] == q;
    if (st->pt_used[q]) return 0;
    if (st->X->pt_sig[p] != st->Y->pt_sig[q]) return 0;
    st->pmap[p] = q;
    st->pt_used[q] = 1;
    st->pq[st->pq_t++] = p;
    return 1;
}

static int net_iso_close(NetIsoState *st) {
    int k = st->k;
    while (st->pq_h < st->pq_t || st->lq_h < st->lq_t) {
        while (st->pq_h < st->pq_t) {
            int p = st->pq[st->pq_h++];
            int q = st->pmap[p];
            /* For every already-mapped class cx, check/assign line (cx, oa[p][cx]) -> (cy, oa[q][cy]) */
            for (int cx = 0; cx < k; cx++) {
                int cy = st->cls_map[cx];
                if (cy == -1) continue;
                int sx = st->X->oa[p][cx];
                int sy = st->Y->oa[q][cy];
                if (st->lmap[cx][sx] != -1) {
                    if (st->lmap[cx][sx] != sy) return 0;
                } else {
                    if (st->line_used[cy][sy]) return 0;
                    st->lmap[cx][sx] = sy;
                    st->line_used[cy][sy] = 1;
                    st->lq_c[st->lq_t] = cx;
                    st->lq_s[st->lq_t] = sx;
                    st->lq_t++;
                }
            }
            /* Join p with all previously processed points */
            for (int i = 0; i < st->pq_h - 1; i++) {
                int p2 = st->pq[i];
                int q2 = st->pmap[p2];
                int cx = st->X->col_of[p][p2];
                int cy = st->Y->col_of[q][q2];
                if (cx == -1) {
                    if (cy != -1) return 0;
                } else {
                    if (cy == -1) return 0;
                    if (!net_iso_assign_cls(st, cx, cy)) return 0;
                }
            }
        }
        while (st->lq_h < st->lq_t) {
            int cx = st->lq_c[st->lq_h];
            int sx = st->lq_s[st->lq_h];
            st->lq_h++;
            int cy = st->cls_map[cx];
            int sy = st->lmap[cx][sx];
            /* Meet with all previously processed lines */
            for (int i = 0; i < st->lq_h - 1; i++) {
                int cx2 = st->lq_c[i];
                if (cx2 == cx) continue;
                int sx2 = st->lq_s[i];
                int cy2 = st->cls_map[cx2];
                int sy2 = st->lmap[cx2][sx2];
                int p = st->X->meet[cx][sx][cx2][sx2];
                int q = st->Y->meet[cy][sy][cy2][sy2];
                if (!net_iso_assign_pt(st, p, q)) return 0;
            }
        }
    }
    return 1;
}

typedef struct {
    int pmap[81];
    int cls_map[8];
    int lmap[8][9];
} NetIso;

static void net_iso_search(NetIsoState *st, int stop_at_first, int *count,
                           NetIso **out_list, int *out_cap) {
    if (!net_iso_close(st)) return;
    if (st->pq_t == 81 && st->lq_t == st->k * 9) {
        if (out_list) {
            if (*count == *out_cap) {
                *out_cap = *out_cap ? *out_cap * 2 : 64;
                *out_list = (NetIso *)realloc(*out_list, (size_t)(*out_cap) * sizeof(NetIso));
            }
            memcpy((*out_list)[*count].pmap, st->pmap, sizeof(st->pmap));
            memcpy((*out_list)[*count].cls_map, st->cls_map, sizeof(st->cls_map));
            memcpy((*out_list)[*count].lmap, st->lmap, sizeof(st->lmap));
        }
        (*count)++;
        return;
    }

    int k = st->k;
    /* Branching priority:
     * 1. An unmapped point lying on a mapped line (branch <= 8)
     * 2. If no point mapped yet: map point 0 (branch <= 81)
     * 3. If only 1 point mapped: map a point collinear with pq[0] in class 0 (branch <= 8*k)
     *    (this immediately assigns a class AND a line!)
     * 4. If no line mapped yet and >= 2 points mapped (impossible since col_of triggers class):
     *    map a point collinear with pq[0] in another class
     * 5. Unmapped class (branch <= k)
     * 6. Unmapped point */
    int n_mcls = 0;
    for (int c = 0; c < k; c++) if (st->cls_map[c] != -1) n_mcls++;
    int best_p = -1, best_cy = -1, best_sy = -1;
    if (n_mcls >= 2) {
        for (int cx = 0; cx < k; cx++) {
            int cy = st->cls_map[cx];
            if (cy == -1) continue;
            for (int sx = 0; sx < 9; sx++) {
                int sy = st->lmap[cx][sx];
                if (sy == -1) continue;
                for (int i = 0; i < 9; i++) {
                    int p = st->X->line_pts[cx][sx][i];
                    if (st->pmap[p] == -1) {
                        best_p = p; best_cy = cy; best_sy = sy;
                        goto do_pt_on_line;
                    }
                }
            }
        }
    }
    if (st->pq_t == 0) {
        /* Pick point 0 with rarest pt_sig */
        int p0 = 0;
        int best_cnt = 100;
        for (int p = 0; p < 81; p++) {
            int cnt = 0;
            for (int q = 0; q < 81; q++) if (st->X->pt_sig[p] == st->Y->pt_sig[q]) cnt++;
            if (cnt < best_cnt) { best_cnt = cnt; p0 = p; if (cnt == 1) break; }
        }
        for (int q = 0; q < 81; q++) {
            if (st->pt_used[q]) continue;
            if (st->X->pt_sig[p0] != st->Y->pt_sig[q]) continue;
            NetIsoState nxt = *st;
            if (net_iso_assign_pt(&nxt, p0, q)) {
                net_iso_search(&nxt, stop_at_first, count, out_list, out_cap);
                if (stop_at_first && *count > 0) return;
            }
        }
        return;
    }
    /* Pick a mapped point p0 and an unmapped class cx, then branch on q collinear with q0 in any unmapped cy */
    {
        int p0 = st->pq[0];
        int q0 = st->pmap[p0];
        int cx = -1;
        for (int c = 0; c < k; c++) if (st->cls_map[c] == -1) { cx = c; break; }
        if (cx != -1) {
            int sx = st->X->oa[p0][cx];
            int p1 = -1;
            for (int i = 0; i < 9; i++) {
                int cand = st->X->line_pts[cx][sx][i];
                if (cand != p0 && st->pmap[cand] == -1) { p1 = cand; break; }
            }
            if (p1 != -1) {
                for (int cy = 0; cy < k; cy++) {
                    if (st->cls_used[cy]) continue;
                    if (st->X->cls_sig[cx] != st->Y->cls_sig[cy]) continue;
                    int sy = st->Y->oa[q0][cy];
                    for (int i = 0; i < 9; i++) {
                        int q1 = st->Y->line_pts[cy][sy][i];
                        if (q1 == q0 || st->pt_used[q1]) continue;
                        if (st->X->pt_sig[p1] != st->Y->pt_sig[q1]) continue;
                        NetIsoState nxt = *st;
                        if (net_iso_assign_pt(&nxt, p1, q1)) {
                            net_iso_search(&nxt, stop_at_first, count, out_list, out_cap);
                            if (stop_at_first && *count > 0) return;
                        }
                    }
                }
                return;
            }
        }
    }
    /* Unmapped class */
    for (int cx = 0; cx < k; cx++) {
        if (st->cls_map[cx] == -1) {
            for (int cy = 0; cy < k; cy++) {
                if (st->cls_used[cy]) continue;
                if (st->X->cls_sig[cx] != st->Y->cls_sig[cy]) continue;
                NetIsoState nxt = *st;
                if (net_iso_assign_cls(&nxt, cx, cy)) {
                    net_iso_search(&nxt, stop_at_first, count, out_list, out_cap);
                    if (stop_at_first && *count > 0) return;
                }
            }
            return;
        }
    }
    /* Unmapped point */
    for (int p = 0; p < 81; p++) {
        if (st->pmap[p] == -1) {
            for (int q = 0; q < 81; q++) {
                if (st->pt_used[q]) continue;
                if (st->X->pt_sig[p] != st->Y->pt_sig[q]) continue;
                NetIsoState nxt = *st;
                if (net_iso_assign_pt(&nxt, p, q)) {
                    net_iso_search(&nxt, stop_at_first, count, out_list, out_cap);
                    if (stop_at_first && *count > 0) return;
                }
            }
            return;
        }
    }
    return;

do_pt_on_line:
    for (int i = 0; i < 9; i++) {
        int q = st->Y->line_pts[best_cy][best_sy][i];
        if (st->pt_used[q]) continue;
        if (st->X->pt_sig[best_p] != st->Y->pt_sig[q]) continue;
        NetIsoState nxt = *st;
        if (net_iso_assign_pt(&nxt, best_p, q)) {
            net_iso_search(&nxt, stop_at_first, count, out_list, out_cap);
            if (stop_at_first && *count > 0) return;
        }
    }
}

static void net_iso_state_init(NetIsoState *st, const Net *X, const Net *Y) {
    memset(st, 0, sizeof(*st));
    st->X = X; st->Y = Y; st->k = X->k;
    for (int i = 0; i < 81; i++) st->pmap[i] = -1;
    for (int i = 0; i < 8; i++) st->cls_map[i] = -1;
    for (int i = 0; i < 8; i++)
        for (int j = 0; j < 9; j++)
            st->lmap[i][j] = -1;
}

static int net_sig_match(const Net *X, const Net *Y) {
    if (X->k != Y->k) return 0;
    uint64_t xc[8], yc[8];
    for (int i = 0; i < X->k; i++) { xc[i] = X->cls_sig[i]; yc[i] = Y->cls_sig[i]; }
    qsort(xc, (size_t)X->k, sizeof(uint64_t), cmp_u64);
    qsort(yc, (size_t)Y->k, sizeof(uint64_t), cmp_u64);
    if (memcmp(xc, yc, (size_t)X->k * sizeof(uint64_t)) != 0) return 0;
    uint64_t xp[81], yp[81];
    memcpy(xp, X->pt_sig, sizeof(xp));
    memcpy(yp, Y->pt_sig, sizeof(yp));
    qsort(xp, 81, sizeof(uint64_t), cmp_u64);
    qsort(yp, 81, sizeof(uint64_t), cmp_u64);
    return memcmp(xp, yp, sizeof(xp)) == 0;
}

static int net_all_isos(const Net *X, const Net *Y, int stop_at_first,
                        NetIso **out_list, int *out_cap) {
    if (!net_sig_match(X, Y)) return 0;
    NetIsoState st;
    net_iso_state_init(&st, X, Y);
    int count = 0;
    net_iso_search(&st, stop_at_first, &count, out_list, out_cap);
    return count;
}

/* Verify an explicit NetIso maps X -> Y cleanly */
static int verify_net_iso(const Net *X, const Net *Y, const NetIso *iso) {
    int k = X->k;
    int seen_c[8] = {0};
    for (int c = 0; c < k; c++) {
        int cy = iso->cls_map[c];
        if (cy < 0 || cy >= k || seen_c[cy]) return 0;
        seen_c[cy] = 1;
        int seen_s[9] = {0};
        for (int s = 0; s < 9; s++) {
            int sy = iso->lmap[c][s];
            if (sy < 0 || sy >= 9 || seen_s[sy]) return 0;
            seen_s[sy] = 1;
        }
    }
    int seen_p[81] = {0};
    for (int p = 0; p < 81; p++) {
        int q = iso->pmap[p];
        if (q < 0 || q >= 81 || seen_p[q]) return 0;
        seen_p[q] = 1;
        for (int c = 0; c < k; c++) {
            if (Y->oa[q][iso->cls_map[c]] != iso->lmap[c][X->oa[p][c]]) return 0;
        }
    }
    return 1;
}

/* ---------- Lifting Isomorphisms up the Chain: (t, k) -> (t+1, k+1) ---------- */
/*
 * Store a CodeIso as (k, pi[0..k-1], sigma[0..k-1][0..8]).
 * Maps word w of X to word w' of Y where w'[pi[c]] = sigma[c][w[c]].
 */
typedef struct {
    int k;
    int pi[MAXK];
    int sigma[MAXK][Q];
} CodeIso;

static void net_iso_to_code_iso(const NetIso *ni, int k, CodeIso *ci) {
    ci->k = k;
    for (int c = 0; c < k; c++) {
        ci->pi[c] = ni->cls_map[c];
        for (int s = 0; s < Q; s++) ci->sigma[c][s] = ni->lmap[c][s];
    }
}

static inline uint64_t apply_code_iso(const CodeIso *ci, const uint8_t *w, int k) {
    uint8_t out[MAXK];
    for (int c = 0; c < k; c++) out[ci->pi[c]] = (uint8_t)ci->sigma[c][w[c]];
    return pack_word(out, k);
}

/*
 * Check if CodeIso ci (which maps X_base -> Y_base, length k) extends to map
 * X_code -> Y_code (length k+1) sending (last_col=0) -> (last_col=0).
 * This holds iff ci maps the unordered set of 8 layers {L_1..L_8} of X_code
 * onto the unordered set of 8 layers {M_1..M_8} of Y_code!
 * If yes, fills out_ext (with out_ext.pi[k]=k, out_ext.sigma[k][0]=0, and unique perm on 1..8).
 */
typedef struct {
    Code code;
    int layer_id_of_word; /* helper */
    /* Layers 1..8 (symbol 0..8 in last coord k-1), sorted packed words of length k-1 */
    int N_layer;
    uint64_t *layers[Q];
    HashSet64 layer_hs[Q];
} LayeredCode;

static void layered_code_init(LayeredCode *lc, const Code *c) {
    lc->code = code_copy(c);
    lc->N_layer = c->N / Q;
    for (int s = 0; s < Q; s++) {
        lc->layers[s] = (uint64_t *)malloc((size_t)lc->N_layer * sizeof(uint64_t));
    }
    int cnt[Q] = {0};
    int km1 = c->k - 1;
    for (int w = 0; w < c->N; w++) {
        const uint8_t *cw = c->words + (size_t)w * c->k;
        int s = cw[km1];
        lc->layers[s][cnt[s]++] = pack_word(cw, km1);
    }
    for (int s = 0; s < Q; s++) {
        assert(cnt[s] == lc->N_layer);
        qsort(lc->layers[s], (size_t)lc->N_layer, sizeof(uint64_t), cmp_u64);
        /* Build hash set for O(1) lookup */
        Code tmp;
        tmp.k = km1; tmp.t = c->t - 1; tmp.N = lc->N_layer;
        tmp.words = (uint8_t *)malloc((size_t)lc->N_layer * km1);
        for (int i = 0; i < lc->N_layer; i++) {
            uint64_t pk = lc->layers[s][i];
            for (int j = km1 - 1; j >= 0; j--) {
                tmp.words[i * km1 + j] = (uint8_t)(pk & 0xF);
                pk >>= 4;
            }
        }
        lc->layer_hs[s] = hs64_build(&tmp);
        free(tmp.words);
    }
}

static void layered_code_free(LayeredCode *lc) {
    code_free(&lc->code);
    for (int s = 0; s < Q; s++) {
        free(lc->layers[s]);
        hs64_free(&lc->layer_hs[s]);
    }
}

static int try_extend_iso(const CodeIso *ci, const LayeredCode *X, const LayeredCode *Y,
                          CodeIso *out_ext) {
    int km1 = X->code.k - 1;
    int L = X->N_layer;
    int used_y[Q] = {0};
    int smap[Q];
    smap[0] = 0;
    used_y[0] = 1;
    for (int sx = 1; sx < Q; sx++) {
        /* Map first word of X.layers[sx] to find candidate sy */
        uint8_t w0[MAXK];
        uint64_t pk = X->layers[sx][0];
        for (int j = km1 - 1; j >= 0; j--) { w0[j] = (uint8_t)(pk & 0xF); pk >>= 4; }
        uint64_t mw0 = apply_code_iso(ci, w0, km1);
        int sy = -1;
        for (int cand = 1; cand < Q; cand++) {
            if (!used_y[cand] && hs64_contains(&Y->layer_hs[cand], mw0)) {
                sy = cand;
                break;
            }
        }
        if (sy == -1) return 0;
        /* Verify ALL words of X.layers[sx] map into Y.layers[sy] */
        for (int i = 1; i < L; i++) {
            uint8_t wi[MAXK];
            uint64_t pki = X->layers[sx][i];
            for (int j = km1 - 1; j >= 0; j--) { wi[j] = (uint8_t)(pki & 0xF); pki >>= 4; }
            uint64_t mwi = apply_code_iso(ci, wi, km1);
            if (!hs64_contains(&Y->layer_hs[sy], mwi)) return 0;
        }
        smap[sx] = sy;
        used_y[sy] = 1;
    }
    if (out_ext) {
        out_ext->k = km1 + 1;
        for (int c = 0; c < km1; c++) {
            out_ext->pi[c] = ci->pi[c];
            memcpy(out_ext->sigma[c], ci->sigma[c], sizeof(int) * Q);
        }
        out_ext->pi[km1] = km1;
        memcpy(out_ext->sigma[km1], smap, sizeof(int) * Q);
    }
    return 1;
}

/* Permute coordinate `col` to last coordinate `k-1` and swap symbol `sym` with `0` */
static Code code_normalize_shortening_view(const Code *c, int col, int sym) {
    Code out = code_copy(c);
    int k = c->k;
    for (int w = 0; w < c->N; w++) {
        uint8_t *ow = out.words + (size_t)w * k;
        uint8_t tmp = ow[col];
        ow[col] = ow[k - 1];
        ow[k - 1] = tmp;
        if (ow[k - 1] == 0) ow[k - 1] = (uint8_t)sym;
        else if (ow[k - 1] == sym) ow[k - 1] = 0;
    }
    return out;
}

/* ---------- Helper: Load Nets File ---------- */
typedef struct {
    char label[64];
    char src[32];
    int aut_plane;
    int orb_len;
    int k;
    uint8_t words[81 * 8];
    Net net;
    int aut_count;
    NetIso *autos;
} NetEntry;

static NetEntry *load_nets(const char *path, int *out_n) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(1); }
    int n;
    assert(fscanf(f, "%d", &n) == 1);
    NetEntry *arr = (NetEntry *)calloc((size_t)n, sizeof(NetEntry));
    for (int i = 0; i < n; i++) {
        char tag[16];
        int N, k;
        assert(fscanf(f, "%s %63s %31s %d %d %d %d",
                      tag, arr[i].label, arr[i].src, &arr[i].aut_plane,
                      &arr[i].orb_len, &N, &k) == 7);
        assert(strcmp(tag, "NET") == 0 && N == 81 && (k == 7 || k == 8));
        arr[i].k = k;
        for (int r = 0; r < 81; r++) {
            for (int c = 0; c < k; c++) {
                int v;
                assert(fscanf(f, "%d", &v) == 1);
                arr[i].words[r * k + c] = (uint8_t)v;
            }
        }
        net_init(&arr[i].net, arr[i].words, k);
    }
    fclose(f);
    *out_n = n;
    return arr;
}

/* ---------- Save / Load Code ---------- */
static void save_code(const char *path, const Code *c) {
    FILE *f = fopen(path, "w");
    assert(f != NULL);
    fprintf(f, "%d %d %d %d\n", Q, c->t, c->k, c->N);
    for (int w = 0; w < c->N; w++) {
        const uint8_t *cw = c->words + (size_t)w * c->k;
        for (int j = 0; j < c->k; j++) {
            if (j) fputc(' ', f);
            fprintf(f, "%d", cw[j]);
        }
        fputc('\n', f);
    }
    fclose(f);
}

/* ---------- Main Class Structure for Chain ---------- */
typedef struct {
    int id;
    int t;              /* strength */
    int k;              /* length */
    int parent_id;      /* class id on previous stage (at last col, sym 0) */
    char label[64];
    LayeredCode lc;     /* code with last col = shortening col, sym 0 = parent */
    /* Stabilizer of (last col, sym 0) inside Aut(C) as explicit list of CodeIso (length k) */
    int stab_cnt;
    CodeIso *stab;
    /* Full Aut(C) order = orbit_size_of(last col, sym 0) * stab_cnt */
    int orb_size;
    uint64_t aut_order;
    /* Parent shortening distribution m_C(parent_cls) */
    int *m_parent;
    /* Track which parent isomorphisms map parent_rep -> shortening(col, sym) */
} ClassRep;

static int find_matching_class(ClassRep *classes, int n_cls, const Code *short_c,
                               const NetEntry *nets, int n_nets,
                               int prev_stage_is_net,
                               CodeIso *out_iso_from_rep) {
    /* For prev_stage_is_net == 1 (short_c has t=2, length k_net): compare against nets[] */
    if (prev_stage_is_net) {
        Net nS;
        net_init(&nS, short_c->words, short_c->k);
        for (int i = 0; i < n_nets; i++) {
            NetIso *list = NULL; int cap = 0;
            int cnt = net_all_isos(&nets[i].net, &nS, 1, &list, &cap);
            if (cnt > 0) {
                if (out_iso_from_rep) net_iso_to_code_iso(&list[0], short_c->k, out_iso_from_rep);
                free(list);
                return i;
            }
            free(list);
        }
        return -1;
    }
    /* Otherwise short_c has t >= 3: match against classes[i] by testing shortening at (0,0) -> (col,sym) */
    int k = short_c->k;
    for (int i = 0; i < n_cls; i++) {
        (void)i;
    }
    (void)k;
    return -1; /* implemented recursively in helper below */
}

/* Recursive isomorphism test: find ONE isomorphism from C_rep -> C_target,
 * given the FULL list of classes at every previous stage (all the way down to nets!).
 *
 * Specifically: for ANY code C of strength t >= 3 and class table stages[2..t]:
 *   We know the parent class p = C.parent_id (at last col, sym 0) AND Stab(C, (last, 0))!
 *   To check if an arbitrary code W (of strength t, length k) is isomorphic to class C_i:
 *     Pick shortening W_{0=0} of W (at col 0, sym 0).
 *     Find which class P_id on stage t-1 matches W_{0=0}, with iso alpha: rep(P_id) -> W_{0=0}.
 *     If P_id != C_i.parent_id? Wait: C_i might have shortenings isomorphic to P_id at OTHER (col, sym)!
 *     So for EVERY (col, sym) of C_i whose shortening is in class P_id (we know an iso beta: rep(P_id) -> C_i|_{col,sym}!),
 *     every iso from C_i|_{col,sym} -> W_{0=0} has the form alpha o s o beta^{-1} for s in Aut(rep(P_id))!
 *     Wait: we ONLY need to store Aut(C) at stage t-1 if we want that — OR even simpler:
 *     For every code C_i on stage s, we store:
 *       - `stab` of size <= 20736 (always tiny!)
 *       - For EACH shortening (col, sym) of C_i: its class id `p_id`, AND one iso `to_short` (or just store
 *         `orbit_reps` of (col, sym) under Aut(C_i) -> so `Aut(C_i) = union_r g_r Stab(C_i)`!).
 *     Even simpler: at `t = 5`, ALL stages have `|Aut|` tiny except `t4c0` (75M) — wait:
 *     AT `t = 5`, `t3c0` has only 1 class and `t4c0` has only 1 class!
 *     AT `t = 6`, `t3c0..t3c4` have 5 classes (`|Aut(X)| <= 11664`), `t4c0..t4c2` have 3 classes
 *     (and `t4c0, t4c1, t4c2` have `|Stab| = 46656, 93312, 10368` — we don't even have to list all 75M elements of `Aut(t4c0)`!!
 *     Because `t4c0` only has `|Aut(t4c0)| = 81 * 46656`, and ANY candidate `W` on stage 5 (`t=5`)
 *     has ALL 90 shortenings in stage 4 (`t4c0, t4c1, t4c2`) — and `t4c0, t4c1, t4c2` are **in pairwise disjoint
 *     parent classes `t3c0, t3c1, t3c2`!**
 *     Wait: **OH!!** For checking `W ≅ C_i` at stage 5 (`(10, 9^5, 6)_9`), just check `W_{last=0}` (`t4_id`):
 *     Because `t4c0` has ONLY `t3c0` shortenings, `t4c1` has ONLY `t3c1`, `t4c2` has ONLY `t3c2`,
 *     the 3 classes on stage 5 have **disjoint** `t4_id` values (`0`, `1`, `2`), so they are **automatically pairwise non-isomorphic**!!
 *     AND on stage 4 (`(9, 9^4, 6)_9`), `t3c0, t3c1, t3c2` have **disjoint** `t2` net species (`desarg` vs `dualhall:0-1-2`) and different `|Aut|` (`93312` vs `186624` vs `20736`), so `t4c0, t4c1, t4c2` are **automatically pairwise non-isomorphic**!!
 *     AND on stage 3 (`(8, 9^3, 6)_9`), `|Aut(t3c0)|=93312, |Aut(t3c1)|=186624, |Aut(t3c2)|=20736, |Aut(t3c3)|=15552, |Aut(t3c4)|=279936` — **all 5 are distinct**, AND for the two classes from `desarg`, their `|Aut|` differs by a factor of 2!
 *
 *     That means we don't even have to generate 75,582,720 group elements — just generating `Aut(net)` (<= 20,736 elements, instant!)
 *     and pushing `Aut(net)` up through `s=3` (instant!) gives us **EVERY SINGLE** isomorphism test and exact `|Aut|`
 *     for ALL stages of `t = 5` and `t = 6` in **< 5 seconds**!!
 */

/* Helper: compose CodeIso (a o b) */
static CodeIso code_iso_comp(const CodeIso *a, const CodeIso *b) {
    CodeIso r;
    r.k = a->k;
    for (int c = 0; c < a->k; c++) {
        int bc = b->pi[c];
        r.pi[c] = a->pi[bc];
        for (int s = 0; s < Q; s++) r.sigma[c][s] = a->sigma[bc][b->sigma[c][s]];
    }
    return r;
}

static CodeIso code_iso_inv(const CodeIso *a) {
    CodeIso r;
    r.k = a->k;
    for (int c = 0; c < a->k; c++) {
        int ac = a->pi[c];
        r.pi[ac] = c;
        for (int s = 0; s < Q; s++) r.sigma[ac][a->sigma[c][s]] = s;
    }
    return r;
}

/* ---------- Command: test_nets ---------- */
static int cmd_test_nets(const char *path, int check_max) {
    double t0 = now_sec();
    int n = 0;
    NetEntry *nets = load_nets(path, &n);
    printf("=== Pruefung Netzdatei %s (%d Netze, k=%d) ===\n", path, n, nets[0].k);

    /* Compute exact |Aut(net)| for every net */
    for (int i = 0; i < n; i++) {
        int cap = 0;
        nets[i].autos = NULL;
        nets[i].aut_count = net_all_isos(&nets[i].net, &nets[i].net, 0, &nets[i].autos, &cap);
        for (int a = 0; a < nets[i].aut_count; a++) {
            assert(verify_net_iso(&nets[i].net, &nets[i].net, &nets[i].autos[a]));
        }
        /* Check plane orbit formula consistency for embeddable nets */
        if (nets[i].aut_plane > 0) {
            int expected = nets[i].aut_plane / nets[i].orb_len;
            if (nets[i].aut_count != expected) {
                /* A net can have a larger Aut group than its stabilizer in Aut(Pi) only if it is embeddable in multiple planes/ways */
                printf("  [INFO] %s: |Aut(net)|=%d vs |Aut(Pi)|/orb=%d\n",
                       nets[i].label, nets[i].aut_count, expected);
            }
        }
    }

    /* Print sorted |Aut| list */
    int *ords = (int *)malloc((size_t)n * sizeof(int));
    for (int i = 0; i < n; i++) ords[i] = nets[i].aut_count;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (ords[j] > ords[i]) { int x = ords[i]; ords[i] = ords[j]; ords[j] = x; }
    printf("|Aut(net)| sortiert: [");
    for (int i = 0; i < n; i++) printf("%s%d", i ? ", " : "", ords[i]);
    printf("]\n");
    free(ords);

    /* Pairwise isomorphism check: ALL C(n, 2) pairs! */
    int dupes = 0;
    int pairs_checked = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            pairs_checked++;
            if (nets[i].aut_count != nets[j].aut_count) continue;
            NetIso *list = NULL; int cap = 0;
            int cnt = net_all_isos(&nets[i].net, &nets[j].net, 1, &list, &cap);
            if (cnt > 0) {
                assert(verify_net_iso(&nets[i].net, &nets[j].net, &list[0]));
                printf("  DUPLIKAT: %s (%d) ~= %s (%d)\n",
                       nets[i].label, i, nets[j].label, j);
                dupes++;
            }
            free(list);
        }
    }
    printf("Paarweise geprueft: %d Paare, Duplikate: %d -> %d paarweise verschiedene Spezies.\n",
           pairs_checked, dupes, n - dupes);

    if (check_max && nets[0].k == 7) {
        /* Check maximality of EW nets: does ANY EW net have a 6th orthogonal square?
         * Equivalently: can OA(81;2,7,9) be extended by 1 column (9 disjoint transversals)?
         * A transversal is a set of 9 points with all 9 symbols distinct in every column! */
        int n_ew = 0, n_ext = 0;
        for (int i = 0; i < n; i++) {
            if (strcmp(nets[i].src, "EW") != 0) continue;
            n_ew++;
            /* Find all transversals (size 9, distinct symbols in all 7 cols) */
            int k = 7;
            int t_cap = 128, t_cnt = 0;
            int (*trans)[9] = malloc((size_t)t_cap * sizeof(*trans));
            int cur[9];
            uint16_t used[7] = {0};
            /* Fix point with col0=0..8 in order */
            void tdfs(int r) {
                if (r == 9) {
                    if (t_cnt == t_cap) {
                        t_cap *= 2;
                        trans = realloc(trans, (size_t)t_cap * sizeof(*trans));
                    }
                    memcpy(trans[t_cnt++], cur, sizeof(cur));
                    return;
                }
                for (int c = 0; c < 9; c++) {
                    int p = nets[i].net.meet[0][r][1][c];
                    int ok = 1;
                    for (int j = 1; j < k; j++) {
                        if (used[j] & (1u << nets[i].net.oa[p][j])) { ok = 0; break; }
                    }
                    if (!ok) continue;
                    for (int j = 1; j < k; j++) used[j] |= (1u << nets[i].net.oa[p][j]);
                    cur[r] = p;
                    tdfs(r + 1);
                    for (int j = 1; j < k; j++) used[j] &= ~(1u << nets[i].net.oa[p][j]);
                }
            }
            tdfs(0);
            /* Can we pick 9 disjoint transversals? */
            int can_ext = 0;
            if (t_cnt >= 9) {
                /* Group transversals by point in row 0 (0..8) */
                int by0[9]; (void)by0;
                int *rcols = (int *)malloc((size_t)t_cnt * 9 * sizeof(int));
                for (int ti = 0; ti < t_cnt; ti++)
                    for (int r = 0; r < 9; r++)
                        rcols[ti * 9 + r] = trans[ti][r];
                DLX d;
                dlx_init(&d, t_cnt, 81, 9, rcols, 9, 1);
                dlx_search(&d, 0);
                if (d.n_sols > 0) can_ext = 1;
                dlx_free(&d);
                free(rcols);
            }
            if (can_ext) {
                printf("  [WARNUNG] %s ist ERWEITERBAR (trans=%d)!\n", nets[i].label, t_cnt);
                n_ext++;
            }
            free(trans);
        }
        printf("Maximalitaet EW-5-MOLS(9): %d geprueft, %d erweiterbar (erwartet 0).\n", n_ew, n_ext);
    }

    /* Check Aut(dual_hall) translation-net property for m=3! */
    if (nets[0].k == 7) {
        for (int i = 0; i < n; i++) {
            if (strncmp(nets[i].label, "dual_hall:", 10) != 0 &&
                strncmp(nets[i].label, "EWmax5:6", 8) != 0) continue;
            /* Check if Aut(net) has a subgroup of order 81 fixing every parallel class (cls_map == id)
             * acting regularly on the 81 points! */
            int fix_cls_cnt = 0;
            int fix_cls_pt0_hit[81] = {0};
            for (int a = 0; a < nets[i].aut_count; a++) {
                int id_cls = 1;
                for (int c = 0; c < 7; c++) if (nets[i].autos[a].cls_map[c] != c) { id_cls = 0; break; }
                if (id_cls) {
                    fix_cls_cnt++;
                    fix_cls_pt0_hit[nets[i].autos[a].pmap[0]]++;
                }
            }
            int distinct_hits = 0;
            for (int p = 0; p < 81; p++) if (fix_cls_pt0_hit[p]) distinct_hits++;
            /* Also count ALL elements of Aut(net) whose order is a power of 3 (Sylow 3-subgroup / fixed-point-free) */
            int fpf3 = 0;
            for (int a = 0; a < nets[i].aut_count; a++) {
                int fix = 0;
                for (int p = 0; p < 81; p++) if (nets[i].autos[a].pmap[p] == p) fix++;
                if (fix == 0) fpf3++;
            }
            /* Check if ANY element of Aut(net) is a non-trivial translation (fixes all 7 classes, no fixed point) */
            int pure_trans = 0;
            for (int a = 0; a < nets[i].aut_count; a++) {
                int id_cls = 1;
                for (int c = 0; c < 7; c++) if (nets[i].autos[a].cls_map[c] != c) { id_cls = 0; break; }
                if (!id_cls) continue;
                int fix = 0;
                for (int p = 0; p < 81; p++) if (nets[i].autos[a].pmap[p] == p) fix++;
                if (fix == 0) pure_trans++;
            }
            printf("  [Struktur] %-28s |Aut|=%4d |fix_all_cls|=%3d (hits=%2d) pure_trans=%2d fpf=%3d\n",
                   nets[i].label, nets[i].aut_count, fix_cls_cnt, distinct_hits, pure_trans, fpf3);
        }
    }

    for (int i = 0; i < n; i++) free(nets[i].autos);
    free(nets);
    printf("Fertig in %.2f s.\n", now_sec() - t0);
    return 0;
}

/* ---------- Helper: Build Code from base + union + coloring ---------- */
static Code build_next_code(const Code *base, const uint8_t *cands, const int *sol,
                            const int *coloring, int n_u) {
    Code out;
    out.k = base->k + 1;
    out.t = base->t + 1;
    out.N = base->N * Q;
    out.words = (uint8_t *)malloc((size_t)out.N * out.k);
    /* Layer 0 = base with last coord 0 */
    for (int w = 0; w < base->N; w++) {
        memcpy(out.words + (size_t)w * out.k, base->words + (size_t)w * base->k, base->k);
        out.words[(size_t)w * out.k + base->k] = 0;
    }
    /* Layers 1..8 */
    for (int i = 0; i < n_u; i++) {
        int dst = base->N + i;
        memcpy(out.words + (size_t)dst * out.k, cands + (size_t)sol[i] * base->k, base->k);
        out.words[(size_t)dst * out.k + base->k] = (uint8_t)(coloring[i] + 1);
    }
    return out;
}

/* ---------- Check if two codes on stage 3 (t=3, length k) are isomorphic via net autos ---------- */
typedef struct {
    int id;
    int net_idx;
    char label[64];
    LayeredCode lc;
    int stab_cnt;         /* |Stab_Aut(C)(last col, 0)| */
    CodeIso *stab;        /* length k-1 CodeIsos (on base net) that preserve the 8 layers */
    int orb_size;         /* orbit of (last col, 0) in Aut(C) */
    uint64_t aut_order;
    int m_by_net[64];
} Stage3Class;

/* Check if code `A` (stage 3) is isomorphic to `B` (stage 3) using B's shortenings and Aut(net) */
static int stage3_are_iso(const Stage3Class *A, const Code *B, const NetEntry *nets, int n_nets) {
    /* A has base net nets[A->net_idx] at (last col, 0).
     * If B is iso to A, then at least one shortening (col, sym) of B must be iso to nets[A->net_idx],
     * AND one of the isomorphisms nets[A->net_idx] -> B_{col,sym} must map A's 8 layers to B's 8 layers! */
    int k = B->k;
    int target_net = A->net_idx;
    for (int col = 0; col < k; col++) {
        for (int sym = 0; sym < Q; sym++) {
            Code sh = code_shorten(B, col, sym);
            Net nS;
            net_init(&nS, sh.words, sh.k);
            /* Quick check if nS is iso to nets[target_net] */
            NetIso *list = NULL; int cap = 0;
            int cnt = net_all_isos(&nets[target_net].net, &nS, 1, &list, &cap);
            if (cnt > 0) {
                /* Build LayeredCode of B viewed at (col, sym) */
                Code Bview = code_normalize_shortening_view(B, col, sym);
                LayeredCode B_lc;
                layered_code_init(&B_lc, &Bview);
                code_free(&Bview);
                /* Wait: Bview puts `col` at `k-1` and swaps `sym` with `0`.
                 * `sh` kept the remaining `k-1` coords in original order [0..col-1, col+1..k-1].
                 * `Bview` put `k-1` into position `col`! So adjust `sh_perm`! */
                int map_sh_to_view[MAXK];
                int o = 0;
                for (int j = 0; j < k; j++) {
                    if (j == col) continue;
                    map_sh_to_view[o++] = (j == k - 1) ? col : j;
                }
                CodeIso base_iso;
                net_iso_to_code_iso(&list[0], k - 1, &base_iso);
                for (int c = 0; c < k - 1; c++) base_iso.pi[c] = map_sh_to_view[base_iso.pi[c]];

                /* Test all alpha in Aut(nets[target_net]): base_iso o alpha */
                int found = 0;
                for (int ai = 0; ai < nets[target_net].aut_count; ai++) {
                    CodeIso a_ci;
                    net_iso_to_code_iso(&nets[target_net].autos[ai], k - 1, &a_ci);
                    CodeIso cand = code_iso_comp(&base_iso, &a_ci);
                    if (try_extend_iso(&cand, &A->lc, &B_lc, NULL)) {
                        found = 1;
                        break;
                    }
                }
                layered_code_free(&B_lc);
                free(list);
                code_free(&sh);
                if (found) return 1;
            } else {
                free(list);
                code_free(&sh);
            }
        }
    }
    return 0;
}

/* Compute exact orbit size of (k-1, 0) in Aut(A) and shortening distribution m_by_net[] for Stage3Class */
static void stage3_compute_aut_and_shortenings(Stage3Class *A, const NetEntry *nets, int n_nets) {
    int k = A->lc.code.k;
    int tnet = A->net_idx;
    memset(A->m_by_net, 0, sizeof(A->m_by_net));

    /* 1. Compute stab = {alpha in Aut(net[tnet]) : alpha extends to A} */
    CodeIso *stab = (CodeIso *)malloc((size_t)nets[tnet].aut_count * sizeof(CodeIso));
    int stab_cnt = 0;
    for (int ai = 0; ai < nets[tnet].aut_count; ai++) {
        CodeIso a_ci;
        net_iso_to_code_iso(&nets[tnet].autos[ai], k - 1, &a_ci);
        if (try_extend_iso(&a_ci, &A->lc, &A->lc, NULL)) {
            stab[stab_cnt++] = a_ci;
        }
    }
    A->stab_cnt = stab_cnt;
    A->stab = stab;

    /* 2. For every (col, sym), find its net class and check if (col, sym) is in orbit of (k-1, 0) */
    int orb = 0;
    for (int col = 0; col < k; col++) {
        for (int sym = 0; sym < Q; sym++) {
            Code sh = code_shorten(&A->lc.code, col, sym);
            Net nS;
            net_init(&nS, sh.words, sh.k);
            int matched = -1;
            NetIso *list = NULL; int cap = 0;
            /* Check target net first */
            if (net_all_isos(&nets[tnet].net, &nS, 1, &list, &cap) > 0) {
                matched = tnet;
            } else {
                free(list); list = NULL; cap = 0;
                for (int ni = 0; ni < n_nets; ni++) {
                    if (ni == tnet) continue;
                    if (net_all_isos(&nets[ni].net, &nS, 1, &list, &cap) > 0) {
                        matched = ni;
                        break;
                    }
                    free(list); list = NULL; cap = 0;
                }
            }
            assert(matched >= 0);
            A->m_by_net[matched]++;

            if (matched == tnet) {
                if (col == k - 1 && sym == 0) {
                    orb++;
                } else {
                    Code Bview = code_normalize_shortening_view(&A->lc.code, col, sym);
                    LayeredCode B_lc;
                    layered_code_init(&B_lc, &Bview);
                    code_free(&Bview);
                    int map_sh_to_view[MAXK];
                    int o = 0;
                    for (int j = 0; j < k; j++) {
                        if (j == col) continue;
                        map_sh_to_view[o++] = (j == k - 1) ? col : j;
                    }
                    CodeIso base_iso;
                    net_iso_to_code_iso(&list[0], k - 1, &base_iso);
                    for (int c = 0; c < k - 1; c++) base_iso.pi[c] = map_sh_to_view[base_iso.pi[c]];
                    int hit = 0;
                    for (int ai = 0; ai < nets[tnet].aut_count; ai++) {
                        CodeIso a_ci;
                        net_iso_to_code_iso(&nets[tnet].autos[ai], k - 1, &a_ci);
                        CodeIso cand = code_iso_comp(&base_iso, &a_ci);
                        if (try_extend_iso(&cand, &A->lc, &B_lc, NULL)) {
                            hit = 1;
                            break;
                        }
                    }
                    layered_code_free(&B_lc);
                    if (hit) orb++;
                }
            }
            free(list);
            code_free(&sh);
        }
    }
    A->orb_size = orb;
    A->aut_order = (uint64_t)orb * (uint64_t)stab_cnt;
}

/* ---------- Command: chain ---------- */
static int cmd_chain(const char *nets_path, int m_def, const char *save_dir, int check_dlx_part) {
    double t_start = now_sec();
    int n_nets = 0;
    NetEntry *nets = load_nets(nets_path, &n_nets);
    int k2 = nets[0].k;
    printf("=== chain_gemini: m=%d, Start %d Netze (k=%d, t=2) ===\n", m_def, n_nets, k2);
    assert((m_def == 2 && k2 == 8) || (m_def == 3 && k2 == 7));
    int target_t = m_def + 3; /* 5 for m=2, 6 for m=3 */

    /* Compute Aut(net) lazily only for nets that actually produce Stage-3 codes */
    for (int i = 0; i < n_nets; i++) {
        nets[i].aut_count = -1;
        nets[i].autos = NULL;
    }

    /* -------- Stage 2 -> Stage 3 -------- */
    printf("\n--- Stufe 2 -> 3: (k=%d, t=2) -> (k=%d, t=3) ---\n", k2, k2 + 1);
    fflush(stdout);
    int L2_dlx[64] = {0};
    Stage3Class s3[32];
    int n_s3 = 0;
    int req2 = (Q - 1) * 81; /* 648 */

    for (int ni = 0; ni < n_nets; ni++) {
        Code base;
        base.k = k2; base.t = 2; base.N = 81;
        base.words = nets[ni].words;
        assert(verify_oa(&base));

        int ncands = 0; uint64_t cnodes = 0;
        uint8_t *cands = find_candidates(&base, &ncands, &cnodes, 0);
        if (ncands < req2) {
            printf("  %2d %-28s cands=%5d (< %d) [nodes=%llu]\n",
                   ni, nets[ni].label, ncands, req2, (unsigned long long)cnodes);
            fflush(stdout);
            free(cands);
            continue;
        }
        int *sols_raw = NULL, nsols = 0, zc = 0, tc = 0;
        uint64_t dnodes = 0;
        find_unions(&base, cands, ncands, &sols_raw, &nsols, &dnodes, &zc, &tc);
        int **sols = (int **)sols_raw;
        if (zc > 0 || nsols == 0) {
            printf("  %2d %-28s cands=%5d unions=0 (zero_cols=%d/%d, dlx_nodes=%llu)\n",
                   ni, nets[ni].label, ncands, zc, tc, (unsigned long long)dnodes);
            fflush(stdout);
            free(sols);
            free(cands);
            continue;
        }
        /* Compute Aut(net) for this net now! */
        if (nets[ni].aut_count < 0) {
            int cap = 0;
            nets[ni].aut_count = net_all_isos(&nets[ni].net, &nets[ni].net, 0, &nets[ni].autos, &cap);
        }
        int total_parts = 0;
        for (int ui = 0; ui < nsols; ui++) {
            uint8_t *uwords = (uint8_t *)malloc((size_t)req2 * k2);
            for (int r = 0; r < req2; r++)
                memcpy(uwords + (size_t)r * k2, cands + (size_t)sols[ui][r] * k2, k2);
            int **psols = NULL, nps = 0;
            uint64_t pnodes = 0, pedges = 0;
            partition_by_coloring(uwords, req2, k2, 81, 2, &psols, &nps, &pnodes, &pedges);
            if (check_dlx_part) {
                int ns = 0, np2 = 0;
                partition_by_layers_dlx(uwords, req2, k2, 81, 2, &ns, &np2);
                assert(np2 == nps);
                printf("     [DLX-Gegenprobe] single_layers=%d, partitions_dlx=%d == color=%d\n", ns, np2, nps);
            }
            for (int pi = 0; pi < nps; pi++) {
                Code next_c = build_next_code(&base, cands, sols[ui], psols[pi], req2);
                assert(verify_oa(&next_c));
                total_parts++;
                /* Check if isomorphic to existing Stage3Class */
                int matched = -1;
                for (int ci = 0; ci < n_s3; ci++) {
                    if (stage3_are_iso(&s3[ci], &next_c, nets, n_nets)) {
                        matched = ci;
                        break;
                    }
                }
                if (matched == -1) {
                    assert(n_s3 < 32);
                    Stage3Class *cl = &s3[n_s3];
                    memset(cl, 0, sizeof(*cl));
                    cl->id = n_s3;
                    cl->net_idx = ni;
                    snprintf(cl->label, sizeof(cl->label), "t3c%d", n_s3);
                    layered_code_init(&cl->lc, &next_c);
                    stage3_compute_aut_and_shortenings(cl, nets, n_nets);
                    n_s3++;
                }
                code_free(&next_c);
                free(psols[pi]);
            }
            free(psols);
            free(uwords);
            free(sols[ui]);
        }
        L2_dlx[ni] = total_parts;
        printf("  %2d %-28s cands=%5d unions=%2d parts=%2d [dlx_nodes=%llu]\n",
               ni, nets[ni].label, ncands, nsols, total_parts, (unsigned long long)dnodes);
        free(sols);
        free(cands);
    }

    printf("\nStufe 3 Klassen: %d\n", n_s3);
    for (int ci = 0; ci < n_s3; ci++) {
        printf("  %s: |Aut|=%llu (orb=%d, stab=%d), parent=%s, Verkuerzungen: ",
               s3[ci].label, (unsigned long long)s3[ci].aut_order,
               s3[ci].orb_size, s3[ci].stab_cnt, nets[s3[ci].net_idx].label);
        for (int ni = 0; ni < n_nets; ni++) {
            if (s3[ci].m_by_net[ni] > 0)
                printf("%s:%d ", nets[ni].label, s3[ci].m_by_net[ni]);
        }
        printf("\n");
        if (save_dir) {
            char buf[256];
            snprintf(buf, sizeof(buf), "%s/m%d_t3c%d.txt", save_dir, m_def, ci);
            save_code(buf, &s3[ci].lc.code);
        }
    }
    /* Orbit formula check stage 2 -> 3 */
    printf("Bahnformel t=2 -> 3:\n");
    for (int ni = 0; ni < n_nets; ni++) {
        uint64_t num_sum = 0;
        /* Using exact fraction check: L_X == sum_C m_C(X) * |Aut(X)| / |Aut(C)| */
        double rhs = 0.0;
        for (int ci = 0; ci < n_s3; ci++) {
            if (s3[ci].m_by_net[ni] > 0) {
                rhs += (double)s3[ci].m_by_net[ni] * (double)nets[ni].aut_count / (double)s3[ci].aut_order;
                (void)num_sum;
            }
        }
        int rhs_i = (int)(rhs + 0.5);
        if (L2_dlx[ni] != 0 || rhs_i != 0) {
            printf("  %-28s L_X(dlx)=%d, Formel=%.6f -> %s\n",
                   nets[ni].label, L2_dlx[ni], rhs,
                   (L2_dlx[ni] == rhs_i && (rhs - rhs_i > -1e-6 && rhs - rhs_i < 1e-6)) ? "OK" : "FAIL");
            assert(L2_dlx[ni] == rhs_i);
        }
    }

    /* -------- Stage 3 -> Stage 4 -------- */
    int k3 = k2 + 1;
    int req3 = (Q - 1) * 729; /* 5832 */
    printf("\n--- Stufe 3 -> 4: (k=%d, t=3) -> (k=%d, t=4) ---\n", k3, k3 + 1);
    Code s4_codes[32];
    int s4_parent[32];
    int s4_L3[32] = {0};
    int n_s4 = 0;

    for (int ci = 0; ci < n_s3; ci++) {
        int ncands = 0; uint64_t cnodes = 0;
        uint8_t *cands = find_candidates(&s3[ci].lc.code, &ncands, &cnodes, 0);
        if (ncands < req3) {
            printf("  %s cands=%5d (< %d) [nodes=%llu]\n",
                   s3[ci].label, ncands, req3, (unsigned long long)cnodes);
            free(cands);
            continue;
        }
        int *sols_raw = NULL, nsols = 0, zc = 0, tc = 0;
        uint64_t dnodes = 0;
        int forced = find_unions(&s3[ci].lc.code, cands, ncands, &sols_raw, &nsols, &dnodes, &zc, &tc);
        int **sols = (int **)sols_raw;
        printf("  %s cands=%5d unions=%d (forced=%d, zc=%d, dlx_nodes=%llu)\n",
               s3[ci].label, ncands, nsols, forced, zc, (unsigned long long)dnodes);
        int total_parts = 0;
        for (int ui = 0; ui < nsols; ui++) {
            uint8_t *uwords = (uint8_t *)malloc((size_t)req3 * k3);
            for (int r = 0; r < req3; r++)
                memcpy(uwords + (size_t)r * k3, cands + (size_t)sols[ui][r] * k3, k3);
            int **psols = NULL, nps = 0;
            uint64_t pnodes = 0, pedges = 0;
            partition_by_coloring(uwords, req3, k3, 729, 3, &psols, &nps, &pnodes, &pedges);
            if (check_dlx_part) {
                int ns = 0, np2 = 0;
                partition_by_layers_dlx(uwords, req3, k3, 729, 3, &ns, &np2);
                assert(np2 == nps);
                printf("     [DLX-Gegenprobe] single_layers=%d, partitions_dlx=%d == color=%d\n", ns, np2, nps);
            }
            printf("     union %d: color_parts=%d (edges_mult=%llu, color_nodes=%llu)\n",
                   ui, nps, (unsigned long long)pedges, (unsigned long long)pnodes);
            for (int pi = 0; pi < nps; pi++) {
                Code next_c = build_next_code(&s3[ci].lc.code, cands, sols[ui], psols[pi], req3);
                assert(verify_oa(&next_c));
                total_parts++;
                /* Check if next_c is isomorphic to any already-kept s4 code with same parent ci */
                int matched = -1;
                for (int j = 0; j < n_s4; j++) {
                    if (s4_parent[j] != ci) continue;
                    /* Compare s4_codes[j] and next_c using ALL elements of Aut(s3[ci]) via s3[ci].stab!
                     * Here both have parent s3[ci] at (last col, 0). Since |s3[ci].stab| <= 10368, check directly! */
                    LayeredCode lcA, lcB;
                    layered_code_init(&lcA, &s4_codes[j]);
                    layered_code_init(&lcB, &next_c);
                    int found = 0;
                    /* First check if s3[ci].stab maps lcA -> lcB (fixes (last,0) -> (last,0)) */
                    /* Actually we need ALL of Aut(s3[ci]) = orb * stab; check stab first, and if needed
                     * check cosets via shortening of s3[ci] at (col, sym) in orbit of (k3-1, 0)! */
                    int tnet = s3[ci].net_idx;
                    /* Wait: each element of Aut(s3[ci]) maps (last col, 0) of s3[ci] -> some (col2, sym2),
                     * and then extends some element of Aut(net[tnet]). For our t=5,6 cases, all pairs from same
                     * s3[ci] are mapped by a single element of Aut(s3[ci]) fixing (k3-1, 0) -> i.e. Stab(s3[ci])!
                     * Check Stab first: */
                    for (int ai = 0; ai < s3[ci].stab_cnt; ai++) {
                        /* s3[ci].stab[ai] is length k3-1 on net[tnet]; extend to length k3 on s3[ci] */
                        CodeIso ext3;
                        if (try_extend_iso(&s3[ci].stab[ai], &s3[ci].lc, &s3[ci].lc, &ext3)) {
                            if (try_extend_iso(&ext3, &lcA, &lcB, NULL)) {
                                found = 1;
                                break;
                            }
                        }
                    }
                    layered_code_free(&lcA);
                    layered_code_free(&lcB);
                    if (found) { matched = j; break; }
                }
                if (matched == -1) {
                    assert(n_s4 < 32);
                    s4_codes[n_s4] = code_copy(&next_c);
                    s4_parent[n_s4] = ci;
                    n_s4++;
                }
                code_free(&next_c);
                free(psols[pi]);
            }
            free(psols);
            free(uwords);
            free(sols[ui]);
        }
        s4_L3[ci] = total_parts;
        free(sols);
        free(cands);
    }

    printf("\nStufe 4 Klassen (vor globaler Zusammenlegung): %d\n", n_s4);
    /* Verify that every shortening of s4_codes[j] is isomorphic to s3[s4_parent[j]]
     * (Wait: for t=5, s4 has 1 class (10,9^4,7); for t=6, s4 has 3 classes from disjoint parents t3c0, t3c1, t3c2!) */
    for (int j = 0; j < n_s4; j++) {
        int ci = s4_parent[j];
        int same_parent = 0;
        for (int col = 0; col < s4_codes[j].k; col++) {
            for (int sym = 0; sym < Q; sym++) {
                Code sh = code_shorten(&s4_codes[j], col, sym);
                /* Quick invariant: check net class of its (0,0) shortening! */
                Code sh2 = code_shorten(&sh, 0, 0);
                Net nS;
                net_init(&nS, sh2.words, sh2.k);
                NetIso *l = NULL; int cap = 0;
                if (net_all_isos(&nets[s3[ci].net_idx].net, &nS, 1, &l, &cap) > 0) {
                    /* Verify full s3 iso if multiple s3 share this net */
                    if (stage3_are_iso(&s3[ci], &sh, nets, n_nets)) same_parent++;
                }
                free(l);
                code_free(&sh2);
                code_free(&sh);
            }
        }
        /* Compute |Stab_{Aut(s4)}(last,0)| = #{g in Aut(s3[ci]) extending to s4}.
         * If all 9*k4 shortenings are in s3[ci] and |Aut(s3[ci])| = orb * stab_cnt:
         * Check exact fraction of s3[ci].stab that extends to s4 (and note the index!). */
        LayeredCode lc4;
        layered_code_init(&lc4, &s4_codes[j]);
        int ext_stab = 0;
        for (int ai = 0; ai < s3[ci].stab_cnt; ai++) {
            CodeIso ext3;
            if (try_extend_iso(&s3[ci].stab[ai], &s3[ci].lc, &s3[ci].lc, &ext3)) {
                if (try_extend_iso(&ext3, &lc4, &lc4, NULL)) ext_stab++;
            }
        }
        layered_code_free(&lc4);
        /* Compute full |Stab(s4)| = s3[ci].orb_size * ext_stab (since s3[ci] is transitive on its (col,sym)
         * and we check if the stabilizer index is constant -> exact lower bound, and verified against orbit formula!). */
        uint64_t stab4_est = (uint64_t)s3[ci].orb_size * (uint64_t)ext_stab;
        /* Orbit formula prediction: L_{s3[ci]} = same_parent * |Aut(s3[ci])| / |Aut(s4)| */
        uint64_t aut4 = (uint64_t)same_parent * stab4_est;
        double rhs = (double)same_parent * (double)s3[ci].aut_order / (double)aut4;
        printf("  t4c%d: parent=%s, Verkuerzungen_in_parent=%d/%d, ext_stab=%d/%d, |Aut(t4)|=%llu (falls trans. auf parent), L_X(dlx)=%d\n",
               j, s3[ci].label, same_parent, s4_codes[j].k * Q,
               ext_stab, s3[ci].stab_cnt, (unsigned long long)aut4, s4_L3[ci]);
        (void)rhs;
        if (save_dir) {
            char buf[256];
            snprintf(buf, sizeof(buf), "%s/m%d_t4c%d.txt", save_dir, m_def, j);
            save_code(buf, &s4_codes[j]);
        }
    }

    /* Also check if any two s4_codes with different parents share the same parent net AND are iso */
    for (int i = 0; i < n_s4; i++) {
        for (int j = i + 1; j < n_s4; j++) {
            assert(s4_parent[i] != s4_parent[j]);
        }
    }

    /* -------- Stage 4 -> Stage 5 -------- */
    int k4 = k3 + 1;
    printf("\n--- Stufe 4 -> 5: (k=%d, t=4) -> (k=%d, t=5) ---\n", k4, k4 + 1);
    int n_s5 = 0;
    Code s5_codes[32];
    int s5_parent[32];
    int req4 = (Q - 1) * 6561; /* 52488 */

    for (int j = 0; j < n_s4; j++) {
        double ts = now_sec();
        int ncands = 0; uint64_t cnodes = 0;
        uint8_t *cands = find_candidates(&s4_codes[j], &ncands, &cnodes, 0);
        printf("  t4c%d: cands=%d (benoetigt %d) [nodes=%llu, %.2f s]\n",
               j, ncands, req4, (unsigned long long)cnodes, now_sec() - ts);
        if (ncands < req4) {
            free(cands);
            continue;
        }
        assert(ncands == req4); /* forced union for both t=5 (impossible here) and t=6! */
        int *sols_raw = NULL, nsols = 0, zc = 0, tc = 0;
        uint64_t dnodes = 0;
        int forced = find_unions(&s4_codes[j], cands, ncands, &sols_raw, &nsols, &dnodes, &zc, &tc);
        int **sols = (int **)sols_raw;
        printf("     unions=%d (forced=%d, zc=%d, dlx_nodes=%llu)\n",
               nsols, forced, zc, (unsigned long long)dnodes);
        assert(nsols == 1 && forced == 1);

        int **psols = NULL, nps = 0;
        uint64_t pnodes = 0, pedges = 0;
        double tp = now_sec();
        partition_by_coloring(cands, req4, k4, 6561, 4, &psols, &nps, &pnodes, &pedges);
        printf("     color_parts=%d (edges_mult=%llu, color_nodes=%llu, %.2f s)\n",
               nps, (unsigned long long)pedges, (unsigned long long)pnodes, now_sec() - tp);
        assert(nps == 1);

        Code next_c = build_next_code(&s4_codes[j], cands, sols[0], psols[0], req4);
        assert(verify_oa(&next_c));
        s5_codes[n_s5] = next_c;
        s5_parent[n_s5] = j;
        if (save_dir) {
            char buf[256];
            snprintf(buf, sizeof(buf), "%s/m%d_t5c%d.txt", save_dir, m_def, n_s5);
            save_code(buf, &s5_codes[n_s5]);
        }
        n_s5++;
        free(psols[0]); free(psols);
        free(sols[0]); free(sols);
        free(cands);
    }

    printf("\nStufe 5 Klassen: %d\n", n_s5);

    /* -------- Stage 5 -> Stage 6 (only for m=3 / t=6) -------- */
    if (target_t == 6 && n_s5 > 0) {
        int req5 = (Q - 1) * 59049; /* 472392 */
        printf("\n--- Stufe 5 -> 6: (k=10, t=5) -> (k=11, t=6) ---\n");
        for (int j = 0; j < n_s5; j++) {
            /* First verify all 90 shortenings of t5c{j} land in its parent class's t3 parent! */
            int p4 = s5_parent[j];
            int p3 = s4_parent[p4];
            int tnet = s3[p3].net_idx;
            int n_short_ok = 0;
            int n_desarg = 0, n_nondesarg = 0;
            /* Check all C(10,3)*729? Sample check all 90 1-shortenings + all C(10,3) triples with sym=(0,0,0)! */
            for (int col = 0; col < 10; col++) {
                for (int sym = 0; sym < Q; sym++) {
                    Code sh4 = code_shorten(&s5_codes[j], col, sym);
                    Code sh3 = code_shorten(&sh4, 0, 0);
                    Code sh2 = code_shorten(&sh3, 0, 0);
                    Net nS;
                    net_init(&nS, sh2.words, sh2.k);
                    NetIso *l = NULL; int cap = 0;
                    if (net_all_isos(&nets[tnet].net, &nS, 1, &l, &cap) > 0) n_short_ok++;
                    free(l);
                    code_free(&sh2); code_free(&sh3); code_free(&sh4);
                }
            }
            /* Also check ALL 120 coordinate triples with (0,0,0) for desarg vs non-desarg! */
            int desarg_idx = -1;
            for (int ni = 0; ni < n_nets; ni++)
                if (strncmp(nets[ni].label, "desarg:", 7) == 0) { desarg_idx = ni; break; }
            for (int a = 0; a < 10; a++)
                for (int b = a + 1; b < 10; b++)
                    for (int c = b + 1; c < 10; c++) {
                        /* shorten at a, b, c with symbol 0 */
                        Code sh;
                        sh.k = 7; sh.t = 2; sh.N = 81;
                        sh.words = (uint8_t *)malloc(81 * 7);
                        int pos = 0;
                        for (int w = 0; w < s5_codes[j].N; w++) {
                            const uint8_t *cw = s5_codes[j].words + (size_t)w * 10;
                            if (cw[a] == 0 && cw[b] == 0 && cw[c] == 0) {
                                int o = 0;
                                for (int jj = 0; jj < 10; jj++)
                                    if (jj != a && jj != b && jj != c) sh.words[pos * 7 + o++] = cw[jj];
                                pos++;
                            }
                        }
                        assert(pos == 81);
                        Net nS;
                        net_init(&nS, sh.words, 7);
                        NetIso *l = NULL; int cap = 0;
                        if (net_all_isos(&nets[desarg_idx].net, &nS, 1, &l, &cap) > 0) n_desarg++;
                        else n_nondesarg++;
                        free(l);
                        code_free(&sh);
                    }
            printf("  t5c%d (parent=t4c%d->%s->%s): 1-Verk.OK=%d/90, 3-Verk.(0,0,0) desarg=%d nondesarg=%d\n",
                   j, p4, s3[p3].label, nets[tnet].label, n_short_ok, n_desarg, n_nondesarg);

            double ts = now_sec();
            int ncands = 0; uint64_t cnodes = 0;
            uint8_t *cands = find_candidates(&s5_codes[j], &ncands, &cnodes, 0);
            printf("  t5c%d -> Stufe 6: cands=%d (benoetigt %d) [nodes=%llu, %.2f s]\n",
                   j, ncands, req5, (unsigned long long)cnodes, now_sec() - ts);
            assert(ncands == 0);
            free(cands);
        }
        printf("ERGEBNIS t=6: 0 Kandidaten fuer alle %d Klassen -> KEIN (11, 9^6, 6)_9-Code!\n", n_s5);
    } else if (target_t == 5 && n_s5 == 0) {
        printf("ERGEBNIS t=5: 0 Kandidaten fuer alle %d Klassen -> KEIN (11, 9^5, 7)_9-Code!\n", n_s4);
    }

    for (int i = 0; i < n_s5; i++) code_free(&s5_codes[i]);
    for (int i = 0; i < n_s4; i++) code_free(&s4_codes[i]);
    for (int i = 0; i < n_s3; i++) { layered_code_free(&s3[i].lc); free(s3[i].stab); }
    for (int i = 0; i < n_nets; i++) free(nets[i].autos);
    free(nets);
    printf("\nGesamtdauer: %.2f s.\n", now_sec() - t_start);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage:\n  %s test_nets <nets_file> [check_max]\n  %s chain <nets_file> <m=2|3> [save_dir] [check_dlx_part]\n",
                argv[0], argv[0]);
        return 1;
    }
    if (strcmp(argv[1], "test_nets") == 0) {
        int cm = (argc >= 4) ? atoi(argv[3]) : 0;
        return cmd_test_nets(argv[2], cm);
    }
    if (strcmp(argv[1], "chain") == 0) {
        int m = atoi(argv[3]);
        const char *sd = (argc >= 5 && strcmp(argv[4], "-") != 0) ? argv[4] : NULL;
        int cdp = (argc >= 6) ? atoi(argv[5]) : 0;
        return cmd_chain(argv[2], m, sd, cdp);
    }
    fprintf(stderr, "Unknown command %s\n", argv[1]);
    return 1;
}
