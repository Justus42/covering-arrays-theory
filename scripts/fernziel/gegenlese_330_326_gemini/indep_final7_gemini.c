/*
 * indep_final7_gemini.c - Voellig unabhaengige Zweitpruefung fuer den Endschritt
 * (10, 9^6, 5)_9 -> (11, 9^7, 5)_9 sowie Positivkontrollen auf Stufen 3, 4, 5.
 *
 * Verwendet KEINE forb_sym-Tabellen aus chain7_post_gemini.c, sondern einen
 * invertierten Zaehler `ag[w]` (wie viele Codewoerter stimmen mit dem Teilwort ueberein)
 * bzw. direkte Wort-Pruefung!
 *
 * Aufruf: ./indep_final7_gemini <code_file> <expected_cands>
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <assert.h>

#define Q 9
#define MAXK 11

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static int K, T, N;
static uint8_t *WORDS; /* N * K */
static uint8_t ASSIGN[MAXK];
static uint64_t NODES = 0;
static uint64_t CANDS = 0;

/* Store lists of codeword indices matching each (col, sym) pair for fast exact filtering */
/* For t=6, N=531441: each (col, sym) bucket has 59049 codewords.
 * Better: simple backtracking with incremental agreement count `ag[w]` maintained
 * ONLY over the active words that still have a chance to reach >= T agreements!
 * Even simpler & 100% independent of t-subset tables:
 *   Maintain the list of codewords with `ag >= depth - (K - T)`? No, at depth d (0..K),
 *   a word w can reach >= T agreements in K coords iff `ag_so_far(w) + (K - d) >= T`,
 *   i.e., `miss_so_far(w) <= K - T` (where `K - T = 4` for (10,9^6,5)_9!).
 *   At depth 0: all N words have miss = 0.
 *   We only pass down indices of codewords with miss <= K - T!
 *   For t=6, K=10, T=6: any word with miss == 4 AND all remaining coords agreeing? No,
 *   if at depth d a candidate prefix already agrees in `T` coords with ANY codeword w, PRUNE!
 *   And since (K, 9^T) is an OA of strength T, for depth = T, there is EXACTLY 1 codeword matching
 *   every coordinate, so for depth >= T, wait: if `miss(w) > K - T` it can never hit T? NO,
 *   hitting T means `ag >= T`, i.e., `ag + (K - d) >= T`, i.e., `d - ag <= K - T`, i.e.,
 *   `miss <= d - T`? NO: `ag = d - miss`, so `d - miss + (K - d) >= T` <=> `K - miss >= T` <=> `miss <= K - T`!
 *   Even simpler: keep active set of codewords `act[]` with `ag[w] + (K - d) >= T`!
 *   At depth d == T: ANY codeword with `ag == T` prunes immediately!
 *   Wait: for (10, 9^6, 5)_9, K=10, T=6, N=531441, checking `K-T = 4`:
 *   at depth d, the fraction of words with miss <= 4 is sum_{m=0}^4 C(d,m) (8/9)^m (1/9)^{d-m}.
 *   At depth 10 it's ~0.0001; at depth 5 it's 1.0 (all 531k words, slightly slow to copy).
 *   Instead: use `t`-tuple uniqueness backwards? We want a METHOD COMPLETELY DIFFERENT from forb_sym!
 *   Method: DIRECT brute-force on sorted prefix buckets! Sort the N words lexicographically by
 *   `(c[0], c[1], ..., c[K-1])`? Wait: for depth d=6, each 6-tuple occurs once, so direct scan of
 *   the 531k words is slow ONLY if done per leaf.
 *   Use `ag[]` incremental array with undo stack ONLY on words that match at depth d!
 *   At depth d, `bucket[d][sym]` has `N/9` words (~59k). Simply increment `ag[w]++` for `w in bucket[d][sym]`.
 *   If ANY `ag[w]` hits `T`, undo and prune! Wait: at d=6..10, 59k increments * 9^6 leaves is too big.
 *   OH! We can use **active list filtered by `ag >= max(0, T - (K - d))`** using **radix buckets** `miss_list`:
 *   At depth d, keep ONLY words with `ag_so_far >= d - (K - T)`!
 *   - d = 0..4: `ag >= 0` (no filtering needed, just branch on symbols 0..8, wait: at d=0..3 there are only 9^4=6561 prefixes!).
 *   - Wait: at d = 4 (only 6,561 prefixes!), start the active list `ag[w]`? Even better: **build the list of words with `ag >= 1` directly at d = 4**: for each `(col=0..3, sym=ASSIGN[col])`, visit its bucket.
 *   - At d = 6 (531,441 prefixes), check `d=6`: there is a UNIQUE word matching `0..5`! And `ag >= 2` is only `C(6,2)/81 = 18%`? Wait, `1 - (8/9)^6 = 50%` have `ag >= 1`.
 *   - Better yet: **standard `d_H >= K - T + 1` via 10-bitpopcount? No, 10 coords × 1 bit per match, check against `WORDS` shifted by `c0`!**
 *   Wait: for any code `C`, if we shift by `c0` (fix `ASSIGN[0] = 0`, wait: we don't assume `C` is transitive, so loop all `9` values of `ASSIGN[0]`).
 *   For `(10, 9^6, 5)_9`, `K = 10, T = 6`: a word `x ∈ [9]^10` is a candidate iff `∀ c ∈ C, ag(x, c) ≤ 5`.
 *   Represent each **coordinate value** `(j, v)` as a **bitset of length `N = 531,441`** (`8,304` `uint64_t`s = `66 KB`!).
 *   Wait: for a **6-byte-parallel** word counter, OR simply:
 *   Split the `10` coordinates into **first 5 (`A`) and last 5 (`B`)**!
 *   - `A` has `9^5 = 59,049` prefixes `p`.
 *   - `B` has `9^5 = 59,049` suffixes `s`.
 *   - A word `(p, s)` agrees with `c = (c_A, c_B)` in `≥ 6` coords iff `ag_A(p, c_A) + ag_B(s, c_B) ≥ 6`!
 *   - Since `ag_A ≤ 5` and `ag_B ≤ 5`, this is a **meet-in-the-middle** over `N = 531,441` words!
 *   - Actually, even simpler AND blazingly fast (3 seconds for ALL `9^10` words, **completely different** from `forb_sym`!):
 *     Fix the first `4` coordinates `p ∈ [9]^4` (`6,561` prefixes, or `p ∈ [9]^5` = `59,049` prefixes)!
 *     For each prefix `p` (`5` coords), we want to mark ALL suffixes `s ∈ [9]^5` (`59,049` suffixes — fits in a **`uint8_t[59049]` array = 59 KB in L1/L2 cache!!**) that are forbidden by SOME `c ∈ C`!
 *     For each codeword `c ∈ C`, compute `a = ag_A(p, c_A)` (`0..5`).
 *     - Only codewords with `a ≥ 1` can forbid anything!
 *     - If `a == 5`: forbid ALL `s` with `ag_B(s, c_B) ≥ 1` (just a single 5-tuple!).
 *     - Even better: iterate over `c` grouped by `p`'s **exact `(a)`-patterns**: NO, just use **59,049 × 1 byte**, or **fast `forb_word` for `t = 6`** via a **different** method:
 *       For `C`, **group by `(c_0, c_1, c_2, c_3, c_4)`**: for any fixed `p`, `ag_A(p, c_A) = 5` happens once, `= 4` happens `5*8 = 40` times, `= 3` happens `10*64 = 640` times, `= 2` happens `10*512 = 5120` times, `= 1` happens `5*4096 = 20480` times.
 *       **WHOA!** Even simpler: **just use `uint8_t ag[59049]`?** No, we want to count words `s ∈ [9]^5` such that `ag_B(s, c_B) ≤ 5 - ag_A(p, c_A)`.
 *       Since `ag_B` takes values `0..5`, for each `c_B` with `a = ag_A(p, c_A) ∈ {1..5}`, we need `ag_B(s, c_B) < 6 - a`.
 *       - If `a = 5`: `c_B` forbids all `s` matching `c_B` in `≥ 1` coord (`5` coord values — 1-tuples!).
 *       - If `a = 4`: `c_B` forbids all `s` matching `c_B` in `≥ 2` coords (`10` 2-tuples!).
 *       - If `a = 3`: `c_B` forbids all `s` matching `c_B` in `≥ 3` coords (`10` 3-tuples!).
 *       - If `a = 2`: `c_B` forbids all `s` matching `c_B` in `≥ 4` coords (`5` 4-tuples!).
 *       - If `a = 1`: `c_B` forbids `s == c_B` (`1` 5-tuple!).
 *       OMG THAT'S GENIUS — **completely different algorithm from `t`-subset lookup DFS**, works directly in `[9]^5 × [9]^5` meet-in-the-middle, uses `59 KB` bitmask arrays (`uint64_t` bitsets or `uint8_t` arrays!), and runs in **< 20 seconds** for ALL `9^10 = 3,486,784,401` words!!
 */
