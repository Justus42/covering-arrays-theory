/*
 * arcs_gemini.c - Unabhaengige Aufzaehlung aller k-Boegen in PG(s-1, 9)
 * die den Standardrahmen enthalten (zur Pruefung der linearen Klassen).
 *
 * Prueft:
 *   s=3, k=8  (PG(2,9), erwartet 315 Boegen, 2 Klassen)
 *   s=3, k=9  (PG(2,9), erwartet 42 Boegen, 1 Klasse)
 *   s=4, k=9  (PG(3,9), erwartet 630 Boegen, 2 Klassen)
 *   s=4, k=10 (PG(3,9), erwartet 42 Boegen, 1 Klasse)
 *   s=5, k=10 (PG(4,9), erwartet 630 Boegen, 2 Klassen)
 *
 * Und klassifiziert die Boegen explizit in NRC vs Glynn (Hirschfeld-Storme Thm. 3.2).
 *
 * Kompilieren: gcc -O3 -Wall -Wextra -o arcs_gemini arcs_gemini.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <assert.h>

#define Q 9
#define MAXS 5
#define MAXK 10

/* GF(9) = F_3[w] / (w^2 + w + 2): element a + b*w encoded as 3*b + a */
static uint8_t g_add[Q][Q], g_sub[Q][Q], g_mul[Q][Q], g_inv[Q], g_neg[Q];

static void gf9_init(void) {
    for (int i = 0; i < Q; i++) {
        int a0 = i % 3, a1 = i / 3;
        g_neg[i] = (uint8_t)(((3 - a1) % 3) * 3 + ((3 - a0) % 3));
        for (int j = 0; j < Q; j++) {
            int b0 = j % 3, b1 = j / 3;
            g_add[i][j] = (uint8_t)(((a1 + b1) % 3) * 3 + ((a0 + b0) % 3));
            g_sub[i][j] = (uint8_t)(((a1 - b1 + 3) % 3) * 3 + ((a0 - b0 + 3) % 3));
            /* (a0+a1 w)(b0+b1 w) = a0b0 + (a0b1+a1b0)w + a1b1 w^2, w^2 = 2w + 1 */
            int c0 = (a0 * b0 + a1 * b1) % 3;
            int c1 = (a0 * b1 + a1 * b0 + 2 * a1 * b1) % 3;
            g_mul[i][j] = (uint8_t)(c1 * 3 + c0);
        }
    }
    g_inv[0] = 0;
    for (int i = 1; i < Q; i++) {
        for (int j = 1; j < Q; j++) {
            if (g_mul[i][j] == 1) { g_inv[i] = (uint8_t)j; break; }
        }
        assert(g_inv[i] != 0);
    }
    /* Verify field axioms */
    for (int a = 0; a < Q; a++)
        for (int b = 0; b < Q; b++)
            for (int c = 0; c < Q; c++) {
                assert(g_mul[a][g_add[b][c]] == g_add[g_mul[a][b]][g_mul[a][c]]);
                assert(g_mul[g_mul[a][b]][c] == g_mul[a][g_mul[b][c]]);
            }
}

static uint8_t gf9_pow(uint8_t a, int e) {
    uint8_t r = 1;
    for (int i = 0; i < e; i++) r = g_mul[r][a];
    return r;
}

/* Matrix determinant over GF(9), size n <= 5 */
static uint8_t det_gf9(const uint8_t mat[MAXS][MAXS], int n) {
    uint8_t m[MAXS][MAXS];
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) m[i][j] = mat[i][j];
    uint8_t det = 1;
    for (int c = 0; c < n; c++) {
        int piv = -1;
        for (int r = c; r < n; r++) if (m[r][c] != 0) { piv = r; break; }
        if (piv == -1) return 0;
        if (piv != c) {
            for (int j = c; j < n; j++) {
                uint8_t t = m[c][j]; m[c][j] = m[piv][j]; m[piv][j] = t;
            }
            det = g_neg[det];
        }
        det = g_mul[det][m[c][c]];
        uint8_t inv = g_inv[m[c][c]];
        for (int r = c + 1; r < n; r++) {
            if (m[r][c] == 0) continue;
            uint8_t f = g_mul[m[r][c]][inv];
            for (int j = c; j < n; j++)
                m[r][j] = g_sub[m[r][j]][g_mul[f][m[c][j]]];
        }
    }
    return det;
}

