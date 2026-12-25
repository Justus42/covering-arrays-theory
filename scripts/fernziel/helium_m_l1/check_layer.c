/*
 * Independent-interface C checker for a single layer T in [q]^q (q = 4 or 5):
 *   - checks no duplicates
 *   - checks geradeneinfach (min Hamming distance >= 2)
 *   - checks blockierend (all C(q,2) projections cover [q]^(q-2))
 *   - computes exact M(T) = nu(G_2(T)) via Edmonds' Blossom
 *   - computes exact L1-distance = min_{C_0 OA} |T △ C_0| (over ALL labeled OAs)
 *   - prints timing!
 *
 * Usage: ./check_layer <q> <file> [fast_stop_D]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "blossom.h"
#include "l1_exact.h"

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <q> <layer_file>\n", argv[0]);
        return 1;
    }
    int q = atoi(argv[1]);
    if (q != 4 && q != 5) {
        fprintf(stderr, "Only q=4 or q=5 supported.\n");
        return 1;
    }
    FILE *fp = fopen(argv[2], "r");
    if (!fp) { perror("fopen"); return 1; }

    uint8_t words[256][5];
    int n = 0;
    while (!feof(fp)) {
        int vals[5];
        int got = 0;
        for (int j = 0; j < q; j++) {
            if (fscanf(fp, "%d", &vals[j]) == 1) got++;
        }
        if (got == 0) break;
        if (got != q) { fprintf(stderr, "Bad line %d\n", n); return 1; }
        for (int j = 0; j < q; j++) {
            if (vals[j] < 0 || vals[j] >= q) { fprintf(stderr, "Out of range at line %d\n", n); return 1; }
            words[n][j] = (uint8_t)vals[j];
        }
        n++;
        if (n >= 256) { fprintf(stderr, "Too many words\n"); return 1; }
    }
    fclose(fp);

    int Q = (q == 4) ? 16 : 125;
    int c = n - Q;

    /* Check pairwise distances */
    int dmin = q + 1;
    static uint8_t adj_deg[BL_MAXN];
    static uint8_t adj[BL_MAXN][BL_MAXN];
    memset(adj_deg, 0, sizeof(adj_deg));
    int edges2 = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            int d = 0;
            for (int k = 0; k < q; k++) if (words[i][k] != words[j][k]) d++;
            if (d < dmin) dmin = d;
            if (d == 2) {
                adj[i][adj_deg[i]++] = (uint8_t)j;
                adj[j][adj_deg[j]++] = (uint8_t)i;
                edges2++;
            }
        }
    }

    /* Check blocking */
    int holes = 0;
    int multi_fibers = 0;
    int max_fiber = 0;
    for (int i = 0; i < q; i++) {
        for (int j = i + 1; j < q; j++) {
            uint8_t cnt[125];
            memset(cnt, 0, (size_t)Q);
            for (int w = 0; w < n; w++) {
                int idx = 0;
                for (int k = 0; k < q; k++) {
                    if (k == i || k == j) continue;
                    idx = idx * q + words[w][k];
                }
                cnt[idx]++;
            }
            for (int p = 0; p < Q; p++) {
                if (cnt[p] == 0) holes++;
                if (cnt[p] > 1) multi_fibers++;
                if (cnt[p] > max_fiber) max_fiber = cnt[p];
            }
        }
    }

    int M = blossom_max_matching(n, adj_deg, adj, NULL);

    double t0 = now_sec();
    int ov = -1, D = -1;
    if (q == 4) {
        uint64_t tmask[4] = {0, 0, 0, 0};
        for (int i = 0; i < n; i++) {
            int w = (words[i][0] << 6) | (words[i][1] << 4) | (words[i][2] << 2) | words[i][3];
            tmask[w >> 6] |= (1ULL << (w & 63));
        }
        int bi = 0;
        ov = max_overlap_q4(tmask, -1, &bi);
        D = n + 16 - 2 * ov;
    } else {
        Q5BestOA boa;
        memset(&boa, 0, sizeof(boa));
        ov = max_overlap_q5(words, n, -1, 0, &boa);
        D = n + 125 - 2 * ov;
    }
    double dt = now_sec() - t0;

    printf("file=%s q=%d |T|=%d c=%d dmin=%d holes=%d edges2=%d M=%d M/c=%.6f max_ov=%d L1_D=%d M_ub=%d M/c_ub=%.6f time=%.4fs\n",
           argv[2], q, n, c, dmin, holes, edges2, M, (c > 0 ? (double)M / c : 0.0),
           ov, D, (c + D) / 2, (c > 0 ? (double)(c + D) / (2.0 * c) : 0.0), dt);
    return (dmin >= 2 && holes == 0) ? 0 : 2;
}
