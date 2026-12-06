/* rang_core.c -- exact GF(2^h) rank computations for the rank arrays A_T
 * (convention of docs/fernziel/R2_LOCH_DATEN.md section 7, rank_array).
 * Integer/table arithmetic only. std C only.
 *
 * stdin:  mode q
 *         k lines: u_0..u_{D-1} v_0..v_{D-1}      (the pair (u_i, v_i) of column i)
 *         then mode-specific input.
 * modes:
 *   exact : stdout (binary) = mask uint8[q^k] (1 iff rank < k, lexicographic order),
 *           then for c = 0..k-1, for v in Q^n (lexicographic, coords I = {0..k-1}\{c}
 *           increasing): int16 little-endian  -1 if E fails, else predicted f_c(v)
 *           (sum over b with y_b in Pi of (q if l = 0 else 1)).
 *   holes : then line "M", then M lines "c v_0 .. v_{n-1}".
 *           stdout text per sample: "fdef pred d0chk"
 *           fdef = f_c(v) by the definition (honest rank tests of all words
 *           v with coord b -> beta (all b != c, all beta incl. v_b), coord c -> gamma),
 *           pred = criterion value (-1 if E fails), d0chk = 1 if the distance-0
 *           tests agreed for all b (consistency), else 0.
 *   cells : then line "M", then M lines "a b c tau_0 .. tau_{t-1}" (tau on the
 *           other columns in increasing order). stdout text per sample:
 *           "m al be ga al be ga ..." listing the rows of the cell restricted to S.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXD 24
#define MAXK 20
#define MAXQ 18

static int q, s, k, D, n, t;
static uint8_t MUL[16][16], INV[16];
static uint8_t U[MAXK][MAXD], V[MAXK][MAXD];
static uint8_t IMG[MAXK][MAXQ][MAXD];

typedef struct { uint8_t row[MAXD + 2][MAXD]; int piv[MAXD + 2]; int r; } Basis;

static uint8_t gmul(int a, int b) {
    /* reduction polynomials: s==2: GF(2) (as in R2_LOCH_DATEN, value 3, never
       effective for bits); s==4: z^2+z+1; s==8: z^3+z+1; s==16: z^4+z+1 */
    int poly = (s == 2) ? 3 : (s == 4) ? 7 : (s == 8) ? 11 : 19;
    int v = 0;
    while (b) {
        if (b & 1) v ^= a;
        b >>= 1; a <<= 1;
        if (a & s) a ^= poly;
    }
    return (uint8_t)v;
}

static void reduce(const Basis *B, int upto, uint8_t *vec) {
    for (int j = 0; j < upto; j++) {
        uint8_t c = vec[B->piv[j]];
        if (c) { const uint8_t *rw = B->row[j]; for (int h = 0; h < D; h++) vec[h] ^= MUL[c][rw[h]]; }
    }
}
static int iszero(const uint8_t *v) { for (int h = 0; h < D; h++) if (v[h]) return 0; return 1; }

/* returns 1 if vec independent of B (and adds it), 0 otherwise */
static int addvec(Basis *B, const uint8_t *src) {
    uint8_t vec[MAXD]; memcpy(vec, src, D);
    reduce(B, B->r, vec);
    int p = -1; for (int h = 0; h < D; h++) if (vec[h]) { p = h; break; }
    if (p < 0) return 0;
    uint8_t iv = INV[vec[p]];
    for (int h = 0; h < D; h++) B->row[B->r][h] = MUL[iv][vec[h]];
    B->piv[B->r] = p; B->r++;
    return 1;
}

/* are a, b linearly dependent (incl. zero)? */
static int dep2(const uint8_t *a, const uint8_t *b) {
    int p = -1; for (int h = 0; h < D; h++) if (a[h]) { p = h; break; }
    if (p < 0) return 1;
    uint8_t lam = MUL[b[p]][INV[a[p]]];
    for (int h = 0; h < D; h++) if (b[h] != MUL[lam][a[h]]) return 0;
    return 1;
}

/* criterion: c, vI[0..n-1] symbols on I; returns -1 if E fails, else predicted f */
static int criterion(int c, const int *vI) {
    Basis P; P.r = 0;
    int idx = 0;
    for (int i = 0; i < k; i++) { if (i == c) continue;
        if (!addvec(&P, IMG[i][vI[idx]])) return -1;
        idx++; }
    if (!addvec(&P, U[c])) return -1;
    if (!addvec(&P, V[c])) return -1;
    int f = 0; idx = 0;
    for (int b = 0; b < k; b++) { if (b == c) continue;
        int sym = vI[idx++];
        uint8_t y[MAXD];
        memcpy(y, sym < s ? V[b] : U[b], D);
        reduce(&P, P.r, y);
        if (!iszero(y)) continue;                 /* y_b not in Pi */
        memcpy(y, sym < s ? V[b] : U[b], D);
        reduce(&P, n, y);                         /* prefix = basis of span(x_I) */
        f += iszero(y) ? q : 1;
    }
    return f;
}

