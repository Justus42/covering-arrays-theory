#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/*
 * Symmetry-broken exhaustive search for 4-column m-fold phantoms over [q].
 * Also verifies q=4 (m=1,2,3) and q=5 (m=1,2,3).
 *
 * Fiber (0, 0, *, *) has (m+1) distinct rows in [q]^4 \ {0000}.
 * Because cap(0, a) = 1 for a != 0 in proj(0,2) and cap(0, b) = 1 for b != 0 in proj(0,3),
 * all nonzero a's are distinct and all nonzero b's are distinct.
 * Thus up to independent relabeling of {1..q-1} in coords 2 and 3, and swapping coords 2<->3,
 * the fiber (0,0,*,*) is uniquely parameterized by (n2, n3, m23) with n2 >= n3 >= 0, n2+n3+m23 = m+1,
 * and n2 + m23 <= q - 1, n3 + m23 <= q - 1.
 * Moreover, if we also break symmetry on (n0, n1) vs (n2, n3) we don't even need to — just 6 roots for m=2!
 */

static int Q, M_FOLD;
static int N_ROWS, N_CELLS;
static const int PAIRS[6][2] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};

static int row_coords[2048][4];
static int row_cells[2048][6];
static int cell_sup[256][64];
static int cell_sup_len[256];
static int cap[256];
static uint8_t used[2048];
static int chosen[64];
static long long nodes = 0;
static long long node_limit = 50000000LL;

static int encode_row(int a, int b, int c, int d) {
    return ((a * Q + b) * Q + c) * Q + d;
}

static void init_model(int q, int m) {
    Q = q;
    M_FOLD = m;
    N_ROWS = q * q * q * q;
    N_CELLS = 6 * q * q;
    memset(cell_sup_len, 0, sizeof(cell_sup_len));
    memset(used, 0, sizeof(used));
    for (int r = 0; r < N_ROWS; r++) {
        int tmp = r;
        row_coords[r][3] = tmp % q; tmp /= q;
        row_coords[r][2] = tmp % q; tmp /= q;
        row_coords[r][1] = tmp % q; tmp /= q;
        row_coords[r][0] = tmp % q;
        for (int p = 0; p < 6; p++) {
            int c = p * q * q + row_coords[r][PAIRS[p][0]] * q + row_coords[r][PAIRS[p][1]];
            row_cells[r][p] = c;
            if (r != 0) {
                cell_sup[c][cell_sup_len[c]++] = r;
            }
        }
    }
    for (int c = 0; c < N_CELLS; c++) {
        cap[c] = (c % (q * q) == 0) ? (m + 1) : 1;
    }
}

static inline void place_row(int r, int depth) {
    used[r] = 1;
    chosen[depth] = r;
    for (int p = 0; p < 6; p++) cap[row_cells[r][p]]--;
}

static inline void unplace_row(int r) {
    used[r] = 0;
    for (int p = 0; p < 6; p++) cap[row_cells[r][p]]++;
}

static inline int row_valid(int r) {
    if (used[r]) return 0;
    for (int p = 0; p < 6; p++) {
        if (cap[row_cells[r][p]] <= 0) return 0;
    }
    return 1;
}

static int dfs(int depth, int target) {
    nodes++;
    if (nodes > node_limit) return -1;
    if (depth == target) return 1;

    int best_c = -1;
    int best_cnt = 1000000;
    int best_cands[64];

    for (int c = 0; c < N_CELLS; c++) {
        int need = cap[c];
        if (need == 0) continue;
        int cnt = 0;
        int cands[64];
        int len = cell_sup_len[c];
        for (int i = 0; i < len; i++) {
            int r = cell_sup[c][i];
            if (row_valid(r)) {
                cands[cnt++] = r;
                if (cnt > best_cnt && cnt >= need) break;
            }
        }
        if (cnt < need) return 0;
        // Prefer cells with smallest branching factor; cap==1 and cnt==1 is forced!
        if (cnt < best_cnt || (cnt == best_cnt && need == 1)) {
            best_cnt = cnt;
            best_c = c;
            memcpy(best_cands, cands, cnt * sizeof(int));
            if (best_cnt == 1 && need == 1) break;
        }
    }

    int need = cap[best_c];
    if (need == 1) {
        for (int i = 0; i < best_cnt; i++) {
            int r = best_cands[i];
            place_row(r, depth);
            int res = dfs(depth + 1, target);
            if (res != 0) return res;
            unplace_row(r);
        }
        return 0;
    } else {
        for (int i = 0; i <= best_cnt - need; i++) {
            int r = best_cands[i];
            place_row(r, depth);
            int res = dfs(depth + 1, target);
            if (res != 0) {
                for (int j = 0; j < i; j++) used[best_cands[j]] = 0;
                return res;
            }
            unplace_row(r);
            used[r] = 1;
        }
        for (int j = 0; j <= best_cnt - need; j++) used[best_cands[j]] = 0;
        return 0;
    }
}

static int run_case(int q, int m) {
    long long total_nodes = 0;
    int any_timeout = 0;
    int target = q * q + m;
    printf("=== q=%d m=%d (target=%d rows) ===\n", q, m, target);
    for (int n2 = 0; n2 <= m + 1; n2++) {
        for (int n3 = 0; n3 <= n2 && n2 + n3 <= m + 1; n3++) {
            int m23 = (m + 1) - n2 - n3;
            if (n2 + m23 > q - 1) continue;
            if (n3 + m23 > q - 1) continue;

            init_model(q, m);
            nodes = 0;
            int depth = 0;
            int ok = 1;
            int next_a = 1, next_b = 1;
            for (int k = 0; k < n2; k++) {
                int r = encode_row(0, 0, next_a++, 0);
                if (!row_valid(r)) { ok = 0; break; }
                place_row(r, depth++);
            }
            for (int k = 0; k < n3 && ok; k++) {
                int r = encode_row(0, 0, 0, next_b++);
                if (!row_valid(r)) { ok = 0; break; }
                place_row(r, depth++);
            }
            for (int k = 0; k < m23 && ok; k++) {
                int r = encode_row(0, 0, next_a++, next_b++);
                if (!row_valid(r)) { ok = 0; break; }
                place_row(r, depth++);
            }
            if (!ok) {
                printf("  root (n2=%d,n3=%d,m23=%d): invalid\n", n2, n3, m23);
                continue;
            }
            // Note: we can also break symmetry on coord 0 and coord 1?
            // Not needed if fast; let's check!
            int res = dfs(depth, target);
            total_nodes += nodes;
            printf("  root (n2=%d,n3=%d,m23=%d): status=%d nodes=%lld\n", n2, n3, m23, res, nodes);
            fflush(stdout);
            if (res == 1) {
                printf("  WITNESS FOUND!\n");
                for (int i = 0; i < target; i++) {
                    int r = chosen[i];
                    printf("    %d %d %d %d\n", row_coords[r][0], row_coords[r][1], row_coords[r][2], row_coords[r][3]);
                }
                return 1;
            }
            if (res == -1) any_timeout = 1;
        }
    }
    printf("SUMMARY q=%d m=%d: %s total_nodes=%lld\n\n", q, m, any_timeout ? "TIMEOUT" : "NONE", total_nodes);
    return any_timeout ? -1 : 0;
}

int main(int argc, char **argv) {
    if (argc >= 4) node_limit = atoll(argv[3]);
    if (argc >= 3) {
        return run_case(atoi(argv[1]), atoi(argv[2])) == 1 ? 0 : 0;
    }
    run_case(4, 1);
    run_case(4, 2);
    run_case(4, 3);
    run_case(5, 1);
    run_case(5, 2);
    return 0;
}
