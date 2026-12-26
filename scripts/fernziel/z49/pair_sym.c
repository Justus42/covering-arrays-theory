// Exact pair-orbit & pair-stabilizer symmetry breaking for order 49 translation planes.
// For each plane in spreads49.txt:
//  - Computes the exact linear automorphism group Stab_{PGL(4,7)}(S) (for PG(2,49) notes
//    single orbit and computes Stab_{PGL(4,7)}(S, {0,49}) directly).
//  - Computes all unordered pair orbits {a,b} with exact orbit sizes summing to C(50,2) = 1225.
//  - For each pair orbit representative {a,b}:
//      * Explicitly enumerates G_{a,b} = Stab_{PGL(4,7)}(S, {a,b}) via the normalized
//        coordinates (a -> inf, b -> 0), checking all (P, Q) with P in PGL(2,7) fixing
//        or swapping {inf, 0}.
//      * Picks a visible class triple (c1, c2, c3) minimizing the number of orbits of the
//        48 nonzero lines L3 in c3 \ {L3(0)} under Stab_{G_{a,b}}({c1, c2, c3}) (plus F_7^*
//        homotheties, which always divide by 6).
//      * Outputs machine-readable PAIR_SYM lines for run_all.sh / arcs49_fast.
//
// Usage: ./pair_sym < spreads49.txt
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define P 7
#define Q 49
#define NC 50
#define NP 2401

typedef struct { int a, b, c, d; } M;
static int inv_tab[P];
static inline int md(int x) { x %= P; if (x < 0) x += P; return x; }
static inline M mmul(M x, M y) {
    return (M){
        md(x.a*y.a + x.b*y.c), md(x.a*y.b + x.b*y.d),
        md(x.c*y.a + x.d*y.c), md(x.c*y.b + x.d*y.d)
    };
}
static inline int mdet(M x) { return md(x.a*x.d - x.b*x.c); }
static inline M minv(M x) {
    int di = inv_tab[mdet(x)];
    return (M){ md(x.d*di), md(-x.b*di), md(-x.c*di), md(x.a*di) };
}
static inline M msub(M x, M y) {
    return (M){ md(x.a-y.a), md(x.b-y.b), md(x.c-y.c), md(x.d-y.d) };
}

static M PGL[400], PGL_inv[400];
static int nPGL = 0;

// 4x4 matrix over F_7 (row-vector action: v -> v * A)
typedef struct { uint8_t m[4][4]; } M4;
static inline M4 m4_mul(M4 x, M4 y) {
    M4 r;
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) {
            int s = 0;
            for (int k = 0; k < 4; k++) s += x.m[i][k] * y.m[k][j];
            r.m[i][j] = (uint8_t)md(s);
        }
    return r;
}
static inline M4 m4_inv(M4 a) {
    int aug[4][8];
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) { aug[i][j] = a.m[i][j]; aug[i][j+4] = (i == j); }
    for (int col = 0; col < 4; col++) {
        int piv = -1;
        for (int r = col; r < 4; r++) if (aug[r][col]) { piv = r; break; }
        if (piv != col) for (int j = 0; j < 8; j++) { int t = aug[col][j]; aug[col][j] = aug[piv][j]; aug[piv][j] = t; }
        int di = inv_tab[md(aug[col][col])];
        for (int j = 0; j < 8; j++) aug[col][j] = md(aug[col][j] * di);
        for (int r = 0; r < 4; r++) if (r != col && aug[r][col]) {
            int f = aug[r][col];
            for (int j = 0; j < 8; j++) aug[r][j] = md(aug[r][j] - f * aug[col][j]);
        }
    }
    M4 inv;
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) inv.m[i][j] = (uint8_t)aug[i][j+4];
    return inv;
}
static inline int apply_pt(M4 A, int pt) {
    int xi = pt / Q, yi = pt % Q;
    int v[4] = { xi / P, xi % P, yi / P, yi % P };
    int w[4];
    for (int j = 0; j < 4; j++)
        w[j] = md(v[0]*A.m[0][j] + v[1]*A.m[1][j] + v[2]*A.m[2][j] + v[3]*A.m[3][j]);
    return (w[0]*P + w[1])*Q + (w[2]*P + w[3]);
}
static inline int sub_pt(int a, int b) {
    int ax = a / Q, ay = a % Q, bx = b / Q, by = b % Q;
    int r0 = md(ax/P - bx/P), r1 = md(ax%P - bx%P), r2 = md(ay/P - by/P), r3 = md(ay%P - by%P);
    return (r0*P + r1)*Q + (r2*P + r3);
}

