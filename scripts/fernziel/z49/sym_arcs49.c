// Exact search for g-invariant "Bögen der Form" (dual arcs of the form) in translation
// planes of order 49, for every pair orbit {a,b} and every conjugacy class of cyclic
// subgroups <g> <= G_{a,b} (in GL(4,7), including F_7^* scalar twists!) of order d >= min_ord.
//
// NOTE: This is an EXACT search inside the symmetric sector (arcs fixed setwise by <g>).
// It does NOT prove absence of asymmetric arcs; it serves as:
//  (1) a sharp positive control on PG(2,49) (must find the invariant parabola & hyperbola arcs), and
//  (2) an exact counterexample hunter across all 9 non-Desarguesian planes of order 49.
//
// Usage: ./sym_arcs49 [min_ord] [max_nodes_per_g] < spreads49.txt
// Defaults: min_ord=3, max_nodes_per_g=2000000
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

typedef struct { uint8_t m[4][4]; } M4;
static inline M4 m4_id(void) {
    M4 r = {{{1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1}}};
    return r;
}
static inline int m4_eq(M4 a, M4 b) { return memcmp(a.m, b.m, 16) == 0; }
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
static inline M4 m4_scale(M4 a, int s) {
    M4 r;
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++) r.m[i][j] = (uint8_t)md(a.m[i][j] * s);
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
static int m4_ord(M4 A) {
    M4 id = m4_id(), X = A;
    for (int k = 1; k <= 500; k++) {
        if (m4_eq(X, id)) return k;
        X = m4_mul(X, A);
    }
    return -1;
}

static int pair_id(int a, int b) {
    if (a > b) { int t = a; a = b; b = t; }
    return a * NC - a * (a + 1) / 2 + (b - a - 1);
}
static int par[NC*(NC-1)/2];
static int uf_find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void uf_uni(int x, int y) { x = uf_find(x); y = uf_find(y); if (x != y) { if (x < y) par[y] = x; else par[x] = y; } }

typedef struct { M4 mat; uint8_t perm[NC]; } AutElem;
static AutElem g_aut[4096];
static int g_naut = 0;

static uint8_t line_of_pt[NP][NC];
static uint16_t inter_pt[NC][Q][NC][Q];
static int rep_pt[NC][Q];
static int line_pts[NC][Q][Q];
static int line_cnt[NC][Q];

static void build_inc(const int g[Q]) {
    for (int c = 0; c < NC; c++) for (int l = 0; l < Q; l++) { rep_pt[c][l] = -1; line_cnt[c][l] = 0; }
    for (int pt = 0; pt < NP; pt++) {
        int xi = pt / Q, yi = pt % Q;
        int x1 = xi / P, x2 = xi % P, y1 = yi / P, y2 = yi % P;
        line_of_pt[pt][Q] = (uint8_t)xi;
        for (int v = 0; v < Q; v++) {
            int a = v/P, b = v%P, c = g[v]/P, d = g[v]%P;
            line_of_pt[pt][v] = (uint8_t)(md(y1 - (x1*a + x2*c))*P + md(y2 - (x1*b + x2*d)));
        }
        for (int c = 0; c < NC; c++) {
            int l = line_of_pt[pt][c];
            if (rep_pt[c][l] < 0) rep_pt[c][l] = pt;
            line_pts[c][l][line_cnt[c][l]++] = pt;
        }
    }
    for (int c1 = 0; c1 < NC; c1++)
        for (int c2 = 0; c2 < NC; c2++)
            if (c1 != c2)
                for (int pt = 0; pt < NP; pt++)
                    inter_pt[c1][line_of_pt[pt][c1]][c2][line_of_pt[pt][c2]] = (uint16_t)pt;
}

static void compute_pair_stab(const int g[Q], int a, int b) {
    g_naut = 0;
    M S0[NC];
    for (int v = 0; v < Q; v++) S0[v] = (M){ v/P, v%P, g[v]/P, g[v]%P };
    S0[Q] = (M){0,0,0,0};
    M4 N = m4_id();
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
    M M1 = {0,0,0,0};
    for (int i = 0; i < Q; i++) {
        if (normS[i].a || normS[i].b || normS[i].c || normS[i].d) { M1 = normS[i]; break; }
    }
    M M1i = minv(M1);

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
                ae->perm[a] = (uint8_t)a; ae->perm[b] = (uint8_t)b;
                for (int i = 0; i < Q; i++) {
                    M T = normS[i];
                    int ov = orig_of_v[T.a*P + T.b];
                    if (ov == b) continue;
                    M X = mmul(mmul(Pi, T), Qm);
                    ae->perm[ov] = (uint8_t)orig_of_v[X.a*P + X.b];
                }
            }
        }
    }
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
                ae->perm[a] = (uint8_t)b; ae->perm[b] = (uint8_t)a;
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