static int is_mds_pts(const uint8_t pts[][MAXS], int npts, int s) {
    int cols[MAXS];
    for (int i = 0; i < s; i++) cols[i] = i;
    uint8_t mat[MAXS][MAXS];
    while (1) {
        for (int i = 0; i < s; i++)
            for (int j = 0; j < s; j++) mat[i][j] = pts[cols[i]][j];
        if (det_gf9(mat, s) == 0) return 0;
        int p = s - 1;
        while (p >= 0 && cols[p] == npts - s + p) p--;
        if (p < 0) break;
        cols[p]++;
        for (int i = p + 1; i < s; i++) cols[i] = cols[i - 1] + 1;
    }
    return 1;
}

/* Check if adding `new_pt` to `pts[0..cur-1]` keeps all s-subsets independent */
static int check_add_pt(const uint8_t pts[][MAXS], int cur, const uint8_t new_pt[MAXS], int s) {
    if (cur < s - 1) return 1;
    int cols[MAXS];
    for (int i = 0; i < s - 1; i++) cols[i] = i;
    uint8_t mat[MAXS][MAXS];
    while (1) {
        for (int i = 0; i < s - 1; i++)
            for (int j = 0; j < s; j++) mat[i][j] = pts[cols[i]][j];
        for (int j = 0; j < s; j++) mat[s - 1][j] = new_pt[j];
        if (det_gf9(mat, s) == 0) return 0;
        int p = s - 2;
        while (p >= 0 && cols[p] == cur - (s - 1) + p) p--;
        if (p < 0) break;
        cols[p]++;
        for (int i = p + 1; i < s - 1; i++) cols[i] = cols[i - 1] + 1;
    }
    return 1;
}

/* Put a k-arc in standard-frame normal form using chosen (s+1) ordered frame points */
static int normalize_arc(const uint8_t pts[][MAXS], int k, int s, const int frame_idx[MAXS + 1],
                         uint8_t out_pts[][MAXS]) {
    /* First s points form basis B; solve B^T * c = frame[s] to scale columns */
    uint8_t A[MAXS][MAXS];
    uint8_t rhs[MAXS];
    for (int i = 0; i < s; i++) {
        for (int j = 0; j < s; j++) A[j][i] = pts[frame_idx[i]][j];
        rhs[i] = pts[frame_idx[s]][i];
    }
    /* Gauss-Jordan invert A while solving A*x = rhs */
    uint8_t aug[MAXS][2 * MAXS + 1];
    for (int r = 0; r < s; r++) {
        for (int c = 0; c < s; c++) aug[r][c] = A[r][c];
        for (int c = 0; c < s; c++) aug[r][s + c] = (r == c) ? 1 : 0;
        aug[r][2 * s] = rhs[r];
    }
    for (int c = 0; c < s; c++) {
        int piv = -1;
        for (int r = c; r < s; r++) if (aug[r][c] != 0) { piv = r; break; }
        if (piv == -1) return 0;
        if (piv != c)
            for (int j = 0; j <= 2 * s; j++) {
                uint8_t t = aug[c][j]; aug[c][j] = aug[piv][j]; aug[piv][j] = t;
            }
        uint8_t inv = g_inv[aug[c][c]];
        for (int j = 0; j <= 2 * s; j++) aug[c][j] = g_mul[aug[c][j]][inv];
        for (int r = 0; r < s; r++) {
            if (r == c || aug[r][c] == 0) continue;
            uint8_t f = aug[r][c];
            for (int j = 0; j <= 2 * s; j++)
                aug[r][j] = g_sub[aug[r][j]][g_mul[f][aug[c][j]]];
        }
    }
    /* Scales x[i] = aug[i][2*s]; row transform M = diag(1/x) * A^{-1} */
    uint8_t M[MAXS][MAXS];
    for (int r = 0; r < s; r++) {
        if (aug[r][2 * s] == 0) return 0;
        uint8_t sc = g_inv[aug[r][2 * s]];
        for (int c = 0; c < s; c++) M[r][c] = g_mul[sc][aug[r][s + c]];
    }
    /* Apply M to all points not in frame_idx, normalize first nonzero coord to 1 */
    int n_out = 0;
    for (int p = 0; p < k; p++) {
        int is_f = 0;
        for (int i = 0; i <= s; i++) if (frame_idx[i] == p) is_f = 1;
        if (is_f) continue;
        uint8_t v[MAXS];
        for (int r = 0; r < s; r++) {
            uint8_t sum = 0;
            for (int c = 0; c < s; c++) sum = g_add[sum][g_mul[M[r][c]][pts[p][c]]];
            v[r] = sum;
        }
        assert(v[0] != 0);
        uint8_t inv0 = g_inv[v[0]];
        for (int r = 0; r < s; r++) out_pts[n_out][r] = g_mul[v[r]][inv0];
        n_out++;
    }
    assert(n_out == k - s - 1);
    return 1;
}

