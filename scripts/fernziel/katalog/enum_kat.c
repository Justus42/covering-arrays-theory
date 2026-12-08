/* KATALOG-BILLIG (08.12.2026): Erweiterung von scripts/fernziel/rho_exakt/enum_skel.c (A3,
 * SHA-256 78a80882...). Aenderungen gegenueber enum_skel:
 *  (D)  Modus "dump": jede gefundene Menge mit rho < a/b wird als Zeile ausgegeben
 *       ("S k N D x,y,z ...", rho = N/D, N = nZ + 3qT, D = nqk).
 *  (R4) zusaetzliche Kuerzung aus Identitaet (I) (Abschaltbar mit RPRUNE = 0):
 *       2qk rho = 3(q+1)k - 3q(q-1) + q r_S + V_1 + (3(q-2)/n) V_3, alle Terme ab q r_S >= 0, und
 *       r_S = 3|S| - L >= sum_v (2 m_v - a_v - b_v) (x-Ebenen v; L_y + L_z = sum (a_v + b_v), L_x <= |S|).
 *       Je Ebene der Groesse m ist 2m - a - b >= max(0, 2(m - q)). rho < a/b braucht
 *       b (3(q+1)k - 3q(q-1) + q r_lb) < 2 q k a.
 * Aufruf: ./enum_kat q a b [run|count|dump] [PART NPARTS] [RPRUNE]
 * Urspruenglicher Kopf von enum_skel:
 * Exact search for rho_q (task A3): all S subset of [q]^3 (q <= 7), all 3q planes hit,
 * 1 <= k = |S| - q, with rho(S) < a/b.   Usage: ./enum_skel q a b [count]
 *
 * Reductions (proofs in docs/fernziel/R3_TQ_RHO_EXAKT.md, section "Reduktionen"):
 *  (R1) k-bound from identity (I): rho(S) < a/b needs k (3(q+1)b - 2qa) < 3q(q-1)b.
 *  (R2) Axis permutation: x is a class with minimal Z_c (Z_x <= Z_y, Z_x <= Z_z, checked at the
 *       end). Then rho(S) >= Z/(qk) >= 3 Z_x/(qk), so rho(S) < a/b needs 3 b Z_x < a q k.
 *       Z_x = sum over x-planes of delta(P) = q(m-1) - (a b - m) >= 0, singleton planes 0.
 *  (R3) Value permutations: x-planes ordered: non-singleton planes P_1..P_j first, sizes
 *       non-increasing; P_1 canonical (minimum of its orbit under y-perm, z-perm, y<->z swap);
 *       for i >= 3, equal sizes: P_i >= P_{i-1} (x-perm among P_2..P_j); singleton planes last,
 *       positions non-decreasing (x-perm among singletons).
 *  (R3b) P_2 is minimal in its orbit under the stabiliser of P_1 in the (y,z)-group (choose, among
 *       all g in Stab(P_1) and all planes of size m_2, the pair with the smallest image as P_2;
 *       the remaining planes are then sorted, so P_3 >= P_2 for equal sizes stays valid).
 * Parallel split: ./enum_skel q a b run PART NPARTS  (top-level choices of P_1 taken mod NPARTS).
 * Pattern of an x-plane: bitmask over cells (y,z), bit index z*q + y.
 * Output: number of skeletons and sets evaluated, all minimal rho found (exact), witnesses.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;
static int q, Q2, n;
static long A, B;           /* threshold a/b */
static int countonly = 0, dumpmode = 0, rprune = 1;
static long rmin_of(int m) { return m > q ? 2L * (m - q) : 0; }
static long kcur;
static int r_ok(long rlb) { return B * (3L * (q + 1) * kcur - 3L * q * (q - 1) + (long)q * rlb) < 2L * q * kcur * A; }

static inline int popc(u64 x) { return __builtin_popcountll(x); }

