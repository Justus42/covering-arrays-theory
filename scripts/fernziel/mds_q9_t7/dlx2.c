/* dlx2.c: Knuths Algorithm X (Dancing Links), alle exakten Überdeckungen, Spaltenwahl: kleinste Spalte,
   Abbruch der Suche bei Größe <= 1 (Größen-Buckets gemessen langsamer, siehe Bericht).
   Zwei Eingabeformen (stdin):
     R: "R ncols nrows" und je Zeile "len c_1 ... c_len" (wie dlx.c);
     W: "W k q t nX nC", dann nX Wörter (Schicht X) und nC Wörter (Kandidaten) der Länge k.
        Spalten = (t-Menge, Muster), die X nicht trifft; Zeile = Kandidat. Trifft ein Kandidat ein von X
        getroffenes Muster, Abbruch (Fehler). Gibt es ein offenes Muster ohne Kandidat: 0 Lösungen.
   Ausgabe: je Lösung die Zeilenindizes; stderr: Lösungen, Knoten. Argumente: maxsol (0 = alle), maxnodes. */
#include <stdio.h>
#include <stdlib.h>
typedef struct { int L, R, U, D, C, row; } Node;
static Node *nd; static int *S; static int ncols, nrows;
static int *sol; static long long nsol = 0, nodes = 0, maxsol = 0, maxnodes = 0;
static void cover(int c) {
    nd[nd[c].R].L = nd[c].L; nd[nd[c].L].R = nd[c].R; 
    for (int i = nd[c].D; i != c; i = nd[i].D)
        for (int j = nd[i].R; j != i; j = nd[j].R) { nd[nd[j].D].U = nd[j].U; nd[nd[j].U].D = nd[j].D; S[nd[j].C]--; }
}
static void uncover(int c) {
    for (int i = nd[c].U; i != c; i = nd[i].U)
        for (int j = nd[i].L; j != i; j = nd[j].L) { S[nd[j].C]++; nd[nd[j].D].U = j; nd[nd[j].U].D = j; }
    nd[nd[c].R].L = c; nd[nd[c].L].R = c;
}
static int search(int k) {
    nodes++;
    if (maxnodes && nodes >= maxnodes) return 1;
    if (nd[0].R == 0) {
        nsol++;
        for (int i = 0; i < k; i++) printf(i ? " %d" : "%d", sol[i]);
        printf("\n");
        return maxsol && nsol >= maxsol;
    }
    int c = 0, best = 1 << 30;
    for (int j = nd[0].R; j != 0; j = nd[j].R) if (S[j] < best) { best = S[j]; c = j; if (best <= 1) break; }
    if (best == 0) return 0;
    cover(c);
    int stop = 0;
    for (int r = nd[c].D; r != c && !stop; r = nd[r].D) {
        sol[k] = nd[r].row;
        for (int j = nd[r].R; j != r; j = nd[j].R) cover(nd[j].C);
        stop = search(k + 1);
        for (int j = nd[r].L; j != r; j = nd[j].L) uncover(nd[j].C);
    }
    uncover(c);
    return stop;
}
static size_t cap, used;
static void init_cols(void) {
    cap = (size_t)ncols + 1 + 1024; used = ncols + 1;
    nd = malloc(cap * sizeof(Node)); S = calloc(ncols + 1, sizeof(int));
    for (int c = 0; c <= ncols; c++) { nd[c].L = c ? c - 1 : ncols; nd[c].R = c < ncols ? c + 1 : 0; nd[c].U = nd[c].D = c; nd[c].C = c; }
}
static void add_row(int r, int len, const int *cs) {
    int first = -1;
    for (int t = 0; t < len; t++) {
        int c = cs[t] + 1;
        if (used >= cap) { cap *= 2; nd = realloc(nd, cap * sizeof(Node)); }
        int x = used++;
        nd[x].C = c; nd[x].row = r; nd[x].D = c; nd[x].U = nd[c].U; nd[nd[c].U].D = x; nd[c].U = x; S[c]++;
        if (first < 0) { first = x; nd[x].L = nd[x].R = x; }
        else { nd[x].R = first; nd[x].L = nd[first].L; nd[nd[first].L].R = x; nd[first].L = x; }
    }
}
int main(int argc, char **argv) {
    if (argc > 1) maxsol = atoll(argv[1]);
    if (argc > 2) maxnodes = atoll(argv[2]);
    char mode[4];
    if (scanf("%3s", mode) != 1) return 1;
    int skip = 0;
    if (mode[0] == 'R') {
        if (scanf("%d %d", &ncols, &nrows) != 2) return 1;
        init_cols();
        int *cs = malloc(sizeof(int) * 4096);
        for (int r = 0; r < nrows; r++) { int len; if (scanf("%d", &len) != 1) return 1; for (int t = 0; t < len; t++) if (scanf("%d", &cs[t]) != 1) return 1; add_row(r, len, cs); }
    } else {
        int k, q, t, nX, nC;
        if (scanf("%d %d %d %d %d", &k, &q, &t, &nX, &nC) != 5) return 1;
        int nsub = 1; for (int i = 0; i < t; i++) nsub = nsub * (k - i) / (i + 1);
        long long qt = 1; for (int i = 0; i < t; i++) qt *= q;
        int (*sub)[16] = malloc(sizeof(*sub) * nsub); int c[16]; for (int i = 0; i < t; i++) c[i] = i;
        for (int s = 0; ; s++) { for (int i = 0; i < t; i++) sub[s][i] = c[i];
            int i = t - 1; while (i >= 0 && c[i] == k - t + i) i--; if (i < 0) break;
            c[i]++; for (int j = i + 1; j < t; j++) c[j] = c[j - 1] + 1; }
        long long tot = (long long)nsub * qt;
        int *map = malloc(sizeof(int) * tot); for (long long x = 0; x < tot; x++) map[x] = -1;   /* -1 offen, -2 von X getroffen */
        unsigned char wv[32];
        for (int n = 0; n < nX; n++) { for (int i = 0; i < k; i++) { int v; if (scanf("%d", &v) != 1) return 1; wv[i] = v; }
            for (int s = 0; s < nsub; s++) { long long key = 0; for (int i = 0; i < t; i++) key = key * q + wv[sub[s][i]]; map[(long long)s * qt + key] = -2; } }
        unsigned char *Cw = malloc((size_t)nC * k + 1);
        for (size_t i = 0; i < (size_t)nC * k; i++) { int v; if (scanf("%d", &v) != 1) return 1; Cw[i] = v; }
        ncols = 0;
        for (int n = 0; n < nC; n++) for (int s = 0; s < nsub; s++) { long long key = 0; for (int i = 0; i < t; i++) key = key * q + Cw[(size_t)n * k + sub[s][i]];
            long long x = (long long)s * qt + key; if (map[x] == -2) { fprintf(stderr, "dlx2: Kandidat %d trifft X-Muster\n", n); return 4; }
            if (map[x] == -1) map[x] = ncols++; }
        long long open = 0; for (long long x = 0; x < tot; x++) if (map[x] != -2) open++;
        if (open != ncols) { skip = 1; fprintf(stderr, "dlx2: %lld offene t-Muster ohne Kandidat; ", open - ncols); }
        nrows = nC; init_cols();
        int *cs = malloc(sizeof(int) * nsub);
        if (!skip) for (int n = 0; n < nC; n++) { for (int s = 0; s < nsub; s++) { long long key = 0; for (int i = 0; i < t; i++) key = key * q + Cw[(size_t)n * k + sub[s][i]]; cs[s] = map[(long long)s * qt + key]; } add_row(n, nsub, cs); }
        free(map); free(Cw);
    }
    sol = malloc(sizeof(int) * (nrows + 1));
    if (!skip) search(0);
    fprintf(stderr, "dlx2: cols=%d rows=%d solutions=%lld nodes=%lld\n", ncols, nrows, nsol, nodes);
    return 0;
}
