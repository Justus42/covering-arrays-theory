/*
 * High-speed (R, E) Simulated Annealing search for geradeneinfache
 * blockierende Schichten T = (C_RS \ R) u E in [7]^7 with excess c_T = |E| - |R|.
 *
 * Reference OA: linear Reed-Solomon code
 *   C_RS = { x in F_7^7 : sum_i x_i = 0, sum_i i * x_i = 0 (mod 7) }, |C_RS| = 16807.
 *
 * Note: For q = 7, exact L1-distance over all ~10^22 labeled copies of C_RS is
 * infeasible. We measure D_RS(T) = |T △ C_RS| = c_T + 2*|R| directly, and
 * verify exact M(T) = nu(G_2(T)) on the FULL layer via sparse Edmonds' Blossom!
 *
 * Modes:
 *   1slice : R in {x_6 = 0}, E in {x_6 in {0, 1}}
 *   2slice : R in {x_6 in {0, 1}}, E in {x_6 in {0, 1}}  (q=5 winner mechanism!)
 *   3slice : R in {x_6 in {0, 1, 2}}, E in {x_6 in {0, 1, 2}}
 *   free   : unconstrained R in C_RS, E in [7]^7 \ C_RS
 *   subbox : R in {x_6 in {0,1}, x_5 in {0,1,2}}, E in {x_6 in {0,1}, x_5 in {0,1,2}}
 *   subbox2: R in {x_6 in {0,1}, x_5 in {0,1}}, E in {x_6 in {0,1}, x_5 in {0,1}}
 *
 * Witness file format (compact delta format, fully expanded & verified by check_q7):
 *   header: q=7 c=<c> R=<|R|> E=<|E|> D_RS=<D> M=<M> mode=<mode>
 *   lines R <7 ints>
 *   lines E <7 ints>
 *
 * Compile: gcc -O3 -Wall -Wextra search_q7.c -lm -o search_q7
 * Usage:   ./search_q7 <mode> <c_T> <secs> <seed> <outdir> [target_R_min] [target_R_max]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include "blossom_sparse.h"

#define Q7 7
#define Q7_Q 16807       /* 7^5 */
#define Q7_N 823543      /* 7^7 */
#define Q7_P 21          /* C(7, 2) */
#define MAX_R 512
#define MAX_E 600

static uint64_t rng_state;
static inline uint64_t rng_u64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rng_state = x;
    return x;
}
static inline int rng_int(int b) { return (int)(rng_u64() % (uint64_t)b); }
static inline double rng_d(void) { return (rng_u64() >> 11) * (1.0 / 9007199254740992.0); }
static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static const int inv7[7] = {0, 1, 4, 5, 2, 3, 6};
static const uint8_t pair_i[Q7_P] = {0,0,0,0,0,0, 1,1,1,1,1, 2,2,2,2, 3,3,3, 4,4, 5};
static const uint8_t pair_j[Q7_P] = {1,2,3,4,5,6, 2,3,4,5,6, 3,4,5,6, 4,5,6, 5,6, 6};
static int pow7[7] = {117649, 16807, 2401, 343, 49, 7, 1};

static uint8_t rs_words[Q7_Q][7];
static int rs_enc[Q7_Q];
static int word_to_rs[Q7_N];          /* >=0 if in C_RS, else -1 */
static int word_d1_rs[Q7_N];          /* unique RS idx at d=1, else -1 */
static uint16_t rs_fid[Q7_Q][Q7_P];

/* Mode flags */
static int g_mode = 0; /* 0=2slice, 1=1slice, 2=3slice, 3=free, 4=subbox, 5=subbox2 */
static int rs_allowed_list[Q7_Q];
static int n_rs_allowed = 0;
static uint8_t rs_allowed[Q7_Q];

