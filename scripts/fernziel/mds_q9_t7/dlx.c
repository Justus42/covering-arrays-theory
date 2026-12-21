/* dlx.c: Knuths Algorithm X mit Dancing Links, alle exakten Überdeckungen.
   Eingabe (stdin): ncols nrows, dann je Zeile: len c_1 ... c_len (Spalten 0..ncols-1, alle primär).
   Ausgabe: je Lösung eine Zeile mit den Zeilenindizes; stderr: Anzahl Lösungen, Knoten.
   Argument 1 (optional): Höchstzahl Lösungen (0 = alle). */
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
int main(int argc, char **argv) {
    if (argc > 1) maxsol = atoll(argv[1]);
    if (argc > 2) maxnodes = atoll(argv[2]);   /* optional: Knotenlimit (Messung) */
    if (scanf("%d %d", &ncols, &nrows) != 2) return 1;
    size_t cap = (size_t)ncols + 1 + 1024, used = ncols + 1;
    nd = malloc(cap * sizeof(Node)); S = calloc(ncols + 1, sizeof(int)); sol = malloc(sizeof(int) * (nrows + 1));
    for (int c = 0; c <= ncols; c++) { nd[c].L = c ? c - 1 : ncols; nd[c].R = c < ncols ? c + 1 : 0; nd[c].U = nd[c].D = c; nd[c].C = c; }
    for (int r = 0; r < nrows; r++) {
        int len; if (scanf("%d", &len) != 1) return 1;
        int first = -1;
        for (int t = 0; t < len; t++) {
            int c; if (scanf("%d", &c) != 1) return 1; c++;
            if (used >= cap) { cap *= 2; nd = realloc(nd, cap * sizeof(Node)); }
            int x = used++;
            nd[x].C = c; nd[x].row = r; nd[x].D = c; nd[x].U = nd[c].U; nd[nd[c].U].D = x; nd[c].U = x; S[c]++;
            if (first < 0) { first = x; nd[x].L = nd[x].R = x; }
            else { nd[x].R = first; nd[x].L = nd[first].L; nd[nd[first].L].R = x; nd[first].L = x; }
        }
    }
    search(0);
    fprintf(stderr, "dlx: cols=%d rows=%d solutions=%lld nodes=%lld\n", ncols, nrows, nsol, nodes);
    return 0;
}
