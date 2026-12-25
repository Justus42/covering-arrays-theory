/*
 * search_q7_minc.c -- Targeted q=7 SA search minimizing excess c_T = |E| - |R|
 * (and maximizing M/c_T) in the window 7 <= c_T <= 28 around C_RS = OA(7^5;5,7,7).
 *
 * Unlike fixed-c_T search, this maintains a tight cluster R and dynamically
 * tries to SHRINK |E| whenever holes==0 && bad_d1_rs==0 && d1_pairs_E==0,
 * saving every Pareto-improving witness in c_T in [7, 28].
 *
 * Modes:
 *   plane  : R in {x5=0, x6=0} (343 words), E in {x5<=1, x6<=1}
 *   box2   : R,E in {x5<=1, x6<=1}
 *   2slice : R,E in {x6<=1}
 *   free   : R in C_RS, E in [7]^7 \ C_RS
 *
 * Compile: gcc -O3 -Wall -Wextra search_q7_minc.c -lm -o search_q7_minc
 * Usage:   ./search_q7_minc <mode> <r_min> <r_max> <secs> <seed> <outdir>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#include "blossom_sparse.h"

#define Q7 7
#define Q7_Q 16807
#define Q7_N 823543
#define Q7_P 21
#define MAX_R 256
#define MAX_E 320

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

static const int inv7[7] = {0, 1, 4, 5, 2, 3, 6};
static const uint8_t pair_i[Q7_P] = {0,0,0,0,0,0, 1,1,1,1,1, 2,2,2,2, 3,3,3, 4,4, 5};
static const uint8_t pair_j[Q7_P] = {1,2,3,4,5,6, 2,3,4,5,6, 3,4,5,6, 4,5,6, 5,6, 6};
static const int pow7[7] = {117649, 16807, 2401, 343, 49, 7, 1};

static uint8_t rs_words[Q7_Q][7];
static int rs_enc[Q7_Q], word_to_rs[Q7_N], word_d1_rs[Q7_N];
static uint16_t rs_fid[Q7_Q][Q7_P];
static int g_mode = 0; /* 0=2slice, 1=free, 2=box2, 3=plane */
static int rs_ok_list[Q7_Q], n_rs_ok = 0;
static uint8_t rs_ok[Q7_Q];

static inline int enc7(const uint8_t w[7]) {
    return (((((w[0]*7+w[1])*7+w[2])*7+w[3])*7+w[4])*7+w[5])*7+w[6];
}
static inline void dec7(int w, uint8_t out[7]) {
    for (int i = 6; i >= 0; i--) { out[i] = (uint8_t)(w % 7); w /= 7; }
}
static inline int face_id(const uint8_t w[7], int p) {
    int pi = pair_i[p], pj = pair_j[p], idx = 0;
    for (int k = 0; k < 7; k++) if (k != pi && k != pj) idx = idx * 7 + w[k];
    return idx;
}
static inline int dist7(const uint8_t a[7], const uint8_t b[7]) {
    return (a[0]!=b[0])+(a[1]!=b[1])+(a[2]!=b[2])+(a[3]!=b[3])+(a[4]!=b[4])+(a[5]!=b[5])+(a[6]!=b[6]);
}
static inline int is_r_ok(const uint8_t a[7]) {
    if (g_mode == 0) return a[6] <= 1;
    if (g_mode == 1) return 1;
    if (g_mode == 2) return a[5] <= 1 && a[6] <= 1;
    if (g_mode == 3) return a[5] == 0 && a[6] == 0;
    return 1;
}
static inline int is_e_ok(const uint8_t a[7]) {
    if (g_mode == 0) return a[6] <= 1;
    if (g_mode == 1) return 1;
    return a[5] <= 1 && a[6] <= 1;
}

