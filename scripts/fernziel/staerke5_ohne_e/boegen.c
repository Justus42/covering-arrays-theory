/* boegen.c -- q-Boegen der Form "V plus ein Punkt je sichtbarer Geraden" in einer projektiven Ebene.
 *
 * Ebene: Datei "n k", dann n Geraden zu je k = q+1 Punktnummern.
 * Lage: Punkt V, zwei Geraden A, B durch V (Zusatzgeraden).  Die uebrigen q-1 Geraden durch V
 * heissen sichtbar.  Ein Bogen der Form ist eine Wahl je eines Punkts (ungleich V) auf jeder
 * sichtbaren Geraden, keine drei kollinear.  Mit V ist das ein q-Bogen mit den Tangenten A, B in V.
 *
 * Eingabe (stdin), je Zeile eine Aufgabe:
 *   "L V A B"            volle Aufzaehlung der Lage, Statistik ueber alle nicht kollinearen Tripel tau
 *   "T V A B p1 p2 p3"   alle Boegen durch V, p1, p2, p3 (drei sichtbare Punkte, verschiedene Geraden)
 * Ausgabe je Aufgabe eine Zeile (Felder siehe unten).  Mit Argument "-b" werden zusaetzlich
 * die Boegen selbst ausgegeben (Zeilen "B <Klasse> <Punkt je sichtbarer Geraden>").
 *
 * Ergaenzungspunkt: R auf A oder B (ungleich V), durch den keine Sekante des Bogens geht.
 * Klasse eines Bogens: 'a' (R auf A), 'b' (R auf B), 'v' (vollstaendig, kein R).
 * "genau": groesste Menge von Boegen durch tau, die sich paarweise genau in tau treffen.
 *
 * Nur C-Standardbibliothek, deterministisch.  Eigenes Programm, nicht von arcs.c (Hall25) abgeleitet.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define QMAX 31
#define NMAX 1000
static int n, k, q, ng;
static int16_t *lin;                 /* lin[p*n+r] = Gerade durch p, r */
static int **gpkt;                   /* Punkte je Gerade */
static int V, A, B;
static int sicht[QMAX];              /* sichtbare Geraden */
static int gp[QMAX][QMAX];           /* gp[g][i] */
static int gen_von[NMAX], pos_von[NMAX];
static int8_t *tr;                   /* tr[L*ng+g] = Position des Schnitts von L mit sichtbarer Geraden g */
static int aufA[QMAX], aufB[QMAX];   /* Punkte ungleich V auf A, B */

static void halt(const char *m) { fprintf(stderr, "FEHLER: %s\n", m); exit(2); }

/* ------------------------------------------------------------------ Bogenliste */
static uint16_t *bog; static char *bkl; static long nb, capb;
static unsigned long long knoten;

static char klasse(const int *a) {
    /* sucht Ergaenzungspunkt auf A, dann B; prueft Eindeutigkeit */
    static int marke[NMAX]; static int stempel = 0;
    char kl = 'v'; int zahl = 0;
    for (int s = 0; s < 2; s++) {
        const int *auf = s ? aufB : aufA;
        for (int i = 0; i < q; i++) {
            int R = auf[i], ok = 1;
            stempel++;
            for (int g = 0; g < ng; g++) {
                int L = lin[(long)R * n + a[g]];
                if (marke[L] == stempel) { ok = 0; break; }
                marke[L] = stempel;
            }
            if (ok) { zahl++; kl = s ? 'b' : 'a'; }
        }
    }
    if (zahl > 1) kl = '2';          /* zwei Ergaenzungspunkte: bei ungeradem q >= 5 unmoeglich (Qvist) */
    return kl;
}

static int wahl[QMAX], nwahl, zuw[QMAX], frei[QMAX];

static void merke(void) {
    if (nb == capb) {
        capb = capb ? 2 * capb : 1024;
        bog = realloc(bog, sizeof(uint16_t) * capb * ng);
        bkl = realloc(bkl, capb);
        if (!bog || !bkl) halt("Speicher");
    }
    for (int g = 0; g < ng; g++) bog[nb * ng + g] = (uint16_t)zuw[g];
    bkl[nb] = klasse(zuw);
    nb++;
}