static u64 rowmask_cells[8], colmask_cells[8];      /* cells with y = r, cells with z = c */
static inline int rows_of(u64 P) { int r = 0; for (int y = 0; y < q; y++) if (P & rowmask_cells[y]) r |= 1 << y; return r; }
static inline int cols_of(u64 P) { int c = 0; for (int z = 0; z < q; z++) if (P & colmask_cells[z]) c |= 1 << z; return c; }
static u64 box_of(u64 P) {
    int r = rows_of(P), c = cols_of(P); u64 bx = 0;
    for (int y = 0; y < q; y++) if (r >> y & 1) for (int z = 0; z < q; z++) if (c >> z & 1) bx |= 1ULL << (z * q + y);
    return bx;
}
static long delta_of(u64 P) {
    int m = popc(P), a = popc(rows_of(P)), b = popc(cols_of(P));
    return (long)q * (m - 1) - ((long)a * b - m);
}
static long delta_min(int m) { return m <= q ? (long)(m - 1) * (q - m) : (long)(q + 1) * (m - q); }

/* ---- canonical form under y-perm, z-perm, transpose ---- */
static int nperm; static int (*perms)[8];
static void gen_perms(void) {
    int f = 1; for (int i = 2; i <= q; i++) f *= i;
    perms = malloc(sizeof(int[8]) * f); nperm = 0;
    int p[8]; for (int i = 0; i < q; i++) p[i] = i;
    /* Heap-free: lexicographic next_permutation */
    while (1) {
        memcpy(perms[nperm++], p, sizeof(int) * 8);
        int i = q - 2; while (i >= 0 && p[i] > p[i + 1]) i--;
        if (i < 0) break;
        int j = q - 1; while (p[j] < p[i]) j--;
        int t = p[i]; p[i] = p[j]; p[j] = t;
        for (int l = i + 1, r = q - 1; l < r; l++, r--) { t = p[l]; p[l] = p[r]; p[r] = t; }
    }
}
static u64 transpose(u64 P) {
    u64 R = 0;
    for (int y = 0; y < q; y++) for (int z = 0; z < q; z++) if (P >> (z * q + y) & 1) R |= 1ULL << (y * q + z);
    return R;
}
/* is P minimal in its orbit? integer value = sum_z col_z << (z q); minimum over column perms is
 * columns sorted in decreasing order (z ascending). */
static int is_canonical(u64 P) {
    /* necessary: columns of P non-increasing */
    for (int z = 0; z + 1 < q; z++) {
        u64 c0 = (P >> (z * q)) & ((1ULL << q) - 1), c1 = (P >> ((z + 1) * q)) & ((1ULL << q) - 1);
        if (c0 < c1) return 0;
    }
    u64 src[2] = {P, transpose(P)};
    for (int tr = 0; tr < 2; tr++) {
        u64 cols[8];
        for (int z = 0; z < q; z++) cols[z] = (src[tr] >> (z * q)) & ((1ULL << q) - 1);
        for (int pi = 0; pi < nperm; pi++) {
            u64 nc[8];
            for (int z = 0; z < q; z++) {
                u64 c = cols[z], d = 0;
                for (int y = 0; y < q; y++) if (c >> y & 1) d |= 1ULL << perms[pi][y];
                nc[z] = d;
            }
            /* sort decreasing (insertion) */
            for (int i = 1; i < q; i++) { u64 v = nc[i]; int j = i - 1; while (j >= 0 && nc[j] < v) { nc[j + 1] = nc[j]; j--; } nc[j + 1] = v; }
            u64 img = 0; for (int z = 0; z < q; z++) img |= nc[z] << (z * q);
            if (img < P) return 0;
        }
    }
    return 1;
}

/* ---- pattern lists by size ---- */
typedef struct { u64 P, box; long d, r; int rows[8]; } Pat;  /* rows[y] = z-mask of row y */
static Pat *plist[50]; static int pcnt[50]; static Pat *clist[50]; static int ccnt[50];