static inline int enc7(const uint8_t w[7]) {
    int x = 0;
    for (int i = 0; i < 7; i++) x = x * 7 + w[i];
    return x;
}
static inline void dec7(int w, uint8_t out[7]) {
    for (int i = 6; i >= 0; i--) { out[i] = (uint8_t)(w % 7); w /= 7; }
}
static inline int face_id(const uint8_t w[7], int p) {
    int pi = pair_i[p], pj = pair_j[p], idx = 0;
    for (int k = 0; k < 7; k++) if (k != pi && k != pj) idx = idx * 7 + w[k];
    return idx;
}
static inline int face_id_int(int w, int p) {
    uint8_t a[7]; dec7(w, a); return face_id(a, p);
}
static inline int dist7(const uint8_t a[7], const uint8_t b[7]) {
    return (a[0]!=b[0])+(a[1]!=b[1])+(a[2]!=b[2])+(a[3]!=b[3])+(a[4]!=b[4])+(a[5]!=b[5])+(a[6]!=b[6]);
}
static inline int dist7_int(int x, int y) {
    uint8_t a[7], b[7]; dec7(x, a); dec7(y, b); return dist7(a, b);
}

static inline int is_e_allowed(const uint8_t a[7]) {
    if (g_mode == 0) return a[6] <= 1;
    if (g_mode == 1) return a[6] <= 1;
    if (g_mode == 2) return a[6] <= 2;
    if (g_mode == 3) return 1;
    if (g_mode == 4) return (a[6] <= 1 && a[5] <= 2);
    if (g_mode == 5) return (a[6] <= 1 && a[5] <= 1);
    return 1;
}
static inline int is_r_allowed(const uint8_t a[7]) {
    if (g_mode == 0) return a[6] <= 1;
    if (g_mode == 1) return a[6] == 0;
    if (g_mode == 2) return a[6] <= 2;
    if (g_mode == 3) return 1;
    if (g_mode == 4) return (a[6] <= 1 && a[5] <= 2);
    if (g_mode == 5) return (a[6] <= 1 && a[5] <= 1);
    return 1;
}

static void precompute(void) {
    for (int i = 0; i < Q7_N; i++) { word_to_rs[i] = -1; word_d1_rs[i] = -1; }
    int idx = 0;
    uint8_t a[7];
    for (int x0 = 0; x0 < 7; x0++) for (int x1 = 0; x1 < 7; x1++)
    for (int x2 = 0; x2 < 7; x2++) for (int x3 = 0; x3 < 7; x3++)
    for (int x4 = 0; x4 < 7; x4++) {
        /* Solve x5 + x6 = -(x0+..+x4), 5*x5 + 6*x6 = -(x1+2*x2+3*x3+4*x4) mod 7
           Subtract 5*eq1 from eq2: x6 = -s1 + 5*s0 (mod 7); x5 = -s0 - x6 (mod 7) */
        int s0 = (x0 + x1 + x2 + x3 + x4) % 7;
        int s1 = (x1 + 2*x2 + 3*x3 + 4*x4) % 7;
        int x6 = (5 * s0 - s1 + 7) % 7;
        int x5 = (14 - s0 - x6) % 7;
        a[0]=x0; a[1]=x1; a[2]=x2; a[3]=x3; a[4]=x4; a[5]=x5; a[6]=x6;
        memcpy(rs_words[idx], a, 7);
        int e = enc7(a);
        rs_enc[idx] = e;
        word_to_rs[e] = idx;
        for (int p = 0; p < Q7_P; p++) rs_fid[idx][p] = (uint16_t)face_id(a, p);
        idx++;
    }
    /* Compute unique d=1 RS neighbor for every word not in C_RS */
    for (int i = 0; i < Q7_Q; i++) {
        int e = rs_enc[i];
        const uint8_t *w = rs_words[i];
        for (int col = 0; col < 7; col++) {
            for (int s = 0; s < 7; s++) {
                if (s == w[col]) continue;
                int ne = e + (s - w[col]) * pow7[col];
                word_d1_rs[ne] = i;
            }
        }
    }
    n_rs_allowed = 0;
    memset(rs_allowed, 0, Q7_Q);
    for (int i = 0; i < Q7_Q; i++) {
        if (is_r_allowed(rs_words[i])) {
            rs_allowed[i] = 1;
            rs_allowed_list[n_rs_allowed++] = i;
        }
    }
}

/* ---------------- Dynamic (R, E) state ---------------- */
static int rn = 0, en = 0;
static int r_list[MAX_R];
static int r_pos[Q7_Q];           /* index in r_list or -1 */
static int e_list[MAX_E];
static int e_pos[Q7_N];           /* index in e_list or -1 */

