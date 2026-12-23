/* profil.c -- STAERKE5-BZ: Teilboegen, Boegen, Fahnen und Viereckszahlen einer Lage.
 *
 * Ebene: Datei "n k", dann n Geraden zu je k = q+1 Punktnummern (Format wie staerke5_ohne_e).
 * Lage (stdin, je Zeile "V A B"): Punkt V, zwei Geraden A, B durch V.  Die uebrigen q-1 Geraden
 * durch V heissen sichtbar, ihre Punkte ungleich V sichtbare Punkte.
 *
 * Ausgabe je Lage (eine Zeile je Kennwort):
 *   M      m_0 .. m_{q-1}: Zahl der Teilboegen der Form mit m Punkten (m sichtbare Punkte auf m
 *          verschiedenen sichtbaren Geraden, keine drei kollinear); m_{q-1} = N_Form.
 *   INV    F2 G H Psi PhiA PhiB: Viereckszahlen der Lage (Bericht, Lemma G).  Ein Formviereck sind vier
 *          sichtbare Punkte auf vier sichtbaren Geraden, keine drei kollinear.
 *          F2 = Zahl der (Formviereck, Paar von Diagonalpunkten, beide auf A oder B),
 *          G  = Zahl der (Formviereck, Paar von Diagonalpunkten auf derselben sichtbaren Geraden),
 *          H  = Zahl der Vierecke mit Diagonaldreieck (V, Punkt auf A, Punkt auf B),
 *          PhiA = Zahl der Vierecke mit sichtbaren Ecken und Diagonalpunkten V und zwei Punkten auf A,
 *          Psi = Zahl der Vierecke mit je zwei Ecken auf A und B und kollinearen Diagonalpunkten.
 *   PAAR   kleinste und groesste Zahl von Boegen der Form durch ein Paar sichtbarer Punkte auf
 *          verschiedenen sichtbaren Geraden; Zahl der Paare mit mindestens 3(q-1) Boegen; Zahl der Paare.
 *   FAHNE  (nur mit -f) kleinste und groesste Zahl T(u,t) von Boegen durch u mit Tangente t in u,
 *          ueber alle Fahnen (u sichtbarer Punkt, t Gerade durch u, nicht durch V); Zahl der Fahnen
 *          mit T >= 6(q-1); Zahl der Fahnen; Histogramm der Zahl der Beruehrbueschel je Fahne
 *          (q-1 Boegen durch u mit Tangente t, die sich paarweise nur in u treffen), 0..9+.
 *   PUNKT  kleinste und groesste Zahl von Boegen der Form durch einen sichtbaren Punkt; Zahl der Punkte
 *          mit mindestens 3q(q-1) Boegen; Zahl der sichtbaren Punkte.
 * Mit "-m K" werden Teilboegen nur bis K Punkte gezaehlt (dann keine Boegen, kein PAAR/PUNKT/FAHNE).
 * Mit "-v" werden nur Boegen aufgezaehlt (keine Gerade ausgelassen); die Zeile M zaehlt dann die
 * Teilboegen auf den ersten m sichtbaren Geraden, die Zeile INV entfaellt.
 *
 * Nur C-Standardbibliothek, deterministisch.  Eigenes Programm; boegen.c wird nicht benutzt.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define QMAX 33
#define NMAX 1200
static int n, k, q, ng;
static int16_t *lin;                 /* lin[p*n+r] = Gerade durch p, r (p != r) */
static int *gpkt;                    /* gpkt[L*k+i] */
static uint8_t *inz;                 /* inz[L*n+p] */
static int V, A, B;
static int sicht[QMAX];
static int gp[QMAX][QMAX];           /* gp[g][i]: i-ter Punkt (ungleich V) der sichtbaren Geraden g */
static int gen_von[NMAX], pos_von[NMAX];
static int8_t *tr;                   /* tr[L*ng+g]: Position des Schnitts von L mit sichtbarer Geraden g, -1 falls L durch V */
static int aufA[QMAX], aufB[QMAX];
static int maxm, fahnen, nurvoll;