static void fill(Pat *t, u64 P) {
    t->P = P; t->box = box_of(P); t->d = delta_of(P); t->r = 2L * popc(P) - popc(rows_of(P)) - popc(cols_of(P));
    for (int y = 0; y < q; y++) { int r = 0; for (int z = 0; z < q; z++) if (P >> (z * q + y) & 1) r |= 1 << z; t->rows[y] = r; }
}
static void build_lists(int m, long dmax) {
    long cap = 1 << 20; plist[m] = malloc(sizeof(Pat) * cap); pcnt[m] = 0;
    long ccap = 1 << 16; clist[m] = malloc(sizeof(Pat) * ccap); ccnt[m] = 0;
    if (m > Q2) return;
    u64 P = (m == 64) ? ~0ULL : ((1ULL << m) - 1);
    u64 lim = 1ULL << Q2;
    while (P < lim) {
        long d = delta_of(P);
        if (d <= dmax) {
            if (pcnt[m] == cap) { cap *= 2; plist[m] = realloc(plist[m], sizeof(Pat) * cap); }
            fill(&plist[m][pcnt[m]++], P);
            if (is_canonical(P)) {
                if (ccnt[m] == ccap) { ccap *= 2; clist[m] = realloc(clist[m], sizeof(Pat) * ccap); }
                fill(&clist[m][ccnt[m]++], P);
            }
        }
        u64 c = P & -P, r = P + c; P = (((r ^ P) >> 2) / c) | r;   /* Gosper */
        if (P == 0) break;
    }
}

/* ---- stabiliser of P_1 ---- */
typedef struct { int tr; int pi[8]; int sg[8]; } Gel;
static Gel *stab; static int nstab, capstab;
static u64 apply_g(u64 P, const Gel *g) {
    if (g->tr) P = transpose(P);
    u64 R = 0;
    for (int z = 0; z < q; z++) for (int y = 0; y < q; y++) if (P >> (z * q + y) & 1) R |= 1ULL << (g->sg[z] * q + g->pi[y]);
    return R;
}
static u64 tcol[8], pcol[8]; static int used[8]; static Gel cur;
static void match_cols(int z) {
    if (z == q) {
        if (nstab == capstab) { capstab = capstab ? 2 * capstab : 1024; stab = realloc(stab, sizeof(Gel) * capstab); }
        stab[nstab++] = cur; return;
    }
    for (int t = 0; t < q; t++) if (!used[t] && pcol[t] == tcol[z]) { used[t] = 1; cur.sg[z] = t; match_cols(z + 1); used[t] = 0; }
}
static void compute_stab(u64 P) {
    nstab = 0;
    for (int z = 0; z < q; z++) pcol[z] = (P >> (z * q)) & ((1ULL << q) - 1);
    for (int tr = 0; tr < 2; tr++) {
        u64 Q = tr ? transpose(P) : P;
        for (int pi = 0; pi < nperm; pi++) {
            cur.tr = tr; memcpy(cur.pi, perms[pi], sizeof(int) * 8);
            for (int z = 0; z < q; z++) {
                u64 c = (Q >> (z * q)) & ((1ULL << q) - 1), d = 0;
                for (int y = 0; y < q; y++) if (c >> y & 1) d |= 1ULL << perms[pi][y];
                tcol[z] = d;
            }
            memset(used, 0, sizeof used);
            match_cols(0);
        }
    }
}
static int stab_minimal(u64 P) {
    for (int i = 0; i < nstab; i++) if (apply_g(P, &stab[i]) < P) return 0;
    return 1;
}

/* ---- search state ---- */
static long part = 0, nparts = 1, topcnt = 0;
static long bestNk[64], bestDk[64], foundk[64];
static int prof[16], j_planes;
static long nskel = 0, nsets = 0, nsurv = 0, nfound = 0;
static long bestN = -1, bestD = 1;   /* best rho = bestN/bestD (num = nZ + 3qT, den = nqk) */
static u64 bestS[8]; static long bestK;

