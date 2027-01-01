/*
 * Independent verification of:
 *   1. Classification of spreads of PG(3, p) under PGL(4, p) for p = 3, 5
 *      and the mass formula sum (q^2+1)q^2(q^2-1) * |PGL(2,p)| / |Aut| = #norm.
 *   2. Exact Aut(S)-orbits of unordered missing pairs {a, b}.
 *   3. Direct algebraic/geometric check of the lift conditions against
 *      6x6 Gaussian elimination rank over F_p.
 *   4. Exhaustive lift search for p-pseudo-arcs in PG(5, p) (q = p^2)
 *      projecting to every pair-orbit of every spread type.
 *
 * Written completely independently from scratch (std C only, no external deps).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_P 5
#define MAX_Q (MAX_P * MAX_P)       /* 25 */
#define MAX_LINES (MAX_Q + 1)       /* 26 */
#define MAX_MATS (MAX_Q * MAX_Q)    /* 625 */
#define MAX_WORDS 10                /* ceil(625 / 64) */
#define MAX_VARS (MAX_Q - 4)        /* 21 */
#define MAX_GL2 480                 /* |GL(2,5)| */
#define MAX_PGL2 120                /* |PGL(2,5)| */
#define MAX_TYPES 64
#define MAX_SPREAD_ORBITS 16384
#define HASH_SIZE 32768

typedef struct {
    uint64_t w[MAX_WORDS];
} Bitset;

static int P, Q, NLINES, NMATS, NWORDS, NVARS;
static int M_ZERO, M_ID;

/* Precomputed 2x2 matrix tables over F_p.
 * Encoding: M = [[a, b], [c, d]] -> ((a*P + c)*P + b)*P + d
 * Notice first column is (a, c) -> col1 = a*P + c
 *        second column is (b, d) -> col2 = b*P + d
 *        index = col1 * Q + col2.
 */
static uint16_t mat_add[MAX_MATS][MAX_MATS];
static uint16_t mat_sub[MAX_MATS][MAX_MATS];
static uint16_t mat_mul[MAX_MATS][MAX_MATS];
static int16_t  mat_inv[MAX_MATS];
static uint8_t  mat_det[MAX_MATS];

static uint16_t gl2_list[MAX_GL2];
static int n_gl2;
static uint16_t pgl2_list[MAX_PGL2];
static uint16_t pgl2_inv[MAX_PGL2];
static int n_pgl2;

/* inv_mask[M] = set of X in M_2(F_p) with det(X - M) != 0 */
static Bitset inv_mask[MAX_MATS];
static Bitset all_mats_mask;

/* Field helpers */
static inline int mod_p(int x) {
    int r = x % P;
    return r < 0 ? r + P : r;
}

static int inv_p(int a) {
    a = mod_p(a);
    for (int x = 1; x < P; x++) {
        if ((a * x) % P == 1) return x;
    }
    return -1;
}

static inline int enc_mat(int a, int b, int c, int d) {
    return ((a * P + c) * Q) + (b * P + d);
}

static inline void dec_mat(int idx, int *a, int *b, int *c, int *d) {
    int c1 = idx / Q;
    int c2 = idx % Q;
    *a = c1 / P;
    *c = c1 % P;
    *b = c2 / P;
    *d = c2 % P;
}

static void init_tables(int p) {
    P = p;
    Q = p * p;
    NLINES = Q + 1;
    NMATS = Q * Q;
    NWORDS = (NMATS + 63) / 64;
    NVARS = Q - 4;
    M_ZERO = enc_mat(0, 0, 0, 0);
    M_ID   = enc_mat(1, 0, 0, 1);

    for (int i = 0; i < NMATS; i++) {
        int a, b, c, d;
        dec_mat(i, &a, &b, &c, &d);
        int det = mod_p(a * d - b * c);
        mat_det[i] = (uint8_t)det;
        if (det == 0) {
            mat_inv[i] = -1;
        } else {
            int di = inv_p(det);
            mat_inv[i] = (int16_t)enc_mat(mod_p(d * di), mod_p(-b * di),
                                          mod_p(-c * di), mod_p(a * di));
        }
        for (int j = 0; j < NMATS; j++) {
            int e, f, g, h;
            dec_mat(j, &e, &f, &g, &h);
            mat_add[i][j] = (uint16_t)enc_mat(mod_p(a + e), mod_p(b + f),
                                              mod_p(c + g), mod_p(d + h));
            mat_sub[i][j] = (uint16_t)enc_mat(mod_p(a - e), mod_p(b - f),
                                              mod_p(c - g), mod_p(d - h));
            mat_mul[i][j] = (uint16_t)enc_mat(mod_p(a * e + b * g), mod_p(a * f + b * h),
                                              mod_p(c * e + d * g), mod_p(c * f + d * h));
        }
    }

    n_gl2 = 0;
    n_pgl2 = 0;
    for (int i = 0; i < NMATS; i++) {
        if (mat_det[i] != 0) {
            gl2_list[n_gl2++] = (uint16_t)i;
            int a, b, c, d;
            dec_mat(i, &a, &b, &c, &d);
            /* Canonical scalar rep: first nonzero entry in (a,b,c,d) is 1 */
            int fnz = a ? a : (b ? b : (c ? c : d));
            if (fnz == 1) {
                pgl2_inv[n_pgl2] = (uint16_t)mat_inv[i];
                pgl2_list[n_pgl2++] = (uint16_t)i;
            }
        }
    }

    memset(&all_mats_mask, 0, sizeof(Bitset));
    for (int i = 0; i < NMATS; i++) {
        all_mats_mask.w[i >> 6] |= 1ULL << (i & 63);
    }

    for (int m = 0; m < NMATS; m++) {
        memset(&inv_mask[m], 0, sizeof(Bitset));
        for (int x = 0; x < NMATS; x++) {
            if (mat_det[mat_sub[x][m]] != 0) {
                inv_mask[m].w[x >> 6] |= 1ULL << (x & 63);
            }
        }
    }
}

/* Direct Gaussian elimination rank of an r x c matrix over F_p */
static int rank_mod_p(int r, int c, const int *A) {
    int M[6][6];
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++)
            M[i][j] = mod_p(A[i * c + j]);
    int rk = 0;
    for (int col = 0; col < c && rk < r; col++) {
        int piv = -1;
        for (int row = rk; row < r; row++) {
            if (M[row][col] != 0) { piv = row; break; }
        }
        if (piv < 0) continue;
        if (piv != rk) {
            for (int j = col; j < c; j++) {
                int tmp = M[rk][j]; M[rk][j] = M[piv][j]; M[piv][j] = tmp;
            }
        }
        int inv = inv_p(M[rk][col]);
        for (int j = col; j < c; j++) M[rk][j] = (M[rk][j] * inv) % P;
        for (int row = 0; row < r; row++) {
            if (row == rk || M[row][col] == 0) continue;
            int fac = M[row][col];
            for (int j = col; j < c; j++) {
                M[row][j] = mod_p(M[row][j] - fac * M[rk][j]);
            }
        }
        rk++;
    }
    return rk;
}

/* Represent a line in PG(3, p) as a 4x2 matrix in reduced column echelon form
 * (or equivalently, infinity=-1 or a 2x2 matrix m in 0..NMATS-1 for normalized spreads).
 * Actually, any line in PG(3, p) is uniquely represented by a normalized 4x2 basis:
 *   either [I_2; A] (A in M_2(F_p)),
 *   or     [[0,0],[0,0],[1,0],[0,1]] (infinity),
 *   or     [[1,0],[0,0],[0,1],[a,b]] etc.
 * Let's encode a line generally as int L[4][2] (two basis column vectors in F_p^4).
 */
typedef struct {
    int8_t v[4][2];
} Line4;

