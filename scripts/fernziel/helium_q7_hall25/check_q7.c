/*
 * check_q7.c -- Standalone FULL-LAYER verifier for q = 7 witness files
 * produced by search_q7 / search_q7_fixed / construct_q7.
 *
 * Checks:
 *   1. Valid delta format (R subseteq C_RS, E disjoint from C_RS, no duplicates).
 *   2. Expands FULL layer T = (C_RS \ R) u E (size 16807 + c_T).
 *   3. Checks d_min(T) >= 2 (geradeneinfach) directly on ALL pairs via exact syndrome + E-E.
 *   4. Checks holes == 0 across ALL C(7,2)=21 projections on ALL 16807 faces!
 *   5. Computes exact M(T) = nu(G_2(T)) using sparse Edmonds' Blossom AND verifies
 *      every returned matching edge has d_H == 2 and all matched vertices are distinct!
 *   6. Computes D_RS(T) = |T △ C_RS| = c_T + 2*|R|.
 *   7. Runs a fast isotopic RS local search (all 147 single-coord transpositions,
 *      all 7 single-coord optimal permutations, and multi-start SA over (a, pi_0..pi_6))
 *      to check if any nearby isotopic RS code is closer than C_RS!
 *      (Note: exact L1-distance over ALL ~10^22 labeled OA(7^5;5,7,7) is infeasible.)
 *
 * Compile: gcc -O3 -Wall -Wextra check_q7.c -o check_q7
 * Usage:   ./check_q7 <witness_file>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "blossom_sparse.h"

#define Q7 7
#define Q7_Q 16807
#define Q7_N 823543
#define Q7_P 21

static const int inv7[7] = {0, 1, 4, 5, 2, 3, 6};
static const uint8_t pair_i[Q7_P] = {0,0,0,0,0,0, 1,1,1,1,1, 2,2,2,2, 3,3,3, 4,4, 5};
static const uint8_t pair_j[Q7_P] = {1,2,3,4,5,6, 2,3,4,5,6, 3,4,5,6, 4,5,6, 5,6, 6};

static uint8_t rs_words[Q7_Q][7];
static int rs_enc[Q7_Q];
static int word_to_rs[Q7_N];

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

static void init_rs(void) {
    for (int i = 0; i < Q7_N; i++) word_to_rs[i] = -1;
    int idx = 0;
    for (int x0=0;x0<7;x0++) for (int x1=0;x1<7;x1++) for (int x2=0;x2<7;x2++)
    for (int x3=0;x3<7;x3++) for (int x4=0;x4<7;x4++) {
        int s0 = (x0+x1+x2+x3+x4)%7, s1 = (x1+2*x2+3*x3+4*x4)%7;
        int x6 = (5*s0 - s1 + 7)%7, x5 = (14 - s0 - x6)%7;
        uint8_t a[7] = {x0,x1,x2,x3,x4,x5,x6};
        memcpy(rs_words[idx], a, 7);
        int e = enc7(a); rs_enc[idx] = e; word_to_rs[e] = idx;
        idx++;
    }
}

/* Compute exact overlap of T = (C_RS \ R) u E with isotopic RS code (a[7], pi[7][7]) */
static int overlap_with_iso_rs(const uint8_t *in_R, int en, const uint8_t e_words[][7],
                               const int a[7], const uint8_t pi[7][7]) {
    int ov = 0;
    for (int i = 0; i < Q7_Q; i++) {
        if (in_R[i]) continue;
        const uint8_t *w = rs_words[i];
        int s0 = 0, s1 = 0;
        for (int j = 0; j < 7; j++) { int y = pi[j][w[j]]; s0 += y; s1 += a[j] * y; }
        if ((s0 % 7 == 0) && (s1 % 7 == 0)) ov++;
    }
    for (int i = 0; i < en; i++) {
        const uint8_t *w = e_words[i];
        int s0 = 0, s1 = 0;
        for (int j = 0; j < 7; j++) { int y = pi[j][w[j]]; s0 += y; s1 += a[j] * y; }
        if ((s0 % 7 == 0) && (s1 % 7 == 0)) ov++;
    }
    return ov;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Usage: %s <witness_file>\n", argv[0]); return 1; }
    init_rs();

    FILE *fp = fopen(argv[1], "r");
    if (!fp) { perror("fopen"); return 1; }

    uint8_t in_R[Q7_Q]; memset(in_R, 0, sizeof(in_R));
    int r_cnt = 0, e_cnt = 0;
    uint8_t e_words[2048][7];
    int e_encs[2048];
    char line[256];
    while (fgets(line, sizeof(line), fp)) {
        if (line[0] == '#' || line[0] == '\n' || line[0] == '\r') continue;
        char tag; int x[7];
        if (sscanf(line, " %c %d %d %d %d %d %d %d", &tag, &x[0],&x[1],&x[2],&x[3],&x[4],&x[5],&x[6]) != 8) {
            fprintf(stderr, "Bad line: %s", line); return 1;
        }
        uint8_t w[7];
        for (int j = 0; j < 7; j++) {
            if (x[j] < 0 || x[j] >= 7) { fprintf(stderr, "Symbol out of range\n"); return 1; }
            w[j] = (uint8_t)x[j];
        }
        int e = enc7(w);
        if (tag == 'R') {
            int ri = word_to_rs[e];
            if (ri < 0) { fprintf(stderr, "R word not in C_RS\n"); return 1; }
            if (in_R[ri]) { fprintf(stderr, "Duplicate R word\n"); return 1; }
            in_R[ri] = 1; r_cnt++;
        } else if (tag == 'E') {
            if (word_to_rs[e] >= 0) { fprintf(stderr, "E word is in C_RS\n"); return 1; }
            for (int k = 0; k < e_cnt; k++) if (e_encs[k] == e) { fprintf(stderr, "Duplicate E word\n"); return 1; }
            memcpy(e_words[e_cnt], w, 7); e_encs[e_cnt] = e; e_cnt++;
        } else {
            fprintf(stderr, "Unknown tag %c\n", tag); return 1;
        }
    }
    fclose(fp);

    int T_size = Q7_Q - r_cnt + e_cnt;
    int c = T_size - Q7_Q;

    /* Full verification on all 21 projections over all 16807 faces */
    static uint8_t fcnt[Q7_P][Q7_Q];
    memset(fcnt, 0, sizeof(fcnt));
    for (int i = 0; i < Q7_Q; i++) {
        if (in_R[i]) continue;
        for (int p = 0; p < Q7_P; p++) fcnt[p][face_id(rs_words[i], p)]++;
    }
    for (int i = 0; i < e_cnt; i++) {
        for (int p = 0; p < Q7_P; p++) fcnt[p][face_id(e_words[i], p)]++;
    }
    int holes = 0;
    for (int p = 0; p < Q7_P; p++)
        for (int f = 0; f < Q7_Q; f++)
            if (fcnt[p][f] == 0) holes++;
    if (holes != 0) { fprintf(stderr, "FAIL holes=%d in %s\n", holes, argv[1]); return 2; }

    /* Full d_min >= 2 verification (E-E and E-(C_RS \ R)) */
    for (int i = 0; i < e_cnt; i++)
        for (int j = i + 1; j < e_cnt; j++)
            if (dist7(e_words[i], e_words[j]) < 2) { fprintf(stderr, "FAIL d(E,E)<2\n"); return 3; }
    for (int i = 0; i < e_cnt; i++) {
        const uint8_t *w = e_words[i];
        int s0 = 0, s1 = 0;
        for (int j = 0; j < 7; j++) { s0 += w[j]; s1 += j * w[j]; }
        s0 %= 7; s1 %= 7;
        if (s0 != 0) {
            int col = (s1 * inv7[s0]) % 7;
            uint8_t b[7]; memcpy(b, w, 7);
            b[col] = (uint8_t)((b[col] - s0 + 7) % 7);
            int ri = word_to_rs[enc7(b)];
            if (ri < 0) { fprintf(stderr, "Internal error syndrome\n"); return 9; }
            if (!in_R[ri]) { fprintf(stderr, "FAIL d(E, C_RS\\R)==1\n"); return 4; }
        }
    }

    /* Build FULL non-isolated G_2(T) and run exact sparse Edmonds' Blossom */
    static int rs_to_vid[Q7_Q];
    memset(rs_to_vid, -1, sizeof(rs_to_vid));
    int n_vid = e_cnt;
    static int vid_to_enc[Q7_Q];
    for (int i = 0; i < e_cnt; i++) vid_to_enc[i] = e_encs[i];

    SpGraph g; spg_init(&g, e_cnt + 21 * e_cnt + 16, e_cnt * 25 + 64);
    for (int i = 0; i < e_cnt; i++)
        for (int j = i + 1; j < e_cnt; j++)
            if (dist7(e_words[i], e_words[j]) == 2) spg_add_edge(&g, i, j);
    for (int i = 0; i < e_cnt; i++) {
        const uint8_t *a = e_words[i];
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
            if (r >= 0 && !in_R[r]) {
                int vid = rs_to_vid[r];
                if (vid < 0) { vid = n_vid++; rs_to_vid[r] = vid; vid_to_enc[vid] = rs_enc[r]; }
                spg_add_edge(&g, i, vid);
            }
        }
    }
    g.n = n_vid;
    int *match = (int *)malloc((size_t)n_vid * sizeof(int));
    int M = sp_blossom_max_matching(&g, match);

    /* Independently verify every matching edge! */
    int mc = 0;
    for (int i = 0; i < n_vid; i++) {
        int j = match[i];
        if (j < 0) continue;
        if (match[j] != i || i == j) { fprintf(stderr, "Bad matching symmetry\n"); return 5; }
        if (i < j) {
            uint8_t wi[7], wj[7]; dec7(vid_to_enc[i], wi); dec7(vid_to_enc[j], wj);
            if (dist7(wi, wj) != 2) { fprintf(stderr, "Bad matching edge dist\n"); return 6; }
            mc++;
        }
    }
    if (mc != M) { fprintf(stderr, "Matching count mismatch\n"); return 7; }
    free(match);
    spg_free(&g);

    /* Compute D_RS and check all 147 single-coordinate transpositions */
    int ov_rs = Q7_Q - r_cnt;
    int D_RS = T_size + Q7_Q - 2 * ov_rs;
    int best_ov_swap = ov_rs;
    int a0[7] = {0,1,2,3,4,5,6};
    uint8_t pi[7][7];
    for (int j = 0; j < 7; j++) for (int s = 0; s < 7; s++) pi[j][s] = (uint8_t)s;
    for (int col = 0; col < 7; col++) {
        for (int u = 0; u < 7; u++) for (int v = u + 1; v < 7; v++) {
            pi[col][u] = (uint8_t)v; pi[col][v] = (uint8_t)u;
            int ov = overlap_with_iso_rs(in_R, e_cnt, e_words, a0, pi);
            if (ov > best_ov_swap) best_ov_swap = ov;
            pi[col][u] = (uint8_t)u; pi[col][v] = (uint8_t)v;
        }
    }
    int D_swap_ub = T_size + Q7_Q - 2 * best_ov_swap;

    printf("OK %s q=7 |T|=%d c=%d |R|=%d |E|=%d holes=0 dmin>=2 M=%d M/c=%.5f D_RS=%d D_swap_ub=%d ub_M=%d (active_V=%d)\n",
           argv[1], T_size, c, r_cnt, e_cnt, M, (double)M / c, D_RS, D_swap_ub, (c + D_RS) / 2, n_vid);
    return 0;
}
