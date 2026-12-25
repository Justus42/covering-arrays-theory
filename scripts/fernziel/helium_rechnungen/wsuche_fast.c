/* wsuche_fast.c -- Accelerated Satz W exhaustive search for commutative presemifields (p=3, n<=6, q<=729).
 *
 * Implements the exact same algorithm and normalization as scripts/fernziel/staerke5_s/wsuche.c:
 *   - M(e_0) = 0 (unique coset representative of S = {B(., c)})
 *   - DFS over M(e_1), ..., M(e_{n-1})
 *   - Level i checks d = u + e_i (for p=3, jmax=1), marks pair {x, x+d} with B(x,d) = -(Q(d) + M(d))
 *
 * Speedups over wsuche.c (exact, zero loss of completeness):
 *   1. No malloc/free inside recursion (preallocated per-thread stacks).
 *   2. uint16_t tables (fits comfortably in L2/L3 cache for q=729).
 *   3. uint64_t[12] bitset for `used` (96 bytes in L1).
 *   4. At level i = n - 2 (level 4 for q = 729, which accounts for >99% of all nodes):
 *      instead of testing all 729 values of m individually against `used`,
 *      use a compact `used_list[base-1]` (80 points at level 4) for the first K values
 *      of u to mark forbidden m directly into a 96-byte `alive` bitset, then test only
 *      surviving m via __builtin_ctzll!
 *   5. Optional AUT_M1 filter ONLY when explicitly requested via env var (default OFF: full search).
 *
 * Usage: wsuche_fast p n table_file [threads]
 * Env: TEIL=i/K (restrict level 1 m to m % K == i)
 *      KFILTER=K (number of u values used in alive-bitset prefilter at level n-2; default 6)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <time.h>

#define MAXW 16

static int p, n, q, PW[24], NWORDS;
static uint16_t *ADDT, *SUBT, *NEGT, *BT, *INV, *QV;
static uint16_t *BNEG;   /* BNEG[d*q + z] = neg(B(z, d)) */
static uint16_t *BNEGD;  /* BNEGD[d*q + z] = neg(B(z - d, d)) */
static int NTH = 4, TEIL_I = 0, TEIL_K = 1, KFILTER = 6;

static int *ERG = NULL, nerg = 0;
static pthread_mutex_t mx = PTHREAD_MUTEX_INITIALIZER;

typedef struct {
    int tid, nth;
    long knoten, funde;
    long ke[24];
    uint16_t *M;
    uint16_t *ulist;
    uint64_t used[MAXW];
    char pad[64];
} Arb;

static inline int btest(const uint64_t *bs, int x) { return (int)((bs[x >> 6] >> (x & 63)) & 1ULL); }
static inline void bset(uint64_t *bs, int x) { bs[x >> 6] |= (1ULL << (x & 63)); }
static inline void bclr(uint64_t *bs, int x) { bs[x >> 6] &= ~(1ULL << (x & 63)); }

static int fasern_ok(const int *mb, int *einzel) {
    int *Mv = calloc(q, sizeof(int)), *cnt = calloc(q, sizeof(int)), ok = 1, e = 0;
    for (int x = 1; x < q; x++) {
        int r = 0, y = x;
        for (int t = 0; t < n; t++) {
            int c = y % p; y /= p;
            for (int k = 0; k < c; k++) r = ADDT[r * q + mb[t]];
        }
        Mv[x] = r;
    }
    for (int x = 0; x < q; x++) cnt[ADDT[QV[x] * q + Mv[x]]]++;
    for (int v = 0; v < q; v++) { if (cnt[v] > 2) ok = 0; if (cnt[v] == 1) e++; }
    free(Mv); free(cnt); *einzel = e; return ok && e == 1;
}

