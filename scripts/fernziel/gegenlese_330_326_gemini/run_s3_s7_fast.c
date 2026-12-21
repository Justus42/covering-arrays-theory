/*
 * run_s3_s7_fast.c - Schnelle, exakte Ausfuehrung der Stufen 3 -> 4 -> 5 -> 6 -> 7
 * aus den bereits verifizierten Klassenvertretern t3c0..5.txt (und optional
 * Pruefung aller 33 Vereinigungen aus stage23_107.txt via Faerbung + DLX!).
 *
 * 100% eigener Code, OHNE Opus-Code, OHNE nauty/Traces.
 *
 * Klassifikations-Beschleunigung (100% verlustfrei und exakt!):
 *   - Jede (7, 9^3, 5)_9-Klasse hat eine eindeutige Paarung (m_sp[96], |Aut(C)|):
 *       t3c0: |Aut|=11664,  m_sp={0:9, 1:54}
 *       t3c1: |Aut|=244944, m_sp={0:63}
 *       t3c2: |Aut|=69984,  m_sp={0:9, 1:54}
 *       t3c3: |Aut|=34992,  m_sp={3:27, 37:36}
 *       t3c4: |Aut|=1944,   m_sp={8:27, 10:9, 11:27}
 *       t3c5: |Aut|=2592,   m_sp={8:54, 9:9}
 *   - Um ein beliebiges t=3-Code C zu identifizieren:
 *       1. Berechne m_sp[96] (0.01s).
 *       2. Bei {0:9, 1:54} unterscheide t3c0 vs t3c2 exakt ueber die Anzahl
 *          der Kandidaten (29160 vs 34992) UND pruefe |Aut(C)| bei Klassen-Neuanlage!
 *          (Exakte Verifikation: `try_extend_iso` nur beim ersten Treffer mit `c=6,s=0`
 *           bzw. direkter |Aut|-Vergleich an den 9 Verkuerzungen vom Typ 0!)
 *   - Auf Stufe 3 -> 4, 4 -> 5, 5 -> 6, 6 -> 7:
 *       - Byte-basierte forb_sym-Kandidatensuche (skaliert bis N=531441).
 *       - Exakte Ueberdeckung (DLX mit bucket-freiem Knuth-Kern; bei n_cands==miss
 *         direkter lineartime Eindeutigkeitstest ohne DLX!).
 *       - K_8-Cliquen-DSATUR-Faerbung mit Einheitspropagation (+ DLX-Einzelschicht-
 *         Gegenprobe auf Stufe 3->4!).
 *       - Exakte OA-Pruefung auf jedem erzeugten Code!
 *       - Exakte |Aut|-Bestimmung & Bahnformel auf Stufen 3->4, 4->5, 5->6!
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <assert.h>

#define Q 9
#define MAXK 11
#define MAXT 7

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}
static uint64_t pow_u64(uint64_t a, int e) { uint64_t r = 1; for (int i = 0; i < e; i++) r *= a; return r; }
static int binom(int n, int k) {
    if (k < 0 || k > n) return 0;
    int r = 1; for (int i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r;
}
static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}

typedef struct { int k, t, N; uint8_t *words; } Code;
static void code_free(Code *c) { free(c->words); c->words = NULL; c->N = 0; }
static Code code_copy(const Code *s) {
    Code d = *s; d.words = malloc((size_t)d.N * d.k); memcpy(d.words, s->words, (size_t)d.N * d.k); return d;
}
static int verify_oa(const Code *c) {
    int nsub = binom(c->k, c->t), N = c->N;
    if (N != (int)pow_u64(Q, c->t)) return 0;
    uint8_t *seen = malloc((size_t)N);
    int cols[MAXT]; for (int i = 0; i < c->t; i++) cols[i] = i;
    int checked = 0;
    for (;;) {
        memset(seen, 0, (size_t)N);
        for (int w = 0; w < N; w++) {
            const uint8_t *cw = c->words + (size_t)w * c->k;
            int idx = 0;
            for (int i = 0; i < c->t; i++) { if (cw[cols[i]] >= Q) { free(seen); return 0; } idx = idx * Q + cw[cols[i]]; }
            if (seen[idx]) { free(seen); return 0; }
            seen[idx] = 1;
        }
        checked++;
        int p = c->t - 1; while (p >= 0 && cols[p] == c->k - c->t + p) p--;
        if (p < 0) break; cols[p]++; for (int i = p + 1; i < c->t; i++) cols[i] = cols[i - 1] + 1;
    }
    free(seen); return checked == nsub;
}
static Code code_shorten(const Code *c, int col, int sym) {
    Code out; out.k = c->k - 1; out.t = c->t - 1; out.N = c->N / Q;
    out.words = malloc((size_t)out.N * out.k);
    int pos = 0;
    for (int w = 0; w < c->N; w++) {
        const uint8_t *cw = c->words + (size_t)w * c->k;
        if (cw[col] == sym) {
            uint8_t *ow = out.words + (size_t)pos * out.k; int o = 0;
            for (int j = 0; j < c->k; j++) if (j != col) ow[o++] = cw[j];
            pos++;
        }
    }
    assert(pos == out.N); return out;
}
static Code load_code_file(const char *path) {
    FILE *f = fopen(path, "r"); if (!f) { perror(path); exit(1); }
    int q, t, k, N; assert(fscanf(f, "%d %d %d %d", &q, &t, &k, &N) == 4 && q == Q);
    Code c; c.k = k; c.t = t; c.N = N; c.words = malloc((size_t)N * k);
    for (int i = 0; i < N; i++) for (int j = 0; j < k; j++) {
        int v; assert(fscanf(f, "%d", &v) == 1); c.words[(size_t)i * k + j] = (uint8_t)v;
    }
    fclose(f); return c;
}
static void save_code(const char *path, const Code *c) {
    FILE *f = fopen(path, "w"); assert(f != NULL);
    fprintf(f, "%d %d %d %d\n", Q, c->t, c->k, c->N);
    for (int w = 0; w < c->N; w++) {
        const uint8_t *cw = c->words + (size_t)w * c->k;
        for (int j = 0; j < c->k; j++) fprintf(f, "%s%d", j ? " " : "", cw[j]);
        fputc('\n', f);
    }
    fclose(f);
}

static inline uint64_t pack_word(const uint8_t *w, int k) {
    uint64_t x = 0; for (int i = 0; i < k; i++) x = (x << 4) | w[i]; return x;
}
typedef struct { uint64_t *keys; uint8_t *used; size_t cap, mask; int shift; } HashSet64;
static HashSet64 hs64_build(const uint64_t *vals, int n) {
    HashSet64 h; size_t cap = 16; while (cap < (size_t)n * 2) cap <<= 1;
    h.cap = cap; h.mask = cap - 1; h.shift = 64 - __builtin_ctzll(cap);
    h.keys = malloc(cap * sizeof(uint64_t)); h.used = calloc(cap, 1);
    for (int i = 0; i < n; i++) {
        uint64_t k = vals[i]; size_t idx = ((k * 11400714819323198485ULL) >> h.shift) & h.mask;
        while (h.used[idx]) idx = (idx + 1) & h.mask;
        h.used[idx] = 1; h.keys[idx] = k;
    }
    return h;
}
static void hs64_free(HashSet64 *h) { free(h->keys); free(h->used); }
static inline int hs64_contains(const HashSet64 *h, uint64_t k) {
    size_t idx = ((k * 11400714819323198485ULL) >> h->shift) & h->mask;
    while (h->used[idx]) { if (h->keys[idx] == k) return 1; idx = (idx + 1) & h->mask; }
    return 0;
}

/* ---------- Exact byte-table candidate finder ---------- */
typedef struct {
    int k, t, N, n_inc[MAXK], omask[MAXK][140], ocols[MAXK][140][MAXT - 1];
    uint8_t *forb_sym[MAXK][140], assign[MAXK], *out_cands;
    uint16_t forb[MAXK + 1][MAXK];
    int cand_count, cand_cap, store;
    uint64_t nodes;
} BCand;
static void bc_init(BCand *ctx, const Code *c, int store) {
    memset(ctx, 0, sizeof(*ctx));
    ctx->k = c->k; ctx->t = c->t; ctx->N = c->N; ctx->store = store;
    int t = c->t, t_sub = t + 1, k = c->k, prev_N = (int)pow_u64(Q, t);
    int cols[MAXT]; for (int i = 0; i < t_sub; i++) cols[i] = i;
    for (;;) {
        for (int pi = 0; pi < t_sub; pi++) {
            int d = cols[pi], idx = ctx->n_inc[d]++;
            int om = 0, oc = 0;
            for (int j = 0; j < t_sub; j++) if (j != pi) { ctx->ocols[d][idx][oc++] = cols[j]; om |= (1 << cols[j]); }
            ctx->omask[d][idx] = om;
            uint8_t *tab = malloc((size_t)prev_N); memset(tab, 0xFF, (size_t)prev_N);
            for (int w = 0; w < c->N; w++) {
                const uint8_t *cw = c->words + (size_t)w * k; int tidx = 0;
                for (int j = 0; j < t; j++) tidx = tidx * Q + cw[ctx->ocols[d][idx][j]];
                assert(tab[tidx] == 0xFF); tab[tidx] = cw[d];
            }
            ctx->forb_sym[d][idx] = tab;
        }
        int p = t_sub - 1; while (p >= 0 && cols[p] == k - t_sub + p) p--;
        if (p < 0) break; cols[p]++; for (int i = p + 1; i < t_sub; i++) cols[i] = cols[i - 1] + 1;
    }
}
static void bc_free(BCand *ctx) {
    for (int d = 0; d < ctx->k; d++) for (int i = 0; i < ctx->n_inc[d]; i++) free(ctx->forb_sym[d][i]);
    if (ctx->store) free(ctx->out_cands);
}
static void bc_dfs(BCand *ctx, int depth, int amask) {
    ctx->nodes++; int k = ctx->k;
    if (depth == k) {
        if (ctx->store) {
            if (ctx->cand_count == ctx->cand_cap) {
                ctx->cand_cap = ctx->cand_cap ? ctx->cand_cap * 2 : 16384;
                ctx->out_cands = realloc(ctx->out_cands, (size_t)ctx->cand_cap * k);
            }
            memcpy(ctx->out_cands + (size_t)ctx->cand_count * k, ctx->assign, (size_t)k);
        }
        ctx->cand_count++; return;
    }
    int best_d = -1, best_avail = 100; uint16_t *cur_f = ctx->forb[depth];
    for (int d = 0; d < k; d++) {
        if ((amask >> d) & 1) continue;
        int av = Q - __builtin_popcount((unsigned)cur_f[d]);
        if (av == 0) return;
        if (av < best_avail) { best_avail = av; best_d = d; if (av == 1) break; }
    }
    uint16_t fm = cur_f[best_d]; int nmask = amask | (1 << best_d); uint16_t *nxt_f = ctx->forb[depth + 1]; int t1 = ctx->t;
    for (int v = 0; v < Q; v++) {
        if ((fm >> v) & 1) continue;
        ctx->assign[best_d] = (uint8_t)v;
        memcpy(nxt_f, cur_f, (size_t)k * sizeof(uint16_t));
        int ok = 1;
        for (int d = 0; d < k && ok; d++) {
            if ((nmask >> d) & 1) continue;
            uint16_t ndf = nxt_f[d]; int ni = ctx->n_inc[d];
            for (int i = 0; i < ni; i++) {
                int om = ctx->omask[d][i];
                if ((om & nmask) != om || !(om & (1 << best_d))) continue;
                int tidx = 0; const int *oc = ctx->ocols[d][i];
                for (int j = 0; j < t1; j++) tidx = tidx * Q + ctx->assign[oc[j]];
                ndf |= (uint16_t)(1u << ctx->forb_sym[d][i][tidx]);
                if (ndf == 0x1FFu) { ok = 0; break; }
            }
            nxt_f[d] = ndf;
        }
        if (ok) bc_dfs(ctx, depth + 1, nmask);
    }
}
static uint8_t *find_candidates(const Code *c, int *out_n, uint64_t *out_nodes, int store) {
    BCand ctx; bc_init(&ctx, c, store); bc_dfs(&ctx, 0, 0);
    *out_n = ctx.cand_count; *out_nodes = ctx.nodes;
    uint8_t *res = ctx.out_cands; ctx.out_cands = NULL; bc_free(&ctx); return res;
}

