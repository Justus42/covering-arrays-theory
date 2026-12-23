/* paarboegen.c -- alle Boegen der Form durch ein Punktpaar (STAERKE5-SCHICHT).
 *
 * Ebene: Datei "n k", dann n Geraden zu je k = q+1 Punktnummern (wie staerke5_ohne_e/ebenen.py).
 * Lage: Punkt V, zwei Geraden A, B durch V.  Die uebrigen q-1 Geraden durch V heissen sichtbar.
 * Bogen der Form: je ein Punkt ungleich V auf jeder sichtbaren Geraden, keine drei kollinear.
 *
 * Eingabe (stdin), je Zeile eine Aufgabe:
 *   "P V A B p1 p2"   alle Boegen der Form durch die sichtbaren Punkte p1, p2 (verschiedene
 *                     sichtbare Geraden)
 *   "L V A B"         alle Boegen der Form der Lage
 * Ausgabe je Aufgabe: Zeile "R <Aufgabe> | <Anzahl> | <Suchknoten>".  Mit Argument "-b" davor je
 * Bogen eine Zeile "B <Punkt je sichtbarer Geraden, in der Reihenfolge der Geradennummern>".
 *
 * Verfahren: Tiefensuche, je sichtbarer Geraden eine Bitmaske der noch erlaubten Punkte; nach
 * jeder Wahl werden auf allen offenen Geraden die Schnittpunkte mit den Verbindungsgeraden zu
 * den schon gewaehlten Punkten gestrichen; als naechste Gerade die mit den wenigsten erlaubten
 * Punkten.  Nur C-Standardbibliothek, deterministisch.  Eigenes Programm, nicht aus boegen.c
 * (staerke5_ohne_e) oder arcs.c (staerke5_hall25) abgeleitet.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define QMAX 64
static int n, k, q, ng;
static int32_t *lin;                 /* lin[p*n+r] = Gerade durch p, r (p != r) */
static int **gpkt;
static int V, A, B;
static int sicht[QMAX];
static int gp[QMAX][QMAX];           /* gp[g][i] = i-ter Punkt (ungleich V) der sichtbaren Geraden g */
static int gen_von[QMAX * QMAX + QMAX + 1], pos_von[QMAX * QMAX + QMAX + 1];
static int8_t *tr;                   /* tr[L*ng+g] = Position des Schnitts von L mit sichtbarer Geraden g, -1 */
static int zeige = 0;
static unsigned long long knoten, anzahl;
static int wahl[QMAX];               /* gewaehlter Punkt je sichtbarer Geraden, -1 offen */

static void halt(const char *m) { fprintf(stderr, "FEHLER: %s\n", m); exit(2); }

static void lies(const char *datei) {
    FILE *f = fopen(datei, "r");
    if (!f) halt("Datei");
    if (fscanf(f, "%d %d", &n, &k) != 2) halt("Kopf");
    q = k - 1;
    if (n != q * q + q + 1 || q >= QMAX) halt("Groesse");
    gpkt = malloc(sizeof(int *) * n);
    lin = malloc(sizeof(int32_t) * (size_t)n * n);
    for (long i = 0; i < (long)n * n; i++) lin[i] = -1;
    for (int L = 0; L < n; L++) {
        gpkt[L] = malloc(sizeof(int) * k);
        for (int i = 0; i < k; i++) if (fscanf(f, "%d", &gpkt[L][i]) != 1) halt("Gerade");
        for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) if (i != j) {
            long z = (long)gpkt[L][i] * n + gpkt[L][j];
            if (gpkt[L][i] < 0 || gpkt[L][i] >= n) halt("Punktnummer");
            if (lin[z] != -1) halt("zwei Geraden durch ein Punktpaar");
            lin[z] = L;
        }
    }
    fclose(f);
    for (int p = 0; p < n; p++) for (int r = 0; r < n; r++) if (p != r && lin[(long)p * n + r] < 0) halt("Paar ohne Gerade");
}