static void line_from_spread_elem(int elem, Line4 *out) {
    memset(out, 0, sizeof(Line4));
    if (elem < 0) {
        /* L_inf = {(0, y)} */
        out->v[2][0] = 1;
        out->v[3][1] = 1;
    } else {
        int a, b, c, d;
        dec_mat(elem, &a, &b, &c, &d);
        out->v[0][0] = 1; out->v[1][1] = 1;
        out->v[2][0] = (int8_t)a; out->v[2][1] = (int8_t)b;
        out->v[3][0] = (int8_t)c; out->v[3][1] = (int8_t)d;
    }
}

/* Normalize a 4x2 matrix to canonical RREF-like representation for fast equality/lookup */
static int line_canon_code(const Line4 *L) {
    /* Put in row-wise? No, column-wise RREF: 2 columns of length 4. */
    int M[4][2];
    for (int i = 0; i < 4; i++) { M[i][0] = mod_p(L->v[i][0]); M[i][1] = mod_p(L->v[i][1]); }
    int piv_row[2] = {-1, -1};
    int col = 0;
    for (int row = 0; row < 4 && col < 2; row++) {
        int pc = -1;
        for (int j = col; j < 2; j++) {
            if (M[row][j] != 0) { pc = j; break; }
        }
        if (pc < 0) continue;
        if (pc != col) {
            for (int i = 0; i < 4; i++) { int t = M[i][col]; M[i][col] = M[i][pc]; M[i][pc] = t; }
        }
        int inv = inv_p(M[row][col]);
        for (int i = 0; i < 4; i++) M[i][col] = (M[i][col] * inv) % P;
        for (int j = 0; j < 2; j++) {
            if (j == col || M[row][j] == 0) continue;
            int fac = M[row][j];
            for (int i = 0; i < 4; i++) M[i][j] = mod_p(M[i][j] - fac * M[i][col]);
        }
        piv_row[col] = row;
        col++;
    }
    int code = 0;
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 2; j++)
            code = code * P + M[i][j];
    (void)piv_row;
    return code;
}

static int lines_skew(const Line4 *A, const Line4 *B) {
    int M[16];
    for (int i = 0; i < 4; i++) {
        M[i * 4 + 0] = A->v[i][0];
        M[i * 4 + 1] = A->v[i][1];
        M[i * 4 + 2] = B->v[i][0];
        M[i * 4 + 3] = B->v[i][1];
    }
    return rank_mod_p(4, 4, M) == 4;
}

static int invert_4x4(const int in[16], int out[16]) {
    int aug[4][8];
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) {
            aug[i][j] = mod_p(in[i * 4 + j]);
            aug[i][j + 4] = (i == j) ? 1 : 0;
        }
    }
    for (int col = 0; col < 4; col++) {
        int piv = -1;
        for (int row = col; row < 4; row++) {
            if (aug[row][col] != 0) { piv = row; break; }
        }
        if (piv < 0) return 0;
        if (piv != col) {
            for (int j = 0; j < 8; j++) {
                int t = aug[col][j]; aug[col][j] = aug[piv][j]; aug[piv][j] = t;
            }
        }
        int inv = inv_p(aug[col][col]);
        for (int j = 0; j < 8; j++) aug[col][j] = (aug[col][j] * inv) % P;
        for (int row = 0; row < 4; row++) {
            if (row == col || aug[row][col] == 0) continue;
            int fac = aug[row][col];
            for (int j = 0; j < 8; j++) {
                aug[row][j] = mod_p(aug[row][j] - fac * aug[col][j]);
            }
        }
    }
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++)
            out[i * 4 + j] = aug[i][j + 4];
    return 1;
}

/* Given 3 pairwise skew lines L_inf, L_0, L_I in PG(3, p), compute a 4x4 matrix T
 * mapping L_0 -> {(x,0)}, L_inf -> {(0,y)}, L_I -> {(x,x)}.
 * Returns 1 on success. */
static int normalize_triple_mat(const Line4 *L_inf, const Line4 *L_0, const Line4 *L_I, int T[16]) {
    /* First map L_0 to e1,e2 and L_inf to e3,e4: B = [L_0 | L_inf], Binv = B^{-1}. */
    int B[16], Binv[16];
    for (int i = 0; i < 4; i++) {
        B[i * 4 + 0] = L_0->v[i][0];
        B[i * 4 + 1] = L_0->v[i][1];
        B[i * 4 + 2] = L_inf->v[i][0];
        B[i * 4 + 3] = L_inf->v[i][1];
    }
    if (!invert_4x4(B, Binv)) return 0;

    /* Image of L_I under Binv is [U; W] (2x2 blocks). Since L_I is skew to L_inf, U is invertible. */
    int U[4], W[4];
    for (int r = 0; r < 2; r++) {
        for (int c = 0; c < 2; c++) {
            int s0 = 0, s1 = 0;
            for (int k = 0; k < 4; k++) {
                s0 += Binv[r * 4 + k] * L_I->v[k][c];
                s1 += Binv[(r + 2) * 4 + k] * L_I->v[k][c];
            }
            U[r * 2 + c] = mod_p(s0);
            W[r * 2 + c] = mod_p(s1);
        }
    }
    int Uenc = enc_mat(U[0], U[1], U[2], U[3]);
    int Wenc = enc_mat(W[0], W[1], W[2], W[3]);
    if (mat_inv[Uenc] < 0 || mat_inv[Wenc] < 0) return 0;
    int Kenc = mat_mul[Wenc][mat_inv[Uenc]];
    int Kinv = mat_inv[Kenc];
    if (Kinv < 0) return 0;
    int ka, kb, kc, kd;
    dec_mat(Kinv, &ka, &kb, &kc, &kd);
    /* Left-multiply bottom 2 rows of Binv by K^{-1} so L_I becomes {(x, x)} */
    for (int c = 0; c < 4; c++) {
        T[0 * 4 + c] = Binv[0 * 4 + c];
        T[1 * 4 + c] = Binv[1 * 4 + c];
        T[2 * 4 + c] = mod_p(ka * Binv[2 * 4 + c] + kb * Binv[3 * 4 + c]);
        T[3 * 4 + c] = mod_p(kc * Binv[2 * 4 + c] + kd * Binv[3 * 4 + c]);
    }
    return 1;
}

static int apply_T_get_mat(const int T[16], const Line4 *L) {
    int X[4], Y[4];
    for (int r = 0; r < 2; r++) {
        for (int c = 0; c < 2; c++) {
            int s0 = 0, s1 = 0;
            for (int k = 0; k < 4; k++) {
                s0 += T[r * 4 + k] * L->v[k][c];
                s1 += T[(r + 2) * 4 + k] * L->v[k][c];
            }
            X[r * 2 + c] = mod_p(s0);
            Y[r * 2 + c] = mod_p(s1);
        }
    }
    int Xenc = enc_mat(X[0], X[1], X[2], X[3]);
    int Yenc = enc_mat(Y[0], Y[1], Y[2], Y[3]);
    if (mat_inv[Xenc] < 0) return -1;
    return mat_mul[Yenc][mat_inv[Xenc]];
}

/* ---------- Stage 1: Enumerate all normalized spread sets ---------- */

/* Store a normalized spread set as sorted list of Q matrix codes (includes 0, I). */
typedef struct {
    uint16_t m[MAX_Q];
} NormSpread;

typedef struct {
    NormSpread canon;
    int mult;
    int stab_pgl2;
    int type_id;
} SpreadOrbit;

static SpreadOrbit *orbits;
static int n_orbits;
static int hash_tab[HASH_SIZE];
static int64_t total_norm_spreads;

static uint32_t hash_spread(const NormSpread *s) {
    uint32_t h = 2166136261u;
    for (int i = 0; i < Q; i++) {
        h ^= s->m[i];
        h *= 16777619u;
    }
    return h & (HASH_SIZE - 1);
}

static int cmp_u16(const void *a, const void *b) {
    int x = *(const uint16_t *)a;
    int y = *(const uint16_t *)b;
    return x - y;
}

static int spread_cmp(const NormSpread *a, const NormSpread *b) {
    return memcmp(a->m, b->m, (size_t)Q * sizeof(uint16_t));
}