static void evaluate(const u64 *Pv, const Pat **pt) {
    nsets++;
    if (countonly) return;
    long Zx = 0, k = kcur;
    for (int v = 0; v < j_planes; v++) Zx += pt[v]->d;
    /* y-planes and z-planes */
    long Zy = 0, Zz = 0;
    for (int u = 0; u < q; u++) {
        int m = 0, a = 0, zs = 0;
        for (int v = 0; v < q; v++) { int r = 0; for (int z = 0; z < q; z++) if (Pv[v] >> (z * q + u) & 1) r |= 1 << z;
            if (r) { m += popc(r); a++; zs |= r; } }
        if (!m) return;
        int b = popc(zs);
        Zy += (long)q * (m - 1) - ((long)a * b - m);
    }
    for (int z = 0; z < q; z++) {
        int m = 0, a = 0, ys = 0;
        for (int v = 0; v < q; v++) { u64 c = (Pv[v] >> (z * q)) & ((1ULL << q) - 1);
            if (c) { m += popc(c); a++; ys |= (int)c; } }
        if (!m) return;
        int b = popc(ys);
        Zz += (long)q * (m - 1) - ((long)a * b - m);
    }
    if (Zx > Zy || Zx > Zz) return;                     /* (R2) */
    long Z = Zx + Zy + Zz;
    if (B * n * Z >= A * n * q * k) return;              /* T >= 0 */
    nsurv++;
    u64 U = 0; for (int v = 0; v < q; v++) U |= Pv[v];
    long T = 0;
    for (int v = 0; v < q; v++) { u64 bx = box_of(Pv[v]); T += popc(U & bx & ~Pv[v]); }
#ifdef BREAK_T
    T = 0;   /* negative control: T term dropped */
#endif
    long N = n * Z + 3L * q * T, D = (long)n * q * k;
    if (B * N >= A * D) return;
    nfound++; foundk[k]++;
    if (dumpmode) {
        printf("S %ld %ld %ld", k, N, D);
        for (int v = 0; v < q; v++) for (int c = 0; c < Q2; c++) if (Pv[v] >> c & 1) printf(" %d,%d,%d", v, c % q, c / q);
        printf("\n");
    }
    if (bestDk[k] == 0 || N * bestDk[k] < bestNk[k] * D) { bestNk[k] = N; bestDk[k] = D; }
    if (bestN < 0 || N * bestD < bestN * D) {
        bestN = N; bestD = D; bestK = k; memcpy(bestS, Pv, sizeof(u64) * q);
    }
}

static u64 Pv[8]; static const Pat *ptv[8];
/* (R5) Singleton-Ebenen zuletzt: Abbruch, wenn die restlichen Singletons die noch leeren y- oder
 * z-Ebenen nicht mehr treffen koennen (lochfrei verlangt), oder wenn die Schranke (R4) mit
 * r_lb = sum_v (2m_v - a_v - b_v) + (|S| - |U|) (Teilmenge, beides monoton) schon verletzt ist. */