static uint8_t f_in_R[Q7_P][Q7_Q];      /* 1 iff the unique RS word covering this face is in R */
static uint8_t f_cnt_E[Q7_P][Q7_Q];     /* count of e in E covering this face */
static int holes = 0;

static uint16_t nbr_e_cnt[Q7_Q];        /* count of e in E whose unique d=1 RS neighbor is r */
static int bad_d1_rs = 0;               /* sum of nbr_e_cnt[r] over r NOT in R */
static uint8_t d1_deg_E[Q7_N];          /* count of e' in E at distance 1 from w */
static int d1_pairs_E = 0;

/* Active holes list for O(1) random sampling of uncovered holes! */
static uint32_t hole_list[Q7_P * MAX_R];
static int hole_pos_arr[Q7_P * Q7_Q];   /* flattened p*Q7_Q + f -> index in hole_list or -1 */
static int n_hole_list = 0;

static inline void hole_add(int p, int f) {
    int key = p * Q7_Q + f;
    if (hole_pos_arr[key] >= 0) return;
    hole_pos_arr[key] = n_hole_list;
    hole_list[n_hole_list++] = (uint32_t)key;
}
static inline void hole_rem(int p, int f) {
    int key = p * Q7_Q + f;
    int idx = hole_pos_arr[key];
    if (idx < 0) return;
    int last = (int)hole_list[--n_hole_list];
    hole_list[idx] = (uint32_t)last;
    hole_pos_arr[last] = idx;
    hole_pos_arr[key] = -1;
}

static void state_clear(void) {
    rn = en = 0;
    for (int i = 0; i < Q7_Q; i++) { r_pos[i] = -1; nbr_e_cnt[i] = 0; }
    memset(e_pos, -1, sizeof(e_pos));
    memset(f_in_R, 0, sizeof(f_in_R));
    memset(f_cnt_E, 0, sizeof(f_cnt_E));
    memset(d1_deg_E, 0, sizeof(d1_deg_E));
    memset(hole_pos_arr, -1, sizeof(hole_pos_arr));
    n_hole_list = 0;
    holes = bad_d1_rs = d1_pairs_E = 0;
}

static inline void add_R(int r) {
    r_pos[r] = rn; r_list[rn++] = r;
    bad_d1_rs -= nbr_e_cnt[r];
    for (int p = 0; p < Q7_P; p++) {
        int f = rs_fid[r][p];
        f_in_R[p][f] = 1;
        if (f_cnt_E[p][f] == 0) { holes++; hole_add(p, f); }
    }
}
static inline void rem_R(int r) {
    int idx = r_pos[r], last = r_list[--rn];
    r_list[idx] = last; r_pos[last] = idx; r_pos[r] = -1;
    bad_d1_rs += nbr_e_cnt[r];
    for (int p = 0; p < Q7_P; p++) {
        int f = rs_fid[r][p];
        if (f_cnt_E[p][f] == 0) { holes--; hole_rem(p, f); }
        f_in_R[p][f] = 0;
    }
}
static inline void add_E(int w) {
    uint8_t a[7]; dec7(w, a);
    e_pos[w] = en; e_list[en++] = w;
    int nb = word_d1_rs[w];
    if (nb >= 0) {
        nbr_e_cnt[nb]++;
        if (r_pos[nb] < 0) bad_d1_rs++;
    }
    d1_pairs_E += d1_deg_E[w];
    for (int col = 0; col < 7; col++) {
        int orig = a[col];
        for (int s = 0; s < 7; s++) {
            if (s != orig) d1_deg_E[w + (s - orig) * pow7[col]]++;
        }
    }
    for (int p = 0; p < Q7_P; p++) {
        int f = face_id(a, p);
        if (f_in_R[p][f] && f_cnt_E[p][f] == 0) { holes--; hole_rem(p, f); }
        f_cnt_E[p][f]++;
    }
}
static inline void rem_E(int w) {
    uint8_t a[7]; dec7(w, a);
    int idx = e_pos[w], last = e_list[--en];
    e_list[idx] = last; e_pos[last] = idx; e_pos[w] = -1;
    int nb = word_d1_rs[w];
    if (nb >= 0) {
        nbr_e_cnt[nb]--;
        if (r_pos[nb] < 0) bad_d1_rs--;
    }
    for (int col = 0; col < 7; col++) {
        int orig = a[col];
        for (int s = 0; s < 7; s++) {
            if (s != orig) d1_deg_E[w + (s - orig) * pow7[col]]--;
        }
    }
    d1_pairs_E -= d1_deg_E[w];
    for (int p = 0; p < Q7_P; p++) {
        int f = face_id(a, p);
        f_cnt_E[p][f]--;
        if (f_in_R[p][f] && f_cnt_E[p][f] == 0) { holes++; hole_add(p, f); }
    }
}