static void pgl2_canon(const uint16_t mats[MAX_Q], NormSpread *best, int *stab_out) {
    NormSpread cur;
    int first = 1;
    int stab = 0;
    for (int g = 0; g < n_pgl2; g++) {
        uint16_t gm = pgl2_list[g];
        uint16_t gi = pgl2_inv[g];
        for (int i = 0; i < Q; i++) {
            cur.m[i] = mat_mul[mat_mul[gm][mats[i]]][gi];
        }
        qsort(cur.m, (size_t)Q, sizeof(uint16_t), cmp_u16);
        if (first) {
            *best = cur;
            stab = 1;
            first = 0;
        } else {
            int c = spread_cmp(&cur, best);
            if (c < 0) {
                *best = cur;
                stab = 1;
            } else if (c == 0) {
                stab++;
            }
        }
    }
    if (stab_out) *stab_out = stab;
}

static int find_orbit(const NormSpread *canon) {
    uint32_t h = hash_spread(canon);
    for (;;) {
        int idx = hash_tab[h];
        if (idx < 0) return -1;
        if (spread_cmp(&orbits[idx].canon, canon) == 0) return idx;
        h = (h + 1) & (HASH_SIZE - 1);
    }
}

static int insert_orbit(const NormSpread *canon, int stab) {
    uint32_t h = hash_spread(canon);
    for (;;) {
        int idx = hash_tab[h];
        if (idx < 0) {
            if (n_orbits >= MAX_SPREAD_ORBITS) {
                fprintf(stderr, "ERROR: too many orbits\n");
                exit(1);
            }
            orbits[n_orbits].canon = *canon;
            orbits[n_orbits].mult = 1;
            orbits[n_orbits].stab_pgl2 = stab;
            orbits[n_orbits].type_id = -1;
            hash_tab[h] = n_orbits;
            return n_orbits++;
        }
        if (spread_cmp(&orbits[idx].canon, canon) == 0) {
            orbits[idx].mult++;
            return idx;
        }
        h = (h + 1) & (HASH_SIZE - 1);
    }
}

/* Precomputed compatibility masks for column-by-column enumeration:
 * Each slot c1 in 0..Q-1 represents the first column (a, c).
 * compat_col[c1][c2][j] = bitmask of second columns d2 for slot j
 * such that det([c1 - j | c2 - d2]) != 0.
 */
static uint32_t compat_col[MAX_Q][MAX_Q][MAX_Q];

static void init_spread_enum(void) {
    for (int c1 = 0; c1 < Q; c1++) {
        int a1 = c1 / P, b1 = c1 % P;
        for (int c2 = 0; c2 < Q; c2++) {
            int x1 = c2 / P, y1 = c2 % P;
            for (int j = 0; j < Q; j++) {
                int a2 = j / P, b2 = j % P;
                int da = a1 - a2, db = b1 - b2;
                uint32_t mask = 0;
                for (int d2 = 0; d2 < Q; d2++) {
                    int x2 = d2 / P, y2 = d2 % P;
                    int dx = x1 - x2, dy = y1 - y2;
                    if (mod_p(da * dy - db * dx) != 0) {
                        mask |= 1U << d2;
                    }
                }
                compat_col[c1][c2][j] = mask;
            }
        }
    }
}

static uint16_t cur_spread[MAX_Q];

static void enum_spreads_rec(int depth, uint32_t used_slots, const uint32_t avail[MAX_Q]) {
    if (depth == Q) {
        total_norm_spreads++;
        NormSpread canon;
        int stab;
        pgl2_canon(cur_spread, &canon, &stab);
        insert_orbit(&canon, stab);
        return;
    }

    /* MRV: pick unfilled slot with fewest available second columns */
    int best_slot = -1;
    int best_cnt = Q + 1;
    for (int s = 0; s < Q; s++) {
        if (used_slots & (1U << s)) continue;
        int cnt = __builtin_popcount(avail[s]);
        if (cnt == 0) return;
        if (cnt < best_cnt) {
            best_cnt = cnt;
            best_slot = s;
            if (cnt == 1) break;
        }
    }

    uint32_t next_used = used_slots | (1U << best_slot);
    uint32_t m = avail[best_slot];
    while (m) {
        int c2 = __builtin_ctz(m);
        m &= m - 1;
        cur_spread[best_slot] = (uint16_t)(best_slot * Q + c2);
        uint32_t next_avail[MAX_Q];
        int ok = 1;
        for (int j = 0; j < Q; j++) {
            if (next_used & (1U << j)) {
                next_avail[j] = 0;
            } else {
                uint32_t na = avail[j] & compat_col[best_slot][c2][j];
                if (!na) { ok = 0; break; }
                next_avail[j] = na;
            }
        }
        if (ok) enum_spreads_rec(depth + 1, next_used, next_avail);
    }
}

static void enumerate_all_spreads(void) {
    orbits = calloc(MAX_SPREAD_ORBITS, sizeof(SpreadOrbit));
    if (!orbits) { fprintf(stderr, "OOM\n"); exit(1); }
    for (int i = 0; i < HASH_SIZE; i++) hash_tab[i] = -1;
    n_orbits = 0;
    total_norm_spreads = 0;

    init_spread_enum();
    uint32_t avail[MAX_Q];
    uint32_t full = (1U << Q) - 1U;
    for (int j = 0; j < Q; j++) avail[j] = full;

    /* Fix slot 0 = (0,0) -> M = 0 (c2 = 0) and slot P = (1,0) -> M = I (c2 = P) */
    int s0 = 0;
    int sI = P; /* a=1, c=0; second col is b=0, d=1 -> col2=1 */
    cur_spread[s0] = (uint16_t)M_ZERO;
    cur_spread[sI] = (uint16_t)M_ID;
    uint32_t used = (1U << s0) | (1U << sI);
    for (int j = 0; j < Q; j++) {
        avail[j] &= compat_col[s0][0][j];
        avail[j] &= compat_col[sI][1][j];
    }
    enum_spreads_rec(2, used, avail);

    /* Verify orbit multiplicities against |PGL(2,p)| / |Stab| */
    int64_t sum_check = 0;
    for (int i = 0; i < n_orbits; i++) {
        int expected = n_pgl2 / orbits[i].stab_pgl2;
        if (orbits[i].mult != expected) {
            fprintf(stderr, "ERROR: PGL(2,p) orbit %d mult %d != expected %d\n",
                    i, orbits[i].mult, expected);
            exit(1);
        }
        sum_check += orbits[i].mult;
    }
    if (sum_check != total_norm_spreads) {
        fprintf(stderr, "ERROR: orbit sum mismatch\n");
        exit(1);
    }
}

/* ---------- Stage 2: Classify under PGL(4, p) and compute pair orbits ---------- */

typedef struct {
    int id;
    NormSpread rep;
    Line4 lines[MAX_LINES];
    int64_t aut_order;
    int64_t norm_count;
    int is_desarguesian;
    int is_regular_geom;
    int n_pair_orbits;
    uint8_t pair_rep_a[64];
    uint8_t pair_rep_b[64];
    int pair_orbit_size[64];
} SpreadType;

static SpreadType types[MAX_TYPES];
static int n_types;

/* Check if normalized spread set S is a field F_p[N] */
static int check_field_spread(const NormSpread *s) {
    /* Find any non-scalar matrix N in s */
    uint8_t in_s[MAX_MATS];
    memset(in_s, 0, sizeof(in_s));
    for (int i = 0; i < Q; i++) in_s[s->m[i]] = 1;

    int N = -1;
    for (int i = 0; i < Q; i++) {
        int a, b, c, d;
        dec_mat(s->m[i], &a, &b, &c, &d);
        if (!(a == d && b == 0 && c == 0)) { N = s->m[i]; break; }
    }
    if (N < 0) return 0;

    /* Check F_p[N] = { x*I + y*N } equals s */
    for (int x = 0; x < P; x++) {
        for (int y = 0; y < P; y++) {
            int na, nb, nc, nd;
            dec_mat(N, &na, &nb, &nc, &nd);
            int M = enc_mat(mod_p(x + y * na), mod_p(y * nb),
                            mod_p(y * nc), mod_p(x + y * nd));
            if (!in_s[M]) return 0;
        }
    }
    return 1;
}

