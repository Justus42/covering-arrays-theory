/* cand2.c: wie cand.c (alle w in [q]^k mit Übereinstimmung <= T mit jedem Wort von X), aber für X mit
   Stärke T und Index 1 (MDS-Schicht): Zu jeder T-Menge S liegt genau ein Codewort c_S mit c_S|S = w|S.
   w ist Kandidat <=> für jede T-Menge S und jede Spalte j > max S: w_j != c_S[j].
   Tiefensuche über die Spalten; beim Setzen von Spalte j werden die Werte c_S[j] für alle T-Mengen
   S in {0..j-1} verboten (Projektionstabellen je T-Menge). Prüft Index 1 auf jeder T-Menge.
   Eingabe (stdin): q k N T, dann N Wörter. Ausgabe: Kandidaten; stderr: Anzahl, Knoten. */
#include <stdio.h>
#include <stdlib.h>
static int q, k, N, T, nsub;
static unsigned char *X;
static int (*sub)[16];
static unsigned int **tab;          /* tab[s][Projektion] = Wortindex */
static int *bylast[32], nbylast[32]; /* T-Mengen mit max S = j-1 ... gruppiert nach Endpunkt */
static int w[32];
static long long found = 0, nodes = 0;
static void rec(int j) {
    nodes++;
    if (j == k) { found++; for (int i = 0; i < k; i++) printf(i ? " %d" : "%d", w[i]); printf("\n"); return; }
    int forb[32] = {0};
    if (j >= T) {
        /* alle T-Mengen S in {0..j-1}: Endpunkt e = max S <= j-1 */
        for (int e = T - 1; e < j; e++)
            for (int a = 0; a < nbylast[e]; a++) {
                int s = bylast[e][a]; unsigned int key = 0;
                for (int i = 0; i < T; i++) key = key * q + w[sub[s][i]];
                forb[X[(size_t)tab[s][key] * k + j]] = 1;
            }
    }
    for (int v = 0; v < q; v++) if (!forb[v]) { w[j] = v; rec(j + 1); }
}
int main(void) {
    if (scanf("%d %d %d %d", &q, &k, &N, &T) != 4) return 1;
    X = malloc((size_t)N * k);
    for (size_t i = 0; i < (size_t)N * k; i++) { int s; if (scanf("%d", &s) != 1) return 1; X[i] = s; }
    long long qT = 1; for (int i = 0; i < T; i++) qT *= q;
    if (qT != N) { fprintf(stderr, "cand2: N != q^T\n"); return 2; }
    /* T-Mengen aufzählen */
    int cap = 1; for (int i = 0; i < T; i++) cap = cap * (k - i) / (i + 1);
    sub = malloc(sizeof(*sub) * cap); tab = malloc(sizeof(*tab) * cap);
    int c[16]; for (int i = 0; i < T; i++) c[i] = i;
    nsub = 0;
    while (1) {
        for (int i = 0; i < T; i++) sub[nsub][i] = c[i];
        nsub++;
        int i = T - 1; while (i >= 0 && c[i] == k - T + i) i--;
        if (i < 0) break;
        c[i]++; for (int j = i + 1; j < T; j++) c[j] = c[j - 1] + 1;
    }
    for (int e = 0; e < k; e++) { bylast[e] = malloc(sizeof(int) * nsub); nbylast[e] = 0; }
    for (int s = 0; s < nsub; s++) {
        int e = sub[s][T - 1]; bylast[e][nbylast[e]++] = s;
        tab[s] = malloc(sizeof(unsigned int) * qT);
        for (long long x = 0; x < qT; x++) tab[s][x] = 0xffffffffu;
        for (int n = 0; n < N; n++) {
            unsigned int key = 0; for (int i = 0; i < T; i++) key = key * q + X[(size_t)n * k + sub[s][i]];
            if (tab[s][key] != 0xffffffffu) { fprintf(stderr, "cand2: X nicht Index 1 auf T-Menge %d\n", s); return 3; }
            tab[s][key] = n;
        }
    }
    rec(0);
    fprintf(stderr, "cand2: Kandidaten=%lld Knoten=%lld T-Mengen=%d\n", found, nodes, nsub);
    return 0;
}
