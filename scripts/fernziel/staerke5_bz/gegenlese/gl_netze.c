/* gl_netze.c -- Gegenlese zu STAERKE5-BZ: Netze, Familien, vertraegliche Familienpaare, Lokalformen.
 *
 * Eigenes Programm des Gegenlesers; benutzt weder ueberdeckung.c noch bz.py.
 *
 * Eingabe (stdin): "N k q", dann N Zeilen: k Symbole (ein Bogen der Form als Wort), danach zwei
 * Marken "fam schicht" (-1 -1, wenn der Bogen keiner Familie aus Lemma P zugeordnet ist).
 *
 * Verfahren (anders als die exakte Ueberdeckung aller Punktpaare im Bericht):
 *   Ein Netz sind q^2 Boegen, die paarweise hoechstens eine Stelle gemeinsam haben.  Dann liegt in
 *   jeder der q^2 Zellen (Symbol an Stelle 0, Symbol an Stelle 1) genau ein Bogen.  Gesucht werden
 *   alle Cliquen der Groesse q^2 im Graphen "hoechstens eine gemeinsame Stelle": Tiefensuche, die
 *   immer die noch leere Zelle mit den wenigsten verbliebenen Kandidaten fuellt (Bitmengen).
 *   Jedes gefundene Netz wird direkt nachgeprueft (jedes Stellenpaar: alle q^2 Symbolpaare genau einmal).
 *   Netzgraph: zwei Netze sind vertraeglich, wenn je zwei Boegen aus beiden hoechstens zwei Stellen teilen
 *   (insbesondere sind sie disjunkt).  Familie: Clique aus q-1 Netzen.  Familienpaar vertraeglich:
 *   je zwei Boegen ueber Kreuz teilen hoechstens drei Stellen.  Lokalform: drei paarweise vertraegliche Familien.
 *
 * Nur C-Standardbibliothek, deterministisch.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define NAMAX 8192
#define WMAX (NAMAX / 64)
#define KMAX 16
static int N, K, Q, NW;
static unsigned char w[NAMAX][KMAX];
static int fam[NAMAX], lay[NAMAX], cell[NAMAX];
static unsigned char *agr;
static uint64_t C1[NAMAX][WMAX];
#define AG(i, j) agr[(long)(i) * N + (j)]

static void halt(const char *s) { fprintf(stderr, "FEHLER: %s\n", s); exit(2); }

static int *nets; static long nn, capn;
static long nodes;
static int chosen[KMAX * KMAX + 400];
static char filled[400];

static void search(int depth, const uint64_t *cand)
{
    int cnt[400], i, c, best = -1, x;
    nodes++;
    if (depth == Q * Q) {
        if (nn == capn) { capn = capn ? 2 * capn : 1024; nets = realloc(nets, sizeof(int) * capn * Q * Q); if (!nets) halt("Speicher"); }
        memcpy(nets + nn * Q * Q, chosen, sizeof(int) * Q * Q);
        nn++;
        return;
    }
    memset(cnt, 0, sizeof(int) * Q * Q);
    for (x = 0; x < NW; x++) { uint64_t b = cand[x]; while (b) { i = x * 64 + __builtin_ctzll(b); b &= b - 1; cnt[cell[i]]++; } }
    for (c = 0; c < Q * Q; c++) if (!filled[c]) {
        if (cnt[c] == 0) return;
        if (best < 0 || cnt[c] < cnt[best]) best = c;
    }
    if (best < 0) return;
    filled[best] = 1;
    for (x = 0; x < NW; x++) {
        uint64_t b = cand[x];
        while (b) {
            uint64_t nc[WMAX];
            int y;
            i = x * 64 + __builtin_ctzll(b); b &= b - 1;
            if (cell[i] != best) continue;
            for (y = 0; y < NW; y++) nc[y] = cand[y] & C1[i][y];
            chosen[depth] = i;
            search(depth + 1, nc);
        }
    }
    filled[best] = 0;
}

static int cmpint(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }

/* Familien als Cliquen der Groesse Q-1 im Netzgraphen */
static unsigned char *nadj;   /* nn x nn */
static int *fams; static long nf, capf;
static int fcl[KMAX];
static void fclq(int depth, const int *cand, int nc)
{
    int i, j;
    if (depth == Q - 1) {
        if (nf == capf) { capf = capf ? 2 * capf : 64; fams = realloc(fams, sizeof(int) * capf * (Q - 1)); if (!fams) halt("Speicher"); }
        memcpy(fams + nf * (Q - 1), fcl, sizeof(int) * (Q - 1));
        nf++;
        return;
    }
    for (i = 0; i < nc; i++) {
        int v = cand[i], m = 0;
        int *nc2 = malloc(sizeof(int) * (nc + 1));
        for (j = i + 1; j < nc; j++) if (nadj[(long)v * nn + cand[j]]) nc2[m++] = cand[j];
        if (depth + 1 + m >= Q - 1) { fcl[depth] = v; fclq(depth + 1, nc2, m); }
        free(nc2);
    }
}

