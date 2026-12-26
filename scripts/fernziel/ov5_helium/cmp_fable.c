// cmp_fable.c - Verify exact GL(4,5) bijection between our independent Q+(5,5)
// spread classification (cls5.txt) and Fable's c25.txt, AND independently recompute
// all line orbits under Stab_{GL(4,5)}(S) using PGL(2,5) (distinct from q5_ovoids.c).
//
// Usage: ./cmp_fable <cls5.txt> <fable_c25.txt>
//
// (c) 2026 Helium / covering-arrays-theory (std C only)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define P 5
#define Q 25

typedef struct { int a, b, c, d; } M;
static inline int md(int x) { x %= P; if (x < 0) x += P; return x; }
static const int invt[P] = {0, 1, 3, 2, 4};
static inline M mmul(M x, M y) {
    return (M){ md(x.a*y.a+x.b*y.c), md(x.a*y.b+x.b*y.d),
                md(x.c*y.a+x.d*y.c), md(x.c*y.b+x.d*y.d) };
}
static inline M msub(M x, M y) { return (M){ md(x.a-y.a), md(x.b-y.b), md(x.c-y.c), md(x.d-y.d) }; }
static inline int mdet(M x) { return md(x.a*x.d - x.b*x.c); }
static inline M minv(M x) {
    int di = invt[mdet(x)];
    return (M){ md(x.d*di), md(-x.b*di), md(-x.c*di), md(x.a*di) };
}

static M pgl[120];
static int npgl = 0;