/* Pack remaining (k - s - 1) normalized points (sorted) into a byte array for equality */
typedef struct {
    int n_rem;
    int s;
    uint8_t pts[MAXK][MAXS];
} ArcKey;

static int cmp_arc_pt(const void *a, const void *b) {
    return memcmp(a, b, MAXS);
}

static void make_arc_key(ArcKey *ak, const uint8_t rem[][MAXS], int n_rem, int s, int frob) {
    ak->n_rem = n_rem;
    ak->s = s;
    memset(ak->pts, 0, sizeof(ak->pts));
    for (int i = 0; i < n_rem; i++) {
        for (int j = 0; j < s; j++) {
            ak->pts[i][j] = frob ? gf9_pow(rem[i][j], 3) : rem[i][j];
        }
    }
    qsort(ak->pts, (size_t)n_rem, MAXS, cmp_arc_pt);
}

/* Enumerate all k-arcs in PG(s-1, 9) containing standard frame */
static int enumerate_arcs(int s, int k, uint8_t (**out_arcs)[MAXK][MAXS]) {
    int n_frame = s + 1;
    int n_rem = k - n_frame;
    uint8_t frame[MAXS + 1][MAXS];
    memset(frame, 0, sizeof(frame));
    for (int i = 0; i < s; i++) frame[i][i] = 1;
    for (int i = 0; i < s; i++) frame[s][i] = 1;

    /* Candidate remaining points: (1, a_1, ..., a_{s-1}) with distinct a_i in {2..8} */
    uint8_t cands[1000][MAXS];
    int n_cands = 0;
    int chosen[MAXS];
    void gen_c(int d, int used_mask) {
        if (d == s - 1) {
            cands[n_cands][0] = 1;
            for (int i = 0; i < s - 1; i++) cands[n_cands][i + 1] = (uint8_t)chosen[i];
            if (check_add_pt(frame, n_frame, cands[n_cands], s)) n_cands++;
            return;
        }
        for (int v = 2; v < Q; v++) {
            if (used_mask & (1 << v)) continue;
            chosen[d] = v;
            gen_c(d + 1, used_mask | (1 << v));
        }
    }
    gen_c(0, 0);
    printf("  PG(%d,9) k=%d: %d gueltige Einzelpunkte neben Standardrahmen (s+1=%d, noch %d)\n",
           s - 1, k, n_cands, n_frame, n_rem);

    /* For s=5, k=10: n_rem = 4! Precompute compatibility for pairs and triples with frame! */
    int pair_ok_cap = n_cands;
    uint64_t *compat = NULL;
    int nwords = (n_cands + 63) / 64;
    if (n_rem >= 2) {
        compat = (uint64_t *)calloc((size_t)n_cands * nwords, sizeof(uint64_t));
        uint8_t pts_tmp[MAXK][MAXS];
        memcpy(pts_tmp, frame, (size_t)n_frame * MAXS);
        for (int i = 0; i < n_cands; i++) {
            memcpy(pts_tmp[n_frame], cands[i], MAXS);
            for (int j = i + 1; j < n_cands; j++) {
                if (check_add_pt(pts_tmp, n_frame + 1, cands[j], s)) {
                    compat[(size_t)i * nwords + (j >> 6)] |= (1ULL << (j & 63));
                }
            }
        }
    }
    (void)pair_ok_cap;

    int cap = 128, n_arcs = 0;
    uint8_t (*arcs)[MAXK][MAXS] = malloc((size_t)cap * sizeof(*arcs));
    uint8_t cur[MAXK][MAXS];
    memcpy(cur, frame, (size_t)n_frame * MAXS);

    void dfs(int placed, int start, const uint64_t *avail) {
        if (placed == n_rem) {
            if (n_arcs == cap) { cap *= 2; arcs = realloc(arcs, (size_t)cap * sizeof(*arcs)); }
            memcpy(arcs[n_arcs++], cur, (size_t)k * MAXS);
            return;
        }
        for (int wi = start >> 6; wi < nwords; wi++) {
            uint64_t w = avail[wi];
            if (wi == (start >> 6)) w &= (~0ULL << (start & 63));
            while (w) {
                int bit = __builtin_ctzll(w);
                w &= w - 1;
                int idx = (wi << 6) + bit;
                if (idx >= n_cands) break;
                if (placed >= 2 && !check_add_pt(cur, n_frame + placed, cands[idx], s)) continue;
                memcpy(cur[n_frame + placed], cands[idx], MAXS);
                if (placed + 1 == n_rem) {
                    if (n_arcs == cap) { cap *= 2; arcs = realloc(arcs, (size_t)cap * sizeof(*arcs)); }
                    memcpy(arcs[n_arcs++], cur, (size_t)k * MAXS);
                } else {
                    uint64_t nxt[20];
                    const uint64_t *ci = compat + (size_t)idx * nwords;
                    for (int t = 0; t < nwords; t++) nxt[t] = avail[t] & ci[t];
                    dfs(placed + 1, idx + 1, nxt);
                }
            }
        }
    }

    uint64_t init_avail[20];
    memset(init_avail, 0, sizeof(init_avail));
    for (int i = 0; i < n_cands; i++) init_avail[i >> 6] |= (1ULL << (i & 63));
    dfs(0, 0, init_avail);
    free(compat);

    /* Sanity check: every returned arc is strictly MDS */
    for (int i = 0; i < n_arcs; i++) assert(is_mds_pts(arcs[i], k, s));
    *out_arcs = arcs;
    return n_arcs;
}