/* Independent geometric regularity test:
 * For every triple of distinct lines (L1, L2, L3) in S, normalize (L1, L2, L3) -> (inf, 0, I).
 * The unique regulus containing (inf, 0, I) is {inf} union { k*I : k in F_p }.
 * Verify ALL scalar matrices k*I (k in 0..p-1) are in the normalized spread set!
 */
static int check_regular_geometric(const Line4 lines[MAX_LINES]) {
    int T[16];
    uint8_t seen[MAX_MATS];
    for (int i = 0; i < NLINES; i++) {
        for (int j = i + 1; j < NLINES; j++) {
            for (int k = j + 1; k < NLINES; k++) {
                if (!normalize_triple_mat(&lines[i], &lines[j], &lines[k], T)) {
                    fprintf(stderr, "ERROR: non-skew triple in spread!\n");
                    exit(1);
                }
                memset(seen, 0, (size_t)NMATS);
                for (int l = 0; l < NLINES; l++) {
                    if (l == i) continue;
                    int m = apply_T_get_mat(T, &lines[l]);
                    if (m < 0) { fprintf(stderr, "ERROR: bad norm\n"); exit(1); }
                    seen[m] = 1;
                }
                for (int s = 0; s < P; s++) {
                    if (!seen[enc_mat(s, 0, 0, s)]) return 0;
                }
            }
        }
    }
    return 1;
}

/* Union-Find on unordered pairs {a, b} with 0 <= a < b < NLINES */
static int uf_parent[MAX_LINES * MAX_LINES];
static int uf_size[MAX_LINES * MAX_LINES];

static int uf_find(int x) {
    while (uf_parent[x] != x) {
        uf_parent[x] = uf_parent[uf_parent[x]];
        x = uf_parent[x];
    }
    return x;
}

static void uf_union(int a, int b) {
    a = uf_find(a); b = uf_find(b);
    if (a == b) return;
    if (uf_size[a] < uf_size[b]) { int t = a; a = b; b = t; }
    uf_parent[b] = a;
    uf_size[a] += uf_size[b];
}

static inline int pair_idx(int a, int b) {
    if (a > b) { int t = a; a = b; b = t; }
    return a * NLINES + b;
}

/* Map line index l -> canonical code lookup table for S */
static int line_lookup_code[MAX_LINES];

static int find_line_by_code(int code) {
    for (int i = 0; i < NLINES; i++) {
        if (line_lookup_code[i] == code) return i;
    }
    return -1;
}