/* Compute exact M(T) = nu(G_2(T)) on the FULL layer T = (C_RS \ R) u E */
static int rs_to_vid[Q7_Q];
static int compute_exact_matching(void) {
    int n_vid = en;
    memset(rs_to_vid, -1, sizeof(rs_to_vid));

    SpGraph g;
    spg_init(&g, en + 21 * en + 16, en * 25 + 64);

    /* E-E edges (distance == 2) */
    uint8_t ec[MAX_E][7];
    for (int i = 0; i < en; i++) dec7(e_list[i], ec[i]);
    for (int i = 0; i < en; i++) {
        for (int j = i + 1; j < en; j++) {
            if (dist7(ec[i], ec[j]) == 2) {
                spg_add_edge(&g, i, j);
            }
        }
    }
    /* E-(C_RS \ R) edges via exact syndrome shadows */
    for (int i = 0; i < en; i++) {
        const uint8_t *a = ec[i];
        int s0 = 0, s1 = 0;
        for (int k = 0; k < 7; k++) { s0 += a[k]; s1 += k * a[k]; }
        s0 %= 7; s1 %= 7;
        for (int p = 0; p < Q7_P; p++) {
            int ci = pair_i[p], cj = pair_j[p];
            int dj = ((s1 - ci * s0) % 7 + 7) % 7;
            dj = (dj * inv7[cj - ci]) % 7;
            int di = (s0 - dj + 7) % 7;
            if (di == 0 || dj == 0) continue;
            uint8_t b[7]; memcpy(b, a, 7);
            b[ci] = (uint8_t)((a[ci] - di + 7) % 7);
            b[cj] = (uint8_t)((a[cj] - dj + 7) % 7);
            int r = word_to_rs[enc7(b)];
            if (r >= 0 && r_pos[r] < 0) {
                int vid = rs_to_vid[r];
                if (vid < 0) {
                    vid = n_vid++;
                    rs_to_vid[r] = vid;
                }
                spg_add_edge(&g, i, vid);
            }
        }
    }
    g.n = n_vid;
    int m = sp_blossom_max_matching(&g, NULL);
    spg_free(&g);
    return m;
}

/* Score candidate e in E by uncovered holes covered, penalizing conflicts */
static inline int pick_best_e_for_hole(int p, int f, int avoid_bad) {
    int pi = pair_i[p], pj = pair_j[p];
    uint8_t bw[7];
    int ff = f;
    for (int col = 6; col >= 0; col--) {
        if (col == pi || col == pj) continue;
        bw[col] = (uint8_t)(ff % 7);
        ff /= 7;
    }
    int best_w = -1, best_sc = -1000000;
    for (int pass = 0; pass < (avoid_bad ? 2 : 1); pass++) {
        for (int si = 0; si < 7; si++) {
            bw[pi] = (uint8_t)si;
            for (int sj = 0; sj < 7; sj++) {
                bw[pj] = (uint8_t)sj;
                if (!is_e_allowed(bw)) continue;
                int w = enc7(bw);
                if (word_to_rs[w] >= 0 || e_pos[w] >= 0) continue;
                int nb = word_d1_rs[w];
                int is_bad_rs = (nb >= 0 && r_pos[nb] < 0);
                if (pass == 0 && avoid_bad && (is_bad_rs || d1_deg_E[w] > 0)) continue;
                int gain = 0;
                for (int q = 0; q < Q7_P; q++) {
                    int fq = face_id(bw, q);
                    if (f_in_R[q][fq] && f_cnt_E[q][fq] == 0) gain++;
                }
                int sc = gain * 16 - is_bad_rs * 80 - d1_deg_E[w] * 60 + (nb >= 0 && r_pos[nb] >= 0 ? 12 : 0) + rng_int(5);
                if (sc > best_sc) { best_sc = sc; best_w = w; }
            }
        }
        if (best_w >= 0) break;
    }
    return best_w;
}