static void precompute(void) {
    for (int i = 0; i < Q7_N; i++) { word_to_rs[i] = -1; word_d1_rs[i] = -1; }
    int idx = 0;
    for (int x0=0;x0<7;x0++) for (int x1=0;x1<7;x1++) for (int x2=0;x2<7;x2++)
    for (int x3=0;x3<7;x3++) for (int x4=0;x4<7;x4++) {
        int s0 = (x0+x1+x2+x3+x4)%7, s1 = (x1+2*x2+3*x3+4*x4)%7;
        int x6 = (5*s0 - s1 + 7)%7, x5 = (14 - s0 - x6)%7;
        uint8_t a[7] = {x0,x1,x2,x3,x4,x5,x6};
        memcpy(rs_words[idx], a, 7);
        int e = enc7(a); rs_enc[idx] = e; word_to_rs[e] = idx;
        for (int p = 0; p < Q7_P; p++) rs_fid[idx][p] = (uint16_t)face_id(a, p);
        idx++;
    }
    for (int i = 0; i < Q7_Q; i++) {
        int e = rs_enc[i]; const uint8_t *w = rs_words[i];
        for (int col = 0; col < 7; col++)
            for (int s = 0; s < 7; s++)
                if (s != w[col]) word_d1_rs[e + (s - w[col]) * pow7[col]] = i;
    }
    n_rs_ok = 0; memset(rs_ok, 0, Q7_Q);
    for (int i = 0; i < Q7_Q; i++)
        if (is_r_ok(rs_words[i])) { rs_ok[i] = 1; rs_ok_list[n_rs_ok++] = i; }
}

static int rn = 0, en = 0;
static int r_list[MAX_R], r_pos[Q7_Q];
static int e_list[MAX_E], e_pos[Q7_N];
static uint8_t f_in_R[Q7_P][Q7_Q], f_cnt_E[Q7_P][Q7_Q];
static int holes = 0, bad_d1_rs = 0, d1_pairs_E = 0;
static uint16_t nbr_e_cnt[Q7_Q];
static uint8_t d1_deg_E[Q7_N];
static uint32_t hole_list[Q7_P * MAX_R];
static int hole_pos_arr[Q7_P * Q7_Q], n_hole_list = 0;