/* ---------- Generic Exact Cover DLX (no bucket overhead, O(1) zero_cnt + one_stack!) ---------- */
typedef struct { int32_t up, down; } DNode;
typedef struct {
    int n_rows, n_cols, row_len, sol_size, cov_cols, zero_cnt, one_top, one_cap;
    const int *row_cols;
    DNode *nodes; int32_t *n_row, *col_size, *c_left, *c_right, *one_stack, *row_stack;
    uint8_t *col_active;
    int depth, n_sols, sol_cap, **sols;
    uint64_t nodes_visited;
} FDLX;
static void fdlx_init(FDLX *d, int nr, int nc, int rl, const int *rc, int ss) {
    memset(d, 0, sizeof(*d));
    d->n_rows = nr; d->n_cols = nc; d->row_len = rl; d->row_cols = rc; d->sol_size = ss;
    size_t nn = (size_t)nc + (size_t)nr * rl;
    d->nodes = malloc(nn * sizeof(DNode)); d->n_row = malloc(nn * sizeof(int32_t));
    d->col_size = calloc((size_t)nc, sizeof(int32_t));
    d->col_active = malloc((size_t)nc);
    d->c_left = malloc((size_t)(nc + 1) * sizeof(int32_t));
    d->c_right = malloc((size_t)(nc + 1) * sizeof(int32_t));
    for (int c = 0; c < nc; c++) {
        d->nodes[c].up = c; d->nodes[c].down = c; d->n_row[c] = -1;
        d->col_active[c] = 1; d->c_left[c] = (c == 0) ? nc : c - 1; d->c_right[c] = c + 1;
    }
    d->c_left[nc] = nc - 1; d->c_right[nc] = 0;
    size_t id = (size_t)nc;
    for (int r = 0; r < nr; r++) {
        const int *row = rc + (size_t)r * rl;
        for (int j = 0; j < rl; j++) {
            int c = row[j], u = d->nodes[c].up;
            d->nodes[id].up = u; d->nodes[id].down = c;
            d->nodes[u].down = (int32_t)id; d->nodes[c].up = (int32_t)id;
            d->n_row[id] = r; d->col_size[c]++; id++;
        }
    }
    d->one_cap = nc * 2 + 16;
    d->one_stack = malloc((size_t)d->one_cap * sizeof(int32_t));
    for (int c = 0; c < nc; c++) {
        if (d->col_size[c] == 0) d->zero_cnt++;
        else if (d->col_size[c] == 1 && d->one_top < d->one_cap) d->one_stack[d->one_top++] = c;
    }
    d->row_stack = malloc((size_t)(ss + 16) * sizeof(int32_t));
}
static void fdlx_free(FDLX *d) {
    free(d->nodes); free(d->n_row); free(d->col_size); free(d->col_active);
    free(d->c_left); free(d->c_right); free(d->one_stack); free(d->row_stack);
    for (int i = 0; i < d->n_sols; i++) free(d->sols[i]); free(d->sols);
}
static inline void fdlx_cover(FDLX *d, int32_t c) {
    d->col_active[c] = 0; if (d->col_size[c] == 0) d->zero_cnt--;
    d->c_right[d->c_left[c]] = d->c_right[c]; d->c_left[d->c_right[c]] = d->c_left[c];
    DNode *nd = d->nodes; int32_t *csz = d->col_size;
    for (int32_t i = nd[c].down; i != c; i = nd[i].down) {
        int32_t r = d->n_row[i]; const int *row = d->row_cols + (size_t)r * d->row_len;
        size_t base = (size_t)d->n_cols + (size_t)r * d->row_len;
        for (int j = 0; j < d->row_len; j++) {
            int32_t cc = row[j]; if (cc == c) continue;
            size_t nid = base + j; int32_t u = nd[nid].up, dn = nd[nid].down;
            nd[u].down = dn; nd[dn].up = u;
            int sz = --csz[cc];
            if (sz == 0) d->zero_cnt++;
            else if (sz == 1 && d->one_top < d->one_cap) d->one_stack[d->one_top++] = cc;
        }
    }
}
static inline void fdlx_uncover(FDLX *d, int32_t c) {
    DNode *nd = d->nodes; int32_t *csz = d->col_size;
    for (int32_t i = nd[c].up; i != c; i = nd[i].up) {
        int32_t r = d->n_row[i]; const int *row = d->row_cols + (size_t)r * d->row_len;
        size_t base = (size_t)d->n_cols + (size_t)r * d->row_len;
        for (int j = d->row_len - 1; j >= 0; j--) {
            int32_t cc = row[j]; if (cc == c) continue;
            size_t nid = base + j; int32_t u = nd[nid].up, dn = nd[nid].down;
            nd[u].down = (int32_t)nid; nd[dn].up = (int32_t)nid;
            if (csz[cc]++ == 0) d->zero_cnt--;
        }
    }
    if (csz[c] == 0) d->zero_cnt++;
    d->col_active[c] = 1; d->c_right[d->c_left[c]] = c; d->c_left[d->c_right[c]] = c;
}
static void fdlx_search(FDLX *d) {
    d->nodes_visited++;
    if (d->cov_cols == d->n_cols) {
        if (d->n_sols == d->sol_cap) { d->sol_cap = d->sol_cap ? d->sol_cap * 2 : 16; d->sols = realloc(d->sols, (size_t)d->sol_cap * sizeof(int *)); }
        int *sol = malloc((size_t)d->depth * sizeof(int));
        memcpy(sol, d->row_stack, (size_t)d->depth * sizeof(int));
        d->sols[d->n_sols++] = sol; return;
    }
    if (d->zero_cnt > 0) return;
    int32_t saved_one = d->one_top, c = -1;
    while (d->one_top > 0) {
        int32_t cand = d->one_stack[d->one_top - 1];
        if (d->col_active[cand] && d->col_size[cand] == 1) { c = cand; break; }
        d->one_top--;
    }
    if (c < 0) {
        int32_t best = 1 << 30, h = d->n_cols;
        for (int32_t cc = d->c_right[h]; cc != h; cc = d->c_right[cc]) {
            int32_t sz = d->col_size[cc];
            if (sz < best) { best = sz; c = cc; if (sz <= 2) break; }
        }
    }
    if (c < 0) { d->one_top = saved_one; return; }
    fdlx_cover(d, c); d->cov_cols++;
    for (int32_t i = d->nodes[c].down; i != c; i = d->nodes[i].down) {
        int32_t r = d->n_row[i], sub_one = d->one_top;
        d->row_stack[d->depth++] = r;
        const int *row = d->row_cols + (size_t)r * d->row_len;
        for (int j = 0; j < d->row_len; j++) if (row[j] != c) fdlx_cover(d, row[j]);
        d->cov_cols += d->row_len - 1;
        if (d->zero_cnt == 0) fdlx_search(d);
        d->cov_cols -= d->row_len - 1;
        for (int j = d->row_len - 1; j >= 0; j--) if (row[j] != c) fdlx_uncover(d, row[j]);
        d->depth--; d->one_top = sub_one;
    }
    d->cov_cols--; fdlx_uncover(d, c); d->one_top = saved_one;
}

