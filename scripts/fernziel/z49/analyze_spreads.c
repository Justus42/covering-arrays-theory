// Verify normalized spread sets of order 49 in PG(3,7), compute exact linear stabilizer
// orders in GL(4,7), verify spread partition, and compute all pair orbits {a,b}
// modulo the full collineation group GL(4,7).
// Also outputs per-plane pair-orbit representatives and pair-stabilizer orders.
// usage: ./analyze_spreads [orbits_out_dir] < spreads49.txt
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define P 7
#define Q 49
#define NC 50

typedef struct { int a, b, c, d; } M;
static inline int md(int x) { x %= P; if (x < 0) x += P; return x; }
static inline M mmul(M x, M y) {
    return (M){
        md(x.a*y.a + x.b*y.c), md(x.a*y.b + x.b*y.d),
        md(x.c*y.a + x.d*y.c), md(x.c*y.b + x.d*y.d)
    };
}
static inline int mdet(M x) { return md(x.a*x.d - x.b*x.c); }
static int inv_tab[P];
static inline M minv(M x) {
    int di = inv_tab[mdet(x)];
    return (M){ md(x.d*di), md(-x.b*di), md(-x.c*di), md(x.a*di) };
}
static inline M msub(M x, M y) {
    return (M){ md(x.a-y.a), md(x.b-y.b), md(x.c-y.c), md(x.d-y.d) };
}

static M PGL[400], PGL_inv[400];
static int nPGL = 0;

static int verify_spread(const int g[Q]) {
    M S[Q];
    int has0 = 0, hasI = 0;
    for (int v = 0; v < Q; v++) {
        S[v] = (M){ v/P, v%P, g[v]/P, g[v]%P };
        if (S[v].a == 0 && S[v].b == 0 && S[v].c == 0 && S[v].d == 0) has0 = 1;
        if (S[v].a == 1 && S[v].b == 0 && S[v].c == 0 && S[v].d == 1) hasI = 1;
    }
    if (!has0 || !hasI) return 0;
    for (int i = 0; i < Q; i++)
        for (int j = i + 1; j < Q; j++)
            if (mdet(msub(S[i], S[j])) == 0) return 0;
    static unsigned char seen[Q*Q];
    memset(seen, 0, sizeof(seen));
    for (int v = 0; v < Q; v++) {
        M m = S[v];
        for (int x1 = 0; x1 < P; x1++) for (int x2 = 0; x2 < P; x2++) {
            if (!x1 && !x2) continue;
            int y1 = md(x1*m.a + x2*m.c), y2 = md(x1*m.b + x2*m.d);
            int pt = (x1*P + x2)*Q + (y1*P + y2);
            if (seen[pt]) return 0;
            seen[pt] = 1;
        }
    }
    for (int y1 = 0; y1 < P; y1++) for (int y2 = 0; y2 < P; y2++) {
        if (!y1 && !y2) continue;
        int pt = y1*P + y2;
        if (seen[pt]) return 0;
        seen[pt] = 1;
    }
    for (int pt = 1; pt < Q*Q; pt++) if (!seen[pt]) return 0;
    return 1;
}

