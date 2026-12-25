/*
 * search_q7_fixed.c -- Targeted fixed-|R| (and grow-from-R) SA search in [7]^7
 * around C_RS, specifically testing whether |R| > 5 (and |R| >= c_T!) can be
 * achieved for c_T in [7, 28].
 *
 * Also adds a "2-slice trade" initializer and strict |R| >= r_min floor.
 *
 * Compile: gcc -O3 -Wall -Wextra search_q7_fixed.c -lm -o search_q7_fixed
 * Usage:   ./search_q7_fixed <mode> <c_T> <target_R> <secs> <seed> <outdir>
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
#define MAX_R 512
#define MAX_E 600

static uint64_t rng_state;
static inline uint64_t rng_u64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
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
static int rs_enc[Q7_Q];
static int word_to_rs[Q7_N];
static int word_d1_rs[Q7_N];
static uint16_t rs_fid[Q7_Q][Q7_P];

/* Mode: 0=2slice(x6<=1), 1=free, 2=3slice(x6<=2), 3=box2(x5<=1,x6<=1), 4=1slice(x6=0,E:x6<=1), 5=linebox(x4<=1,x5<=1,x6<=1) */
static int g_mode = 0;
static int rs_allowed_list[Q7_Q], n_rs_allowed = 0;
static uint8_t rs_allowed[Q7_Q];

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
    if (g_mode == 2) return a[6] <= 2;
    if (g_mode == 3) return a[5] <= 1 && a[6] <= 1;
    if (g_mode == 4) return a[6] == 0;
    if (g_mode == 5) return a[4] <= 1 && a[5] <= 1 && a[6] <= 1;
    if (g_mode == 6) return a[5] == 0 && a[6] == 0;
    return 1;
}
static inline int is_e_ok(const uint8_t a[7]) {
    if (g_mode == 0) return a[6] <= 1;
    if (g_mode == 1) return 1;
    if (g_mode == 2) return a[6] <= 2;
    if (g_mode == 3) return a[5] <= 1 && a[6] <= 1;
    if (g_mode == 4) return a[6] <= 1;
    if (g_mode == 5) return a[4] <= 1 && a[5] <= 1 && a[6] <= 1;
    if (g_mode == 6) return a[5] <= 1 && a[6] <= 1;
    return 1;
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
    n_rs_allowed = 0; memset(rs_allowed, 0, Q7_Q);
    for (int i = 0; i < Q7_Q; i++)
        if (is_r_ok(rs_words[i])) { rs_allowed[i] = 1; rs_allowed_list[n_rs_allowed++] = i; }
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
    int key = p * Q7_Q + f;
    if (hole_pos_arr[key] >= 0) return;
    hole_pos_arr[key] = n_hole_list; hole_list[n_hole_list++] = (uint32_t)key;
}
static inline void hole_rem(int p, int f) {
    int key = p * Q7_Q + f, idx = hole_pos_arr[key];
    if (idx < 0) return;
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
                int sc = gain * 20 - bad * 100 - d1_deg_E[w] * 80 + rng_int(6);
                if (sc > best_sc) { best_sc = sc; best_w = w; }
            }
        }
        if (best_w >= 0) break;
    }
    return best_w;
}

static int pick_good_new_R(void) {
    int best_r = -1, best_sc = -1000000;
    for (int t = 0; t < 24; t++) {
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
        if (r < 0 || !rs_allowed[r] || r_pos[r] >= 0) continue;
        int cov = 0;
        for (int p = 0; p < Q7_P; p++) if (f_cnt_E[p][rs_fid[r][p]] > 0) cov++;
        int sc = cov * 20 + nbr_e_cnt[r] * 40 + rng_int(6);
        if (sc > best_sc) { best_sc = sc; best_r = r; }
    }
    if (best_r >= 0) return best_r;
    for (int t = 0; t < 20; t++) {
        int r = rs_allowed_list[rng_int(n_rs_allowed)];
        if (r_pos[r] < 0) return r;
    }
    return -1;
}