/* definition: f_c(v) by honest rank tests */
static int definition(int c, const int *vI, int *d0ok) {
    int full[MAXK];
    int idx = 0;
    for (int i = 0; i < k; i++) { if (i == c) { full[i] = -1; continue; } full[i] = vI[idx++]; }
    int f = 0, d0ref = -1; *d0ok = 1;
    for (int b = 0; b < k; b++) { if (b == c) continue;
        Basis B; B.r = 0; int def = 0;
        for (int i = 0; i < k; i++) { if (i == b || i == c) continue; if (!addvec(&B, IMG[i][full[i]])) def = 1; }
        uint8_t rb[MAXQ][MAXD], rc[MAXQ][MAXD];
        if (!def) {
            for (int x = 0; x < q; x++) { memcpy(rb[x], IMG[b][x], D); reduce(&B, B.r, rb[x]);
                                          memcpy(rc[x], IMG[c][x], D); reduce(&B, B.r, rc[x]); }
        }
        int d0 = 0;
        for (int beta = 0; beta < q; beta++) for (int gamma = 0; gamma < q; gamma++) {
            int inA = def ? 1 : dep2(rb[beta], rc[gamma]);
            if (beta == full[b]) d0 += inA; else f += inA;
        }
        if (d0ref < 0) d0ref = d0; else if (d0ref != d0) *d0ok = 0;
    }
    return f + d0ref;
}

int main(void) {
    char mode[16];
    if (scanf("%15s %d", mode, &q) != 2) return 1;
    s = q - 1; k = q + 2; D = q + 4; n = k - 1; t = q - 1;
    for (int a = 0; a < s; a++) for (int b = 0; b < s; b++) MUL[a][b] = gmul(a, b);
    for (int a = 1; a < s; a++) for (int b = 1; b < s; b++) if (MUL[a][b] == 1) INV[a] = (uint8_t)b;
    for (int i = 0; i < k; i++) {
        for (int h = 0; h < D; h++) { int x; if (scanf("%d", &x) != 1) return 2; U[i][h] = (uint8_t)x; }
        for (int h = 0; h < D; h++) { int x; if (scanf("%d", &x) != 1) return 2; V[i][h] = (uint8_t)x; }
        for (int j = 0; j < s; j++) for (int h = 0; h < D; h++) IMG[i][j][h] = U[i][h] ^ MUL[j][V[i][h]];
        for (int h = 0; h < D; h++) IMG[i][s][h] = V[i][h];
    }
    if (!strcmp(mode, "exact")) {
        long long total = 1; for (int i = 0; i < k; i++) total *= q;
        uint8_t *mask = malloc(total);
        int w[MAXK];
        for (long long idx = 0; idx < total; idx++) {
            long long m = idx; for (int i = k - 1; i >= 0; i--) { w[i] = (int)(m % q); m /= q; }
            Basis B; B.r = 0; int good = 0;
            for (int i = 0; i < k; i++) if (!addvec(&B, IMG[i][w[i]])) { good = 1; break; }
            mask[idx] = (uint8_t)good;
        }
        fwrite(mask, 1, total, stdout); free(mask);
        long long tn = total / q;
        int16_t *out = malloc(sizeof(int16_t) * tn);
        for (int c = 0; c < k; c++) {
            for (long long idx = 0; idx < tn; idx++) {
                long long m = idx; for (int i = n - 1; i >= 0; i--) { w[i] = (int)(m % q); m /= q; }
                out[idx] = (int16_t)criterion(c, w);
            }
            fwrite(out, sizeof(int16_t), tn, stdout);
        }
        free(out);
    } else if (!strcmp(mode, "holes")) {
        int M; if (scanf("%d", &M) != 1) return 3;
        int w[MAXK];
        for (int sIdx = 0; sIdx < M; sIdx++) {
            int c; if (scanf("%d", &c) != 1) return 3;
            for (int i = 0; i < n; i++) if (scanf("%d", &w[i]) != 1) return 3;
            int d0ok; int fd = definition(c, w, &d0ok); int pr = criterion(c, w);
            printf("%d %d %d\n", fd, pr, d0ok);
        }
    } else if (!strcmp(mode, "cells")) {
        int M; if (scanf("%d", &M) != 1) return 4;
        for (int sIdx = 0; sIdx < M; sIdx++) {
            int S[3]; int tau[MAXK];
            for (int j = 0; j < 3; j++) if (scanf("%d", &S[j]) != 1) return 4;
            for (int j = 0; j < t; j++) if (scanf("%d", &tau[j]) != 1) return 4;
            Basis B; B.r = 0; int def = 0, ti = 0;
            for (int i = 0; i < k; i++) { if (i == S[0] || i == S[1] || i == S[2]) continue;
                if (!addvec(&B, IMG[i][tau[ti++]])) def = 1; }
            static uint8_t R[3][MAXQ][MAXD];
            for (int j = 0; j < 3; j++) for (int x = 0; x < q; x++) { memcpy(R[j][x], IMG[S[j]][x], D); if (!def) reduce(&B, B.r, R[j][x]); }
            static int lst[MAXQ * MAXQ * MAXQ][3]; int m = 0;
            for (int al = 0; al < q; al++) {
                for (int be = 0; be < q; be++) for (int ga = 0; ga < q; ga++) {
                    int inA;
                    if (def) inA = 1;
                    else {
                        Basis C; C.r = 0;
                        inA = !(addvec(&C, R[0][al]) && addvec(&C, R[1][be]) && addvec(&C, R[2][ga]));
                    }
                    if (inA) { lst[m][0] = al; lst[m][1] = be; lst[m][2] = ga; m++; }
                }
            }
            printf("%d", m);
            for (int j = 0; j < m; j++) printf(" %d %d %d", lst[j][0], lst[j][1], lst[j][2]);
            printf("\n");
        }
    } else return 5;
    return 0;
}
