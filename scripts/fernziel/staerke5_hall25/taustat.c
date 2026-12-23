/* taustat.c -- Zaehlung je Tripel tau fuer eine vollstaendige Bogenliste.
 *
 * Eingabe (stdin): "ng q N", dann N Zeilen "s x_0 ... x_{ng-1}": s = Seite des
 * Ergaenzungspunkts (0 keiner, 1 auf a, 2 auf b), x_g = Position (0..q-1) des
 * Bogenpunkts auf Erzeuger g.  Ein Tripel tau ist (g1<g2<g3; x1, x2, x3).
 *
 * Ausgabe:
 *   H c m        : m Tripel liegen in genau c Boegen der Liste (c >= 1)
 *   E c e m      : m Tripel mit c Boegen, davon e ergaenzbar
 *   K c k m      : m Tripel mit c >= 2 Boegen, groesste Menge paarweise genau in tau
 *                  schneidender Boegen hat k Elemente
 *   P            : Zahl der Bogenpaare durch ein gemeinsames tau, deren Schnitt groesser ist
 *   G c m        : m Tripel mit c >= 2 Boegen, unter denen zwei auf derselben
 *                  Zusatzgeraden ergaenzt werden (Seite 1 oder 2 gleich)
 * Die Zahl der Tripel ohne Bogen ergibt sich als Gesamtzahl minus Summe der H-Zeilen.
 * Nur C-Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int ng, q;
static long N;
static uint8_t *X;   /* X[a*ng+g] */
static uint8_t *S;

static long ntri;
static int tri_g[3][4096];

static long key(long t, int a) {
    long q2 = (long)q * q;
    return t * q2 * q + (long)X[a * ng + tri_g[0][t]] * q2
           + (long)X[a * ng + tri_g[1][t]] * q + X[a * ng + tri_g[2][t]];
}

static int inter(long a, long b) {
    int c = 0;
    for (int g = 0; g < ng; g++) c += X[a * ng + g] == X[b * ng + g];
    return c;
}

/* groesste Clique im Graphen "Schnitt genau 3" (kleine Mengen, Verzweigung) */
static int cl_n;
static long *cl_ids;
static uint8_t *cl_adj;
static int best;
static void clique(int *cand, int nc, int size) {
    if (size > best) best = size;
    for (int i = 0; i < nc; i++) {
        if (size + (nc - i) <= best) return;
        int nc2 = 0;
        int *c2 = malloc(sizeof(int) * (nc + 1));
        for (int j = i + 1; j < nc; j++) if (cl_adj[cand[i] * cl_n + cand[j]]) c2[nc2++] = cand[j];
        clique(c2, nc2, size + 1);
        free(c2);
    }
}

int main(void) {
    if (scanf("%d %d %ld", &ng, &q, &N) != 3) return 2;
    X = malloc((size_t)N * ng + 1); S = malloc((size_t)N + 1);
    for (long a = 0; a < N; a++) {
        int s; if (scanf("%d", &s) != 1) return 2; S[a] = (uint8_t)s;
        for (int g = 0; g < ng; g++) { int x; if (scanf("%d", &x) != 1) return 2; X[a * ng + g] = (uint8_t)x; }
    }
    ntri = 0;
    for (int a = 0; a < ng; a++) for (int b = a + 1; b < ng; b++) for (int c = b + 1; c < ng; c++) {
        tri_g[0][ntri] = a; tri_g[1][ntri] = b; tri_g[2][ntri] = c; ntri++;
    }
    long M = ntri * q * q * q;
    uint32_t *cnt = calloc(M, sizeof(uint32_t));
    uint32_t *ecnt = calloc(M, sizeof(uint32_t));
    for (long a = 0; a < N; a++) for (long t = 0; t < ntri; t++) {
        long k = key(t, a); cnt[k]++; if (S[a]) ecnt[k]++;
    }
    /* Histogramme (c, e jeweils bei 63 gekappt) */
    static long hh[64], eh[64][64];
    for (long k = 0; k < M; k++) if (cnt[k]) {
        int c = cnt[k] < 63 ? (int)cnt[k] : 63, e = ecnt[k] < 63 ? (int)ecnt[k] : 63;
        hh[c]++; eh[c][e]++;
    }
    for (int c = 1; c < 64; c++) if (hh[c]) printf("H %d %ld\n", c, hh[c]);
    for (int c = 1; c < 64; c++) for (int e = 0; e < 64; e++) if (eh[c][e]) printf("E %d %d %ld\n", c, e, eh[c][e]);
    /* Listen fuer Tripel mit >= 2 Boegen */
    long *start = calloc(M + 1, sizeof(long));
    long tot = 0;
    for (long k = 0; k < M; k++) { start[k] = tot; if (cnt[k] >= 2) tot += cnt[k]; }
    start[M] = tot;
    long *lst = malloc(sizeof(long) * (tot + 1));
    uint32_t *fill = calloc(M, sizeof(uint32_t));
    for (long a = 0; a < N; a++) for (long t = 0; t < ntri; t++) {
        long k = key(t, a);
        if (cnt[k] >= 2) lst[start[k] + fill[k]++] = a;
    }
    long kh[64][64]; memset(kh, 0, sizeof kh);
    long gh[64]; memset(gh, 0, sizeof gh);
    long bigpairs = 0;
    for (long k = 0; k < M; k++) if (cnt[k] >= 2) {
        int c = (int)cnt[k];
        cl_n = c; cl_ids = lst + start[k];
        cl_adj = calloc((size_t)c * c, 1);
        for (int i = 0; i < c; i++) for (int j = i + 1; j < c; j++) {
            int x = inter(cl_ids[i], cl_ids[j]);
            if (x < 3) { fprintf(stderr, "Schnitt < 3\n"); return 3; }
            if (x == 3) cl_adj[i * c + j] = cl_adj[j * c + i] = 1; else bigpairs++;
        }
        int same = 0;
        for (int i = 0; i < c; i++) for (int j = i + 1; j < c; j++)
            if (S[cl_ids[i]] && S[cl_ids[i]] == S[cl_ids[j]]) same = 1;
        if (same) gh[c < 63 ? c : 63]++;
        int *cand = malloc(sizeof(int) * c);
        for (int i = 0; i < c; i++) cand[i] = i;
        best = 0; clique(cand, c, 0);
        free(cand); free(cl_adj);
        kh[c < 63 ? c : 63][best < 63 ? best : 63]++;
    }
    for (int c = 2; c < 64; c++) for (int b = 0; b < 64; b++) if (kh[c][b]) printf("K %d %d %ld\n", c, b, kh[c][b]);
    for (int c = 2; c < 64; c++) if (gh[c]) printf("G %d %ld\n", c, gh[c]);
    printf("P %ld\n", bigpairs);
    return 0;
}