static void lage(void) {
    int istA = 0, istB = 0;
    ng = 0;
    for (int p = 0; p < n; p++) gen_von[p] = -1;
    for (int L = 0; L < n; L++) {
        int durch = 0;
        for (int i = 0; i < k; i++) if (gpkt[L][i] == V) durch = 1;
        if (!durch) continue;
        if (L == A) { istA = 1; continue; }
        if (L == B) { istB = 1; continue; }
        int c = 0;
        for (int i = 0; i < k; i++) if (gpkt[L][i] != V) {
            gp[ng][c] = gpkt[L][i]; gen_von[gpkt[L][i]] = ng; pos_von[gpkt[L][i]] = c; c++;
        }
        sicht[ng++] = L;
    }
    if (!istA || !istB || A == B || ng != q - 1) halt("Lage");
    free(tr);
    tr = malloc((size_t)n * ng);
    memset(tr, -1, (size_t)n * ng);
    for (int L = 0; L < n; L++) for (int i = 0; i < k; i++) {
        int p = gpkt[L][i];
        if (p != V && gen_von[p] >= 0) tr[(long)L * ng + gen_von[p]] = (int8_t)pos_von[p];
    }
}

static void such(uint64_t *dom, int tiefe) {
    knoten++;
    if (tiefe == ng) {
        anzahl++;
        if (zeige) { printf("B"); for (int g = 0; g < ng; g++) printf(" %d", wahl[g]); printf("\n"); }
        return;
    }
    int best = -1, bc = 1000;
    for (int g = 0; g < ng; g++) if (wahl[g] < 0) {
        int c = __builtin_popcountll(dom[g]);
        if (c == 0) return;
        if (c < bc) { bc = c; best = g; }
    }
    uint64_t m = dom[best];
    while (m) {
        int i = __builtin_ctzll(m); m &= m - 1;
        int p = gp[best][i];
        uint64_t neu[QMAX];
        int ok = 1;
        memcpy(neu, dom, sizeof(uint64_t) * ng);
        for (int h = 0; h < ng && ok; h++) if (wahl[h] >= 0) {
            const int8_t *t = tr + (long)lin[(long)p * n + wahl[h]] * ng;
            for (int g = 0; g < ng; g++) if (wahl[g] < 0 && g != best) {
                neu[g] &= ~(1ULL << t[g]);
                if (!neu[g]) { ok = 0; break; }
            }
        }
        if (!ok) continue;
        wahl[best] = p;
        such(neu, tiefe + 1);
        wahl[best] = -1;
    }
}

int main(int argc, char **argv) {
    const char *datei = NULL;
    char zeile[256];
    for (int i = 1; i < argc; i++) { if (!strcmp(argv[i], "-b")) zeige = 1; else datei = argv[i]; }
    if (!datei) halt("Aufruf: paarboegen [-b] EBENE < Aufgaben");
    lies(datei);
    while (fgets(zeile, sizeof zeile, stdin)) {
        int p1 = -1, p2 = -1;
        char art;
        int z = sscanf(zeile, " %c %d %d %d %d %d", &art, &V, &A, &B, &p1, &p2);
        if (z < 4) continue;
        if (art == 'P' && z != 6) halt("Aufgabe P");
        lage();
        uint64_t dom[QMAX];
        for (int g = 0; g < ng; g++) { dom[g] = (q == 64) ? ~0ULL : ((1ULL << q) - 1); wahl[g] = -1; }
        knoten = anzahl = 0;
        int tiefe = 0;
        if (art == 'P') {
            if (p1 == V || p2 == V || p1 < 0 || p2 < 0 || p1 >= n || p2 >= n) halt("Punkt");
            int g1 = gen_von[p1], g2 = gen_von[p2];
            if (g1 < 0 || g2 < 0 || g1 == g2) halt("Paar nicht auf zwei sichtbaren Geraden");
            wahl[g1] = p1; wahl[g2] = p2;
            const int8_t *t = tr + (long)lin[(long)p1 * n + p2] * ng;
            for (int g = 0; g < ng; g++) if (wahl[g] < 0) dom[g] &= ~(1ULL << t[g]);
            tiefe = 2;
        } else if (art != 'L') halt("Aufgabenart");
        such(dom, tiefe);
        zeile[strcspn(zeile, "\r\n")] = 0;
        printf("R %s | %llu | %llu\n", zeile, anzahl, knoten);
        fflush(stdout);
    }
    return 0;
}