static int is_standard_frame(const uint8_t A[][MAXS], int s) {
    for (int i = 0; i < s; i++)
        for (int j = 0; j < s; j++)
            if (A[i][j] != (i == j ? 1 : 0)) return 0;
    for (int j = 0; j < s; j++)
        if (A[s][j] != 1) return 0;
    return 1;
}

/* Classify arcs into PGammaL(s,9) equivalence classes!
 * Two arcs are PGammaL-equiv iff some (s+1)-tuple of points of arc B, normalized
 * to standard frame (optionally with Frobenius), gives arc A normalized to standard frame! */
static int arc_equiv_pgl(const uint8_t A[][MAXS], const uint8_t B[][MAXS], int k, int s) {
    int n_frame = s + 1, n_rem = k - n_frame;
    ArcKey target;
    uint8_t remA[MAXK][MAXS];
    if (is_standard_frame(A, s)) {
        for (int i = 0; i < n_rem; i++) memcpy(remA[i], A[n_frame + i], MAXS);
    } else {
        int idf[MAXS + 1];
        for (int i = 0; i <= s; i++) idf[i] = i;
        if (!normalize_arc(A, k, s, idf, remA)) return 0;
    }
    make_arc_key(&target, remA, n_rem, s, 0);

    int fidx[MAXS + 1];
    int used = 0;
    uint8_t remB[MAXK][MAXS];
    int found = 0;
    void perm(int d) {
        if (found) return;
        if (d == n_frame) {
            if (!normalize_arc(B, k, s, fidx, remB)) return;
            for (int fr = 0; fr < 2; fr++) {
                ArcKey kb;
                make_arc_key(&kb, remB, n_rem, s, fr);
                if (memcmp(target.pts, kb.pts, (size_t)n_rem * MAXS) == 0) {
                    found = 1;
                    return;
                }
            }
            return;
        }
        for (int i = 0; i < k; i++) {
            if (used & (1 << i)) continue;
            used |= (1 << i);
            fidx[d] = i;
            perm(d + 1);
            used &= ~(1 << i);
            if (found) return;
        }
    }
    perm(0);
    return found;
}

