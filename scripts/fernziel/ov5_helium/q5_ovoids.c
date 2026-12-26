// q5_ovoids.c - Independent classification of all 1-spreads of PG(3,p) (p=3,5)
// via direct enumeration of ovoids of the Klein quadric Q+(5,p) in Plucker coords.
//
// Lines of PG(3,p) are 2-subspaces of F_p^4 represented by normalized Plucker 6-vectors
// u = (p01, p02, p03, p12, p13, p23) with p01*p23 - p02*p13 + p03*p12 = 0.
// Two lines are skew iff B(u,v) = u01*v23 + u23*v01 - u02*v13 - u13*v02 + u03*v12 + u12*v03 != 0.
//
// Normalization fixes 3 mutually skew lines:
//   L0 = <(1,0,0,0),(0,1,0,0)>  -> u0 = (1,0,0,0,0,0)
//   L1 = <(0,0,1,0),(0,0,0,1)>  -> u1 = (0,0,0,0,0,1)
//   L2 = <(1,0,1,0),(0,1,0,1)>  -> u2 = (1,0,1,-1,0,1)
// Any remaining line of a spread meets the plane <(1,0,0,0), L1> in a unique point
// (1,0,a,b) with (a,b) in F_p^2 \ {(0,0),(1,0)} (q-2 = p^2-2 buckets).
//
// After enumerating all normalized ovoids of Q+(5,p), we convert to 2x2 matrix spread
// sets, classify them under GL(4,p) by union-find, verify every class via the
// orbit-stabilizer formula using an independent full stabilizer count, check regularity
// directly by regulus closure, and output each class representative together with its
// Stab_{GL(4,p)}(S)-orbits of lines (one representative line per orbit).
//
// Usage: ./q5_ovoids <p> <out_classes.txt>
// Output format per class:
//   C <id> <reg:0|1> <size> <stab> <norbits>
//   L <orb0_rep> <orb0_sz> ...
//   M <a00> <a01> <a10> <a11>  (for each of the q lines; line q is x=0 = "INF")
//
// (c) 2026 Helium / covering-arrays-theory (std C only)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXP 5
#define MAXQ (MAXP*MAXP)
#define MAXC (MAXQ+1)
#define MAXCAND 512
#define CWORDS ((MAXCAND+63)/64)

typedef struct { int v[6]; } Plk;
typedef struct { int a, b, c, d; } Mat;

static int p, q;
static inline int md(int x) { x %= p; if (x < 0) x += p; return x; }
static int inv_tab[MAXP];

static inline int klein_b(const Plk *u, const Plk *v) {
    int s = u->v[0]*v->v[5] + u->v[5]*v->v[0]
          - u->v[1]*v->v[4] - u->v[4]*v->v[1]
          + u->v[2]*v->v[3] + u->v[3]*v->v[2];
    return md(s);
}

static inline int klein_q(const Plk *u) {
    return md(u->v[0]*u->v[5] - u->v[1]*u->v[4] + u->v[2]*u->v[3]);
}

// Plucker vector of row-space of [[1,0,a,b],[0,1,c,d]] (matrix M=[[a,b],[c,d]])
static Plk mat_to_plk(Mat m) {
    Plk r;
    r.v[0] = 1;
    r.v[1] = m.c;
    r.v[2] = m.d;
    r.v[3] = md(-m.a);
    r.v[4] = md(-m.b);
    r.v[5] = md(m.a*m.d - m.b*m.c);
    return r;
}

static inline Mat mmul(Mat x, Mat y) {
    return (Mat){
        md(x.a*y.a + x.b*y.c), md(x.a*y.b + x.b*y.d),
        md(x.c*y.a + x.d*y.c), md(x.c*y.b + x.d*y.d)
    };
}
static inline Mat msub(Mat x, Mat y) {
    return (Mat){ md(x.a-y.a), md(x.b-y.b), md(x.c-y.c), md(x.d-y.d) };
}
static inline int mdet(Mat x) { return md(x.a*x.d - x.b*x.c); }
static inline Mat minv(Mat x) {
    int di = inv_tab[mdet(x)];
    return (Mat){ md(x.d*di), md(-x.b*di), md(-x.c*di), md(x.a*di) };
}