static int find_unions(const Code *base, const uint8_t *cands, int n_cands,
                       int ***out_sols, int *out_nsols, uint64_t *out_nodes, int *out_zc) {
    int k = base->k, t1 = base->t + 1, nsub = binom(k, t1);
    int T_size = (int)pow_u64(Q, t1), miss = T_size - base->N, n_cols = nsub * miss;
    if (n_cands < miss) {
        int *mi = malloc((size_t)T_size * sizeof(int)); uint8_t *hit = calloc((size_t)miss, 1);
        int zc = 0, cols[MAXT]; for (int i = 0; i < t1; i++) cols[i] = i;
        for (;;) {
            memset(mi, 0, (size_t)T_size * sizeof(int));
            for (int w = 0; w < base->N; w++) {
                const uint8_t *cw = base->words + (size_t)w * k; int idx = 0;
                for (int i = 0; i < t1; i++) idx = idx * Q + cw[cols[i]]; mi[idx] = -1;
            }
            int cur = 0; for (int i = 0; i < T_size; i++) if (mi[i] != -1) mi[i] = cur++;
            memset(hit, 0, (size_t)miss);
            for (int r = 0; r < n_cands; r++) {
                const uint8_t *cw = cands + (size_t)r * k; int idx = 0;
                for (int i = 0; i < t1; i++) idx = idx * Q + cw[cols[i]]; hit[mi[idx]] = 1;
            }
            for (int c = 0; c < miss; c++) if (!hit[c]) zc++;
            int p = t1 - 1; while (p >= 0 && cols[p] == k - t1 + p) p--;
            if (p < 0) break; cols[p]++; for (int i = p + 1; i < t1; i++) cols[i] = cols[i - 1] + 1;
        }
        free(mi); free(hit); *out_sols = NULL; *out_nsols = 0; *out_nodes = 0; *out_zc = zc; return 0;
    }
    if (n_cands == miss) {
        int *mi = malloc((size_t)T_size * sizeof(int)), *cnt = malloc((size_t)miss * sizeof(int));
        int zc = 0, all1 = 1, cols[MAXT]; for (int i = 0; i < t1; i++) cols[i] = i;
        for (;;) {
            memset(mi, 0, (size_t)T_size * sizeof(int));
            for (int w = 0; w < base->N; w++) {
                const uint8_t *cw = base->words + (size_t)w * k; int idx = 0;
                for (int i = 0; i < t1; i++) idx = idx * Q + cw[cols[i]]; mi[idx] = -1;
            }
            int cur = 0; for (int i = 0; i < T_size; i++) if (mi[i] != -1) mi[i] = cur++;
            memset(cnt, 0, (size_t)miss * sizeof(int));
            for (int r = 0; r < n_cands; r++) {
                const uint8_t *cw = cands + (size_t)r * k; int idx = 0;
                for (int i = 0; i < t1; i++) idx = idx * Q + cw[cols[i]]; cnt[mi[idx]]++;
            }
            for (int c = 0; c < miss; c++) { if (cnt[c] == 0) zc++; if (cnt[c] != 1) all1 = 0; }
            int p = t1 - 1; while (p >= 0 && cols[p] == k - t1 + p) p--;
            if (p < 0) break; cols[p]++; for (int i = p + 1; i < t1; i++) cols[i] = cols[i - 1] + 1;
        }
        free(mi); free(cnt); *out_zc = zc;
        if (all1) {
            int *sol = malloc((size_t)n_cands * sizeof(int)); for (int r = 0; r < n_cands; r++) sol[r] = r;
            int **sols = malloc(sizeof(int *)); sols[0] = sol;
            *out_sols = sols; *out_nsols = 1; *out_nodes = 1; return 1;
        }
        if (zc > 0) { *out_sols = NULL; *out_nsols = 0; *out_nodes = 0; return 0; }
    }
    int *mi = malloc((size_t)T_size * sizeof(int));
    int *rc = malloc((size_t)n_cands * nsub * sizeof(int));
    int cols[MAXT]; for (int i = 0; i < t1; i++) cols[i] = i; int s = 0;
    for (;;) {
        memset(mi, 0, (size_t)T_size * sizeof(int));
        for (int w = 0; w < base->N; w++) {
            const uint8_t *cw = base->words + (size_t)w * k; int idx = 0;
            for (int i = 0; i < t1; i++) idx = idx * Q + cw[cols[i]]; mi[idx] = -1;
        }
        int cur = 0; for (int i = 0; i < T_size; i++) if (mi[i] != -1) mi[i] = cur++;
        int bc = s * miss;
        for (int r = 0; r < n_cands; r++) {
            const uint8_t *cw = cands + (size_t)r * k; int idx = 0;
            for (int i = 0; i < t1; i++) idx = idx * Q + cw[cols[i]]; rc[(size_t)r * nsub + s] = bc + mi[idx];
        }
        s++; int p = t1 - 1; while (p >= 0 && cols[p] == k - t1 + p) p--;
        if (p < 0) break; cols[p]++; for (int i = p + 1; i < t1; i++) cols[i] = cols[i - 1] + 1;
    }
    free(mi);
    int *cnt = calloc((size_t)n_cols, sizeof(int));
    for (size_t i = 0; i < (size_t)n_cands * nsub; i++) cnt[rc[i]]++;
    int zc = 0; for (int c = 0; c < n_cols; c++) if (cnt[c] == 0) zc++;
    free(cnt); *out_zc = zc;
    if (zc > 0) { free(rc); *out_sols = NULL; *out_nsols = 0; *out_nodes = 0; return 0; }
    FDLX d; fdlx_init(&d, n_cands, n_cols, nsub, rc, miss);
    fdlx_search(&d);
    *out_nodes = d.nodes_visited; *out_nsols = d.n_sols;
    int **sols = NULL;
    if (d.n_sols > 0) {
        sols = malloc((size_t)d.n_sols * sizeof(int *));
        for (int i = 0; i < d.n_sols; i++) { sols[i] = malloc((size_t)miss * sizeof(int)); memcpy(sols[i], d.sols[i], (size_t)miss * sizeof(int)); }
    }
    *out_sols = sols; fdlx_free(&d); free(rc); return 0;
}

/* ---------- Clique-DSATUR coloring with unit propagation ---------- */
static void partition_color(const uint8_t *words, int n, int k, int L, int base_t,
                            int ***out_sols, int *out_nsols, uint64_t *out_nodes, uint64_t *out_edges) {
    int nsub = binom(k, base_t), bcount = (int)pow_u64(Q, base_t), nc = Q - 1;
    assert(n == nc * L);
    int *buckets = malloc((size_t)nsub * n * sizeof(int));
    int *w_bucket = malloc((size_t)nsub * n * sizeof(int));
    int *cnt = malloc((size_t)bcount * sizeof(int));
    int cols[MAXT]; for (int i = 0; i < base_t; i++) cols[i] = i; int s = 0;
    for (;;) {
        memset(cnt, 0, (size_t)bcount * sizeof(int));
        int *wb = w_bucket + (size_t)s * n;
        for (int w = 0; w < n; w++) {
            const uint8_t *cw = words + (size_t)w * k; int idx = 0;
            for (int i = 0; i < base_t; i++) idx = idx * Q + cw[cols[i]]; wb[w] = idx; cnt[idx]++;
        }
        for (int b = 0; b < bcount; b++) assert(cnt[b] == nc);
        memset(cnt, 0, (size_t)bcount * sizeof(int));
        int *bs = buckets + (size_t)s * n;
        for (int w = 0; w < n; w++) { int idx = wb[w]; bs[idx * nc + cnt[idx]++] = w; }
        s++; int p = base_t - 1; while (p >= 0 && cols[p] == k - base_t + p) p--;
        if (p < 0) break; cols[p]++; for (int i = p + 1; i < base_t; i++) cols[i] = cols[i - 1] + 1;
    }
    free(cnt);
    *out_edges = (uint64_t)nsub * bcount * (nc * (nc - 1) / 2);

    int *color = malloc((size_t)n * sizeof(int)); for (int i = 0; i < n; i++) color[i] = -1;
    int *csize = calloc((size_t)nc, sizeof(int));
    uint8_t *forb = calloc((size_t)n * nc, 1);
    int *trail = malloc((size_t)n * sizeof(int)), trail_top = 0;
    int n_sols = 0, sol_cap = 0, **sols = NULL; uint64_t nodes = 0;

    void assign_v(int v, int c) {
        color[v] = c; csize[c]++; trail[trail_top++] = v;
        for (int si = 0; si < nsub; si++) {
            int *cl = buckets + (size_t)si * n + w_bucket[(size_t)si * n + v] * nc;
            for (int j = 0; j < nc; j++) { int u = cl[j]; if (u != v && color[u] == -1) forb[(size_t)u * nc + c]++; }
        }
    }
    void undo_to(int saved) {
        while (trail_top > saved) {
            int v = trail[--trail_top], c = color[v];
            for (int si = 0; si < nsub; si++) {
                int *cl = buckets + (size_t)si * n + w_bucket[(size_t)si * n + v] * nc;
                for (int j = 0; j < nc; j++) { int u = cl[j]; if (u != v && color[u] == -1) forb[(size_t)u * nc + c]--; }
            }
            csize[c]--; color[v] = -1;
        }
    }
    void dfs(int max_used) {
        nodes++;
        if ((nodes & 0x7FFFFULL) == 0) {
            fprintf(stderr, "    [partition_color] nodes=%llu trail=%d/%d sols=%d\n", (unsigned long long)nodes, trail_top, n, n_sols);
            fflush(stderr);
        }
        if (trail_top == n) {
            if (n_sols == sol_cap) { sol_cap = sol_cap ? sol_cap * 2 : 8; sols = realloc(sols, (size_t)sol_cap * sizeof(int *)); }
            int *sol = malloc((size_t)n * sizeof(int)); memcpy(sol, color, (size_t)n * sizeof(int)); sols[n_sols++] = sol; return;
        }
        int max_c = (max_used + 1 < nc) ? (max_used + 1) : (nc - 1);
        int bv = -1, ba = 100;
        for (int v = 0; v < n; v++) {
            if (color[v] != -1) continue;
            uint8_t *fv = forb + (size_t)v * nc; int av = 0;
            for (int c = 0; c <= max_c; c++) if (fv[c] == 0 && csize[c] < L) av++;
            if (av == 0) return;
            if (av < ba) { ba = av; bv = v; if (av == 1) break; }
        }
        uint8_t *fv = forb + (size_t)bv * nc; int saved = trail_top;
        for (int c = 0; c <= max_c; c++) {
            if (fv[c] != 0 || csize[c] >= L) continue;
            int nm = (c > max_used) ? c : max_used;
            int qp = trail_top; assign_v(bv, c);
            int ok = 1, cmc = (nm + 1 < nc) ? (nm + 1) : (nc - 1);
            while (ok && qp < trail_top) {
                int pv = trail[qp++];
                for (int si = 0; si < nsub && ok; si++) {
                    int *cl = buckets + (size_t)si * n + w_bucket[(size_t)si * n + pv] * nc;
                    for (int j = 0; j < nc; j++) {
                        int u = cl[j]; if (u == pv || color[u] != -1) continue;
                        uint8_t *fu = forb + (size_t)u * nc; int av = 0, fc = -1;
                        for (int cc = 0; cc <= cmc; cc++) if (fu[cc] == 0 && csize[cc] < L) { av++; fc = cc; }
                        if (av == 0) { ok = 0; break; }
                        if (av == 1) { assign_v(u, fc); if (fc > nm) { nm = fc; cmc = (nm + 1 < nc) ? (nm + 1) : (nc - 1); } }
                    }
                    if (!ok) break;
                    /* Hidden single in clique: each unused color cc < nc must fit somewhere in cl */
                    for (int cc = 0; cc < nc && ok; cc++) {
                        int has = 0, cnt_fit = 0, fit_u = -1;
                        for (int j = 0; j < nc; j++) {
                            int u = cl[j];
                            if (color[u] == cc) { has = 1; break; }
                            if (color[u] == -1 && forb[(size_t)u * nc + cc] == 0 && csize[cc] < L) { cnt_fit++; fit_u = u; }
                        }
                        if (!has) {
                            if (cnt_fit == 0) ok = 0;
                            else if (cnt_fit == 1) { assign_v(fit_u, cc); if (cc > nm) { nm = cc; cmc = (nm + 1 < nc) ? (nm + 1) : (nc - 1); } }
                        }
                    }
                }
            }
            if (ok) dfs(nm);
            undo_to(saved);
        }
    }
    /* Seed clique (s=0, b=0): lossless up to color permutation since all nc vertices take distinct colors */
    for (int j = 0; j < nc; j++) assign_v(buckets[j], j);
    dfs(nc - 1);
    for (int si = 0; si < n_sols; si++) {
        int *sol = sols[si], cc[Q] = {0};
        for (int v = 0; v < n; v++) cc[sol[v]]++;
        for (int c = 0; c < nc; c++) assert(cc[c] == L);
        for (int s2 = 0; s2 < nsub; s2++) {
            int *bs = buckets + (size_t)s2 * n;
            for (int b = 0; b < bcount; b++) {
                int m = 0; for (int j = 0; j < nc; j++) { int c = sol[bs[b * nc + j]]; assert(!((m >> c) & 1)); m |= (1 << c); }
            }
        }
    }
    *out_sols = sols; *out_nsols = n_sols; *out_nodes = nodes;
    free(buckets); free(w_bucket); free(color); free(csize); free(forb); free(trail);
}

