/* lagenboegen.c -- Boegen der Form einer Lage (STAERKE5-LOKALFORM, eigenes Programm).
 *
 * Ebene: Datei "n k", dann n Zeilen mit je k = q+1 Punktnummern (Format von staerke5_ohne_e/ebenen.py).
 * Lage: Punkt V und zwei Geraden A, B durch V (Geradennummern = Zeilennummern der Datei).  Die
 * uebrigen q-1 Geraden durch V sind sichtbar, in aufsteigender Nummer g = 0..q-2; auf jeder
 * sichtbaren Geraden haben die q Punkte ungleich V die Positionen 0..q-1 (aufsteigende Punktnummer).
 * Bogen der Form: je ein Punkt ungleich V auf jeder sichtbaren Geraden, keine drei kollinear.
 * Ein Bogen wird als Wort w[0..q-2] (Position je sichtbarer Geraden) ausgegeben.
 *
 * Aufrufe:
 *   lagenboegen EBENE V A B alle          alle Boegen der Form, je Zeile "W w0 w1 ...", am Ende
 *                                         "SUMME <Anzahl> <Suchknoten>"
 *   lagenboegen EBENE V A B paar g1 i1 g2 i2   nur Boegen durch die Punkte (g1,i1), (g2,i2)
 *   lagenboegen EBENE V A B schaetz g1 i1 g2 i2 PROBEN SAAT
 *                                         Knuth-Schaetzer fuer die Zahl der Suchknoten durch ein Paar
 *                                         (zufaellige Abstiege, Mittel der Produkte der Verzweigungen)
 *   lagenboegen EBENE V A B invariant PERM
 *                                         alle Boegen der Form, die unter der Punktpermutation PERM
 *                                         (Datei: n Zahlen, Bild jedes Punkts; eine Kollineation, die V
 *                                         und die sichtbaren Geraden als Menge festhaelt) als Menge fest
 *                                         bleiben.  Gewaehlt wird je Schritt die ganze Bahn eines Punkts.
 *                                         Optional "invariant PERM t T": nur die Wurzelzweige mit
 *                                         Nummer = t mod T (Aufteilung auf T Prozesse; Summe der Teile).
 *   lagenboegen EBENE V A B schaetzinv PERM PROBEN SAAT   Knuth-Schaetzer fuer diese Suche
 *
 * Verfahren: Tiefensuche mit Bitmasken (q <= 128) der noch erlaubten Positionen je offener
 * sichtbarer Geraden; nach jeder Wahl werden die Schnitte der Verbindungsgeraden zu allen
 * gewaehlten Punkten gestrichen; verzweigt wird an der Geraden mit den wenigsten erlaubten
 * Punkten.  Nur C-Standardbibliothek, deterministisch (Schaetzer: eigener Zufallsgenerator).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define QM 128
typedef struct { uint64_t w[2]; } maske;

static int n, k, q, ng;
static int32_t *lin;                 /* lin[(long)p*n+r]: Gerade durch p und r */
static int **pkt;
static int V, A, B;
static int sg[QM];                   /* Nummern der sichtbaren Geraden */
static int gp[QM][QM];               /* Punkt an Position i der sichtbaren Geraden g */
static int16_t *schnitt;             /* schnitt[L*ng+g]: Position von L geschnitten mit g, -1 */
static int wahl[QM];
static int *gen_von, *pos_von;       /* sichtbare Gerade und Position eines Punkts, -1 */
static int *perm;                    /* Modus invariant */
static int teil = 0, teile = 1;      /* Modus invariant: nur Wurzelzweige mit Nummer = teil mod teile */
static unsigned long long knoten, anzahl;
static int ausgabe = 1;

static void halt(const char *m) { fprintf(stderr, "FEHLER: %s\n", m); exit(2); }

static int zahl(const maske *m) { return __builtin_popcountll(m->w[0]) + __builtin_popcountll(m->w[1]); }
static void loesche(maske *m, int i) { m->w[i >> 6] &= ~(1ULL << (i & 63)); }

