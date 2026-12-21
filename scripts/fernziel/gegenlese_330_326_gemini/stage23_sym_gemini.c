/*
 * stage23_sym_gemini.c - Eigene parallele DLX-Suche fuer Stufe 2 -> 3 der
 * (11, 9^7, 5)_9-Kette (96 Spezies von 4-MOLS(9), OA(81; 2, 6, 9) -> (7, 9^3, 5)_9).
 *
 * Merkmale:
 *   - 100% eigener Code, OHNE Opus-Code, OHNE nauty/Traces.
 *   - Exakte Berechnung von G = Aut(X) und Wurzel-Symmetriereduktion (Ebene 1 und
 *     optional Ebene 2) unter G = Aut(X) mit strengem Bahn-Gewicht w = |O_1| * |O_2|.
 *   - Kompakter DLX-Kern (8-Byte-Knoten {up, down}, int32 col_size, Early-Abort
 *     in dlx_cover sobald eine Spalte auf Groesse 0 faellt).
 *   - Parallelisierung ueber ALLE Arbeitspakete (Spezies, r_i[, r_j]) via pthreads,
 *     sodass selbst desarg/-6 auf allen 4 Kernen gleichzeitig laeuft.
 *   - Unterstuetzt --nosym (Gegenprobe ohne Symmetrie auf einer Teilmenge),
 *     --lvl1 (nur Wurzel-Symmetrie Ebene 1), --lvl2 (Ebene 1 + 2, Standard),
 *     --species <list> (Filter nach Indizes oder Labels), --bench (Kurzlauf),
 *     sowie saubere Ausgabe aller gefundenen Vereinigungen in eine Textdatei.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <assert.h>
#include <pthread.h>

#define Q 9
#define KNET 6
#define NSUB 20        /* C(6, 3) */
#define MISS_SUB 648   /* 9^3 - 81 */
#define NCOLS (NSUB * MISS_SUB) /* 12960 */

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

/* (cmp_u64 removed - unused) */

/* ---------- Triple subset table ---------- */
static int SUB_COLS[NSUB][3];

static void init_subs(void) {
    int s = 0;
    for (int a = 0; a < KNET; a++)
        for (int b = a + 1; b < KNET; b++)
            for (int c = b + 1; c < KNET; c++) {
                SUB_COLS[s][0] = a;
                SUB_COLS[s][1] = b;
                SUB_COLS[s][2] = c;
                s++;
            }
    assert(s == NSUB);
}

/* ---------- Exact Net + Aut(X) (same verified engine as nets4_check.c) ---------- */
typedef struct {
    int k;
    uint8_t oa[81][8];
    int8_t col_of[81][81];
    int8_t line_pts[8][9][9];
    int8_t meet[8][9][8][9];
    uint64_t pt_sig[81];
    uint64_t cls_sig[8];
} Net;

typedef struct {
    uint8_t cls_map[KNET];
    uint8_t lmap[KNET][Q];
} CompactIso;

typedef struct {
    int pmap[81];
    int cls_map[8];
    int lmap[8][9];
} NetIso;