// Orbit-based exact DFS for g-invariant arcs of the form
typedef struct {
    int rep_c;
    int len;
    int cs[Q];      // classes in the orbit
    int ls[Q][Q];   // ls[l_rep][k] = line id in cs[k] forced by (rep_c, l_rep)
    int valid_l[Q], nvalid;
    int pts_cnt[Q]; // # of distinct points covered by the orbit (internal deg <= 2 checked)
    // Wait: we store exact internal degree check and apply point deg[NP] += 1!
} COrb;

static COrb corbs[NC];
static int ncorb;
static uint8_t pt_deg[NP];
static uint8_t orb_used[NC];
static int chosen_l[NC];
static unsigned long long s_nodes, s_arcs, s_limit;
static int s_aborted;
static int s_ha, s_hb;

static int verify_sym_arc_raw(const uint8_t perm[NC], M4 mat) {
    static uint8_t deg[NP];
    static int line_of_c[NC];
    memset(deg, 0, NP);
    for (int c = 0; c < NC; c++) line_of_c[c] = -1;
    for (int o = 0; o < ncorb; o++) {
        int lr = chosen_l[o];
        for (int k = 0; k < corbs[o].len; k++) {
            int c = corbs[o].cs[k];
            int l = corbs[o].ls[lr][k];
            line_of_c[c] = l;
            for (int i = 0; i < Q; i++) {
                int pt = line_pts[c][l][i];
                if (++deg[pt] >= 3) return 0;
            }
        }
    }
    // Check invariance under g
    for (int c = 0; c < NC; c++) {
        if (c == s_ha || c == s_hb) continue;
        int l = line_of_c[c];
        if (l < 0) return 0;
        int c2 = perm[c];
        int l2 = line_of_pt[apply_pt(mat, rep_pt[c][l])][c2];
        if (line_of_c[c2] != l2) return 0;
    }
    return 1;
}

static inline int orb_feasible(int o, int lr) {
    int len = corbs[o].len;
    // Check every line's points have deg < 2 (Wait: 2 lines of the same orbit might hit same point!)
    // Since we check exact deg increment cleanly, just increment and rollback on failure!
    for (int k = 0; k < len; k++) {
        int c = corbs[o].cs[k];
        int l = corbs[o].ls[lr][k];
        const int *pts = line_pts[c][l];
        for (int i = 0; i < Q; i++) {
            int pt = pts[i];
            if (++pt_deg[pt] >= 3) {
                // rollback
                for (int j = i; j >= 0; j--) pt_deg[pts[j]]--;
                for (int kk = k - 1; kk >= 0; kk--) {
                    const int *p2 = line_pts[corbs[o].cs[kk]][corbs[o].ls[lr][kk]];
                    for (int j = 0; j < Q; j++) pt_deg[p2[j]]--;
                }
                return 0;
            }
        }
    }
    return 1;
}

static inline void orb_undo(int o, int lr) {
    int len = corbs[o].len;
    for (int k = 0; k < len; k++) {
        const int *pts = line_pts[corbs[o].cs[k]][corbs[o].ls[lr][k]];
        for (int i = 0; i < Q; i++) pt_deg[pts[i]]--;
    }
}

static inline int orb_can_place(int o, int lr) {
    // Read-only check if no point in orbit already has deg==2 (and internal check already passed)
    int len = corbs[o].len;
    for (int k = 0; k < len; k++) {
        const int *pts = line_pts[corbs[o].cs[k]][corbs[o].ls[lr][k]];
        for (int i = 0; i < Q; i++) if (pt_deg[pts[i]] >= 2) return 0;
    }
    return 1;
}

static uint8_t dom_ok[NC][Q];

static void sym_dfs(int left, const uint8_t perm[NC], M4 mat) {
    s_nodes++;
    if (s_limit && s_nodes >= s_limit) { s_aborted = 1; return; }
    if (left == 0) {
        if (verify_sym_arc_raw(perm, mat)) s_arcs++;
        return;
    }
    // MRV over unassigned orbits using read-only feasibility check!
    int best = -1, bc = 1000;
    uint8_t cand_l[Q]; int ncand = 0;
    for (int o = 0; o < ncorb; o++) {
        if (orb_used[o]) continue;
        int n = 0;
        for (int idx = 0; idx < corbs[o].nvalid; idx++) {
            int lr = corbs[o].valid_l[idx];
            if (!dom_ok[o][lr]) continue;
            if (orb_can_place(o, lr)) n++;
        }
        if (n == 0) return;
        if (n < bc) { bc = n; best = o; }
    }
    for (int idx = 0; idx < corbs[best].nvalid; idx++) {
        int lr = corbs[best].valid_l[idx];
        if (dom_ok[best][lr] && orb_can_place(best, lr)) cand_l[ncand++] = (uint8_t)lr;
    }
    orb_used[best] = 1;
    for (int idx = 0; idx < ncand; idx++) {
        int lr = cand_l[idx];
        if (!orb_feasible(best, lr)) continue;
        chosen_l[best] = lr;
        sym_dfs(left - 1, perm, mat);
        orb_undo(best, lr);
        if (s_aborted) break;
    }
    orb_used[best] = 0;
}