static void lies(const char *datei) {
    FILE *f = fopen(datei, "r");
    if (!f) halt("Datei");
    if (fscanf(f, "%d %d", &n, &k) != 2) halt("Kopf");
    q = k - 1;
    if (n != q * q + q + 1 || q > QM) halt("Groesse");
    pkt = malloc(sizeof(int *) * n);
    lin = malloc(sizeof(int32_t) * (size_t)n * n);
    for (size_t i = 0; i < (size_t)n * n; i++) lin[i] = -1;
    for (int L = 0; L < n; L++) {
        pkt[L] = malloc(sizeof(int) * k);
        for (int i = 0; i < k; i++) {
            if (fscanf(f, "%d", &pkt[L][i]) != 1) halt("Gerade");
            if (pkt[L][i] < 0 || pkt[L][i] >= n) halt("Punktnummer");
        }
        for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) if (i != j) {
            size_t z = (size_t)pkt[L][i] * n + pkt[L][j];
            if (lin[z] >= 0) halt("zwei Geraden durch ein Punktpaar");
            lin[z] = L;
        }
    }
    fclose(f);
    for (int p = 0; p < n; p++) for (int r = 0; r < n; r++)
        if (p != r && lin[(size_t)p * n + r] < 0) halt("Punktpaar ohne Gerade");
}

static int auf(int L, int p) { for (int i = 0; i < k; i++) if (pkt[L][i] == p) return 1; return 0; }

static void lage(void) {
    if (V < 0 || V >= n || A < 0 || A >= n || B < 0 || B >= n || A == B) halt("Lage");
    if (!auf(A, V) || !auf(B, V)) halt("Zusatzgerade nicht durch V");
    ng = 0;
    for (int L = 0; L < n; L++) if (L != A && L != B && auf(L, V)) {
        int c = 0;
        int tmp[QM + 1];
        for (int i = 0; i < k; i++) if (pkt[L][i] != V) tmp[c++] = pkt[L][i];
        /* aufsteigend */
        for (int i = 1; i < c; i++) for (int j = i; j > 0 && tmp[j - 1] > tmp[j]; j--) { int t = tmp[j]; tmp[j] = tmp[j - 1]; tmp[j - 1] = t; }
        for (int i = 0; i < c; i++) gp[ng][i] = tmp[i];
        sg[ng++] = L;
    }
    if (ng != q - 1) halt("Zahl der sichtbaren Geraden");
    gen_von = malloc(sizeof(int) * n); pos_von = malloc(sizeof(int) * n);
    for (int p = 0; p < n; p++) gen_von[p] = pos_von[p] = -1;
    for (int g = 0; g < ng; g++) for (int i = 0; i < q; i++) { gen_von[gp[g][i]] = g; pos_von[gp[g][i]] = i; }
    schnitt = malloc(sizeof(int16_t) * (size_t)n * ng);
    for (size_t i = 0; i < (size_t)n * ng; i++) schnitt[i] = -1;
    for (int g = 0; g < ng; g++) for (int i = 0; i < q; i++) {
        int p = gp[g][i];
        for (int L = 0; L < n; L++) if (L != sg[g] && auf(L, p)) schnitt[(size_t)L * ng + g] = (int16_t)i;
    }
}

/* streicht auf allen offenen Geraden (ausser 'ohne') die Punkte der Geraden durch p und alle gewaehlten */
static int streiche(maske *d, int p, int ohne) {
    for (int h = 0; h < ng; h++) if (wahl[h] >= 0) {
        const int16_t *s = schnitt + (size_t)lin[(size_t)p * n + gp[h][wahl[h]]] * ng;
        for (int g = 0; g < ng; g++) if (wahl[g] < 0 && g != ohne && s[g] >= 0) {
            loesche(&d[g], s[g]);
            if (!zahl(&d[g])) return 0;
        }
    }
    return 1;
}

static void such(maske *d, int tiefe) {
    knoten++;
    if (tiefe == ng) {
        anzahl++;
        if (ausgabe) { printf("W"); for (int g = 0; g < ng; g++) printf(" %d", wahl[g]); printf("\n"); }
        return;
    }
    int best = -1, bc = QM + 1;
    for (int g = 0; g < ng; g++) if (wahl[g] < 0) { int c = zahl(&d[g]); if (c < bc) { bc = c; best = g; } }
    for (int i = 0; i < q; i++) if (d[best].w[i >> 6] >> (i & 63) & 1) {
        maske neu[QM];
        memcpy(neu, d, sizeof(maske) * ng);
        if (!streiche(neu, gp[best][i], best)) continue;
        wahl[best] = i;
        such(neu, tiefe + 1);
        wahl[best] = -1;
    }
}

static uint64_t zst = 88172645463325252ULL;
static uint64_t zufall(void) { zst ^= zst << 13; zst ^= zst >> 7; zst ^= zst << 17; return zst; }