int main(void)
{
    int i, j, k, a, b, c;
    long x, y;
    if (scanf("%d %d %d", &N, &K, &Q) != 3 || N > NAMAX || K > KMAX || Q * Q > 400) halt("Kopf");
    NW = (N + 63) / 64;
    for (i = 0; i < N; i++) {
        for (k = 0; k < K; k++) { int s; if (scanf("%d", &s) != 1 || s < 0 || s >= Q) halt("Wort"); w[i][k] = (unsigned char)s; }
        if (scanf("%d %d", &fam[i], &lay[i]) != 2) halt("Marke");
        cell[i] = w[i][0] * Q + w[i][1];
    }
    agr = malloc((size_t)N * N + 1);
    if (!agr) halt("Speicher");
    for (i = 0; i < N; i++) for (j = 0; j < N; j++) {
        c = 0;
        for (k = 0; k < K; k++) c += w[i][k] == w[j][k];
        AG(i, j) = (unsigned char)c;
        if (i != j && c == K) halt("Bogen doppelt");
        if (i != j && c <= 1) C1[i][j / 64] |= 1ull << (j % 64);
    }
    printf("BOEGEN %d  (k = %d, q = %d)\n", N, K, Q);

    /* --- Marken (Lemma P): groesste Zahl gemeinsamer Stellen zwischen den markierten Familien */
    {
        int nfam = 0, mx[20][20], same = 0, diff = 0, unm = 0;
        for (i = 0; i < N; i++) { if (fam[i] >= nfam) nfam = fam[i] + 1; if (fam[i] < 0) unm++; }
        if (nfam > 20) halt("zu viele Marken");
        memset(mx, 0, sizeof mx);
        for (i = 0; i < N; i++) if (fam[i] >= 0) for (j = 0; j < N; j++) if (j != i && fam[j] >= 0) {
            c = AG(i, j);
            if (fam[i] == fam[j]) { if (lay[i] == lay[j]) { if (c > same) same = c; } else if (c > diff) diff = c; }
            else if (c > mx[fam[i]][fam[j]]) mx[fam[i]][fam[j]] = c;
        }
        printf("MARKEN Familien %d, Boegen ohne Marke %d; groesste Uebereinstimmung: gleiche Schicht %d, gleiche Familie andere Schicht %d\n",
               nfam, unm, same, diff);
        printf("MARKEN groesste Uebereinstimmung ueber Kreuz (Zeile/Spalte = Familie):\n");
        for (a = 0; a < nfam; a++) { printf("   "); for (b = 0; b < nfam; b++) { if (a == b) printf(" -"); else printf(" %d", mx[a][b]); } printf("\n"); }
        c = 0;
        printf("MARKEN vertraegliche Paare (hoechstens 3 ueber Kreuz):");
        for (a = 0; a < nfam; a++) for (b = a + 1; b < nfam; b++) if (mx[a][b] <= 3) { printf(" (%d,%d)", a, b); c++; }
        printf("  Anzahl %d\n", c);
    }

    /* --- Tripel: Zahl der Boegen je Tripel (drei Stellen, drei Symbole) und groesste Menge von Boegen
     *     durch das Tripel, die paarweise genau die drei Stellen teilen ("genau") */
    {
        long hcnt[64], hgen[64], leer = 0, ntau = 0;
        int *bucket = malloc(sizeof(int) * N), *start = malloc(sizeof(int) * (Q * Q * Q + 1)), *fill = malloc(sizeof(int) * (Q * Q * Q + 1));
        memset(hcnt, 0, sizeof hcnt); memset(hgen, 0, sizeof hgen);
        for (a = 0; a < K; a++) for (b = a + 1; b < K; b++) for (c = b + 1; c < K; c++) {
            int v, q3 = Q * Q * Q;
            memset(start, 0, sizeof(int) * (q3 + 1));
            for (i = 0; i < N; i++) start[(w[i][a] * Q + w[i][b]) * Q + w[i][c] + 1]++;
            for (v = 0; v < q3; v++) start[v + 1] += start[v];
            memcpy(fill, start, sizeof(int) * (q3 + 1));
            for (i = 0; i < N; i++) bucket[fill[(w[i][a] * Q + w[i][b]) * Q + w[i][c]]++] = i;
            for (v = 0; v < q3; v++) {
                int s = start[v + 1] - start[v], best = 0;
                unsigned m, ad[24];
                if (s == 0) { leer++; continue; }
                ntau++;
                if (s > 20) halt("mehr als 20 Boegen durch ein Tripel");
                hcnt[s > 63 ? 63 : s]++;
                for (i = 0; i < s; i++) { ad[i] = 0; for (j = 0; j < s; j++) if (i != j && AG(bucket[start[v] + i], bucket[start[v] + j]) == 3) ad[i] |= 1u << j; }
                for (m = 1; m < (1u << s); m++) {
                    int ok = 1, pc = __builtin_popcount(m);
                    if (pc <= best) continue;
                    for (i = 0; i < s && ok; i++) if ((m >> i & 1) && ((ad[i] | 1u << i) & m) != m) ok = 0;
                    if (ok) best = pc;
                }
                hgen[best]++;
            }
        }
        printf("TRIPEL mit Bogen %ld, ohne Bogen %ld (kollinear: %d erwartet)\n", ntau, leer, K * (K - 1) * (K - 2) / 6 * Q * Q);
        printf("TRIPEL nach Zahl der Boegen:"); for (i = 0; i < 64; i++) if (hcnt[i]) printf(" %d:%ld", i, hcnt[i]); printf("\n");
        printf("TRIPEL nach \"genau\":"); for (i = 0; i < 64; i++) if (hgen[i]) printf(" %d:%ld", i, hgen[i]); printf("\n");
        free(bucket); free(start); free(fill);
    }

    /* --- Netze */
    {
        uint64_t all[WMAX];
        memset(all, 0, sizeof all);
        for (i = 0; i < N; i++) all[i / 64] |= 1ull << (i % 64);
        search(0, all);
    }
    for (x = 0; x < nn; x++) {
        int *s = nets + x * Q * Q;
        static char seen[400];
        qsort(s, Q * Q, sizeof(int), cmpint);
        for (a = 0; a < K; a++) for (b = a + 1; b < K; b++) {
            memset(seen, 0, sizeof seen);
            for (i = 0; i < Q * Q; i++) { c = w[s[i]][a] * Q + w[s[i]][b]; if (seen[c]) halt("Netz: Paar doppelt"); seen[c] = 1; }
        }
    }
    {
        long rein = 0;
        for (x = 0; x < nn; x++) {
            int *s = nets + x * Q * Q, ok = fam[s[0]] >= 0;
            for (i = 1; i < Q * Q && ok; i++) if (fam[s[i]] != fam[s[0]] || lay[s[i]] != lay[s[0]]) ok = 0;
            rein += ok;
        }
        printf("NETZE %ld  (Suchknoten %ld; jedes direkt nachgeprueft)  davon rein (eine Familie, eine Schicht nach Marke): %ld, gemischt: %ld\n",
               nn, nodes, rein, nn - rein);
    }
    if (nn > 12000) halt("zu viele Netze fuer die Matrix");

    /* --- Netzgraph */
    {
        uint64_t (*bad3)[WMAX] = calloc(N, sizeof *bad3), (*bad4)[WMAX] = calloc(N, sizeof *bad4);
        long *deg, dh[64], kanten = 0, gem_deg = 0;
        int *netz_rein;
        if (!bad3 || !bad4) halt("Speicher");
        for (i = 0; i < N; i++) for (j = 0; j < N; j++) {
            if (AG(i, j) >= 3) bad3[i][j / 64] |= 1ull << (j % 64);     /* enthaelt i selbst */
            if (AG(i, j) >= 4) bad4[i][j / 64] |= 1ull << (j % 64);
        }
        nadj = calloc((size_t)nn * nn + 1, 1);
        deg = calloc(nn + 1, sizeof(long));
        netz_rein = calloc(nn + 1, sizeof(int));
        if (!nadj || !deg || !netz_rein) halt("Speicher");
        for (x = 0; x < nn; x++) {
            uint64_t bx[WMAX];
            int *s = nets + x * Q * Q, ok = fam[s[0]] >= 0;
            for (i = 1; i < Q * Q && ok; i++) if (fam[s[i]] != fam[s[0]] || lay[s[i]] != lay[s[0]]) ok = 0;
            netz_rein[x] = ok;
            memset(bx, 0, sizeof bx);
            for (i = 0; i < Q * Q; i++) for (k = 0; k < NW; k++) bx[k] |= bad3[s[i]][k];
            for (y = x + 1; y < nn; y++) {
                int *t = nets + y * Q * Q, good = 1;
                for (i = 0; i < Q * Q; i++) if (bx[t[i] / 64] >> (t[i] % 64) & 1) { good = 0; break; }
                if (good) { nadj[x * nn + y] = nadj[y * nn + x] = 1; deg[x]++; deg[y]++; kanten++; }
            }
        }
        memset(dh, 0, sizeof dh);
        for (x = 0; x < nn; x++) { dh[deg[x] > 63 ? 63 : deg[x]]++; if (deg[x] > 0 && !netz_rein[x]) gem_deg++; }
        printf("NETZGRAPH Kanten %ld; Netze nach Grad:", kanten);
        for (i = 0; i < 64; i++) if (dh[i]) printf(" %d:%ld", i, dh[i]);
        printf("; gemischte Netze mit Grad > 0: %ld\n", gem_deg);

        /* --- Familien */
        {
            int *cand = malloc(sizeof(int) * (nn + 1));
            long fx, fy, fz, paare = 0, lokal = 0, lemmaP = 0;
            unsigned char *fadj;
            uint64_t (*fmask)[WMAX], (*fbad)[WMAX];
            for (x = 0; x < nn; x++) cand[x] = (int)x;
            fclq(0, cand, (int)nn);
            free(cand);
            for (fx = 0; fx < nf; fx++) {
                int *F = fams + fx * (Q - 1), ok = 1, f0 = fam[nets[(long)F[0] * Q * Q]];
                unsigned lm = 0;
                for (i = 0; i < Q - 1; i++) {
                    if (!netz_rein[F[i]] || fam[nets[(long)F[i] * Q * Q]] != f0) ok = 0;
                    else lm |= 1u << lay[nets[(long)F[i] * Q * Q]];
                }
                if (ok && __builtin_popcount(lm) == Q - 1) lemmaP++;
            }
            printf("FAMILIEN %ld  davon aus den q-1 reinen Netzen einer markierten Familie: %ld\n", nf, lemmaP);
            fadj = calloc((size_t)nf * nf + 1, 1);
            fmask = calloc(nf + 1, sizeof *fmask); fbad = calloc(nf + 1, sizeof *fbad);
            if (!fadj || !fmask || !fbad) halt("Speicher");
            for (fx = 0; fx < nf; fx++) {
                int *F = fams + fx * (Q - 1);
                for (i = 0; i < Q - 1; i++) for (j = 0; j < Q * Q; j++) {
                    int arc = nets[(long)F[i] * Q * Q + j];
                    if (fmask[fx][arc / 64] >> (arc % 64) & 1) halt("Familie: Bogen in zwei Netzen");
                    fmask[fx][arc / 64] |= 1ull << (arc % 64);
                    for (k = 0; k < NW; k++) fbad[fx][k] |= bad4[arc][k];
                }
            }
            printf("FAMILIENPAARE vertraeglich:");
            for (fx = 0; fx < nf; fx++) for (fy = fx + 1; fy < nf; fy++) {
                int good = 1;
                for (k = 0; k < NW; k++) if (fbad[fx][k] & fmask[fy][k]) { good = 0; break; }
                if (good) {
                    fadj[fx * nf + fy] = fadj[fy * nf + fx] = 1; paare++;
                    printf(" (Marke %d, Marke %d)", fam[nets[(long)fams[fx * (Q - 1)] * Q * Q]], fam[nets[(long)fams[fy * (Q - 1)] * Q * Q]]);
                }
            }
            printf("  Anzahl %ld\n", paare);
            for (fx = 0; fx < nf; fx++) for (fy = fx + 1; fy < nf; fy++) if (fadj[fx * nf + fy])
                for (fz = fy + 1; fz < nf; fz++) if (fadj[fx * nf + fz] && fadj[fy * nf + fz]) lokal++;
            printf("LOKALFORMEN %ld\n", lokal);
        }
    }
    return 0;
}