/* Build generator matrix G (s x k) for NRC and Glynn 10-arc in PG(4,9), save full codes */
static void export_linear_code(const char *path, const uint8_t pts[][MAXS], int k, int s) {
    int N = 1;
    for (int i = 0; i < s; i++) N *= Q;
    FILE *f = fopen(path, "w");
    assert(f != NULL);
    fprintf(f, "%d %d %d %d\n", Q, s, k, N);
    uint8_t x[MAXS];
    for (int idx = 0; idx < N; idx++) {
        int tmp = idx;
        for (int i = 0; i < s; i++) { x[i] = (uint8_t)(tmp % Q); tmp /= Q; }
        for (int j = 0; j < k; j++) {
            uint8_t sum = 0;
            for (int i = 0; i < s; i++) sum = g_add[sum][g_mul[x[i]][pts[j][i]]];
            if (j) fputc(' ', f);
            fprintf(f, "%d", sum);
        }
        fputc('\n', f);
    }
    fclose(f);
}

static void build_nrc(int s, int k, uint8_t pts[][MAXS]) {
    assert(k <= Q + 1);
    for (int t = 0; t < k - 1 && t < Q; t++) {
        uint8_t p = 1;
        for (int i = 0; i < s; i++) { pts[t][i] = p; p = g_mul[p][(uint8_t)t]; }
    }
    if (k == Q + 1) {
        memset(pts[Q], 0, MAXS);
        pts[Q][s - 1] = 1;
    }
}