// Candidates: all lines of Q+(5,p) skew to L0, L1, L2
// Wait: skew to L0 (p23 != 0), skew to L1 (p01 != 0) => p01=1 and det(M)!=0.
// Skew to L2 (M=I) => det(M - I) != 0.
static int ncand;
static Plk cplk[MAXCAND];
static Mat cmat[MAXCAND];
static int cbuck[MAXCAND];          // bucket = (a,b) index in 0..q-1
static int nbuck;
static int buck_idx[MAXQ];          // maps bucket id 0..nbuck-1 to (a,b) index
static uint64_t buck_mask[MAXQ][CWORDS];
static uint64_t compat[MAXCAND][CWORDS]; // skew to candidate i

// Storage for all enumerated normalized spread sets: each as g[0..q-1] (second row index for first row v)
static unsigned char *G;
static size_t Gcap, Gcnt;
static int chosen[MAXQ];
static unsigned long long enum_nodes = 0;

static void record_ovoid(void) {
    // Include M=0 (first row 0 -> second row 0) and M=I (first row (1,0) -> second row (0,1))
    unsigned char row[MAXQ];
    memset(row, 255, q);
    row[0] = 0;
    row[p] = 1; // (1,0) -> (0,1)
    for (int i = 0; i < nbuck; i++) {
        Mat m = cmat[chosen[i]];
        int v = m.a * p + m.b;
        int w = m.c * p + m.d;
        if (row[v] != 255) { fprintf(stderr, "INTERNAL ERROR: duplicate first row\n"); exit(2); }
        row[v] = (unsigned char)w;
    }
    if (Gcnt >= Gcap) {
        Gcap = Gcap ? Gcap * 2 : (1 << 16);
        G = realloc(G, Gcap * q);
        if (!G) { fprintf(stderr, "OOM\n"); exit(2); }
    }
    memcpy(G + Gcnt * q, row, q);
    Gcnt++;
}

static void dfs_ovoid(uint64_t avail[MAXQ][CWORDS], int depth) {
    enum_nodes++;
    if (depth == nbuck) { record_ovoid(); return; }
    int best = -1, bc = 1 << 30;
    for (int b = 0; b < nbuck; b++) {
        if (chosen[b] >= 0) continue;
        int c = 0;
        for (int w = 0; w < CWORDS; w++) c += __builtin_popcountll(avail[b][w]);
        if (c == 0) return;
        if (c < bc) { bc = c; best = b; }
    }
    uint64_t navail[MAXQ][CWORDS];
    for (int w = 0; w < CWORDS; w++) {
        uint64_t bits = avail[best][w];
        while (bits) {
            int bit = __builtin_ctzll(bits);
            bits &= bits - 1;
            int cid = w * 64 + bit;
            int ok = 1;
            for (int b = 0; b < nbuck; b++) {
                if (chosen[b] >= 0 || b == best) continue;
                int any = 0;
                for (int ww = 0; ww < CWORDS; ww++) {
                    uint64_t m = avail[b][ww] & compat[cid][ww];
                    navail[b][ww] = m;
                    any |= (m != 0);
                }
                if (!any) { ok = 0; break; }
            }
            if (!ok) continue;
            chosen[best] = cid;
            dfs_ovoid(navail, depth + 1);
            chosen[best] = -1;
        }
    }
}

// Verify spread property directly using Klein bilinear form on all q+1 lines
static int verify_spread_plk(const unsigned char *g) {
    Plk lines[MAXC];
    for (int v = 0; v < q; v++) {
        Mat m = { v/p, v%p, g[v]/p, g[v]%p };
        lines[v] = mat_to_plk(m);
        if (klein_q(&lines[v]) != 0) return 0;
    }
    lines[q] = (Plk){{0,0,0,0,0,1}}; // x=0
    for (int i = 0; i <= q; i++)
        for (int j = i + 1; j <= q; j++)
            if (klein_b(&lines[i], &lines[j]) == 0) return 0;
    return 1;
}

