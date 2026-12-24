/* relax.c -- Boegen der Form durch ein festes Punktpaar in einer Lage mit j Zusatzgeraden.
 *
 * Eingabe (stdin): "q k j", dann q^2 Zeilen mit k + j Symbolen: Punkte einer Geraden ausserhalb V auf den
 * k sichtbaren Geraden und den j Zusatzgeraden (k + j = q + 1).
 * Gezaehlt werden alle Transversalen der k sichtbaren Geraden ohne drei kollineare Punkte, die auf den
 * sichtbaren Geraden 0 und 1 je das Symbol 0 tragen (in PG(2,q) sind alle Punktpaare unter den Elationen
 * mit Zentrum V gleichwertig).
 * Je Bogen: die groesste Zahl von Punkten auf Zusatzgeraden, um die er sich als Bogen erweitern laesst
 * (j - 1: er liegt mit V in einem Oval, dessen Tangente in V eine Zusatzgerade ist).
 * Ausgabe: "BOEGEN n KNOTEN m ERW h_0 .. h_{j-1}", mit Argument "liste" zusaetzlich jede Transversale als Zeile "B ...".
 * Nur C-Standardbibliothek, deterministisch. q <= 64.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;

static int q, k, j, Q, sp;
static int *w;            /* Q x sp */
static int *ger;          /* ger[((c*q+s)*sp + d)*q + t]: Gerade durch (c,s),(d,t), c != d */
static int wahl[80], gew[80];
static u64 frei[80][80];  /* frei[tiefe][spalte] */
static unsigned long long knoten, boegen, hist[80];
static int liste;

static int erweitern(int tiefe, int ab) {
    /* groesste Zahl weiterer Punkte auf den Zusatzgeraden ab..sp-1 (jede hoechstens einmal) */
    int best = 0;
    for (int c = ab; c < sp; c++) {
        u64 m = frei[tiefe][c];
        while (m) {
            int s = __builtin_ctzll(m); m &= m - 1;
            /* Punkt (c,s) waehlen */
            memcpy(frei[tiefe + 1], frei[tiefe], sizeof(u64) * sp);
            for (int d = 0; d < sp; d++) if (gew[d]) {
                int g = ger[((c * q + s) * sp + d) * q + wahl[d]];
                for (int e = 0; e < sp; e++) if (!gew[e] && e != c) frei[tiefe + 1][e] &= ~(1ULL << w[g * sp + e]);
            }
            gew[c] = 1; wahl[c] = s;
            int r = 1 + erweitern(tiefe + 1, c + 1);
            gew[c] = 0;
            if (r > best) best = r;
            if (best == sp - c) return best;
        }
    }
    return best;
}

static void suche(int tiefe, int rest) {
    knoten++;
    if (rest == 0) {
        boegen++;
        hist[erweitern(tiefe, k)]++;
        if (liste) { printf("B"); for (int c = 0; c < k; c++) printf(" %d", wahl[c]); printf("\n"); }
        return;
    }
    int c = -1, kl = 99;
    for (int d = 0; d < k; d++) if (!gew[d]) {
        int a = __builtin_popcountll(frei[tiefe][d]);
        if (a == 0) return;
        if (a < kl) { kl = a; c = d; }
    }
    u64 m = frei[tiefe][c];
    while (m) {
        int s = __builtin_ctzll(m); m &= m - 1;
        memcpy(frei[tiefe + 1], frei[tiefe], sizeof(u64) * sp);
        for (int d = 0; d < sp; d++) if (gew[d]) {
            int g = ger[((c * q + s) * sp + d) * q + wahl[d]];
            for (int e = 0; e < sp; e++) if (!gew[e] && e != c) frei[tiefe + 1][e] &= ~(1ULL << w[g * sp + e]);
        }
        gew[c] = 1; wahl[c] = s;
        suche(tiefe + 1, rest - 1);
        gew[c] = 0;
    }
}

int main(int argc, char **argv) {
    liste = argc > 1 && !strcmp(argv[1], "liste");
    if (scanf("%d %d %d", &q, &k, &j) != 3 || q > 64 || k + j != q + 1) return 2;
    Q = q * q; sp = k + j;
    w = malloc(sizeof(int) * Q * sp);
    ger = malloc(sizeof(int) * (size_t)sp * q * sp * q);
    for (size_t i = 0; i < (size_t)sp * q * sp * q; i++) ger[i] = -1;
    for (int i = 0; i < Q * sp; i++) if (scanf("%d", &w[i]) != 1) return 2;
    for (int g = 0; g < Q; g++) for (int c = 0; c < sp; c++) for (int d = 0; d < sp; d++) if (c != d) {
        int *p = &ger[((c * q + w[g * sp + c]) * sp + d) * q + w[g * sp + d]];
        if (*p != -1) { printf("FEHLER: zwei Geraden durch ein Punktpaar\n"); return 1; }
        *p = g;
    }
    for (size_t i = 0; i < (size_t)sp * q * sp * q; i++) {
        size_t a = i / q / sp, d = (i / q) % sp;
        if (a / q != d && ger[i] == -1) { printf("FEHLER: Punktpaar ohne Gerade\n"); return 1; }
    }
    u64 alle = q == 64 ? ~0ULL : (1ULL << q) - 1;
    for (int c = 0; c < sp; c++) frei[0][c] = alle;
    /* festes Paar: (0,0) und (1,0) */
    gew[0] = 1; wahl[0] = 0; gew[1] = 1; wahl[1] = 0;
    int g = ger[((0 * q + 0) * sp + 1) * q + 0];
    for (int e = 2; e < sp; e++) frei[0][e] &= ~(1ULL << w[g * sp + e]);
    suche(0, k - 2);
    printf("BOEGEN %llu KNOTEN %llu ERW", boegen, knoten);
    for (int i = 0; i < j; i++) printf(" %llu", hist[i]);
    printf("\n");
    return 0;
}