static void suche(const uint32_t *dom, int rest) {
    knoten++;
    if (rest == 0) { merke(); return; }
    int bi = 0, bc = 99;
    for (int r = 0; r < rest; r++) {
        int c = __builtin_popcount(dom[frei[r]]);
        if (c < bc) { bc = c; bi = r; }
    }
    if (bc == 0) return;
    int g = frei[bi];
    frei[bi] = frei[rest - 1]; frei[rest - 1] = g;
    uint32_t m = dom[g];
    uint32_t nd[QMAX];
    while (m) {
        int i = __builtin_ctz(m); m &= m - 1;
        int p = gp[g][i], ok = 1;
        for (int r = 0; r < rest - 1; r++) nd[frei[r]] = dom[frei[r]];
        const int16_t *lp = lin + (long)p * n;
        for (int c = 0; c < nwahl && ok; c++) {
            const int8_t *t = tr + (long)lp[wahl[c]] * ng;
            for (int r = 0; r < rest - 1; r++) {
                int h = frei[r];
                nd[h] &= ~(1u << t[h]);
            }
        }
        for (int r = 0; r < rest - 1; r++) if (!nd[frei[r]]) { ok = 0; break; }
        if (!ok) continue;
        zuw[g] = p; wahl[nwahl++] = p;
        suche(nd, rest - 1);
        nwahl--;
    }
    frei[rest - 1] = frei[bi]; frei[bi] = g;
}

static void lage_setzen(int v, int a, int b) {
    V = v; A = a; B = b;
    int c = 0;
    static char durchV[NMAX];
    memset(durchV, 0, sizeof durchV);
    for (int L = 0; L < n; L++) for (int i = 0; i < k; i++) if (gpkt[L][i] == V) durchV[L] = 1;
    if (!durchV[A] || !durchV[B] || A == B) halt("A, B nicht durch V");
    for (int L = 0; L < n; L++) if (durchV[L] && L != A && L != B) sicht[c++] = L;
    if (c != ng) halt("Zahl sichtbarer Geraden");
    for (int p = 0; p < n; p++) gen_von[p] = pos_von[p] = -1;
    for (int g = 0; g < ng; g++) {
        int j = 0;
        for (int i = 0; i < k; i++) {
            int p = gpkt[sicht[g]][i];
            if (p == V) continue;
            gen_von[p] = g; pos_von[p] = j; gp[g][j++] = p;
        }
    }
    int ja = 0, jb = 0;
    for (int i = 0; i < k; i++) {
        if (gpkt[A][i] != V) aufA[ja++] = gpkt[A][i];
        if (gpkt[B][i] != V) aufB[jb++] = gpkt[B][i];
    }
    for (int L = 0; L < n; L++) {
        if (durchV[L]) continue;
        int z = 0;
        for (int i = 0; i < k; i++) {
            int p = gpkt[L][i];
            if (gen_von[p] >= 0) { tr[(long)L * ng + gen_von[p]] = (int8_t)pos_von[p]; z++; }
        }
        if (z != ng) halt("Transversale");
    }
}

/* Aufzaehlen mit m festen Punkten */
static int aufzaehlen(int m, const int *fest) {
    uint32_t dom[QMAX];
    for (int g = 0; g < ng; g++) { dom[g] = (1u << q) - 1; zuw[g] = -1; }
    nwahl = 0; nb = 0; knoten = 0;
    for (int i = 0; i < m; i++) {
        int p = fest[i];
        if (p < 0 || p >= n || gen_von[p] < 0 || zuw[gen_von[p]] >= 0) return 0;
        int g = gen_von[p];
        if (!(dom[g] & (1u << pos_von[p]))) return 1;    /* kollinear mit frueheren: kein Bogen */
        for (int c = 0; c < nwahl; c++) {
            int L = lin[(long)p * n + wahl[c]];
            for (int h = 0; h < ng; h++) if (zuw[h] < 0 && h != g) dom[h] &= ~(1u << tr[(long)L * ng + h]);
        }
        zuw[g] = p; wahl[nwahl++] = p;
    }
    int rest = 0;
    for (int g = 0; g < ng; g++) if (zuw[g] < 0) frei[rest++] = g;
    suche(dom, rest);
    return 1;
}

