/*
 * nets4_check.c - Exakte Netz-Pruefung, Spezies-Deduplizierung, |Aut(net)| und
 * Maximalitaetstest fuer 4-MOLS(9) (OA(81; 2, 6, 9)), OHNE nauty/Traces, OHNE Opus-Code.
 *
 * Aufruf: ./nets4_check nets_m4_cands.txt nets_m4_emb.txt nets_m4_96.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <assert.h>

#define Q 9
#define KNET 6

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x > y) - (x < y);
}

/* ---------- Exact Net representation ---------- */
typedef struct {
    int k;
    uint8_t oa[81][8];
    int8_t col_of[81][81];
    int8_t line_pts[8][9][9];
    int8_t meet[8][9][8][9];
    uint64_t pt_sig[81];
    uint64_t cls_sig[8];
} Net;

static void net_init(Net *net, const uint8_t *words, int k) {
    memset(net, 0, sizeof(*net));
    net->k = k;
    int cnt[8][9] = {{0}};
    for (int p = 0; p < 81; p++) {
        for (int c = 0; c < k; c++) {
            uint8_t s = words[p * k + c];
            assert(s < 9);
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

    /* Sharp isomorphism invariants: intercalates (2x2 subsquares) + 3x3 subsquares */
    int pt_ic[81] = {0};
    int pt_sq3[81] = {0};
    for (int c = 0; c < k; c++) {
        int ic_tot = 0, sq3_tot = 0;
        int pair_ic[8] = {0};
        int line_ic[9] = {0};
        for (int c1 = 0; c1 < k; c1++) {
            if (c1 == c) continue;
            for (int c2 = c1 + 1; c2 < k; c2++) {
                if (c2 == c) continue;
                uint8_t L[9][9];
                int P[9][9];
                for (int r = 0; r < 9; r++)
                    for (int co = 0; co < 9; co++) {
                        int p = net->meet[c1][r][c2][co];
                        P[r][co] = p;
                        L[r][co] = net->oa[p][c];
                    }
                int ic = 0;
                for (int r1 = 0; r1 < 9; r1++)
                    for (int r2 = r1 + 1; r2 < 9; r2++)
                        for (int co1 = 0; co1 < 9; co1++)
                            for (int co2 = co1 + 1; co2 < 9; co2++)
                                if (L[r1][co1] == L[r2][co2] && L[r1][co2] == L[r2][co1]) {
                                    ic++;
                                    line_ic[L[r1][co1]]++;
                                    line_ic[L[r1][co2]]++;
                                    if (c < c1) {
                                        pt_ic[P[r1][co1]]++;
                                        pt_ic[P[r1][co2]]++;
                                        pt_ic[P[r2][co1]]++;
                                        pt_ic[P[r2][co2]]++;
                                    }
                                }
                ic_tot += ic;
                pair_ic[c1] += ic;
                pair_ic[c2] += ic;

                /* 3x3 Latin subsquares (only count once per triple for pt_sq3) */
                int sq3 = 0;
                for (int r1 = 0; r1 < 9; r1++)
                    for (int r2 = r1 + 1; r2 < 9; r2++)
                        for (int r3 = r2 + 1; r3 < 9; r3++)
                            for (int co1 = 0; co1 < 9; co1++) {
                                uint16_t s1 = (1u << L[r1][co1]) | (1u << L[r2][co1]) | (1u << L[r3][co1]);
                                for (int co2 = co1 + 1; co2 < 9; co2++) {
                                    uint16_t s2 = (1u << L[r1][co2]) | (1u << L[r2][co2]) | (1u << L[r3][co2]);
                                    if (s2 != s1) continue;
                                    for (int co3 = co2 + 1; co3 < 9; co3++) {
                                        uint16_t s3 = (1u << L[r1][co3]) | (1u << L[r2][co3]) | (1u << L[r3][co3]);
                                        if (s3 == s1) {
                                            sq3++;
                                            if (c < c1) {
                                                pt_sq3[P[r1][co1]]++; pt_sq3[P[r1][co2]]++; pt_sq3[P[r1][co3]]++;
                                                pt_sq3[P[r2][co1]]++; pt_sq3[P[r2][co2]]++; pt_sq3[P[r2][co3]]++;
                                                pt_sq3[P[r3][co1]]++; pt_sq3[P[r3][co2]]++; pt_sq3[P[r3][co3]]++;
                                            }
                                        }
                                    }
                                }
                            }
                sq3_tot += sq3;
            }
        }
        uint64_t h = 0x9e3779b97f4a7c15ULL ^ (uint64_t)k;
        h = (h * 0xbf58476d1ce4e5b9ULL) ^ (uint64_t)(ic_tot * 100003 + sq3_tot);
        int tmp[8]; int nt = 0;
        for (int j = 0; j < k; j++) if (j != c) tmp[nt++] = pair_ic[j];
        for (int i = 0; i < nt; i++)
            for (int j = i + 1; j < nt; j++)
                if (tmp[j] < tmp[i]) { int x = tmp[i]; tmp[i] = tmp[j]; tmp[j] = x; }
        for (int i = 0; i < nt; i++) h = (h * 1315423911ULL) ^ (uint64_t)(tmp[i] + 17);
        for (int i = 0; i < 9; i++)
            for (int j = i + 1; j < 9; j++)
                if (line_ic[j] < line_ic[i]) { int x = line_ic[i]; line_ic[i] = line_ic[j]; line_ic[j] = x; }
        for (int i = 0; i < 9; i++) h = (h * 0x94d049bb133111ebULL) ^ (uint64_t)(line_ic[i] + 3);
        net->cls_sig[c] = h;
    }
    for (int p = 0; p < 81; p++) {
        net->pt_sig[p] = ((uint64_t)pt_ic[p] << 32) | (uint64_t)pt_sq3[p];
    }
}

typedef struct {
    int pmap[81];
    int cls_map[8];
    int lmap[8][9];
} NetIso;

typedef struct {
    const Net *X;
    const Net *Y;
    int k;
    int pmap[81];
    int pt_used[81];
    int cls_map[8];
    int cls_used[8];
    int lmap[8][9];
    int line_used[8][9];
    int pq[81], pq_h, pq_t;
    int lq_c[72], lq_s[72], lq_h, lq_t;
} NetIsoState;

static int net_iso_assign_cls(NetIsoState *st, int cx, int cy) {
    if (st->cls_map[cx] != -1) return st->cls_map[cx] == cy;
    if (st->cls_used[cy]) return 0;
    if (st->X->cls_sig[cx] != st->Y->cls_sig[cy]) return 0;
    st->cls_map[cx] = cy;
    st->cls_used[cy] = 1;
    for (int p = 0; p < 81; p++) {
        if (st->pmap[p] != -1) {
            int q = st->pmap[p];
            int sx = st->X->oa[p][cx];
            int sy = st->Y->oa[q][cy];
            if (st->lmap[cx][sx] != -1) {
                if (st->lmap[cx][sx] != sy) return 0;
            } else {
                if (st->line_used[cx][sy]) return 0;
                st->lmap[cx][sx] = sy;
                st->line_used[cx][sy] = 1;
                st->lq_c[st->lq_t] = cx;
                st->lq_s[st->lq_t] = sx;
                st->lq_t++;
            }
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
            for (int c = 0; c < k; c++) {
                int cy = st->cls_map[c];
                if (cy == -1) continue;
                int sx = st->X->oa[p][c];
                int sy = st->Y->oa[q][cy];
                if (st->lmap[c][sx] != -1) {
                    if (st->lmap[c][sx] != sy) return 0;
                } else {
                    if (st->line_used[c][sy]) return 0;
                    st->lmap[c][sx] = sy;
                    st->line_used[c][sy] = 1;
                    st->lq_c[st->lq_t] = c;
                    st->lq_s[st->lq_t] = sx;
                    st->lq_t++;
                }
            }
            for (int i = 0; i < st->pq_h - 1; i++) {
                int p2 = st->pq[i];
                int q2 = st->pmap[p2];
                int cx = st->X->col_of[p][p2];
                int cy = st->Y->col_of[q][q2];
                if ((cx == -1) != (cy == -1)) return 0;
                if (cx >= 0) {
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
            for (int i = 0; i < st->lq_h - 1; i++) {
                int cx2 = st->lq_c[i];
                if (cx2 == cx) continue;
                int sx2 = st->lq_s[i];
                int cy2 = st->cls_map[cx2];
                int sy2 = st->lmap[cx2][sx2];
                int px = st->X->meet[cx][sx][cx2][sx2];
                int qy = st->Y->meet[cy][sy][cy2][sy2];
                if (!net_iso_assign_pt(st, px, qy)) return 0;
            }
        }
    }
    return 1;
}

static void net_iso_search(NetIsoState *st, int stop_at_first, uint64_t *count,
                           NetIso **out_list, int *out_cap, int store) {
    if (stop_at_first && *count > 0) return;
    if (!net_iso_close(st)) return;

    int k = st->k;
    int all_p = (st->pq_t == 81);
    int all_c = 1;
    for (int c = 0; c < k; c++) if (st->cls_map[c] == -1) { all_c = 0; break; }
    if (all_p && all_c) {
        if (store) {
            if ((int)(*count) == *out_cap) {
                *out_cap = *out_cap ? (*out_cap) * 2 : 64;
                *out_list = (NetIso *)realloc(*out_list, (size_t)(*out_cap) * sizeof(NetIso));
            }
            NetIso *iso = &(*out_list)[*count];
            memcpy(iso->pmap, st->pmap, sizeof(iso->pmap));
            memcpy(iso->cls_map, st->cls_map, sizeof(iso->cls_map));
            memcpy(iso->lmap, st->lmap, sizeof(iso->lmap));
        }
        (*count)++;
        return;
    }

    int best_p = -1, best_cy = -1, best_sy = -1, best_avail = 100;
    for (int c = 0; c < k; c++) {
        int cy = st->cls_map[c];
        if (cy == -1) continue;
        for (int s = 0; s < 9; s++) {
            int sy = st->lmap[c][s];
            if (sy == -1) continue;
            int avail = 0;
            for (int i = 0; i < 9; i++)
                if (!st->pt_used[st->Y->line_pts[cy][sy][i]]) avail++;
            int p_cand = -1;
            for (int i = 0; i < 9; i++) {
                int p = st->X->line_pts[c][s][i];
                if (st->pmap[p] == -1) { p_cand = p; break; }
            }
            if (p_cand != -1 && avail < best_avail) {
                best_avail = avail;
                best_p = p_cand;
                best_cy = cy;
                best_sy = sy;
                if (avail == 1) goto do_pt_on_line;
            }
        }
    }
    if (best_p != -1) goto do_pt_on_line;

    if (st->pq_t >= 1) {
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
                            net_iso_search(&nxt, stop_at_first, count, out_list, out_cap, store);
                            if (stop_at_first && *count > 0) return;
                        }
                    }
                }
                return;
            }
        }
    }
    for (int cx = 0; cx < k; cx++) {
        if (st->cls_map[cx] == -1) {
            for (int cy = 0; cy < k; cy++) {
                if (st->cls_used[cy]) continue;
                if (st->X->cls_sig[cx] != st->Y->cls_sig[cy]) continue;
                NetIsoState nxt = *st;
                if (net_iso_assign_cls(&nxt, cx, cy)) {
                    net_iso_search(&nxt, stop_at_first, count, out_list, out_cap, store);
                    if (stop_at_first && *count > 0) return;
                }
            }
            return;
        }
    }
    for (int p = 0; p < 81; p++) {
        if (st->pmap[p] == -1) {
            for (int q = 0; q < 81; q++) {
                if (st->pt_used[q]) continue;
                if (st->X->pt_sig[p] != st->Y->pt_sig[q]) continue;
                NetIsoState nxt = *st;
                if (net_iso_assign_pt(&nxt, p, q)) {
                    net_iso_search(&nxt, stop_at_first, count, out_list, out_cap, store);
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
            net_iso_search(&nxt, stop_at_first, count, out_list, out_cap, store);
            if (stop_at_first && *count > 0) return;
        }
    }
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

static uint64_t net_all_isos(const Net *X, const Net *Y, int stop_at_first,
                             NetIso **out_list, int *out_cap, int store) {
    if (!net_sig_match(X, Y)) return 0;
    NetIsoState st;
    memset(&st, 0, sizeof(st));
    st.X = X; st.Y = Y; st.k = X->k;
    for (int i = 0; i < 81; i++) st.pmap[i] = -1;
    for (int i = 0; i < 8; i++) st.cls_map[i] = -1;
    for (int i = 0; i < 8; i++)
        for (int j = 0; j < 9; j++)
            st.lmap[i][j] = -1;
    uint64_t count = 0;
    net_iso_search(&st, stop_at_first, &count, out_list, out_cap, store);
    return count;
}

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

/* ---------- Exact Maximality Test via Transversals + DLX ---------- */
typedef struct {
    int n_rows, n_cols, row_len;
    int *row_cols;
    int *col_size, *col_left, *col_right;
    int *n_row, *n_up, *n_down;
    int found;
} SimpleDLX;

static void sdlx_cover(SimpleDLX *d, int c) {
    d->col_right[d->col_left[c]] = d->col_right[c];
    d->col_left[d->col_right[c]] = d->col_left[c];
    for (int i = d->n_down[c]; i != c; i = d->n_down[i]) {
        int r = d->n_row[i];
        int *rc = d->row_cols + (size_t)r * d->row_len;
        size_t base = (size_t)(d->n_cols + 1) + (size_t)r * d->row_len;
        for (int j = 0; j < d->row_len; j++) {
            int cc = rc[j];
            if (cc == c) continue;
            int nd = (int)(base + j);
            d->n_down[d->n_up[nd]] = d->n_down[nd];
            d->n_up[d->n_down[nd]] = d->n_up[nd];
            d->col_size[cc]--;
        }
    }
}

static void sdlx_uncover(SimpleDLX *d, int c) {
    for (int i = d->n_up[c]; i != c; i = d->n_up[i]) {
        int r = d->n_row[i];
        int *rc = d->row_cols + (size_t)r * d->row_len;
        size_t base = (size_t)(d->n_cols + 1) + (size_t)r * d->row_len;
        for (int j = d->row_len - 1; j >= 0; j--) {
            int cc = rc[j];
            if (cc == c) continue;
            int nd = (int)(base + j);
            d->col_size[cc]++;
            d->n_down[d->n_up[nd]] = nd;
            d->n_up[d->n_down[nd]] = nd;
        }
    }
    d->col_right[d->col_left[c]] = c;
    d->col_left[d->col_right[c]] = c;
}

static void sdlx_search(SimpleDLX *d) {
    if (d->found) return;
    int h = d->n_cols;
    if (d->col_right[h] == h) { d->found = 1; return; }
    int best_c = -1, best_sz = 1 << 30;
    for (int c = d->col_right[h]; c != h; c = d->col_right[c]) {
        int sz = d->col_size[c];
        if (sz == 0) return;
        if (sz < best_sz) { best_sz = sz; best_c = c; if (sz == 1) break; }
    }
    sdlx_cover(d, best_c);
    for (int i = d->n_down[best_c]; i != best_c; i = d->n_down[i]) {
        int r = d->n_row[i];
        int *rc = d->row_cols + (size_t)r * d->row_len;
        for (int j = 0; j < d->row_len; j++)
            if (rc[j] != best_c) sdlx_cover(d, rc[j]);
        sdlx_search(d);
        for (int j = d->row_len - 1; j >= 0; j--)
            if (rc[j] != best_c) sdlx_uncover(d, rc[j]);
        if (d->found) break;
    }
    sdlx_uncover(d, best_c);
}

static int net_is_extendable(const Net *net, int *out_trans) {
    int k = net->k;
    int t_cap = 256, t_cnt = 0;
    int (*trans)[9] = malloc((size_t)t_cap * sizeof(*trans));
    int cur[9];
    uint16_t used[8] = {0};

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
            int p = net->meet[0][r][1][c];
            int ok = 1;
            for (int j = 1; j < k; j++)
                if (used[j] & (1u << net->oa[p][j])) { ok = 0; break; }
            if (!ok) continue;
            for (int j = 1; j < k; j++) used[j] |= (1u << net->oa[p][j]);
            cur[r] = p;
            tdfs(r + 1);
            for (int j = 1; j < k; j++) used[j] &= ~(1u << net->oa[p][j]);
        }
    }
    tdfs(0);
    *out_trans = t_cnt;
    if (t_cnt < 9) { free(trans); return 0; }

    /* Check if any column has 0 transversals */
    int pcnt[81] = {0};
    for (int i = 0; i < t_cnt; i++)
        for (int r = 0; r < 9; r++) pcnt[trans[i][r]]++;
    for (int p = 0; p < 81; p++) if (pcnt[p] == 0) { free(trans); return 0; }

    int n_cols = 81;
    int *row_cols = malloc((size_t)t_cnt * 9 * sizeof(int));
    for (int i = 0; i < t_cnt; i++)
        for (int r = 0; r < 9; r++) row_cols[i * 9 + r] = trans[i][r];

    SimpleDLX d;
    memset(&d, 0, sizeof(d));
    d.n_rows = t_cnt; d.n_cols = n_cols; d.row_len = 9; d.row_cols = row_cols;
    d.col_size = calloc((size_t)(n_cols + 1), sizeof(int));
    d.col_left = malloc((size_t)(n_cols + 1) * sizeof(int));
    d.col_right = malloc((size_t)(n_cols + 1) * sizeof(int));
    for (int c = 0; c <= n_cols; c++) {
        d.col_left[c] = (c == 0) ? n_cols : c - 1;
        d.col_right[c] = (c == n_cols) ? 0 : c + 1;
    }
    size_t nn = (size_t)(n_cols + 1) + (size_t)t_cnt * 9;
    d.n_row = malloc(nn * sizeof(int));
    d.n_up = malloc(nn * sizeof(int));
    d.n_down = malloc(nn * sizeof(int));
    for (int c = 0; c <= n_cols; c++) { d.n_row[c] = -1; d.n_up[c] = c; d.n_down[c] = c; }
    size_t id = (size_t)(n_cols + 1);
    for (int r = 0; r < t_cnt; r++) {
        for (int j = 0; j < 9; j++) {
            int c = row_cols[r * 9 + j];
            int u = d.n_up[c];
            d.n_row[id] = r; d.n_up[id] = u; d.n_down[id] = c;
            d.n_down[u] = (int)id; d.n_up[c] = (int)id;
            d.col_size[c]++;
            id++;
        }
    }
    sdlx_search(&d);
    int found = d.found;
    free(d.col_size); free(d.col_left); free(d.col_right);
    free(d.n_row); free(d.n_up); free(d.n_down);
    free(row_cols); free(trans);
    return found;
}