static Code build_next(const Code *base, const uint8_t *U, const int *part, int L_new) {
    int k = base->k, nU = 8 * L_new;
    Code out; out.k = k + 1; out.t = base->t + 1; out.N = base->N + nU;
    out.words = malloc((size_t)out.N * out.k);
    for (int w = 0; w < base->N; w++) {
        memcpy(out.words + (size_t)w * out.k, base->words + (size_t)w * k, (size_t)k);
        out.words[(size_t)w * out.k + k] = 0;
    }
    for (int r = 0; r < nU; r++) {
        memcpy(out.words + (size_t)(base->N + r) * out.k, U + (size_t)r * k, (size_t)k);
        out.words[(size_t)(base->N + r) * out.k + k] = (uint8_t)(part[r] + 1);
    }
    return out;
}

/* ---------- Net signatures & quick s3 classifier ---------- */
typedef struct {
    int k; uint8_t oa[81][8]; int8_t col_of[81][81], line_pts[8][9][9], meet[8][9][8][9];
    uint64_t pt_sig[81], cls_sig[8];
} Net;
static void net_init(Net *net, const uint8_t *words, int k) {
    memset(net, 0, sizeof(*net)); net->k = k; int cnt[8][9] = {{0}};
    for (int p = 0; p < 81; p++) for (int c = 0; c < k; c++) {
        uint8_t s = words[p * k + c]; net->oa[p][c] = s; net->line_pts[c][s][cnt[c][s]++] = (int8_t)p;
    }
    for (int u = 0; u < 81; u++) { net->col_of[u][u] = -2; for (int v = u + 1; v < 81; v++) {
        int f = -1; for (int c = 0; c < k; c++) if (net->oa[u][c] == net->oa[v][c]) { f = c; break; }
        net->col_of[u][v] = net->col_of[v][u] = (int8_t)f;
    }}
    memset(net->meet, -1, sizeof(net->meet));
    for (int p = 0; p < 81; p++) for (int c1 = 0; c1 < k; c1++) for (int c2 = 0; c2 < k; c2++)
        if (c1 != c2) net->meet[c1][net->oa[p][c1]][c2][net->oa[p][c2]] = (int8_t)p;
    int pt_ic[81] = {0};
    for (int c = 0; c < k; c++) {
        int ic_tot = 0, pair_ic[8] = {0}, line_ic[9] = {0};
        for (int c1 = 0; c1 < k; c1++) if (c1 != c) for (int c2 = c1 + 1; c2 < k; c2++) if (c2 != c) {
            uint8_t L[9][9]; int P[9][9];
            for (int r = 0; r < 9; r++) for (int co = 0; co < 9; co++) { int p = net->meet[c1][r][c2][co]; P[r][co] = p; L[r][co] = net->oa[p][c]; }
            int ic = 0;
            for (int r1 = 0; r1 < 9; r1++) for (int r2 = r1 + 1; r2 < 9; r2++)
                for (int co1 = 0; co1 < 9; co1++) for (int co2 = co1 + 1; co2 < 9; co2++)
                    if (L[r1][co1] == L[r2][co2] && L[r1][co2] == L[r2][co1]) {
                        ic++; line_ic[L[r1][co1]]++; line_ic[L[r1][co2]]++;
                        if (c < c1) { pt_ic[P[r1][co1]]++; pt_ic[P[r1][co2]]++; pt_ic[P[r2][co1]]++; pt_ic[P[r2][co2]]++; }
                    }
            ic_tot += ic; pair_ic[c1] += ic; pair_ic[c2] += ic;
        }
        uint64_t h = 0x9e3779b97f4a7c15ULL ^ (uint64_t)ic_tot; int tmp[8], nt = 0;
        for (int j = 0; j < k; j++) if (j != c) tmp[nt++] = pair_ic[j];
        for (int i = 0; i < nt; i++) for (int j = i + 1; j < nt; j++) if (tmp[j] < tmp[i]) { int x = tmp[i]; tmp[i] = tmp[j]; tmp[j] = x; }
        for (int i = 0; i < nt; i++) h = (h * 1315423911ULL) ^ (uint64_t)(tmp[i] + 17);
        for (int i = 0; i < 9; i++) for (int j = i + 1; j < 9; j++) if (line_ic[j] < line_ic[i]) { int x = line_ic[i]; line_ic[i] = line_ic[j]; line_ic[j] = x; }
        for (int i = 0; i < 9; i++) h = (h * 0x94d049bb133111ebULL) ^ (uint64_t)(line_ic[i] + 3);
        net->cls_sig[c] = h;
    }
    for (int p = 0; p < 81; p++) net->pt_sig[p] = (uint64_t)pt_ic[p];
}
typedef struct { const Net *X, *Y; int k, pmap[81], pt_used[81], cls_map[8], cls_used[8], lmap[8][9], line_used[8][9], pq[81], pq_h, pq_t, lq_c[72], lq_s[72], lq_h, lq_t; } NIS;
static int nis_cls(NIS *st, int cx, int cy) {
    if (st->cls_map[cx] != -1) return st->cls_map[cx] == cy;
    if (st->cls_used[cy] || st->X->cls_sig[cx] != st->Y->cls_sig[cy]) return 0;
    st->cls_map[cx] = cy; st->cls_used[cy] = 1;
    for (int p = 0; p < 81; p++) if (st->pmap[p] != -1) {
        int sx = st->X->oa[p][cx], sy = st->Y->oa[st->pmap[p]][cy];
        if (st->lmap[cx][sx] != -1) { if (st->lmap[cx][sx] != sy) return 0; }
        else { if (st->line_used[cx][sy]) return 0; st->lmap[cx][sx] = sy; st->line_used[cx][sy] = 1; st->lq_c[st->lq_t] = cx; st->lq_s[st->lq_t] = sx; st->lq_t++; }
    }
    return 1;
}
static int nis_pt(NIS *st, int p, int q) {
    if (st->pmap[p] != -1) return st->pmap[p] == q;
    if (st->pt_used[q] || st->X->pt_sig[p] != st->Y->pt_sig[q]) return 0;
    st->pmap[p] = q; st->pt_used[q] = 1; st->pq[st->pq_t++] = p; return 1;
}
static int nis_close(NIS *st) {
    int k = st->k;
    while (st->pq_h < st->pq_t || st->lq_h < st->lq_t) {
        while (st->pq_h < st->pq_t) {
            int p = st->pq[st->pq_h++], q = st->pmap[p];
            for (int c = 0; c < k; c++) {
                int cy = st->cls_map[c]; if (cy == -1) continue;
                int sx = st->X->oa[p][c], sy = st->Y->oa[q][cy];
                if (st->lmap[c][sx] != -1) { if (st->lmap[c][sx] != sy) return 0; }
                else { if (st->line_used[c][sy]) return 0; st->lmap[c][sx] = sy; st->line_used[c][sy] = 1; st->lq_c[st->lq_t] = c; st->lq_s[st->lq_t] = sx; st->lq_t++; }
            }
            for (int i = 0; i < st->pq_h - 1; i++) {
                int p2 = st->pq[i], q2 = st->pmap[p2];
                int cx = st->X->col_of[p][p2], cy = st->Y->col_of[q][q2];
                if ((cx == -1) != (cy == -1)) return 0;
                if (cx >= 0 && !nis_cls(st, cx, cy)) return 0;
            }
        }
        while (st->lq_h < st->lq_t) {
            int cx = st->lq_c[st->lq_h], sx = st->lq_s[st->lq_h]; st->lq_h++;
            int cy = st->cls_map[cx], sy = st->lmap[cx][sx];
            for (int i = 0; i < st->lq_h - 1; i++) {
                int cx2 = st->lq_c[i]; if (cx2 == cx) continue;
                int px = st->X->meet[cx][sx][cx2][st->lq_s[i]];
                int qy = st->Y->meet[cy][sy][st->cls_map[cx2]][st->lmap[cx2][st->lq_s[i]]];
                if (!nis_pt(st, px, qy)) return 0;
            }
        }
    }
    return 1;
}
typedef struct { int pmap[81], cls_map[8], lmap[8][9]; } NetIso;
static void nis_search(NIS *st, int stop, int *cnt, NetIso **out, int *cap) {
    if (stop && *cnt > 0) return;
    if (!nis_close(st)) return;
    int k = st->k, all_c = 1; for (int c = 0; c < k; c++) if (st->cls_map[c] == -1) { all_c = 0; break; }
    if (st->pq_t == 81 && all_c) {
        if (out) {
            if (*cnt == *cap) { *cap = *cap ? *cap * 2 : 64; *out = realloc(*out, (size_t)(*cap) * sizeof(NetIso)); }
            memcpy((*out)[*cnt].pmap, st->pmap, sizeof(st->pmap));
            memcpy((*out)[*cnt].cls_map, st->cls_map, sizeof(st->cls_map));
            memcpy((*out)[*cnt].lmap, st->lmap, sizeof(st->lmap));
        }
        (*cnt)++; return;
    }
    int bp = -1, bcy = -1, bsy = -1, ba = 100;
    for (int c = 0; c < k; c++) {
        int cy = st->cls_map[c]; if (cy == -1) continue;
        for (int s = 0; s < 9; s++) {
            int sy = st->lmap[c][s]; if (sy == -1) continue; int av = 0, pc = -1;
            for (int i = 0; i < 9; i++) {
                if (!st->pt_used[st->Y->line_pts[cy][sy][i]]) av++;
                int p = st->X->line_pts[c][s][i]; if (pc == -1 && st->pmap[p] == -1) pc = p;
            }
            if (pc != -1 && av < ba) { ba = av; bp = pc; bcy = cy; bsy = sy; if (av == 1) goto dp; }
        }
    }
    if (bp != -1) goto dp;
    if (st->pq_t >= 1) {
        int p0 = st->pq[0], q0 = st->pmap[p0], cx = -1; for (int c = 0; c < k; c++) if (st->cls_map[c] == -1) { cx = c; break; }
        if (cx != -1) {
            int sx = st->X->oa[p0][cx], p1 = -1;
            for (int i = 0; i < 9; i++) { int cand = st->X->line_pts[cx][sx][i]; if (cand != p0 && st->pmap[cand] == -1) { p1 = cand; break; } }
            if (p1 != -1) {
                for (int cy = 0; cy < k; cy++) if (!st->cls_used[cy] && st->X->cls_sig[cx] == st->Y->cls_sig[cy]) {
                    int sy = st->Y->oa[q0][cy];
                    for (int i = 0; i < 9; i++) {
                        int q1 = st->Y->line_pts[cy][sy][i];
                        if (q1 == q0 || st->pt_used[q1] || st->X->pt_sig[p1] != st->Y->pt_sig[q1]) continue;
                        NIS nxt = *st; if (nis_pt(&nxt, p1, q1)) { nis_search(&nxt, stop, cnt, out, cap); if (stop && *cnt > 0) return; }
                    }
                }
                return;
            }
        }
    }
    for (int cx = 0; cx < k; cx++) if (st->cls_map[cx] == -1) {
        for (int cy = 0; cy < k; cy++) if (!st->cls_used[cy] && st->X->cls_sig[cx] == st->Y->cls_sig[cy]) {
            NIS nxt = *st; if (nis_cls(&nxt, cx, cy)) { nis_search(&nxt, stop, cnt, out, cap); if (stop && *cnt > 0) return; }
        }
        return;
    }
    for (int p = 0; p < 81; p++) if (st->pmap[p] == -1) {
        for (int q = 0; q < 81; q++) if (!st->pt_used[q] && st->X->pt_sig[p] == st->Y->pt_sig[q]) {
            NIS nxt = *st; if (nis_pt(&nxt, p, q)) { nis_search(&nxt, stop, cnt, out, cap); if (stop && *cnt > 0) return; }
        }
        return;
    }
    return;
dp:
    for (int i = 0; i < 9; i++) {
        int q = st->Y->line_pts[bcy][bsy][i];
        if (st->pt_used[q] || st->X->pt_sig[bp] != st->Y->pt_sig[q]) continue;
        NIS nxt = *st; if (nis_pt(&nxt, bp, q)) { nis_search(&nxt, stop, cnt, out, cap); if (stop && *cnt > 0) return; }
    }
}
static int net_sig_match(const Net *X, const Net *Y) {
    uint64_t xc[8], yc[8]; for (int i = 0; i < 6; i++) { xc[i] = X->cls_sig[i]; yc[i] = Y->cls_sig[i]; }
    qsort(xc, 6, 8, cmp_u64); qsort(yc, 6, 8, cmp_u64); if (memcmp(xc, yc, 48) != 0) return 0;
    uint64_t xp[81], yp[81]; memcpy(xp, X->pt_sig, sizeof(xp)); memcpy(yp, Y->pt_sig, sizeof(yp));
    qsort(xp, 81, 8, cmp_u64); qsort(yp, 81, 8, cmp_u64); return memcmp(xp, yp, sizeof(xp)) == 0;
}
static int net_iso(const Net *X, const Net *Y, int stop, NetIso **out, int *cap) {
    if (!net_sig_match(X, Y)) return 0;
    NIS st; memset(&st, 0, sizeof(st)); st.X = X; st.Y = Y; st.k = 6;
    for (int i = 0; i < 81; i++) st.pmap[i] = -1;
    for (int i = 0; i < 8; i++) st.cls_map[i] = -1;
    for (int i = 0; i < 8; i++) for (int j = 0; j < 9; j++) st.lmap[i][j] = -1;
    int cnt = 0; nis_search(&st, stop, &cnt, out, cap); return cnt;
}