static void halt(const char *m) { fprintf(stderr, "FEHLER: %s\n", m); exit(2); }

static unsigned long long M[QMAX];
static int wahl[QMAX], wg[QMAX], nw;
static uint16_t *bog; static long nb, capb;

static void merke(void) {
    if (nb == capb) {
        capb = capb ? 2 * capb : 4096;
        bog = realloc(bog, sizeof(uint16_t) * capb * ng);
        if (!bog) halt("Speicher");
    }
    for (int i = 0; i < ng; i++) bog[nb * ng + wg[i]] = (uint16_t)wahl[i];
    nb++;
}

/* Tiefensuche ueber die sichtbaren Geraden g, g+1, ...: auslassen oder einen erlaubten Punkt waehlen.
 * verb[h]: Bitmaske der auf Gerade h verbotenen Positionen. */
static void suche(int g, const uint64_t *verb) {
    M[nw]++;
    if (nw == ng) { merke(); return; }
    if (nw >= maxm) return;
    for (int h = g; h < (nurvoll ? g + 1 : ng); h++) {
        /* Geraden g..h-1 ausgelassen, Punkt auf h */
        uint64_t frei = ~verb[h] & (((uint64_t)1 << q) - 1);
        while (frei) {
            int i = __builtin_ctzll(frei); frei &= frei - 1;
            int p = gp[h][i];
            uint64_t neu[QMAX];
            for (int x = h + 1; x < ng; x++) neu[x] = verb[x];
            for (int j = 0; j < nw; j++) {
                int L = lin[(long)p * n + wahl[j]];
                const int8_t *t = tr + (long)L * ng;
                for (int x = h + 1; x < ng; x++) neu[x] |= (uint64_t)1 << t[x];
            }
            wahl[nw] = p; wg[nw] = h; nw++;
            suche(h + 1, neu);
            nw--;
        }
    }
}

static int schnitt(int L1, int L2) {
    for (int i = 0; i < k; i++) { int p = gpkt[L1 * k + i]; if (inz[(long)L2 * n + p]) return p; }
    halt("Geraden ohne Schnitt"); return -1;
}

static void formvierecke(unsigned long long *F2, unsigned long long *G) {
    *F2 = *G = 0;
    int g[4], i[4], P[4];
    for (g[0] = 0; g[0] < ng; g[0]++) for (g[1] = g[0] + 1; g[1] < ng; g[1]++)
    for (g[2] = g[1] + 1; g[2] < ng; g[2]++) for (g[3] = g[2] + 1; g[3] < ng; g[3]++)
    for (i[0] = 0; i[0] < q; i[0]++) for (i[1] = 0; i[1] < q; i[1]++) {
        P[0] = gp[g[0]][i[0]]; P[1] = gp[g[1]][i[1]];
        int L01 = lin[(long)P[0] * n + P[1]];
        for (i[2] = 0; i[2] < q; i[2]++) {
            P[2] = gp[g[2]][i[2]];
            if (inz[(long)L01 * n + P[2]]) continue;
            int L02 = lin[(long)P[0] * n + P[2]], L12 = lin[(long)P[1] * n + P[2]];
            for (i[3] = 0; i[3] < q; i[3]++) {
                P[3] = gp[g[3]][i[3]];
                if (inz[(long)L01 * n + P[3]] || inz[(long)L02 * n + P[3]] || inz[(long)L12 * n + P[3]]) continue;
                int D[3], t[3];
                D[0] = schnitt(L01, lin[(long)P[2] * n + P[3]]);
                D[1] = schnitt(L02, lin[(long)P[1] * n + P[3]]);
                D[2] = schnitt(L12, lin[(long)P[0] * n + P[3]]);
                for (int x = 0; x < 3; x++) t[x] = lin[(long)V * n + D[x]];
                for (int x = 0; x < 3; x++) for (int y = x + 1; y < 3; y++) {
                    int zx = (t[x] == A || t[x] == B), zy = (t[y] == A || t[y] == B);
                    if (zx && zy) (*F2)++;
                    if (!zx && !zy && t[x] == t[y]) (*G)++;
                }
            }
        }
    }
}