// Direct regularity check: every triple of lines spans a regulus whose p+1 lines are all in S.
// A line L lies in the unique regulus R(L1,L2,L3) iff in PG(5,p) its Plucker vector lies in the
// 2-plane <u1, u2, u3> (which intersects Q+(5,p) in a conic of p+1 points!).
static int is_regular_spread(const unsigned char *g) {
    Plk lines[MAXC];
    for (int v = 0; v < q; v++) {
        Mat m = { v/p, v%p, g[v]/p, g[v]%p };
        lines[v] = mat_to_plk(m);
    }
    lines[q] = (Plk){{0,0,0,0,0,1}};
    // Build lookup table of Klein vectors (normalized) of S
    for (int i = 0; i <= q; i++) {
        for (int j = i + 1; j <= q; j++) {
            for (int k = j + 1; k <= q; k++) {
                // Count how many lines of S lie in span(lines[i], lines[j], lines[k])
                // Form 3x6 matrix, row-reduce to check rank 3 and membership
                int r[3][6];
                for (int c = 0; c < 6; c++) {
                    r[0][c] = lines[i].v[c];
                    r[1][c] = lines[j].v[c];
                    r[2][c] = lines[k].v[c];
                }
                int piv[3], nr = 0;
                for (int col = 0; col < 6 && nr < 3; col++) {
                    int found = -1;
                    for (int row = nr; row < 3; row++) if (r[row][col]) { found = row; break; }
                    if (found < 0) continue;
                    if (found != nr) for (int c = 0; c < 6; c++) { int t = r[nr][c]; r[nr][c] = r[found][c]; r[found][c] = t; }
                    int inv = inv_tab[r[nr][col]];
                    for (int c = col; c < 6; c++) r[nr][c] = md(r[nr][c] * inv);
                    for (int row = 0; row < 3; row++) if (row != nr && r[row][col]) {
                        int f = r[row][col];
                        for (int c = col; c < 6; c++) r[row][c] = md(r[row][c] - f * r[nr][c]);
                    }
                    piv[nr++] = col;
                }
                if (nr != 3) return 0; // shouldn't happen for skew triple
                int cnt = 0;
                for (int l = 0; l <= q; l++) {
                    int w[6]; for (int c = 0; c < 6; c++) w[c] = lines[l].v[c];
                    for (int row = 0; row < 3; row++) {
                        int f = w[piv[row]];
                        if (f) for (int c = piv[row]; c < 6; c++) w[c] = md(w[c] - f * r[row][c]);
                    }
                    int zero = 1;
                    for (int c = 0; c < 6; c++) if (w[c]) { zero = 0; break; }
                    cnt += zero;
                }
                if (cnt != p + 1) return 0;
            }
        }
    }
    return 1;
}

