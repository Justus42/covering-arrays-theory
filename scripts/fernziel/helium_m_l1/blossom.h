/*
 * Exact Edmonds' Blossom Algorithm for maximum cardinality matching
 * on general unweighted graphs.
 *
 * Adapted cleanly for small-to-medium graphs (N <= 256).
 * Time complexity: O(N * M), blazing fast for N <= 200.
 */
#ifndef BLOSSOM_H
#define BLOSSOM_H

#include <string.h>
#include <stdint.h>

#define BL_MAXN 256

static inline int blossom_lca(int a, int b, int n, const int match[], const int p[], const int base[]) {
    uint8_t used[BL_MAXN];
    memset(used, 0, (size_t)n);
    for (;;) {
        a = base[a];
        used[a] = 1;
        if (match[a] == -1) break;
        a = p[match[a]];
    }
    for (;;) {
        b = base[b];
        if (used[b]) return b;
        b = p[match[b]];
    }
}

static inline void blossom_mark_path(int v, int b, int children,
                                     const int match[], int p[], const int base[],
                                     uint8_t blossom[]) {
    while (base[v] != b) {
        blossom[base[v]] = 1;
        blossom[base[match[v]]] = 1;
        p[v] = children;
        children = match[v];
        v = p[match[v]];
    }
}

static inline int blossom_find_path(int root, int n,
                                    const uint8_t adj_deg[], const uint8_t adj[][BL_MAXN],
                                    const int match[], int p[], int base[]) {
    uint8_t used[BL_MAXN];
    uint8_t blossom[BL_MAXN];
    int q[BL_MAXN];
    memset(used, 0, (size_t)n);
    for (int i = 0; i < n; i++) {
        p[i] = -1;
        base[i] = i;
    }
    used[root] = 1;
    int qh = 0, qt = 0;
    q[qt++] = root;

    while (qh < qt) {
        int v = q[qh++];
        int deg = adj_deg[v];
        for (int i = 0; i < deg; i++) {
            int to = adj[v][i];
            if (base[v] == base[to] || match[v] == to) continue;
            if (to == root || (match[to] != -1 && p[match[to]] != -1)) {
                int curbase = blossom_lca(v, to, n, match, p, base);
                memset(blossom, 0, (size_t)n);
                blossom_mark_path(v, curbase, to, match, p, base, blossom);
                blossom_mark_path(to, curbase, v, match, p, base, blossom);
                for (int u = 0; u < n; u++) {
                    if (blossom[base[u]]) {
                        base[u] = curbase;
                        if (!used[u]) {
                            used[u] = 1;
                            q[qt++] = u;
                        }
                    }
                }
            } else if (p[to] == -1) {
                p[to] = v;
                if (match[to] == -1) return to;
                to = match[to];
                used[to] = 1;
                q[qt++] = to;
            }
        }
    }
    return -1;
}

/* Compute exact maximum matching cardinality of G (0..n-1).
   If match_out != NULL, writes the matched partner (-1 if unmatched). */
static inline int blossom_max_matching(int n,
                                       const uint8_t adj_deg[],
                                       const uint8_t adj[][BL_MAXN],
                                       int *match_out) {
    int match[BL_MAXN];
    int p[BL_MAXN], base[BL_MAXN];
    for (int i = 0; i < n; i++) match[i] = -1;

    /* Fast greedy initial matching */
    for (int i = 0; i < n; i++) {
        if (match[i] != -1) continue;
        int deg = adj_deg[i];
        for (int k = 0; k < deg; k++) {
            int j = adj[i][k];
            if (match[j] == -1) {
                match[i] = j;
                match[j] = i;
                break;
            }
        }
    }

    for (int i = 0; i < n; i++) {
        if (match[i] == -1) {
            int v = blossom_find_path(i, n, adj_deg, adj, match, p, base);
            while (v != -1) {
                int pv = p[v];
                int ppv = match[pv];
                match[v] = pv;
                match[pv] = v;
                v = ppv;
            }
        }
    }

    int res = 0;
    for (int i = 0; i < n; i++) {
        if (match[i] > i) res++;
        if (match_out) match_out[i] = match[i];
    }
    return res;
}

#endif