static inline int setze_p3(Arb *A, int i, int m, int *stack) {
    int ns = 0, base = PW[i];
    uint16_t *M = A->M;
    uint64_t *used = A->used;
    const uint16_t *row_m = &ADDT[m * q];
    for (int u = 0; u < base; u++) {
        int d = u + base;
        int w = NEGT[ADDT[QV[d] * q + row_m[M[u]]]];
        int x = INV[(size_t)d * q + w];
        int y = ADDT[x * q + d];
        if (btest(used, x) || btest(used, y)) {
            for (int s = 0; s < ns; s++) bclr(used, stack[s]);
            return -1;
        }
        bset(used, x); stack[ns++] = x;
        bset(used, y); stack[ns++] = y;
    }
    int m2 = ADDT[m * q + m];
    const uint16_t *row_m2 = &ADDT[m2 * q];
    for (int u = 0; u < base; u++) {
        M[u + base] = row_m[M[u]];
        M[u + 2 * base] = row_m2[M[u]];
    }
    return ns;
}

static void tiefe_final(Arb *A, int base, int ucnt) {
    /* Level i = n - 1 (last level, e.g. level 5 for q = 729): just check existence */
    uint16_t *M = A->M;
    uint64_t *used = A->used;
    int i = n - 1;
    int c_u[256];
    for (int u = 0; u < base; u++) c_u[u] = NEGT[ADDT[QV[u + base] * q + M[u]]];

    /* Build alive bitset using KFILTER values of u (fast exact prefilter!) */
    uint64_t alive[MAXW];
    for (int w = 0; w < NWORDS; w++) alive[w] = ~0ULL;
    if (q & 63) alive[NWORDS - 1] = (1ULL << (q & 63)) - 1ULL;

    int kf = KFILTER;
    if (kf > base) kf = base;
    /* Use ulist of length ucnt */
    const uint16_t *ul = A->ulist;
    for (int u = 0; u < kf; u++) {
        int d = u + base;
        int cu = c_u[u];
        const uint16_t *bn = &BNEG[(size_t)d * q];
        const uint16_t *bnd = &BNEGD[(size_t)d * q];
        const uint16_t *add_cu = &ADDT[(size_t)cu * q];
        for (int k = 0; k < ucnt; k++) {
            int z = ul[k];
            int m1 = add_cu[bn[z]];
            int m2 = add_cu[bnd[z]];
            alive[m1 >> 6] &= ~(1ULL << (m1 & 63));
            alive[m2 >> 6] &= ~(1ULL << (m2 & 63));
        }
    }
    for (int w = 0; w < NWORDS; w++) {
        uint64_t bits = alive[w];
        while (bits) {
            int b = __builtin_ctzll(bits);
            bits &= bits - 1;
            int m = (w << 6) + b;
            A->knoten++;
            A->ke[i]++;
            const uint16_t *sub_m = &SUBT[(size_t)m * q]; /* wait: c_u - m = ADDT[cu][neg(m)] */
            int nm = NEGT[m];
            const uint16_t *add_nm = &ADDT[(size_t)nm * q];
            int ok = 1, ns = 0;
            int fstack[1024];
            for (int u = 0; u < base; u++) {
                int d = u + base;
                int ww = add_nm[c_u[u]];
                int x = INV[(size_t)d * q + ww];
                int y = ADDT[x * q + d];
                if (btest(used, x) || btest(used, y)) { ok = 0; break; }
                bset(used, x); fstack[ns++] = x;
                bset(used, y); fstack[ns++] = y;
            }
            for (int s = 0; s < ns; s++) bclr(used, fstack[s]);
            (void)sub_m;
            if (ok) {
                A->funde++;
                M[PW[i]] = (uint16_t)m;
                pthread_mutex_lock(&mx);
                ERG = realloc(ERG, sizeof(int) * (nerg + 1) * n);
                for (int t = 0; t < n; t++) ERG[nerg * n + t] = M[PW[t]];
                nerg++;
                pthread_mutex_unlock(&mx);
            }
        }
    }
}

