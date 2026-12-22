/* aufstieg.c -- Hat ein (n, p^3, n-2)-Code C eine weitere Spalte?
 *
 * Eine weitere Spalte zerlegt C in p Teilcodes mit Abstand n-1, also in p Netze
 * (je p^2 Woerter, je zwei mit hoechstens einer Uebereinstimmung). Das Programm zaehlt
 * als exakte Ueberdeckung (Tanzende Links) alle Netze N in C, die ein vorgegebenes Wort
 * enthalten: Objekte sind die Paare ((i,a),(j,b)), i < j; jedes Wort ueberdeckt C(n,2).
 *
 * Aufruf: aufstieg CODE p [wortindex=0] [maxloes=1000000]
 * Ausgabe: Zahl der Netze durch das Wort, Knoten. Gibt es keines, so hat C keine
 * weitere Spalte (jedes Wort laege in einem Netz).
 * Mit maxloes < 0 werden die Netze als Indexlisten ausgegeben (Zeilen "N ...").
 * Nur Standardbibliothek. gcc -O2 -o aufstieg aufstieg.c
 */
#include <stdio.h>
#include <stdlib.h>

#define MAXN 8
static int p, n, nw;
static int (*word)[MAXN];

/* DLX */
static int *Lf, *Rt, *Up, *Dn, *Col, *RowOf, *Size;
static int root, nnodes;
static int *sol, depth;
static unsigned long long nodes, nsol;
static long long maxsol;
static int printsol;

static void cover(int c) {
    Rt[Lf[c]] = Rt[c]; Lf[Rt[c]] = Lf[c];
    for (int i = Dn[c]; i != c; i = Dn[i])
        for (int j = Rt[i]; j != i; j = Rt[j]) { Up[Dn[j]] = Up[j]; Dn[Up[j]] = Dn[j]; Size[Col[j]]--; }
}
static void uncover(int c) {
    for (int i = Up[c]; i != c; i = Up[i])
        for (int j = Lf[i]; j != i; j = Lf[j]) { Size[Col[j]]++; Up[Dn[j]] = j; Dn[Up[j]] = j; }
    Rt[Lf[c]] = c; Lf[Rt[c]] = c;
}
static void search(void) {
    nodes++;
    if ((long long)nsol >= maxsol) return;
    if (Rt[root] == root) {
        nsol++;
        if (printsol) { printf("N"); for (int i = 0; i < depth; i++) printf(" %d", sol[i]); printf("\n"); }
        return;
    }
    int c = Rt[root];
    for (int j = Rt[c]; j != root; j = Rt[j]) if (Size[j] < Size[c]) c = j;
    if (Size[c] == 0) return;
    cover(c);
    for (int r = Dn[c]; r != c; r = Dn[r]) {
        sol[depth++] = RowOf[r];
        for (int j = Rt[r]; j != r; j = Rt[j]) cover(Col[j]);
        search();
        for (int j = Lf[r]; j != r; j = Lf[j]) uncover(Col[j]);
        depth--;
    }
    uncover(c);
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "aufstieg CODE p [wort] [maxloes]\n"); return 2; }
    p = atoi(argv[2]);
    int w0 = argc > 3 ? atoi(argv[3]) : 0;
    maxsol = argc > 4 ? atoll(argv[4]) : 1000000;
    if (maxsol < 0) { printsol = 1; maxsol = -maxsol; }
    FILE *f = fopen(argv[1], "r");
    if (!f) return 2;
    /* Spaltenzahl aus der ersten Zeile */
    char line[256];
    if (!fgets(line, sizeof line, f)) return 2;
    n = 0;
    { int v, off = 0, k; while (sscanf(line + off, "%d%n", &v, &k) == 1) { n++; off += k; } }
    rewind(f);
    int cap = p * p * p;
    word = malloc(sizeof(*word) * cap);
    nw = 0;
    while (nw < cap) {
        int ok = 1;
        for (int j = 0; j < n; j++) if (fscanf(f, "%d", &word[nw][j]) != 1) ok = 0;
        if (!ok) break;
        nw++;
    }
    fclose(f);
    int npairs = n * (n - 1) / 2, nitems = npairs * p * p;
    int total = 1 + nitems + nw * npairs;
    Lf = malloc(sizeof(int) * total); Rt = malloc(sizeof(int) * total);
    Up = malloc(sizeof(int) * total); Dn = malloc(sizeof(int) * total);
    Col = malloc(sizeof(int) * total); RowOf = malloc(sizeof(int) * total);
    Size = calloc(1 + nitems, sizeof(int));
    sol = malloc(sizeof(int) * (p * p + 1));
    root = 0;
    for (int c = 0; c <= nitems; c++) {
        Lf[c] = c == 0 ? nitems : c - 1; Rt[c] = c == nitems ? 0 : c + 1;
        Up[c] = Dn[c] = c; Col[c] = c;
    }
    nnodes = nitems + 1;
    int *first = malloc(sizeof(int) * nw);
    for (int w = 0; w < nw; w++) {
        int prev = -1, start = nnodes, pi = 0;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++, pi++) {
            int c = 1 + pi * p * p + word[w][i] * p + word[w][j];
            int x = nnodes++;
            Col[x] = c; RowOf[x] = w;
            Up[x] = Up[c]; Dn[x] = c; Dn[Up[c]] = x; Up[c] = x; Size[c]++;
            if (prev < 0) { Lf[x] = Rt[x] = x; }
            else { Lf[x] = prev; Rt[x] = start; Rt[prev] = x; Lf[start] = x; }
            prev = x;
        }
        first[w] = start;
    }
    /* Wort w0 erzwingen */
    int r = first[w0];
    sol[depth++] = w0;
    cover(Col[r]);
    for (int j = Rt[r]; j != r; j = Rt[j]) cover(Col[j]);
    search();
    printf("Code %s: n = %d, Woerter = %d, Netze durch Wort %d: %llu%s, Knoten: %llu\n",
           argv[1], n, nw, w0, nsol, (long long)nsol >= maxsol ? " (Abbruch an der Obergrenze)" : "", nodes);
    return 0;
}