static void singles(int idx, int from, int rc, int cc, u64 U, long rsum) {
    if (idx == q) { evaluate(Pv, ptv); return; }
    int left = q - idx;
    if (q - popc((u64)rc) > left || q - popc((u64)cc) > left) return;
    if (rprune && !r_ok(rsum)) return;
    for (int c = from; c < Q2; c++) {
        Pv[idx] = 1ULL << c; ptv[idx] = NULL;
        singles(idx + 1, c, rc | 1 << (c % q), cc | 1 << (c / q), U | 1ULL << c, rsum + (long)(U >> c & 1));
    }
}
static void planes(int i, long dsum, long dmin_rest, int prev_idx, long rsum, long rmin_rest) {
    if (i == j_planes) {
        nskel++;
        { u64 U = 0; int rc = 0, cc = 0; long rs = 0, ms = 0;
          for (int v = 0; v < j_planes; v++) { rs += ptv[v]->r; ms += popc(Pv[v]); U |= Pv[v]; rc |= rows_of(Pv[v]); cc |= cols_of(Pv[v]); }
          rs += ms - popc(U);
          singles(j_planes, 0, rc, cc, U, rs); }
        return;
    }
    int m = prof[i];
    long rest = dmin_rest - delta_min(m), rrest = rmin_rest - rmin_of(m);
    if (i == 0) {
        for (int t = 0; t < ccnt[m]; t++) {
            const Pat *p = &clist[m][t];
            if (3 * B * (dsum + p->d + rest) >= A * q * kcur) continue;
            if (rprune && !r_ok(rsum + p->r + rrest)) continue;
            if (topcnt++ % nparts != part) continue;
            if (j_planes > 1) compute_stab(p->P);
            Pv[0] = p->P; ptv[0] = p; planes(1, dsum + p->d, rest, 0, rsum + p->r, rrest);
        }
    } else {
        int start = (i >= 2 && prof[i] == prof[i - 1]) ? prev_idx : 0;
        for (int t = start; t < pcnt[m]; t++) {
            const Pat *p = &plist[m][t];
            if (3 * B * (dsum + p->d + rest) >= A * q * kcur) continue;
            if (rprune && !r_ok(rsum + p->r + rrest)) continue;
            if (i == 1 && !stab_minimal(p->P)) continue;
            Pv[i] = p->P; ptv[i] = p; planes(i + 1, dsum + p->d, rest, t, rsum + p->r, rrest);
        }
    }
}
static long nprof = 0;
static void profiles(int i, int maxm, long ksum, long dmin, long rmn) {
    if (ksum == kcur) {
        if (i > q) return;
        j_planes = i; nprof++;
        long before = nsets;
        planes(0, 0, dmin, 0, 0, rmn);
        {   /* Fortschrittszeile (auch im dump-Modus; kanon_kat liest nur Zeilen "S ...") */
            printf("  k=%ld profile", kcur); for (int t = 0; t < i; t++) printf(" %d", prof[t]);
            printf(" (+%d singletons): sets %ld\n", q - i, nsets - before); fflush(stdout);
        }
        return;
    }
    if (i == q) return;
    for (int m = (maxm < (int)(kcur - ksum) + 1 ? maxm : (int)(kcur - ksum) + 1); m >= 2; m--) {
        long d = dmin + delta_min(m);
        if (3 * B * d >= A * q * kcur) continue;
        if (rprune && !r_ok(rmn + rmin_of(m))) continue;
        prof[i] = m; profiles(i + 1, m, ksum + m - 1, d, rmn + rmin_of(m));
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: enum_skel q a b [count]\n"); return 1; }
    q = atoi(argv[1]); A = atol(argv[2]); B = atol(argv[3]);
    countonly = argc > 4 && argv[4][0] == 'c';
    dumpmode = argc > 4 && argv[4][0] == 'd';
    if (argc > 6) { part = atol(argv[5]); nparts = atol(argv[6]); }
    if (argc > 7) rprune = atoi(argv[7]);
    Q2 = q * q; n = q + 2;
    for (int y = 0; y < q; y++) { rowmask_cells[y] = 0; for (int z = 0; z < q; z++) rowmask_cells[y] |= 1ULL << (z * q + y); }
    for (int z = 0; z < q; z++) colmask_cells[z] = ((1ULL << q) - 1) << (z * q);
    gen_perms();
    long cK = 3L * (q + 1) * B - 2L * q * A;
    long KMAX;
    if (cK > 0) { KMAX = (3L * q * (q - 1) * B - 1) / cK; } else { fprintf(stderr, "threshold too large for (R1)\n"); return 1; }
    long dmax = (A * q * KMAX - 1) / (3 * B);          /* 3 B delta < A q k */
    int mmax = (int)(KMAX + 1 < Q2 ? KMAX + 1 : Q2);   /* a plane has m <= k + 1 */
    printf("q=%d threshold %ld/%ld: KMAX=%ld, max plane delta %ld, plane sizes 2..%d, rprune %d\n", q, A, B, KMAX, dmax, mmax, rprune);
    for (int m = 2; m <= mmax; m++) {
        if (delta_min(m) > dmax) { pcnt[m] = ccnt[m] = 0; plist[m] = clist[m] = NULL; printf("  size %d: excluded (delta_min %ld)\n", m, delta_min(m)); continue; }
        build_lists(m, dmax); printf("  size %d: %d patterns, %d canonical\n", m, pcnt[m], ccnt[m]);
    }
    fflush(stdout);
    for (kcur = 1; kcur <= KMAX; kcur++) profiles(0, mmax, 0, 0, 0);
    for (int k = 1; k <= KMAX; k++) if (foundk[k]) printf("k=%d: %ld sets with rho < %ld/%ld, min %ld/%ld\n", k, foundk[k], A, B, bestNk[k], bestDk[k]);
    printf("part %ld/%ld ", part, nparts);
    printf("profiles %ld skeletons %ld sets %ld survivors(Z) %ld found(rho<%ld/%ld) %ld\n", nprof, nskel, nsets, nsurv, A, B, nfound);
    if (bestN >= 0) {
        printf("min rho found = %ld/%ld at k=%ld; x-planes:", bestN, bestD, bestK);
        for (int v = 0; v < q; v++) { printf(" ["); for (int c = 0; c < Q2; c++) if (bestS[v] >> c & 1) printf("(%d,%d)", c % q, c / q); printf("]"); }
        printf("\n");
    } else printf("no S with rho < %ld/%ld\n", A, B);
    return 0;
}