static int pick_random_allowed_e(void) {
    /* Either pick a d=1 neighbor of a random r in R, or a random hole filler */
    if (rn > 0 && rng_d() < 0.75) {
        int r = r_list[rng_int(rn)];
        const uint8_t *rw = rs_words[r];
        for (int t = 0; t < 8; t++) {
            uint8_t b[7]; memcpy(b, rw, 7);
            int col = rng_int(7);
            int s = rng_int(7);
            if (s == b[col]) s = (s + 1) % 7;
            b[col] = (uint8_t)s;
            if (!is_e_allowed(b)) continue;
            int w = enc7(b);
            if (word_to_rs[w] < 0 && e_pos[w] < 0) return w;
        }
    }
    if (n_hole_list > 0) {
        int k = (int)hole_list[rng_int(n_hole_list)];
        int w = pick_best_e_for_hole(k / Q7_Q, k % Q7_Q, 1);
        if (w >= 0) return w;
    }
    /* Fallback: random allowed word near a random r */
    if (rn > 0) {
        int r = r_list[rng_int(rn)];
        const uint8_t *rw = rs_words[r];
        for (int t = 0; t < 20; t++) {
            uint8_t b[7]; memcpy(b, rw, 7);
            int c1 = rng_int(7), c2 = rng_int(7);
            b[c1] = (uint8_t)rng_int(7);
            b[c2] = (uint8_t)rng_int(7);
            if (!is_e_allowed(b)) continue;
            int w = enc7(b);
            if (word_to_rs[w] < 0 && e_pos[w] < 0) return w;
        }
    }
    return -1;
}

static int pick_good_new_R(void) {
    /* Prefer r in C_RS that shares many faces with already-present R (distance 3 from R!) */
    int best_r = -1, best_sc = -1000000;
    if (rn > 0 && rng_d() < 0.85) {
        for (int t = 0; t < 16; t++) {
            int base_r = r_list[rng_int(rn)];
            const uint8_t *bw = rs_words[base_r];
            /* Sample a random allowed RS word at distance 3 from base_r:
               choose 3 coords i,j,k and delta_i, then solve for delta_j, delta_k! */
            int i = rng_int(7), j, k;
            do { j = rng_int(7); } while (j == i);
            do { k = rng_int(7); } while (k == i || k == j);
            int di = 1 + rng_int(6);
            /* di + dj + dk = 0, i*di + j*dj + k*dk = 0 =>
               (j-i)*dj + (k-i)*dk = 0? No: s0 = di, s1 = i*di =>
               dj + dk = -di, j*dj + k*dk = -i*di =>
               (k - j)*dk = (j - i)*di */
            int dk = (((j - i) * di) % 7 + 7) % 7;
            dk = (dk * inv7[((k - j) + 7) % 7]) % 7;
            int dj = (14 - di - dk) % 7;
            if (dj == 0 || dk == 0) continue;
            uint8_t cand[7]; memcpy(cand, bw, 7);
            cand[i] = (uint8_t)((cand[i] + di) % 7);
            cand[j] = (uint8_t)((cand[j] + dj) % 7);
            cand[k] = (uint8_t)((cand[k] + dk) % 7);
            int r = word_to_rs[enc7(cand)];
            if (r < 0 || !rs_allowed[r] || r_pos[r] >= 0) continue;
            /* Count how many of r's faces are already covered by E (instant savings!) */
            int cov = 0;
            for (int p = 0; p < Q7_P; p++) if (f_cnt_E[p][rs_fid[r][p]] > 0) cov++;
            int sc = cov * 16 + nbr_e_cnt[r] * 40 + rng_int(4);
            if (sc > best_sc) { best_sc = sc; best_r = r; }
        }
        if (best_r >= 0) return best_r;
    }
    for (int t = 0; t < 20; t++) {
        int r = rs_allowed_list[rng_int(n_rs_allowed)];
        if (r_pos[r] < 0) return r;
    }
    return -1;
}