static void tiefe_penult(Arb *A, int i, int base, int ucnt) {
    /* Level i = n - 2 (level 4 for q = 729): >99% of nodes!
     * Prefilter m using alive bitset against ulist[0..ucnt-1]. */
    uint16_t *M = A->M;
    uint64_t *used = A->used;
    uint16_t *ul = A->ulist;
    int c_u[256];
    for (int u = 0; u < base; u++) c_u[u] = NEGT[ADDT[QV[u + base] * q + M[u]]];

    uint64_t alive[MAXW];
    for (int w = 0; w < NWORDS; w++) alive[w] = ~0ULL;
    if (q & 63) alive[NWORDS - 1] = (1ULL << (q & 63)) - 1ULL;

    int kf = KFILTER;
    if (kf > base) kf = base;
    for (int u = 0; u < kf; u++) {
        int d = u + base;
        int cu = c_u[u];
        const uint16_t *bn = &BNEG[(size_t)d * q];
        const uint16_t *bnd = &BNEGD[(size_t)d * q];
        const uint16_t *add_cu = &ADDT[(size_t)cu * q];
        for (int k = 0; k < ucnt; k++) {
            int z = ul[k];
            int m1 = add_cu[bn[z]];
            int m2 = add_cu[bnd[z]];
            alive[m1 >> 6] &= ~(1ULL << (m1 & 63));
            alive[m2 >> 6] &= ~(1ULL << (m2 & 63));
        }
        /* Early exit if no m survives! */
        if ((u & 3) == 3 || u == kf - 1) {
            uint64_t any = 0;
            for (int w = 0; w < NWORDS; w++) any |= alive[w];
            if (!any) { A->ke[i] += q; return; }
        }
    }
    int stack[512];
    int survived_all_kf = 0;
    for (int w = 0; w < NWORDS; w++) {
        uint64_t bits = alive[w];
        while (bits) {
            int b = __builtin_ctzll(bits);
            bits &= bits - 1;
            int m = (w << 6) + b;
            survived_all_kf++;
            int nm = NEGT[m];
            const uint16_t *add_nm = &ADDT[(size_t)nm * q];
            int ns = 0, ok = 1;
            /* Check all u=0..base-1 (also catches self-collisions inside u=0..base-1) */
            for (int u = 0; u < base; u++) {
                int d = u + base;
                int ww = add_nm[c_u[u]];
                int x = INV[(size_t)d * q + ww];
                int y = ADDT[x * q + d];
                if (btest(used, x) || btest(used, y)) { ok = 0; break; }
                bset(used, x); stack[ns++] = x;
                bset(used, y); stack[ns++] = y;
            }
            if (ok) {
                /* Extend M and ulist for final level */
                int m2 = ADDT[m * q + m];
                const uint16_t *row_m = &ADDT[(size_t)m * q];
                const uint16_t *row_m2 = &ADDT[(size_t)m2 * q];
                for (int u = 0; u < base; u++) {
                    M[u + base] = row_m[M[u]];
                    M[u + 2 * base] = row_m2[M[u]];
                }
                int ucnt2 = ucnt;
                for (int s = 0; s < ns; s++) ul[ucnt2++] = (uint16_t)stack[s];
                tiefe_final(A, base * 3, ucnt2);
            }
            for (int s = 0; s < ns; s++) bclr(used, stack[s]);
        }
    }
    A->ke[i] += q;
    A->knoten += survived_all_kf;
}

static void tiefe(Arb *A, int i, int ucnt) {
    int base = PW[i];
    if (i == n - 2 && i >= 2 && p == 3) {
        tiefe_penult(A, i, base, ucnt);
        return;
    }
    int stack[1024];
    for (int m = 0; m < q; m++) {
        if (i == 1 && ((m / TEIL_K) % A->nth != A->tid || m % TEIL_K != TEIL_I)) continue;
        A->knoten++;
        A->ke[i]++;
        int ns = setze_p3(A, i, m, stack);
        if (ns < 0) continue;
        int ucnt2 = ucnt;
        for (int s = 0; s < ns; s++) A->ulist[ucnt2++] = (uint16_t)stack[s];
        if (i + 1 == n) {
            A->funde++;
            pthread_mutex_lock(&mx);
            ERG = realloc(ERG, sizeof(int) * (nerg + 1) * n);
            for (int t = 0; t < n; t++) ERG[nerg * n + t] = A->M[PW[t]];
            nerg++;
            pthread_mutex_unlock(&mx);
        } else {
            tiefe(A, i + 1, ucnt2);
        }
        for (int s = 0; s < ns; s++) bclr(A->used, stack[s]);
    }
}