/* ein zufaelliger Abstieg; liefert Produkt der Verzweigungsgrade (Knuth) */
static double abstieg(maske *d0, int tiefe0, int *blatt) {
    maske d[QM];
    memcpy(d, d0, sizeof(maske) * ng);
    double prod = 1, summe = 1;
    int tiefe = tiefe0;
    *blatt = 0;
    int gewaehlt[QM], ng_w = 0;
    while (tiefe < ng) {
        int best = -1, bc = QM + 1;
        for (int g = 0; g < ng; g++) if (wahl[g] < 0) { int c = zahl(&d[g]); if (c < bc) { bc = c; best = g; } }
        /* Kinder = erlaubte Positionen, deren Streichung keine Gerade leert */
        int kind[QM], nk = 0;
        for (int i = 0; i < q; i++) if (d[best].w[i >> 6] >> (i & 63) & 1) {
            maske t[QM];
            memcpy(t, d, sizeof(maske) * ng);
            if (streiche(t, gp[best][i], best)) kind[nk++] = i;
        }
        if (!nk) break;
        prod *= nk;
        summe += prod;
        int i = kind[zufall() % nk];
        streiche(d, gp[best][i], best);
        wahl[best] = i;
        gewaehlt[ng_w++] = best;
        tiefe++;
    }
    if (tiefe == ng) *blatt = 1;
    for (int j = 0; j < ng_w; j++) wahl[gewaehlt[j]] = -1;
    return summe;
}


/* Modus invariant: setzt die ganze Bahn von p; gesetzte Geraden in st[*ns]; 0 bei Widerspruch */
static int bahn_setzen(maske *d, int p, int *st, int *ns) {
    int x = p, schritte = 0;
    do {
        int g = gen_von[x];
        if (g < 0) return 0;
        if (wahl[g] >= 0) { if (gp[g][wahl[g]] != x) return 0; }
        else {
            int i = pos_von[x];
            if (!(d[g].w[i >> 6] >> (i & 63) & 1)) return 0;
            if (!streiche(d, x, g)) return 0;
            wahl[g] = i;
            st[(*ns)++] = g;
        }
        x = perm[x];
        if (++schritte > n) halt("Bahn");
    } while (x != p);
    return 1;
}

static void such_inv(maske *d, int tiefe) {
    knoten++;
    if (tiefe == ng) {
        anzahl++;
        if (ausgabe) { printf("W"); for (int g = 0; g < ng; g++) printf(" %d", wahl[g]); printf("\n"); }
        return;
    }
    int best = -1, bc = QM + 1, zweig = 0;
    for (int g = 0; g < ng; g++) if (wahl[g] < 0) { int c = zahl(&d[g]); if (c < bc) { bc = c; best = g; } }
    for (int i = 0; i < q; i++) if (d[best].w[i >> 6] >> (i & 63) & 1) {
        if (tiefe == 0 && zweig++ % teile != teil) continue;
        maske neu[QM];
        int st[QM], ns = 0;
        memcpy(neu, d, sizeof(maske) * ng);
        if (bahn_setzen(neu, gp[best][i], st, &ns)) such_inv(neu, tiefe + ns);
        for (int j = 0; j < ns; j++) wahl[st[j]] = -1;
    }
}

static double abstieg_inv(maske *d0, int *blatt) {
    maske d[QM];
    memcpy(d, d0, sizeof(maske) * ng);
    double prod = 1, summe = 1;
    int tiefe = 0, alle[QM], na = 0;
    *blatt = 0;
    while (tiefe < ng) {
        int best = -1, bc = QM + 1;
        for (int g = 0; g < ng; g++) if (wahl[g] < 0) { int c = zahl(&d[g]); if (c < bc) { bc = c; best = g; } }
        int kind[QM], nk = 0;
        for (int i = 0; i < q; i++) if (d[best].w[i >> 6] >> (i & 63) & 1) {
            maske t[QM];
            int st[QM], ns = 0;
            memcpy(t, d, sizeof(maske) * ng);
            if (bahn_setzen(t, gp[best][i], st, &ns)) kind[nk++] = i;
            for (int j = 0; j < ns; j++) wahl[st[j]] = -1;
        }
        if (!nk) break;
        prod *= nk;
        summe += prod;
        int st[QM], ns = 0;
        bahn_setzen(d, gp[best][kind[zufall() % nk]], st, &ns);
        for (int j = 0; j < ns; j++) alle[na++] = st[j];
        tiefe += ns;
    }
    if (tiefe == ng) *blatt = 1;
    for (int j = 0; j < na; j++) wahl[alle[j]] = -1;
    return summe;
}

