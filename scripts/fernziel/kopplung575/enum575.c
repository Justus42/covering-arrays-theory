/* enum575.c -- exhaustive check of the priced local inequality (Kq) for t = q, n = q + 2.
 *
 * For a hole-free S in [q]^3 (all 3q axis planes hit), m = |S| = q + k:
 *   V(S) = Z + alpha*T - beta*r - c*k,  alpha = 3q/(q+2),  beta = bn/bd (default 2q/(q+1)),  c = cn/cd.
 * Z = sum over the 3q planes F of delta_F = q(m_F - 1) - (a_F b_F - m_F),
 * r = sum over the 3q^2 axis lines of (|S cap line| - 1)_+,
 * T = #{w not in S : all three axis lines through w occupied}.
 * The program lists every S (up to the symmetries below) with V(S) < 0 and reports, per k,
 * the number of such sets and the exact minimum of V (scaled, see below).
 *
 * Scaling: K = 2*bd*(q+2)*cd.  K*V = (q+2)*cd*SUM_F Gf(F) + 6q*bd*cd*T - 2*bd*(q+2)*cn*k,
 *   Gf(F) = 2*bd*delta_F - bn*(2 m_F - a_F - b_F)   (each line lies in exactly two planes, so
 *   SUM_F (2m_F - a_F - b_F) = 2r).
 *
 * Reductions (proofs in docs/fernziel/R3_TQ_KOPPLUNG_575_OPUS.md, section 3):
 *  (E1) k bound from the exact identity
 *       Z + alpha T - beta r = [3(q+1)k - 3q(q-1)]/2 + (q/2 - beta) r + V1/2 + (alpha - 3/2) T,
 *       all extra terms >= 0 for beta <= q/2:  V < 0 needs (3(q+1)cd - 2cn) k < 3q(q-1) cd.
 *  (E2) Gf(F) >= Gfmin(m) >= 0 for beta < 2 (a, b <= min(m, q));  the three plane classes give
 *       W_x + W_y + W_z = SUM Gf.  Axis permutation: x is a class with minimal W.  V < 0 needs
 *       (q+2) cd (W_x+W_y+W_z) < 2 bd (q+2) cn k, hence 3 cd W_x < 2 bd cn k.
 *  (E3) value permutations on y and z, transposition y<->z, permutation of x values:
 *       x-planes of size >= 2 first, sizes non-increasing; P1 minimal in its orbit under
 *       H = (S_q x S_q) x| <swap>; P2 minimal under Stab_H(P1); later planes of the size of P2
 *       (and generally of equal size as their predecessor, i >= 2) non-decreasing in index;
 *       singleton planes last with non-decreasing cell index.
 * Usage: ./enum575 q cn cd [bn bd] [kmax] [part nparts]    (env DUMP575=1: print every set with V < 0)
 * Plane bitmask: bit y*q + z.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;
static int q, QQ;
static long cn, cd, bn, bd;
static inline int popc(u64 x) { return __builtin_popcountll(x); }

typedef struct { u64 P; int m, a, b; long G; unsigned char rz[8], cy[8]; int rows, cols; } Pat;

static void mkpat(Pat *t, u64 P) {
    t->P = P; t->m = popc(P); t->rows = 0; t->cols = 0;
    for (int y = 0; y < q; y++) { t->rz[y] = (P >> (y * q)) & ((1u << q) - 1); if (t->rz[y]) t->rows |= 1 << y; t->cols |= t->rz[y]; }
    for (int z = 0; z < q; z++) { int c = 0; for (int y = 0; y < q; y++) if (P >> (y * q + z) & 1) c |= 1 << y; t->cy[z] = c; }
    t->a = popc(t->rows); t->b = popc(t->cols);
    long delta = (long)q * (t->m - 1) - ((long)t->a * t->b - t->m);
    t->G = 2 * bd * delta - bn * (2L * t->m - t->a - t->b);
}
static long Gfmin(int m) {
    if (m <= q) return 2 * bd * (long)(m - 1) * (q - m);
    return (2 * bd * (q + 1) - 2 * bn) * (long)(m - q);
}

/* ---- group H on plane masks ---- */
static int perm[720][8], nperm;
static void genperm(void) {
    int p[8]; for (int i = 0; i < q; i++) p[i] = i; nperm = 0;
    for (;;) {
        memcpy(perm[nperm++], p, sizeof p);
        int i = q - 2; while (i >= 0 && p[i] > p[i + 1]) i--; if (i < 0) break;
        int j = q - 1; while (p[j] < p[i]) j--; int t = p[i]; p[i] = p[j]; p[j] = t;
        for (int l = i + 1, r = q - 1; l < r; l++, r--) { t = p[l]; p[l] = p[r]; p[r] = t; }
    }
}
static u64 transp(u64 P) { u64 R = 0; for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) if (P >> (y * q + z) & 1) R |= 1ULL << (z * q + y); return R; }
typedef struct { int tr, py, pz; } Gel;
static u64 act(u64 P, Gel g) {
    if (g.tr) P = transp(P);
    u64 R = 0;
    for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) if (P >> (y * q + z) & 1) R |= 1ULL << (perm[g.py][y] * q + perm[g.pz][z]);
    return R;
}
static Gel stab[1 << 16]; static int nstab;
static void compute_stab(u64 P) {
    nstab = 0;
    for (int tr = 0; tr < 2; tr++) for (int py = 0; py < nperm; py++) for (int pz = 0; pz < nperm; pz++) {
        Gel g = {tr, py, pz}; if (act(P, g) == P) stab[nstab++] = g;
    }
}
static int stab_min(u64 P) { for (int i = 0; i < nstab; i++) if (act(P, stab[i]) < P) return 0; return 1; }