static void invarianten(unsigned long long *H, unsigned long long *Psi, unsigned long long *PhA, unsigned long long *PhB) {
    *H = *Psi = *PhA = *PhB = 0;
    /* Vierecke mit zwei Ecken auf jeder von zwei sichtbaren Geraden: V ist Diagonalpunkt */
    for (int d1 = 0; d1 < ng; d1++) for (int d2 = d1 + 1; d2 < ng; d2++)
        for (int i1 = 0; i1 < q; i1++) for (int i2 = i1 + 1; i2 < q; i2++)
            for (int j1 = 0; j1 < q; j1++) for (int j2 = j1 + 1; j2 < q; j2++) {
                int P1 = gp[d1][i1], P2 = gp[d1][i2], Q1 = gp[d2][j1], Q2 = gp[d2][j2];
                int X = schnitt(lin[(long)P1 * n + Q1], lin[(long)P2 * n + Q2]);
                int Y = schnitt(lin[(long)P1 * n + Q2], lin[(long)P2 * n + Q1]);
                int xa = inz[(long)A * n + X], xb = inz[(long)B * n + X];
                int ya = inz[(long)A * n + Y], yb = inz[(long)B * n + Y];
                if ((xa && yb) || (xb && ya)) (*H)++;
                if (xa && ya) (*PhA)++;
                if (xb && yb) (*PhB)++;
            }
    /* Vierecke {A1, A2, B1, B2} auf den Zusatzgeraden mit kollinearen Diagonalpunkten */
    for (int i1 = 0; i1 < q; i1++) for (int i2 = i1 + 1; i2 < q; i2++)
        for (int j1 = 0; j1 < q; j1++) for (int j2 = j1 + 1; j2 < q; j2++) {
            int A1 = aufA[i1], A2 = aufA[i2], B1 = aufB[j1], B2 = aufB[j2];
            int X = schnitt(lin[(long)A1 * n + B1], lin[(long)A2 * n + B2]);
            int Y = schnitt(lin[(long)A1 * n + B2], lin[(long)A2 * n + B1]);
            if (lin[(long)V * n + X] == lin[(long)V * n + Y]) (*Psi)++;
        }
}

/* Cliquen der Groesse ziel in einem kleinen Graphen (Adjazenz als Bitmasken ueber bis zu 256 Knoten) */
#define TW 4
static uint64_t adj[256][TW];
static unsigned long long cliq;
static void clique(uint64_t *kand, int groesse, int ziel) {
    if (groesse == ziel) { cliq++; return; }
    for (int w = 0; w < TW; w++) {
        uint64_t m = kand[w];
        while (m) {
            int v = w * 64 + __builtin_ctzll(m); m &= m - 1;
            uint64_t neu[TW]; int cnt = 0;
            for (int x = 0; x < TW; x++) {
                neu[x] = kand[x] & adj[v][x];
                /* nur groessere Knoten */
                if (x < w) neu[x] = 0;
                else if (x == w) neu[x] &= ~(((uint64_t)2 << (v & 63)) - 1);
                cnt += __builtin_popcountll(neu[x]);
            }
            if (groesse + 1 + cnt >= ziel) clique(neu, groesse + 1, ziel);
        }
    }
}