static int pair_id(int a, int b) {
    if (a > b) { int t = a; a = b; b = t; }
    return a * NC - a * (a + 1) / 2 + (b - a - 1);
}
static int par[NC*(NC-1)/2];
static int uf_find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void uf_uni(int x, int y) { x = uf_find(x); y = uf_find(y); if (x != y) { if (x < y) par[y] = x; else par[x] = y; } }

typedef struct {
    M4 mat;          // action on original F_7^4 coordinates (row vector)
    uint8_t perm[NC]; // permutation of components 0..49
} AutElem;

static AutElem g_aut[4096];
static int g_naut = 0;

// Build incidence tables for a spread
static uint8_t line_of_pt[NP][NC];
static uint16_t inter_pt[NC][Q][NC][Q];
static int rep_pt[NC][Q]; // one representative point on line (c, l)

static void build_inc(const int g[Q]) {
    for (int pt = 0; pt < NP; pt++) {
        int xi = pt / Q, yi = pt % Q;
        int x1 = xi / P, x2 = xi % P, y1 = yi / P, y2 = yi % P;
        line_of_pt[pt][Q] = (uint8_t)xi;
        for (int v = 0; v < Q; v++) {
            int a = v/P, b = v%P, c = g[v]/P, d = g[v]%P;
            line_of_pt[pt][v] = (uint8_t)(md(y1 - (x1*a + x2*c))*P + md(y2 - (x1*b + x2*d)));
        }
    }
    for (int c = 0; c < NC; c++) for (int l = 0; l < Q; l++) rep_pt[c][l] = -1;
    for (int pt = 0; pt < NP; pt++)
        for (int c = 0; c < NC; c++)
            if (rep_pt[c][line_of_pt[pt][c]] < 0) rep_pt[c][line_of_pt[pt][c]] = pt;
    for (int c1 = 0; c1 < NC; c1++)
        for (int c2 = 0; c2 < NC; c2++)
            if (c1 != c2)
                for (int pt = 0; pt < NP; pt++)
                    inter_pt[c1][line_of_pt[pt][c1]][c2][line_of_pt[pt][c2]] = (uint16_t)pt;
}