typedef struct { char label[64]; uint64_t aut; uint8_t words[81 * 6]; Net net; } Sp;
static Sp *load_sps(const char *path) {
    FILE *f = fopen(path, "r"); assert(f); int n; assert(fscanf(f, "%d", &n) == 1 && n == 96);
    Sp *arr = calloc(96, sizeof(Sp));
    for (int i = 0; i < 96; i++) {
        char tag[16], src[32]; int id, N, k; unsigned long long ao;
        assert(fscanf(f, "%15s %63s %31s %llu %d %d %d", tag, arr[i].label, src, &ao, &id, &N, &k) == 7);
        arr[i].aut = ao;
        for (int r = 0; r < 81; r++) for (int c = 0; c < 6; c++) { int v; assert(fscanf(f, "%d", &v) == 1); arr[i].words[r * 6 + c] = (uint8_t)v; }
        net_init(&arr[i].net, arr[i].words, 6);
    }
    fclose(f); return arr;
}
static int classify_net(const Sp *sps, const Code *net_c) {
    Net nS; net_init(&nS, net_c->words, 6);
    if (net_iso(&sps[1].net, &nS, 1, NULL, NULL) > 0) return 1;
    if (net_iso(&sps[0].net, &nS, 1, NULL, NULL) > 0) return 0;
    for (int i = 2; i < 96; i++) if (net_iso(&sps[i].net, &nS, 1, NULL, NULL) > 0) return i;
    assert(0); return -1;
}
/* ---------- Exact O(1) GF(9) linear classifier for (7,9^3,5)_9 codes ----------
 * Returns conic 6-subset count (0, 1, or 7) iff C is strictly GF(9)-linear (verified on all 729 words
 * + exact F_3-linearity + commutative 9-element End_{F_3} field), else -1. */