static void net_init(Net *net, const uint8_t *words) {
    memset(net, 0, sizeof(*net));
    net->k = KNET;
    int cnt[8][9] = {{0}};
    for (int p = 0; p < 81; p++) {
        for (int c = 0; c < KNET; c++) {
            uint8_t s = words[p * KNET + c];
            net->oa[p][c] = s;
            net->line_pts[c][s][cnt[c][s]++] = (int8_t)p;
        }
    }
    for (int c = 0; c < KNET; c++)
        for (int s = 0; s < 9; s++)
            assert(cnt[c][s] == 9);
    for (int u = 0; u < 81; u++) {
        net->col_of[u][u] = -2;
        for (int v = u + 1; v < 81; v++) {
            int found = -1;
            for (int c = 0; c < KNET; c++) {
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
        for (int c1 = 0; c1 < KNET; c1++) {
            int s1 = net->oa[p][c1];
            for (int c2 = 0; c2 < KNET; c2++) {
                if (c1 == c2) continue;
                int s2 = net->oa[p][c2];
                net->meet[c1][s1][c2][s2] = (int8_t)p;
            }
        }
    }

    int pt_ic[81] = {0};
    for (int c = 0; c < KNET; c++) {
        int ic_tot = 0, pair_ic[8] = {0}, line_ic[9] = {0};
        for (int c1 = 0; c1 < KNET; c1++) {
            if (c1 == c) continue;
            for (int c2 = c1 + 1; c2 < KNET; c2++) {
                if (c2 == c) continue;
                uint8_t L[9][9]; int P[9][9];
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
                                        pt_ic[P[r1][co1]]++; pt_ic[P[r1][co2]]++;
                                        pt_ic[P[r2][co1]]++; pt_ic[P[r2][co2]]++;
                                    }
                                }
                ic_tot += ic;
                pair_ic[c1] += ic;
                pair_ic[c2] += ic;
            }
        }
        uint64_t h = 0x9e3779b97f4a7c15ULL ^ (uint64_t)ic_tot;
        int tmp[8]; int nt = 0;
        for (int j = 0; j < KNET; j++) if (j != c) tmp[nt++] = pair_ic[j];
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
    for (int p = 0; p < 81; p++) net->pt_sig[p] = (uint64_t)pt_ic[p];
}

typedef struct {
    const Net *X;
    int pmap[81], pt_used[81];
    int cls_map[8], cls_used[8];
    int lmap[8][9], line_used[8][9];
    int pq[81], pq_h, pq_t;
    int lq_c[72], lq_s[72], lq_h, lq_t;
} AutState;

static int aut_assign_cls(AutState *st, int cx, int cy) {
    if (st->cls_map[cx] != -1) return st->cls_map[cx] == cy;
    if (st->cls_used[cy] || st->X->cls_sig[cx] != st->X->cls_sig[cy]) return 0;
    st->cls_map[cx] = cy; st->cls_used[cy] = 1;
    for (int p = 0; p < 81; p++) {
        if (st->pmap[p] != -1) {
            int q = st->pmap[p];
            int sx = st->X->oa[p][cx], sy = st->X->oa[q][cy];
            if (st->lmap[cx][sx] != -1) { if (st->lmap[cx][sx] != sy) return 0; }
            else {
                if (st->line_used[cx][sy]) return 0;
                st->lmap[cx][sx] = sy; st->line_used[cx][sy] = 1;
                st->lq_c[st->lq_t] = cx; st->lq_s[st->lq_t] = sx; st->lq_t++;
            }
        }
    }
    return 1;
}

static int aut_assign_pt(AutState *st, int p, int q) {
    if (st->pmap[p] != -1) return st->pmap[p] == q;
    if (st->pt_used[q] || st->X->pt_sig[p] != st->X->pt_sig[q]) return 0;
    st->pmap[p] = q; st->pt_used[q] = 1;
    st->pq[st->pq_t++] = p;
    return 1;
}

static int aut_close(AutState *st) {
    while (st->pq_h < st->pq_t || st->lq_h < st->lq_t) {
        while (st->pq_h < st->pq_t) {
            int p = st->pq[st->pq_h++], q = st->pmap[p];
            for (int c = 0; c < KNET; c++) {
                int cy = st->cls_map[c];
                if (cy == -1) continue;
                int sx = st->X->oa[p][c], sy = st->X->oa[q][cy];
                if (st->lmap[c][sx] != -1) { if (st->lmap[c][sx] != sy) return 0; }
                else {
                    if (st->line_used[c][sy]) return 0;
                    st->lmap[c][sx] = sy; st->line_used[c][sy] = 1;
                    st->lq_c[st->lq_t] = c; st->lq_s[st->lq_t] = sx; st->lq_t++;
                }
            }
            for (int i = 0; i < st->pq_h - 1; i++) {
                int p2 = st->pq[i], q2 = st->pmap[p2];
                int cx = st->X->col_of[p][p2], cy = st->X->col_of[q][q2];
                if ((cx == -1) != (cy == -1)) return 0;
                if (cx >= 0 && !aut_assign_cls(st, cx, cy)) return 0;
            }
        }
        while (st->lq_h < st->lq_t) {
            int cx = st->lq_c[st->lq_h], sx = st->lq_s[st->lq_h]; st->lq_h++;
            int cy = st->cls_map[cx], sy = st->lmap[cx][sx];
            for (int i = 0; i < st->lq_h - 1; i++) {
                int cx2 = st->lq_c[i]; if (cx2 == cx) continue;
                int sx2 = st->lq_s[i], cy2 = st->cls_map[cx2], sy2 = st->lmap[cx2][sx2];
                int px = st->X->meet[cx][sx][cx2][sx2];
                int qy = st->X->meet[cy][sy][cy2][sy2];
                if (!aut_assign_pt(st, px, qy)) return 0;
            }
        }
    }
    return 1;
}

static void aut_search(AutState *st, CompactIso **out, int *cnt, int *cap) {
    if (!aut_close(st)) return;
    int all_c = 1;
    for (int c = 0; c < KNET; c++) if (st->cls_map[c] == -1) { all_c = 0; break; }
    if (st->pq_t == 81 && all_c) {
        if (*cnt == *cap) {
            *cap = *cap ? (*cap) * 2 : 256;
            *out = realloc(*out, (size_t)(*cap) * sizeof(CompactIso));
        }
        CompactIso *ci = &(*out)[(*cnt)++];
        for (int c = 0; c < KNET; c++) {
            ci->cls_map[c] = (uint8_t)st->cls_map[c];
            for (int s = 0; s < Q; s++) ci->lmap[c][s] = (uint8_t)st->lmap[c][s];
        }
        return;
    }
    int best_p = -1, best_cy = -1, best_sy = -1, best_avail = 100;
    for (int c = 0; c < KNET; c++) {
        int cy = st->cls_map[c]; if (cy == -1) continue;
        for (int s = 0; s < 9; s++) {
            int sy = st->lmap[c][s]; if (sy == -1) continue;
            int avail = 0, p_cand = -1;
            for (int i = 0; i < 9; i++) {
                if (!st->pt_used[st->X->line_pts[cy][sy][i]]) avail++;
                int p = st->X->line_pts[c][s][i];
                if (p_cand == -1 && st->pmap[p] == -1) p_cand = p;
            }
            if (p_cand != -1 && avail < best_avail) {
                best_avail = avail; best_p = p_cand; best_cy = cy; best_sy = sy;
                if (avail == 1) goto do_pt;
            }
        }
    }
    if (best_p != -1) goto do_pt;
    if (st->pq_t >= 1) {
        int p0 = st->pq[0], q0 = st->pmap[p0];
        int cx = -1;
        for (int c = 0; c < KNET; c++) if (st->cls_map[c] == -1) { cx = c; break; }
        if (cx != -1) {
            int sx = st->X->oa[p0][cx], p1 = -1;
            for (int i = 0; i < 9; i++) {
                int cand = st->X->line_pts[cx][sx][i];
                if (cand != p0 && st->pmap[cand] == -1) { p1 = cand; break; }
            }
            if (p1 != -1) {
                for (int cy = 0; cy < KNET; cy++) {
                    if (st->cls_used[cy] || st->X->cls_sig[cx] != st->X->cls_sig[cy]) continue;
                    int sy = st->X->oa[q0][cy];
                    for (int i = 0; i < 9; i++) {
                        int q1 = st->X->line_pts[cy][sy][i];
                        if (q1 == q0 || st->pt_used[q1] || st->X->pt_sig[p1] != st->X->pt_sig[q1]) continue;
                        AutState nxt = *st;
                        if (aut_assign_pt(&nxt, p1, q1)) aut_search(&nxt, out, cnt, cap);
                    }
                }
                return;
            }
        }
    }
    for (int cx = 0; cx < KNET; cx++) {
        if (st->cls_map[cx] == -1) {
            for (int cy = 0; cy < KNET; cy++) {
                if (st->cls_used[cy] || st->X->cls_sig[cx] != st->X->cls_sig[cy]) continue;
                AutState nxt = *st;
                if (aut_assign_cls(&nxt, cx, cy)) aut_search(&nxt, out, cnt, cap);
            }
            return;
        }
    }
    for (int p = 0; p < 81; p++) {
        if (st->pmap[p] == -1) {
            for (int q = 0; q < 81; q++) {
                if (st->pt_used[q] || st->X->pt_sig[p] != st->X->pt_sig[q]) continue;
                AutState nxt = *st;
                if (aut_assign_pt(&nxt, p, q)) aut_search(&nxt, out, cnt, cap);
            }
            return;
        }
    }
    return;
do_pt:
    for (int i = 0; i < 9; i++) {
        int q = st->X->line_pts[best_cy][best_sy][i];
        if (st->pt_used[q] || st->X->pt_sig[best_p] != st->X->pt_sig[q]) continue;
        AutState nxt = *st;
        if (aut_assign_pt(&nxt, best_p, q)) aut_search(&nxt, out, cnt, cap);
    }
}

static CompactIso *compute_aut(const Net *X, int *out_n) {
    AutState st;
    memset(&st, 0, sizeof(st));
    st.X = X;
    for (int i = 0; i < 81; i++) st.pmap[i] = -1;
    for (int i = 0; i < 8; i++) st.cls_map[i] = -1;
    for (int i = 0; i < 8; i++) for (int j = 0; j < 9; j++) st.lmap[i][j] = -1;
    CompactIso *list = NULL;
    int cnt = 0, cap = 0;
    aut_search(&st, &list, &cnt, &cap);
    *out_n = cnt;
    return list;
}

static inline uint32_t pack_word6(const uint8_t *w) {
    uint32_t x = 0;
    for (int j = 0; j < KNET; j++) x = x * Q + w[j];
    return x;
}

static inline uint32_t apply_iso_word(const CompactIso *g, const uint8_t *w, uint8_t *out) {
    for (int c = 0; c < KNET; c++) out[g->cls_map[c]] = g->lmap[c][w[c]];
    return pack_word6(out);
}

/* ---------- Species data ---------- */
typedef struct {
    int idx;
    char label[64];
    char src[32];
    uint64_t aut_expected;
    uint8_t words[81 * KNET];
    Net net;
    /* Precomputed candidates & EC matrix */
    int n_cands;
    uint8_t *cands;          /* n_cands * KNET */
    int32_t *cand_of_idx;    /* 531441 -> row id or -1 */
    int32_t *row_cols;       /* n_cands * NSUB */
    int32_t col_to_sub[NCOLS];
    int32_t col_to_trip[NCOLS][3];
    int32_t col_trip_map[NSUB][729]; /* (sub, triple_idx) -> col_id or -1 */
    int zero_cols;
    /* Aut group */
    int aut_n;
    CompactIso *aut;
} Species;

static void species_build_cands_and_ec(Species *sp) {
    uint8_t seen[NSUB][729];
    memset(seen, 0, sizeof(seen));
    for (int w = 0; w < 81; w++) {
        const uint8_t *cw = sp->words + w * KNET;
        for (int s = 0; s < NSUB; s++) {
            int t = cw[SUB_COLS[s][0]] * 81 + cw[SUB_COLS[s][1]] * 9 + cw[SUB_COLS[s][2]];
            seen[s][t] = 1;
        }
    }
    int cap = 24000, n = 0;
    uint8_t *cands = malloc((size_t)cap * KNET);
    int32_t *cand_of_idx = malloc(531441 * sizeof(int32_t));
    for (int i = 0; i < 531441; i++) cand_of_idx[i] = -1;

    uint8_t w[KNET];
    int idx = 0;
    for (w[0] = 0; w[0] < Q; w[0]++)
    for (w[1] = 0; w[1] < Q; w[1]++)
    for (w[2] = 0; w[2] < Q; w[2]++) {
        if (seen[0][w[0]*81 + w[1]*9 + w[2]]) { idx += 729; continue; }
        for (w[3] = 0; w[3] < Q; w[3]++) {
            if (seen[1][w[0]*81 + w[1]*9 + w[3]] ||
                seen[4][w[0]*81 + w[2]*9 + w[3]] ||
                seen[10][w[1]*81 + w[2]*9 + w[3]]) { idx += 81; continue; }
            for (w[4] = 0; w[4] < Q; w[4]++) {
                if (seen[2][w[0]*81 + w[1]*9 + w[4]] ||
                    seen[5][w[0]*81 + w[2]*9 + w[4]] ||
                    seen[7][w[0]*81 + w[3]*9 + w[4]] ||
                    seen[11][w[1]*81 + w[2]*9 + w[4]] ||
                    seen[13][w[1]*81 + w[3]*9 + w[4]] ||
                    seen[16][w[2]*81 + w[3]*9 + w[4]]) { idx += 9; continue; }
                for (w[5] = 0; w[5] < Q; w[5]++) {
                    int ok = 1;
                    for (int s = 0; s < NSUB; s++) {
                        int t = w[SUB_COLS[s][0]]*81 + w[SUB_COLS[s][1]]*9 + w[SUB_COLS[s][2]];
                        if (seen[s][t]) { ok = 0; break; }
                    }
                    if (ok) {
                        if (n == cap) { cap *= 2; cands = realloc(cands, (size_t)cap * KNET); }
                        memcpy(cands + (size_t)n * KNET, w, KNET);
                        cand_of_idx[idx] = n;
                        n++;
                    }
                    idx++;
                }
            }
        }
    }
    assert(idx == 531441);
    sp->n_cands = n;
    sp->cands = cands;
    sp->cand_of_idx = cand_of_idx;

    for (int s = 0; s < NSUB; s++) {
        int cur = 0;
        for (int t = 0; t < 729; t++) {
            if (seen[s][t]) {
                sp->col_trip_map[s][t] = -1;
            } else {
                int col = s * MISS_SUB + cur;
                sp->col_trip_map[s][t] = col;
                sp->col_to_sub[col] = s;
                sp->col_to_trip[col][0] = t / 81;
                sp->col_to_trip[col][1] = (t / 9) % 9;
                sp->col_to_trip[col][2] = t % 9;
                cur++;
            }
        }
        assert(cur == MISS_SUB);
    }

    sp->row_cols = malloc((size_t)n * NSUB * sizeof(int32_t));
    int cnt[NCOLS] = {0};
    for (int r = 0; r < n; r++) {
        const uint8_t *cw = cands + (size_t)r * KNET;
        for (int s = 0; s < NSUB; s++) {
            int t = cw[SUB_COLS[s][0]]*81 + cw[SUB_COLS[s][1]]*9 + cw[SUB_COLS[s][2]];
            int col = sp->col_trip_map[s][t];
            assert(col >= 0);
            sp->row_cols[(size_t)r * NSUB + s] = col;
            cnt[col]++;
        }
    }
    int zc = 0;
    for (int c = 0; c < NCOLS; c++) if (cnt[c] == 0) zc++;
    sp->zero_cols = zc;
}

static void species_free(Species *sp) {
    free(sp->cands);
    free(sp->cand_of_idx);
    free(sp->row_cols);
    free(sp->aut);
    sp->cands = NULL; sp->cand_of_idx = NULL; sp->row_cols = NULL; sp->aut = NULL;
}

/* ---------- Fast Compact Knuth DLX (8-byte {up, down} nodes, NO bucket thrashing!) ---------- */
typedef struct {
    int32_t up, down;
} DNode;

typedef struct {
    int n_rows;
    const int32_t *row_cols;
    DNode *nodes;              /* size NCOLS + n_rows * NSUB */
    int32_t *n_row;            /* size NCOLS + n_rows * NSUB */
    int32_t col_size[NCOLS];
    uint8_t col_active[NCOLS];
    int32_t c_left[NCOLS + 1]; /* header is index NCOLS */
    int32_t c_right[NCOLS + 1];
    int32_t zero_cnt;
    int32_t one_stack[NCOLS * 2]; /* candidate forced columns (lazy verified!) */
    int32_t one_top;
    /* Search state */
    int32_t row_stack[MISS_SUB + 8];
    int depth;
    int covered_cols;
    uint64_t nodes_visited;
    /* Solutions */
    int n_sols;
    int sol_cap;
    int32_t **sols;
} FastDLX;

static void fdlx_init(FastDLX *d, int n_rows, const int32_t *row_cols) {
    memset(d, 0, sizeof(*d));
    d->n_rows = n_rows;
    d->row_cols = row_cols;
    size_t nn = (size_t)NCOLS + (size_t)n_rows * NSUB;
    d->nodes = malloc(nn * sizeof(DNode));
    d->n_row = malloc(nn * sizeof(int32_t));
    for (int c = 0; c < NCOLS; c++) {
        d->nodes[c].up = c;
        d->nodes[c].down = c;
        d->n_row[c] = -1;
        d->col_size[c] = 0;
        d->col_active[c] = 1;
        d->c_left[c] = (c == 0) ? NCOLS : c - 1;
        d->c_right[c] = c + 1;
    }
    d->c_left[NCOLS] = NCOLS - 1;
    d->c_right[NCOLS] = 0;
    size_t id = NCOLS;
    for (int r = 0; r < n_rows; r++) {
        const int32_t *rc = row_cols + (size_t)r * NSUB;
        for (int j = 0; j < NSUB; j++) {
            int c = rc[j];
            int u = d->nodes[c].up;
            d->nodes[id].up = u;
            d->nodes[id].down = c;
            d->nodes[u].down = (int32_t)id;
            d->nodes[c].up = (int32_t)id;
            d->n_row[id] = r;
            d->col_size[c]++;
            id++;
        }
    }
    for (int c = 0; c < NCOLS; c++) {
        if (d->col_size[c] == 0) d->zero_cnt++;
        else if (d->col_size[c] == 1 && d->one_top < NCOLS * 2) d->one_stack[d->one_top++] = c;
    }
}

static void fdlx_free(FastDLX *d) {
    free(d->nodes);
    free(d->n_row);
    for (int i = 0; i < d->n_sols; i++) free(d->sols[i]);
    free(d->sols);
}

static inline void fdlx_cover(FastDLX *d, int32_t c) {
    d->col_active[c] = 0;
    if (d->col_size[c] == 0) d->zero_cnt--;
    d->c_right[d->c_left[c]] = d->c_right[c];
    d->c_left[d->c_right[c]] = d->c_left[c];
    DNode *nd_arr = d->nodes;
    int32_t *csz = d->col_size;
    const int32_t *rc_all = d->row_cols;
    for (int32_t i = nd_arr[c].down; i != c; i = nd_arr[i].down) {
        int32_t r = d->n_row[i];
        const int32_t *rc = rc_all + (size_t)r * NSUB;
        int32_t base = NCOLS + r * NSUB;
        for (int j = 0; j < NSUB; j++) {
            int32_t cc = rc[j];
            if (cc == c) continue;
            int32_t nd = base + j;
            int32_t u = nd_arr[nd].up, dn = nd_arr[nd].down;
            nd_arr[u].down = dn;
            nd_arr[dn].up = u;
            int sz = --csz[cc];
            if (sz == 0) d->zero_cnt++;
            else if (sz == 1 && d->one_top < NCOLS * 2) d->one_stack[d->one_top++] = cc;
        }
    }
}

static inline void fdlx_uncover(FastDLX *d, int32_t c) {
    DNode *nd_arr = d->nodes;
    int32_t *csz = d->col_size;
    const int32_t *rc_all = d->row_cols;
    for (int32_t i = nd_arr[c].up; i != c; i = nd_arr[i].up) {
        int32_t r = d->n_row[i];
        const int32_t *rc = rc_all + (size_t)r * NSUB;
        int32_t base = NCOLS + r * NSUB;
        for (int j = NSUB - 1; j >= 0; j--) {
            int32_t cc = rc[j];
            if (cc == c) continue;
            int32_t nd = base + j;
            int32_t u = nd_arr[nd].up, dn = nd_arr[nd].down;
            nd_arr[u].down = nd;
            nd_arr[dn].up = nd;
            if (csz[cc]++ == 0) d->zero_cnt--;
        }
    }
    if (csz[c] == 0) d->zero_cnt++;
    d->col_active[c] = 1;
    d->c_right[d->c_left[c]] = c;
    d->c_left[d->c_right[c]] = c;
}

static inline int fdlx_select_row(FastDLX *d, int32_t r, int32_t *undo_cols, int *undo_n) {
    d->row_stack[d->depth++] = r;
    const int32_t *rc = d->row_cols + (size_t)r * NSUB;
    for (int j = 0; j < NSUB; j++) {
        undo_cols[j] = rc[j];
        fdlx_cover(d, rc[j]);
    }
    *undo_n = NSUB;
    d->covered_cols += NSUB;
    return (d->zero_cnt == 0);
}

static inline void fdlx_unselect_row(FastDLX *d, const int32_t *undo_cols, int undo_n) {
    d->covered_cols -= undo_n;
    for (int j = undo_n - 1; j >= 0; j--) fdlx_uncover(d, undo_cols[j]);
    d->depth--;
}

static inline int32_t fdlx_choose_col(FastDLX *d) {
    /* First pop any valid size-1 forced column (O(1) on unit-prop chains!) */
    while (d->one_top > 0) {
        int32_t c = d->one_stack[d->one_top - 1];
        if (d->col_active[c] && d->col_size[c] == 1) return c;
        d->one_top--;
    }
    int32_t best_c = -1, best_sz = 1 << 30;
    for (int32_t c = d->c_right[NCOLS]; c != NCOLS; c = d->c_right[c]) {
        int32_t sz = d->col_size[c];
        if (sz < best_sz) {
            best_sz = sz;
            best_c = c;
            if (sz <= 2) break;
        }
    }
    return best_c;
}

static void fdlx_search(FastDLX *d) {
    d->nodes_visited++;
    if (d->covered_cols == NCOLS) {
        if (d->n_sols == d->sol_cap) {
            d->sol_cap = d->sol_cap ? d->sol_cap * 2 : 16;
            d->sols = realloc(d->sols, (size_t)d->sol_cap * sizeof(int32_t *));
        }
        int32_t *sol = malloc(MISS_SUB * sizeof(int32_t));
        memcpy(sol, d->row_stack, MISS_SUB * sizeof(int32_t));
        d->sols[d->n_sols++] = sol;
        return;
    }
    if (d->zero_cnt > 0) return;
    int32_t saved_one_top = d->one_top;
    int32_t c = fdlx_choose_col(d);
    if (c < 0) { d->one_top = saved_one_top; return; }

    fdlx_cover(d, c);
    d->covered_cols++;

    for (int32_t i = d->nodes[c].down; i != c; i = d->nodes[i].down) {
        int32_t r = d->n_row[i];
        int32_t sub_one = d->one_top;
        d->row_stack[d->depth++] = r;
        const int32_t *rc = d->row_cols + (size_t)r * NSUB;
        for (int j = 0; j < NSUB; j++) {
            int32_t cc = rc[j];
            if (cc != c) fdlx_cover(d, cc);
        }
        d->covered_cols += NSUB - 1;
        if (d->zero_cnt == 0) fdlx_search(d);
        d->covered_cols -= NSUB - 1;
        for (int j = NSUB - 1; j >= 0; j--) {
            int32_t cc = rc[j];
            if (cc != c) fdlx_uncover(d, cc);
        }
        d->depth--;
        d->one_top = sub_one;
    }

    d->covered_cols--;
    fdlx_uncover(d, c);
    d->one_top = saved_one_top;
}

/* ---------- Helper: Action of g in Aut(X) on a DLX column ---------- */
static inline int32_t apply_iso_col(const Species *sp, const CompactIso *g, int32_t col) {
    int s = sp->col_to_sub[col];
    const int *orig_c = SUB_COLS[s];
    const int32_t *orig_t = sp->col_to_trip[col];
    int nc[3], nt[3];
    for (int i = 0; i < 3; i++) {
        nc[i] = g->cls_map[orig_c[i]];
        nt[i] = g->lmap[orig_c[i]][orig_t[i]];
    }
    /* Sort (nc, nt) by nc ascending */
    for (int i = 0; i < 3; i++)
        for (int j = i + 1; j < 3; j++)
            if (nc[j] < nc[i]) {
                int x = nc[i]; nc[i] = nc[j]; nc[j] = x;
                x = nt[i]; nt[i] = nt[j]; nt[j] = x;
            }
    /* Find sub index for (nc[0], nc[1], nc[2]) */
    int ns = -1;
    for (int si = 0; si < NSUB; si++) {
        if (SUB_COLS[si][0] == nc[0] && SUB_COLS[si][1] == nc[1] && SUB_COLS[si][2] == nc[2]) {
            ns = si; break;
        }
    }
    assert(ns >= 0);
    int nti = nt[0] * 81 + nt[1] * 9 + nt[2];
    int ncol = sp->col_trip_map[ns][nti];
    assert(ncol >= 0);
    return ncol;
}

/* ---------- Work items for parallel execution ---------- */
typedef struct {
    int sp_idx;
    int r1;          /* -1 for nosym */
    int r2;          /* -1 for lvl1 or nosym */
    int c0;          /* root col */
    int c1;          /* level-2 col (or -1) */
    uint64_t weight; /* |O_1| * |O_2| */
} WorkItem;

typedef struct {
    int sp_idx;
    uint64_t weight;
    int32_t rows[MISS_SUB];
} FoundUnion;

typedef struct {
    Species *species;
    WorkItem *items;
    int n_items;
    int next_item;
    pthread_mutex_t mu;
    /* Per-species results */
    uint64_t sp_nodes[96];
    uint64_t sp_lx[96];
    int sp_raw_sols[96];
    int sp_done_items[96];
    int sp_tot_items[96];
    double sp_cpu[96];
    FoundUnion *unions;
    int n_unions;
    int union_cap;
    int items_done;
} Shared;

/* Collect rows covering column c (active rows in current DLX state) */
static int collect_col_rows(const FastDLX *d, int32_t c, int32_t *out) {
    int n = 0;
    for (int32_t i = d->nodes[c].down; i != c; i = d->nodes[i].down) out[n++] = d->n_row[i];
    return n;
}

/* Compute orbits of group G_idx[0..nG-1] on rows[0..nR-1] */
static int compute_row_orbits(const Species *sp, const int *G_idx, int nG,
                              const int32_t *rows, int nR,
                              int32_t *rep_out, uint64_t *len_out) {
    int *visited = calloc((size_t)nR, sizeof(int));
    int *pos_of = malloc((size_t)sp->n_cands * sizeof(int));
    for (int r = 0; r < sp->n_cands; r++) pos_of[r] = -1;
    for (int i = 0; i < nR; i++) pos_of[rows[i]] = i;

    int *queue = malloc((size_t)nR * sizeof(int));
    int n_orb = 0;
    uint8_t buf[KNET];
    for (int i = 0; i < nR; i++) {
        if (visited[i]) continue;
        visited[i] = 1;
        int qh = 0, qt = 0;
        queue[qt++] = i;
        while (qh < qt) {
            int cur = queue[qh++];
            const uint8_t *cw = sp->cands + (size_t)rows[cur] * KNET;
            for (int gi = 0; gi < nG; gi++) {
                uint32_t nidx = apply_iso_word(&sp->aut[G_idx[gi]], cw, buf);
                int nr = sp->cand_of_idx[nidx];
                assert(nr >= 0);
                int p = pos_of[nr];
                assert(p >= 0); /* G stabilizes the set of active rows! */
                if (!visited[p]) {
                    visited[p] = 1;
                    queue[qt++] = p;
                }
            }
        }
        rep_out[n_orb] = rows[i];
        len_out[n_orb] = (uint64_t)qt;
        n_orb++;
    }
    uint64_t sum = 0;
    for (int o = 0; o < n_orb; o++) sum += len_out[o];
    assert(sum == (uint64_t)nR);
    free(visited); free(pos_of); free(queue);
    return n_orb;
}

/* Build work items for one species under sym_level (0=nosym, 1=lvl1, 2=lvl2) */
static void build_work_for_species(Species *sp, int sym_level, int split_all, WorkItem **items, int *n_items, int *cap_items) {
    auto void push_item(WorkItem wi) {
        if (*n_items == *cap_items) {
            *cap_items = *cap_items ? (*cap_items) * 2 : 256;
            *items = realloc(*items, (size_t)(*cap_items) * sizeof(WorkItem));
        }
        (*items)[(*n_items)++] = wi;
    }

    if (sp->zero_cols > 0) return;

    if (sym_level == 0) {
        WorkItem wi = { sp->idx, -1, -1, -1, -1, 1 };
        push_item(wi);
        return;
    }

    FastDLX dlx;
    fdlx_init(&dlx, sp->n_cands, sp->row_cols);

    int min_sz = 1 << 30, best_c0 = -1;
    for (int32_t c = dlx.c_right[NCOLS]; c != NCOLS; c = dlx.c_right[c]) {
        if (dlx.col_size[c] < min_sz) { min_sz = dlx.col_size[c]; best_c0 = c; }
    }
    int best_orbs = 1 << 30;
    int best_sz = min_sz;

    int tested = 0;
    int *stab_buf = malloc((size_t)sp->aut_n * sizeof(int));
    int32_t rows_buf[512], rep_buf[512];
    uint64_t len_buf[512];

    for (int sz = min_sz; sz <= min_sz + 2 && tested < 60; sz++) {
        for (int32_t c = dlx.c_right[NCOLS]; c != NCOLS && tested < 60; c = dlx.c_right[c]) {
            if (dlx.col_size[c] != sz) continue;
            tested++;
            int nH = 0;
            for (int gi = 0; gi < sp->aut_n; gi++) {
                if (apply_iso_col(sp, &sp->aut[gi], c) == c) stab_buf[nH++] = gi;
            }
            if (nH <= 1) continue;
            int nR = collect_col_rows(&dlx, c, rows_buf);
            assert(nR == sz);
            int nO = compute_row_orbits(sp, stab_buf, nH, rows_buf, nR, rep_buf, len_buf);
            if (nO < best_orbs || (nO == best_orbs && sz < best_sz)) {
                best_orbs = nO;
                best_c0 = c;
                best_sz = sz;
            }
        }
    }
    /* Also check the first column of EACH triple subset s=0..19 with min size in that subset */
    for (int s = 0; s < NSUB; s++) {
        int c_min = -1, cs_min = 1 << 30;
        for (int k = 0; k < MISS_SUB; k++) {
            int c = s * MISS_SUB + k;
            if (dlx.col_size[c] < cs_min) { cs_min = dlx.col_size[c]; c_min = c; }
        }
        int nH = 0;
        for (int gi = 0; gi < sp->aut_n; gi++) {
            if (apply_iso_col(sp, &sp->aut[gi], c_min) == c_min) stab_buf[nH++] = gi;
        }
        if (nH <= 1) continue;
        if (cs_min > min_sz + 8) continue;
        int nR = collect_col_rows(&dlx, c_min, rows_buf);
        int nO = compute_row_orbits(sp, stab_buf, nH, rows_buf, nR, rep_buf, len_buf);
        if (nO < best_orbs || (nO == best_orbs && cs_min < best_sz)) {
            best_orbs = nO;
            best_c0 = c_min;
            best_sz = cs_min;
        }
    }

    int c0 = best_c0;
    int nH = 0;
    for (int gi = 0; gi < sp->aut_n; gi++) {
        if (apply_iso_col(sp, &sp->aut[gi], c0) == c0) stab_buf[nH++] = gi;
    }
    int nR0 = collect_col_rows(&dlx, c0, rows_buf);
    int nO0 = compute_row_orbits(sp, stab_buf, nH, rows_buf, nR0, rep_buf, len_buf);

    int32_t *reps1 = malloc((size_t)nO0 * sizeof(int32_t));
    uint64_t *lens1 = malloc((size_t)nO0 * sizeof(uint64_t));
    memcpy(reps1, rep_buf, (size_t)nO0 * sizeof(int32_t));
    memcpy(lens1, len_buf, (size_t)nO0 * sizeof(uint64_t));

    if (sym_level == 1 && !split_all) {
        for (int i = 0; i < nO0; i++) {
            WorkItem wi = { sp->idx, reps1[i], -1, c0, -1, lens1[i] };
            push_item(wi);
        }
    } else {
        int *G1 = malloc((size_t)nH * sizeof(int));
        int *G2 = malloc((size_t)nH * sizeof(int));
        uint8_t buf[KNET];
        for (int i = 0; i < nO0; i++) {
            int32_t r1 = reps1[i];
            int nG1 = 0;
            const uint8_t *cw1 = sp->cands + (size_t)r1 * KNET;
            for (int hi = 0; hi < nH; hi++) {
                int gi = stab_buf[hi];
                uint32_t nidx = apply_iso_word(&sp->aut[gi], cw1, buf);
                if (sp->cand_of_idx[nidx] == r1) G1[nG1++] = gi;
            }
            if (nG1 <= 1 && !split_all) {
                WorkItem wi = { sp->idx, r1, -1, c0, -1, lens1[i] };
                push_item(wi);
                continue;
            }
            int32_t undo[NSUB]; int un = 0;
            if (!fdlx_select_row(&dlx, r1, undo, &un)) {
                fdlx_unselect_row(&dlx, undo, un);
                continue;
            }
            int mb = 1 << 30, best_c1 = -1;
            for (int32_t c = dlx.c_right[NCOLS]; c != NCOLS; c = dlx.c_right[c]) {
                if (dlx.col_size[c] < mb) { mb = dlx.col_size[c]; best_c1 = c; }
            }
            if (mb == 0 || best_c1 == -1) {
                fdlx_unselect_row(&dlx, undo, un);
                continue;
            }
            int best_o2 = 1 << 30, best_n2 = 1;
            if (nG1 > 1) {
                int chk = 0;
                for (int sz = mb; sz <= mb + 1 && chk < 80; sz++) {
                    for (int32_t c = dlx.c_right[NCOLS]; c != NCOLS && chk < 80; c = dlx.c_right[c]) {
                        if (dlx.col_size[c] != sz) continue;
                        chk++;
                        int nG2 = 0;
                        for (int g1i = 0; g1i < nG1; g1i++) {
                            int gi = G1[g1i];
                            if (apply_iso_col(sp, &sp->aut[gi], c) == c) G2[nG2++] = gi;
                        }
                        if (nG2 <= 1) continue;
                        int32_t r2s[512], rp2[512]; uint64_t l2[512];
                        int nR2 = collect_col_rows(&dlx, c, r2s);
                        int nO2 = compute_row_orbits(sp, G2, nG2, r2s, nR2, rp2, l2);
                        if (nO2 < best_o2 || (nO2 == best_o2 && nG2 > best_n2)) {
                            best_o2 = nO2; best_c1 = c; best_n2 = nG2;
                        }
                    }
                }
            }
            if (best_n2 <= 1 && !split_all) {
                WorkItem wi = { sp->idx, r1, -1, c0, -1, lens1[i] };
                push_item(wi);
            } else {
                int nG2 = 0;
                for (int g1i = 0; g1i < nG1; g1i++) {
                    int gi = G1[g1i];
                    if (apply_iso_col(sp, &sp->aut[gi], best_c1) == best_c1) G2[nG2++] = gi;
                }
                int32_t r2s[512], rp2[512]; uint64_t l2[512];
                int nR2 = collect_col_rows(&dlx, best_c1, r2s);
                int nO2 = compute_row_orbits(sp, G2, nG2, r2s, nR2, rp2, l2);
                for (int j = 0; j < nO2; j++) {
                    WorkItem wi = { sp->idx, r1, rp2[j], c0, best_c1, lens1[i] * l2[j] };
                    push_item(wi);
                }
            }
            fdlx_unselect_row(&dlx, undo, un);
        }
        free(G1);
        free(G2);
    }

    free(reps1);
    free(lens1);
    free(stab_buf);
    fdlx_free(&dlx);
}

static void *worker_fn(void *arg) {
    Shared *sh = (Shared *)arg;
    for (;;) {
        pthread_mutex_lock(&sh->mu);
        if (sh->next_item >= sh->n_items) {
            pthread_mutex_unlock(&sh->mu);
            break;
        }
        WorkItem wi = sh->items[sh->next_item++];
        pthread_mutex_unlock(&sh->mu);

        double t0 = now_sec();
        Species *sp = &sh->species[wi.sp_idx];
        FastDLX dlx;
        fdlx_init(&dlx, sp->n_cands, sp->row_cols);
        int32_t undo1[NSUB], undo2[NSUB];
        int un1 = 0, un2 = 0, ok = 1;
        if (wi.r1 >= 0) {
            ok = fdlx_select_row(&dlx, wi.r1, undo1, &un1);
        }
        if (ok && wi.r2 >= 0) {
            ok = fdlx_select_row(&dlx, wi.r2, undo2, &un2);
        }
        if (ok) {
            fdlx_search(&dlx);
        }
        double dt = now_sec() - t0;

        pthread_mutex_lock(&sh->mu);
        sh->sp_nodes[wi.sp_idx] += dlx.nodes_visited;
        sh->sp_raw_sols[wi.sp_idx] += dlx.n_sols;
        sh->sp_lx[wi.sp_idx] += (uint64_t)dlx.n_sols * wi.weight;
        sh->sp_cpu[wi.sp_idx] += dt;
        sh->sp_done_items[wi.sp_idx]++;
        sh->items_done++;
        for (int i = 0; i < dlx.n_sols; i++) {
            if (sh->n_unions == sh->union_cap) {
                sh->union_cap = sh->union_cap ? sh->union_cap * 2 : 64;
                sh->unions = realloc(sh->unions, (size_t)sh->union_cap * sizeof(FoundUnion));
            }
            FoundUnion *fu = &sh->unions[sh->n_unions++];
            fu->sp_idx = wi.sp_idx;
            fu->weight = wi.weight;
            memcpy(fu->rows, dlx.sols[i], MISS_SUB * sizeof(int32_t));
        }
        if (dt >= 15.0) {
            printf("    (item sp=%d %s r1=%d r2=%d w=%llu: nodes=%llu sols=%d cpu=%.2fs)\n",
                   wi.sp_idx, sp->label, wi.r1, wi.r2, (unsigned long long)wi.weight,
                   (unsigned long long)dlx.nodes_visited, dlx.n_sols, dt);
            fflush(stdout);
        }
        if (sh->sp_done_items[wi.sp_idx] == sh->sp_tot_items[wi.sp_idx]) {
            printf("  [%2d/96] %-26s |Aut|=%5d cands=%5d items=%3d nodes=%10llu L_X=%3llu (raw=%2d) cpu=%7.2fs\n",
                   wi.sp_idx, sp->label, sp->aut_n, sp->n_cands, sh->sp_tot_items[wi.sp_idx],
                   (unsigned long long)sh->sp_nodes[wi.sp_idx],
                   (unsigned long long)sh->sp_lx[wi.sp_idx],
                   sh->sp_raw_sols[wi.sp_idx], sh->sp_cpu[wi.sp_idx]);
            fflush(stdout);
        }
        pthread_mutex_unlock(&sh->mu);

        fdlx_free(&dlx);
    }
    return NULL;
}

static Species *load_species(const char *path, int *out_n) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(1); }
    int n;
    assert(fscanf(f, "%d", &n) == 1 && n == 96);
    Species *arr = calloc((size_t)n, sizeof(Species));
    for (int i = 0; i < n; i++) {
        char tag[16]; int id, N, k; unsigned long long ao;
        assert(fscanf(f, "%15s %63s %31s %llu %d %d %d",
                      tag, arr[i].label, arr[i].src, &ao, &id, &N, &k) == 7);
        assert(strcmp(tag, "NET") == 0 && N == 81 && k == KNET);
        arr[i].idx = i;
        arr[i].aut_expected = ao;
        for (int r = 0; r < 81; r++)
            for (int c = 0; c < KNET; c++) {
                int v; assert(fscanf(f, "%d", &v) == 1);
                arr[i].words[r * KNET + c] = (uint8_t)v;
            }
        net_init(&arr[i].net, arr[i].words);
    }
    fclose(f);
    *out_n = n;
    return arr;
}

