/*
 * nopt.c - post-optimisation of a covering array by row deletion with tabu repair.
 *
 * Own implementation (no foreign code). Method: Nayeri-Colbourn-Konjevod style
 * post-optimisation (delete one row, repair), repair by Nurmela-style tabu search on
 * single entries: pick a random uncovered t-tuple, consider every row that differs from
 * it in exactly one of the t columns, change that entry; choose the best non-tabu move
 * (aspiration if it reaches a new best), ties at random.
 *
 * Usage:
 *   nopt -i in.txt -t T -v V -o outdir [-s seed] [--target-n N] [--stage-iters I]
 *        [--time S] [--tenure L] [--noise p] [--tag name] [--resume ckpt.txt]
 * --weight: breakout weights; a move is scored by the weights of the tuples it uncovers and
 *   covers; after a step without weighted gain every uncovered tuple gains weight 1.
 * --noise p: with probability p a step takes a random one-entry move (WalkSAT-style noise).
 * The input may have uncovered tuples (resume); it is first repaired at its own N.
 * Each time an N is reached, outdir/<tag>_CA_<N>.txt is written. A checkpoint of the
 * current state is written every 60 s to outdir/<tag>_ckpt.txt; one log line per stage
 * goes to stdout: "STAGE N status iters seconds best_unc".
 * Determinism: every decision depends only on the seed and on iteration counts; the time
 * limit only stops the run. So a run with --target-n and the same seed is reproducible.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

static int T, V, K, N, NMAX;
static int NS;            /* number of column sets */
static int VT;            /* V^T */
static int *sets;         /* NS*T columns */
static int *colsets;      /* for column c: list of (set, pos) */
static int *ncolsets;
static int MAXCS;
static int *powv;
static uint16_t *cnt;     /* NS*VT */
static int *unc_list, *unc_pos, unc;
static unsigned char *A;  /* NMAX*K */
static long long *tabu;   /* NMAX*K: iteration until which entry is tabu */
static int *wgt;          /* NS*VT tuple weights (breakout), 1 if --weight is off */
static int useweight;

static uint64_t rng_s[2];
static uint64_t rnext(void) {
    uint64_t s1 = rng_s[0]; const uint64_t s0 = rng_s[1];
    rng_s[0] = s0; s1 ^= s1 << 23;
    rng_s[1] = s1 ^ s0 ^ (s1 >> 17) ^ (s0 >> 26);
    return rng_s[1] + s0;
}
static int rint_(int n) { return (int)(rnext() % (uint64_t)n); }

static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + ts.tv_nsec * 1e-9; }

static void unc_add(int key) { unc_pos[key] = unc; unc_list[unc++] = key; }
static void unc_del(int key) { int p = unc_pos[key]; int last = unc_list[--unc]; unc_list[p] = last; unc_pos[last] = p; unc_pos[key] = -1; }

static int tidx(int s, const unsigned char *row) {
    int x = 0; for (int i = 0; i < T; i++) x += row[sets[s * T + i]] * powv[i]; return x;
}