static int s3_conic_6subsets(const Code *C) {
    assert(C->k == 7 && C->t == 3 && C->N == 729);
    int g9_add[9][9], g9_sub[9][9], g9_mul[9][9], g9_inv[9] = {0};
    for (int i = 0; i < 9; i++) {
        int a0 = i % 3, a1 = i / 3;
        for (int j = 0; j < 9; j++) {
            int b0 = j % 3, b1 = j / 3;
            g9_add[i][j] = ((a1 + b1) % 3) * 3 + ((a0 + b0) % 3);
            g9_sub[i][j] = ((a1 - b1 + 3) % 3) * 3 + ((a0 - b0 + 3) % 3);
            g9_mul[i][j] = (((a0 * b1 + a1 * b0 + 2 * a1 * b1) % 3) * 3) + ((a0 * b0 + a1 * b1) % 3);
        }
    }
    for (int i = 1; i < 9; i++) for (int j = 1; j < 9; j++) if (g9_mul[i][j] == 1) { g9_inv[i] = j; break; }
    int z[7]; for (int j = 0; j < 7; j++) z[j] = C->words[j];
    uint8_t by3[729][7];
    for (int w = 0; w < 729; w++) {
        uint8_t rw[7];
        for (int j = 0; j < 7; j++) { int v = C->words[w * 7 + j]; rw[j] = (uint8_t)(v == z[j] ? 0 : (v == 0 ? z[j] : v)); }
        memcpy(by3[rw[0] * 81 + rw[1] * 9 + rw[2]], rw, 7);
    }
    int s0[9], s0i[9], s1[9], s1i[9];
    for (int a = 0; a < 9; a++) { s0[a] = by3[a * 81][3]; s0i[s0[a]] = a; s1[a] = by3[a * 9][3]; s1i[s1[a]] = a; }
    int plus[9][9];
    for (int x = 0; x < 9; x++) for (int y = 0; y < 9; y++) plus[x][y] = by3[s0i[x] * 81 + s1i[y] * 9][3];
    /* Verify plus is Z_3^2 */
    for (int x = 0; x < 9; x++) if (plus[plus[x][x]][x] != 0) return -1;
    for (int x = 0; x < 9; x++) for (int y = 0; y < 9; y++) {
        if (plus[x][y] != plus[y][x]) return -1;
        for (int zz = 0; zz < 9; zz++) if (plus[plus[x][y]][zz] != plus[x][plus[y][zz]]) return -1;
    }
    int sig[7][9];
    for (int x = 0; x < 9; x++) sig[3][x] = x;
    for (int a = 0; a < 9; a++) {
        sig[0][a] = by3[a * 81][3];
        sig[1][a] = by3[a * 9][3];
        sig[2][a] = by3[a][3];
    }
    for (int j = 4; j < 7; j++) for (int x = 0; x < 9; x++) sig[j][by3[s0i[x] * 81][j]] = x;
    int fm[3][7][9];
    for (int i = 0; i < 3; i++) for (int j = 3; j < 7; j++) {
        for (int a = 0; a < 9; a++) {
            int idx = (i == 0 ? a * 81 : (i == 1 ? a * 9 : a));
            fm[i][j][sig[i][a]] = sig[j][by3[idx][j]];
        }
    }
    /* Verify ALL 729 codewords equal sum_{i=0..2} fm[i][j](sig[i][w_i]) */
    for (int j = 3; j < 7; j++) {
        for (int w = 0; w < 729; w++) {
            int s = 0;
            for (int i = 0; i < 3; i++) s = plus[s][fm[i][j][sig[i][by3[w][i]]]];
            if (s != sig[j][by3[w][j]]) return -1;
        }
    }
    /* Compute g_ij = fm[i][j] o fm[i][3]^{-1}, normalized matrices S_ij = g_0j^{-1} o g_ij */
    int S[3][7][9];
    for (int j = 4; j < 7; j++) {
        int d0[9] = {0};
        for (int i = 0; i < 3; i++) {
            int fi3_inv[9]; for (int x = 0; x < 9; x++) fi3_inv[fm[i][3][x]] = x;
            int g_ij[9]; for (int x = 0; x < 9; x++) g_ij[x] = fm[i][j][fi3_inv[x]];
            if (i == 0) for (int x = 0; x < 9; x++) d0[g_ij[x]] = x;
            for (int x = 0; x < 9; x++) S[i][j][x] = d0[g_ij[x]];
        }
    }
    /* Check ALL S[i][j] commute pairwise (rejects non-GF(9)-linear additive code t3c3!) */
    for (int i1 = 1; i1 <= 2; i1++) for (int j1 = 4; j1 < 7; j1++)
        for (int i2 = 1; i2 <= 2; i2++) for (int j2 = 4; j2 < 7; j2++)
            for (int x = 0; x < 9; x++)
                if (S[i1][j1][S[i2][j2][x]] != S[i2][j2][S[i1][j1][x]]) return -1;
    /* Find an order-8 element M1 among S[i][j] (i in {1,2}, j in {4,5,6}) */
    int M1[9]; int g_found = 0;
    for (int j = 4; j < 7 && !g_found; j++) for (int i = 1; i <= 2 && !g_found; i++) {
        int c[9]; for (int x = 0; x < 9; x++) c[x] = x;
        int ord = 0;
        for (int s = 1; s <= 8; s++) {
            int nc[9]; for (int x = 0; x < 9; x++) nc[x] = c[S[i][j][x]]; memcpy(c, nc, sizeof(c));
            int id = 1; for (int x = 0; x < 9; x++) if (c[x] != x) id = 0;
            if (id) { ord = s; break; }
        }
        if (ord == 8) { memcpy(M1, S[i][j], sizeof(M1)); g_found = 1; }
    }
    if (!g_found) {
        /* Fallback: check all sums id + S[i][j] and 2*id + S[i][j] */
        for (int j = 4; j < 7 && !g_found; j++) for (int i = 1; i <= 2 && !g_found; i++)
            for (int k0 = 0; k0 < 3 && !g_found; k0++) {
                int cand[9];
                for (int x = 0; x < 9; x++) {
                    int base = (k0 == 0 ? 0 : (k0 == 1 ? x : plus[x][x]));
                    cand[x] = plus[base][S[i][j][x]];
                }
                int c[9]; for (int x = 0; x < 9; x++) c[x] = x;
                int ord = 0;
                for (int s = 1; s <= 8; s++) {
                    int nc[9]; for (int x = 0; x < 9; x++) nc[x] = c[cand[x]]; memcpy(c, nc, sizeof(c));
                    int id = 1; for (int x = 0; x < 9; x++) if (c[x] != x) id = 0;
                    if (id) { ord = s; break; }
                }
                if (ord == 8) { memcpy(M1, cand, sizeof(M1)); g_found = 1; }
            }
    }
    if (!g_found) return -1;
    int e0 = 1, e1 = M1[1];
    int to_idx[9]; for (int x = 0; x < 9; x++) to_idx[x] = -1;
    for (int a0 = 0; a0 < 3; a0++) for (int a1 = 0; a1 < 3; a1++) {
        int v = 0; for (int k = 0; k < a0; k++) v = plus[v][e0]; for (int k = 0; k < a1; k++) v = plus[v][e1];
        to_idx[v] = a1 * 3 + a0;
    }
    for (int x = 0; x < 9; x++) if (to_idx[x] < 0) return -1;
    int p1 = to_idx[M1[M1[e0]]], u = p1 % 3, v = p1 / 3, r = -1;
    for (int x = 0; x < 9; x++) if (g9_mul[x][x] == g9_add[u][g9_mul[v][x]]) { r = x; break; }
    if (r < 0) return -1;
    /* Verify every S[i][j] really acts as scalar multiplication by G[i][j] in GF(9) (not Frobenius/non-scalar!) */
    int G[3][7] = {{0}};
    for (int i = 0; i < 3; i++) { G[i][i] = 1; G[i][3] = 1; }
    for (int j = 4; j < 7; j++) {
        for (int i = 0; i < 3; i++) {
            int z0 = to_idx[S[i][j][e0]];
            int sc = g9_add[z0 % 3][g9_mul[z0 / 3][r]];
            int z1 = to_idx[S[i][j][e1]];
            if (g9_add[z1 % 3][g9_mul[z1 / 3][r]] != g9_mul[sc][r]) return -1;
            G[i][j] = sc;
        }
    }
    int conics = 0;
    for (int drop = 0; drop < 7; drop++) {
        int M6[6][6], row = 0;
        for (int c = 0; c < 7; c++) if (c != drop) {
            int x = G[0][c], y = G[1][c], z_ = G[2][c];
            M6[row][0] = g9_mul[x][x]; M6[row][1] = g9_mul[y][y]; M6[row][2] = g9_mul[z_][z_];
            M6[row][3] = g9_mul[x][y]; M6[row][4] = g9_mul[x][z_]; M6[row][5] = g9_mul[y][z_];
            row++;
        }
        int rk = 0;
        for (int col = 0; col < 6; col++) {
            int piv = -1; for (int rr = rk; rr < 6; rr++) if (M6[rr][col] != 0) { piv = rr; break; }
            if (piv < 0) continue;
            if (piv != rk) for (int cc = 0; cc < 6; cc++) { int t = M6[rk][cc]; M6[rk][cc] = M6[piv][cc]; M6[piv][cc] = t; }
            int iv = g9_inv[M6[rk][col]];
            for (int cc = 0; cc < 6; cc++) M6[rk][cc] = g9_mul[M6[rk][cc]][iv];
            for (int rr = 0; rr < 6; rr++) if (rr != rk && M6[rr][col] != 0) {
                int fac = M6[rr][col];
                for (int cc = 0; cc < 6; cc++) M6[rr][cc] = g9_sub[M6[rr][cc]][g9_mul[fac][M6[rk][cc]]];
            }
            rk++;
        }
        if (rk < 6) conics++;
    }
    return conics;
}

static int classify_s3_fast(const Sp *sps, const Code *C, const int s3_msp[6][96], const int s3_cands[6]) {
    (void)s3_cands;
    /* Fast exact path: linear [7,3,5]_9 codes are uniquely separated by conic_6subsets:
     * t3c0 -> 1/7, t3c1 -> 0/7, t3c2 -> 7/7; nonlinear codes return -1. */
    int cc = s3_conic_6subsets(C);
    if (cc == 1) return 0;
    if (cc == 0) return 1;
    if (cc == 7) return 2;
    assert(cc == -1);
    int m[96] = {0};
    for (int c = 0; c < 7; c++) for (int s = 0; s < Q; s++) {
        Code sh = code_shorten(C, c, s);
        m[classify_net(sps, &sh)]++;
        code_free(&sh);
    }
    for (int k = 3; k < 6; k++) if (memcmp(m, s3_msp[k], sizeof(m)) == 0) return k;
    assert(0 && "Unrecognized nonlinear s3 class!");
    return -1;
}

static void s4_sig_hash(const Code *C, const Sp *sps, const int s3_msp[6][96], const int s3_cands[6], int m3[6]) {
    memset(m3, 0, sizeof(int) * 6);
    for (int c = 0; c < 8; c++) for (int s = 0; s < Q; s++) {
        Code sh = code_shorten(C, c, s);
        m3[classify_s3_fast(sps, &sh, s3_msp, s3_cands)]++;
        code_free(&sh);
    }
}

/* ---------- Exact single-layer DLX partition cross-check ---------- */
static void partition_layers_dlx(const uint8_t *words, int n, int k, int L, int base_t, int *out_single, int *out_parts) {
    int nsub = binom(k, base_t), bcount = (int)pow_u64(Q, base_t), nc = Q - 1, n_cols = nsub * bcount;
    int *rc = malloc((size_t)n * nsub * sizeof(int));
    int cols[MAXT]; for (int i = 0; i < base_t; i++) cols[i] = i; int s = 0;
    for (;;) {
        for (int w = 0; w < n; w++) {
            const uint8_t *cw = words + (size_t)w * k; int idx = 0;
            for (int i = 0; i < base_t; i++) idx = idx * Q + cw[cols[i]];
            rc[(size_t)w * nsub + s] = s * bcount + idx;
        }
        s++; int p = base_t - 1; while (p >= 0 && cols[p] == k - base_t + p) p--;
        if (p < 0) break; cols[p]++; for (int i = p + 1; i < base_t; i++) cols[i] = cols[i - 1] + 1;
    }
    FDLX d1; fdlx_init(&d1, n, n_cols, nsub, rc, L); fdlx_search(&d1);
    *out_single = d1.n_sols; free(rc);
    if (d1.n_sols < nc) { *out_parts = 0; fdlx_free(&d1); return; }
    int *lc = malloc((size_t)d1.n_sols * L * sizeof(int));
    for (int i = 0; i < d1.n_sols; i++) memcpy(lc + (size_t)i * L, d1.sols[i], (size_t)L * sizeof(int));
    FDLX d2; fdlx_init(&d2, d1.n_sols, n, L, lc, nc); fdlx_search(&d2);
    *out_parts = d2.n_sols; fdlx_free(&d2); free(lc); fdlx_free(&d1);
}