static void lies_perm(const char *datei) {
    FILE *f = fopen(datei, "r");
    if (!f) halt("Permutationsdatei");
    perm = malloc(sizeof(int) * n);
    char *gesehen = calloc(n, 1);
    for (int p = 0; p < n; p++) {
        if (fscanf(f, "%d", &perm[p]) != 1 || perm[p] < 0 || perm[p] >= n || gesehen[perm[p]]) halt("Permutation");
        gesehen[perm[p]] = 1;
    }
    fclose(f);
    free(gesehen);
    /* Kollineation: jede Gerade geht auf eine Gerade (Bild zweier Punkte bestimmt die Bildgerade) */
    for (int L = 0; L < n; L++) {
        int M = lin[(size_t)perm[pkt[L][0]] * n + perm[pkt[L][1]]];
        for (int i = 2; i < k; i++) if (!auf(M, perm[pkt[L][i]])) halt("PERM ist keine Kollineation");
    }
    if (perm[V] != V) halt("PERM bewegt V");
    for (int g = 0; g < ng; g++) if (gen_von[perm[gp[g][0]]] < 0) halt("PERM bewegt eine sichtbare Gerade aus der Lage");
}

int main(int argc, char **argv) {
    if (argc < 6) halt("Aufruf: lagenboegen EBENE V A B alle|paar|schaetz|invariant|schaetzinv ...");
    lies(argv[1]);
    V = atoi(argv[2]); A = atoi(argv[3]); B = atoi(argv[4]);
    lage();
    maske d[QM];
    for (int g = 0; g < ng; g++) {
        d[g].w[0] = d[g].w[1] = 0;
        for (int i = 0; i < q; i++) d[g].w[i >> 6] |= 1ULL << (i & 63);
        wahl[g] = -1;
    }
    int tiefe = 0;
    if (!strcmp(argv[5], "invariant") || !strcmp(argv[5], "schaetzinv")) {
        if (argc < 7) halt("PERM fehlt");
        lies_perm(argv[6]);
        if (!strcmp(argv[5], "invariant")) {
            if (argc >= 9) { teil = atoi(argv[7]); teile = atoi(argv[8]); if (teile < 1 || teil < 0 || teil >= teile) halt("Teil"); }
            such_inv(d, 0);
            printf("SUMME %llu %llu\n", anzahl, knoten);
            return 0;
        }
        if (argc < 9) halt("Proben, Saat");
        long proben = atol(argv[7]);
        zst ^= (uint64_t)atoll(argv[8]) * 0x9E3779B97F4A7C15ULL;
        double s = 0, s2 = 0;
        long blaetter = 0;
        for (long r = 0; r < proben; r++) { int b; double x = abstieg_inv(d, &b); s += x; s2 += x * x; blaetter += b; }
        double m = s / proben, sd = (s2 / proben - m * m);
        printf("SCHAETZUNG knoten %.4g streuung %.4g proben %ld abstiege_bis_blatt %ld\n", m, sd > 0 ? __builtin_sqrt(sd / proben) : 0.0, proben, blaetter);
        return 0;
    }
    if (strcmp(argv[5], "alle")) {
        if (argc < 10) halt("Paar fehlt");
        int g1 = atoi(argv[6]), i1 = atoi(argv[7]), g2 = atoi(argv[8]), i2 = atoi(argv[9]);
        if (g1 == g2 || g1 < 0 || g2 < 0 || g1 >= ng || g2 >= ng || i1 < 0 || i2 < 0 || i1 >= q || i2 >= q) halt("Paar");
        wahl[g1] = i1;                   /* erster Punkt: noch keine Verbindungsgerade */
        if (!streiche(d, gp[g2][i2], g2)) { printf("SUMME 0 1\n"); return 0; }
        wahl[g2] = i2;
        tiefe = 2;
    }
    if (!strcmp(argv[5], "schaetz")) {
        if (argc < 12) halt("Proben, Saat");
        long proben = atol(argv[10]);
        zst ^= (uint64_t)atoll(argv[11]) * 0x9E3779B97F4A7C15ULL;
        double s = 0, s2 = 0;
        long blaetter = 0;
        for (long r = 0; r < proben; r++) {
            int b;
            double x = abstieg(d, tiefe, &b);
            s += x; s2 += x * x; blaetter += b;
        }
        double m = s / proben, sd = (s2 / proben - m * m);
        printf("SCHAETZUNG knoten %.4g streuung %.4g proben %ld abstiege_bis_blatt %ld\n", m, sd > 0 ? __builtin_sqrt(sd / proben) : 0.0, proben, blaetter);
        return 0;
    }
    if (strcmp(argv[5], "alle") && strcmp(argv[5], "paar")) halt("Modus");
    such(d, tiefe);
    printf("SUMME %llu %llu\n", anzahl, knoten);
    return 0;
}