static inline void hole_add(int p, int f) {
    int key = p * Q7_Q + f; if (hole_pos_arr[key] >= 0) return;
    hole_pos_arr[key] = n_hole_list; hole_list[n_hole_list++] = (uint32_t)key;
}
static inline void hole_rem(int p, int f) {
    int key = p * Q7_Q + f, idx = hole_pos_arr[key]; if (idx < 0) return;
    int last = (int)hole_list[--n_hole_list];
    hole_list[idx] = (uint32_t)last; hole_pos_arr[last] = idx; hole_pos_arr[key] = -1;
}
static void state_clear(void) {
    rn = en = 0;
    for (int i = 0; i < Q7_Q; i++) { r_pos[i] = -1; nbr_e_cnt[i] = 0; }
    memset(e_pos, -1, sizeof(e_pos));
    memset(f_in_R, 0, sizeof(f_in_R)); memset(f_cnt_E, 0, sizeof(f_cnt_E));
    memset(d1_deg_E, 0, sizeof(d1_deg_E)); memset(hole_pos_arr, -1, sizeof(hole_pos_arr));
    n_hole_list = holes = bad_d1_rs = d1_pairs_E = 0;
}
static inline void add_R(int r) {
    r_pos[r] = rn; r_list[rn++] = r;
    bad_d1_rs -= nbr_e_cnt[r];
    for (int p = 0; p < Q7_P; p++) {
        int f = rs_fid[r][p]; f_in_R[p][f] = 1;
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
    if (nb >= 0) { nbr_e_cnt[nb]++; if (r_pos[nb] < 0) bad_d1_rs++; }
    d1_pairs_E += d1_deg_E[w];
    for (int col = 0; col < 7; col++) {
        int orig = a[col];
        for (int s = 0; s < 7; s++) if (s != orig) d1_deg_E[w + (s - orig) * pow7[col]]++;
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
    if (nb >= 0) { nbr_e_cnt[nb]--; if (r_pos[nb] < 0) bad_d1_rs--; }
    for (int col = 0; col < 7; col++) {
        int orig = a[col];
        for (int s = 0; s < 7; s++) if (s != orig) d1_deg_E[w + (s - orig) * pow7[col]]--;
    }
    d1_pairs_E -= d1_deg_E[w];
    for (int p = 0; p < Q7_P; p++) {
        int f = face_id(a, p); f_cnt_E[p][f]--;
        if (f_in_R[p][f] && f_cnt_E[p][f] == 0) { holes++; hole_add(p, f); }
    }
}

static int rs_to_vid[Q7_Q];
static int compute_exact_matching(void) {
    int n_vid = en;
    memset(rs_to_vid, -1, sizeof(rs_to_vid));
    SpGraph g; spg_init(&g, en + 21 * en + 16, en * 25 + 64);
    uint8_t ec[MAX_E][7];
    for (int i = 0; i < en; i++) dec7(e_list[i], ec[i]);
    for (int i = 0; i < en; i++)
        for (int j = i + 1; j < en; j++)
            if (dist7(ec[i], ec[j]) == 2) spg_add_edge(&g, i, j);
    for (int i = 0; i < en; i++) {
        const uint8_t *a = ec[i];
        int s0 = 0, s1 = 0;
        for (int k = 0; k < 7; k++) { s0 += a[k]; s1 += k * a[k]; }
        s0 %= 7; s1 %= 7;
        for (int p = 0; p < Q7_P; p++) {
            int ci = pair_i[p], cj = pair_j[p];
            int dj = (((s1 - ci * s0) % 7 + 7) * inv7[cj - ci]) % 7;
            int di = (s0 - dj + 7) % 7;
            if (di == 0 || dj == 0) continue;
            uint8_t b[7]; memcpy(b, a, 7);
            b[ci] = (uint8_t)((a[ci] - di + 7) % 7);
            b[cj] = (uint8_t)((a[cj] - dj + 7) % 7);
            int r = word_to_rs[enc7(b)];
            if (r >= 0 && r_pos[r] < 0) {
                int vid = rs_to_vid[r];
                if (vid < 0) { vid = n_vid++; rs_to_vid[r] = vid; }
                spg_add_edge(&g, i, vid);
            }
        }
    }
    g.n = n_vid;
    int m = sp_blossom_max_matching(&g, NULL);
    spg_free(&g);
    return m;
}

static inline int pick_best_e(int p, int f) {
    int pi = pair_i[p], pj = pair_j[p];
    uint8_t bw[7]; int ff = f;
    for (int col = 6; col >= 0; col--) {
        if (col == pi || col == pj) continue;
        bw[col] = (uint8_t)(ff % 7); ff /= 7;
    }
    int best_w = -1, best_sc = -1000000;
    for (int pass = 0; pass < 2; pass++) {
        for (int si = 0; si < 7; si++) {
            bw[pi] = (uint8_t)si;
            for (int sj = 0; sj < 7; sj++) {
                bw[pj] = (uint8_t)sj;
                if (!is_e_ok(bw)) continue;
                int w = enc7(bw);
                if (word_to_rs[w] >= 0 || e_pos[w] >= 0) continue;
                int nb = word_d1_rs[w];
                int bad = (nb >= 0 && r_pos[nb] < 0);
                if (pass == 0 && (bad || d1_deg_E[w] > 0)) continue;
                int gain = 0;
                for (int q = 0; q < Q7_P; q++) {
                    int fq = face_id(bw, q);
                    if (f_in_R[q][fq] && f_cnt_E[q][fq] == 0) gain++;
                }
                int sc = gain * 24 - bad * 120 - d1_deg_E[w] * 90 + rng_int(5);
                if (sc > best_sc) { best_sc = sc; best_w = w; }
            }
        }
        if (best_w >= 0) break;
    }
    return best_w;
}

static int pick_good_new_R(void) {
    int best_r = -1, best_sc = -1000000;
    for (int t = 0; t < 30; t++) {
        int base_r = r_list[rng_int(rn)];
        const uint8_t *bw = rs_words[base_r];
        int i = rng_int(7), j, k;
        do { j = rng_int(7); } while (j == i);
        do { k = rng_int(7); } while (k == i || k == j);
        int di = 1 + rng_int(6);
        int dk = ((((j - i) * di) % 7 + 7) * inv7[(k - j + 7) % 7]) % 7;
        int dj = (14 - di - dk) % 7;
        if (dj == 0 || dk == 0) continue;
        uint8_t cand[7]; memcpy(cand, bw, 7);
        cand[i] = (uint8_t)((cand[i] + di) % 7);
        cand[j] = (uint8_t)((cand[j] + dj) % 7);
        cand[k] = (uint8_t)((cand[k] + dk) % 7);
        int r = word_to_rs[enc7(cand)];
        if (r < 0 || !rs_ok[r] || r_pos[r] >= 0) continue;
        int cov = 0;
        for (int p = 0; p < Q7_P; p++) if (f_cnt_E[p][rs_fid[r][p]] > 0) cov++;
        int sc = cov * 20 + nbr_e_cnt[r] * 40 + rng_int(5);
        if (sc > best_sc) { best_sc = sc; best_r = r; }
    }
    if (best_r >= 0) return best_r;
    for (int t = 0; t < 20; t++) {
        int r = rs_ok_list[rng_int(n_rs_ok)];
        if (r_pos[r] < 0) return r;
    }
    return -1;
}

static int best_M[30];
static int best_R_for_c[30];
static double best_ratio_overall = 0.0;
static const char *g_mode_name = "box2";
static const char *g_outdir = ".";

static void maybe_record(void) {
    if (holes != 0 || bad_d1_rs != 0 || d1_pairs_E != 0) return;
    int c = en - rn;
    if (c < 7 || c > 28) return;
    if (rn <= best_R_for_c[c]) return;
    int M = compute_exact_matching();
    if (M > best_M[c] || rn > best_R_for_c[c]) {
        if (M > best_M[c]) best_M[c] = M;
        if (rn > best_R_for_c[c]) best_R_for_c[c] = rn;
        double rat = (double)M / c;
        if (rat > best_ratio_overall) best_ratio_overall = rat;
        int D_RS = c + 2 * rn;
        printf("  [NEW] q=7 %-6s c=%2d |R|=%2d |E|=%2d D_RS=%3d M=%2d M/c=%.5f ub=%.5f\n",
               g_mode_name, c, rn, en, D_RS, M, rat, (double)(c + D_RS) / (2.0 * c));
        fflush(stdout);
        char path[512];
        snprintf(path, sizeof(path), "%s/q7_%s_c%02d_R%03d_D%03d_M%03d.txt",
                 g_outdir, g_mode_name, c, rn, D_RS, M);
        FILE *fp = fopen(path, "w");
        if (fp) {
            fprintf(fp, "# q=7 c=%d R=%d E=%d D_RS=%d M=%d mode=%s\n", c, rn, en, D_RS, M, g_mode_name);
            for (int i = 0; i < rn; i++) {
                const uint8_t *w = rs_words[r_list[i]];
                fprintf(fp, "R %d %d %d %d %d %d %d\n", w[0],w[1],w[2],w[3],w[4],w[5],w[6]);
            }
            for (int i = 0; i < en; i++) {
                uint8_t w[7]; dec7(e_list[i], w);
                fprintf(fp, "E %d %d %d %d %d %d %d\n", w[0],w[1],w[2],w[3],w[4],w[5],w[6]);
            }
            fclose(fp);
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 7) {
        fprintf(stderr, "Usage: %s <mode> <r_min> <r_max> <secs> <seed> <outdir>\n", argv[0]);
        return 1;
    }
    g_mode_name = argv[1];
    int r_min = atoi(argv[2]), r_max = atoi(argv[3]);
    double secs = atof(argv[4]);
    rng_state = strtoull(argv[5], NULL, 10);
    g_outdir = argv[6];

    if (strcmp(g_mode_name, "2slice") == 0) g_mode = 0;
    else if (strcmp(g_mode_name, "free") == 0) g_mode = 1;
    else if (strcmp(g_mode_name, "box2") == 0) g_mode = 2;
    else if (strcmp(g_mode_name, "plane") == 0) g_mode = 3;
    else { fprintf(stderr, "Bad mode\n"); return 1; }

    precompute();
    memset(best_M, -1, sizeof(best_M));
    memset(best_R_for_c, -1, sizeof(best_R_for_c));

    double t0 = now_sec();
    int run = 0;
    int64_t steps_tot = 0;
    while (now_sec() - t0 < secs) {
        state_clear();
        int r_tgt = r_min + rng_int(r_max - r_min + 1);
        int r0 = rs_ok_list[rng_int(n_rs_ok)];
        /* Seed with shadow-ball cluster of a single e0 at d=1 from r0 (huge hole packing!) */
        if (run % 2 == 0) {
            const uint8_t *w0 = rs_words[r0];
            add_R(r0);
            int col = rng_int(g_mode == 3 ? 5 : 7);
            uint8_t e0[7]; memcpy(e0, w0, 7);
            e0[col] = (uint8_t)((e0[col] + 1 + rng_int(6)) % 7);
            if (is_e_ok(e0)) {
                int s0 = 0, s1 = 0;
                for (int k = 0; k < 7; k++) { s0 += e0[k]; s1 += k * e0[k]; }
                s0 %= 7; s1 %= 7;
                for (int p = 0; p < Q7_P && rn < r_tgt; p++) {
                    int ci = pair_i[p], cj = pair_j[p];
                    int dj = (((s1 - ci * s0) % 7 + 7) * inv7[cj - ci]) % 7;
                    int di = (s0 - dj + 7) % 7;
                    if (di == 0 || dj == 0) continue;
                    uint8_t b[7]; memcpy(b, e0, 7);
                    b[ci] = (uint8_t)((e0[ci] - di + 7) % 7);
                    b[cj] = (uint8_t)((e0[cj] - dj + 7) % 7);
                    int r = word_to_rs[enc7(b)];
                    if (r >= 0 && rs_ok[r] && r_pos[r] < 0) add_R(r);
                }
            }
        } else {
            add_R(r0);
        }
        while (rn < r_tgt) {
            int r = pick_good_new_R();
            if (r < 0) break;
            add_R(r);
        }
        /* Greedily cover all holes! */
        while (holes > 0 && en < MAX_E - 2) {
            int key = (int)hole_list[rng_int(n_hole_list)];
            int w = pick_best_e(key / Q7_Q, key % Q7_Q);
            if (w < 0) break;
            add_E(w);
        }
        maybe_record();

        /* SA phase: aggressively reduce |E| while keeping validity, plus swap R and E */
        int steps = 80000;
        for (int step = 0; step < steps; step++) {
            /* If valid, try to drop a redundant e in E first! */
            if (holes == 0 && bad_d1_rs == 0 && d1_pairs_E == 0) {
                maybe_record();
                int dropped = 0;
                for (int i = 0; i < en; i++) {
                    int w = e_list[i];
                    rem_E(w);
                    if (holes == 0 && bad_d1_rs == 0 && d1_pairs_E == 0) {
                        dropped = 1; maybe_record(); break;
                    }
                    add_E(w);
                }
                if (dropped) { steps_tot++; continue; }
                /* If can't drop, try adding 1 dense R word without adding E? or swap R + maybe shrink E */
                if (en - rn > 28) {
                    int w = e_list[rng_int(en)];
                    rem_E(w);
                } else {
                    int r_rem = r_list[rng_int(rn)];
                    if (nbr_e_cnt[r_rem] == 0) {
                        rem_R(r_rem);
                        int r_add = pick_good_new_R();
                        if (r_add < 0 || r_add == r_rem) add_R(r_rem);
                        else {
                            add_R(r_add);
                            if (holes > 0) { rem_R(r_add); add_R(r_rem); }
                        }
                    }
                }
                steps_tot++; continue;
            }
            /* Invalid: repair holes & conflicts, trying to keep |E| - |R| <= 28! */
            double frac = (double)step / steps;
            double temp = 4.0 * pow(0.05 / 4.0, frac);
            int c = en - rn;
            int pen = holes + 4 * bad_d1_rs + 4 * d1_pairs_E + (c > 28 ? 3 * (c - 28) : 0);

            if (c > 28 && en > rn + 7 && rng_d() < 0.35) {
                int w = e_list[rng_int(en)];
                rem_E(w);
                int npen = holes + 4 * bad_d1_rs + 4 * d1_pairs_E + ((en - rn) > 28 ? 3 * ((en - rn) - 28) : 0);
                if (npen > pen && rng_d() >= exp(-(double)(npen - pen) / temp)) add_E(w);
            } else if (rng_d() < 0.75 && en > 0) {
                int e_rem = -1;
                if (bad_d1_rs > 0 && rng_d() < 0.6) {
                    for (int t = 0; t < 8; t++) {
                        int cd = e_list[rng_int(en)], nb = word_d1_rs[cd];
                        if (nb >= 0 && r_pos[nb] < 0) { e_rem = cd; break; }
                    }
                }
                if (e_rem < 0 && d1_pairs_E > 0 && rng_d() < 0.6) {
                    for (int t = 0; t < 8; t++) {
                        int cd = e_list[rng_int(en)];
                        if (d1_deg_E[cd] > 0) { e_rem = cd; break; }
                    }
                }
                if (e_rem < 0) e_rem = e_list[rng_int(en)];
                rem_E(e_rem);
                int e_add = (n_hole_list > 0) ? pick_best_e((int)hole_list[rng_int(n_hole_list)] / Q7_Q,
                                                            (int)hole_list[rng_int(n_hole_list)] % Q7_Q) : -1;
                if (e_add < 0 || e_pos[e_add] >= 0 || word_to_rs[e_add] >= 0) add_E(e_rem);
                else {
                    add_E(e_add);
                    int npen = holes + 4 * bad_d1_rs + 4 * d1_pairs_E + ((en - rn) > 28 ? 3 * ((en - rn) - 28) : 0);
                    if (npen > pen && rng_d() >= exp(-(double)(npen - pen) / temp)) {
                        rem_E(e_add); add_E(e_rem);
                    }
                }
            } else if (rn > 0) {
                int r_rem = r_list[rng_int(rn)];
                if (nbr_e_cnt[r_rem] > 0 && rng_d() < 0.8) { steps_tot++; continue; }
                rem_R(r_rem);
                int r_add = pick_good_new_R();
                if (r_add < 0 || r_add == r_rem) add_R(r_rem);
                else {
                    add_R(r_add);
                    int npen = holes + 4 * bad_d1_rs + 4 * d1_pairs_E + ((en - rn) > 28 ? 3 * ((en - rn) - 28) : 0);
                    if (npen > pen && rng_d() >= exp(-(double)(npen - pen) / temp)) {
                        rem_R(r_add); add_R(r_rem);
                    }
                }
            }
            steps_tot++;
        }
        run++;
    }
    printf("=== DONE minc q=7 %-6s r=[%d,%d] runs=%d steps=%lld best_M/c=%.5f time=%.2fs ===\n",
           g_mode_name, r_min, r_max, run, (long long)steps_tot, best_ratio_overall, now_sec() - t0);
    for (int c = 7; c <= 28; c++) {
        if (best_R_for_c[c] >= 0)
            printf("  c=%2d: max_R=%2d D_RS=%3d max_M=%2d M/c=%.5f\n",
                   c, best_R_for_c[c], c + 2 * best_R_for_c[c], best_M[c], (double)best_M[c] / c);
    }
    return 0;
}