static int g_c = 14;
static const char *g_mode_name = "2slice";
static const char *g_outdir = ".";
static int best_M_by_R[MAX_R + 1];
static int best_any_R = -1, best_any_M = -1;

static void save_witness(int r_cnt, int e_cnt, int M) {
    int D_RS = g_c + 2 * r_cnt;
    char path[512];
    snprintf(path, sizeof(path), "%s/q7_%s_c%02d_R%03d_D%03d_M%03d.txt",
             g_outdir, g_mode_name, g_c, r_cnt, D_RS, M);
    FILE *fp = fopen(path, "w");
    if (!fp) { perror("fopen"); return; }
    fprintf(fp, "# q=7 c=%d R=%d E=%d D_RS=%d M=%d mode=%s\n", g_c, r_cnt, e_cnt, D_RS, M, g_mode_name);
    for (int i = 0; i < r_cnt; i++) {
        const uint8_t *w = rs_words[r_list[i]];
        fprintf(fp, "R %d %d %d %d %d %d %d\n", w[0],w[1],w[2],w[3],w[4],w[5],w[6]);
    }
    for (int i = 0; i < e_cnt; i++) {
        uint8_t w[7]; dec7(e_list[i], w);
        fprintf(fp, "E %d %d %d %d %d %d %d\n", w[0],w[1],w[2],w[3],w[4],w[5],w[6]);
    }
    fclose(fp);
}

static void maybe_record(void) {
    if (holes != 0 || bad_d1_rs != 0 || d1_pairs_E != 0) return;
    if (en - rn != g_c) return;
    if (rn <= best_any_R - 4 && best_M_by_R[rn] >= rn + g_c) return;
    int m = compute_exact_matching();
    int D_RS = g_c + 2 * rn;
    int improved = 0;
    if (m > best_M_by_R[rn]) {
        best_M_by_R[rn] = m;
        improved = 1;
    }
    if (rn > best_any_R || m > best_any_M) {
        if (rn > best_any_R) best_any_R = rn;
        if (m > best_any_M) best_any_M = m;
        improved = 1;
    }
    if (improved) {
        printf("  [NEW] q=7 %-7s c=%2d |R|=%3d |E|=%3d D_RS=%3d M=%3d (M/c=%.4f, ub=%.4f)\n",
               g_mode_name, g_c, rn, en, D_RS, m, (double)m / g_c, (double)(g_c + D_RS) / (2.0 * g_c));
        fflush(stdout);
        save_witness(rn, en, m);
    }
}

/* Greedy flip-guided initialization for target |R| = r_init */
static void init_cluster(int r_init) {
    state_clear();
    int r0 = rs_allowed_list[rng_int(n_rs_allowed)];
    add_R(r0);
    while (rn < r_init) {
        int r = pick_good_new_R();
        if (r < 0) break;
        add_R(r);
    }
    int target_e = rn + g_c;
    /* In 2slice / 3slice / subbox, optionally seed with x_6-flips of R! */
    if (g_mode != 3 && rng_d() < 0.7) {
        for (int i = 0; i < rn && en < target_e; i++) {
            const uint8_t *rw = rs_words[r_list[i]];
            uint8_t b[7]; memcpy(b, rw, 7);
            if (g_mode == 1) b[6] = 1;
            else if (g_mode == 2) b[6] = (uint8_t)((b[6] + 1 + rng_int(2)) % 3);
            else b[6] = (uint8_t)(1 - b[6]);
            int w = enc7(b);
            if (word_to_rs[w] < 0 && e_pos[w] < 0 && d1_deg_E[w] == 0) add_E(w);
        }
    }
    while (en < target_e) {
        int w = (n_hole_list > 0) ? pick_best_e_for_hole((int)hole_list[rng_int(n_hole_list)] / Q7_Q,
                                                         (int)hole_list[rng_int(n_hole_list)] % Q7_Q, 1)
                                  : pick_random_allowed_e();
        if (w < 0) w = pick_random_allowed_e();
        if (w < 0) break;
        add_E(w);
    }
}

