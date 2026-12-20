/* cand.c: Alle Wörter w in [q]^k, die mit jedem Wort eines Codes X höchstens T Koordinaten gemeinsam haben.
   Eingabe (stdin): q k N T, dann N Zeilen mit je k Symbolen. Ausgabe: Kandidaten, je Zeile k Symbole.
   Backtracking über Koordinaten, Zähler je X-Wort, Abbruch sobald ein Zähler T+1 erreicht. */
#include <stdio.h>
#include <stdlib.h>
static int q, k, N, T;
static unsigned char *X;          /* N*k */
static int *byval;                /* Listen: Wörter mit X[.][i]==v */
static int *bvstart, *bvlen;
static int *cnt;
static int w[32];
static long long found = 0, nodes = 0;
static void rec(int i) {
    nodes++;
    if (i == k) {
        found++;
        for (int j = 0; j < k; j++) printf(j ? " %d" : "%d", w[j]);
        printf("\n");
        return;
    }
    for (int v = 0; v < q; v++) {
        int base = bvstart[i * q + v], len = bvlen[i * q + v], ok = 1, j;
        for (j = 0; j < len; j++) {
            int x = byval[base + j];
            if (++cnt[x] > T) { ok = 0; j++; break; }
        }
        if (ok) { w[i] = v; rec(i + 1); }
        for (int jj = 0; jj < j; jj++) cnt[byval[base + jj]]--;
    }
}
int main(void) {
    if (scanf("%d %d %d %d", &q, &k, &N, &T) != 4) return 1;
    X = malloc((size_t)N * k);
    for (int n = 0; n < N; n++) for (int i = 0; i < k; i++) { int s; if (scanf("%d", &s) != 1) return 1; X[n * k + i] = s; }
    byval = malloc(sizeof(int) * N * k); bvstart = calloc(k * q, sizeof(int)); bvlen = calloc(k * q, sizeof(int));
    int pos = 0;
    for (int i = 0; i < k; i++) for (int v = 0; v < q; v++) {
        bvstart[i * q + v] = pos;
        for (int n = 0; n < N; n++) if (X[n * k + i] == v) byval[pos++] = n;
        bvlen[i * q + v] = pos - bvstart[i * q + v];
    }
    cnt = calloc(N, sizeof(int));
    rec(0);
    fprintf(stderr, "cand: q=%d k=%d N=%d T=%d found=%lld nodes=%lld\n", q, k, N, T, found, nodes);
    return 0;
}