// Compute canonical representative hash for cyclic subgroup <A> in G_{a,b} * F_7^* (up to conjugacy in G_{a,b})
static void canon_subgroup_sig(M4 A, int ord, uint8_t sig_out[256]) {
    // Store minimal sorted list of powers A^k (as 16 bytes each? Too slow to sort all conjugations;
    // simply hash the sorted multiset of (perm cycle type, trace, det, power orders), or check exact
    // equality of generated cyclic subgroup inside a hash table!)
    (void)A; (void)ord; (void)sig_out;
}

static int test_element(M4 A, const uint8_t perm[NC], int a, int b, unsigned long long *nodes_out, int *aborted_out) {
    // Build class orbits under perm on V = {0..49} \ {a, b}
    uint8_t seen[NC] = {0};
    ncorb = 0;
    for (int c = 0; c < NC; c++) {
        if (c == a || c == b || seen[c]) continue;
        COrb *co = &corbs[ncorb++];
        co->rep_c = c;
        co->len = 0;
        int cur = c;
        while (!seen[cur]) {
            seen[cur] = 1;
            co->cs[co->len++] = cur;
            cur = perm[cur];
        }
        // Compute line orbit for each l_rep in 0..Q-1, check self-consistency and internal no-3-concurrent
        co->nvalid = 0;
        memset(dom_ok[ncorb - 1], 0, Q);
        for (int lr = 0; lr < Q; lr++) {
            int cc = c, ll = lr;
            int ok = 1;
            for (int k = 0; k < co->len; k++) {
                co->ls[lr][k] = ll;
                int c2 = perm[cc];
                ll = line_of_pt[apply_pt(A, rep_pt[cc][ll])][c2];
                cc = c2;
            }
            if (ll != lr) ok = 0; // not fixed by g^len!
            if (ok && co->len >= 3) {
                memset(pt_deg, 0, NP);
                for (int k = 0; k < co->len && ok; k++) {
                    const int *pts = line_pts[co->cs[k]][co->ls[lr][k]];
                    for (int i = 0; i < Q; i++) {
                        if (++pt_deg[pts[i]] >= 3) { ok = 0; break; }
                    }
                }
            }
            if (ok) {
                co->valid_l[co->nvalid++] = lr;
                dom_ok[ncorb - 1][lr] = 1;
            }
        }
        if (co->nvalid == 0) {
            *nodes_out = 0;
            *aborted_out = 0;
            return 0;
        }
    }
    memset(pt_deg, 0, NP);
    memset(orb_used, 0, sizeof(orb_used));
    s_nodes = 0; s_arcs = 0; s_aborted = 0;
    s_ha = a; s_hb = b;
    sym_dfs(ncorb, perm, A);
    *nodes_out = s_nodes;
    *aborted_out = s_aborted;
    return (int)s_arcs;
}

static int main_min_ord = 3;
static unsigned long long main_limit = 2000000ULL;

static uint64_t hash_m4(M4 A) {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) { h ^= A.m[i][j]; h *= 1099511628211ULL; }
    return h;
}