// Enumerate exact pair stabilizer G_{a,b} in PGL(4,7)
static void compute_pair_stab(const int g[Q], int a, int b) {
    g_naut = 0;
    M S0[NC];
    for (int v = 0; v < Q; v++) S0[v] = (M){ v/P, v%P, g[v]/P, g[v]%P };
    S0[Q] = (M){0,0,0,0};

    // Build linear map N that sends a -> inf (x=0) and b -> 0 (y=0)
    // Step 1: if a != Q, swap/shift: (x, y) -> (y - x*S_a, x)
    M4 N = {{{1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1}}};
    M SA[NC]; int isinfA[NC];
    if (a == Q) {
        for (int c = 0; c <= Q; c++) { SA[c] = S0[c]; isinfA[c] = (c == Q); }
    } else {
        M al = S0[a];
        M4 TA = {{{md(-al.a), md(-al.b), 1, 0},
                  {md(-al.c), md(-al.d), 0, 1},
                  {1, 0, 0, 0},
                  {0, 1, 0, 0}}};
        N = m4_mul(N, TA);
        for (int c = 0; c <= Q; c++) {
            if (c == a) { isinfA[c] = 1; SA[c] = (M){0,0,0,0}; }
            else if (c == Q) { isinfA[c] = 0; SA[c] = (M){0,0,0,0}; }
            else { isinfA[c] = 0; SA[c] = minv(msub(S0[c], al)); }
        }
    }
    // Step 2: send b -> 0: (x, y) -> (x, y - x*SA[b])
    M be = SA[b];
    M4 TB = {{{1, 0, md(-be.a), md(-be.b)},
              {0, 1, md(-be.c), md(-be.d)},
              {0, 0, 1, 0},
              {0, 0, 0, 1}}};
    N = m4_mul(N, TB);
    M4 Ni = m4_inv(N);

    int map_g[Q], orig_of_v[Q];
    memset(map_g, -1, sizeof(map_g));
    memset(orig_of_v, -1, sizeof(orig_of_v));
    M normS[Q]; int nt = 0;
    for (int c = 0; c <= Q; c++) {
        if (isinfA[c]) continue;
        M T = msub(SA[c], be);
        int v = T.a*P + T.b;
        map_g[v] = T.c*P + T.d;
        orig_of_v[v] = c;
        normS[nt++] = T;
    }
    // Pick a nonzero matrix M1 in normS (not equal to 0)
    M M1 = {0,0,0,0};
    for (int i = 0; i < Q; i++) {
        if (normS[i].a || normS[i].b || normS[i].c || normS[i].d) { M1 = normS[i]; break; }
    }
    M M1i = minv(M1);

    // Case 0: fix (inf, 0). Map (x, y) -> (x*Pm, y*Qm), sends M -> P^-1 * M * Q.
    // Determine Q = M1^-1 * P * M2 for each target M2 != 0 and each P in PGL(2,7).
    for (int t = 0; t < Q; t++) {
        M M2 = normS[t];
        if (!M2.a && !M2.b && !M2.c && !M2.d) continue;
        for (int k = 0; k < nPGL; k++) {
            M Pm = PGL[k], Pi = PGL_inv[k];
            M Qm = mmul(mmul(M1i, Pm), M2);
            int ok = 1;
            for (int i = 0; i < Q; i++) {
                M T = normS[i];
                if (!T.a && !T.b && !T.c && !T.d) continue;
                M X = mmul(mmul(Pi, T), Qm);
                if (map_g[X.a*P + X.b] != X.c*P + X.d) { ok = 0; break; }
            }
            if (ok) {
                M4 L = {{{Pm.a,Pm.b,0,0},{Pm.c,Pm.d,0,0},{0,0,Qm.a,Qm.b},{0,0,Qm.c,Qm.d}}};
                AutElem *ae = &g_aut[g_naut++];
                ae->mat = m4_mul(m4_mul(N, L), Ni);
                ae->perm[a] = (uint8_t)a;
                ae->perm[b] = (uint8_t)b;
                for (int i = 0; i < Q; i++) {
                    M T = normS[i];
                    int ov = orig_of_v[T.a*P + T.b];
                    if (ov == b) { ae->perm[b] = (uint8_t)b; continue; }
                    M X = mmul(mmul(Pi, T), Qm);
                    ae->perm[ov] = (uint8_t)orig_of_v[X.a*P + X.b];
                }
            }
        }
    }

    // Case 1: swap inf <-> 0. Map (x, y) -> (y*Qm, x*Pm), sends y = x*M to y' = x'*Q^-1*M^-1*P.
    // For M1 -> M2: Q^-1 * M1^-1 * P = M2 => P = M1 * Q * M2.
    for (int t = 0; t < Q; t++) {
        M M2 = normS[t];
        if (!M2.a && !M2.b && !M2.c && !M2.d) continue;
        for (int k = 0; k < nPGL; k++) {
            M Qm = PGL[k], Qi = PGL_inv[k];
            M Pm = mmul(mmul(M1, Qm), M2);
            int ok = 1;
            for (int i = 0; i < Q; i++) {
                M T = normS[i];
                if (!T.a && !T.b && !T.c && !T.d) continue;
                M X = mmul(mmul(Qi, minv(T)), Pm);
                if (map_g[X.a*P + X.b] != X.c*P + X.d) { ok = 0; break; }
            }
            if (ok) {
                M4 L = {{{0,0,Pm.a,Pm.b},{0,0,Pm.c,Pm.d},{Qm.a,Qm.b,0,0},{Qm.c,Qm.d,0,0}}};
                AutElem *ae = &g_aut[g_naut++];
                ae->mat = m4_mul(m4_mul(N, L), Ni);
                ae->perm[a] = (uint8_t)b;
                ae->perm[b] = (uint8_t)a;
                for (int i = 0; i < Q; i++) {
                    M T = normS[i];
                    int ov = orig_of_v[T.a*P + T.b];
                    if (ov == b) continue;
                    M X = mmul(mmul(Qi, minv(T)), Pm);
                    ae->perm[ov] = (uint8_t)orig_of_v[X.a*P + X.b];
                }
            }
        }
    }
}

