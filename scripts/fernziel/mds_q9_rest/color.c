/* color.c: Zerlegung einer Wortmenge W (n Wörter der Länge k über [q]) in L Schichten der Größe n/L,
   so dass zwei Wörter derselben Schicht höchstens T Koordinaten gemeinsam haben.
   Konfliktgraph: Kante, wenn agree >= T+1 (über Gruppierung nach (T+1)-Projektionen).
   DSATUR-Backtracking, Symmetriebrechung durch neue Farben nur in aufsteigender Reihenfolge.
   Eingabe (stdin): n k q T L, dann n Wörter. Ausgabe: je Lösung eine Zeile mit n Farben (0..L-1).
   Argument 1: Höchstzahl Lösungen (0 = alle). stderr: Anzahl, Knoten, Kanten. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, k, q, T, L, cap;
static unsigned char *W;
static int *adjstart, *adj;        /* CSR */
static int *col, *csize, ncol = 0;
static int *forb;                  /* forb[v*L + c] = Zahl der Nachbarn mit Farbe c */
static long long nsol = 0, nodes = 0, maxsol = 0;
static int cmpkey_k; static unsigned long long *keys; static int *ord;
static int cmp(const void *a, const void *b) { unsigned long long x = keys[*(int*)a], y = keys[*(int*)b]; return x < y ? -1 : x > y; }
static int done = 0;
static int search(int colored) {
    nodes++;
    if (colored == n) {
        nsol++;
        for (int v = 0; v < n; v++) printf(v ? " %d" : "%d", col[v]);
        printf("\n");
        return maxsol && nsol >= maxsol;
    }
    /* wähle ungefärbten Knoten mit wenigsten Optionen */
    int best = -1, bestopt = 1 << 30;
    for (int v = 0; v < n; v++) if (col[v] < 0) {
        int opt = 0;
        for (int c = 0; c < ncol; c++) if (!forb[v * L + c] && csize[c] < cap) opt++;
        if (ncol < L) opt++;
        if (opt < bestopt) { bestopt = opt; best = v; if (opt <= 1) break; }
    }
    if (bestopt == 0) return 0;
    int v = best, lim = ncol < L ? ncol + 1 : ncol;
    for (int c = 0; c < lim; c++) {
        if (c < ncol && (forb[v * L + c] || csize[c] >= cap)) continue;
        int isnew = (c == ncol);
        if (isnew) ncol++;
        col[v] = c; csize[c]++;
        for (int e = adjstart[v]; e < adjstart[v + 1]; e++) forb[adj[e] * L + c]++;
        int stop = search(colored + 1);
        for (int e = adjstart[v]; e < adjstart[v + 1]; e++) forb[adj[e] * L + c]--;
        col[v] = -1; csize[c]--;
        if (isnew) ncol--;
        if (stop) return 1;
    }
    return 0;
}
int main(int argc, char **argv) {
    if (argc > 1) maxsol = atoll(argv[1]);
    if (scanf("%d %d %d %d %d", &n, &k, &q, &T, &L) != 5) return 1;
    cap = n / L;
    W = malloc((size_t)n * k);
    for (int i = 0; i < n * k; i++) { int s; if (scanf("%d", &s) != 1) return 1; W[i] = s; }
    /* Kanten sammeln: für jede (T+1)-Teilmenge S Wörter nach Projektion sortieren */
    int s = T + 1;
    int sub[16]; for (int i = 0; i < s; i++) sub[i] = i;
    size_t ecap = 1 << 20, ne = 0; int *E = malloc(sizeof(int) * 2 * ecap);
    keys = malloc(sizeof(unsigned long long) * n); ord = malloc(sizeof(int) * n);
    while (1) {
        for (int v = 0; v < n; v++) { unsigned long long key = 0; for (int i = 0; i < s; i++) key = key * q + W[v * k + sub[i]]; keys[v] = key; ord[v] = v; }
        qsort(ord, n, sizeof(int), cmp);
        for (int a = 0; a < n; ) {
            int b = a; while (b < n && keys[ord[b]] == keys[ord[a]]) b++;
            for (int i = a; i < b; i++) for (int j = i + 1; j < b; j++) {
                if (ne >= ecap) { ecap *= 2; E = realloc(E, sizeof(int) * 2 * ecap); }
                E[2 * ne] = ord[i]; E[2 * ne + 1] = ord[j]; ne++;
            }
            a = b;
        }
        int i = s - 1; while (i >= 0 && sub[i] == k - s + i) i--;
        if (i < 0) break;
        sub[i]++; for (int j = i + 1; j < s; j++) sub[j] = sub[j - 1] + 1;
    }
    /* CSR (Mehrfachkanten sind harmlos) */
    adjstart = calloc(n + 1, sizeof(int));
    for (size_t e = 0; e < ne; e++) { adjstart[E[2 * e] + 1]++; adjstart[E[2 * e + 1] + 1]++; }
    for (int v = 0; v < n; v++) adjstart[v + 1] += adjstart[v];
    adj = malloc(sizeof(int) * 2 * ne); int *fill = calloc(n, sizeof(int));
    for (size_t e = 0; e < ne; e++) { int a = E[2 * e], b = E[2 * e + 1]; adj[adjstart[a] + fill[a]++] = b; adj[adjstart[b] + fill[b]++] = a; }
    free(E);
    col = malloc(sizeof(int) * n); for (int v = 0; v < n; v++) col[v] = -1;
    csize = calloc(L, sizeof(int)); forb = calloc((size_t)n * L, sizeof(int));
    if (n % L == 0) search(0);
    fprintf(stderr, "color: n=%d L=%d T=%d Kanten(mit Vielfachheit)=%zu Lösungen=%lld Knoten=%lld\n", n, L, T, ne, nsol, nodes);
    return 0;
}
