/* ptsuche.c -- Bueschel T an der Fahne (P, Ferngerade) einer Translationsebene, in Koordinaten (STAERKE5-BUESCHEL).
 *
 * Aufruf:  ptsuche <instanz> [planar 0|1] [max_loesungen] [x* y*]
 * Mit x* y* wird zusaetzlich f(x*) = y* verlangt (Normierung durch eine Gruppe, siehe Bericht: N statt |T|).
 * <instanz> von koord.py: q, addS, addP, phi_0 = 0, phi_1, ..., phi_{q-1} (Komponenten ausser P als Graphen
 * additiver Abbildungen S0 -> C_P).  Gesucht sind alle f: S0 -> C_P mit
 *   f(0) = 0, f(x) != 0 fuer x != 0           (Oval durch den Ursprung u mit Tangente S0 = z),
 *   fuer jede Komponente k: x -> f(x) - phi_k(x) nimmt jeden Wert hoechstens zweimal an
 *                                              (keine Gerade ausser durch P traegt drei Punkte),
 * also die Ovale durch P und u mit Tangenten Ferngerade und z.  Mit planar 1 (Voreinstellung) wird zusaetzlich
 * die notwendige Bedingung "f planar" (x -> f(x+a) - f(x) injektiv fuer a != 0; Satz PL im Bericht) zur
 * Beschneidung benutzt; planar 0 rechnet ohne sie (Kontrolle: gleiche Loesungen).
 * Ausgabe: |T|, Knoten, Verteilung N(w) = Zahl der Loesungen mit f(e) = w (e = Element 1 von S0),
 * fuer alle Paare f != g aus T: Zahl der x != 0 mit f(x) = g(x) (gemeinsame Punkte ausser P, u),
 * und (C) fuer die Translationsnetze: max_{a,c} |{x : f(x) = g(x - a) + c}|.
 * Jede Loesung wird von Grund auf nachgeprueft (Oval, planar); Abweichungen zaehlen in "Fehler".
 * Nur Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned __int128 msk;
#define BIT(i) (((msk)1) << (i))
static int q;
static int *addS, *addP, *subS, *subP, *phi;     /* phi[k*q + x] */
static int planar = 1;
static long fehler = 0;

static int *f;            /* f[x], -1 offen */
static int *cnt;          /* cnt[k*q + v] */
static msk *dom;          /* dom[t*q + x] */
static msk *used;         /* used[a] Bitmenge der Differenzen c */
static int *ustack; static long usp;
static long long knoten;
static int *sol; static long nsol, capsol;
static long *Nw;

static int pc(msk m) { return __builtin_popcountll((uint64_t)m) + __builtin_popcountll((uint64_t)(m >> 64)); }

static void lies(const char *pfad) {
    FILE *fp = fopen(pfad, "r");
    if (!fp || fscanf(fp, "%d", &q) != 1) { fprintf(stderr, "Instanz?\n"); exit(1); }
    if (q > 127) exit(1);
    addS = malloc(sizeof(int) * q * q); addP = malloc(sizeof(int) * q * q);
    subS = malloc(sizeof(int) * q * q); subP = malloc(sizeof(int) * q * q);
    phi = malloc(sizeof(int) * q * q);
    for (int i = 0; i < q * q; i++) if (fscanf(fp, "%d", &addS[i]) != 1) exit(1);
    for (int i = 0; i < q * q; i++) if (fscanf(fp, "%d", &addP[i]) != 1) exit(1);
    for (int i = 0; i < q * q; i++) if (fscanf(fp, "%d", &phi[i]) != 1) exit(1);
    fclose(fp);
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) {
        subS[addS[a * q + b] * q + b] = a;
        subP[addP[a * q + b] * q + b] = a;
    }
}

static int pruefe(const int *g) {
    if (g[0] != 0) return 0;
    for (int x = 1; x < q; x++) if (g[x] == 0) return 0;
    int *c = calloc(q, sizeof(int));
    int ok = 1;
    for (int k = 0; k < q && ok; k++) {
        memset(c, 0, sizeof(int) * q);
        for (int x = 0; x < q; x++) if (++c[subP[g[x] * q + phi[k * q + x]]] > 2) ok = 0;
    }
    for (int a = 1; a < q && ok; a++) {         /* planar */
        memset(c, 0, sizeof(int) * q);
        for (int x = 0; x < q; x++) if (++c[subP[g[addS[x * q + a]] * q + g[x]]] > 1) ok = 0;
    }
    free(c);
    return ok;
}

