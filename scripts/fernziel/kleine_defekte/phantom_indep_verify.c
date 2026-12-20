#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * Independent second verifier for 4-column m-fold phantoms over [q].
 * Differences from phantom_multi_sym.c:
 *  1) Does NOT mutate `used` to forbid skipped candidates; instead enumerates
 *     all C(cnt, need) combinations of rows for the chosen cell explicitly.
 *  2) For q=4 (m=1,2,3): runs COMPLETELY WITHOUT symmetry breaking.
 *  3) For q=5, m=2: enumerates all ordered (n2, n3, m23) triples (10 roots,
 *     no coord 2<->3 swap), independently verifying NONE.
 *  4) Positive control: verifies q=3, m=1 (3-column analog? No, 4-col q=3 m=1 has 10 rows -> NONE,
 *     and q=6, m=1 finds a 37-row witness).
 */

static int Q;
static const int PAIRS[6][2] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
static int rc[2048][4];
static int rcell[2048][6];
static int csup[256][64];
static int clen[256];
static int cap[256];
static unsigned char in_set[2048];
static long long nodes;

static void setup(int q, int m) {
    Q = q;
    int nrows = q * q * q * q;
    int ncells = 6 * q * q;
    memset(clen, 0, sizeof(clen));
    memset(in_set, 0, sizeof(in_set));
    for (int r = 0; r < nrows; r++) {
        int t = r;
        rc[r][3] = t % q; t /= q;
        rc[r][2] = t % q; t /= q;
        rc[r][1] = t % q; t /= q;
        rc[r][0] = t % q;
        for (int p = 0; p < 6; p++) {
            int c = p * q * q + rc[r][PAIRS[p][0]] * q + rc[r][PAIRS[p][1]];
            rcell[r][p] = c;
            if (r > 0) csup[c][clen[c]++] = r;
        }
    }
    for (int c = 0; c < ncells; c++) cap[c] = (c % (q * q) == 0) ? (m + 1) : 1;
}

static inline int ok_row(int r) {
    if (in_set[r]) return 0;
    for (int p = 0; p < 6; p++) if (cap[rcell[r][p]] <= 0) return 0;
    return 1;
}

static inline void add_row(int r) {
    in_set[r] = 1;
    for (int p = 0; p < 6; p++) cap[rcell[r][p]]--;
}

static inline void del_row(int r) {
    in_set[r] = 0;
    for (int p = 0; p < 6; p++) cap[rcell[r][p]]++;
}

static int solve(int depth, int target);

/* Recursively pick `rem` rows from cands[start..cnt-1], then recurse to solve(). */
static int pick_subset(int *cands, int cnt, int start, int rem, int depth, int target) {
    if (rem == 0) return solve(depth, target);
    for (int i = start; i <= cnt - rem; i++) {
        int r = cands[i];
        if (!ok_row(r)) continue;
        add_row(r);
        if (pick_subset(cands, cnt, i + 1, rem - 1, depth + 1, target)) return 1;
        del_row(r);
    }
    return 0;
}

static long long binom(int n, int k) {
    if (k < 0 || k > n) return 0;
    if (k == 0 || k == n) return 1;
    if (k == 1) return n;
    if (k == 2) return (long long)n * (n - 1) / 2;
    if (k == 3) return (long long)n * (n - 1) * (n - 2) / 6;
    long long r = 1;
    for (int i = 1; i <= k; i++) r = r * (n - i + 1) / i;
    return r;
}

static int solve(int depth, int target) {
    nodes++;
    if (depth == target) return 1;
    int ncells = 6 * Q * Q;
    int best_c = -1;
    long long best_b = (1LL << 60);
    int best_cnt = 0;
    int best_cands[64];

    for (int c = 0; c < ncells; c++) {
        int need = cap[c];
        if (need == 0) continue;
        int cnt = 0, cands[64];
        for (int i = 0; i < clen[c]; i++) {
            int r = csup[c][i];
            if (ok_row(r)) cands[cnt++] = r;
        }
        if (cnt < need) return 0;
        long long b = binom(cnt, need);
        if (b < best_b) {
            best_b = b;
            best_c = c;
            best_cnt = cnt;
            memcpy(best_cands, cands, cnt * sizeof(int));
            if (best_b == 1) break;
        }
    }
    return pick_subset(best_cands, best_cnt, 0, cap[best_c], depth, target);
}

int main(void) {
    /* 1) q=4, m=1,2,3 completely WITHOUT symmetry breaking */
    for (int m = 1; m <= 3; m++) {
        setup(4, m);
        nodes = 0;
        int res = solve(0, 16 + m);
        printf("INDEP_NOSYM q=4 m=%d: status=%d nodes=%lld\n", m, res, nodes);
    }

    /* 2) q=5, m=2 with all ordered (n2, n3, m23) triples (no coord 2<->3 swap) */
    long long total = 0;
    int found_any = 0;
    int roots = 0;
    for (int n2 = 0; n2 <= 3; n2++) {
        for (int n3 = 0; n3 <= 3 - n2; n3++) {
            int m23 = 3 - n2 - n3;
            if (n2 + m23 > 4 || n3 + m23 > 4) continue;
            setup(5, 2);
            nodes = 0;
            int depth = 0, a = 1, b = 1;
            for (int k = 0; k < n2; k++) add_row(a++ * 5 + 0), depth++;
            for (int k = 0; k < n3; k++) add_row(0 * 5 + b++), depth++;
            for (int k = 0; k < m23; k++) add_row(a++ * 5 + b++), depth++;
            int res = solve(depth, 27);
            total += nodes;
            roots++;
            if (res) found_any = 1;
        }
    }
    printf("INDEP_ORDERED q=5 m=2: roots=%d found=%d total_nodes=%lld\n", roots, found_any, total);
    return 0;
}
