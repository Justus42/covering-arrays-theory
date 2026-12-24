/* cmenge.c -- die Menge C(f) fuer eine Funktion f auf einer elementar-abelschen Gruppe (STAERKE5-BUESCHEL).
 *
 * Aufruf:  cmenge <datei>      Datei: q, Additionstafel (q x q), dann k Funktionen (je q Werte), k >= 1 (bis EOF)
 * Fuer jede Funktion f: planar?  C(f) = {additive M : f + M nimmt jeden Wert hoechstens zweimal an};
 * |C(f)|; ob C(f) = {x -> f(x+c) - f(x) - f(c) : c} (wenn diese Abbildungen additiv sind);
 * groesste Teilmenge von C(f) mit 0 und paarweise bijektiven Differenzen (Spreizmenge in C(f)), exakt durch
 * Cliquensuche, abgebrochen sobald Groesse q erreicht ist.  f + L ist fuer ein additives L genau dann eine
 * Parabel (Oval mit Tangente in P an die Ferngerade) einer Translationsebene mit Spreizmenge Phi (0 in Phi),
 * wenn Phi in C(f) + L liegt; |C(f)| und die groesste Spreizmenge in C(f) haengen nicht von L ab.
 * Nur Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q, p, n, *add, *sub, coord[256][8], bas[8], scal[8][256];
static long *C; static long nc;
static int *Ctab;           /* Ctab[i*q + x] */
static int best, *cur, *bestset;

static int lin_wert(long code, int x) {
    int v = 0; long r = code;
    for (int i = 0; i < n; i++) { int b = r % q; r /= q; v = add[v * q + scal[coord[x][i]][b]]; }
    return v;
}

static void basis(void) {
    int seen[256] = {0}, span[256], ns = 1; span[0] = 0; seen[0] = 1; int nb = 0;
    memset(coord, 0, sizeof(coord));
    while (ns < q) {
        int b = 1; while (seen[b]) b++;
        bas[nb] = b; int old = ns;
        for (int t = 1; t < p; t++) {
            int tb = 0; for (int s = 0; s < t; s++) tb = add[tb * q + b];
            for (int i = 0; i < old; i++) { int v = add[span[i] * q + tb]; seen[v] = 1; span[ns++] = v;
                memcpy(coord[v], coord[span[i]], sizeof(int) * 8); coord[v][nb] = t; }
        }
        nb++;
    }
    n = nb;
}

static int bij_diff(int i, int j) {
    int seen[256] = {0};
    for (int x = 0; x < q; x++) { int d = sub[Ctab[i * q + x] * q + Ctab[j * q + x]]; if (seen[d]++) return 0; }
    return 1;
}
static char *adj;
static void clique(int *cand, int nca, int sz) {
    if (sz > best) { best = sz; memcpy(bestset, cur, sizeof(int) * sz); }
    if (best >= q) return;
    if (sz + nca <= best) return;
    for (int a = 0; a < nca && best < q; a++) {
        if (sz + nca - a <= best) return;
        int v = cand[a];
        int *nc2 = malloc(sizeof(int) * nca); int m = 0;
        for (int b = a + 1; b < nca; b++) if (adj[(long)v * nc + cand[b]]) nc2[m++] = cand[b];
        cur[sz] = v; clique(nc2, m, sz + 1);
        free(nc2);
    }
}

int main(int argc, char **argv) {
    FILE *fp = fopen(argv[1], "r");
    if (!fp || fscanf(fp, "%d", &q) != 1) return 1;
    add = malloc(sizeof(int) * q * q); sub = malloc(sizeof(int) * q * q);
    for (int i = 0; i < q * q; i++) if (fscanf(fp, "%d", &add[i]) != 1) return 1;
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) sub[add[a * q + b] * q + b] = a;
    p = 0; for (int d = 2; d <= q; d++) if (q % d == 0) { p = d; break; }
    basis();
    for (int c = 0; c < p; c++) for (int y = 0; y < q; y++) { int r = 0; for (int s = 0; s < c; s++) r = add[r * q + y]; scal[c][y] = r; }
    long nM = 1; for (int i = 0; i < n; i++) nM *= q;
    int *f = malloc(sizeof(int) * q), nr = 0;
    C = malloc(sizeof(long) * 1000000);
    while (1) {
        int ok = 1;
        for (int x = 0; x < q; x++) if (fscanf(fp, "%d", &f[x]) != 1) { ok = 0; break; }
        if (!ok) break;
        nr++;
        int planar = 1, cnt[256];
        for (int a = 1; a < q && planar; a++) { memset(cnt, 0, sizeof(cnt));
            for (int x = 0; x < q; x++) if (cnt[sub[f[add[x * q + a]] * q + f[x]]]++) { planar = 0; break; } }
        nc = 0;
        /* Tiefensuche ueber die Bilder der Basis mit Vorabpruefung auf dem Teilraum */
        for (long code = 0; code < nM; code++) {
            int good = 1; memset(cnt, 0, sizeof(cnt));
            for (int x = 0; x < q; x++) if (++cnt[add[f[x] * q + lin_wert(code, x)]] > 2) { good = 0; break; }
            if (good) { if (nc < 1000000) C[nc] = code; nc++; }
        }
        printf("Funktion %d: planar %d, |C(f)| = %ld", nr, planar, nc);
        /* C(f) = {B_f(.,c)}? */
        int w = 1;
        for (int c = 0; c < q && w; c++) {
            int T[256]; long cd = 0, fa = 1;
            for (int x = 0; x < q; x++) T[x] = sub[sub[f[add[x * q + c]] * q + f[x]] * q + f[c]];
            for (int i = 0; i < n; i++) { cd += T[bas[i]] * fa; fa *= q; }
            for (int x = 0; x < q; x++) if (lin_wert(cd, x) != T[x]) { w = 0; break; }
            if (w) { int in = 0; for (long i = 0; i < nc && i < 1000000; i++) if (C[i] == cd) in = 1; if (!in) w = 0; }
        }
        printf(", C(f) = {B_f(.,c)}: %s", (w && nc == q) ? "ja" : "nein");
        if (nc <= 20000) {
            Ctab = malloc(sizeof(int) * nc * q);
            for (long i = 0; i < nc; i++) for (int x = 0; x < q; x++) Ctab[i * q + x] = lin_wert(C[i], x);
            adj = calloc(nc * nc, 1);
            for (long i = 0; i < nc; i++) for (long j = i + 1; j < nc; j++) adj[i * nc + j] = adj[j * nc + i] = bij_diff(i, j);
            /* Spreizmenge mit 0: Cliquen, die das Element 0 (Nullabbildung) enthalten -- alle Cliquen,
               verschoben um ein Element, sind gleichwertig; daher groesste Clique ueberhaupt */
            best = 0; cur = malloc(sizeof(int) * (q + 1)); bestset = malloc(sizeof(int) * (q + 1));
            int *cand = malloc(sizeof(int) * nc); for (long i = 0; i < nc; i++) cand[i] = i;
            clique(cand, nc, 0);
            printf(", groesste Menge mit paarweise bijektiven Differenzen: %d (q = %d)", best, q);
            free(Ctab); free(adj); free(cur); free(bestset); free(cand);
        }
        printf("\n");
    }
    return 0;
}