static void save_w(const char *outdir, const char *mode, int c, int M) {
    int D_RS = c + 2 * rn;
    char path[512];
    snprintf(path, sizeof(path), "%s/q7_%s_c%02d_R%03d_D%03d_M%03d.txt", outdir, mode, c, rn, D_RS, M);
    FILE *fp = fopen(path, "w"); if (!fp) return;
    fprintf(fp, "# q=7 c=%d R=%d E=%d D_RS=%d M=%d mode=%s\n", c, rn, en, D_RS, M, mode);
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

int main(int argc, char **argv) {
    if (argc < 7) {
        fprintf(stderr, "Usage: %s <mode> <c_T> <target_R> <secs> <seed> <outdir>\n", argv[0]);
        return 1;
    }
    const char *mode = argv[1];
    int c = atoi(argv[2]);
    int target_R = atoi(argv[3]);
    double secs = atof(argv[4]);
    uint64_t seed = strtoull(argv[5], NULL, 10);
    const char *outdir = argv[6];

    if (strcmp(mode, "2slice") == 0) g_mode = 0;
    else if (strcmp(mode, "free") == 0) g_mode = 1;
    else if (strcmp(mode, "3slice") == 0) g_mode = 2;
    else if (strcmp(mode, "box2") == 0) g_mode = 3;
    else if (strcmp(mode, "1slice") == 0) g_mode = 4;
    else if (strcmp(mode, "box3") == 0) g_mode = 5;
    else if (strcmp(mode, "plane") == 0) g_mode = 6;
    else { fprintf(stderr, "Bad mode\n"); return 1; }

    rng_state = seed ? seed : 1ULL;
    precompute();
    int target_E = target_R + c;
    double t0 = now_sec();
    int best_pen = 1000000, best_h = 1000000, found = 0;
    int run = 0;
    int64_t steps_tot = 0;

    while (now_sec() - t0 < secs && !found) {
        state_clear();
        /* Init R as a tight distance-3 cluster (or line + extensions) */
        int init_kind = run % 3;
        int r0 = rs_allowed_list[rng_int(n_rs_allowed)];
        if (init_kind == 0) {
            /* Start with a 7-word line (4 coords fixed) if target_R >= 7 */
            const uint8_t *w0 = rs_words[r0];
            for (int i = 0; i < n_rs_allowed && rn < target_R; i++) {
                int r = rs_allowed_list[i];
                if (rs_words[r][0]==w0[0] && rs_words[r][1]==w0[1] && rs_words[r][2]==w0[2] && rs_words[r][3]==w0[3])
                    add_R(r);
            }
        } else {
            add_R(r0);
        }
        while (rn < target_R) {
            int r = pick_good_new_R();
            if (r < 0) break;
            add_R(r);
        }
        /* Seed E with x6-flips if 2slice/box2/box3 */
        if (g_mode == 0 || g_mode == 3 || g_mode == 5) {
            for (int i = 0; i < rn && en < target_E; i++) {
                uint8_t b[7]; memcpy(b, rs_words[r_list[i]], 7);
                b[6] = (uint8_t)(1 - b[6]);
                int w = enc7(b);
                if (word_to_rs[w] < 0 && e_pos[w] < 0 && d1_deg_E[w] == 0) add_E(w);
            }
        }
        while (en < target_E) {
            int w = -1;
            if (n_hole_list > 0) {
                int key = (int)hole_list[rng_int(n_hole_list)];
                w = pick_best_e(key / Q7_Q, key % Q7_Q);
            }
            if (w < 0) {
                int r = r_list[rng_int(rn)];
                uint8_t b[7]; memcpy(b, rs_words[r], 7);
                int col = rng_int(7); b[col] = (uint8_t)((b[col] + 1 + rng_int(6)) % 7);
                w = enc7(b);
                if (!is_e_ok(b) || word_to_rs[w] >= 0 || e_pos[w] >= 0) continue;
            }
            add_E(w);
        }

        double T0 = 6.0, T1 = 0.05;
        int steps = 100000;
        for (int step = 0; step < steps; step++) {
            int pen = holes + 4 * bad_d1_rs + 4 * d1_pairs_E;
            if (pen < best_pen) { best_pen = pen; best_h = holes; }
            if (holes == 0 && bad_d1_rs == 0 && d1_pairs_E == 0) {
                int M = compute_exact_matching();
                found = 1;
                int D_RS = c + 2 * rn;
                printf("FOUND q=7 %-7s c=%2d |R|=%3d |E|=%3d D_RS=%3d M=%3d (M/c=%.4f, ub=%.4f) run=%d step=%d t=%.2fs\n",
                       mode, c, rn, en, D_RS, M, (double)M/c, (double)(c+D_RS)/(2.0*c), run, step, now_sec()-t0);
                fflush(stdout);
                save_w(outdir, mode, c, M);
                break;
            }
            double frac = (double)step / steps;
            double temp = T0 * pow(T1 / T0, frac);
            double cur = -pen;

            if (rng_d() < 0.78) {
                int e_rem = -1;
                if (bad_d1_rs > 0 && rng_d() < 0.65) {
                    for (int t = 0; t < 10; t++) {
                        int cd = e_list[rng_int(en)], nb = word_d1_rs[cd];
                        if (nb >= 0 && r_pos[nb] < 0) { e_rem = cd; break; }
                    }
                }
                if (e_rem < 0 && d1_pairs_E > 0 && rng_d() < 0.65) {
                    for (int t = 0; t < 10; t++) {
                        int cd = e_list[rng_int(en)];
                        if (d1_deg_E[cd] > 0) { e_rem = cd; break; }
                    }
                }
                if (e_rem < 0) e_rem = e_list[rng_int(en)];
                rem_E(e_rem);
                int e_add = -1;
                if (n_hole_list > 0) {
                    int key = (int)hole_list[rng_int(n_hole_list)];
                    e_add = pick_best_e(key / Q7_Q, key % Q7_Q);
                }
                if (e_add < 0 || e_pos[e_add] >= 0 || word_to_rs[e_add] >= 0) add_E(e_rem);
                else {
                    add_E(e_add);
                    int npen = holes + 4 * bad_d1_rs + 4 * d1_pairs_E;
                    if (npen <= pen || rng_d() < exp((-npen - cur) / temp)) {
                        /* accept */
                    } else { rem_E(e_add); add_E(e_rem); }
                }
            } else {
                int r_rem = r_list[rng_int(rn)];
                if (nbr_e_cnt[r_rem] > 0 && rng_d() < 0.8) { steps_tot++; continue; }
                rem_R(r_rem);
                int r_add = pick_good_new_R();
                if (r_add < 0 || r_add == r_rem) add_R(r_rem);
                else {
                    add_R(r_add);
                    int npen = holes + 4 * bad_d1_rs + 4 * d1_pairs_E;
                    if (npen <= pen || rng_d() < exp((-npen - cur) / temp)) {
                        /* accept */
                    } else { rem_R(r_add); add_R(r_rem); }
                }
            }
            steps_tot++;
        }
        run++;
    }
    if (!found) {
        printf("MISS  q=7 %-7s c=%2d |R|=%3d |E|=%3d best_pen=%3d (best_h=%d) runs=%d steps=%lld t=%.2fs\n",
               mode, c, target_R, target_E, best_pen, best_h, run, (long long)steps_tot, now_sec()-t0);
    }
    return 0;
}