// Union-find classification
static int *par, *htab;
static unsigned hsz;
static uint64_t hsh(const unsigned char *g) {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < q; i++) { h ^= g[i]; h *= 1099511628211ULL; }
    return h;
}
static int hlookup(const unsigned char *g) {
    unsigned i = hsh(g) % hsz;
    while (htab[i] >= 0) {
        if (!memcmp(G + (size_t)htab[i] * q, g, q)) return htab[i];
        i = (i + 1) % hsz;
    }
    return -1;
}
static int ufind(int x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void uuni(int x, int y) { x = ufind(x); y = ufind(y); if (x != y) { if (x < y) par[y] = x; else par[x] = y; } }
static void to_mats(const unsigned char *g, Mat *S) {
    for (int v = 0; v < q; v++) S[v] = (Mat){ v/p, v%p, g[v]/p, g[v]%p };
}
static int from_mats(const Mat *S, unsigned char *g) {
    memset(g, 255, q);
    for (int i = 0; i < q; i++) {
        int v = S[i].a * p + S[i].b;
        if (g[v] != 255) return 0;
        g[v] = (unsigned char)(S[i].c * p + S[i].d);
    }
    return 1;
}

// Renormalize spread S (with line q = INF) by mapping ordered triple (A,B,C) -> (INF, 0, I),
// then conjugate by P in GL(2,p). Returns 1 iff matches original spread g (also records image of lines).
static void compute_stab_and_orbits(const unsigned char *g, long long *out_stab,
                                    int *out_norb, int orb_rep[MAXC], int orb_sz[MAXC]) {
    static Mat GLs[600];
    int nGL = 0;
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++)
        for (int c = 0; c < p; c++) for (int d = 0; d < p; d++) {
            Mat X = {a,b,c,d};
            if (mdet(X)) GLs[nGL++] = X;
        }
    // Map each normalized matrix value (a,b,c,d) back to its line index in 0..q-1
    int line_of[MAXQ * MAXQ];
    memset(line_of, -1, sizeof line_of);
    for (int v = 0; v < q; v++) line_of[v * q + g[v]] = v;

    int lpar[MAXC];
    for (int i = 0; i <= q; i++) lpar[i] = i;

    long long stab = 0;
    Mat I = {1,0,0,1};
    for (int A = 0; A <= q; A++) {
        for (int B = 0; B <= q; B++) {
            if (B == A) continue;
            Mat S[MAXC]; int isinf[MAXC];
            for (int v = 0; v < q; v++) { S[v] = (Mat){ v/p, v%p, g[v]/p, g[v]%p }; isinf[v] = 0; }
            isinf[q] = 1; S[q] = (Mat){0,0,0,0};
            if (A != q) {
                Mat al = S[A];
                for (int c = 0; c <= q; c++) {
                    if (c == A) isinf[c] = 1;
                    else if (isinf[c]) { isinf[c] = 0; S[c] = (Mat){0,0,0,0}; }
                    else S[c] = minv(msub(S[c], al));
                }
            }
            Mat be = S[B];
            for (int c = 0; c <= q; c++) if (!isinf[c]) S[c] = msub(S[c], be);
            for (int C = 0; C <= q; C++) {
                if (C == A || C == B) continue;
                Mat gi = minv(S[C]);
                Mat T[MAXC];
                for (int c = 0; c <= q; c++) if (!isinf[c]) T[c] = mmul(gi, S[c]);
                for (int k = 0; k < nGL; k++) {
                    Mat P = GLs[k], Pi = minv(P);
                    int ok = 1;
                    for (int c = 0; c <= q; c++) {
                        if (isinf[c]) continue;
                        Mat X = mmul(mmul(P, T[c]), Pi);
                        if (g[X.a * p + X.b] != X.c * p + X.d) { ok = 0; break; }
                    }
                    if (ok) {
                        stab++;
                        // Merge line orbits: A -> q, and c -> image line
                        int ra = A, rb = q;
                        while (lpar[ra] != ra) ra = lpar[ra];
                        while (lpar[rb] != rb) rb = lpar[rb];
                        if (ra != rb) { if (ra < rb) lpar[rb] = ra; else lpar[ra] = rb; }
                        for (int c = 0; c <= q; c++) {
                            int img;
                            if (isinf[c]) img = q;
                            else {
                                Mat X = mmul(mmul(P, T[c]), Pi);
                                img = X.a * p + X.b;
                            }
                            int rx = c, ry = img;
                            while (lpar[rx] != rx) rx = lpar[rx];
                            while (lpar[ry] != ry) ry = lpar[ry];
                            if (rx != ry) { if (rx < ry) lpar[ry] = rx; else lpar[rx] = ry; }
                        }
                    }
                }
            }
        }
    }
    int cnt[MAXC] = {0};
    for (int i = 0; i <= q; i++) {
        int r = i; while (lpar[r] != r) r = lpar[r];
        cnt[r]++;
    }
    int no = 0;
    for (int i = 0; i <= q; i++) if (cnt[i]) { orb_rep[no] = i; orb_sz[no] = cnt[i]; no++; }
    *out_stab = stab;
    *out_norb = no;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s <p> <out_classes.txt>\n", argv[0]); return 1; }
    p = atoi(argv[1]);
    if (p != 3 && p != 5) { fprintf(stderr, "supported p: 3, 5\n"); return 1; }
    q = p * p;
    for (int i = 1; i < p; i++) for (int j = 1; j < p; j++) if ((i*j) % p == 1) inv_tab[i] = j;

    // Build all candidate lines of Q+(5,p) skew to L0, L1, L2
    Plk u0 = {{1,0,0,0,0,0}}, u1 = {{0,0,0,0,0,1}}, u2 = {{1,0,1,md(-1),0,1}};
    if (klein_q(&u0) || klein_q(&u1) || klein_q(&u2) ||
        !klein_b(&u0,&u1) || !klein_b(&u0,&u2) || !klein_b(&u1,&u2)) {
        fprintf(stderr, "base triple error\n"); return 2;
    }
    nbuck = 0;
    int map_b[MAXQ]; for (int i = 0; i < q; i++) map_b[i] = -1;
    ncand = 0;
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) {
        int vi = a * p + b;
        if (vi == 0 || vi == p) continue; // already occupied by M=0 and M=I
        int bid = nbuck++;
        buck_idx[bid] = vi;
        map_b[vi] = bid;
        for (int c = 0; c < p; c++) for (int d = 0; d < p; d++) {
            Mat m = {a,b,c,d};
            Plk u = mat_to_plk(m);
            if (klein_q(&u) != 0) { fprintf(stderr, "quadric fail\n"); return 2; }
            if (klein_b(&u, &u0) && klein_b(&u, &u1) && klein_b(&u, &u2)) {
                cplk[ncand] = u;
                cmat[ncand] = m;
                cbuck[ncand] = bid;
                buck_mask[bid][ncand >> 6] |= 1ULL << (ncand & 63);
                ncand++;
            }
        }
    }
    if (ncand > MAXCAND) { fprintf(stderr, "MAXCAND too small: %d\n", ncand); return 2; }
    for (int i = 0; i < ncand; i++) {
        for (int j = 0; j < ncand; j++) {
            if (cbuck[i] != cbuck[j] && klein_b(&cplk[i], &cplk[j]) != 0) {
                compat[i][j >> 6] |= 1ULL << (j & 63);
            }
        }
    }
    fprintf(stderr, "p=%d Q+(5,%d) candidates skew to base triple: %d in %d buckets\n", p, p, ncand, nbuck);

    uint64_t avail[MAXQ][CWORDS];
    memset(avail, 0, sizeof avail);
    for (int b = 0; b < nbuck; b++) {
        chosen[b] = -1;
        memcpy(avail[b], buck_mask[b], sizeof avail[b]);
    }
    dfs_ovoid(avail, 0);
    fprintf(stderr, "p=%d ovoids=%zu nodes=%llu\n", p, Gcnt, enum_nodes);

    // Hash table + Union-Find under GL(4,p)
    hsz = (unsigned)(4 * Gcnt + 7);
    htab = malloc(sizeof(int) * hsz);
    for (unsigned i = 0; i < hsz; i++) htab[i] = -1;
    for (size_t n = 0; n < Gcnt; n++) {
        unsigned i = hsh(G + n * q) % hsz;
        while (htab[i] >= 0) i = (i + 1) % hsz;
        htab[i] = (int)n;
    }
    par = malloc(sizeof(int) * Gcnt);
    for (size_t n = 0; n < Gcnt; n++) par[n] = (int)n;

    Mat gens[8]; int ng = 0;
    gens[ng++] = (Mat){1,1,0,1};
    gens[ng++] = (Mat){1,0,1,1};
    for (int t = 2; t < p; t++) gens[ng++] = (Mat){t,0,0,1};
    Mat I = {1,0,0,1}, S[MAXQ], T[MAXQ];
    unsigned char g2[MAXQ];
    long bad = 0;
    for (size_t n = 0; n < Gcnt; n++) {
        to_mats(G + n * q, S);
        for (int k = 0; k < ng; k++) {
            Mat P = gens[k], Pi = minv(P);
            for (int i = 0; i < q; i++) T[i] = mmul(mmul(P, S[i]), Pi);
            int m = from_mats(T, g2) ? hlookup(g2) : -1;
            if (m < 0) bad++; else uuni((int)n, m);
        }
        // swap 0 and INF: s -> s^-1
        for (int i = 0; i < q; i++) {
            if (!S[i].a && !S[i].b && !S[i].c && !S[i].d) T[i] = S[i];
            else T[i] = minv(S[i]);
        }
        { int m = from_mats(T, g2) ? hlookup(g2) : -1; if (m < 0) bad++; else uuni((int)n, m); }
        // swap 0 and I: s -> I - s
        for (int i = 0; i < q; i++) T[i] = msub(I, S[i]);
        { int m = from_mats(T, g2) ? hlookup(g2) : -1; if (m < 0) bad++; else uuni((int)n, m); }
        // change I to gamma: s -> gamma^-1 s
        for (int j = 0; j < q; j++) {
            if (!mdet(S[j])) continue;
            Mat gi = minv(S[j]);
            for (int i = 0; i < q; i++) T[i] = mmul(gi, S[i]);
            int m = from_mats(T, g2) ? hlookup(g2) : -1;
            if (m < 0) bad++; else uuni((int)n, m);
        }
    }

    int *ccnt = calloc(Gcnt, sizeof(int));
    for (size_t n = 0; n < Gcnt; n++) ccnt[ufind((int)n)]++;

    long long expect = (long long)(q+1) * q * (q-1) * ((long long)(q-1) * (q-p)); // ntrip * |GL(2,p)|
    FILE *out = fopen(argv[2], "w");
    if (!out) { fprintf(stderr, "cannot open %s\n", argv[2]); return 2; }
    fprintf(out, "%d\n", p);
    int ncls = 0, nnonreg = 0, tot_orbits = 0, nonreg_orbits = 0;
    size_t tot_sz = 0;
    for (size_t n = 0; n < Gcnt; n++) {
        if (!ccnt[n]) continue;
        const unsigned char *rep = G + n * q;
        if (!verify_spread_plk(rep)) { fprintf(stderr, "SPREAD VERIFY FAIL\n"); return 2; }
        int reg = is_regular_spread(rep);
        long long stab = 0; int norb = 0; int orep[MAXC], osz[MAXC];
        compute_stab_and_orbits(rep, &stab, &norb, orep, osz);
        long long prod = (long long)ccnt[n] * stab;
        int ok = (prod == expect);
        int osum = 0; for (int i = 0; i < norb; i++) osum += osz[i];
        fprintf(stderr, "class %2d (id=%6zu) reg=%d size=%6d stab=%6lld prod=%lld %s norbits=%2d (sum=%d)\n",
                ncls, n, reg, ccnt[n], stab, prod, ok ? "OK" : "FAIL", norb, osum);
        if (!ok || osum != q + 1) return 2;
        if (!reg) { nnonreg++; nonreg_orbits += norb; }
        tot_orbits += norb;
        tot_sz += ccnt[n];
        fprintf(out, "C %d %d %d %lld %d\n", ncls, reg, ccnt[n], stab, norb);
        fprintf(out, "L");
        for (int i = 0; i < norb; i++) fprintf(out, " %d %d", orep[i], osz[i]);
        fprintf(out, "\n");
        fprintf(out, "M");
        for (int v = 0; v < q; v++) fprintf(out, " %d %d %d %d", v/p, v%p, rep[v]/p, rep[v]%p);
        fprintf(out, "\n");
        ncls++;
    }
    fclose(out);
    fprintf(stderr, "p=%d SUMMARY: total=%zu classes=%d nonreg=%d bad=%ld tot_orbits=%d nonreg_orbits=%d\n",
            p, tot_sz, ncls, nnonreg, bad, tot_orbits, nonreg_orbits);
    if (bad != 0 || tot_sz != Gcnt) return 2;
    return 0;
}