static void row_add(int r) {
    unsigned char *row = A + (size_t)r * K;
    for (int s = 0; s < NS; s++) { int key = s * VT + tidx(s, row); if (cnt[key]++ == 0) unc_del(key); }
}
static void row_remove(int r) {
    unsigned char *row = A + (size_t)r * K;
    for (int s = 0; s < NS; s++) { int key = s * VT + tidx(s, row); if (--cnt[key] == 0) unc_add(key); }
}
/* change entry (r,c) to b, updating counts */
static void set_entry(int r, int c, int b) {
    unsigned char *row = A + (size_t)r * K; int a = row[c]; if (a == b) return;
    for (int j = 0; j < ncolsets[c]; j++) {
        int s = colsets[(c * MAXCS + j) * 2], p = colsets[(c * MAXCS + j) * 2 + 1];
        int o = s * VT + tidx(s, row), n = o + (b - a) * powv[p];
        if (--cnt[o] == 0) unc_add(o);
        if (cnt[n]++ == 0) unc_del(n);
    }
    row[c] = (unsigned char)b;
}
static int delta_entry(int r, int c, int b) {
    unsigned char *row = A + (size_t)r * K; int a = row[c]; int d = 0;
    for (int j = 0; j < ncolsets[c]; j++) {
        int s = colsets[(c * MAXCS + j) * 2], p = colsets[(c * MAXCS + j) * 2 + 1];
        int o = s * VT + tidx(s, row), n = o + (b - a) * powv[p];
        if (cnt[o] == 1) d += wgt[o];
        if (cnt[n] == 0) d -= wgt[n];
    }
    return d;
}
static void rebuild(void) {
    memset(cnt, 0, sizeof(uint16_t) * NS * VT); unc = 0;
    for (int key = 0; key < NS * VT; key++) unc_add(key);
    for (int r = 0; r < N; r++) row_add(r);
}
static void write_array(const char *path) {
    FILE *f = fopen(path, "w"); if (!f) { perror(path); exit(1); }
    for (int r = 0; r < N; r++) { for (int c = 0; c < K; c++) fprintf(f, c ? " %d" : "%d", A[(size_t)r * K + c]); fputc('\n', f); }
    fclose(f);
}
/* number of tuples covered only by row r */
static int unique_cov(int r) {
    unsigned char *row = A + (size_t)r * K; int u = 0;
    for (int s = 0; s < NS; s++) if (cnt[s * VT + tidx(s, row)] == 1) u++;
    return u;
}