int main(int argc, char **argv) {
    double t0 = (double)clock() / CLOCKS_PER_SEC;
    gf9_init();
    const char *save_dir = (argc >= 2) ? argv[1] : NULL;
    printf("=== arcs_gemini: Aufzaehlung linearer [k,s,k-s+1]_9-Klassen ===\n");

    /* 1. Test Glynn 10-arcs in PG(4,9): {(1, t, t^2 + eta*t^6, t^3, t^4) : t in GF(9)} U {(0,0,0,0,1)} */
    printf("\n--- Glynn-10-Boegen in PG(4,9) (Hirschfeld-Storme Thm. 3.2) ---\n");
    uint8_t nrc4[MAXK][MAXS], glynn4[MAXK][MAXS];
    build_nrc(5, 10, nrc4);
    assert(is_mds_pts(nrc4, 10, 5));
    int glynn_found = 0;
    for (int eta = 0; eta < Q; eta++) {
        uint8_t pts[MAXK][MAXS];
        for (int t = 0; t < Q; t++) {
            uint8_t tv = (uint8_t)t;
            pts[t][0] = 1;
            pts[t][1] = tv;
            pts[t][2] = g_add[gf9_pow(tv, 2)][g_mul[(uint8_t)eta][gf9_pow(tv, 6)]];
            pts[t][3] = gf9_pow(tv, 3);
            pts[t][4] = gf9_pow(tv, 4);
        }
        memset(pts[9], 0, MAXS);
        pts[9][4] = 1;
        int ok = is_mds_pts(pts, 10, 5);
        if (ok) {
            int eq_nrc = arc_equiv_pgl(nrc4, pts, 10, 5);
            printf("  eta=%d: 10-Bogen OK! aequiv zur NRC: %s\n", eta, eq_nrc ? "ja" : "NEIN (Glynn!)");
            if (!eq_nrc && !glynn_found) {
                memcpy(glynn4, pts, sizeof(glynn4));
                glynn_found = 1;
            }
        }
    }
    assert(glynn_found);

    if (save_dir) {
        char buf[256];
        uint8_t nrc3[MAXK][MAXS];
        build_nrc(4, 10, nrc3);
        assert(is_mds_pts(nrc3, 10, 4));
        snprintf(buf, sizeof(buf), "%s/lin_10_4_7_nrc.txt", save_dir);
        export_linear_code(buf, nrc3, 10, 4);
        snprintf(buf, sizeof(buf), "%s/lin_10_5_6_nrc.txt", save_dir);
        export_linear_code(buf, nrc4, 10, 5);
        snprintf(buf, sizeof(buf), "%s/lin_10_5_6_glynn.txt", save_dir);
        export_linear_code(buf, glynn4, 10, 5);
    }

    /* 2. Full enumeration of k-arcs containing standard frame */
    int cases[][2] = {{3, 8}, {3, 9}, {4, 9}, {4, 10}, {5, 10}};
    for (int ci = 0; ci < 5; ci++) {
        int s = cases[ci][0], k = cases[ci][1];
        uint8_t (*arcs)[MAXK][MAXS] = NULL;
        int n_arcs = enumerate_arcs(s, k, &arcs);
        int reps[32];
        int n_reps = 0;
        int cls_cnt[32] = {0};
        for (int i = 0; i < n_arcs; i++) {
            int hit = -1;
            for (int r = 0; r < n_reps; r++) {
                if (arc_equiv_pgl(arcs[reps[r]], arcs[i], k, s)) { hit = r; break; }
            }
            if (hit == -1) {
                assert(n_reps < 32);
                reps[n_reps] = i;
                cls_cnt[n_reps] = 1;
                n_reps++;
            } else {
                cls_cnt[hit]++;
            }
        }
        printf("  -> PG(%d,9) k=%d: %d Boegen, %d PGammaL-Klassen (Groessen: ",
               s - 1, k, n_arcs, n_reps);
        for (int r = 0; r < n_reps; r++) printf("%s%d", r ? ", " : "", cls_cnt[r]);
        printf(")\n");

        if (s == 4 && k == 10) {
            uint8_t nrc3[MAXK][MAXS];
            build_nrc(4, 10, nrc3);
            for (int r = 0; r < n_reps; r++) {
                printf("     Klasse %d ~= NRC(PG(3,9)): %s\n", r,
                       arc_equiv_pgl(nrc3, arcs[reps[r]], 10, 4) ? "JA" : "nein");
            }
        }
        if (s == 5 && k == 10) {
            for (int r = 0; r < n_reps; r++) {
                int eq_n = arc_equiv_pgl(nrc4, arcs[reps[r]], 10, 5);
                int eq_g = arc_equiv_pgl(glynn4, arcs[reps[r]], 10, 5);
                printf("     Klasse %d: ~= NRC: %s, ~= Glynn: %s\n", r,
                       eq_n ? "JA" : "nein", eq_g ? "JA" : "nein");
            }
        }
        free(arcs);
    }

    printf("Fertig in %.2f s.\n", (double)clock() / CLOCKS_PER_SEC - t0);
    return 0;
}
