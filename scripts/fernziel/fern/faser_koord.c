/* faser_koord.c -- Idee FASER-KOORD (Auftrag IDEEN-FERN, 08.12.2026).
 * Gesucht: q-Mengen Gamma_1..Gamma_n in einer abelschen Gruppe G (|G| = M) mit Gamma_i + Gamma_j = G fuer alle i != j.
 * Dann ist jede Faser {x in [q]^n : Summe gamma_i(x_i) = h} eine Treffermenge aller 2-Flaechen: CAN(n-2,n,q) <= floor(q^n / M).
 * OBdA 0 in Gamma_i (Translation). Graph: Ecken = q-Mengen mit 0, Kante = Summenmenge voll; Schleife, wenn S+S = G.
 * Ausgabe: groesste Familiengroesse n_max (Clique mit Wiederholung bei Schleife), gedeckelt bei ncap; ein Zeuge.
 * Aufruf: faser_koord q ncap m1 [m2 [m3]]   (G = Z_m1 x ... x Z_m4). Nur Standardbibliothek. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#define MAXM 32
static int q, M, ncap, m[4] = {1, 1, 1, 1};
static int addt[MAXM][MAXM];
static uint32_t *sets; static int nsets;
static uint32_t full;
static uint64_t **adj; static int W;
static char *loop_;
static int best, bestset[16], cur[16];
static unsigned long long nodes; static const unsigned long long NODELIM = 4000000000ULL;
static uint32_t shift(uint32_t S, int a) { uint32_t r = 0; for (int g = 0; g < M; g++) if (S >> g & 1) r |= 1u << addt[g][a]; return r; }
static uint32_t sumset(uint32_t A, uint32_t B) { uint32_t r = 0; for (int a = 0; a < M; a++) if (A >> a & 1) r |= shift(B, a); return r; }
static void gen(int start, int cnt, uint32_t S) {
    if (cnt == q) { sets[nsets++] = S; return; }
    for (int g = start; g < M; g++) gen(g + 1, cnt + 1, S | 1u << g);
}
static void dfs(int depth, uint64_t *cand, int last) {
    if (depth > best) { best = depth; memcpy(bestset, cur, sizeof(int) * (size_t)depth); }
    if (best >= ncap || nodes > NODELIM) return;
    uint64_t *nc = malloc(sizeof(uint64_t) * (size_t)W);
    for (int v = last < 0 ? 0 : last; v < nsets; v++) {
        if (!(cand[v >> 6] >> (v & 63) & 1)) continue;
        if (v == last && !loop_[v]) continue;
        nodes++;
        int cnt = 0;
        for (int w = 0; w < W; w++) { nc[w] = cand[w] & adj[v][w]; }
        if (loop_[v]) nc[v >> 6] |= 1ULL << (v & 63); else nc[v >> 6] &= ~(1ULL << (v & 63));
        /* nur Ecken >= v zaehlen */
        for (int w = v >> 6; w < W; w++) { uint64_t x = nc[w]; if (w == (v >> 6)) x &= ~0ULL << (v & 63); cnt += __builtin_popcountll(x); }
        if (!loop_[v] && depth + 1 + cnt <= best) continue;
        if (loop_[v]) { cur[depth] = v; /* Schleife: beliebig oft wiederholbar */
            if (ncap > best) { for (int d = depth; d < ncap; d++) cur[d] = v; best = ncap; memcpy(bestset, cur, sizeof(int) * (size_t)ncap); }
            break; }
        cur[depth] = v;
        dfs(depth + 1, nc, v);
        if (best >= ncap || nodes > NODELIM) break;
    }
    free(nc);
}
int main(int argc, char **argv) {
    if (argc < 4) return 2;
    q = atoi(argv[1]); ncap = atoi(argv[2]);
    for (int i = 3; i < argc && i < 7; i++) m[i - 3] = atoi(argv[i]);
    M = m[0] * m[1] * m[2] * m[3]; if (M > MAXM || ncap > 16) return 2;
    for (int a = 0; a < M; a++) for (int b = 0; b < M; b++) {
        int r = 0, mult = 1, x = a, y = b;
        for (int i = 0; i < 4; i++) { r += ((x % m[i] + y % m[i]) % m[i]) * mult; mult *= m[i]; x /= m[i]; y /= m[i]; }
        addt[a][b] = r;
    }
    full = (M == 32) ? 0xffffffffu : ((1u << M) - 1);
    size_t cap = 1; for (int i = 1; i < q; i++) cap = cap * (size_t)(M - i) / (size_t)i; cap += 8;
    sets = malloc(sizeof(uint32_t) * cap); gen(1, 1, 1u);
    W = (nsets + 63) / 64; adj = malloc(sizeof(uint64_t *) * (size_t)nsets); loop_ = calloc((size_t)nsets, 1);
    /* Verschiebungen vorab */
    uint32_t *sh = malloc(sizeof(uint32_t) * (size_t)nsets * (size_t)M);
    for (int i = 0; i < nsets; i++) for (int a = 0; a < M; a++) sh[(size_t)i * M + a] = shift(sets[i], a);
    long long edges = 0, loops = 0;
    for (int i = 0; i < nsets; i++) {
        adj[i] = calloc((size_t)W, sizeof(uint64_t));
        int el[MAXM], ne = 0; for (int a = 0; a < M; a++) if (sets[i] >> a & 1) el[ne++] = a;
        for (int j = 0; j < nsets; j++) {
            uint32_t r = 0; for (int e = 0; e < ne; e++) r |= sh[(size_t)j * M + el[e]];
            if (r == full) { if (i == j) { loop_[i] = 1; loops++; } else { adj[i][j >> 6] |= 1ULL << (j & 63); if (i < j) edges++; } }
        }
    }
    uint64_t *all = malloc(sizeof(uint64_t) * (size_t)W); memset(all, 0xff, sizeof(uint64_t) * (size_t)W);
    clock_t t0 = clock();
    best = 0; dfs(0, all, -1);
    double qn = 1; for (int i = 0; i < ncap; i++) qn *= q;
    printf("q=%d G=Z%d", q, m[0]); if (m[1] > 1) printf("xZ%d", m[1]); if (m[2] > 1) printf("xZ%d", m[2]); if (m[3] > 1) printf("xZ%d", m[3]);
    printf(" M=%d Mengen=%d Kanten=%lld Schleifen=%lld n_max%s%d Knoten=%llu%s Zeit=%.1fs", M, nsets, edges, loops, best >= ncap ? ">=" : "=", best, nodes, nodes > NODELIM ? "(LIMIT)" : "", (double)(clock() - t0) / CLOCKS_PER_SEC);
    if (best >= ncap) printf(" => CAN(%d,%d,%d) <= %lld", ncap - 2, ncap, q, (long long)(qn / M));
    printf("\n  Zeuge:");
    for (int d = 0; d < best; d++) { printf(" {"); int f = 1; for (int g = 0; g < M; g++) if (sets[bestset[d]] >> g & 1) { printf(f ? "%d" : ",%d", g); f = 0; } printf("}"); }
    printf("\n"); fflush(stdout);
    /* Selbstpruefung des Zeugen */
    for (int a = 0; a < best; a++) for (int b = a + 1; b < best; b++) if (sumset(sets[bestset[a]], sets[bestset[b]]) != full) { printf("  FEHLER Zeuge\n"); return 1; }
    return 0;
}