int main(int argc, char **argv) {
    const char *in = NULL, *outdir = ".", *tag = "run", *resume = NULL;
    unsigned long long seed = 1; int target = 0; long long stage_iters = 2000000; double tlimit = 600; int tenure = 4; double noise = 0;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "-i")) in = argv[++i];
        else if (!strcmp(argv[i], "-t")) T = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-v")) V = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-o")) outdir = argv[++i];
        else if (!strcmp(argv[i], "-s")) seed = strtoull(argv[++i], 0, 10);
        else if (!strcmp(argv[i], "--target-n")) target = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--stage-iters")) stage_iters = atoll(argv[++i]);
        else if (!strcmp(argv[i], "--time")) tlimit = atof(argv[++i]);
        else if (!strcmp(argv[i], "--tenure")) tenure = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--tag")) tag = argv[++i];
        else if (!strcmp(argv[i], "--noise")) noise = atof(argv[++i]);
        else if (!strcmp(argv[i], "--weight")) useweight = 1;
        else if (!strcmp(argv[i], "--resume")) resume = argv[++i];
        else { fprintf(stderr, "unknown arg %s\n", argv[i]); return 2; }
    }
    if (resume) in = resume;
    if (!in || T < 2 || V < 2) { fprintf(stderr, "usage: see source\n"); return 2; }
    /* read */
    FILE *f = fopen(in, "r"); if (!f) { perror(in); return 1; }
    int cap = 1024; int *buf = malloc(sizeof(int) * cap); int nv = 0; K = 0; N = 0;
    char line[1 << 16];
    while (fgets(line, sizeof line, f)) {
        int kk = 0; char *p = line, *e;
        for (;;) { long x = strtol(p, &e, 10); if (e == p) break; if (nv == cap) { cap *= 2; buf = realloc(buf, sizeof(int) * cap); } buf[nv++] = (int)x; kk++; p = e; }
        if (!kk) continue; if (!K) K = kk; else if (kk != K) { fprintf(stderr, "ragged\n"); return 1; } N++;
    }
    fclose(f);
    NMAX = N;
    A = malloc((size_t)NMAX * K); for (int i = 0; i < nv; i++) { if (buf[i] < 0 || buf[i] >= V) { fprintf(stderr, "bad symbol\n"); return 1; } A[i] = (unsigned char)buf[i]; }
    free(buf);
    rng_s[0] = seed * 0x9E3779B97F4A7C15ULL + 1; rng_s[1] = (seed + 7) * 0xBF58476D1CE4E5B9ULL + 3; for (int i = 0; i < 20; i++) rnext();
    /* column sets */
    powv = malloc(sizeof(int) * (T + 1)); powv[0] = 1; for (int i = 1; i <= T; i++) powv[i] = powv[i - 1] * V; VT = powv[T];
    int idx[16]; for (int i = 0; i < T; i++) idx[i] = i;
    NS = 0; int scap = 64; sets = malloc(sizeof(int) * T * scap);
    for (;;) {
        if (NS == scap) { scap *= 2; sets = realloc(sets, sizeof(int) * T * scap); }
        memcpy(sets + NS * T, idx, sizeof(int) * T); NS++;
        int i = T - 1; while (i >= 0 && idx[i] == K - T + i) i--; if (i < 0) break; idx[i]++; for (int j = i + 1; j < T; j++) idx[j] = idx[j - 1] + 1;
    }
    MAXCS = 0; ncolsets = calloc(K, sizeof(int));
    for (int s = 0; s < NS; s++) for (int i = 0; i < T; i++) ncolsets[sets[s * T + i]]++;
    for (int c = 0; c < K; c++) if (ncolsets[c] > MAXCS) MAXCS = ncolsets[c];
    colsets = malloc(sizeof(int) * 2 * K * MAXCS); memset(ncolsets, 0, sizeof(int) * K);
    for (int s = 0; s < NS; s++) for (int i = 0; i < T; i++) { int c = sets[s * T + i]; int j = ncolsets[c]++; colsets[(c * MAXCS + j) * 2] = s; colsets[(c * MAXCS + j) * 2 + 1] = i; }
    cnt = malloc(sizeof(uint16_t) * NS * VT); unc_list = malloc(sizeof(int) * NS * VT); unc_pos = malloc(sizeof(int) * NS * VT);
    tabu = calloc((size_t)NMAX * K, sizeof(long long));
    wgt = malloc(sizeof(int) * NS * VT); for (int i = 0; i < NS * VT; i++) wgt[i] = 1;
    rebuild();
    fprintf(stderr, "read N=%d k=%d t=%d v=%d sets=%d unc=%d seed=%llu tenure=%d noise=%g weight=%d stage_iters=%lld\n", N, K, T, V, NS, unc, seed, tenure, noise, useweight, stage_iters);

    unsigned char *best = malloc((size_t)NMAX * K); int bestN = -1;
    if (unc == 0) { bestN = N; memcpy(best, A, (size_t)N * K); }
    double t0 = now(), tck = t0; long long it = 0;
    int *cand_r = malloc(sizeof(int) * NMAX), *cand_c = malloc(sizeof(int) * NMAX);
    char path[4096];
    int stage_fail = 0;
    for (;;) {
        if (unc == 0) {
            if (bestN != N) { bestN = N; memcpy(best, A, (size_t)N * K); snprintf(path, sizeof path, "%s/%s_CA_%d.txt", outdir, tag, N); write_array(path); }
            if (target && N <= target) { printf("DONE target %d reached\n", N); break; }
            /* delete a row with the fewest uniquely covered tuples (ties at random) */
            int bu = 1 << 30, br = -1, nt = 0;
            for (int r = 0; r < N; r++) { int u = unique_cov(r); if (u < bu) { bu = u; br = r; nt = 1; } else if (u == bu && rint_(++nt) == 0) br = r; }
            if (stage_fail) br = rint_(N); /* after a failed stage: random row */
            row_remove(br);
            memmove(A + (size_t)br * K, A + (size_t)(N - 1) * K, K); /* move last row into the gap */
            /* counts are per tuple, not per row: no update needed for the move */
            N--;
            memset(tabu, 0, sizeof(long long) * NMAX * K);
            for (int q = 0; q < NS * VT; q++) wgt[q] = 1;
            fprintf(stderr, "delete -> N=%d unc=%d (row %d covered %d alone)\n", N, unc, br, bu);
        }
        long long sit = 0; int sbest = unc; double ts = now();
        while (unc > 0 && sit < stage_iters) {
            it++; sit++;
            int key = unc_list[rint_(unc)]; int s = key / VT, x = key % VT;
            int tv[16]; for (int i = 0; i < T; i++) { tv[i] = x % V; x /= V; }
            int bd = 1 << 30, nc = 0;
            for (int r = 0; r < N; r++) {
                unsigned char *row = A + (size_t)r * K; int diff = 0, dc = -1;
                for (int i = 0; i < T; i++) if (row[sets[s * T + i]] != tv[i]) { diff++; dc = i; if (diff > 1) break; }
                if (diff != 1) continue;
                int c = sets[s * T + dc]; int d = delta_entry(r, c, tv[dc]);
                int istabu = tabu[(size_t)r * K + c] > it;
                if (istabu && (useweight || !(unc + d < sbest))) continue; /* aspiration only unweighted */
                if (d < bd) { bd = d; nc = 0; }
                if (d == bd) { cand_r[nc] = r; cand_c[nc] = dc; nc++; }
            }
            if (noise > 0 && (rnext() >> 11) * (1.0 / 9007199254740992.0) < noise) { /* random walk step: any row one entry away */
                int nr = 0;
                for (int r = 0; r < N; r++) {
                    unsigned char *row = A + (size_t)r * K; int diff = 0, dc = -1;
                    for (int i = 0; i < T; i++) if (row[sets[s * T + i]] != tv[i]) { diff++; dc = i; if (diff > 1) break; }
                    if (diff == 1) { cand_r[nr] = r; cand_c[nr] = dc; nr++; }
                }
                if (nr) nc = nr;
            }
            if (nc == 0) { /* no single-entry move: change a random row fully to the tuple */
                int r = rint_(N);
                for (int i = 0; i < T; i++) { int c = sets[s * T + i]; set_entry(r, c, tv[i]); tabu[(size_t)r * K + c] = it + tenure; }
            } else {
                int j = rint_(nc); int r = cand_r[j], c = sets[s * T + cand_c[j]];
                set_entry(r, c, tv[cand_c[j]]); tabu[(size_t)r * K + c] = it + tenure;
            }
            if (useweight && bd >= 0) for (int q = 0; q < unc; q++) wgt[unc_list[q]]++; /* breakout */
            if (unc < sbest) sbest = unc;
            if ((sit & 1023) == 0) {
                double tn = now();
                if (tn - tck > 60) { tck = tn; snprintf(path, sizeof path, "%s/%s_ckpt.txt", outdir, tag); write_array(path); }
                if (tn - t0 > tlimit) break;
            }
        }
        double el = now() - ts;
        printf("STAGE %d %s %lld %.2f %d\n", N, unc == 0 ? "OK" : "FAIL", sit, el, unc == 0 ? 0 : sbest);
        fflush(stdout);
        if (now() - t0 > tlimit && unc > 0) { printf("TIMEOUT at N=%d best_unc=%d; best CA N=%d\n", N, sbest, bestN); break; }
        if (unc > 0) { /* stage failed: back to the best CA and try another row */
            stage_fail = 1;
            if (bestN < 0) { printf("no CA reached\n"); break; }
            N = bestN; memcpy(A, best, (size_t)N * K); rebuild();
        } else stage_fail = 0;
    }
    printf("END bestN=%d iters=%lld seconds=%.2f\n", bestN, it, now() - t0);
    snprintf(path, sizeof path, "%s/%s_ckpt.txt", outdir, tag); write_array(path);
    return 0;
}