typedef struct {
    char label[64];
    char src[32];
    int aut_plane;
    int orb_len;
    int k;
    uint8_t words[81 * 6];
    Net net;
    uint64_t aut_order;
} NetEntry;

static NetEntry *load_nets(const char *path, int *out_n) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(1); }
    int n;
    assert(fscanf(f, "%d", &n) == 1);
    NetEntry *arr = calloc((size_t)n, sizeof(NetEntry));
    for (int i = 0; i < n; i++) {
        char tag[16];
        int N, k;
        assert(fscanf(f, "%15s %63s %31s %d %d %d %d",
                      tag, arr[i].label, arr[i].src, &arr[i].aut_plane,
                      &arr[i].orb_len, &N, &k) == 7);
        assert(strcmp(tag, "NET") == 0 && N == 81 && k == KNET);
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

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "Usage: %s nets_m4_cands.txt nets_m4_emb.txt nets_m4_96.txt\n", argv[0]);
        return 1;
    }
    double t0 = now_sec();
    int nc = 0, ne = 0;
    NetEntry *cands = load_nets(argv[1], &nc);
    NetEntry *embs = load_nets(argv[2], &ne);
    printf("=== nets4_check.c ===\n");
    printf("Geladen: %d Kandidaten (392 nicht-max + 22 EW), %d einbettbare Bahnen\n", nc, ne);

    /* Dedupliziere 392 nicht-maximale, dann fuege 22 EW hinzu */
    int reps[256], n_reps = 0, n_nonmax = 0, n_ew = 0;
    int ew_dupes = 0;
    for (int i = 0; i < nc; i++) {
        int is_ew = (strcmp(cands[i].src, "EW4max") == 0);
        cands[i].aut_order = 0;
        /* Erst Signaturen vergleichen gegen bisherige Vertreter */
        int found = -1;
        for (int j = 0; j < n_reps; j++) {
            int ri = reps[j];
            if (!net_sig_match(&cands[i].net, &cands[ri].net)) continue;
            NetIso *list = NULL; int cap = 0;
            uint64_t hit = net_all_isos(&cands[i].net, &cands[ri].net, 1, &list, &cap, 1);
            if (hit > 0) {
                assert(verify_net_iso(&cands[i].net, &cands[ri].net, &list[0]));
                found = j;
                free(list);
                break;
            }
            free(list);
        }
        if (found == -1) {
            cands[i].aut_order = net_all_isos(&cands[i].net, &cands[i].net, 0, NULL, NULL, 0);
            reps[n_reps++] = i;
            if (is_ew) n_ew++;
            else n_nonmax++;
        } else {
            if (is_ew) {
                printf("  [WARNUNG] EW DUPLIKAT: %s ~= %s\n", cands[i].label, cands[reps[found]].label);
                ew_dupes++;
            }
        }
    }
    printf("Spezies gesamt: %d = %d nicht-maximal + %d EW-maximal (EW-Duplikate: %d)\n",
           n_reps, n_nonmax, n_ew, ew_dupes);
    assert(n_nonmax == 74 && n_ew == 22 && n_reps == 96 && ew_dupes == 0);

    /* Zusaetzliche Gegenprobe: alle C(96,2) = 4560 Paare explizit auf Nicht-Isomorphie pruefen */
    int pair_checked = 0, pair_dupes = 0;
    for (int i = 0; i < n_reps; i++) {
        for (int j = i + 1; j < n_reps; j++) {
            pair_checked++;
            if (cands[reps[i]].aut_order != cands[reps[j]].aut_order) continue;
            uint64_t hit = net_all_isos(&cands[reps[i]].net, &cands[reps[j]].net, 1, NULL, NULL, 0);
            if (hit > 0) {
                printf("  [FEHLER] Paar %d (%s) ~= %d (%s)!\n", i, cands[reps[i]].label, j, cands[reps[j]].label);
                pair_dupes++;
            }
        }
    }
    printf("Paarweise Gegenprobe: %d Paare, Duplikate: %d -> %d paarweise verschiedene Spezies.\n",
           pair_checked, pair_dupes, n_reps - pair_dupes);
    assert(pair_checked == 4560 && pair_dupes == 0);

    /* Pruefe die einbettbaren Bahnen aus den 4 Ebenen (erwartet genau 27 Spezies, alle in den 74 nicht-max!) */
    int emb_reps[64], n_emb = 0, emb_missing = 0, emb_in_ew = 0;
    for (int i = 0; i < ne; i++) {
        int seen = 0;
        for (int j = 0; j < n_emb; j++) {
            if (net_all_isos(&embs[i].net, &embs[emb_reps[j]].net, 1, NULL, NULL, 0) > 0) {
                seen = 1; break;
            }
        }
        if (seen) continue;
        emb_reps[n_emb++] = i;
        int match = -1;
        for (int j = 0; j < n_reps; j++) {
            if (net_all_isos(&embs[i].net, &cands[reps[j]].net, 1, NULL, NULL, 0) > 0) {
                match = j; break;
            }
        }
        if (match == -1) {
            printf("  [FEHLER] Einbettbare Spezies %s fehlt in den 96!\n", embs[i].label);
            emb_missing++;
        } else if (strcmp(cands[reps[match]].src, "EW4max") == 0) {
            printf("  [FEHLER] Einbettbare Spezies %s traf EW4max!\n", embs[i].label);
            emb_in_ew++;
        }
    }
    printf("Einbettbare 4-MOLS(9)-Spezies aus 4 Ebenen: %d (erwartet 27), fehlend=%d, in_EWmax=%d.\n",
           n_emb, emb_missing, emb_in_ew);
    assert(n_emb == 27 && emb_missing == 0 && emb_in_ew == 0);

    /* Maximalitaetstest fuer ALLE 22 EW-Mengen (exakte Transversalensuche + DLX) */
    printf("\n--- Maximalitaetstest der 22 EW-4-MOLS(9) ---\n");
    int ew_ext = 0, ew_checked = 0;
    for (int j = 0; j < n_reps; j++) {
        NetEntry *e = &cands[reps[j]];
        if (strcmp(e->src, "EW4max") != 0) continue;
        int tc = 0;
        int ext = net_is_extendable(&e->net, &tc);
        printf("  %-16s |Aut|=%5llu  trans=%5d  erweiterbar=%s\n",
               e->label, (unsigned long long)e->aut_order, tc, ext ? "JA!" : "nein");
        if (ext) ew_ext++;
        ew_checked++;
    }
    printf("Maximalitaet EW 4-MOLS(9): %d geprueft, %d erweiterbar (erwartet 0).\n", ew_checked, ew_ext);
    assert(ew_checked == 22 && ew_ext == 0);

    /* Positivkontrolle: alle 74 nicht-maximalen MUESSEN erweiterbar sein! (Pruefe 5 schnelle + alle 74?) */
    int nm_checked = 0, nm_not_ext = 0;
    for (int j = 0; j < n_reps; j++) {
        NetEntry *e = &cands[reps[j]];
        if (strcmp(e->src, "EW4max") == 0) continue;
        int tc = 0;
        int ext = net_is_extendable(&e->net, &tc);
        if (!ext) {
            printf("  [FEHLER] Nicht-maximale Spezies %s nicht erweiterbar (trans=%d)!\n", e->label, tc);
            nm_not_ext++;
        }
        nm_checked++;
    }
    printf("Positivkontrolle (74 nicht-maximale): %d geprueft, %d nicht erweiterbar (erwartet 0).\n",
           nm_checked, nm_not_ext);
    assert(nm_checked == 74 && nm_not_ext == 0);

    /* Sortierte |Aut|-Liste aller 96 Spezies */
    uint64_t ords[96];
    for (int j = 0; j < n_reps; j++) ords[j] = cands[reps[j]].aut_order;
    qsort(ords, 96, sizeof(uint64_t), cmp_u64);
    printf("\n|Aut(net)| sortiert (96 Spezies, absteigend):\n  [");
    for (int j = 95; j >= 0; j--) printf("%s%llu", j < 95 ? ", " : "", (unsigned long long)ords[j]);
    printf("]\n");

    /* Exportiere die 96 Vertreter */
    FILE *out = fopen(argv[3], "w");
    assert(out != NULL);
    fprintf(out, "%d\n", n_reps);
    for (int j = 0; j < n_reps; j++) {
        NetEntry *e = &cands[reps[j]];
        fprintf(out, "NET %s %s %llu %d 81 6\n",
                e->label, e->src, (unsigned long long)e->aut_order, j);
        for (int r = 0; r < 81; r++) {
            for (int c = 0; c < 6; c++) {
                fprintf(out, "%s%d", c ? " " : "", e->words[r * 6 + c]);
            }
            fputc('\n', out);
        }
    }
    fclose(out);
    printf("\nExportiert: %s (96 Spezies) in %.2f s.\n", argv[3], now_sec() - t0);
    free(cands);
    free(embs);
    return 0;
}