/* verbietet Wert y fuer offenes x in E */
#define VERBIETE(E, x, y) do { if (f[x] < 0) (E)[x] &= ~BIT(y); } while (0)

static void suche(int t) {
    knoten++;
    msk *D = dom + (size_t)t * q;
    int best = -1, bc = 1000;
    for (int x = 1; x < q; x++) if (f[x] < 0) { int c = pc(D[x]); if (c < bc) { bc = c; best = x; } }
    if (best < 0) {
        if (!pruefe(f)) { fehler++; fprintf(stderr, "Fehler: Loesung ungueltig\n"); }
        Nw[f[1]]++;
        if (nsol < capsol) memcpy(sol + nsol * q, f, sizeof(int) * q);
        nsol++;
        return;
    }
    if (bc == 0) return;
    int x = best;
    msk m = D[x];
    for (int y = 1; y < q; y++) if ((m >> y) & 1) {
        msk *E = dom + (size_t)(t + 1) * q;
        memcpy(E, D, sizeof(msk) * q);
        f[x] = y;
        long usp0 = usp;
        int ok = 1;
        /* (O) Geraden */
        for (int k = 0; k < q; k++) {
            int v = subP[y * q + phi[k * q + x]];
            int *cc = &cnt[k * q + v];
            (*cc)++;
            if (*cc == 2) for (int x1 = 1; x1 < q; x1++) VERBIETE(E, x1, addP[v * q + phi[k * q + x1]]);
            if (*cc > 2) ok = 0;
        }
        /* (Pl) planar */
        if (planar && ok) {
            for (int a = 1; a < q; a++) {        /* alte Differenzen gegen neue Paare (x, x+a) mit x+a offen */
                int x1 = addS[x * q + a];
                if (f[x1] >= 0) continue;
                msk u = used[a];
                for (int c = 0; c < q && u; c++) if ((u >> c) & 1) { E[x1] &= ~BIT(addP[y * q + c]); u &= ~BIT(c); }
            }
            for (int x2 = 0; x2 < q && ok; x2++) if (x2 != x && f[x2] >= 0) {   /* neue Differenzen */
                int a = subS[x2 * q + x], c = subP[f[x2] * q + y];
                int a2 = subS[x * q + x2], c2 = subP[y * q + f[x2]];
                if (((used[a] >> c) & 1) || ((used[a2] >> c2) & 1)) { ok = 0; break; }
                used[a] |= BIT(c); ustack[usp++] = a * 128 + c;
                used[a2] |= BIT(c2); ustack[usp++] = a2 * 128 + c2;
                for (int x1 = 1; x1 < q; x1++) if (f[x1] < 0) {
                    int z1 = addS[x1 * q + a];  if (f[z1] >= 0) E[x1] &= ~BIT(subP[f[z1] * q + c]);
                    int z2 = addS[x1 * q + a2]; if (f[z2] >= 0) E[x1] &= ~BIT(subP[f[z2] * q + c2]);
                }
            }
        }
        if (ok) for (int x1 = 1; x1 < q; x1++) if (f[x1] < 0 && E[x1] == 0) { ok = 0; break; }
        if (ok) suche(t + 1);
        while (usp > usp0) { usp--; int a = ustack[usp] / 128, c = ustack[usp] % 128; used[a] &= ~BIT(c); }
        for (int k = 0; k < q; k++) cnt[k * q + subP[y * q + phi[k * q + x]]]--;
        f[x] = -1;
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Aufruf: ptsuche <instanz> [planar] [max]\n"); return 1; }
    lies(argv[1]);
    if (argc > 2) planar = atoi(argv[2]);
    capsol = argc > 3 ? atol(argv[3]) : 5000;
    f = malloc(sizeof(int) * q); cnt = calloc(q * q, sizeof(int));
    dom = malloc(sizeof(msk) * (size_t)(q + 2) * q); used = calloc(q, sizeof(msk));
    ustack = malloc(sizeof(int) * 2 * q * q); usp = 0;
    sol = malloc(sizeof(int) * q * capsol); Nw = calloc(q, sizeof(long));
    /* Kontrollen der Instanz */
    for (int k = 0; k < q; k++) for (int a = 0; a < q; a++) for (int b = 0; b < q; b++)
        if (phi[k * q + addS[a * q + b]] != addP[phi[k * q + a] * q + phi[k * q + b]]) { fehler++; goto weiter; }
weiter:
    for (int k = 0; k < q; k++) for (int l = 0; l < k; l++) {
        int seen[128] = {0};
        for (int x = 0; x < q; x++) { int d = subP[phi[k * q + x] * q + phi[l * q + x]]; if (seen[d]++) fehler++; }
    }
    /* Start: f(0) = 0 */
    for (int x = 0; x < q; x++) f[x] = -1;
    f[0] = 0;
    for (int k = 0; k < q; k++) cnt[k * q + 0] = 1;
    cnt[0] = 2;                                   /* Tangente S0 im Ursprung: kein weiterer Punkt mit f = 0 */
    for (int x = 1; x < q; x++) dom[x] = (((msk)1 << q) - 1) & ~BIT(0);
    nsol = 0; knoten = 0;
    int fx = argc > 5 ? atoi(argv[4]) : -1, fy = argc > 5 ? atoi(argv[5]) : -1;
    if (fx >= 0) dom[fx] = BIT(fy);
    msk m0 = dom[1];
    for (int y = 1; y < q; y++) if ((m0 >> y) & 1) {
        for (int x = 1; x < q; x++) dom[x] = (((msk)1 << q) - 1) & ~BIT(0);
        if (fx >= 0) dom[fx] = BIT(fy);
        dom[1] &= BIT(y);
        if (!dom[1]) continue;
        suche(0);
    }
    if (fx >= 0) printf("q %d  planar %d  normiert f(%d)=%d: N %ld  Knoten %lld\n", q, planar, fx, fy, nsol, knoten);
    else printf("q %d  planar %d  |T| %ld  Knoten %lld\n", q, planar, nsol, knoten);
    long hist[130] = {0}; long mx = 0;
    for (int y = 1; y < q; y++) { hist[Nw[y]]++; if (Nw[y] > mx) mx = Nw[y]; }
    printf("  N(w), w != 0 auf der Senkrechten durch e:");
    for (long i = 0; i <= mx; i++) if (hist[i]) printf(" %ld:%ld", i, hist[i]);
    printf("\n");
    long ns = nsol < capsol ? nsol : capsol;
    if (ns == nsol && ns > 1) {
        long mh[130] = {0}; int maxm = 0; long Chist[130] = {0}; int maxC = 0;
        int *c = malloc(sizeof(int) * q);
        for (long i = 0; i < ns; i++) for (long j = i + 1; j < ns; j++) {
            int *g = sol + i * q, *h = sol + j * q, m = 0;
            for (int x = 1; x < q; x++) if (g[x] == h[x]) m++;
            mh[m]++; if (m > maxm) maxm = m;
            int C = 0;
            for (int a = 0; a < q; a++) {
                memset(c, 0, sizeof(int) * q);
                for (int x = 0; x < q; x++) { int v = subP[g[x] * q + h[subS[x * q + a]]]; if (++c[v] > C) C = c[v]; }
            }
            Chist[C]++; if (C > maxC) maxC = C;
        }
        printf("  Paare %ld; gemeinsame Punkte ausser P,u:", ns * (ns - 1) / 2);
        for (int i = 0; i <= maxm; i++) if (mh[i]) printf(" %d:%ld", i, mh[i]);
        printf("; max Kreuzschnitt der Netze (C):");
        for (int i = 0; i <= maxC; i++) if (Chist[i]) printf(" %d:%ld", i, Chist[i]);
        printf("\n");
        free(c);
    }
    printf("  Fehler %ld\n", fehler);
    return 0;
}
