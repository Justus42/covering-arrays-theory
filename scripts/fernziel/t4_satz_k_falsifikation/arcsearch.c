/* Erschoepfende Suche nach (q+1)-Boegen in einer Laguerre-Ebene in Tabellenform.
 * Bogen = ein Punkt je Erzeuger, hoechstens drei auf jedem Kreis.
 * Eingabe: Datei "q nc" und nc Zeilen mit q+1 Symbolen.
 * Aufruf: arcsearch <tabelle> [fix3] [zeugen-datei]
 *   fix3: Werte auf den Erzeugern 0,1,2 gleich denen von Kreis 0 (nur fuer
 *         elation Laguerre-Ebenen eine Normierung: die Elationsgruppe ist
 *         regulaer auf den Kreisen, also transitiv auf Punkttripeln auf 0,1,2).
 * Ausgabe: Knoten je Tiefe, Zahl der Boegen, Zeugen (falls Datei angegeben).
 * Nur Standardbibliothek. Deterministisch. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q, ng, nc;
static int *tab;          /* nc x ng */
static int **thr;         /* thr[g*q+v] = Liste der Kreise durch (g,v), Laenge q*q */
static unsigned char *cnt;
static int K[64];
static long long nodes[64];
static long long arcs = 0;
static FILE *wit = NULL;
static int fix3 = 0;

static int place(int g, int v) {
    int *L = thr[g * q + v];
    int i, ok = 1;
    for (i = 0; i < q * q; i++)
        if (++cnt[L[i]] >= 4) ok = 0;
    return ok;
}
static void unplace(int g, int v) {
    int *L = thr[g * q + v];
    for (int i = 0; i < q * q; i++) cnt[L[i]]--;
}

static void rec(int g) {
    nodes[g]++;
    if (g == ng) {
        arcs++;
        if (wit) {
            for (int j = 0; j < ng; j++) fprintf(wit, "%d%c", K[j], j + 1 < ng ? ' ' : '\n');
        }
        return;
    }
    int lo = 0, hi = q;
    if (fix3 && g < 3) { lo = tab[g]; hi = lo + 1; }
    for (int v = lo; v < hi; v++) {
        K[g] = v;
        if (place(g, v)) rec(g + 1);
        unplace(g, v);
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Aufruf: arcsearch tabelle [fix3] [zeugen]\n"); return 2; }
    FILE *f = fopen(argv[1], "r");
    if (!f || fscanf(f, "%d %d", &q, &nc) != 2) { fprintf(stderr, "Lesefehler\n"); return 2; }
    ng = q + 1;
    if (nc != q * q * q || ng > 60) { fprintf(stderr, "Format\n"); return 2; }
    tab = malloc(sizeof(int) * nc * ng);
    for (int i = 0; i < nc * ng; i++) if (fscanf(f, "%d", &tab[i]) != 1) { fprintf(stderr, "Lesefehler\n"); return 2; }
    fclose(f);
    for (int a = 2; a < argc; a++) {
        if (!strcmp(argv[a], "fix3")) fix3 = 1;
        else wit = fopen(argv[a], "w");
    }
    thr = malloc(sizeof(int *) * ng * q);
    int *fill = calloc(ng * q, sizeof(int));
    for (int i = 0; i < ng * q; i++) thr[i] = malloc(sizeof(int) * q * q);
    for (int c = 0; c < nc; c++)
        for (int g = 0; g < ng; g++) {
            int p = g * q + tab[c * ng + g];
            if (fill[p] >= q * q) { fprintf(stderr, "kein Index-1-OA\n"); return 3; }
            thr[p][fill[p]++] = c;
        }
    for (int i = 0; i < ng * q; i++) if (fill[i] != q * q) { fprintf(stderr, "kein Index-1-OA\n"); return 3; }
    cnt = calloc(nc, 1);
    rec(0);
    long long tot = 0;
    printf("q=%d fix3=%d Knoten je Tiefe:", q, fix3);
    for (int g = 0; g <= ng; g++) { printf(" %lld", nodes[g]); tot += nodes[g]; }
    printf("\nq=%d fix3=%d Knoten gesamt %lld, (q+1)-Boegen %lld\n", q, fix3, tot, arcs);
    if (wit) fclose(wit);
    return 0;
}
