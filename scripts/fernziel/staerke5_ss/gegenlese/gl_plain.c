/* Gegenlese STAERKE5-SS: zweite, bewusst einfache Zaehlung der Boegen der Form durch ein Punktpaar
   (feste Reihenfolge der sichtbaren Geraden, direkter Kollinearitaetstest gegen alle frueheren Paare,
   keine Auswahlheuristik, keine Verbotsmasken). Kontrolle der Vollstaendigkeit von gl_relax.c.
   Aufruf: gl_plain q j   (Zusatzgeraden wie in gl_relax.c) */
#include "gl_gf.h"
static int nX, X[GFMAX], w[GFMAX];
static long long cnt = 0, nodes = 0;
static void rec(int k)
{
    int y, i, j;
    nodes++;
    if (k == nX) { cnt++; return; }
    for (y = 0; y < Q; y++) {
        int ok = 1;
        for (i = 0; i < k && ok; i++) for (j = i + 1; j < k; j++)
            if (MUL[SUB[w[j]][w[i]]][SUB[X[k]][X[i]]] == MUL[SUB[y][w[i]]][SUB[X[j]][X[i]]]) { ok = 0; break; }
        if (ok) { w[k] = y; rec(k + 1); }
    }
}
int main(int argc, char **argv)
{
    int q, j, x, i, nZ, Zs[4];
    if (argc < 3) return 1;
    q = atoi(argv[1]); j = atoi(argv[2]);
    gf_init(q);
    nZ = j - 1; Zs[0] = 0; Zs[1] = 1; Zs[2] = ADD[1][1];
    nX = 0;
    for (x = 0; x < q; x++) { int z = 0; for (i = 0; i < nZ; i++) if (Zs[i] == x) z = 1; if (!z) X[nX++] = x; }
    w[0] = 0; w[1] = 0;
    rec(2);
    printf("q=%d j=%d einfache Zaehlung: Boegen der Form durch (%d,0),(%d,0): %lld, j(q-1)=%d, Knoten %lld\n", q, j, X[0], X[1], cnt, j * (q - 1), nodes);
    return 0;
}