static int parse_int_list(const char *s, int *out, int max_n) {
    int n = 0;
    const char *p = s;
    while (*p && n < max_n) {
        char *end = NULL;
        long v = strtol(p, &end, 10);
        if (end == p) break;
        out[n++] = (int)v;
        if (*end == ',') p = end + 1;
        else break;
    }
    return n;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s nets_m4_96.txt unions_out.txt [--threads N] [--sym 0|1|2] [--idx i1,i2,...] [--range lo,hi] [--dry]\n", argv[0]);
        return 1;
    }
    const char *nets_path = argv[1];
    const char *out_path = argv[2];
    int n_threads = 4;
    int sym_level = 2;
    int filter_idx[96], n_filter = 0;
    int range_lo = 0, range_hi = 95, dry = 0, split_all = 0;
    int item_lo = 0, item_hi = 1 << 30;

    for (int i = 3; i < argc; i++) {
        if (strcmp(argv[i], "--threads") == 0 && i + 1 < argc) n_threads = atoi(argv[++i]);
        else if (strcmp(argv[i], "--sym") == 0 && i + 1 < argc) sym_level = atoi(argv[++i]);
        else if (strcmp(argv[i], "--idx") == 0 && i + 1 < argc) n_filter = parse_int_list(argv[++i], filter_idx, 96);
        else if (strcmp(argv[i], "--range") == 0 && i + 1 < argc) {
            int tmp[2];
            int rn = parse_int_list(argv[++i], tmp, 2);
            if (rn == 2) { range_lo = tmp[0]; range_hi = tmp[1]; }
        }
        else if (strcmp(argv[i], "--item-range") == 0 && i + 1 < argc) {
            int tmp[2];
            int rn = parse_int_list(argv[++i], tmp, 2);
            if (rn == 2) { item_lo = tmp[0]; item_hi = tmp[1]; }
        }
        else if (strcmp(argv[i], "--dry") == 0) dry = 1;
        else if (strcmp(argv[i], "--split-all") == 0) split_all = 1;
    }

    init_subs();
    double t_start = now_sec();
    int n_sp = 0;
    Species *sps = load_species(nets_path, &n_sp);

    printf("=== stage23_sym_gemini: sym=%d threads=%d range=%d..%d items=%d..%d%s%s ===\n",
           sym_level, n_threads, range_lo, range_hi, item_lo, item_hi,
           split_all ? " SPLIT" : "", dry ? " DRY" : "");
    uint64_t total_cands = 0;
    WorkItem *items = NULL;
    int n_items = 0, cap_items = 0;
    Shared sh;
    memset(&sh, 0, sizeof(sh));
    sh.species = sps;
    pthread_mutex_init(&sh.mu, NULL);

    int active_sp = 0;
    for (int i = 0; i < n_sp; i++) {
        if (i < range_lo || i > range_hi) continue;
        if (n_filter > 0) {
            int keep = 0;
            for (int j = 0; j < n_filter; j++) if (filter_idx[j] == i) { keep = 1; break; }
            if (!keep) continue;
        }
        active_sp++;
        species_build_cands_and_ec(&sps[i]);
        total_cands += (uint64_t)sps[i].n_cands;
        sps[i].aut = compute_aut(&sps[i].net, &sps[i].aut_n);
        assert((uint64_t)sps[i].aut_n == sps[i].aut_expected);

        int prev = n_items;
        build_work_for_species(&sps[i], sym_level, split_all, &items, &n_items, &cap_items);
        sh.sp_tot_items[i] = n_items - prev;
        if (dry) {
            printf("  [%2d/96] %-26s |Aut|=%5d cands=%5d zc=%4d items=%3d\n",
                   i, sps[i].label, sps[i].aut_n, sps[i].n_cands, sps[i].zero_cols, sh.sp_tot_items[i]);
        } else if (sh.sp_tot_items[i] == 0) {
            printf("  [%2d/96] %-26s |Aut|=%5d cands=%5d ZERO_COLS=%d -> L_X=0\n",
                   i, sps[i].label, sps[i].aut_n, sps[i].n_cands, sps[i].zero_cols);
        }
    }
    printf("Vorbereitung: %d Spezies aktiv, Summe Kandidaten=%llu, Arbeitspakete=%d (%.2f s)\n",
           active_sp, (unsigned long long)total_cands, n_items, now_sec() - t_start);
    fflush(stdout);
    if (dry) {
        for (int i = 0; i < n_sp; i++) species_free(&sps[i]);
        free(sps); free(items);
        return 0;
    }

    /* Sort work items so high-|Aut| / high-cand species start first (LPT scheduling) */
    for (int i = 0; i < n_items; i++) {
        for (int j = i + 1; j < n_items; j++) {
            int si = items[i].sp_idx, sj = items[j].sp_idx;
            int ki = sps[si].n_cands + (sps[si].aut_n >= 5000 ? 10000 : 0);
            int kj = sps[sj].n_cands + (sps[sj].aut_n >= 5000 ? 10000 : 0);
            if (kj > ki) { WorkItem tmp = items[i]; items[i] = items[j]; items[j] = tmp; }
        }
    }

    if (item_lo > 0 || item_hi < n_items - 1) {
        int hi = (item_hi < n_items - 1) ? item_hi : (n_items - 1);
        if (item_lo > hi) { n_items = 0; }
        else {
            int cnt = hi - item_lo + 1;
            memmove(items, items + item_lo, (size_t)cnt * sizeof(WorkItem));
            n_items = cnt;
        }
        memset(sh.sp_tot_items, 0, sizeof(sh.sp_tot_items));
        for (int i = 0; i < n_items; i++) sh.sp_tot_items[items[i].sp_idx]++;
        printf("  -> Slice aktiv: %d Arbeitspakete (%d..%d)\n", n_items, item_lo, hi);
        fflush(stdout);
    }

    sh.items = items;
    sh.n_items = n_items;

    pthread_t *th = malloc((size_t)n_threads * sizeof(pthread_t));
    for (int t = 0; t < n_threads; t++) pthread_create(&th[t], NULL, worker_fn, &sh);
    for (int t = 0; t < n_threads; t++) pthread_join(th[t], NULL);
    free(th);

    uint64_t tot_nodes = 0, tot_lx = 0;
    double tot_cpu = 0;
    for (int i = 0; i < n_sp; i++) {
        tot_nodes += sh.sp_nodes[i];
        tot_lx += sh.sp_lx[i];
        tot_cpu += sh.sp_cpu[i];
    }

    /* Save all found unions (actual 6-tuples of words!) */
    FILE *out = fopen(out_path, "w");
    assert(out != NULL);
    fprintf(out, "%d %llu\n", sh.n_unions, (unsigned long long)tot_lx);
    for (int u = 0; u < sh.n_unions; u++) {
        FoundUnion *fu = &sh.unions[u];
        Species *sp = &sps[fu->sp_idx];
        fprintf(out, "UNION %d %s %llu %d\n", fu->sp_idx, sp->label,
                (unsigned long long)fu->weight, MISS_SUB);
        for (int r = 0; r < MISS_SUB; r++) {
            const uint8_t *w = sp->cands + (size_t)fu->rows[r] * KNET;
            fprintf(out, "%d %d %d %d %d %d\n", w[0], w[1], w[2], w[3], w[4], w[5]);
        }
    }
    fclose(out);

    double wall = now_sec() - t_start;
    printf("\n=== FERTIG stage23_sym_gemini ===\n");
    printf("Spezies aktiv: %d, Kandidaten-Summe: %llu\n", active_sp, (unsigned long long)total_cands);
    printf("DLX-Knoten: %llu, CPU: %.2f s, Wanduhr: %.2f s (Rate: %.0f Knoten/s CPU)\n",
           (unsigned long long)tot_nodes, tot_cpu, wall, tot_cpu > 0 ? tot_nodes / tot_cpu : 0.0);
    printf("Roh-Loesungen: %d, Gewichtete Summe L_X: %llu -> %s\n",
           sh.n_unions, (unsigned long long)tot_lx, out_path);

    for (int i = 0; i < n_sp; i++) species_free(&sps[i]);
    free(sps); free(items); free(sh.unions);
    return 0;
}
