/* klasse.c -- Boegen der Form aus einer Ansatzklasse in einer Ebene Pi(f) (STAERKE5-LOKALFORM).
 *
 * Ebene Pi(f) einer planaren Funktion f auf GF(q): Geraden y = f(x - a) + b, x = c, Ferngerade.
 * Lage ((unendlich), {Ferngerade, [x = 0]}): sichtbar sind die Geraden x = c, c != 0.  Ein Bogen der
 * Form ist der Graph einer Funktion g auf GF(q) \ {0}, der jede Gerade y = f(x - a) + b in hoechstens
 * zwei Punkten trifft, d.h. x -> g(x) - f(x - a) nimmt fuer jedes a jeden Wert hoechstens zweimal an.
 *
 * Ansatzklasse K:  g(x) = k * f(x - a) + l * x^e + b   (k, l, a, b in GF(q), 1 <= e <= q - 1).
 * In PG(2,q) = Pi(x^2) enthaelt K alle 2 q^2 (q - 1) Boegen der Form (zwei Familien: k f(x - a) + b
 * mit k != 0, 1 und l x + b; f(x - a) + l / x + b).  K ist abgeschlossen unter den bekannten
 * Kollineationen der Lage in Pi(x^14): (x, y) -> (x, y + t), (x, y) -> (u x, u^14 y), Frobenius.
 * Da (x, y) -> (x, y + t) die Lage festhaelt, wird nur b = 0 geprueft, das Wort auf g(1) = 0
 * normiert und dann b frei gesetzt.
 *
 * Eingabe (Datei): q, dann die Tabellen plus[q][q], mal[q][q], f[q] (Zahlen 0..q-1).
 * Ausgabe: je verschiedenem Bogen der Form eine Zeile "W g(1) g(2) ... g(q-1)" (Wort in der
 * Positionsordnung von lagenboegen.c fuer die Ebenen aus ebenen_lf.py: Gerade x = c ist die
 * sichtbare Gerade c - 1, Position = y), danach "PARAM k l e a" als Herkunft (erste gefundene
 * Darstellung), am Ende "KLASSE <Bogenanzahl> <gepruefte Funktionen>".
 * Nur C-Standardbibliothek, deterministisch.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define QM 128
static int q;
static int plus[QM][QM], mal[QM][QM], fx[QM], minus_[QM], potenz[QM][QM];

static void halt(const char *m) { fprintf(stderr, "FEHLER: %s\n", m); exit(2); }

/* Hashmenge der Woerter (b = 0) */
typedef struct { uint8_t w[QM]; } wort;
static wort *tab;
static char *belegt;
static size_t kap = 1 << 22, anz = 0;

static uint64_t hashw(const uint8_t *w) {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < q - 1; i++) { h ^= w[i]; h *= 1099511628211ULL; }
    return h;
}
static int einfuegen(const uint8_t *w) {
    size_t i = hashw(w) & (kap - 1);
    while (belegt[i]) {
        if (!memcmp(tab[i].w, w, q - 1)) return 0;
        i = (i + 1) & (kap - 1);
    }
    belegt[i] = 1;
    memcpy(tab[i].w, w, q - 1);
    anz++;
    if (anz * 2 > kap) halt("Hashtabelle voll");
    return 1;
}

static int istbogen(const uint8_t *g) {      /* g[x] fuer x = 1..q-1 */
    uint8_t zahl[QM];
    for (int a = 0; a < q; a++) {
        memset(zahl, 0, q);
        for (int x = 1; x < q; x++) {
            int v = plus[g[x]][minus_[fx[plus[x][minus_[a]]]]];
            if (++zahl[v] > 2) return 0;
        }
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 2) halt("Aufruf: klasse TABELLEN");
    FILE *f = fopen(argv[1], "r");
    if (!f) halt("Datei");
    if (fscanf(f, "%d", &q) != 1 || q < 3 || q > QM) halt("q");
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (fscanf(f, "%d", &plus[i][j]) != 1) halt("plus");
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) if (fscanf(f, "%d", &mal[i][j]) != 1) halt("mal");
    for (int i = 0; i < q; i++) if (fscanf(f, "%d", &fx[i]) != 1) halt("f");
    fclose(f);
    for (int i = 0; i < q; i++) { minus_[i] = -1; for (int j = 0; j < q; j++) if (plus[i][j] == 0) minus_[i] = j; }
    for (int x = 0; x < q; x++) { potenz[x][0] = 1; for (int e = 1; e < q; e++) potenz[x][e] = mal[potenz[x][e - 1]][x]; }
    tab = malloc(sizeof(wort) * kap);
    belegt = calloc(kap, 1);
    unsigned long long geprueft = 0;
    uint8_t g[QM];
    for (int k = 0; k < q; k++) for (int l = 0; l < q; l++) for (int e = 1; e < q; e++) for (int a = 0; a < q; a++) {
        if (l == 0 && e > 1) continue;            /* l = 0: e bedeutungslos */
        if (k == 0 && a > 0) continue;            /* k = 0: a bedeutungslos */
        geprueft++;
        g[0] = 0;
        for (int x = 1; x < q; x++) g[x] = (uint8_t)plus[mal[k][fx[plus[x][minus_[a]]]]][mal[l][potenz[x][e]]];
        if (!istbogen(g)) continue;
        int b0 = minus_[g[1]];                    /* Normalform: g(1) = 0 */
        for (int x = 1; x < q; x++) g[x] = (uint8_t)plus[g[x]][b0];
        if (einfuegen(g + 1)) printf("PARAM %d %d %d %d\n", k, l, e, a);
    }
    /* Ausgabe aller Woerter mit b frei */
    unsigned long long boegen = 0;
    for (size_t i = 0; i < kap; i++) if (belegt[i]) {
        for (int b = 0; b < q; b++) {
            printf("W");
            for (int x = 0; x < q - 1; x++) printf(" %d", plus[tab[i].w[x]][b]);
            printf("\n");
            boegen++;
        }
    }
    printf("KLASSE %llu %llu\n", boegen, geprueft);
    return 0;
}
