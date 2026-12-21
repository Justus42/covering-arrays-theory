/* dlx2.c: Knuths Algorithm X (Dancing Links), alle exakten Überdeckungen, Spaltenwahl: erste Spalte kleinster
   Größe (wie dlx.c), die kleinste Größe kommt aus Zählern je Größe (statt voller Listensuche).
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
static int *szcnt;   /* szcnt[s] = Zahl offener Spalten der Größe s */
static int *sol; static long long nsol = 0, nodes = 0, maxsol = 0, maxnodes = 0;
static void cover(int c) {
    nd[nd[c].R].L = nd[c].L; nd[nd[c].L].R = nd[c].R; szcnt[S[c]]--; 
    for (int i = nd[c].D; i != c; i = nd[i].D)
        for (int j = nd[i].R; j != i; j = nd[j].R) { nd[nd[j].D].U = nd[j].U; nd[nd[j].U].D = nd[j].D; szcnt[S[nd[j].C]]--; S[nd[j].C]--; szcnt[S[nd[j].C]]++; }
}
static void uncover(int c) {
    for (int i = nd[c].U; i != c; i = nd[i].U)
        for (int j = nd[i].L; j != i; j = nd[j].L) { szcnt[S[nd[j].C]]--; S[nd[j].C]++; szcnt[S[nd[j].C]]++; nd[nd[j].D].U = j; nd[nd[j].U].D = j; }
    nd[nd[c].R].L = c; nd[nd[c].L].R = c; szcnt[S[c]]++;
}
static int forced_c0 = -1; static char *allowed = 0;   /* Wurzel: Spalte c0 (1-basiert) und erlaubte Zeilen */
static unsigned long long rng = 88172645463325252ULL;
static unsigned long long xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
/* Knuth-Schätzer: zufälliger Pfad, Produkt der Verzweigungsgrade; Rückgabe: geschätzte Knotenzahl dieses Pfads */
static double probe(void) {
    double est = 1, prod = 1; int depth = 0; int *chosen = malloc(sizeof(int) * (nrows + 1)), *ccol = malloc(sizeof(int) * (nrows + 1));
    while (nd[0].R != 0) {
        int best = 0; while (!szcnt[best]) best++;
        if (best == 0) break;
        int c = nd[0].R; while (S[c] != best) c = nd[c].R;
        int pick = xr() % best, r = nd[c].D; while (pick--) r = nd[r].D;
        if (depth == 0 && forced_c0 > 0) {   /* Wurzelvorgabe: zufällige erlaubte Zeile der Spalte c0 */
            c = forced_c0; int na = 0; for (int x = nd[c].D; x != c; x = nd[x].D) if (allowed[nd[x].row]) na++;
            pick = xr() % na; for (r = nd[c].D; ; r = nd[r].D) if (allowed[nd[r].row] && pick-- == 0) break;
            best = na;
        }
        prod *= best; est += prod;
        cover(c); for (int j = nd[r].R; j != r; j = nd[j].R) cover(nd[j].C);
        chosen[depth] = r; ccol[depth] = c; depth++;
    }
    while (depth--) { int r = chosen[depth]; for (int j = nd[r].L; j != r; j = nd[j].L) uncover(nd[j].C); uncover(ccol[depth]); }
    free(chosen); free(ccol);
    return est;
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
    /* kleinste vorkommende Größe aus den Zählern, dann erste Spalte dieser Größe (gleiche Wahl wie lineare Suche) */
    int best = 0; while (!szcnt[best]) best++;
    if (best == 0) return 0;
    int c = nd[0].R; while (S[c] != best) c = nd[c].R;
    if (k == 0 && forced_c0 > 0) c = forced_c0;
    cover(c);
    int stop = 0;
    for (int r = nd[c].D; r != c && !stop; r = nd[r].D) {
        if (k == 0 && allowed && !allowed[nd[r].row]) continue;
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
        int *RC = malloc(sizeof(int) * (size_t)nC * nsub);
        if (!skip) for (int n = 0; n < nC; n++) for (int s = 0; s < nsub; s++) { long long key = 0; for (int i = 0; i < t; i++) key = key * q + Cw[(size_t)n * k + sub[s][i]]; RC[(size_t)n * nsub + s] = map[(long long)s * qt + key]; }
        if (!skip) {
            /* Vorfilter (Konsistenz an der Wurzel): Zeile r streichen, wenn alle Zeilen einer Spalte c' (nicht in r)
               mit r eine Spalte teilen. Wiederholen bis Fixpunkt. Gestrichene Zeilen liegen in keiner Lösung. */
            int *alive = malloc(sizeof(int) * nC); for (int n = 0; n < nC; n++) alive[n] = 1;
            int *csz = calloc(ncols, sizeof(int));
            for (int n = 0; n < nC; n++) for (int s = 0; s < nsub; s++) csz[RC[(size_t)n * nsub + s]]++;
            int *cstart = calloc(ncols + 1, sizeof(int)); for (int c = 0; c < ncols; c++) cstart[c + 1] = cstart[c] + csz[c];
            int *crow = malloc(sizeof(int) * (size_t)nC * nsub); int *fill = calloc(ncols, sizeof(int));
            for (int n = 0; n < nC; n++) for (int s = 0; s < nsub; s++) { int c = RC[(size_t)n * nsub + s]; crow[cstart[c] + fill[c]++] = n; }
            int *mark = calloc(nC, sizeof(int)), *hst = calloc(ncols, sizeof(int)), *hcnt = calloc(ncols, sizeof(int));
            int *incol = calloc(ncols, sizeof(int)), *touched = malloc(sizeof(int) * (size_t)ncols), stamp = 0;
            int *acnt = malloc(sizeof(int) * ncols); for (int c = 0; c < ncols; c++) acnt[c] = csz[c];
            long long removed = 0; int changed = 1, passes = 0;
            while (changed) {
                changed = 0; passes++;
                for (int r = 0; r < nC; r++) if (alive[r]) {
                    stamp++; int nt = 0;
                    for (int s = 0; s < nsub; s++) incol[RC[(size_t)r * nsub + s]] = stamp;
                    for (int s = 0; s < nsub; s++) { int c = RC[(size_t)r * nsub + s];
                        for (int e = cstart[c]; e < cstart[c + 1]; e++) { int u = crow[e];
                            if (u == r || !alive[u] || mark[u] == stamp) continue;
                            mark[u] = stamp;
                            for (int s2 = 0; s2 < nsub; s2++) { int c2 = RC[(size_t)u * nsub + s2];
                                if (incol[c2] == stamp) continue;
                                if (hst[c2] != stamp) { hst[c2] = stamp; hcnt[c2] = 0; touched[nt++] = c2; }
                                hcnt[c2]++; } } }
                    int kill = 0;
                    for (int i = 0; i < nt; i++) if (hcnt[touched[i]] == acnt[touched[i]]) { kill = 1; break; }
                    if (kill) { alive[r] = 0; removed++; changed = 1; for (int s = 0; s < nsub; s++) acnt[RC[(size_t)r * nsub + s]]--; }
                }
            }
            free(mark); free(hst); free(hcnt); free(touched);
            for (int n = 0; n < nC; n++) if (alive[n]) add_row(n, nsub, RC + (size_t)n * nsub);
            fprintf(stderr, "Vorfilter: %lld Zeilen gestrichen in %d Durchgängen; ", removed, passes);
        }
        free(map); free(Cw);
    }
    sol = malloc(sizeof(int) * (nrows + 1));
    int mx = 0; for (int c = 1; c <= ncols; c++) if (S[c] > mx) mx = S[c];
    szcnt = calloc(mx + 2, sizeof(int)); for (int c = 1; c <= ncols; c++) szcnt[S[c]]++;
    if (argc > 5) {   /* Wurzelvorgabe: argv[4] = Spalte c0 (0-basiert, Form R), argv[5] = Datei mit erlaubten Zeilen */
        forced_c0 = atoi(argv[4]) + 1; allowed = calloc(nrows, 1);
        FILE *f = fopen(argv[5], "r"); int r; while (fscanf(f, "%d", &r) == 1) allowed[r] = 1; fclose(f);
    }
    if (argc > 3 && atoi(argv[3]) > 0 && !skip && ncols > 0) {   /* Schätzmodus: argv[3] Pfade */
        int P = atoi(argv[3]); double sum = 0; for (int p = 0; p < P; p++) sum += probe();
        fprintf(stderr, "Schätzung Knoten=%.0f (Pfade %d); ", sum / P, P);
    } else if (!skip && ncols > 0) search(0);
    fprintf(stderr, "dlx2: cols=%d rows=%d solutions=%lld nodes=%lld\n", ncols, nrows, nsol, nodes);
    return 0;
}