int main(int argc, char **argv) {
    const char *mode = (argc > 1) ? argv[1] : "2slice";
    g_c = (argc > 2) ? atoi(argv[2]) : 14;
    double secs = (argc > 3) ? atof(argv[3]) : 30.0;
    uint64_t seed = (argc > 4) ? strtoull(argv[4], NULL, 10) : 20261225ULL;
    g_outdir = (argc > 5) ? argv[5] : "/tmp/q7_out";
    int r_min = (argc > 6) ? atoi(argv[6]) : 1;
    int r_max = (argc > 7) ? atoi(argv[7]) : 60;

    g_mode_name = mode;
    if (strcmp(mode, "2slice") == 0) g_mode = 0;
    else if (strcmp(mode, "1slice") == 0) g_mode = 1;
    else if (strcmp(mode, "3slice") == 0) g_mode = 2;
    else if (strcmp(mode, "free") == 0) g_mode = 3;
    else if (strcmp(mode, "subbox") == 0) g_mode = 4;
    else if (strcmp(mode, "subbox2") == 0) g_mode = 5;
    else { fprintf(stderr, "Unknown mode: %s\n", mode); return 1; }

    rng_state = seed ? seed : 1ULL;
    precompute();
    memset(best_M_by_R, -1, sizeof(best_M_by_R));

    printf("q=7 mode=%s c=%d r_range=[%d,%d] n_rs_allowed=%d secs=%.1f seed=%llu\n",
           mode, g_c, r_min, r_max, n_rs_allowed, secs, (unsigned long long)seed);
    fflush(stdout);

    double t0 = now_sec();
    int64_t steps_total = 0, valid_total = 0;
    int run = 0;

    while (now_sec() - t0 < secs) {
        int r_target = r_min + rng_int(r_max - r_min + 1);
        /* Also bias toward slightly above best_any_R once we have a solution */
        if (best_any_R > 0 && run % 2 == 1) {
            r_target = best_any_R + 1 + rng_int(6);
            if (r_target > r_max) r_target = r_max;
        }
        init_cluster(r_target);
        if (holes == 0 && bad_d1_rs == 0 && d1_pairs_E == 0) { valid_total++; maybe_record(); }

        int steps = 60000;
        double T0 = 8.0, T1 = 0.08;
        double w_R = (run % 3 == 0) ? 0.6 : 0.25;
        double cur_obj = 0.0;

        for (int step = 0; step < steps; step++) {
            double frac = (double)step / steps;
            double temp = T0 * pow(T1 / T0, frac);
            double w_h = 2.5 + 30.0 * frac;
            double w_b = 4.0 + 45.0 * frac;
            double w_d = 4.0 + 45.0 * frac;

            cur_obj = w_R * rn - w_h * holes - w_b * bad_d1_rs - w_d * d1_pairs_E;

            double u = rng_d();
            if (u < 0.72) {
                /* Move 1: swap e_rem <-> e_add (keeps |R| fixed!) */
                if (en == 0) continue;
                int e_rem = -1;
                if (bad_d1_rs > 0 && rng_d() < 0.6) {
                    for (int t = 0; t < 10; t++) {
                        int cand = e_list[rng_int(en)];
                        int nb = word_d1_rs[cand];
                        if (nb >= 0 && r_pos[nb] < 0) { e_rem = cand; break; }
                    }
                }
                if (e_rem < 0 && d1_pairs_E > 0 && rng_d() < 0.6) {
                    for (int t = 0; t < 10; t++) {
                        int cand = e_list[rng_int(en)];
                        if (d1_deg_E[cand] > 0) { e_rem = cand; break; }
                    }
                }
                if (e_rem < 0) e_rem = e_list[rng_int(en)];

                rem_E(e_rem);
                int e_add = -1;
                if (n_hole_list > 0 && rng_d() < 0.88) {
                    int key = (int)hole_list[rng_int(n_hole_list)];
                    e_add = pick_best_e_for_hole(key / Q7_Q, key % Q7_Q, 1);
                } else {
                    e_add = pick_random_allowed_e();
                }
                if (e_add < 0 || e_pos[e_add] >= 0 || word_to_rs[e_add] >= 0) {
                    add_E(e_rem);
                } else {
                    add_E(e_add);
                    double nobj = w_R * rn - w_h * holes - w_b * bad_d1_rs - w_d * d1_pairs_E;
                    if (holes == 0 && bad_d1_rs == 0 && d1_pairs_E == 0) { valid_total++; maybe_record(); }
                    if (nobj < cur_obj && rng_d() >= exp((nobj - cur_obj) / temp)) {
                        rem_E(e_add);
                        add_E(e_rem);
                    }
                }
            } else if (u < 0.86) {
                /* Move 2: swap r_rem <-> r_add (keeps |R| fixed!) */
                if (rn == 0) continue;
                int r_rem = r_list[rng_int(rn)];
                if (nbr_e_cnt[r_rem] > 0 && rng_d() < 0.7) { steps_total++; continue; }
                rem_R(r_rem);
                int r_add = pick_good_new_R();
                if (r_add < 0 || r_add == r_rem) {
                    add_R(r_rem);
                } else {
                    add_R(r_add);
                    double nobj = w_R * rn - w_h * holes - w_b * bad_d1_rs - w_d * d1_pairs_E;
                    if (holes == 0 && bad_d1_rs == 0 && d1_pairs_E == 0) { valid_total++; maybe_record(); }
                    if (nobj < cur_obj && rng_d() >= exp((nobj - cur_obj) / temp)) {
                        rem_R(r_add);
                        add_R(r_rem);
                    }
                }
            } else if (u < 0.94 && rn < r_max && en < MAX_E - 2) {
                /* Move 3: EXPAND R (+1 R, +1 E, keeps c_T fixed!) */
                int r_add = pick_good_new_R();
                if (r_add >= 0) {
                    add_R(r_add);
                    int e_add = -1;
                    if (n_hole_list > 0) {
                        int key = (int)hole_list[rng_int(n_hole_list)];
                        e_add = pick_best_e_for_hole(key / Q7_Q, key % Q7_Q, 1);
                    }
                    if (e_add < 0 || e_pos[e_add] >= 0 || word_to_rs[e_add] >= 0) {
                        rem_R(r_add);
                    } else {
                        add_E(e_add);
                        double nobj = w_R * rn - w_h * holes - w_b * bad_d1_rs - w_d * d1_pairs_E;
                        if (holes == 0 && bad_d1_rs == 0 && d1_pairs_E == 0) { valid_total++; maybe_record(); }
                        if (nobj < cur_obj && rng_d() >= exp((nobj - cur_obj) / temp)) {
                            rem_E(e_add);
                            rem_R(r_add);
                        }
                    }
                }
            } else if (rn > r_min && en > 1) {
                /* Move 4: SHRINK R (-1 R, -1 E, keeps c_T fixed!) */
                int r_rem = r_list[rng_int(rn)];
                if (nbr_e_cnt[r_rem] > 0 && rng_d() < 0.6) { steps_total++; continue; }
                int e_rem = e_list[rng_int(en)];
                rem_R(r_rem);
                rem_E(e_rem);
                double nobj = w_R * rn - w_h * holes - w_b * bad_d1_rs - w_d * d1_pairs_E;
                if (holes == 0 && bad_d1_rs == 0 && d1_pairs_E == 0) { valid_total++; maybe_record(); }
                if (nobj < cur_obj && rng_d() >= exp((nobj - cur_obj) / temp)) {
                    add_E(e_rem);
                    add_R(r_rem);
                }
            }
            steps_total++;
        }
        run++;
    }

    double dt = now_sec() - t0;
    printf("=== DONE q=7 %s c=%d runs=%d steps=%lld valid=%lld time=%.2fs (%.0f steps/s) max_R=%d max_D_RS=%d max_M=%d (M/c=%.4f) ===\n",
           mode, g_c, run, (long long)steps_total, (long long)valid_total, dt, steps_total / dt,
           best_any_R, best_any_R >= 0 ? g_c + 2 * best_any_R : -1, best_any_M,
           best_any_M >= 0 ? (double)best_any_M / g_c : 0.0);
    return 0;
}