static void *lauf(void *arg) {
    Arb *A = arg;
    A->M = calloc(q, sizeof(uint16_t));
    A->ulist = calloc(q, sizeof(uint16_t));
    memset(A->used, 0, sizeof A->used);
    int stack[16];
    int ns = setze_p3(A, 0, 0, stack);
    if (ns < 0) { fprintf(stderr, "Q nicht 2-zu-1?\n"); return NULL; }
    for (int s = 0; s < ns; s++) A->ulist[s] = (uint16_t)stack[s];
    tiefe(A, 1, ns);
    free(A->M); free(A->ulist);
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: wsuche_fast p n table_file [threads]\n"); return 2; }
    p = atoi(argv[1]); n = atoi(argv[2]);
    if (p != 3) { fprintf(stderr, "wsuche_fast nur fuer p = 3\n"); return 2; }
    PW[0] = 1; for (int i = 1; i <= n; i++) PW[i] = PW[i - 1] * p;
    q = PW[n];
    if (q > MAXW * 64) { fprintf(stderr, "q zu gross\n"); return 2; }
    NWORDS = (q + 63) >> 6;
    if (argc > 4) NTH = atoi(argv[4]);
    { const char *t = getenv("TEIL"); if (t && sscanf(t, "%d/%d", &TEIL_I, &TEIL_K) == 2) printf("Teillauf %d/%d\n", TEIL_I, TEIL_K); }
    { const char *kf = getenv("KFILTER"); if (kf) KFILTER = atoi(kf); }

    FILE *fp = fopen(argv[3], "r"); if (!fp) { perror(argv[3]); return 1; }
    BT = malloc((size_t)q * q * sizeof(uint16_t));
    for (long i = 0; i < (long)q * q; i++) {
        int val; if (fscanf(fp, "%d", &val) != 1) { fprintf(stderr, "Tafel zu kurz\n"); return 1; }
        BT[i] = (uint16_t)val;
    }
    fclose(fp);

    ADDT = malloc((size_t)q * q * sizeof(uint16_t));
    SUBT = malloc((size_t)q * q * sizeof(uint16_t));
    NEGT = malloc((size_t)q * sizeof(uint16_t));
    for (int a = 0; a < q; a++) {
        int r = 0, x = a;
        for (int i = 0; i < n; i++) { r += ((p - x % p) % p) * PW[i]; x /= p; }
        NEGT[a] = (uint16_t)r;
    }
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
        int r = 0, x = a, y = b;
        for (int i = 0; i < n; i++) { r += ((x % p + y % p) % p) * PW[i]; x /= p; y /= p; }
        ADDT[(size_t)a * q + b] = (uint16_t)r;
    }
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++)
        SUBT[(size_t)a * q + b] = ADDT[(size_t)a * q + NEGT[b]];

    int komm = 1, biadd = 1, planar = 1;
    for (int x = 0; x < q; x++) for (int y = 0; y < q; y++) if (BT[(size_t)x * q + y] != BT[(size_t)y * q + x]) komm = 0;
    for (int x = 0; x < q && biadd; x++) for (int t = 0; t < n; t++) for (int y = 0; y < q; y++)
        if (BT[(size_t)x * q + ADDT[(size_t)y * q + PW[t]]] != ADDT[(size_t)BT[(size_t)x * q + y] * q + BT[(size_t)x * q + PW[t]]]) { biadd = 0; break; }

    INV = malloc((size_t)q * q * sizeof(uint16_t));
    BNEG = malloc((size_t)q * q * sizeof(uint16_t));
    BNEGD = malloc((size_t)q * q * sizeof(uint16_t));
    for (int d = 1; d < q; d++) {
        for (int w = 0; w < q; w++) INV[(size_t)d * q + w] = 0xffff;
        for (int x = 0; x < q; x++) {
            int w = BT[(size_t)x * q + d];
            if (INV[(size_t)d * q + w] != 0xffff) planar = 0;
            INV[(size_t)d * q + w] = (uint16_t)x;
            BNEG[(size_t)d * q + x] = NEGT[w];
            int xd = SUBT[(size_t)x * q + d];
            BNEGD[(size_t)d * q + x] = NEGT[BT[(size_t)xd * q + d]];
        }
    }
    QV = malloc((size_t)q * sizeof(uint16_t));
    for (int x = 0; x < q; x++) {
        int bxx = BT[(size_t)x * q + x];
        QV[x] = ADDT[(size_t)bxx * q + bxx]; /* (p+1)/2 = 2 */
    }
    printf("tafel %s: q = %d, kommutativ %d, biadditiv %d, planar %d\n", argv[3], q, komm, biadd, planar);
    if (!komm || !biadd || !planar) { printf("  Fehler 1\n"); return 1; }

    time_t w0 = time(NULL); clock_t t0 = clock();
    pthread_t th[64]; Arb A[64]; memset(A, 0, sizeof A);
    for (int t = 0; t < NTH; t++) { A[t].tid = t; A[t].nth = NTH; pthread_create(&th[t], NULL, lauf, &A[t]); }
    long kn = 0, ke[24] = {0};
    for (int t = 0; t < NTH; t++) {
        pthread_join(th[t], NULL);
        kn += A[t].knoten;
        for (int i = 0; i < 24; i++) ke[i] += A[t].ke[i];
    }
    int nur0 = 1, schlecht = 0, e0;
    for (int f = 0; f < nerg; f++) {
        int z = 1; for (int t = 0; t < n; t++) if (ERG[f * n + t]) z = 0;
        if (!z) nur0 = 0;
        if (!fasern_ok(&ERG[f * n], &e0)) schlecht++;
    }
    int null[24] = {0}; if (!fasern_ok(null, &e0)) schlecht++;
    srand(12345);
    for (int r = 0; r < 20; r++) {
        int c = rand() % q, mb[24];
        for (int t = 0; t < n; t++) mb[t] = BT[(size_t)PW[t] * q + c];
        if (!fasern_ok(mb, &e0)) schlecht++;
    }
    if (TEIL_K > 1) {
        printf("  TEILFUNDE %d (davon M = 0: %d)\n", nerg, nerg == 1 && nur0 ? 1 : 0);
        for (int f = 0; f < nerg; f++) { printf("  FUND"); for (int t = 0; t < n; t++) printf(" %d", ERG[f * n + t]); printf("\n"); }
    } else {
        printf("  Funde mit M(e_0) = 0: %d, davon M = 0: %s; |C(Q)| = %ld; Satz W: %s\n",
               nerg, nerg >= 1 && nur0 ? "ja" : "nein", (long)nerg * q, (nerg == 1 && nur0) ? "gilt" : "verletzt");
    }
    printf("  Nachpruefung: Funde einzeln 2-zu-1, Q 2-zu-1, 20 Stichproben B(.,c) 2-zu-1: %s\n", schlecht ? "FEHLER" : "ok");
    printf("  Fehler %d\n", schlecht);
    fprintf(stderr, "  Knoten(filter-survived) %ld, ke:", kn);
    for (int i = 1; i < n; i++) fprintf(stderr, " %ld", ke[i]);
    fprintf(stderr, ", KFILTER=%d, CPU %.2f s, Wand %ld s\n", KFILTER, (double)(clock() - t0) / CLOCKS_PER_SEC, (long)(time(NULL) - w0));
    return 0;
}
