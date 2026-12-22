/* nebenklassen.c -- alle p-Mengen S in F_p^r mit 0 in S, auf denen jedes von L
 * gegebenen linearen Funktionalen injektiv ist (vollstaendige Rueckverfolgung).
 *
 * Eingabe (stdin):  p r L, danach L Zeilen mit je r Koeffizienten.
 * Ausgabe (stdout): eine Zeile "S d x1 ... x_{p-1}" je Loesung mit affiner Dimension d >= 2
 *                   (Punkte als Zahlen zur Basis p, 0 weggelassen),
 *                   am Ende "ZAHL n1 n2 ... nr knoten": Loesungen je Dimension 1..r, Suchknoten.
 * Jede Menge S mit 0 in S wird genau einmal gezaehlt (Punkte aufsteigend).
 * Nur Standardbibliothek. gcc -O2 -o nebenklassen nebenklassen.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXW 8
#define MAXR 8
typedef unsigned long long u64;

static int p, r, L, W;
static long N;
static u64 *mask;            /* mask[x*W + w] */
static long sol_dim[MAXR + 1];
static unsigned long long nodes;
static int chosen[64];

static int rank_of(const int *pts, int k) {
    int m[64][MAXR];
    for (int i = 0; i < k; i++) {
        long x = pts[i];
        for (int j = 0; j < r; j++) { m[i][j] = x % p; x /= p; }
    }
    int rank = 0;
    for (int col = 0; col < r && rank < k; col++) {
        int piv = -1;
        for (int i = rank; i < k; i++) if (m[i][col]) { piv = i; break; }
        if (piv < 0) continue;
        for (int j = 0; j < r; j++) { int t = m[rank][j]; m[rank][j] = m[piv][j]; m[piv][j] = t; }
        int inv = 1;
        for (int e = 0; e < p - 2; e++) inv = inv * m[rank][col] % p;
        for (int j = 0; j < r; j++) m[rank][j] = m[rank][j] * inv % p;
        for (int i = 0; i < k; i++) if (i != rank && m[i][col]) {
            int f = m[i][col];
            for (int j = 0; j < r; j++) m[i][j] = ((m[i][j] - f * m[rank][j]) % p + p) % p;
        }
        rank++;
    }
    return rank;
}

static void rec(int k, const int *cand, int nc) {
    nodes++;
    if (k == p - 1) {
        int d = rank_of(chosen, k);
        sol_dim[d]++;
        if (d >= 2) {
            printf("S %d", d);
            for (int i = 0; i < k; i++) printf(" %d", chosen[i]);
            printf("\n");
        }
        return;
    }
    if (nc < p - 1 - k) return;
    int *next = malloc(sizeof(int) * (nc > 0 ? nc : 1));
    for (int i = 0; i < nc; i++) {
        int x = cand[i];
        if (nc - i < p - 1 - k) break;
        const u64 *mx = mask + (long)x * W;
        int nn = 0;
        for (int j = i + 1; j < nc; j++) {
            const u64 *my = mask + (long)cand[j] * W;
            u64 acc = 0;
            for (int w = 0; w < W; w++) acc |= mx[w] & my[w];
            if (!acc) next[nn++] = cand[j];
        }
        chosen[k] = x;
        rec(k + 1, next, nn);
    }
    free(next);
}

int main(void) {
    static int lam[512][MAXR];
    if (scanf("%d %d %d", &p, &r, &L) != 3 || r > MAXR || L > 512) return 2;
    for (int l = 0; l < L; l++)
        for (int j = 0; j < r; j++) if (scanf("%d", &lam[l][j]) != 1) return 2;
    W = (L * p + 63) / 64;
    if (W > MAXW) return 2;
    N = 1;
    for (int j = 0; j < r; j++) N *= p;
    mask = calloc((size_t)N * W, sizeof(u64));
    int *cand = malloc(sizeof(int) * N);
    int nc = 0;
    for (long x = 1; x < N; x++) {
        int c[MAXR]; long y = x;
        for (int j = 0; j < r; j++) { c[j] = y % p; y /= p; }
        int ok = 1;
        for (int l = 0; l < L; l++) {
            int v = 0;
            for (int j = 0; j < r; j++) v += lam[l][j] * c[j];
            v %= p;
            if (v == 0) ok = 0;          /* kollidiert mit dem Punkt 0 */
            int bit = l * p + v;
            mask[x * W + bit / 64] |= 1ULL << (bit % 64);
        }
        if (ok) cand[nc++] = (int)x;
    }
    rec(0, cand, nc);
    printf("ZAHL");
    for (int d = 1; d <= r; d++) printf(" %ld", sol_dim[d]);
    printf(" %llu\n", nodes);
    return 0;
}