int main(int argc, char **argv) {
    const char *datei = NULL; maxm = QMAX; fahnen = 0;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "-m") && i + 1 < argc) maxm = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-f")) fahnen = 1;
        else if (!strcmp(argv[i], "-v")) nurvoll = 1;
        else datei = argv[i];
    }
    if (!datei) halt("Aufruf: profil [-m K] [-f] EBENE < Lagen");
    FILE *f = fopen(datei, "r"); if (!f) halt("Datei");
    if (fscanf(f, "%d %d", &n, &k) != 2) halt("Kopf");
    q = k - 1; ng = q - 1;
    if (n != q * q + q + 1 || n > NMAX || q >= QMAX) halt("Groesse");
    gpkt = malloc(sizeof(int) * n * k); inz = calloc((size_t)n * n, 1);
    lin = malloc(sizeof(int16_t) * (size_t)n * n);
    memset(lin, 0xff, sizeof(int16_t) * (size_t)n * n);
    for (int L = 0; L < n; L++) for (int i = 0; i < k; i++) {
        if (fscanf(f, "%d", &gpkt[L * k + i]) != 1) halt("Gerade");
        inz[(long)L * n + gpkt[L * k + i]] = 1;
    }
    fclose(f);
    for (int L = 0; L < n; L++) for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) if (i != j) {
        int p = gpkt[L * k + i], r = gpkt[L * k + j];
        if (lin[(long)p * n + r] != -1) halt("Punktpaar auf zwei Geraden");
        lin[(long)p * n + r] = (int16_t)L;
    }
    for (int p = 0; p < n; p++) for (int r = 0; r < n; r++) if (p != r && lin[(long)p * n + r] == -1) halt("Punktpaar ohne Gerade");
    tr = malloc((size_t)n * ng);
    while (scanf("%d %d %d", &V, &A, &B) == 3) {
        if (!inz[(long)A * n + V] || !inz[(long)B * n + V] || A == B) halt("Lage");
        int c = 0;
        for (int L = 0; L < n; L++) if (inz[(long)L * n + V] && L != A && L != B) sicht[c++] = L;
        if (c != ng) halt("sichtbare Geraden");
        for (int g = 0; g < ng; g++) { int i = 0; for (int j = 0; j < k; j++) { int p = gpkt[sicht[g] * k + j]; if (p != V) { gp[g][i] = p; gen_von[p] = g; pos_von[p] = i; i++; } } }
        { int i = 0, j = 0; for (int x = 0; x < k; x++) { int p = gpkt[A * k + x]; if (p != V) aufA[i++] = p; p = gpkt[B * k + x]; if (p != V) aufB[j++] = p; } }
        for (int L = 0; L < n; L++) for (int g = 0; g < ng; g++) {
            if (inz[(long)L * n + V]) { tr[(long)L * ng + g] = 63; continue; }   /* nie benutzt */
            int p = schnitt(L, sicht[g]); tr[(long)L * ng + g] = (int8_t)pos_von[p];
        }
        memset(M, 0, sizeof M); nb = 0; nw = 0;
        uint64_t verb[QMAX]; memset(verb, 0, sizeof verb);
        suche(0, verb);
        printf("LAGE %d %d %d\nM", V, A, B);
        for (int m = 0; m <= ng && m <= maxm; m++) printf(" %llu", M[m]);
        printf("\n");
        if (!nurvoll) {
            unsigned long long F2, G, H, Psi, PhA, PhB; formvierecke(&F2, &G); invarianten(&H, &Psi, &PhA, &PhB);
            printf("INV %llu %llu %llu %llu %llu %llu\n", F2, G, H, Psi, PhA, PhB);
        }
        if (maxm >= ng) {
            /* Paare */
            int np = ng * q;
            unsigned *pz = calloc((size_t)np * np, sizeof(unsigned));
            for (long b = 0; b < nb; b++) for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++)
                pz[(long)(g * q + pos_von[bog[b * ng + g]]) * np + h * q + pos_von[bog[b * ng + h]]]++;
            unsigned pmin = ~0u, pmax = 0; long pgross = 0, paare = 0;
            for (int g = 0; g < ng; g++) for (int h = g + 1; h < ng; h++) for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) {
                unsigned z = pz[(long)(g * q + i) * np + h * q + j]; paare++;
                if (z < pmin) pmin = z;
                if (z > pmax) pmax = z;
                if (z >= (unsigned)(3 * (q - 1))) pgross++;
            }
            printf("PAAR %u %u %ld %ld\n", pmin, pmax, pgross, paare);
            free(pz);
            {
                unsigned *uz = calloc(np, sizeof(unsigned)); unsigned umin = ~0u, umax = 0; long ugross = 0;
                for (long b = 0; b < nb; b++) for (int g = 0; g < ng; g++) uz[g * q + pos_von[bog[b * ng + g]]]++;
                for (int x = 0; x < np; x++) {
                    if (uz[x] < umin) umin = uz[x];
                    if (uz[x] > umax) umax = uz[x];
                    if (uz[x] >= (unsigned)(3 * q * (q - 1))) ugross++;
                }
                printf("PUNKT %u %u %ld %d\n", umin, umax, ugross, np);
                free(uz);
            }
            if (fahnen) {
                /* Fahnen (u, t): Liste der Boegen mit Tangente t in u */
                long nf = (long)np * n;                     /* Index (sichtbarer Punkt, Gerade) */
                unsigned *fz = calloc(nf, sizeof(unsigned));
                long *start = calloc(nf + 1, sizeof(long));
                int *mk = calloc(n, sizeof(int));
                for (int pass = 0; pass < 2; pass++) {
                    long *lage = NULL; long *liste = NULL;
                    if (pass == 1) {
                        for (long x = 0; x < nf; x++) start[x + 1] = start[x] + fz[x];
                        lage = malloc(sizeof(long) * nf); memcpy(lage, start, sizeof(long) * nf);
                        liste = malloc(sizeof(long) * (start[nf] + 1));
                    }
                    for (long b = 0; b < nb; b++) {
                        const uint16_t *a = bog + b * ng;
                        for (int g = 0; g < ng; g++) {
                            int u = a[g];
                            for (int L = 0; L < n; L++) mk[L] = 0;
                            for (int h = 0; h < ng; h++) if (h != g) mk[lin[(long)u * n + a[h]]] = 1;
                            for (int L = 0; L < n; L++) if (inz[(long)L * n + u] && !inz[(long)L * n + V] && !mk[L]) {
                                long x = (long)(g * q + pos_von[u]) * n + L;
                                if (pass == 0) fz[x]++; else liste[lage[x]++] = b;
                            }
                        }
                    }
                    if (pass == 1) {
                        unsigned fmin = ~0u, fmax = 0; long fgross = 0, fanz = 0; unsigned long long hist[10] = {0};
                        for (int g = 0; g < ng; g++) for (int i = 0; i < q; i++) {
                            int u = gp[g][i];
                            for (int L = 0; L < n; L++) if (inz[(long)L * n + u] && !inz[(long)L * n + V]) {
                                long x = (long)(g * q + i) * n + L; unsigned z = fz[x]; fanz++;
                                if (z < fmin) fmin = z;
                                if (z > fmax) fmax = z;
                                if (z >= (unsigned)(6 * (q - 1))) fgross++;
                                unsigned long long nbue = 0;
                                if (z >= (unsigned)(q - 1)) {
                                    if (z > 256) halt("Fahne mit mehr als 256 Boegen");
                                    const long *li = liste + start[x];
                                    memset(adj, 0, sizeof adj);
                                    for (unsigned s = 0; s < z; s++) for (unsigned t = s + 1; t < z; t++) {
                                        int gem = 0; const uint16_t *a = bog + li[s] * ng, *c2 = bog + li[t] * ng;
                                        for (int h = 0; h < ng; h++) gem += a[h] == c2[h];
                                        if (gem == 1) { adj[s][t >> 6] |= (uint64_t)1 << (t & 63); adj[t][s >> 6] |= (uint64_t)1 << (s & 63); }
                                    }
                                    uint64_t kand[TW] = {0};
                                    for (unsigned s = 0; s < z; s++) kand[s >> 6] |= (uint64_t)1 << (s & 63);
                                    cliq = 0; clique(kand, 0, q - 1); nbue = cliq;
                                }
                                hist[nbue > 9 ? 9 : nbue]++;
                            }
                        }
                        { unsigned long long sum = 0; for (long x = 0; x < nf; x++) sum += fz[x];
                          if (sum != 2ULL * (q - 1) * nb && q % 2) halt("Tangentenzahl"); }
                        printf("FAHNE %u %u %ld %ld |", fmin, fmax, fgross, fanz);
                        for (int x = 0; x < 10; x++) printf(" %llu", hist[x]);
                        printf("\n");
                        free(lage); free(liste);
                    }
                }
                free(fz); free(start); free(mk);
            }
        }
        fflush(stdout);
    }
    return 0;
}