static int gemeinsam(long x, long y) {
    int c = 0;
    for (int g = 0; g < ng; g++) c += bog[x * ng + g] == bog[y * ng + g];
    return c;
}

/* groesste Menge paarweise "genau 3 gemeinsam" unter den Boegen idx[0..m-1] */
static int best_clique;
static void clique(const long *idx, int m, int *cand, int nc, int groesse) {
    if (groesse > best_clique) best_clique = groesse;
    if (groesse + nc <= best_clique) return;
    for (int i = 0; i < nc; i++) {
        int neu[64], nn = 0;
        for (int j = i + 1; j < nc; j++)
            if (gemeinsam(idx[cand[i]], idx[cand[j]]) == 3) neu[nn++] = cand[j];
        clique(idx, m, neu, nn, groesse + 1);
    }
}
static int groesste_genau(const long *idx, int m) {
    int cand[64];
    if (m > 64) halt("mehr als 64 Boegen durch ein Tripel");
    for (int i = 0; i < m; i++) cand[i] = i;
    best_clique = 0;
    clique(idx, m, cand, m, 0);
    return best_clique;
}

#define HMAX 16
int main(int argc, char **argv) {
    int zeige = 0;
    const char *datei = NULL;
    for (int i = 1; i < argc; i++) { if (!strcmp(argv[i], "-b")) zeige = 1; else datei = argv[i]; }
    if (!datei) halt("Aufruf: boegen [-b] EBENE < AUFGABEN");
    FILE *f = fopen(datei, "r");
    if (!f) halt("Ebene nicht lesbar");
    if (fscanf(f, "%d %d", &n, &k) != 2) halt("Kopf");
    q = k - 1; ng = q - 1;
    if (q > QMAX || q < 4 || n != q * q + q + 1 || n > NMAX) halt("q");
    gpkt = malloc(sizeof(int *) * n);
    lin = malloc(sizeof(int16_t) * (long)n * n);
    for (long i = 0; i < (long)n * n; i++) lin[i] = -1;
    for (int L = 0; L < n; L++) {
        gpkt[L] = malloc(sizeof(int) * k);
        for (int i = 0; i < k; i++) if (fscanf(f, "%d", &gpkt[L][i]) != 1) halt("Datei");
        for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) if (i != j) {
            long x = (long)gpkt[L][i] * n + gpkt[L][j];
            if (lin[x] != -1) halt("Punktpaar auf zwei Geraden");
            lin[x] = (int16_t)L;
        }
    }
    fclose(f);
    for (int p = 0; p < n; p++) for (int r = 0; r < n; r++) if (p != r && lin[(long)p * n + r] < 0) halt("Punktpaar ohne Gerade");
    tr = malloc((long)n * ng);
    char art; int v, a, b;
    while (scanf(" %c %d %d %d", &art, &v, &a, &b) == 4) {
        lage_setzen(v, a, b);
        if (art == 'T') {
            int fest[3];
            if (scanf("%d %d %d", &fest[0], &fest[1], &fest[2]) != 3) halt("Aufgabe T");
            if (!aufzaehlen(3, fest)) halt("Tripel ungueltig");
            long idx[64]; long na = 0, nbb = 0, nv = 0, n2 = 0;
            if (nb > 64) halt("mehr als 64 Boegen durch ein Tripel");
            for (long i = 0; i < nb; i++) { idx[i] = i; na += bkl[i] == 'a'; nbb += bkl[i] == 'b'; nv += bkl[i] == 'v'; n2 += bkl[i] == '2'; }
            int gg = groesste_genau(idx, (int)nb);
            /* T V A B p1 p2 p3 | Boegen | auf A | auf B | vollstaendig | zwei Punkte | genau | Knoten */
            printf("T %d %d %d %d %d %d | %ld | %ld %ld %ld %ld | %d | %llu\n", v, a, b, fest[0], fest[1], fest[2],
                   nb, na, nbb, nv, n2, gg, knoten);
            if (zeige) for (long i = 0; i < nb; i++) {
                printf("B %c", bkl[i]);
                for (int g = 0; g < ng; g++) printf(" %d", bog[i * ng + g]);
                printf("\n");
            }
        } else if (art == 'L') {
            aufzaehlen(0, NULL);
            long na = 0, nbb = 0, nv = 0, n2 = 0;
            for (long i = 0; i < nb; i++) { na += bkl[i] == 'a'; nbb += bkl[i] == 'b'; nv += bkl[i] == 'v'; n2 += bkl[i] == '2'; }
            /* Statistik ueber tau: Schluessel = (g1<g2<g3, Positionen) */
            long ntr = (long)ng * (ng - 1) * (ng - 2) / 6;
            long qq = (long)q * q * q;
            int *zahl = calloc(ntr * qq, sizeof(int));
            long *start = malloc(sizeof(long) * (ntr * qq + 1));
            long tnum = 0, ein = nb * ntr;
            long *wer = malloc(sizeof(long) * (ein ? ein : 1));
            for (int pass = 0; pass < 2; pass++) {
                if (pass == 1) {
                    long s = 0;
                    for (long t = 0; t < ntr * qq; t++) { start[t] = s; s += zahl[t]; zahl[t] = 0; }
                    start[ntr * qq] = s;
                }
                for (long i = 0; i < nb; i++) {
                    tnum = 0;
                    for (int g1 = 0; g1 < ng; g1++) for (int g2 = g1 + 1; g2 < ng; g2++) for (int g3 = g2 + 1; g3 < ng; g3++) {
                        long key = tnum * qq + (long)pos_von[bog[i * ng + g1]] * q * q
                                 + pos_von[bog[i * ng + g2]] * q + pos_von[bog[i * ng + g3]];
                        if (pass == 1) wer[start[key] + zahl[key]] = i;
                        zahl[key]++;
                        tnum++;
                    }
                }
            }
            long hz[HMAX + 1], hg[HMAX + 1], gleich_ab = 0, groesser = 0;
            memset(hz, 0, sizeof hz); memset(hg, 0, sizeof hg);
            long nichtkoll = ntr * (qq - (long)q * q);
            long belegt = 0;
            for (long t = 0; t < ntr * qq; t++) {
                int z = zahl[t];
                if (!z) continue;
                belegt++;
                hz[z > HMAX ? HMAX : z]++;
                int gg = 1;
                if (z >= 2) {
                    gg = groesste_genau(wer + start[t], z);
                    for (int x = 0; x < z; x++) for (int y = x + 1; y < z; y++) {
                        long bx = wer[start[t] + x], by = wer[start[t] + y];
                        if (gemeinsam(bx, by) > 3) groesser++;
                        if (bkl[bx] == bkl[by] && bkl[bx] != 'v') gleich_ab++;
                    }
                }
                hg[gg > HMAX ? HMAX : gg]++;
            }
            hz[0] = hg[0] = nichtkoll - belegt;
            /* L V A B | Boegen | auf A | auf B | vollstaendig | zwei | Tripel nach Bogenzahl 0..5,6+ |
               Tripel nach "genau" 0..4,5+ | Paare mit Schnitt > tau | Paare gleicher Ergaenzungsgerade | Knoten */
            long h6 = 0, g5 = 0;
            for (int i = 6; i <= HMAX; i++) h6 += hz[i];
            for (int i = 5; i <= HMAX; i++) g5 += hg[i];
            printf("L %d %d %d | %ld | %ld %ld %ld %ld | %ld %ld %ld %ld %ld %ld %ld | %ld %ld %ld %ld %ld %ld | %ld | %ld | %llu\n",
                   v, a, b, nb, na, nbb, nv, n2, hz[0], hz[1], hz[2], hz[3], hz[4], hz[5], h6,
                   hg[0], hg[1], hg[2], hg[3], hg[4], g5, groesser, gleich_ab, knoten);
            if (zeige) for (long i = 0; i < nb; i++) {
                printf("B %c", bkl[i]);
                for (int g = 0; g < ng; g++) printf(" %d", bog[i * ng + g]);
                printf("\n");
            }
            free(zahl); free(start); free(wer);
        } else halt("Aufgabenart");
        fflush(stdout);
    }
    return 0;
}
