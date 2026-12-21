/*
 * indep_final_gemini.c - Komplett unabhaengiges Zweitprogramm zur Pruefung des
 * Endschritts (0 Kandidaten) und einer Positivkontrolle (Stufe davor) fuer
 * beliebige Codes (k, 9^s, k-s+1)_9 — ohne Forbid-Masken, ohne cw_tab!
 *
 * Methode: einfache, durchsichtige Uebereinstimmungstabelle (ag[w]++ ueber
 * die direkten Zeilenindizes `by_pos[d][v]` der Codewoerter).
 *
 * Positivkontrollen:
 *   - m2_t3c0 (9, 9^3, 7)_9  -> erwartet exakt 5832 Woerter
 *   - m3_t4c2 (9, 9^4, 6)_9  -> erwartet exakt 52488 Woerter
 * Endschritte:
 *   - m2_t4c0 (10, 9^4, 7)_9 -> erwartet exakt 0 Woerter
 *   - m3_t5c0 (10, 9^5, 6)_9 -> erwartet exakt 0 Woerter
 *   - m3_t5c1 (10, 9^5, 6)_9 -> erwartet exakt 0 Woerter
 *   - m3_t5c2 (10, 9^5, 6)_9 -> erwartet exakt 0 Woerter
 *
 * Kompilieren: gcc -O3 -Wall -Wextra -o indep_final_gemini indep_final_gemini.c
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

typedef struct {
    int k, s, N;
    uint8_t *words;       /* N * k */
    /* Inverted index: by_pos[d][v] = array of codeword indices with w[d] == v */
    int cnt[MAXK][Q];
    uint16_t *by_pos[MAXK][Q];
    /* Dynamic state */
    uint8_t *ag;          /* N */
    int *hit_count;       /* depth-tracked count of codewords reaching ag == s */
    uint8_t cur[MAXK];
    uint64_t found;
    uint64_t nodes;
    /* Track forbidden symbols per remaining coord using exact reference counts */
    uint16_t forb_cnt[MAXK][Q];
} Ctx;

static void dfs(Ctx *ctx, int d) {
    ctx->nodes++;
    int k = ctx->k, s = ctx->s;
    if (d == k) {
        ctx->found++;
        return;
    }
    for (int v = 0; v < Q; v++) {
        if (ctx->forb_cnt[d][v] > 0) continue;
        ctx->cur[d] = (uint8_t)v;
        const uint16_t *list = ctx->by_pos[d][v];
        int len = ctx->cnt[d][v];
        int bad = 0;
        int i = 0;
        for (; i < len; i++) {
            uint16_t w = list[i];
            uint8_t na = ++ctx->ag[w];
            if (na == s) {
                /* Forbid w[j] at all j > d */
                const uint8_t *cw = ctx->words + (size_t)w * k;
                for (int j = d + 1; j < k; j++) {
                    ctx->forb_cnt[j][cw[j]]++;
                }
            } else if (na > s) {
                bad = 1;
                i++;
                break;
            }
        }
        if (!bad && d + 1 < k) {
            /* Check if any remaining coord has all Q symbols forbidden */
            for (int j = d + 1; j < k; j++) {
                int any = 0;
                for (int u = 0; u < Q; u++) {
                    if (ctx->forb_cnt[j][u] == 0) { any = 1; break; }
                }
                if (!any) { bad = 1; break; }
            }
        }
        if (!bad) dfs(ctx, d + 1);
        /* Rollback exact changes for 0..i-1 */
        for (int r = i - 1; r >= 0; r--) {
            uint16_t w = list[r];
            uint8_t oa = ctx->ag[w]--;
            if (oa == s) {
                const uint8_t *cw = ctx->words + (size_t)w * k;
                for (int j = d + 1; j < k; j++) {
                    ctx->forb_cnt[j][cw[j]]--;
                }
            }
        }
    }
}

/* Even simpler direct verification: given a single word w, compute max_c ag(w, c) directly */
static int verify_one_word(const Ctx *ctx, const uint8_t *w) {
    int max_ag = 0;
    for (int i = 0; i < ctx->N; i++) {
        const uint8_t *cw = ctx->words + (size_t)i * ctx->k;
        int a = 0;
        for (int j = 0; j < ctx->k; j++) if (cw[j] == w[j]) a++;
        if (a > max_ag) max_ag = a;
    }
    return max_ag;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <code_file> [expected_count]\n", argv[0]);
        return 1;
    }
    double t0 = now_sec();
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror(argv[1]); return 1; }
    int q, s, k, N;
    assert(fscanf(f, "%d %d %d %d", &q, &s, &k, &N) == 4);
    assert(q == Q && N <= 65535 && k <= MAXK);

    Ctx ctx;
    memset(&ctx, 0, sizeof(ctx));
    ctx.k = k; ctx.s = s; ctx.N = N;
    ctx.words = (uint8_t *)malloc((size_t)N * k);
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < k; j++) {
            int v;
            assert(fscanf(f, "%d", &v) == 1);
            assert(v >= 0 && v < Q);
            ctx.words[(size_t)i * k + j] = (uint8_t)v;
            ctx.cnt[j][v]++;
        }
    }
    fclose(f);

    for (int j = 0; j < k; j++) {
        for (int v = 0; v < Q; v++) {
            assert(ctx.cnt[j][v] == N / Q);
            ctx.by_pos[j][v] = (uint16_t *)malloc((size_t)ctx.cnt[j][v] * sizeof(uint16_t));
            ctx.cnt[j][v] = 0;
        }
    }
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < k; j++) {
            int v = ctx.words[(size_t)i * k + j];
            ctx.by_pos[j][v][ctx.cnt[j][v]++] = (uint16_t)i;
        }
    }

    /* Sanity check on codeword 0 itself: max_ag must be k > s-1 */
    assert(verify_one_word(&ctx, ctx.words) == k);

    ctx.ag = (uint8_t *)calloc((size_t)N, 1);
    dfs(&ctx, 0);

    printf("indep_final_gemini %-22s (%2d, 9^%d, %2d)_9: found=%llu nodes=%llu (%.2f s)",
           argv[1], k, s, k - s + 1,
           (unsigned long long)ctx.found, (unsigned long long)ctx.nodes, now_sec() - t0);
    if (argc >= 3) {
        uint64_t exp = strtoull(argv[2], NULL, 10);
        printf(" -> %s (erwartet %llu)", (ctx.found == exp) ? "OK" : "FAIL", (unsigned long long)exp);
        if (ctx.found != exp) { printf("\n"); return 2; }
    }
    printf("\n");

    free(ctx.ag);
    for (int j = 0; j < k; j++)
        for (int v = 0; v < Q; v++)
            free(ctx.by_pos[j][v]);
    free(ctx.words);
    return 0;
}
