/* gruppen_sonde.c -- Sonde GRUPPEN (Auftrag IDEEN-FERN, 08.12.2026): S in G, |S| = q, 1 in S, mit S b S = G fuer alle b.
 * Eingabe (stdin): M q neustarts zuege seed, dann die Multiplikationstafel (M x M, Element 0 = Eins).
 * Zielfunktion f(S) = Summe_b |G \ S b S|; simuliertes Abkuehlen ueber Tausch eines Elements (Eins bleibt).
 * Ausgabe: kleinstes f je Lauf-Block; bei f = 0 die Menge S. Nur Standardbibliothek. M <= 128. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define MAXM 128
static int M, q; static unsigned char T[MAXM][MAXM];
static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int cost(const int *S) {
    int miss = 0;
    for (int b = 0; b < M; b++) {
        uint64_t m0 = 0, m1 = 0;
        for (int i = 0; i < q; i++) { const unsigned char *row = T[T[S[i]][b]];
            for (int j = 0; j < q; j++) { int g = row[S[j]]; if (g < 64) m0 |= 1ULL << g; else m1 |= 1ULL << (g - 64); } }
        miss += M - __builtin_popcountll(m0) - __builtin_popcountll(m1);
    }
    return miss;
}
int main(void) {
    int restarts, moves; unsigned long long seed;
    if (scanf("%d %d %d %d %llu", &M, &q, &restarts, &moves, &seed) != 5 || M > MAXM) return 2;
    for (int a = 0; a < M; a++) for (int b = 0; b < M; b++) { int x; if (scanf("%d", &x) != 1) return 2; T[a][b] = (unsigned char)x; }
    rs = seed * 0x9E3779B97F4A7C15ULL + 12345;
    int best = 1 << 30, bestS[64];
    for (int r = 0; r < restarts && best > 0; r++) {
        int S[64], in[MAXM]; memset(in, 0, sizeof in); S[0] = 0; in[0] = 1;
        for (int i = 1; i < q; i++) { int g; do g = (int)(rnd() % (uint64_t)M); while (in[g]); S[i] = g; in[g] = 1; }
        int cur = cost(S);
        double temp = 2.0;
        for (int mv = 0; mv < moves && cur > 0; mv++) {
            int i = 1 + (int)(rnd() % (uint64_t)(q - 1)), g; do g = (int)(rnd() % (uint64_t)M); while (in[g]);
            int old = S[i]; S[i] = g; int c = cost(S);
            if (c <= cur || (double)(rnd() >> 11) / 9007199254740992.0 < exp((cur - c) / temp)) { in[old] = 0; in[g] = 1; cur = c; }
            else S[i] = old;
            temp = 2.0 * (1.0 - (double)mv / moves) + 0.05;
            if (cur < best) { best = cur; memcpy(bestS, S, sizeof(int) * (size_t)q); }
        }
        if (cur < best) { best = cur; memcpy(bestS, S, sizeof(int) * (size_t)q); }
    }
    printf("%d", best); for (int i = 0; i < q; i++) printf(" %d", bestS[i]); printf("\n");
    return 0;
}