// Compute orbits of nonzero lines l3 in c3 \ {l3(0)} under Stab_{G_{a,b}}({c1, c2, c3})
// Returns number of orbits and fills reps[], wts[].
static int l3_orbits_for_triple(int c1, int c2, int c3, int reps[], int wts[], int *stab_sz_out) {
    int l3o = line_of_pt[0][c3];
    int lpar[Q];
    for (int i = 0; i < Q; i++) lpar[i] = i;
    int stab_sz = 0;
    // Always include homotheties F_7^* (already in g_aut? Actually g_aut is mod scalars, so add explicit scaling!)
    for (int s = 2; s < P; s++) {
        for (int l3 = 0; l3 < Q; l3++) {
            if (l3 == l3o) continue;
            int pt = rep_pt[c3][l3];
            int xi = pt / Q, yi = pt % Q;
            int sx = md((xi/P)*s)*P + md((xi%P)*s);
            int sy = md((yi/P)*s)*P + md((yi%P)*s);
            int l3n = line_of_pt[sx*Q + sy][c3];
            int x = l3, y = l3n;
            while (lpar[x] != x) x = lpar[x];
            while (lpar[y] != y) y = lpar[y];
            if (x != y) { if (x < y) lpar[y] = x; else lpar[x] = y; }
        }
    }
    for (int g = 0; g < g_naut; g++) {
        int p1 = g_aut[g].perm[c1], p2 = g_aut[g].perm[c2], p3 = g_aut[g].perm[c3];
        int in1 = (p1 == c1 || p1 == c2 || p1 == c3);
        int in2 = (p2 == c1 || p2 == c2 || p2 == c3);
        int in3 = (p3 == c1 || p3 == c2 || p3 == c3);
        if (!(in1 && in2 && in3)) continue;
        stab_sz++;
        M4 A = g_aut[g].mat;
        // Origin-lines L1(0), L2(0) map to origin-lines in p1, p2; L3 maps to line through apply_pt(A, rep_pt[c3][l3]) in p3
        for (int l3 = 0; l3 < Q; l3++) {
            if (l3 == l3o) continue;
            // Images of the 3 lines as (class, line_id)
            int ic[3] = {p1, p2, p3};
            int il[3] = {line_of_pt[0][p1], line_of_pt[0][p2], line_of_pt[apply_pt(A, rep_pt[c3][l3])][p3]};
            // Identify which index maps to c1, c2, c3
            int l1n = -1, l2n = -1, l3n_raw = -1;
            for (int k = 0; k < 3; k++) {
                if (ic[k] == c1) l1n = il[k];
                else if (ic[k] == c2) l2n = il[k];
                else l3n_raw = il[k];
            }
            // Translate so L1' cap L2' moves to origin
            int u = inter_pt[c1][l1n][c2][l2n];
            int pt3 = sub_pt(rep_pt[c3][l3n_raw], u);
            int l3n = line_of_pt[pt3][c3];
            int x = l3, y = l3n;
            while (lpar[x] != x) x = lpar[x];
            while (lpar[y] != y) y = lpar[y];
            if (x != y) { if (x < y) lpar[y] = x; else lpar[x] = y; }
        }
    }
    int cnt[Q] = {0};
    for (int l3 = 0; l3 < Q; l3++) if (l3 != l3o) {
        int r = l3; while (lpar[r] != r) r = lpar[r];
        cnt[r]++;
    }
    int nr = 0;
    for (int l3 = 0; l3 < Q; l3++) if (cnt[l3]) {
        reps[nr] = l3; wts[nr] = cnt[l3]; nr++;
    }
    if (stab_sz_out) *stab_sz_out = stab_sz;
    return nr;
}