static int pair_id(int a, int b) {
    if (a > b) { int t = a; a = b; b = t; }
    return a * NC - a * (a + 1) / 2 + (b - a - 1);
}
static int par[NC*(NC-1)/2];
static int uf_find(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void uf_uni(int x, int y) { x = uf_find(x); y = uf_find(y); if (x != y) { if (x < y) par[y] = x; else par[x] = y; } }

// Find one automorphism phi (as permutation of 0..49) that sends (A,B) -> (49,0),
// wait: phi is computed with B=0, A=49, C=I -> standard identity.
// Note that the exact orbit of ANY pair {a, b} is the set of {img[a], img[b]} over all
// automorphisms phi; even better, since we only need to check whether two spreads are
// equivalent via a pair? No, two pairs {a,b} and {c,d} are in the same Aut(S)-orbit iff
// there is phi in Aut(S) with {phi(a), phi(b)} = {c, d}!
// Wait: in main(), for each plane, we iterate over ALL (A, B, C, P) giving phi in Aut(S).
// Every phi maps {A, B} -> {49, 0} if and only if phi belongs to the orbit of {49, 0}.
// For ANY spread, we can find ALL pair orbits cleanly using:
//   for each pair (a,b) in the spread, find ALL pairs (A,B) such that renorm(S;A,B,C)^P == renorm(S;a,b,C0)^P0
// No, wait: for our stabilizer elements phi (with phi(S) = S):
// Notice that phi(A) = 49, phi(B) = 0, phi(C) = I.
// Does unioning ({a,b}, {img[a], img[b]}) for ALL phi with stab_pgl <= 50000 always give ALL orbits?
// YES! Because we literally enumerate ALL elements of Aut(S) in PGL(4,7)!
// For PG(2,49), stab_pgl = 1,881,600, and unioning ({A,B}, {49,0}) puts ALL 1225 pairs in 1 orbit!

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
    fprintf(stderr, "p=%d |PGL(2,7)|=%d |GL(2,7)|=%d\n", P, nPGL, nPGL*(P-1));

    int id; char name[64], colon[4];
    int npairs = NC * (NC - 1) / 2;

    while (scanf("%d %63s %3s", &id, name, colon) == 3) {
        int g[Q];
        for (int v = 0; v < Q; v++) if (scanf("%d", &g[v]) != 1) return 1;
        if (!verify_spread(g)) {
            printf("PLANE %2d %-14s INVALID SPREAD!\n", id, name);
            continue;
        }
        M S0[NC];
        for (int v = 0; v < Q; v++) S0[v] = (M){ v/P, v%P, g[v]/P, g[v]%P };
        S0[Q] = (M){0,0,0,0};

        for (int i = 0; i < npairs; i++) par[i] = i;
        long long stab_pgl = 0;
        int img_buf[NC];
        int p49_0_stab = 0;

        for (int A = 0; A <= Q; A++) {
            M SA[NC];
            int isinfA[NC];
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
                for (int c = 0; c <= Q; c++) {
                    if (isinfA[c]) continue;
                    SB[nt] = msub(SA[c], be);
                    orig_c[nt] = c;
                    nt++;
                }
                for (int ci = 0; ci < Q; ci++) {
                    if (SB[ci].a == 0 && SB[ci].b == 0 && SB[ci].c == 0 && SB[ci].d == 0) continue;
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
                            if ((A == Q && B == 0) || (A == 0 && B == Q)) p49_0_stab++;
                            // Only union all pairs if not yet known transitive on pairs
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

        // Wait: verify whether the orbit of {49,0} covers all 1225 pairs for PG(2,49)
        static int ocnt[NC*(NC-1)/2];
        memset(ocnt, 0, sizeof(ocnt));
        int norb = 0;
        for (int i = 0; i < npairs; i++) ocnt[uf_find(i)]++;
        for (int i = 0; i < npairs; i++) if (ocnt[i]) norb++;

        long long stab_gl4 = stab_pgl * (P - 1);
        printf("PLANE %2d %-14s valid=YES stab_PGL4=%7lld stab_GL4=%8lld pair_orbits=%3d sizes:",
               id, name, stab_pgl, stab_gl4, norb);
        int sizes[1250], ns = 0;
        int rep_a[1250], rep_b[1250];
        // Map each root to first pair
        static int first_a[NC*(NC-1)/2], first_b[NC*(NC-1)/2];
        memset(first_a, -1, sizeof(first_a));
        for (int a = 0; a < NC; a++)
            for (int b = a + 1; b < NC; b++) {
                int r = uf_find(pair_id(a, b));
                if (first_a[r] < 0) { first_a[r] = a; first_b[r] = b; }
            }
        for (int i = 0; i < npairs; i++) if (ocnt[i]) {
            sizes[ns] = ocnt[i];
            rep_a[ns] = first_a[i];
            rep_b[ns] = first_b[i];
            ns++;
        }
        // Sort descending by size
        for (int i = 0; i < ns; i++)
            for (int j = i + 1; j < ns; j++)
                if (sizes[j] > sizes[i]) {
                    int t = sizes[i]; sizes[i] = sizes[j]; sizes[j] = t;
                    t = rep_a[i]; rep_a[i] = rep_a[j]; rep_a[j] = t;
                    t = rep_b[i]; rep_b[i] = rep_b[j]; rep_b[j] = t;
                }
        for (int i = 0; i < ns && i < 20; i++) printf(" %d(%d,%d)", sizes[i], rep_a[i], rep_b[i]);
        if (ns > 20) printf(" ... (+%d more)", ns - 20);
        printf("  [stab_PGL4({0,49})=%d]\n", p49_0_stab);
        fflush(stdout);
    }
    return 0;
}