int main(int argc, char **argv) {
    if (argc > 1) main_min_ord = atoi(argv[1]);
    if (argc > 2) main_limit = strtoull(argv[2], NULL, 10);
    s_limit = main_limit;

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

        // Compute pair orbits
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

        static int ocnt[NC*(NC-1)/2], fa[NC*(NC-1)/2], fb[NC*(NC-1)/2];
        memset(ocnt, 0, sizeof(ocnt));
        memset(fa, -1, sizeof(fa));
        for (int a = 0; a < NC; a++) for (int b = a + 1; b < NC; b++) {
            int r = uf_find(pair_id(a, b));
            ocnt[r]++;
            if (fa[r] < 0) { fa[r] = a; fb[r] = b; }
        }

        int norb = 0, tot_groups = 0, tot_arcs = 0, tot_aborted = 0, tot_complete = 0;
        unsigned long long tot_nodes = 0;
        int tot_groups_hit = 0;
        // Track max order with arcs found and max order aborted
        int max_ord_arc = 0, max_ord_aborted = 0;
        int best_ord_tested = 0;

        for (int i = 0; i < npairs; i++) {
            if (!ocnt[i]) continue;
            norb++;
            int a = fa[i], b = fb[i];
            compute_pair_stab(g, a, b);

            // Deduplicate cyclic subgroups <s * g_aut[k]> up to power (same subgroup)
            // Store minimal matrix among all generators of <A> as canonical key!
            static M4 seen_keys[30000];
            int nkeys = 0;
            // Also skip subgroups whose class orbits are ALL trivial (size 1) — wait, e.g. homotheties
            // fix every class and every line through 0, no non-trivial arc!
            // Also skip elements that act purely as homotheties (already handled).
            int pair_groups = 0, pair_aborted = 0, pair_arcs = 0;

            for (int k = 0; k < g_naut; k++) {
                // Skip if perm is identity (pure scalar/kernel action)
                int is_id_perm = 1;
                for (int c = 0; c < NC; c++) if (c != a && c != b && g_aut[k].perm[c] != c) { is_id_perm = 0; break; }
                if (is_id_perm) continue;

                // Test all scalar twists s in {1..P-1}
                // Wait: only care about elements with class-orbit lengths >= 2; to keep runtime crisp,
                // check distinct cyclic subgroups of G_{a,b} * F_7^* by picking canonical min generator.
                // Also notice: if we already have an element A whose class-orbit sizes are all >= 3,
                // it's super fast! Skip elements where max_orbit_len < min_ord (wait: class orbit might
                // be smaller than element order, e.g. order 8 with orbits of size 4 and 2 — still check if
                // total class orbits <= 24!).
                int max_clen = 0, nclorb = 0;
                uint8_t cseen[NC] = {0};
                for (int c = 0; c < NC; c++) {
                    if (c == a || c == b || cseen[c]) continue;
                    int cur = c, len = 0;
                    while (!cseen[cur]) { cseen[cur] = 1; cur = g_aut[k].perm[cur]; len++; }
                    if (len > max_clen) max_clen = len;
                    nclorb++;
                }
                if (max_clen < main_min_ord) continue;
                // Wait: if nclorb > 16, DFS over >16 orbits usually exceeds 2M nodes (skip for speed unless min_ord<=2)
                if (nclorb > 18 && main_min_ord >= 3) {
                    // Record as skipped-too-many-orbits? Better: test with limit so it's honest!
                }

                for (int s = 1; s < P; s++) {
                    M4 A = m4_scale(g_aut[k].mat, s);
                    int ord = m4_ord(A);
                    if (ord < main_min_ord) continue;
                    // Canonical key = min matrix among generators A^r with gcd(r, ord) == 1
                    M4 minM = A, X = A;
                    for (int r = 2; r < ord; r++) {
                        X = m4_mul(X, A);
                        // check gcd(r, ord) == 1
                        int x = r, y = ord;
                        while (y) { int t = x % y; x = y; y = t; }
                        if (x == 1 && memcmp(X.m, minM.m, 16) < 0) minM = X;
                    }
                    int dup = 0;
                    for (int kk = 0; kk < nkeys; kk++) {
                        if (m4_eq(seen_keys[kk], minM)) { dup = 1; break; }
                    }
                    if (dup) continue;
                    if (nkeys < 30000) seen_keys[nkeys++] = minM;

                    unsigned long long nodes = 0; int ab = 0;
                    int arcs = test_element(A, g_aut[k].perm, a, b, &nodes, &ab);
                    tot_groups++; pair_groups++; tot_nodes += nodes;
                    if (ord > best_ord_tested) best_ord_tested = ord;
                    if (ab) {
                        tot_aborted++; pair_aborted++;
                        if (ord > max_ord_aborted) max_ord_aborted = ord;
                    } else {
                        tot_complete++;
                    }
                    if (arcs > 0) {
                        tot_arcs += arcs; pair_arcs += arcs; tot_groups_hit++;
                        if (ord > max_ord_arc) max_ord_arc = ord;
                        printf("SYM_HIT %s pair=(%d,%d) ord=%d nclorb=%d arcs=%d nodes=%llu aborted=%d\n",
                               name, a, b, ord, nclorb, arcs, nodes, ab);
                        fflush(stdout);
                    }
                    (void)hash_m4;
                }
            }
            if (pair_arcs > 0 || pair_aborted > 0 || id <= 3 || id == 9) {
                printf("SYM_PAIR %d %s (%d,%d) g_ab_pgl=%d groups=%d complete=%d aborted=%d arcs=%d\n",
                       id, name, a, b, g_naut, pair_groups, pair_groups - pair_aborted, pair_aborted, pair_arcs);
                fflush(stdout);
            }
        }
        printf("SYM_PLANE %d %s pair_orbits=%d min_ord=%d groups=%d complete=%d aborted=%d hit_groups=%d total_arcs=%d max_ord_arc=%d max_ord_aborted=%d nodes=%llu\n",
               id, name, norb, main_min_ord, tot_groups, tot_complete, tot_aborted, tot_groups_hit, tot_arcs, max_ord_arc, max_ord_aborted, tot_nodes);
        fflush(stdout);
    }
    return 0;
}