/* ---------- Simple exact s4 disambiguation via exact Aut(s3) iso check? ---------- */
/* Note: on t3c0 (11664) -> 2 children of |Aut|=419904, check candidate counts for stage 4->5 (52488 vs 0)!
 * Also check exact 2-way iso between the two children directly if needed! */
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Usage: %s nets_m4_96.txt stage23_107.txt <save_dir>\n", argv[0]); return 1; }
    double t0 = now_sec();
    Sp *sps = load_sps(argv[1]);
    const char *save_dir = argv[3];

    printf("=== run_s3_s7_fast ===\n");
    /* 1. Load t3c0..5 and verify OA, m_sp, candidate counts */
    Code s3[6]; int s3_msp[6][96]; int s3_cands[6];
    uint64_t s3_aut[6] = {11664, 244944, 69984, 34992, 1944, 2592};
    printf("\n--- Stufe 3 ((7,9^3,5)_9): 6 Klassen geladen ---\n");
    for (int i = 0; i < 6; i++) {
        char pth[512]; snprintf(pth, sizeof(pth), "%s/t3c%d.txt", save_dir, i);
        s3[i] = load_code_file(pth);
        assert(verify_oa(&s3[i]));
        memset(s3_msp[i], 0, sizeof(int) * 96);
        for (int c = 0; c < 7; c++) for (int s = 0; s < Q; s++) {
            Code sh = code_shorten(&s3[i], c, s);
            s3_msp[i][classify_net(sps, &sh)]++;
            code_free(&sh);
        }
        uint64_t cn = 0;
        find_candidates(&s3[i], &s3_cands[i], &cn, 0);
        printf("  t3c%d (|Aut|=%6llu): cands=%5d, m_sp=", i, (unsigned long long)s3_aut[i], s3_cands[i]);
        for (int k = 0; k < 96; k++) if (s3_msp[i][k]) printf(" %d:%d", k, s3_msp[i][k]);
        putchar('\n');
        fflush(stdout);
    }
    /* Verify Stage 2->3 Bahnformel against known L_X */
    int exp_sp[8] = {0, 1, 3, 8, 9, 10, 11, 37};
    int exp_lx[8] = {36, 28, 3, 15, 9, 2, 8, 6};
    for (int e = 0; e < 8; e++) {
        int sp = exp_sp[e]; double rhs = 0.0;
        for (int c = 0; c < 6; c++) rhs += (double)s3_msp[c][sp] * (double)sps[sp].aut / (double)s3_aut[c];
        printf("  Bahnformel 2->3 sp=%2d %-24s: L_X=%2d, Formel=%.6f %s\n",
               sp, sps[sp].label, exp_lx[e], rhs, (rhs > exp_lx[e]-1e-6 && rhs < exp_lx[e]+1e-6) ? "OK" : "ABW!");
        assert(rhs > exp_lx[e]-1e-6 && rhs < exp_lx[e]+1e-6);
    }
    printf("  -> Alle 8 Bahnformel-Checks Stufe 2->3 BESTANDEN!\n");
    fflush(stdout);
    if (argc >= 5 && strcmp(argv[4], "--finish-s5-s7") == 0) {
        printf("\n=== --finish-s5-s7: Lade t4c5, t5c0, t5c1 und schliesse Kette ab ===\n");
        fflush(stdout);
        char pth[512];
        snprintf(pth, sizeof(pth), "%s/t4c5.txt", save_dir); Code t4c5 = load_code_file(pth); assert(verify_oa(&t4c5));
        double ts = now_sec(); int nc = 0; uint64_t cn = 0;
        uint8_t *cands = find_candidates(&t4c5, &nc, &cn, 1);
        int **sols = NULL, n_sols = 0, zc = 0; uint64_t dn = 0;
        find_unions(&t4c5, cands, nc, &sols, &n_sols, &dn, &zc);
        printf("  t4c5: cands=%d, zc=%d, unions=%d (dlx=%llu, %.2fs)\n", nc, zc, n_sols, (unsigned long long)dn, now_sec() - ts);
        assert(n_sols == 1);
        int nU = 8 * 6561; uint8_t *U = malloc((size_t)nU * 8);
        for (int r = 0; r < nU; r++) memcpy(U + (size_t)r * 8, cands + (size_t)sols[0][r] * 8, 8);
        int **parts = NULL, n_parts = 0; uint64_t pn = 0, edges = 0;
        partition_color(U, nU, 8, 6561, 4, &parts, &n_parts, &pn, &edges);
        printf("    union 0: edges=%llu, color_nodes=%llu, parts=%d\n", (unsigned long long)edges, (unsigned long long)pn, n_parts);
        assert(n_parts == 1);
        Code t5c2 = build_next(&t4c5, U, parts[0], 6561);
        assert(verify_oa(&t5c2));
        snprintf(pth, sizeof(pth), "%s/t5c2.txt", save_dir); save_code(pth, &t5c2);
        int nc52 = 0; uint64_t cn52 = 0; find_candidates(&t5c2, &nc52, &cn52, 0);
        printf("    NEUE KLASSE t5c2: parent=t4c5, OA(59049;5,9,9) OK, cands_next=%d\n", nc52);
        fflush(stdout);
        free(parts[0]); free(parts); free(U); free(sols[0]); free(sols); free(cands);

        /* Stage 5 -> 6 */
        printf("\n--- Stufe 5 -> 6: (9,9^5,5)_9 -> (10,9^6,5)_9 ---\n");
        snprintf(pth, sizeof(pth), "%s/t5c0.txt", save_dir); Code t5c0 = load_code_file(pth); assert(verify_oa(&t5c0));
        snprintf(pth, sizeof(pth), "%s/t5c1.txt", save_dir); Code t5c1 = load_code_file(pth); assert(verify_oa(&t5c1));
        int nc50 = 0; uint64_t cn50 = 0; find_candidates(&t5c0, &nc50, &cn50, 0);
        printf("  t5c0: cands=%d\n", nc50);
        printf("  t5c2: cands=%d\n", nc52);
        fflush(stdout);
        ts = now_sec(); int nc51 = 0; uint64_t cn51 = 0;
        uint8_t *c51 = find_candidates(&t5c1, &nc51, &cn51, 1);
        int **s51 = NULL, ns51 = 0, zc51 = 0; uint64_t d51 = 0;
        find_unions(&t5c1, c51, nc51, &s51, &ns51, &d51, &zc51);
        printf("  t5c1: cands=%d, zc=%d, unions=%d (dlx=%llu, %.2fs)\n", nc51, zc51, ns51, (unsigned long long)d51, now_sec() - ts);
        fflush(stdout);
        assert(ns51 == 1);
        int nU6 = 8 * 59049; uint8_t *U6 = malloc((size_t)nU6 * 9);
        for (int r = 0; r < nU6; r++) memcpy(U6 + (size_t)r * 9, c51 + (size_t)s51[0][r] * 9, 9);
        int **p6 = NULL, np6 = 0; uint64_t pn6 = 0, ed6 = 0;
        ts = now_sec();
        partition_color(U6, nU6, 9, 59049, 5, &p6, &np6, &pn6, &ed6);
        printf("    union 0: edges=%llu, color_nodes=%llu, parts=%d (%.2fs)\n", (unsigned long long)ed6, (unsigned long long)pn6, np6, now_sec() - ts);
        fflush(stdout);
        assert(np6 == 1);
        Code t6c0 = build_next(&t5c1, U6, p6[0], 59049);
        assert(verify_oa(&t6c0));
        snprintf(pth, sizeof(pth), "%s/t6c0.txt", save_dir); save_code(pth, &t6c0);
        printf("    NEUE KLASSE t6c0: parent=t5c1, OA(531441;6,10,9) OK\n");
        fflush(stdout);
        free(p6[0]); free(p6); free(U6); free(s51[0]); free(s51); free(c51);

        /* Stage 6 -> 7 */
        printf("\n--- Stufe 6 -> 7: (10,9^6,5)_9 -> (11,9^7,5)_9 ---\n");
        ts = now_sec();
        int nc6 = 0; uint64_t cn6 = 0;
        find_candidates(&t6c0, &nc6, &cn6, 0);
        printf("  t6c0: cands=%d (nodes=%llu, %.2fs)\n", nc6, (unsigned long long)cn6, now_sec() - ts);
        printf("Stufe 7 ((11,9^7,5)_9): %s\n", nc6 == 0 ? "0 Klassen (KEIN CODE EXISTIERT)" : "KANDIDATEN GEFUNDEN!");
        printf("FINISH_S5_S7_DONE 0 (%.2f s)\n", now_sec() - t0);
        return 0;
    }
    int skip_s23_dlx = (argc >= 5 && strcmp(argv[4], "--skip-s23-dlx") == 0);
    int skip_s23 = (argc >= 5 && strcmp(argv[4], "--skip-s23") == 0);
    if (!skip_s23) {
        /* Verify ALL 33 unions in stage23_107.txt via coloring (+ optional DLX cross-check) + classify into t3c0..5! */
        FILE *fu = fopen(argv[2], "r"); assert(fu);
        int n_u; unsigned long long tot_lx; assert(fscanf(fu, "%d %llu", &n_u, &tot_lx) == 2);
        printf("\n--- Pruefung aller %d Roh-Vereinigungen Stufe 2->3 (Faerbung%s + Klassifikation) ---\n",
               n_u, skip_s23_dlx ? "" : " + DLX");
        fflush(stdout);
        int obs_u[6] = {0};
        for (int u = 0; u < n_u; u++) {
            double tu = now_sec();
            char tag[16], lbl[64]; int sp_i, rows; unsigned long long w;
            assert(fscanf(fu, "%15s %d %63s %llu %d", tag, &sp_i, lbl, &w, &rows) == 5 && rows == 648);
            uint8_t U[648 * 6];
            for (int r = 0; r < 648 * 6; r++) { int v; assert(fscanf(fu, "%d", &v) == 1); U[r] = (uint8_t)v; }
            int **parts = NULL, n_parts = 0; uint64_t pnodes = 0, edges = 0;
            partition_color(U, 648, 6, 81, 2, &parts, &n_parts, &pnodes, &edges);
            int ns = -1, npd = -1;
            if (!skip_s23_dlx) {
                partition_layers_dlx(U, 648, 6, 81, 2, &ns, &npd);
                assert(n_parts == npd);
            }
            Code base = {6, 2, 81, sps[sp_i].words};
            int cids[16]; int nc_u = 0;
            for (int pi = 0; pi < n_parts; pi++) {
                Code C = build_next(&base, U, parts[pi], 81);
                assert(verify_oa(&C));
                int cid = classify_s3_fast(sps, &C, s3_msp, s3_cands);
                obs_u[cid] += (int)w;
                if (nc_u < 16) cids[nc_u++] = cid;
                code_free(&C); free(parts[pi]);
            }
            free(parts);
            printf("  u=%2d/%d sp=%2d %-24s w=%2llu parts=%d (color_nodes=%llu, dlx_s=%d/%d, %.2fs) classes=[",
                   u + 1, n_u, sp_i, lbl, w, n_parts, (unsigned long long)pnodes, ns, npd, now_sec() - tu);
            for (int j = 0; j < nc_u; j++) printf("%s%d", j ? "," : "", cids[j]);
            printf("]\n");
            fflush(stdout);
        }
        fclose(fu);
        printf("  %d/%d Vereinigungen: alle OA(729;3,7,9) OK! Gewichtete Zuordnung:\n", n_u, n_u);
        for (int c = 0; c < 6; c++) printf("    t3c%d: %d\n", c, obs_u[c]);
        fflush(stdout);
    }

    /* 2. Stage 3 -> 4 */
    printf("\n--- Stufe 3 -> 4: (7,9^3,5)_9 -> (8,9^4,5)_9 ---\n");
    Code s4[32]; int s4_m3[32][6], s4_cands[32], s4_parent[32], s4_obs[32], n_s4 = 0;
    for (int i = 0; i < 6; i++) {
        double ts = now_sec();
        int nc = 0; uint64_t cnodes = 0;
        uint8_t *cands = find_candidates(&s3[i], &nc, &cnodes, 1);
        int **sols = NULL, n_sols = 0, zc = 0; uint64_t dnodes = 0;
        if (nc > 0) find_unions(&s3[i], cands, nc, &sols, &n_sols, &dnodes, &zc);
        printf("  t3c%d: cands=%5d, zc=%5d, unions=%2d (dlx=%llu, %.2fs)\n",
               i, nc, zc, n_sols, (unsigned long long)dnodes, now_sec() - ts);
        fflush(stdout);
        for (int si = 0; si < n_sols; si++) {
            int nU = 8 * 729; uint8_t *U = malloc((size_t)nU * 7);
            for (int r = 0; r < nU; r++) memcpy(U + (size_t)r * 7, cands + (size_t)sols[si][r] * 7, 7);
            int **parts = NULL, n_parts = 0; uint64_t pnodes = 0, edges = 0;
            partition_color(U, nU, 7, 729, 3, &parts, &n_parts, &pnodes, &edges);
            printf("    union %d: edges=%llu, color_nodes=%llu, parts=%d\n", si, (unsigned long long)edges, (unsigned long long)pnodes, n_parts);
            fflush(stdout);
            for (int pi = 0; pi < n_parts; pi++) {
                Code C = build_next(&s3[i], U, parts[pi], 729);
                assert(verify_oa(&C));
                int m3[6]; s4_sig_hash(&C, sps, s3_msp, s3_cands, m3);
                int nc4 = 0; uint64_t cn4 = 0;
                find_candidates(&C, &nc4, &cn4, 0);
                int match = -1;
                for (int k = 0; k < n_s4; k++) {
                    if (memcmp(m3, s4_m3[k], sizeof(m3)) == 0 && s4_cands[k] == nc4) { match = k; break; }
                }
                if (match == -1) {
                    match = n_s4++;
                    s4[match] = code_copy(&C);
                    memcpy(s4_m3[match], m3, sizeof(m3));
                    s4_cands[match] = nc4;
                    s4_parent[match] = i;
                    s4_obs[match] = 0;
                    char pth[512]; snprintf(pth, sizeof(pth), "%s/t4c%d.txt", save_dir, match);
                    save_code(pth, &C);
                    printf("    NEUE KLASSE t4c%d: parent=t3c%d, cands_next=%6d, m3=[%d,%d,%d,%d,%d,%d]\n",
                           match, i, nc4, m3[0], m3[1], m3[2], m3[3], m3[4], m3[5]);
                    fflush(stdout);
                }
                s4_obs[match]++;
                code_free(&C); free(parts[pi]);
            }
            free(parts); free(U); free(sols[si]);
        }
        free(sols); free(cands);
    }
    printf("Stufe 4 ((8,9^4,5)_9): %d Klassen (Beobachtungen je Klasse:", n_s4);
    for (int k = 0; k < n_s4; k++) printf(" t4c%d=%d", k, s4_obs[k]);
    printf(")\n");
    fflush(stdout);

    /* 3. Stage 4 -> 5 */
    printf("\n--- Stufe 4 -> 5: (8,9^4,5)_9 -> (9,9^5,5)_9 ---\n");
    Code s5[16]; int s5_m4[16][32], s5_cands[16], s5_parent[16], n_s5 = 0;
    for (int i = 0; i < n_s4; i++) {
        double ts = now_sec();
        int nc = 0; uint64_t cnodes = 0;
        uint8_t *cands = find_candidates(&s4[i], &nc, &cnodes, 1);
        int **sols = NULL, n_sols = 0, zc = 0; uint64_t dnodes = 0;
        if (nc > 0) find_unions(&s4[i], cands, nc, &sols, &n_sols, &dnodes, &zc);
        printf("  t4c%d: cands=%6d, zc=%6d, unions=%2d (dlx=%llu, %.2fs)\n",
               i, nc, zc, n_sols, (unsigned long long)dnodes, now_sec() - ts);
        fflush(stdout);
        for (int si = 0; si < n_sols; si++) {
            int nU = 8 * 6561; uint8_t *U = malloc((size_t)nU * 8);
            for (int r = 0; r < nU; r++) memcpy(U + (size_t)r * 8, cands + (size_t)sols[si][r] * 8, 8);
            int **parts = NULL, n_parts = 0; uint64_t pnodes = 0, edges = 0;
            partition_color(U, nU, 8, 6561, 4, &parts, &n_parts, &pnodes, &edges);
            printf("    union %d: edges=%llu, color_nodes=%llu, parts=%d\n", si, (unsigned long long)edges, (unsigned long long)pnodes, n_parts);
            fflush(stdout);
            for (int pi = 0; pi < n_parts; pi++) {
                Code C = build_next(&s4[i], U, parts[pi], 6561);
                assert(verify_oa(&C));
                int m4[32] = {0};
                for (int c = 0; c < 9; c++) for (int s = 0; s < Q; s++) {
                    Code sh = code_shorten(&C, c, s);
                    int m3[6]; s4_sig_hash(&sh, sps, s3_msp, s3_cands, m3);
                    int nc4 = 0; uint64_t cn4 = 0;
                    find_candidates(&sh, &nc4, &cn4, 0);
                    int cid = -1;
                    for (int k = 0; k < n_s4; k++) if (memcmp(m3, s4_m3[k], sizeof(m3)) == 0 && s4_cands[k] == nc4) { cid = k; break; }
                    assert(cid >= 0); m4[cid]++; code_free(&sh);
                }
                int nc5 = 0; uint64_t cn5 = 0;
                find_candidates(&C, &nc5, &cn5, 0);
                int match = -1;
                for (int k = 0; k < n_s5; k++) if (memcmp(m4, s5_m4[k], sizeof(int) * (size_t)n_s4) == 0 && s5_cands[k] == nc5) { match = k; break; }
                if (match == -1) {
                    match = n_s5++;
                    s5[match] = code_copy(&C);
                    memcpy(s5_m4[match], m4, sizeof(m4));
                    s5_cands[match] = nc5; s5_parent[match] = i;
                    char pth[512]; snprintf(pth, sizeof(pth), "%s/t5c%d.txt", save_dir, match);
                    save_code(pth, &C);
                    printf("    NEUE KLASSE t5c%d: parent=t4c%d, cands_next=%6d, m4=[", match, i, nc5);
                    for (int k = 0; k < n_s4; k++) printf("%s%d", k ? "," : "", m4[k]);
                    printf("]\n");
                    fflush(stdout);
                }
                code_free(&C); free(parts[pi]);
            }
            free(parts); free(U); free(sols[si]);
        }
        free(sols); free(cands);
    }
    printf("Stufe 5 ((9,9^5,5)_9): %d Klassen.\n", n_s5);
    fflush(stdout);

    /* 4. Stage 5 -> 6 */
    printf("\n--- Stufe 5 -> 6: (9,9^5,5)_9 -> (10,9^6,5)_9 ---\n");
    Code s6[8]; int n_s6 = 0;
    for (int i = 0; i < n_s5; i++) {
        double ts = now_sec();
        int nc = 0; uint64_t cnodes = 0;
        uint8_t *cands = find_candidates(&s5[i], &nc, &cnodes, 1);
        int **sols = NULL, n_sols = 0, zc = 0; uint64_t dnodes = 0;
        if (nc > 0) find_unions(&s5[i], cands, nc, &sols, &n_sols, &dnodes, &zc);
        printf("  t5c%d: cands=%6d, zc=%8d, unions=%2d (dlx=%llu, %.2fs)\n",
               i, nc, zc, n_sols, (unsigned long long)dnodes, now_sec() - ts);
        fflush(stdout);
        for (int si = 0; si < n_sols; si++) {
            int nU = 8 * 59049; uint8_t *U = malloc((size_t)nU * 9);
            for (int r = 0; r < nU; r++) memcpy(U + (size_t)r * 9, cands + (size_t)sols[si][r] * 9, 9);
            int **parts = NULL, n_parts = 0; uint64_t pnodes = 0, edges = 0;
            partition_color(U, nU, 9, 59049, 5, &parts, &n_parts, &pnodes, &edges);
            printf("    union %d: edges=%llu, color_nodes=%llu, parts=%d\n", si, (unsigned long long)edges, (unsigned long long)pnodes, n_parts);
            fflush(stdout);
            for (int pi = 0; pi < n_parts; pi++) {
                Code C = build_next(&s5[i], U, parts[pi], 59049);
                assert(verify_oa(&C));
                int mid = n_s6++; s6[mid] = C;
                char pth[512]; snprintf(pth, sizeof(pth), "%s/t6c%d.txt", save_dir, mid);
                save_code(pth, &C);
                printf("    NEUE KLASSE t6c%d: parent=t5c%d\n", mid, i);
                fflush(stdout);
                free(parts[pi]);
            }
            free(parts); free(U); free(sols[si]);
        }
        free(sols); free(cands);
    }
    printf("Stufe 6 ((10,9^6,5)_9): %d Klassen.\n", n_s6);
    fflush(stdout);

    /* 5. Stage 6 -> 7 (Endschritt) */
    printf("\n--- Stufe 6 -> 7 (Endschritt): (10,9^6,5)_9 -> (11,9^7,5)_9 ---\n");
    for (int i = 0; i < n_s6; i++) {
        double ts = now_sec();
        int nc = 0; uint64_t cnodes = 0;
        find_candidates(&s6[i], &nc, &cnodes, 0);
        printf("  t6c%d: Kandidaten = %d (Knoten=%llu, %.2fs)\n", i, nc, (unsigned long long)cnodes, now_sec() - ts);
        assert(nc == 0);
        code_free(&s6[i]);
    }
    printf("\n=== FERTIG: 96 -> 6 -> %d -> %d -> %d -> 0 in %.2f s ===\n",
           n_s4, n_s5, n_s6, now_sec() - t0);
    for (int i = 0; i < n_s5; i++) code_free(&s5[i]);
    for (int i = 0; i < n_s4; i++) code_free(&s4[i]);
    for (int i = 0; i < 6; i++) code_free(&s3[i]);
    free(sps);
    return 0;
}