/* ---- pattern lists ---- */
static Pat *pl[40]; static int npl[40]; static Pat *cl[40]; static int ncl[40];
static Pat single[64];
static long KMAX;

static void build(int m, long gmax) {
    long cap = 1024; pl[m] = malloc(sizeof(Pat) * cap); npl[m] = 0;
    long ccap = 1024; cl[m] = malloc(sizeof(Pat) * ccap); ncl[m] = 0;
    if (m > QQ) return;
    u64 P = (1ULL << m) - 1, lim = 1ULL << QQ;
    while (P < lim) {
        Pat t; mkpat(&t, P);
        if (t.G <= gmax) {
            if (npl[m] == cap) { cap *= 2; pl[m] = realloc(pl[m], sizeof(Pat) * cap); }
            pl[m][npl[m]++] = t;
        }
        u64 c = P & -P, r = P + c; P = (((r ^ P) >> 2) / c) | r;
    }
    /* H-minimal reps: the list is H-closed (Gf is H-invariant); orbits = components of the
       graph with generator edges (y-transposition, y-cycle, z-transposition, z-cycle, swap). */
    int nn = npl[m]; int *par = malloc(sizeof(int) * (nn ? nn : 1));
    for (int i = 0; i < nn; i++) par[i] = i;
    for (int i = 0; i < nn; i++) {
        u64 P = pl[m][i].P, img[5];
        for (int g = 0; g < 5; g++) {
            u64 R = 0;
            for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) if (P >> (y * q + z) & 1) {
                int yy = y, zz = z;
                if (g == 0) yy = y == 0 ? 1 : y == 1 ? 0 : y;
                if (g == 1) yy = (y + 1) % q;
                if (g == 2) zz = z == 0 ? 1 : z == 1 ? 0 : z;
                if (g == 3) zz = (z + 1) % q;
                if (g == 4) { yy = z; zz = y; }
                R |= 1ULL << (yy * q + zz);
            }
            img[g] = R;
        }
        for (int g = 0; g < 5; g++) {
            int lo = 0, hi = nn - 1, j = -1;
            while (lo <= hi) { int md = (lo + hi) / 2; if (pl[m][md].P == img[g]) { j = md; break; } if (pl[m][md].P < img[g]) lo = md + 1; else hi = md - 1; }
            if (j < 0) { fprintf(stderr, "list not H-closed\n"); exit(2); }
            int a = i, b = j; while (par[a] != a) a = par[a] = par[par[a]]; while (par[b] != b) b = par[b] = par[par[b]];
            if (a != b) { if (a < b) par[b] = a; else par[a] = b; }
        }
    }
    for (int i = 0; i < nn; i++) {
        int a = i; while (par[a] != a) a = par[a];
        if (a == i) {   /* root = smallest index = smallest mask of its component */
            if (ncl[m] == ccap) { ccap *= 2; cl[m] = realloc(cl[m], sizeof(Pat) * ccap); }
            cl[m][ncl[m]++] = pl[m][i];
        }
    }
    free(par);
}