static void classify_spreads_and_pairs(void) {
    n_types = 0;
    int64_t total_mass = 0;
    int64_t total_triples = (int64_t)NLINES * Q * (Q - 1);

    for (int o = 0; o < n_orbits; o++) {
        if (orbits[o].type_id >= 0) continue;

        int tid = n_types++;
        SpreadType *st = &types[tid];
        memset(st, 0, sizeof(SpreadType));
        st->id = tid;
        st->rep = orbits[o].canon;
        st->is_desarguesian = check_field_spread(&st->rep);

        /* Build line array: 0..Q-1 are matrices, Q is L_inf */
        for (int i = 0; i < Q; i++) {
            line_from_spread_elem(st->rep.m[i], &st->lines[i]);
            line_lookup_code[i] = line_canon_code(&st->lines[i]);
        }
        line_from_spread_elem(-1, &st->lines[Q]);
        line_lookup_code[Q] = line_canon_code(&st->lines[Q]);

        /* Check pair-skewness sanity */
        for (int i = 0; i < NLINES; i++) {
            for (int j = i + 1; j < NLINES; j++) {
                if (!lines_skew(&st->lines[i], &st->lines[j])) {
                    fprintf(stderr, "ERROR: lines not skew in spread!\n");
                    exit(1);
                }
            }
        }

        st->is_regular_geom = check_regular_geometric(st->lines);
        if (st->is_regular_geom != st->is_desarguesian) {
            fprintf(stderr, "ERROR: regularity mismatch!\n");
            exit(1);
        }

        /* Initialize Union-Find on all unordered pairs */
        for (int a = 0; a < NLINES; a++) {
            for (int b = a + 1; b < NLINES; b++) {
                int id = pair_idx(a, b);
                uf_parent[id] = id;
                uf_size[id] = 1;
            }
        }

        /* Mark orbit o as belonging to tid */
        orbits[o].type_id = tid;
        st->norm_count = orbits[o].mult;

        int64_t aut_cnt = 0;
        uint16_t mats[MAX_Q];
        NormSpread canon;
        int stab;

        /* Precompute sorted rep codes for exact automorphism detection */
        int8_t in_rep[MAX_MATS];
        memset(in_rep, 0, (size_t)NMATS);
        for (int i = 0; i < Q; i++) in_rep[st->rep.m[i]] = 1;

        /* Iterate over ALL ordered triples (i, j, k) mapping (i,j,k) -> (inf, 0, I) */
        for (int i = 0; i < NLINES; i++) {
            for (int j = 0; j < NLINES; j++) {
                if (j == i) continue;
                for (int k = 0; k < NLINES; k++) {
                    if (k == i || k == j) continue;
                    int T[16];
                    if (!normalize_triple_mat(&st->lines[i], &st->lines[j], &st->lines[k], T)) {
                        fprintf(stderr, "ERROR: triple normalize failed\n");
                        exit(1);
                    }
                    int idx = 0;
                    for (int l = 0; l < NLINES; l++) {
                        if (l == i) continue;
                        int m = apply_T_get_mat(T, &st->lines[l]);
                        if (m < 0) { fprintf(stderr, "ERROR: apply_T failed\n"); exit(1); }
                        mats[idx++] = (uint16_t)m;
                    }
                    /* For Desarguesian spread, every triple lands back in orbit o,
                     * and we can check auts directly using the group action. */
                    if (st->is_desarguesian) {
                        /* Verify mats is in orbit o */
                        int match_g = 0;
                        for (int g = 0; g < n_pgl2; g++) {
                            uint16_t gm = pgl2_list[g];
                            uint16_t gi = pgl2_inv[g];
                            int ok = 1;
                            for (int t = 0; t < Q; t++) {
                                if (!in_rep[mat_mul[mat_mul[gm][mats[t]]][gi]]) {
                                    ok = 0; break;
                                }
                            }
                            if (ok) {
                                aut_cnt++;
                                match_g++;
                                /* Apply diag(gm, gm) * T to every line to induce permutation */
                                int ga, gb, gc, gd;
                                dec_mat(gm, &ga, &gb, &gc, &gd);
                                int Mmap[16];
                                for (int c = 0; c < 4; c++) {
                                    Mmap[0 * 4 + c] = mod_p(ga * T[0 * 4 + c] + gb * T[1 * 4 + c]);
                                    Mmap[1 * 4 + c] = mod_p(gc * T[0 * 4 + c] + gd * T[1 * 4 + c]);
                                    Mmap[2 * 4 + c] = mod_p(ga * T[2 * 4 + c] + gb * T[3 * 4 + c]);
                                    Mmap[3 * 4 + c] = mod_p(gc * T[2 * 4 + c] + gd * T[3 * 4 + c]);
                                }
                                /* To stay fast on Desarguesian, only union pair orbits once we haven't collapsed to 1 */
                                if (uf_size[uf_find(pair_idx(0, 1))] < NLINES * (NLINES - 1) / 2) {
                                    int perm[MAX_LINES];
                                    for (int l = 0; l < NLINES; l++) {
                                        if (l == i) { perm[l] = Q; continue; }
                                        int ml = apply_T_get_mat(Mmap, &st->lines[l]);
                                        Line4 img;
                                        line_from_spread_elem(ml, &img);
                                        perm[l] = find_line_by_code(line_canon_code(&img));
                                    }
                                    for (int a = 0; a < NLINES; a++) {
                                        for (int b = a + 1; b < NLINES; b++) {
                                            uf_union(pair_idx(a, b), pair_idx(perm[a], perm[b]));
                                        }
                                    }
                                }
                            }
                        }
                        if (match_g != orbits[o].stab_pgl2) {
                            fprintf(stderr, "ERROR: Desarguesian match_g=%d != stab=%d\n",
                                    match_g, orbits[o].stab_pgl2);
                            exit(1);
                        }
                    } else {
                        /* Non-Desarguesian: find PGL(2,p) canonical form and mark orbit */
                        pgl2_canon(mats, &canon, &stab);
                        int oid = find_orbit(&canon);
                        if (oid < 0) {
                            fprintf(stderr, "ERROR: normalized spread not found in hash table!\n");
                            exit(1);
                        }
                        if (orbits[oid].type_id < 0) {
                            orbits[oid].type_id = tid;
                            st->norm_count += orbits[oid].mult;
                        } else if (orbits[oid].type_id != tid) {
                            fprintf(stderr, "ERROR: orbit collision between types %d and %d!\n",
                                    orbits[oid].type_id, tid);
                            exit(1);
                        }
                        if (oid == o) {
                            /* Found automorphisms! */
                            for (int g = 0; g < n_pgl2; g++) {
                                uint16_t gm = pgl2_list[g];
                                uint16_t gi = pgl2_inv[g];
                                int ok = 1;
                                for (int t = 0; t < Q; t++) {
                                    if (!in_rep[mat_mul[mat_mul[gm][mats[t]]][gi]]) {
                                        ok = 0; break;
                                    }
                                }
                                if (ok) {
                                    aut_cnt++;
                                    int ga, gb, gc, gd;
                                    dec_mat(gm, &ga, &gb, &gc, &gd);
                                    int Mmap[16];
                                    for (int c = 0; c < 4; c++) {
                                        Mmap[0 * 4 + c] = mod_p(ga * T[0 * 4 + c] + gb * T[1 * 4 + c]);
                                        Mmap[1 * 4 + c] = mod_p(gc * T[0 * 4 + c] + gd * T[1 * 4 + c]);
                                        Mmap[2 * 4 + c] = mod_p(ga * T[2 * 4 + c] + gb * T[3 * 4 + c]);
                                        Mmap[3 * 4 + c] = mod_p(gc * T[2 * 4 + c] + gd * T[3 * 4 + c]);
                                    }
                                    int perm[MAX_LINES];
                                    uint32_t seen_perm = 0;
                                    for (int l = 0; l < NLINES; l++) {
                                        if (l == i) {
                                            perm[l] = Q;
                                        } else {
                                            int ml = apply_T_get_mat(Mmap, &st->lines[l]);
                                            Line4 img;
                                            line_from_spread_elem(ml, &img);
                                            perm[l] = find_line_by_code(line_canon_code(&img));
                                        }
                                        if (perm[l] < 0 || (seen_perm & (1U << perm[l]))) {
                                            fprintf(stderr, "ERROR: invalid aut permutation!\n");
                                            exit(1);
                                        }
                                        seen_perm |= 1U << perm[l];
                                    }
                                    for (int a = 0; a < NLINES; a++) {
                                        for (int b = a + 1; b < NLINES; b++) {
                                            uf_union(pair_idx(a, b), pair_idx(perm[a], perm[b]));
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }

        st->aut_order = aut_cnt;
        int64_t expected_norm = (total_triples * n_pgl2) / aut_cnt;
        if ((total_triples * n_pgl2) % aut_cnt != 0 || st->norm_count != expected_norm) {
            fprintf(stderr, "ERROR: mass formula failed for type %d: norm=%ld expected=%ld aut=%ld\n",
                    tid, (long)st->norm_count, (long)expected_norm, (long)aut_cnt);
            exit(1);
        }
        total_mass += st->norm_count;

        /* Extract pair orbit representatives */
        int pair_sum = 0;
        st->n_pair_orbits = 0;
        for (int a = 0; a < NLINES; a++) {
            for (int b = a + 1; b < NLINES; b++) {
                int id = pair_idx(a, b);
                if (uf_find(id) == id) {
                    int idx = st->n_pair_orbits++;
                    if (idx >= 64) { fprintf(stderr, "ERROR: >64 pair orbits\n"); exit(1); }
                    st->pair_rep_a[idx] = (uint8_t)a;
                    st->pair_rep_b[idx] = (uint8_t)b;
                    st->pair_orbit_size[idx] = uf_size[id];
                    pair_sum += uf_size[id];
                }
            }
        }
        if (pair_sum != NLINES * (NLINES - 1) / 2) {
            fprintf(stderr, "ERROR: pair orbit sizes sum %d != %d\n",
                    pair_sum, NLINES * (NLINES - 1) / 2);
            exit(1);
        }
    }

    if (total_mass != total_norm_spreads) {
        fprintf(stderr, "ERROR: total mass %ld != %ld\n", (long)total_mass, (long)total_norm_spreads);
        exit(1);
    }
}

/* ---------- Stage 3: Independent 6x6 rank check & lift formula test ---------- */

/* Lines in F_p^6 = V + V + V as 6x2 matrices */
static void line6_from_ab(int A, int B, int L[6][2]) {
    int a1, a2, a3, a4, b1, b2, b3, b4;
    dec_mat(A, &a1, &a2, &a3, &a4);
    dec_mat(B, &b1, &b2, &b3, &b4);
    L[0][0] = 1;  L[0][1] = 0;
    L[1][0] = 0;  L[1][1] = 1;
    L[2][0] = a1; L[2][1] = a2;
    L[3][0] = a3; L[3][1] = a4;
    L[4][0] = b1; L[4][1] = b2;
    L[5][0] = b3; L[5][1] = b4;
}

static void line6_E2(int L[6][2]) {
    memset(L, 0, sizeof(int) * 12);
    L[2][0] = 1; L[3][1] = 1;
}

static void line6_E3(int L[6][2]) {
    memset(L, 0, sizeof(int) * 12);
    L[4][0] = 1; L[5][1] = 1;
}

static int triple_full_rank6(const int L1[6][2], const int L2[6][2], const int L3[6][2]) {
    int M[36];
    for (int r = 0; r < 6; r++) {
        M[r * 6 + 0] = L1[r][0]; M[r * 6 + 1] = L1[r][1];
        M[r * 6 + 2] = L2[r][0]; M[r * 6 + 3] = L2[r][1];
        M[r * 6 + 4] = L3[r][0]; M[r * 6 + 5] = L3[r][1];
    }
    return rank_mod_p(6, 6, M) == 6;
}

static uint64_t rng_state = 0x123456789ABCDEF0ULL;
static uint32_t rng_next(void) {
    uint64_t x = rng_state;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    rng_state = x;
    return (uint32_t)(x >> 32);
}

static int verify_lift_formulas(int n_samples) {
    int checks = 0;
    int L1[6][2], L2[6][2], L3[6][2];
    int L_E1[6][2], L_E2[6][2], L_E3[6][2], L_D[6][2];
    line6_from_ab(M_ZERO, M_ZERO, L_E1);
    line6_from_ab(M_ID, M_ID, L_D);
    line6_E2(L_E2);
    line6_E3(L_E3);

    for (int i = 0; i < n_samples; i++) {
        int Ar = (int)(rng_next() % (uint32_t)NMATS);
        int As = (int)(rng_next() % (uint32_t)NMATS);
        int At = (int)(rng_next() % (uint32_t)NMATS);
        if (mat_inv[mat_sub[As][Ar]] < 0) continue;
        if (mat_inv[mat_sub[At][Ar]] < 0) continue;
        if (mat_inv[mat_sub[At][As]] < 0) continue;

        int Br = (int)(rng_next() % (uint32_t)NMATS);
        int Bs = (int)(rng_next() % (uint32_t)NMATS);
        int Bt = (int)(rng_next() % (uint32_t)NMATS);
        line6_from_ab(Ar, Br, L1);
        line6_from_ab(As, Bs, L2);
        line6_from_ab(At, Bt, L3);

        /* General triple (r, s, t) */
        int rk_ok = triple_full_rank6(L1, L2, L3);
        int M = mat_add[Br][mat_mul[mat_mul[mat_sub[Bs][Br]][mat_inv[mat_sub[As][Ar]]]][mat_sub[At][Ar]]];
        int fm_ok = (mat_det[mat_sub[Bt][M]] != 0);
        if (rk_ok != fm_ok) {
            fprintf(stderr, "MISMATCH general triple!\n");
            exit(1);
        }
        checks++;

        /* With E2: (E2, r, s) */
        int rk_e2 = triple_full_rank6(L_E2, L1, L2);
        int fm_e2 = (mat_det[mat_sub[Bs][Br]] != 0);
        if (rk_e2 != fm_e2) {
            fprintf(stderr, "MISMATCH E2 condition!\n");
            exit(1);
        }
        checks++;

        /* With E3: (E3, r, s) -> guaranteed by partial spread */
        int rk_e3 = triple_full_rank6(L_E3, L1, L2);
        if (!rk_e3) {
            fprintf(stderr, "MISMATCH E3 condition!\n");
            exit(1);
        }
        checks++;

        /* Unary conditions with E1, E2, Delta (need At != 0, I mod singular) */
        if (mat_inv[At] >= 0 && mat_inv[mat_sub[At][M_ID]] >= 0) {
            if (triple_full_rank6(L_E1, L_E2, L3) != (mat_det[Bt] != 0)) {
                fprintf(stderr, "MISMATCH unary 0!\n"); exit(1);
            }
            if (triple_full_rank6(L_D, L_E2, L3) != (mat_det[mat_sub[Bt][M_ID]] != 0)) {
                fprintf(stderr, "MISMATCH unary I!\n"); exit(1);
            }
            if (triple_full_rank6(L_E1, L_D, L3) != (mat_det[mat_sub[Bt][At]] != 0)) {
                fprintf(stderr, "MISMATCH unary A_t!\n"); exit(1);
            }
            checks += 3;
        }
    }
    return checks;
}

/* ---------- Stage 4: Exhaustive Lift Search ---------- */

/* Augmented variable indices:
 *   0 .. NVARS-1 : the lifted lines X_t = (I, A_t, B_t)
 *   NVARS        : E_1 = (I, 0, 0)
 *   NVARS + 1    : Delta = (I, I, I)
 */
static uint16_t A_aug[MAX_VARS + 2];
/* coeff[r][s][t] = (A_s - A_r)^{-1} * (A_t - A_r) */
static uint16_t coeff[MAX_VARS + 2][MAX_VARS + 2][MAX_VARS];
static uint16_t B_val[MAX_VARS + 2];
static uint8_t  assigned[MAX_VARS];
static int      assigned_list[MAX_VARS + 2];

static uint64_t g_nodes;
static int      g_max_depth;
static int      g_lifts;
static int      g_verified_lifts;

static inline int bitset_popcount(const Bitset *b) {
    int c = 0;
    for (int i = 0; i < NWORDS; i++) c += __builtin_popcountll(b->w[i]);
    return c;
}

static inline int bitset_and_count(Bitset *dst, const Bitset *mask) {
    int c = 0;
    for (int i = 0; i < NWORDS; i++) {
        uint64_t v = dst->w[i] & mask->w[i];
        dst->w[i] = v;
        c += __builtin_popcountll(v);
    }
    return c;
}

static void verify_full_lift_by_rank(void) {
    int total = NVARS + 4; /* E1, E2, E3, Delta + NVARS lines */
    int L[MAX_Q][6][2];
    line6_from_ab(M_ZERO, M_ZERO, L[0]);
    line6_E2(L[1]);
    line6_E3(L[2]);
    line6_from_ab(M_ID, M_ID, L[3]);
    for (int t = 0; t < NVARS; t++) {
        line6_from_ab(A_aug[t], B_val[t], L[4 + t]);
    }
    for (int i = 0; i < total; i++) {
        for (int j = i + 1; j < total; j++) {
            for (int k = j + 1; k < total; k++) {
                if (!triple_full_rank6(L[i], L[j], L[k])) {
                    fprintf(stderr, "ERROR: lift failed 6x6 rank check (%d,%d,%d)!\n", i, j, k);
                    exit(1);
                }
            }
        }
    }
    g_verified_lifts++;

    /* Also check that all Q projections of this lifted pseudo-arc are Desarguesian! */
    for (int u = 0; u < total; u++) {
        /* Project from L[u] to F_p^4: pick a 4x6 quotient matrix whose kernel is L[u] */
        int K[6][2];
        memcpy(K, L[u], sizeof(K));
        /* Find 4 standard basis indices complementary to K (using RREF on K^T) */
        int R[2][6];
        for (int r = 0; r < 2; r++)
            for (int c = 0; c < 6; c++)
                R[r][c] = mod_p(K[c][r]);
        int piv_col[2] = {-1, -1};
        int row = 0;
        for (int col = 0; col < 6 && row < 2; col++) {
            int pr = -1;
            for (int r = row; r < 2; r++) if (R[r][col]) { pr = r; break; }
            if (pr < 0) continue;
            if (pr != row) for (int c = 0; c < 6; c++) { int t = R[row][c]; R[row][c] = R[pr][c]; R[pr][c] = t; }
            int inv = inv_p(R[row][col]);
            for (int c = 0; c < 6; c++) R[row][c] = (R[row][c] * inv) % P;
            for (int r = 0; r < 2; r++) {
                if (r == row || !R[r][col]) continue;
                int fac = R[r][col];
                for (int c = 0; c < 6; c++) R[r][c] = mod_p(R[r][c] - fac * R[row][c]);
            }
            piv_col[row++] = col;
        }
        int keep[4], nk = 0;
        for (int c = 0; c < 6; c++) {
            if (c != piv_col[0] && c != piv_col[1]) keep[nk++] = c;
        }
        /* Exact 4x6 quotient map Qmat with Qmat * L[u] == 0 and rank(Qmat) == 4 */
        int Qmat[4][6];
        memset(Qmat, 0, sizeof(Qmat));
        for (int r = 0; r < 4; r++) {
            Qmat[r][keep[r]] = 1;
            Qmat[r][piv_col[0]] = mod_p(-R[0][keep[r]]);
            Qmat[r][piv_col[1]] = mod_p(-R[1][keep[r]]);
        }
        Line4 plines[MAX_Q];
        int np = 0;
        for (int v = 0; v < total; v++) {
            if (v == u) continue;
            for (int r = 0; r < 4; r++) {
                int s0 = 0, s1 = 0;
                for (int c = 0; c < 6; c++) {
                    s0 += Qmat[r][c] * L[v][c][0];
                    s1 += Qmat[r][c] * L[v][c][1];
                }
                plines[np].v[r][0] = (int8_t)mod_p(s0);
                plines[np].v[r][1] = (int8_t)mod_p(s1);
            }
            np++;
        }
        /* Normalize first 3 projected lines to (inf, 0, I) and check they all lie in a field F_p[N] */
        int T[16];
        if (!normalize_triple_mat(&plines[0], &plines[1], &plines[2], T)) {
            fprintf(stderr, "ERROR: projection triple not skew!\n");
            exit(1);
        }
        int proj_mats[MAX_Q];
        int nm = 0;
        proj_mats[nm++] = M_ZERO;
        proj_mats[nm++] = M_ID;
        for (int v = 3; v < np; v++) {
            int m = apply_T_get_mat(T, &plines[v]);
            if (m < 0) { fprintf(stderr, "ERROR: projection mat fail\n"); exit(1); }
            proj_mats[nm++] = m;
        }
        /* Find a non-scalar matrix N among proj_mats and verify all proj_mats are in F_p[N] */
        int N = -1;
        for (int v = 0; v < nm; v++) {
            int a, b, c, d;
            dec_mat(proj_mats[v], &a, &b, &c, &d);
            if (!(a == d && b == 0 && c == 0)) { N = proj_mats[v]; break; }
        }
        if (N < 0) { fprintf(stderr, "ERROR: projection only scalars\n"); exit(1); }
        uint8_t in_field[MAX_MATS];
        memset(in_field, 0, (size_t)NMATS);
        int na, nb, nc, nd;
        dec_mat(N, &na, &nb, &nc, &nd);
        for (int x = 0; x < P; x++)
            for (int y = 0; y < P; y++)
                in_field[enc_mat(mod_p(x + y * na), mod_p(y * nb), mod_p(y * nc), mod_p(x + y * nd))] = 1;
        for (int v = 0; v < nm; v++) {
            if (!in_field[proj_mats[v]]) {
                fprintf(stderr, "ERROR: LIFT HAS NON-DESARGUESIAN PROJECTION u=%d!\n", u);
                exit(1);
            }
        }
    }
}

static inline int bitset_and_nz(Bitset *dst, const Bitset *mask) {
    if (NWORDS == 10) {
        uint64_t any = 0;
        any |= (dst->w[0] &= mask->w[0]);
        any |= (dst->w[1] &= mask->w[1]);
        any |= (dst->w[2] &= mask->w[2]);
        any |= (dst->w[3] &= mask->w[3]);
        any |= (dst->w[4] &= mask->w[4]);
        any |= (dst->w[5] &= mask->w[5]);
        any |= (dst->w[6] &= mask->w[6]);
        any |= (dst->w[7] &= mask->w[7]);
        any |= (dst->w[8] &= mask->w[8]);
        any |= (dst->w[9] &= mask->w[9]);
        return any != 0;
    }
    uint64_t any = 0;
    for (int i = 0; i < NWORDS; i++) any |= (dst->w[i] &= mask->w[i]);
    return any != 0;
}

static inline int bitset_popcount_fast(const Bitset *b) {
    if (NWORDS == 10) {
        return __builtin_popcountll(b->w[0]) + __builtin_popcountll(b->w[1])
             + __builtin_popcountll(b->w[2]) + __builtin_popcountll(b->w[3])
             + __builtin_popcountll(b->w[4]) + __builtin_popcountll(b->w[5])
             + __builtin_popcountll(b->w[6]) + __builtin_popcountll(b->w[7])
             + __builtin_popcountll(b->w[8]) + __builtin_popcountll(b->w[9]);
    }
    int c = 0;
    for (int i = 0; i < NWORDS; i++) c += __builtin_popcountll(b->w[i]);
    return c;
}

static void lift_dfs(int depth, const Bitset dom[MAX_VARS], const int dom_cnt[MAX_VARS], int pre_var) {
    g_nodes++;
    if (depth > g_max_depth) g_max_depth = depth;
    if (depth == NVARS) {
        g_lifts++;
        verify_full_lift_by_rank();
        return;
    }

    int var = pre_var;
    if (var < 0) {
        int best_cnt = NMATS + 1;
        for (int t = 0; t < NVARS; t++) {
            if (assigned[t]) continue;
            int c = dom_cnt[t];
            if (c == 0) return;
            if (c < best_cnt) {
                best_cnt = c;
                var = t;
                if (c == 1) break;
            }
        }
        if (var < 0) return;
    }

    assigned[var] = 1;
    int n_assigned = 2 + depth;
    assigned_list[n_assigned] = var;

    /* Pack unassigned vars and sort ascending by current domain size (check tightest first!) */
    int unass[MAX_VARS], nu = 0;
    for (int t = 0; t < NVARS; t++) {
        if (!assigned[t]) {
            int j = nu++;
            while (j > 0 && dom_cnt[unass[j - 1]] > dom_cnt[t]) {
                unass[j] = unass[j - 1];
                j--;
            }
            unass[j] = t;
        }
    }

    for (int wi = 0; wi < NWORDS; wi++) {
        uint64_t word = dom[var].w[wi];
        while (word) {
            int bit = __builtin_ctzll(word);
            word &= word - 1;
            int val = (wi << 6) + bit;
            B_val[var] = (uint16_t)val;

            Bitset ndom[MAX_VARS];
            int ncnt[MAX_VARS];
            int ok = 1;
            int next_var = -1;
            int next_best = NMATS + 1;
            const Bitset *im_val = &inv_mask[val];

            uint16_t br_arr[MAX_VARS + 2];
            uint16_t diff_arr[MAX_VARS + 2];
            for (int ri = 0; ri < n_assigned; ri++) {
                int r = assigned_list[ri];
                uint16_t br = B_val[r];
                br_arr[ri] = br;
                diff_arr[ri] = mat_sub[val][br];
            }

            for (int ui = 0; ui < nu; ui++) {
                int t = unass[ui];
                Bitset cur = dom[t];

                if (!bitset_and_nz(&cur, im_val)) { ok = 0; break; }

                for (int ri = 0; ri < n_assigned; ri++) {
                    int r = assigned_list[ri];
                    uint16_t M = mat_add[br_arr[ri]][mat_mul[diff_arr[ri]][coeff[r][var][t]]];
                    if (!bitset_and_nz(&cur, &inv_mask[M])) { ok = 0; break; }
                }
                if (!ok) break;

                int c = bitset_popcount_fast(&cur);
                ndom[t] = cur;
                ncnt[t] = c;
                if (c < next_best) {
                    next_best = c;
                    next_var = t;
                }
            }
            if (ok) lift_dfs(depth + 1, ndom, ncnt, next_var);
        }
    }

    assigned[var] = 0;
}

static void solve_pair_orbit(const SpreadType *st, int pa, int pb, int shift_anchor) {
    /* Build partial spread P = S \ {pa, pb} of size Q - 1 */
    Line4 P_lines[MAX_LINES];
    int np = 0;
    for (int i = 0; i < NLINES; i++) {
        if (i == pa || i == pb) continue;
        P_lines[np++] = st->lines[i];
    }
    if (np != Q - 1) { fprintf(stderr, "ERROR: np=%d\n", np); exit(1); }

    /* Choose 3 lines of P to become (E2=inf, E1=0, Delta=I) */
    int i0 = shift_anchor % np;
    int i1 = (shift_anchor + 1) % np;
    int i2 = (shift_anchor + 2) % np;

    int T[16];
    if (!normalize_triple_mat(&P_lines[i0], &P_lines[i1], &P_lines[i2], T)) {
        fprintf(stderr, "ERROR: normalize P failed\n");
        exit(1);
    }

    int nv = 0;
    for (int i = 0; i < np; i++) {
        if (i == i0 || i == i1 || i == i2) continue;
        int m = apply_T_get_mat(T, &P_lines[i]);
        if (m < 0 || mat_inv[m] < 0 || mat_inv[mat_sub[m][M_ID]] < 0) {
            fprintf(stderr, "ERROR: invalid A_t in partial spread\n");
            exit(1);
        }
        A_aug[nv++] = (uint16_t)m;
    }
    if (nv != NVARS) { fprintf(stderr, "ERROR: nv=%d != %d\n", nv, NVARS); exit(1); }
    A_aug[NVARS]     = (uint16_t)M_ZERO;
    A_aug[NVARS + 1] = (uint16_t)M_ID;
    B_val[NVARS]     = (uint16_t)M_ZERO;
    B_val[NVARS + 1] = (uint16_t)M_ID;

    /* Sanity: all pairs in A_aug have invertible difference */
    for (int i = 0; i < NVARS + 2; i++) {
        for (int j = i + 1; j < NVARS + 2; j++) {
            if (mat_inv[mat_sub[A_aug[j]][A_aug[i]]] < 0) {
                fprintf(stderr, "ERROR: A_aug not a partial spread set!\n");
                exit(1);
            }
        }
    }

    /* Precompute coeff[r][s][t] = (A_s - A_r)^{-1} * (A_t - A_r) */
    for (int r = 0; r < NVARS + 2; r++) {
        for (int s = 0; s < NVARS; s++) {
            if (r == s) continue;
            int inv_sr = mat_inv[mat_sub[A_aug[s]][A_aug[r]]];
            for (int t = 0; t < NVARS; t++) {
                if (t == s || t == r) continue;
                coeff[r][s][t] = mat_mul[inv_sr][mat_sub[A_aug[t]][A_aug[r]]];
            }
        }
    }

    /* Initial domains: unary conditions B_t not in S_0, I+S_0, A_t+S_0 */
    Bitset dom[MAX_VARS];
    int dom_cnt[MAX_VARS];
    for (int t = 0; t < NVARS; t++) {
        dom[t] = all_mats_mask;
        bitset_and_count(&dom[t], &inv_mask[M_ZERO]);
        bitset_and_count(&dom[t], &inv_mask[M_ID]);
        dom_cnt[t] = bitset_and_count(&dom[t], &inv_mask[A_aug[t]]);
    }

    memset(assigned, 0, sizeof(assigned));
    assigned_list[0] = NVARS;     /* E_1 */
    assigned_list[1] = NVARS + 1; /* Delta */

    lift_dfs(0, dom, dom_cnt, -1);
}

static int cmp_type_aut(const void *a, const void *b) {
    const SpreadType *x = (const SpreadType *)a;
    const SpreadType *y = (const SpreadType *)b;
    if (x->is_desarguesian != y->is_desarguesian) return x->is_desarguesian - y->is_desarguesian;
    if (x->aut_order != y->aut_order) return (x->aut_order < y->aut_order) ? -1 : 1;
    if (x->n_pair_orbits != y->n_pair_orbits) return x->n_pair_orbits - y->n_pair_orbits;
    return memcmp(x->rep.m, y->rep.m, (size_t)Q * sizeof(uint16_t));
}

int main(int argc, char **argv) {
    int p = 5;
    int anchor_shift = 0;
    int range_lo = 0, range_hi = MAX_TYPES;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--p") == 0 && i + 1 < argc) p = atoi(argv[++i]);
        else if (strcmp(argv[i], "--anchor") == 0 && i + 1 < argc) anchor_shift = atoi(argv[++i]);
        else if (strcmp(argv[i], "--range") == 0 && i + 2 < argc) {
            range_lo = atoi(argv[++i]);
            range_hi = atoi(argv[++i]);
        }
    }
    if (p != 3 && p != 5) {
        fprintf(stderr, "Usage: %s --p {3|5} [--anchor N] [--range A B]\n", argv[0]);
        return 1;
    }

    init_tables(p);
    printf("=== Independent Check p=%d (q=%d) ===\n", P, Q);

    int fchecks = verify_lift_formulas(p == 3 ? 2000 : 10000);
    printf("Formula vs 6x6 rank checks: %d / %d OK\n", fchecks, fchecks);

    enumerate_all_spreads();
    printf("Normalized spread sets: %ld\n", (long)total_norm_spreads);
    printf("PGL(2,%d)-orbits of normalized spread sets: %d\n", P, n_orbits);

    classify_spreads_and_pairs();
    qsort(types, (size_t)n_types, sizeof(SpreadType), cmp_type_aut);

    int64_t total_triples = (int64_t)NLINES * Q * (Q - 1);
    int64_t mass_sum = 0;
    int nondes_orbits = 0;
    int des_orbits = 0;
    printf("PGL(4,%d) spread types: %d (mass formula: sum %ld*%d/|Aut|)\n",
           P, n_types, (long)total_triples, n_pgl2);
    printf("idx | des | |Aut|  | norm_cnt | pair_orbits | orbit_sizes\n");
    for (int i = 0; i < n_types; i++) {
        SpreadType *st = &types[i];
        mass_sum += st->norm_count;
        if (st->is_desarguesian) des_orbits += st->n_pair_orbits;
        else nondes_orbits += st->n_pair_orbits;
        printf("%3d |  %d  | %6ld | %8ld | %11d |",
               i, st->is_desarguesian, (long)st->aut_order,
               (long)st->norm_count, st->n_pair_orbits);
        /* Sort orbit sizes for deterministic readability */
        int osz[64];
        for (int k = 0; k < st->n_pair_orbits; k++) osz[k] = st->pair_orbit_size[k];
        for (int a = 0; a < st->n_pair_orbits; a++)
            for (int b = a + 1; b < st->n_pair_orbits; b++)
                if (osz[b] < osz[a]) { int t = osz[a]; osz[a] = osz[b]; osz[b] = t; }
        for (int k = 0; k < st->n_pair_orbits; k++) printf(" %d", osz[k]);
        printf("\n");
    }
    printf("Mass sum: %ld (matches %ld: %s)\n",
           (long)mass_sum, (long)total_norm_spreads,
           mass_sum == total_norm_spreads ? "YES" : "NO");
    printf("Pair orbits: %d non-Desarguesian, %d Desarguesian, %d total\n",
           nondes_orbits, des_orbits, nondes_orbits + des_orbits);

    /* Run exhaustive lift search */
    uint64_t nondes_nodes = 0, des_nodes = 0;
    int nondes_max_depth = 0, nondes_lifts = 0, nondes_ver = 0;
    int des_max_depth = 0, des_lifts = 0, des_ver = 0;

    printf("\n=== Lift Search (anchor_shift=%d) ===\n", anchor_shift);
    for (int i = 0; i < n_types; i++) {
        if (i < range_lo || i >= range_hi) continue;
        SpreadType *st = &types[i];
        uint64_t t_nodes = 0;
        int t_max_d = 0, t_lifts = 0;
        for (int k = 0; k < st->n_pair_orbits; k++) {
            g_nodes = 0; g_max_depth = 0; g_lifts = 0; g_verified_lifts = 0;
            solve_pair_orbit(st, st->pair_rep_a[k], st->pair_rep_b[k], anchor_shift);
            t_nodes += g_nodes;
            if (g_max_depth > t_max_d) t_max_d = g_max_depth;
            t_lifts += g_lifts;
            if (st->is_desarguesian) {
                des_nodes += g_nodes;
                if (g_max_depth > des_max_depth) des_max_depth = g_max_depth;
                des_lifts += g_lifts;
                des_ver += g_verified_lifts;
            } else {
                nondes_nodes += g_nodes;
                if (g_max_depth > nondes_max_depth) nondes_max_depth = g_max_depth;
                nondes_lifts += g_lifts;
                nondes_ver += g_verified_lifts;
            }
        }
        printf("type %2d (des=%d, aut=%6ld, orbits=%2d): nodes=%10lu, max_depth=%2d/%d, lifts=%d\n",
               i, st->is_desarguesian, (long)st->aut_order, st->n_pair_orbits,
               (unsigned long)t_nodes, t_max_d, NVARS, t_lifts);
        fflush(stdout);
    }

    printf("\nSUMMARY p=%d:\n", P);
    printf("  Non-Desarguesian (%d pair orbits): lifts=%d, verified=%d, max_depth=%d/%d (max partial arc=%d), nodes=%lu\n",
           nondes_orbits, nondes_lifts, nondes_ver, nondes_max_depth, NVARS, nondes_max_depth + 4, (unsigned long)nondes_nodes);
    printf("  Desarguesian     (%d pair orbits): lifts=%d, verified=%d, max_depth=%d/%d, nodes=%lu\n",
           des_orbits, des_lifts, des_ver, des_max_depth, NVARS, (unsigned long)des_nodes);

    free(orbits);
    return 0;
}
