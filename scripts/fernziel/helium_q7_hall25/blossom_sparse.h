/*
 * Exact Edmonds' Blossom algorithm for maximum cardinality matching
 * on sparse general unweighted graphs (up to SP_BL_MAXN vertices).
 *
 * Uses CSR / linked-list adjacency lists so memory is O(N + E) and
 * time is O(N_unmatched * E) in the worst case, sub-millisecond for
 * N <= 2000 sparse graphs.
 */
#ifndef BLOSSOM_SPARSE_H
#define BLOSSOM_SPARSE_H

#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct {
    int n;
    int m_cap;
    int m_cnt;
    int *head;
    int *to;
    int *nxt;
} SpGraph;

static inline void spg_init(SpGraph *g, int n, int e_cap) {
    g->n = n;
    g->m_cap = e_cap * 2 + 16;
    g->m_cnt = 0;
    g->head = (int *)malloc((size_t)n * sizeof(int));
    g->to = (int *)malloc((size_t)g->m_cap * sizeof(int));
    g->nxt = (int *)malloc((size_t)g->m_cap * sizeof(int));
    for (int i = 0; i < n; i++) g->head[i] = -1;
}

static inline void spg_free(SpGraph *g) {
    free(g->head);
    free(g->to);
    free(g->nxt);
    g->head = g->to = g->nxt = NULL;
    g->n = g->m_cnt = g->m_cap = 0;
}

static inline void spg_add_edge(SpGraph *g, int u, int v) {
    if (g->m_cnt + 2 > g->m_cap) {
        g->m_cap *= 2;
        g->to = (int *)realloc(g->to, (size_t)g->m_cap * sizeof(int));
        g->nxt = (int *)realloc(g->nxt, (size_t)g->m_cap * sizeof(int));
    }
    int e = g->m_cnt++;
    g->to[e] = v; g->nxt[e] = g->head[u]; g->head[u] = e;
    e = g->m_cnt++;
    g->to[e] = u; g->nxt[e] = g->head[v]; g->head[v] = e;
}

static inline int sp_lca(int a, int b, const int *match, const int *p, const int *base,
                         uint8_t *used_lca, int *touched, int *nt) {
    *nt = 0;
    for (;;) {
        a = base[a];
        if (!used_lca[a]) { used_lca[a] = 1; touched[(*nt)++] = a; }
        if (match[a] == -1) break;
        a = p[match[a]];
    }
    int ans = -1;
    for (;;) {
        b = base[b];
        if (used_lca[b]) { ans = b; break; }
        b = p[match[b]];
    }
    for (int i = 0; i < *nt; i++) used_lca[touched[i]] = 0;
    return ans;
}

static inline void sp_mark_path(int v, int b, int children,
                                const int *match, int *p, const int *base,
                                uint8_t *blossom, int *btouched, int *nb) {
    while (base[v] != b) {
        int bv = base[v], bm = base[match[v]];
        if (!blossom[bv]) { blossom[bv] = 1; btouched[(*nb)++] = bv; }
        if (!blossom[bm]) { blossom[bm] = 1; btouched[(*nb)++] = bm; }
        p[v] = children;
        children = match[v];
        v = p[match[v]];
    }
}

static inline int sp_find_path(int root, const SpGraph *g, const int *match,
                               int *p, int *base, uint8_t *used, uint8_t *blossom,
                               uint8_t *used_lca, int *q, int *touched, int *btouched,
                               int *p_touched, int *u_touched, int *out_np, int *out_nu) {
    int np = 0, nu = 0;
    int qh = 0, qt = 0;
    used[root] = 1; u_touched[nu++] = root;
    q[qt++] = root;

    int found = -1;
    while (qh < qt && found == -1) {
        int v = q[qh++];
        for (int e = g->head[v]; e != -1; e = g->nxt[e]) {
            int to = g->to[e];
            if (base[v] == base[to] || match[v] == to) continue;
            if (to == root || (match[to] != -1 && p[match[to]] != -1)) {
                int nt = 0, nb = 0;
                int curbase = sp_lca(v, to, match, p, base, used_lca, touched, &nt);
                sp_mark_path(v, curbase, to, match, p, base, blossom, btouched, &nb);
                sp_mark_path(to, curbase, v, match, p, base, blossom, btouched, &nb);
                for (int i = 0; i < nu; i++) {
                    int u = u_touched[i];
                    if (blossom[base[u]]) base[u] = curbase;
                }
                for (int i = 0; i < np; i++) {
                    int u = p_touched[i];
                    if (blossom[base[u]]) {
                        base[u] = curbase;
                        if (!used[u]) {
                            used[u] = 1; u_touched[nu++] = u;
                            q[qt++] = u;
                        }
                    }
                }
                for (int i = 0; i < nb; i++) blossom[btouched[i]] = 0;
            } else if (p[to] == -1) {
                p[to] = v; p_touched[np++] = to;
                if (match[to] == -1) { found = to; break; }
                int mt = match[to];
                used[mt] = 1; u_touched[nu++] = mt;
                q[qt++] = mt;
            }
        }
    }
    *out_np = np;
    *out_nu = nu;
    return found;
}

static inline int sp_blossom_max_matching(const SpGraph *g, int *match_out) {
    int n = g->n;
    if (n <= 1) {
        if (match_out && n == 1) match_out[0] = -1;
        return 0;
    }
    int *match = (int *)malloc((size_t)n * sizeof(int));
    int *p = (int *)malloc((size_t)n * sizeof(int));
    int *base = (int *)malloc((size_t)n * sizeof(int));
    uint8_t *used = (uint8_t *)calloc((size_t)n, 1);
    uint8_t *blossom = (uint8_t *)calloc((size_t)n, 1);
    uint8_t *used_lca = (uint8_t *)calloc((size_t)n, 1);
    int *q = (int *)malloc((size_t)n * sizeof(int));
    int *touched = (int *)malloc((size_t)n * sizeof(int));
    int *btouched = (int *)malloc((size_t)n * sizeof(int));
    int *p_touched = (int *)malloc((size_t)n * sizeof(int));
    int *u_touched = (int *)malloc((size_t)n * sizeof(int));

    for (int i = 0; i < n; i++) { match[i] = -1; p[i] = -1; base[i] = i; }

    /* Fast greedy initial matching */
    for (int i = 0; i < n; i++) {
        if (match[i] != -1) continue;
        for (int e = g->head[i]; e != -1; e = g->nxt[e]) {
            int j = g->to[e];
            if (match[j] == -1) {
                match[i] = j;
                match[j] = i;
                break;
            }
        }
    }

    for (int i = 0; i < n; i++) {
        if (match[i] == -1 && g->head[i] != -1) {
            int np = 0, nu = 0;
            int v = sp_find_path(i, g, match, p, base, used, blossom, used_lca,
                                 q, touched, btouched, p_touched, u_touched, &np, &nu);
            while (v != -1) {
                int pv = p[v];
                int ppv = match[pv];
                match[v] = pv;
                match[pv] = v;
                v = ppv;
            }
            for (int k = 0; k < nu; k++) { int u = u_touched[k]; used[u] = 0; p[u] = -1; base[u] = u; }
            for (int k = 0; k < np; k++) { int u = p_touched[k]; used[u] = 0; p[u] = -1; base[u] = u; }
        }
    }

    int res = 0;
    for (int i = 0; i < n; i++) {
        if (match[i] > i) res++;
        if (match_out) match_out[i] = match[i];
    }

    free(match); free(p); free(base); free(used); free(blossom); free(used_lca);
    free(q); free(touched); free(btouched); free(p_touched); free(u_touched);
    return res;
}

#endif