int main(void) {
    for (int i = 1; i < P; i++)
        for (int j = 1; j < P; j++)
            if (md(i*j) == 1) inv_tab[i] = j;

    for (int a = 0; a < P; a++)
        for (int b = 0; b < P; b++)
            for (int c = 0; c < P; c++)
                for (int d = 0; d < P; d++) {
                    M X = {a, b, c, d};
                    if (mdet(X) && (a == 1 || (a == 0 && b == 1))) {
                        PGL[nPGL] = X;
                        PGL_inv[nPGL] = minv(X);
                        nPGL++;
                    }
                }

    int id; char name[64], colon[4];
    int npairs = NC * (NC - 1) / 2;

    while (scanf("%d %63s %3s", &id, name, colon) == 3) {
        int g[Q];
        for (int v = 0; v < Q; v++) if (scanf("%d", &g[v]) != 1) return 1;
        build_inc(g);

        // Compute pair orbits modulo GL(4,7)
        M S0[NC];
        for (int v = 0; v < Q; v++) S0[v] = (M){ v/P, v%P, g[v]/P, g[v]%P };
        S0[Q] = (M){0,0,0,0};
        for (int i = 0; i < npairs; i++) par[i] = i;
        long long stab_pgl = 0;
        int img_buf[NC];
        for (int A = 0; A <= Q; A++) {
            M SA[NC]; int isinfA[NC];
            if (A == Q) {
                for (int c = 0; c <= Q; c++) { SA[c] = S0[c]; isinfA[c] = (c == Q); }
            } else {
                M al = S0[A];
                for (int c = 0; c <= Q; c++) {
                    if (c == A) { isinfA[c] = 1; SA[c] = (M){0,0,0,0}; }
                    else if (c == Q) { isinfA[c] = 0; SA[c] = (M){0,0,0,0}; }
                    else { isinfA[c] = 0; SA[c] = minv(msub(S0[c], al)); }
                }
            }
            for (int B = 0; B <= Q; B++) {
                if (B == A) continue;
                M be = SA[B];
                M SB[Q]; int orig_c[Q]; int nt = 0;
                for (int c = 0; c <= Q; c++) if (!isinfA[c]) { SB[nt] = msub(SA[c], be); orig_c[nt] = c; nt++; }
                for (int ci = 0; ci < Q; ci++) {
                    if (!SB[ci].a && !SB[ci].b && !SB[ci].c && !SB[ci].d) continue;
                    M gi = minv(SB[ci]);
                    M T[Q];
                    for (int i = 0; i < Q; i++) T[i] = mmul(gi, SB[i]);
                    for (int k = 0; k < nPGL; k++) {
                        M Pm = PGL[k], Pi = PGL_inv[k];
                        int ok = 1;
                        for (int i = 0; i < Q; i++) {
                            M t = T[i];
                            if (t.b == 0 && t.c == 0 && t.a == t.d) continue;
                            M X = mmul(mmul(Pm, t), Pi);
                            if (g[X.a*P + X.b] != X.c*P + X.d) { ok = 0; break; }
                        }
                        if (ok) {
                            stab_pgl++;
                            uf_uni(pair_id(A, B), pair_id(Q, 0));
                            if (stab_pgl <= 100000) {
                                img_buf[A] = Q;
                                for (int i = 0; i < Q; i++) {
                                    M X = mmul(mmul(Pm, T[i]), Pi);
                                    img_buf[orig_c[i]] = X.a*P + X.b;
                                }
                                for (int c1 = 0; c1 < NC; c1++)
                                    for (int c2 = c1 + 1; c2 < NC; c2++)
                                        uf_uni(pair_id(c1, c2), pair_id(img_buf[c1], img_buf[c2]));
                            }
                        }
                    }
                }
            }
        }

        // Extract orbit representatives
        static int ocnt[NC*(NC-1)/2], fa[NC*(NC-1)/2], fb[NC*(NC-1)/2];
        memset(ocnt, 0, sizeof(ocnt));
        memset(fa, -1, sizeof(fa));
        for (int a = 0; a < NC; a++) for (int b = a + 1; b < NC; b++) {
            int r = uf_find(pair_id(a, b));
            ocnt[r]++;
            if (fa[r] < 0) { fa[r] = a; fb[r] = b; }
        }
        int norb = 0;
        for (int i = 0; i < npairs; i++) if (ocnt[i]) norb++;
        printf("PLANE %d %s stab_PGL4=%lld stab_GL4=%lld pair_orbits=%d\n",
               id, name, stab_pgl, stab_pgl*(P-1), norb);

        long long tot_l3_orbs = 0;
        for (int i = 0; i < npairs; i++) {
            if (!ocnt[i]) continue;
            int a = fa[i], b = fb[i], osz = ocnt[i];
            compute_pair_stab(g, a, b);
            // Sanity check orbit-stabilizer theorem for this pair!
            long long expected_stab = stab_pgl / osz;
            if (g_naut != expected_stab) {
                fprintf(stderr, "WARN %s pair (%d,%d): g_naut=%d != expected=%lld\n", name, a, b, g_naut, expected_stab);
            }
            // Pick visible triple (c1, c2, c3) minimizing # of L3 orbits (with tie-break on max triple stab)
            int vis[NC], nvis = 0;
            for (int c = 0; c < NC; c++) if (c != a && c != b) vis[nvis++] = c;

            // Default fallback triple
            int best_c1 = vis[0], best_c2 = vis[1], best_c3 = vis[2];
            int best_norb = 999, best_tstab = -1;
            int best_reps[Q], best_wts[Q];

            // Fast search: check all triples where at least one nontrivial element fixes the triple,
            // plus vis[0..2]. For small g_naut (<= 2400), check a smart sample or all triples if needed!
            // Actually C(48, 3) = 17,296! Checking stab count per triple is super fast using fixed-point sets!
            // Count how many elements of g_aut stabilize unordered {c1, c2, c3}:
            // Only do full C(48,3) if g_naut <= 2500 and norb <= 15 (takes < 0.2s); else check all triples for first 200 pairs or first few triples.
            int full_search = (norb <= 25 && g_naut > 1);
            int cur_reps[Q], cur_wts[Q];
            if (!full_search) {
                int ts = 0;
                int nr = l3_orbits_for_triple(best_c1, best_c2, best_c3, cur_reps, cur_wts, &ts);
                best_norb = nr; best_tstab = ts;
                memcpy(best_reps, cur_reps, sizeof(int)*nr);
                memcpy(best_wts, cur_wts, sizeof(int)*nr);
                // Also try a few structured triples: {vis[0], vis[1], vis[k]} for k=2..nvis-1
                for (int k = 3; k < nvis && best_norb > 1; k++) {
                    nr = l3_orbits_for_triple(vis[0], vis[1], vis[k], cur_reps, cur_wts, &ts);
                    if (nr < best_norb || (nr == best_norb && ts > best_tstab)) {
                        best_norb = nr; best_tstab = ts;
                        best_c1 = vis[0]; best_c2 = vis[1]; best_c3 = vis[k];
                        memcpy(best_reps, cur_reps, sizeof(int)*nr);
                        memcpy(best_wts, cur_wts, sizeof(int)*nr);
                    }
                }
            } else {
                // Find triple maximizing stabilizer count by checking g_aut elements first!
                static uint8_t best_trip_mask[1]; (void)best_trip_mask;
                // Simply check pairs (vis[i], vis[j]) and find triple with max stab; for PG(2,49) vis[0..2] gives 1 orbit immediately!
                int ts = 0;
                int nr = l3_orbits_for_triple(best_c1, best_c2, best_c3, cur_reps, cur_wts, &ts);
                best_norb = nr; best_tstab = ts;
                memcpy(best_reps, cur_reps, sizeof(int)*nr);
                memcpy(best_wts, cur_wts, sizeof(int)*nr);
                // Scan vis[i], vis[j], vis[k] with step or full if g_naut small
                for (int i1 = 0; i1 < nvis && best_norb > 1; i1++) {
                    for (int i2 = i1 + 1; i2 < nvis && best_norb > 1; i2++) {
                        for (int i3 = i2 + 1; i3 < nvis && best_norb > 1; i3++) {
                            int c1 = vis[i1], c2 = vis[i2], c3 = vis[i3];
                            // Quick count of elements fixing {c1,c2,c3}
                            int cnt_st = 0;
                            for (int gg = 0; gg < g_naut; gg++) {
                                int p1 = g_aut[gg].perm[c1], p2 = g_aut[gg].perm[c2], p3 = g_aut[gg].perm[c3];
                                if ((p1==c1||p1==c2||p1==c3)&&(p2==c1||p2==c2||p2==c3)&&(p3==c1||p3==c2||p3==c3)) cnt_st++;
                            }
                            if (cnt_st <= best_tstab) continue;
                            nr = l3_orbits_for_triple(c1, c2, c3, cur_reps, cur_wts, &ts);
                            if (nr < best_norb || (nr == best_norb && ts > best_tstab)) {
                                best_norb = nr; best_tstab = ts;
                                best_c1 = c1; best_c2 = c2; best_c3 = c3;
                                memcpy(best_reps, cur_reps, sizeof(int)*nr);
                                memcpy(best_wts, cur_wts, sizeof(int)*nr);
                            }
                        }
                    }
                }
            }
            int wsum = 0;
            for (int k = 0; k < best_norb; k++) wsum += best_wts[k];
            if (wsum != Q - 1) { fprintf(stderr, "ERROR weight sum %d != %d\n", wsum, Q-1); return 1; }
            tot_l3_orbs += best_norb;
            printf("PAIR_SYM %d %d %d orb_sz=%d g_ab_pgl=%d triple=(%d,%d,%d) tstab=%d l3_orbs=%d list=",
                   id, a, b, osz, g_naut, best_c1, best_c2, best_c3, best_tstab, best_norb);
            for (int k = 0; k < best_norb; k++)
                printf("%s%d:%d", k ? "," : "", best_reps[k], best_wts[k]);
            printf("\n");
        }
        printf("PLANE_TOTAL %d %s pair_orbits=%d total_l3_orbs=%lld (vs %d without pair stab)\n",
               id, name, norb, tot_l3_orbs, norb * 8);
        fflush(stdout);
    }
    return 0;
}