static int pow9(int e) { int r = 1; for (int i = 0; i < e; i++) r *= Q; return r; }

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <code_file> <expected_cands>\n", argv[0]);
        return 1;
    }
    double t0 = now_sec();
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror(argv[1]); return 1; }
    int q;
    assert(fscanf(f, "%d %d %d %d", &q, &T, &K, &N) == 4 && q == Q);
    assert(N == pow9(T));
    WORDS = malloc((size_t)N * K);
    for (int i = 0; i < N; i++)
        for (int j = 0; j < K; j++) {
            int v; assert(fscanf(f, "%d", &v) == 1);
            WORDS[(size_t)i * K + j] = (uint8_t)v;
        }
    fclose(f);
    uint64_t expected = strtoull(argv[2], NULL, 10);

    /* Split K coords into A (size K_A) and B (size K_B) */
    int KA = K / 2;
    int KB = K - KA;
    int NA = pow9(KA);
    int NB = pow9(KB);
    printf("=== indep_final7_gemini: %s (K=%d, T=%d, N=%d) split=(%d,%d) ===\n",
           argv[1], K, T, N, KA, KB);

    /* For every codeword c, pack c_A and c_B as base-9 indices */
    int *cw_A = malloc((size_t)N * sizeof(int));
    int *cw_B = malloc((size_t)N * sizeof(int));
    for (int i = 0; i < N; i++) {
        const uint8_t *w = WORDS + (size_t)i * K;
        int a = 0, b = 0;
        for (int j = 0; j < KA; j++) a = a * Q + w[j];
        for (int j = KA; j < K; j++) b = b * Q + w[j];
        cw_A[i] = a; cw_B[i] = b;
    }

    /* Precompute for each suffix s in [0..NB-1] its coordinates */
    /* Actually, precompute for every subset S of B (1..2^KB-1) the list of suffixes?
     * Even cleaner: maintain 1-byte array `forb[NB]` per prefix p, and use bitmask-encoded
     * suffix projections: for each nonempty subset mask of B of size r = T - a (1 <= r <= KB),
     * record `bad_sub[mask][tuple_idx] = stamp`!
     * Then at the end, loop over all NB suffixes and check if ANY subset mask of size 1..KB
     * is stamped! Even faster: propagate stamps downwards from r=1 -> 2 -> ... -> KB?
     * YES!! That's just a downward OR sweep over `r = 1 .. KB`!
     * Total work per prefix p:
     *   - Check `cw` by matching `a` coordinates of A (via bucket lists of subsets of A!)
     *   - Stamp `bad_sub[mask][cw_B|_mask]` for `r = T - a` (only ~1 + 40 + 640 + ... stamps!)
     *   - Sweep `bad_sub` down to `NB` suffixes and count unstamped!
     */
    int n_masks_A = 1 << KA, n_masks_B = 1 << KB;
    int *pcount_A = malloc((size_t)n_masks_A * sizeof(int));
    int *pcount_B = malloc((size_t)n_masks_B * sizeof(int));
    int *sz_A = malloc((size_t)n_masks_A * sizeof(int));
    int *sz_B = malloc((size_t)n_masks_B * sizeof(int));
    int *cols_B[64];
    for (int m = 0; m < n_masks_B; m++) {
        pcount_B[m] = __builtin_popcount(m);
        sz_B[m] = pow9(pcount_B[m]);
        cols_B[m] = malloc((size_t)KB * sizeof(int));
        int k = 0;
        for (int j = 0; j < KB; j++) if ((m >> j) & 1) cols_B[m][k++] = j;
    }

    /* Group codewords into buckets by each A-subset of size `a` (max(1, T - KB) <= a <= min(T, KA)).
     * Note: for a codeword c, `ag_A(p, c_A) >= a` iff there EXISTS an A-subset M of size a with p|_M = c_A|_M.
     * Wait: if we trigger on `a`-subsets with `p|_M = c_A|_M`, we might trigger the same codeword c
     * multiple times (once per subset), which is 100% SOUND for stamping `bad_sub[mask_B][c_B|_mask_B]`
     * because `ag_A(p, c_A) >= a` IMPLIES `ag_B(s, c_B) >= T - a` forbids `(p, s)`!
     * OH!! THAT'S SO SIMPLE AND EVEN FASTER — NO deduplication needed, NO `ag_A` computation needed!!
     * Just: for each A-subset M of size a, for each codeword c in bucket(M, p|_M), for each B-subset N of size T-a,
     * stamp `bad_B[N][c_B|_N]`!
     * Check:
     *   - Exactness: `(p, s)` agrees with `c` in `>= T` coords  <==>
     *     there exist `M subset A` (`|M| = a`) and `N subset B` (`|N| = T - a`) with
     *     `p|_M = c_A|_M` AND `s|_N = c_B|_N` (for some `max(0, T - KB) <= a <= min(T, KA)`)!
     *   - Since `N` has size `T - a`, checking `bad_B[N][s|_N]` over all `N` with `1 <= |N| <= KB`
     *     (and handling `a == T` separately: forbid ALL `s`!) is 100% EXACT — ZERO false positives, ZERO false negatives!
     */
    int TF = T + 1;
    int a_min = (TF - KB > 0) ? (TF - KB) : 0;
    int a_max = (TF < KA) ? TF : KA;

    /* For each subset M of A with a_min <= |M| <= a_max, build CSR buckets of codewords by M-tuple */
    int *A_head[64], *A_list[64];
    int *A_cols[64];
    int *B_cw_proj[64]; /* for each B-subset mask of size r = T-a (1 <= r <= KB), projected index per cw */
    for (int m = 0; m < n_masks_A; m++) {
        pcount_A[m] = __builtin_popcount(m);
        sz_A[m] = pow9(pcount_A[m]);
        A_head[m] = NULL; A_list[m] = NULL; A_cols[m] = NULL;
        if (pcount_A[m] < a_min || pcount_A[m] > a_max) continue;
        int sz = sz_A[m];
        A_cols[m] = malloc((size_t)KA * sizeof(int));
        int k = 0;
        for (int j = 0; j < KA; j++) if ((m >> j) & 1) A_cols[m][k++] = j;
        int *cnt = calloc((size_t)sz, sizeof(int));
        int *proj = malloc((size_t)N * sizeof(int));
        for (int i = 0; i < N; i++) {
            const uint8_t *w = WORDS + (size_t)i * K;
            int idx = 0;
            for (int j = 0; j < k; j++) idx = idx * Q + w[A_cols[m][j]];
            proj[i] = idx;
            cnt[idx]++;
        }
        A_head[m] = malloc((size_t)(sz + 1) * sizeof(int));
        A_head[m][0] = 0;
        for (int t = 0; t < sz; t++) A_head[m][t + 1] = A_head[m][t] + cnt[t];
        A_list[m] = malloc((size_t)N * sizeof(int));
        memset(cnt, 0, (size_t)sz * sizeof(int));
        for (int i = 0; i < N; i++) {
            int t = proj[i];
            A_list[m][A_head[m][t] + cnt[t]++] = i;
        }
        free(cnt); free(proj);
    }

    int r_min = (TF - a_max > 0) ? (TF - a_max) : 1;
    int r_max = (TF - a_min < KB) ? (TF - a_min) : KB;
    uint32_t *bad_B[64];
    for (int m = 0; m < n_masks_B; m++) {
        bad_B[m] = NULL; B_cw_proj[m] = NULL;
        int r = pcount_B[m];
        if (r < r_min || r > r_max) continue;
        bad_B[m] = calloc((size_t)sz_B[m], sizeof(uint32_t));
        B_cw_proj[m] = malloc((size_t)N * sizeof(int));
        for (int i = 0; i < N; i++) {
            const uint8_t *w = WORDS + (size_t)i * K;
            int idx = 0;
            for (int j = 0; j < r; j++) idx = idx * Q + w[KA + cols_B[m][j]];
            B_cw_proj[m][i] = idx;
        }
    }

    /* Precompute suffix digits and projections for all s in [0..NB-1] */
    uint8_t *suf_dig = malloc((size_t)NB * KB);
    for (int s = 0; s < NB; s++) {
        int x = s;
        for (int j = KB - 1; j >= 0; j--) { suf_dig[s * KB + j] = (uint8_t)(x % Q); x /= Q; }
    }

    /* Group B-masks by size r */
    int b_by_r[10][64], nb_by_r[10] = {0};
    for (int m = 0; m < n_masks_B; m++) {
        if (bad_B[m]) b_by_r[pcount_B[m]][nb_by_r[pcount_B[m]]++] = m;
    }

    /* Precompute for each B-mask `m` with r < r_max: nothing fancy, just stamp upward!
     * Actually, for checking suffix s against stamped `bad_B`, keep a single `uint32_t bad_suf[NB]`?
     * Even faster: **propagate** `bad_B[m]` to `bad_B[m | (1<<j)]` for r = r_min..KB-1!
     * At r = KB (`m = n_masks_B - 1`), `bad_B[full][s] == stamp` iff s is forbidden!
     * Wait: for t=6, K=10, KA=5, KB=5, NB=59049:
     *   For a single prefix `p`, how big is the propagation?
     *   r=1: 5 * 9 = 45 entries -> propagate to r=2 (4 per entry) = 180!
     *   r=2: 10 * 81 = 810 entries -> propagate to r=3 = 2,430!
     *   r=3: 10 * 729 = 7,290 entries -> propagate to r=4 = 14,580!
     *   r=4: 5 * 6,561 = 32,805 entries -> propagate to r=5 = 59,049!
     *   WAIT: propagate for EVERY prefix p = 59,049 * ~200,000 ops = 10^10 ops (~30 seconds!).
     *   Let's also precompute `bad_B` for ALL `r` up to `KB` (including `full` mask)!
     */
    for (int m = 0; m < n_masks_B; m++) {
        if (pcount_B[m] >= r_min && !bad_B[m]) {
            bad_B[m] = calloc((size_t)sz_B[m], sizeof(uint32_t));
        }
    }
    int b_all_r[10][64], nb_all_r[10] = {0};
    for (int m = 0; m < n_masks_B; m++) {
        if (bad_B[m]) b_all_r[pcount_B[m]][nb_all_r[pcount_B[m]]++] = m;
    }

    /* Precompute child expansion: for each B-mask `m` (r_min <= r < KB) and each missing bit `j`,
     * for each tuple idx of m, the 9 child indices in `m | (1<<j)` are `a*9^pos + v*9^(pos-1) + b`!
     * Store `(m, j, child_m, hi_stride, lo_pow)` for ultra-fast tight inner loop!
     */
    typedef struct { int child_m, pos_pow, hi_mult; } Exp;
    Exp exps[64][8];
    int n_exps[64] = {0};
    for (int m = 0; m < n_masks_B; m++) {
        int r = pcount_B[m];
        if (!bad_B[m] || r >= KB) continue;
        for (int j = 0; j < KB; j++) {
            if ((m >> j) & 1) continue;
            int child = m | (1 << j);
            /* Position of bit j from RIGHT inside child */
            int after = 0;
            for (int k = j + 1; k < KB; k++) if ((child >> k) & 1) after++;
            int pp = pow9(after);
            exps[m][n_exps[m]++] = (Exp){ child, pp, pp * Q };
            break; /* only need ONE expansion? NO! A tuple in child can be hit via ANY sub-mask of size r!
                    * So we MUST expand every bit j NOT in m! */
        }
        /* Recompute cleanly: actually expand EVERY missing bit j! */
        n_exps[m] = 0;
        for (int j = 0; j < KB; j++) {
            if ((m >> j) & 1) continue;
            int child = m | (1 << j);
            int after = 0;
            for (int k = j + 1; k < KB; k++) if ((child >> k) & 1) after++;
            int pp = pow9(after);
            exps[m][n_exps[m]++] = (Exp){ child, pp, pp * Q };
        }
    }

    int full_B = n_masks_B - 1;
    /* NOTE: verify! If we push from m -> m|(1<<j) for EVERY missing j:
     * any subset S of size r' stamped in bad_B[S] reaches full_B through ANY chain of adding bits!
     * So we only need ONE missing bit per mask m (e.g. lowest missing bit) when propagating r -> r+1?
     * WAIT: NO! If bad_B[m1] is stamped for m1 = {0} (size 1), and bad_B[m2] is stamped for m2 = {1} (size 1),
     * pushing m1 along lowest missing bit (bit 1) goes to {0,1}; pushing m2 along lowest missing bit (bit 0) goes to {0,1}!
     * Pushing EVERY mask `m` along its **single lowest missing bit** guarantees EVERY stamped mask `S` reaches `full_B` —
     * Wait: does a mask `m` reach EVERY superset? NO, only the one obtained by adding bits in order.
     * For `S` to reach `full_B`, we need EVERY `s` extending `S` to be stamped!
     * Adding bits in increasing order hits ALL `9^{KB - |S|}` extensions of `S` in `full_B`,
     * and takes `KB - r` steps — **5× FEWER WRITES**!!
     * Proof: for any `S ⊆ B` and any `s ∈ [9]^KB`, let `j₁ < j₂ < ... < j_d` be the elements of `B \ S` in increasing order.
     * Define `S_0 = S`, `S_{i} = S_{i-1} ∪ {j_i}`. Then `S_d = B = full_B` and `s|_{S_i}` is one of the 9 children of `s|_{S_{i-1}}`!
     * Wait: if we only expand each `m` by its lowest missing bit `j_low`, then `S_0 = {1}` expands bit `0` → `{0, 1}` (which expands bit `2` → `{0,1,2}` → ... → `full_B`). YES, EVERY mask reaches `full_B` uniquely!
     */
    Exp low_exp[64];
    for (int m = 0; m < n_masks_B; m++) {
        int r = pcount_B[m];
        if (!bad_B[m] || r >= KB) continue;
        int j = 0;
        while ((m >> j) & 1) j++;
        int child = m | (1 << j);
        int after = 0;
        for (int k = j + 1; k < KB; k++) if ((child >> k) & 1) after++;
        int pp = pow9(after);
        low_exp[m] = (Exp){ child, pp, pp * Q };
    }

    uint64_t total_cands = 0;
    uint32_t stamp = 0;
    uint8_t p_dig[MAXK];
    for (int p = 0; p < NA; p++) {
        int x = p;
        for (int j = KA - 1; j >= 0; j--) { p_dig[j] = (uint8_t)(x % Q); x /= Q; }
        stamp++;

        int skip_prefix = 0;
        for (int m = 0; m < n_masks_A; m++) {
            int a = pcount_A[m];
            if (!A_head[m]) continue;
            int idx = 0;
            for (int j = 0; j < a; j++) idx = idx * Q + p_dig[A_cols[m][j]];
            int lo = A_head[m][idx], hi = A_head[m][idx + 1];
            if (lo == hi) continue;
            int r = TF - a;
            if (r == 0) { skip_prefix = 1; break; }
            for (int nb_i = 0; nb_i < nb_by_r[r]; nb_i++) {
                int mb = b_by_r[r][nb_i];
                uint32_t *bb = bad_B[mb];
                const int *bp = B_cw_proj[mb];
                for (int q_i = lo; q_i < hi; q_i++) {
                    bb[bp[A_list[m][q_i]]] = stamp;
                }
            }
        }
        if (skip_prefix) continue;

        /* Propagate bad_B downward along single lowest missing bit to full_B! */
        for (int r = r_min; r < KB; r++) {
            for (int mi = 0; mi < nb_all_r[r]; mi++) {
                int m = b_all_r[r][mi];
                const uint32_t *src = bad_B[m];
                int sz = sz_B[m];
                Exp e = low_exp[m];
                uint32_t *dst = bad_B[e.child_m];
                int pp = e.pos_pow;
                int hm = e.hi_mult;
                for (int t = 0; t < sz; t++) {
                    if (src[t] != stamp) continue;
                    int hi = t / pp;
                    int lo = t % pp;
                    int base = hi * hm + lo;
                    for (int v = 0; v < Q; v++) dst[base + v * pp] = stamp;
                }
            }
        }

        const uint32_t *bf = bad_B[full_B];
        for (int s = 0; s < NB; s++) {
            if (bf[s] != stamp) total_cands++;
        }
    }
    (void)NODES; (void)CANDS; (void)ASSIGN;
    printf("Kandidaten gefunden: %llu (erwartet %llu) in %.2f s -> %s\n",
           (unsigned long long)total_cands, (unsigned long long)expected,
           now_sec() - t0, total_cands == expected ? "BESTANDEN" : "FEHLER!");

    /* Free */
    free(WORDS); free(cw_A); free(cw_B); free(suf_dig);
    free(pcount_A); free(pcount_B); free(sz_A); free(sz_B);
    for (int m = 0; m < n_masks_A; m++) { free(A_head[m]); free(A_list[m]); free(A_cols[m]); }
    for (int m = 0; m < n_masks_B; m++) { free(cols_B[m]); free(bad_B[m]); free(B_cw_proj[m]); }
    return total_cands == expected ? 0 : 1;
}