/* ---- search ---- */
static long kcur; static int prof[8], jn;
static const Pat *pv[8];
static long long nsets, nviol, cntk[64], nevalW;
static long long bestk[64]; static int hasbest[64]; static u64 wit[64][8];
static long long part = 0, nparts = 1, topc = 0; static int dump = 0;

static void evaluate(void) {
    nsets++;
    long Wx = 0; for (int v = 0; v < q; v++) Wx += pv[v]->G;
    long Wy = 0, Wz = 0;
    for (int u = 0; u < q; u++) {          /* y-plane y = u: points (x, z) */
        int m = 0, a = 0, zs = 0;
        for (int v = 0; v < q; v++) { int rr = pv[v]->rz[u]; if (rr) { m += popc(rr); a++; zs |= rr; } }
        if (!m) return;
        int b = popc(zs);
        long delta = (long)q * (m - 1) - ((long)a * b - m);
        Wy += 2 * bd * delta - bn * (2L * m - a - b);
    }
    if (Wy < Wx) return;
    for (int w = 0; w < q; w++) {          /* z-plane z = w: points (x, y) */
        int m = 0, a = 0, ys = 0;
        for (int v = 0; v < q; v++) { int cc = pv[v]->cy[w]; if (cc) { m += popc(cc); a++; ys |= cc; } }
        if (!m) return;
        int b = popc(ys);
        long delta = (long)q * (m - 1) - ((long)a * b - m);
        Wz += 2 * bd * delta - bn * (2L * m - a - b);
    }
    if (Wz < Wx) return;
    nevalW++;
    long W = Wx + Wy + Wz;
    long rhs = 2 * bd * (long)(q + 2) * cn * kcur;
    long base = (long)(q + 2) * cd * W;
    if (base >= rhs) return;                /* T >= 0 */
    u64 U = 0; for (int v = 0; v < q; v++) U |= pv[v]->P;
    long T = 0;
    for (int v = 0; v < q; v++) {
        u64 box = 0; for (int y = 0; y < q; y++) if (pv[v]->rows >> y & 1) box |= (u64)pv[v]->cols << (y * q);
        T += popc(U & box & ~pv[v]->P);
    }
    long KV = base + 6L * q * bd * cd * T - rhs;
    if (KV >= 0) return;
    nviol++; cntk[kcur]++;
    if (dump) { printf("DUMP k=%ld KV=%ld T=%ld W=%ld:", kcur, KV, T, W);
        for (int v = 0; v < q; v++) { printf(" ["); for (int c = 0; c < QQ; c++) if (pv[v]->P >> c & 1) printf("(%d,%d)", c / q, c % q); printf("]"); }
        printf("\n"); }
    if (!hasbest[kcur] || KV < bestk[kcur]) { hasbest[kcur] = 1; bestk[kcur] = KV; for (int v = 0; v < q; v++) wit[kcur][v] = pv[v]->P; }
}
static void singles(int i, int from) {
    if (i == q) { evaluate(); return; }
    for (int c = from; c < QQ; c++) { pv[i] = &single[c]; singles(i + 1, c); }
}
static int okW(long W) { return 3 * cd * W < 2 * bd * cn * kcur; }
static void planes(int i, long Wsum, long restmin, int previdx) {
    if (i == jn) { singles(jn, 0); return; }
    int m = prof[i]; long rest = restmin - Gfmin(m);
    if (i == 0) {
        for (int t = 0; t < ncl[m]; t++) {
            const Pat *p = &cl[m][t];
            if (!okW(Wsum + p->G + rest)) continue;
            if (topc++ % nparts != part) continue;
            if (jn > 1) compute_stab(p->P);
            pv[0] = p; planes(1, Wsum + p->G, rest, 0);
        }
    } else {
        int start = (i >= 2 && prof[i] == prof[i - 1]) ? previdx : 0;
        for (int t = start; t < npl[m]; t++) {
            const Pat *p = &pl[m][t];
            if (!okW(Wsum + p->G + rest)) continue;
            if (i == 1 && !stab_min(p->P)) continue;
            pv[i] = p; planes(i + 1, Wsum + p->G, rest, t);
        }
    }
}
static void profiles(int i, int maxm, long ks, long gmin) {
    if (ks == kcur) {
        jn = i;
        long long before = nsets, vb = nviol;
        planes(0, 0, gmin, 0);
        printf("  k=%ld profile", kcur); for (int t = 0; t < i; t++) printf(" %d", prof[t]);
        printf(" +%d singletons: sets %lld, violations %lld\n", q - i, nsets - before, nviol - vb); fflush(stdout);
        return;
    }
    if (i == q) return;
    int top = maxm < (int)(kcur - ks) + 1 ? maxm : (int)(kcur - ks) + 1;
    for (int m = top; m >= 2; m--) {
        if (!okW(gmin + Gfmin(m))) continue;
        prof[i] = m; profiles(i + 1, m, ks + m - 1, gmin + Gfmin(m));
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: enum575 q cn cd [bn bd] [kmax] [part nparts]\n"); return 1; }
    q = atoi(argv[1]); cn = atol(argv[2]); cd = atol(argv[3]); QQ = q * q;
    bn = 2 * q; bd = q + 1;
    if (argc > 5) { bn = atol(argv[4]); bd = atol(argv[5]); }
    long kuser = argc > 6 ? atol(argv[6]) : -1;
    if (argc > 8) { part = atol(argv[7]); nparts = atol(argv[8]); }
    if (q < 2 || q > 6) { fprintf(stderr, "q in 2..6\n"); return 1; }
    if (!(2 * bn <= q * bd) || !(bn < 2 * bd)) { fprintf(stderr, "beta must satisfy beta <= q/2 and beta < 2\n"); return 1; }
    genperm();
    dump = getenv("DUMP575") != NULL;   /* print every set with V < 0 */
    long ck = 3L * (q + 1) * cd - 2 * cn;
    if (ck <= 0) { fprintf(stderr, "threshold too large for (E1)\n"); return 1; }
    KMAX = (3L * q * (q - 1) * cd - 1) / ck;
    if (kuser >= 0 && kuser < KMAX) KMAX = kuser;
    long gmax = (2 * bd * cn * KMAX - 1) / (3 * cd);   /* 3 cd W < 2 bd cn k */
    int mmax = KMAX + 1;
    printf("q=%d c=%ld/%ld beta=%ld/%ld alpha=%d/%d: KMAX=%ld, plane Gf bound %ld (scale 2bd=%ld), sizes 2..%d\n",
           q, cn, cd, bn, bd, 3 * q, q + 2, KMAX, gmax, 2 * bd, mmax);
    for (int c = 0; c < QQ; c++) mkpat(&single[c], 1ULL << c);
    for (int m = 2; m <= mmax && m <= QQ; m++) {
        if (Gfmin(m) > gmax) { npl[m] = ncl[m] = 0; printf("  size %d excluded (Gfmin %ld)\n", m, Gfmin(m)); continue; }
        build(m, gmax); printf("  size %d: %d patterns, %d H-minimal\n", m, npl[m], ncl[m]); fflush(stdout);
    }
    for (int m = mmax + 1; m < 40; m++) { npl[m] = ncl[m] = 0; }
    for (kcur = 1; kcur <= KMAX; kcur++) profiles(0, mmax, 0, 0);
    printf("part %lld/%lld sets %lld passedW %lld violations %lld\n", part, nparts, nsets, nevalW, nviol);
    long K = 2 * bd * (q + 2) * cd;
    for (int k = 1; k <= KMAX; k++) {
        if (!hasbest[k]) { printf("k=%d: no S with V<0\n", k); continue; }
        printf("k=%d: %lld sets with V<0, min K*V = %lld (K=%ld), i.e. min (Z+aT-br) = %ld/%ld*k + (%lld)/%ld; witness x-planes:",
               k, cntk[k], bestk[k], K, cn, cd, bestk[k], K);
        for (int v = 0; v < q; v++) { printf(" ["); for (int c = 0; c < QQ; c++) if (wit[k][v] >> c & 1) printf("(%d,%d)", c / q, c % q); printf("]"); }
        printf("\n");
    }
    return 0;
}