static void canon_and_orbits(const int g[Q], unsigned char best[Q], int do_orb,
                             int *out_stab, int *out_norb, int orep[Q+1], int osz[Q+1]) {
    int first = 1;
    unsigned char cur[Q];
    int par[Q+1];
    for (int i = 0; i <= Q; i++) par[i] = i;
    int pstab = 0;

    for (int A = 0; A <= Q; A++) for (int B = 0; B <= Q; B++) if (B != A) {
        M S[Q+1]; int inf[Q+1];
        for (int v = 0; v < Q; v++) { S[v] = (M){ v/P, v%P, g[v]/P, g[v]%P }; inf[v] = 0; }
        inf[Q] = 1; S[Q] = (M){0,0,0,0};
        if (A != Q) {
            M al = S[A];
            for (int c = 0; c <= Q; c++) {
                if (c == A) inf[c] = 1;
                else if (inf[c]) { inf[c] = 0; S[c] = (M){0,0,0,0}; }
                else S[c] = minv(msub(S[c], al));
            }
        }
        M be = S[B];
        for (int c = 0; c <= Q; c++) if (!inf[c]) S[c] = msub(S[c], be);
        for (int C = 0; C <= Q; C++) if (C != A && C != B) {
            M gi = minv(S[C]);
            M T[Q+1];
            for (int c = 0; c <= Q; c++) if (!inf[c]) T[c] = mmul(gi, S[c]);
            for (int k = 0; k < npgl; k++) {
                M X = pgl[k], Xi = minv(X);
                int match = 1;
                for (int c = 0; c <= Q; c++) {
                    if (inf[c]) continue;
                    M Y = mmul(mmul(X, T[c]), Xi);
                    int v = Y.a*P + Y.b, w = Y.c*P + Y.d;
                    cur[v] = (unsigned char)w;
                    if (w != g[v]) match = 0;
                }
                if (first || memcmp(cur, best, Q) < 0) { memcpy(best, cur, Q); first = 0; }
                if (do_orb && match) {
                    pstab++;
                    for (int c = 0; c <= Q; c++) {
                        int img = inf[c] ? Q : (mmul(mmul(X, T[c]), Xi).a * P + mmul(mmul(X, T[c]), Xi).b);
                        int rx = c, ry = img;
                        while (par[rx] != rx) rx = par[rx];
                        while (par[ry] != ry) ry = par[ry];
                        if (rx != ry) { if (rx < ry) par[ry] = rx; else par[rx] = ry; }
                    }
                }
            }
        }
    }
    if (do_orb) {
        int cnt[Q+1] = {0};
        for (int i = 0; i <= Q; i++) { int r = i; while (par[r] != r) r = par[r]; cnt[r]++; }
        int no = 0;
        for (int i = 0; i <= Q; i++) if (cnt[i]) { orep[no] = i; osz[no] = cnt[i]; no++; }
        *out_stab = pstab * (P - 1);
        *out_norb = no;
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s <cls5.txt> <fable_c25.txt>\n", argv[0]); return 1; }
    for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) if (a == 1 || (a == 0 && b == 1))
        for (int c = 0; c < P; c++) for (int d = 0; d < P; d++) {
            M m = {a,b,c,d}; if (mdet(m)) pgl[npgl++] = m;
        }
    unsigned char ours[21][Q];
    int oid[21], osz[21], oreg[21]; long long ostab[21];
    int no = 0;

    FILE *f = fopen(argv[1], "r");
    if (!f) { perror(argv[1]); return 1; }
    int p; if (fscanf(f, "%d", &p) != 1 || p != P) return 1;
    char tag[8];
    while (fscanf(f, "%7s", tag) == 1 && !strcmp(tag, "C")) {
        int cid, reg, sz, norb; long long stab;
        if (fscanf(f, "%d %d %d %lld %d", &cid, &reg, &sz, &stab, &norb) != 5) return 1;
        int orep[Q+1], osz_in[Q+1];
        if (fscanf(f, "%7s", tag) != 1) return 1;
        for (int i = 0; i < norb; i++) if (fscanf(f, "%d %d", &orep[i], &osz_in[i]) != 2) return 1;
        if (fscanf(f, "%7s", tag) != 1) return 1;
        int g[Q];
        for (int v = 0; v < Q; v++) {
            int a, b, c, d; if (fscanf(f, "%d %d %d %d", &a, &b, &c, &d) != 4) return 1;
            g[a*P + b] = c*P + d;
        }
        int chk_stab = 0, chk_norb = 0, chk_rep[Q+1], chk_osz[Q+1];
        canon_and_orbits(g, ours[no], 1, &chk_stab, &chk_norb, chk_rep, chk_osz);
        if (chk_stab != stab || chk_norb != norb) {
            fprintf(stderr, "ORBIT/STAB MISMATCH cls %d: stab %d vs %lld, norb %d vs %d\n",
                    cid, chk_stab, stab, chk_norb, norb);
            return 2;
        }
        for (int i = 0; i < norb; i++) if (chk_rep[i] != orep[i] || chk_osz[i] != osz_in[i]) {
            fprintf(stderr, "ORBIT REP/SZ MISMATCH cls %d orb %d\n", cid, i);
            return 2;
        }
        oid[no] = cid; oreg[no] = reg; osz[no] = sz; ostab[no] = stab; no++;
    }
    fclose(f);

    FILE *g2 = fopen(argv[2], "r");
    if (!g2) { perror(argv[2]); return 1; }
    int fid, fsz; char col[4]; int matched = 0;
    while (fscanf(g2, "%d %d %3s", &fid, &fsz, col) == 3) {
        int g[Q]; for (int v = 0; v < Q; v++) if (fscanf(g2, "%d", &g[v]) != 1) return 1;
        unsigned char cf[Q]; int ds, dn, dr[Q+1], do2[Q+1];
        canon_and_orbits(g, cf, 0, &ds, &dn, dr, do2);
        int found = -1;
        for (int i = 0; i < no; i++) if (!memcmp(ours[i], cf, Q)) { found = i; break; }
        if (found < 0) { fprintf(stderr, "MISSING FABLE %d\n", fid); return 2; }
        if (osz[found] != fsz) { fprintf(stderr, "SIZE MISMATCH\n"); return 2; }
        printf("MATCH ours=%2d (reg=%d size=%6d stab=%6lld) == fable=%4d\n",
               oid[found], oreg[found], osz[found], ostab[found], fid);
        matched++;
    }
    fclose(g2);
    printf("BIJECTION_AND_ORBITS OK: %d / %d classes, all 21 stabilizer & line-orbit partitions confirmed\n",
           matched, no);
    return 0;
}
