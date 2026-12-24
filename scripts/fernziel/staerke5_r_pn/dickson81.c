/* dickson81.c -- Boegen der Form am Translationspunkt der Dickson-Ebene der Ordnung 81 (STAERKE5-R-PN),
 * eingeschraenkt auf Boegen, die unter einer Kollineationsgruppe G der Lage festbleiben.
 *
 * Halbkoerper S = GF(9) x GF(9), (a,b) o (c,d) = (ac + j (bd)^3, ad + bc), j Nichtquadrat in GF(9)
 * (Dickson, kommutativ).  Ebene Pi(S): Punkte (x,y), (m), (oo); Geraden y = x o m + t, x = c, Ferngerade.
 * Lage: V = (oo) (Translationspunkt), a = [x = 0], b = Ferngerade; sichtbare Geraden x = c, c != 0.
 * Ein Bogen der Form ist eine Funktion f auf S \ {0} mit hoechstens zwei Punkten auf jeder Geraden
 * y = x o m + t.  Ergaenzbar ueber a: es gibt y0, so dass (0,y0) dazu passt; ueber b: es gibt (m0).
 * Am Translationspunkt ist die Elationsbahn jedes Bogens eine Schicht (Satz E, Nr. 368), und sie ist
 * genau dann regulaer, wenn der Bogen ergaenzbar ist (Satz 6 (a) in STAERKE5_SS_FABLE.md, Lemma 1).
 * Ein vollstaendiger Bogen gaebe also eine nicht regulaere Schicht.
 *
 * G wird aus Abbildungen (x,y) -> (A x, B y) mit additiven A, B erzeugt, die an allen 6561 Geraden als
 * Kollineationen geprueft werden:
 *   h_l : (x,y) -> (l x, l^2 y), l in GF(9) mit l^4 = 1   (skalar auf beiden Komponenten von x)
 *   phi : (x,y) -> (phi(x), phi(y)), phi(a,b) = (a^3, k b^3), falls ein Automorphismus von S
 * Aufruf: dickson81 [<sekunden> [<maske>]]   Zeitgrenze (Standard 3000 s; bei Abbruch steht "abgebrochen" in der
 *   Ausgabe); Maske: Bit g waehlt die Erzeugende g (0-2: h_l fuer l = -1, i, -i bzw. in Tabellenreihenfolge, 3-4: phi).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int fa[9][9], fm[9][9], fneg[9], ffrob[9];
static int S_add[81][81], S_neg[81], S_mul[81][81];
static long fehler = 0;
/* Normalform der Elationsbahn {f + x o m + t}: das Element mit g(1) = g(2) = 0 (x = 1, 2 als Indizes P(1,0), P(2,0)) */
#define MAXK 4096
static unsigned char kan[MAXK][81]; static int nkan = 0, kan_bek[MAXK];

static void gf9(void) {           /* GF(9) = GF(3)[i], i^2 = -1; Element a0 + 3 a1 */
    for (int x = 0; x < 9; x++) for (int y = 0; y < 9; y++) {
        int x0 = x % 3, x1 = x / 3, y0 = y % 3, y1 = y / 3;
        fa[x][y] = (x0 + y0) % 3 + 3 * ((x1 + y1) % 3);
        int r0 = (x0 * y0 - x1 * y1) % 3; if (r0 < 0) r0 += 3;
        int r1 = (x0 * y1 + x1 * y0) % 3;
        fm[x][y] = r0 + 3 * r1;
    }
    for (int x = 0; x < 9; x++) { fneg[x] = (3 - x % 3) % 3 + 3 * ((3 - x / 3) % 3); ffrob[x] = fm[fm[x][x]][x]; }
}
static int P(int a, int b) { return a + 9 * b; }

/* ---------------------------------------------------------------- Suche */
static int cnt[81][81], blk[81][81], f[81], done_[81];
static int stx[100000], sty[100000], sp = 0;
static int G_ngr, G_nb, (*G_grp)[2][81], *G_rep;
static long knoten = 0, boegen = 0, erg_a = 0, erg_b = 0, voll = 0;
static int abbruch = 0; static clock_t t0; static double grenze;
static int bekannt[8][81], nbek = 0, gefunden[8];

static int setze(int x, int y) {          /* Punkt (x,y) hinzufuegen; 0, falls eine Gerade dann 3 Punkte haette */
    int m;
    for (m = 0; m < 81; m++) { int t = S_add[y][S_neg[S_mul[x][m]]]; if (cnt[m][t] >= 2) break; }
    if (m < 81) return 0;
    for (m = 0; m < 81; m++) { int t = S_add[y][S_neg[S_mul[x][m]]];
        if (++cnt[m][t] == 2) for (int z = 0; z < 81; z++) blk[z][S_add[S_mul[z][m]][t]]++; }
    stx[sp] = x; sty[sp] = y; sp++; f[x] = y;
    return 1;
}
static void zurueck(int base) {
    while (sp > base) { sp--; int x = stx[sp], y = sty[sp];
        for (int m = 0; m < 81; m++) { int t = S_add[y][S_neg[S_mul[x][m]]];
            if (cnt[m][t]-- == 2) for (int z = 0; z < 81; z++) blk[z][S_add[S_mul[z][m]][t]]--; }
        f[x] = -1; }
}
static void normalform(const int *g, unsigned char *out) {
    int x1 = 1, x2 = 2, d = S_add[x1][S_neg[x2]], r = S_add[g[x1]][S_neg[g[x2]]], m = -1;
    for (int mm = 0; mm < 81; mm++) if (S_mul[d][mm] == r) { m = mm; break; }
    if (m < 0) { fehler++; m = 0; }
    int t = S_add[g[x1]][S_neg[S_mul[x1][m]]];
    out[0] = 0;
    for (int x = 1; x < 81; x++) out[x] = (unsigned char)S_add[g[x]][S_neg[S_add[S_mul[x][m]][t]]];
    if (out[x1] || out[x2]) fehler++;
}
static int kanon_eintragen(const int *g, int bek) {   /* gibt den Index der Bahn zurueck */
    unsigned char c[81]; normalform(g, c);
    for (int i = 0; i < nkan; i++) if (!memcmp(kan[i], c, 81)) { if (bek) kan_bek[i] = 1; return i; }
    if (nkan < MAXK) { memcpy(kan[nkan], c, 81); kan_bek[nkan] = bek; nkan++; } else fehler++;
    return nkan - 1;
}
static int frei(int u, int y) {
    for (int e = 0; e < G_ngr; e++) { int xx = G_grp[e][0][u], yy = G_grp[e][1][y]; if (blk[xx][yy]) return 0; if (f[xx] >= 0 && f[xx] != yy) return 0; }
    return 1;
}
static void such(int tiefe) {
    knoten++;
    if ((knoten & 0x3FFF) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > grenze) abbruch = 1;
    if (abbruch) return;
    if (tiefe == G_nb) {
        boegen++;
        int ca = 0, cb = 0;
        for (int y0 = 0; y0 < 81; y0++) { int ok = 1; for (int m = 0; m < 81; m++) if (cnt[m][y0] >= 2) { ok = 0; break; } ca += ok; }
        for (int m0 = 0; m0 < 81; m0++) { int ok = 1; for (int t = 0; t < 81; t++) if (cnt[m0][t] >= 2) { ok = 0; break; } cb += ok; }
        if (ca + cb > 1) fehler++;          /* Lemma 1 */
        /* direkte Nachpruefung des Bogens */
        for (int x1 = 1; x1 < 81; x1++) for (int x2 = x1 + 1; x2 < 81; x2++) {
            int m = -1; for (int mm = 0; mm < 81; mm++) if (S_mul[S_add[x1][S_neg[x2]]][mm] == S_add[f[x1]][S_neg[f[x2]]]) { m = mm; break; }
            int t = S_add[f[x1]][S_neg[S_mul[x1][m]]], c = 0;
            for (int x = 1; x < 81; x++) if (S_add[S_mul[x][m]][t] == f[x]) c++;
            if (c != 2) fehler++;
        }
        if (ca) erg_a++; else if (cb) erg_b++; else {
            voll++;
            if (voll <= 5) { printf("  vollstaendiger Bogen:"); for (int x = 1; x < 81; x++) printf(" %d", f[x]); printf("\n"); }
        }
        for (int e = 0; e < nbek; e++) { int same = 1; for (int x = 1; x < 81; x++) if (f[x] != bekannt[e][x]) same = 0; if (same) gefunden[e]++; }
        if (ca) kanon_eintragen(f, 0);
        return;
    }
    int best = -1, bc = 1000;
    for (int r = 0; r < G_nb; r++) if (!done_[r]) {
        int c = 0; for (int y = 0; y < 81; y++) c += frei(G_rep[r], y);
        if (c < bc) { bc = c; best = r; }
        if (c == 0) return;
    }
    done_[best] = 1;
    int u = G_rep[best];
    for (int y = 0; y < 81; y++) {
        if (!frei(u, y)) continue;
        int base = sp, ok = 1;
        for (int e = 0; e < G_ngr && ok; e++) {
            int xx = G_grp[e][0][u], yy = G_grp[e][1][y];
            if (f[xx] >= 0) { if (f[xx] != yy) ok = 0; continue; }
            if (!setze(xx, yy)) ok = 0;
        }
        if (ok) such(tiefe + 1);
        zurueck(base);
        if (abbruch) break;
    }
    done_[best] = 0;
}

int main(int argc, char **argv) {
    double limit = argc > 1 ? atof(argv[1]) : 3000.0;
    int maske = argc > 2 ? atoi(argv[2]) : 31;      /* Bit g: Erzeugende g benutzen */
    gf9();
    int sq[9] = {0}; for (int x = 1; x < 9; x++) sq[fm[x][x]] = 1;
    int j = 1; while (sq[j] || j == 0) j++;
    for (int u = 0; u < 81; u++) for (int v = 0; v < 81; v++) {
        int a = u % 9, b = u / 9, c = v % 9, d = v / 9;
        S_add[u][v] = P(fa[a][c], fa[b][d]);
        S_mul[u][v] = P(fa[fm[a][c]][fm[j][ffrob[fm[b][d]]]], fa[fm[a][d]][fm[b][c]]);
    }
    for (int u = 0; u < 81; u++) S_neg[u] = P(fneg[u % 9], fneg[u / 9]);
    /* Halbkoerper-Pruefung: zweiseitig distributiv, nullteilerfrei, kommutativ, nicht assoziativ */
    long nass = 0;
    (void)0;
    for (int x = 0; x < 81; x++) for (int y = 0; y < 81; y++) {
        if (S_mul[x][y] != S_mul[y][x]) fehler++;
        if (x && y && !S_mul[x][y]) fehler++;
        for (int z = 0; z < 81; z++) {
            if (S_mul[x][S_add[y][z]] != S_add[S_mul[x][y]][S_mul[x][z]]) fehler++;
            if (S_mul[S_mul[x][y]][z] != S_mul[x][S_mul[y][z]]) nass++;
        }
    }
    printf("Dickson-Halbkoerper der Ordnung 81 (j = %d): kommutativ, distributiv, nullteilerfrei; nicht assoziative Tripel %ld\n", j, nass);
    if (!nass) fehler++;
    /* Erzeuger von G */
    int gen[8][2][81]; int ng = 0;
    for (int l = 1; l < 9; l++) {
        int l4 = fm[fm[l][l]][fm[l][l]]; if (l4 != 1 || l == 1) continue;
        int l2 = fm[l][l];
        for (int u = 0; u < 81; u++) { gen[ng][0][u] = P(fm[l][u % 9], fm[l][u / 9]); gen[ng][1][u] = P(fm[l2][u % 9], fm[l2][u / 9]); }
        ng++;
    }
    int nphi = 0;
    for (int kk = 1; kk < 9; kk++) {       /* phi(a,b) = (a^3, k b^3) Automorphismus? */
        int phi[81], ok = 1;
        for (int u = 0; u < 81; u++) phi[u] = P(ffrob[u % 9], fm[kk][ffrob[u / 9]]);
        for (int x = 0; x < 81 && ok; x++) for (int y = 0; y < 81 && ok; y++) if (phi[S_mul[x][y]] != S_mul[phi[x]][phi[y]]) ok = 0;
        if (ok && ng < 8) { memcpy(gen[ng][0], phi, sizeof phi); memcpy(gen[ng][1], phi, sizeof phi); ng++; nphi++; }
    }
    { int ng2 = 0, nh = ng - nphi; nphi = 0;
      for (int g = 0; g < ng; g++) if (maske >> g & 1) { if (ng2 != g) memcpy(gen[ng2], gen[g], sizeof gen[g]); ng2++; if (g >= nh) nphi++; }
      printf("Erzeugende: %d von %d ausgewaehlt (Maske %d)\n", ng2, ng, maske); ng = ng2; }
    /* jede Erzeugende als Kollineation pruefen: Bild jeder Geraden y = x o m + t ist eine Gerade */
    for (int g = 0; g < ng; g++) {
        int *A = gen[g][0], *B = gen[g][1];
        for (int m = 0; m < 81; m++) for (int t = 0; t < 81; t++) {
            /* Bildpunkte (A x, B(x o m + t)); Gerade durch die Bilder von x = 0 und x = 1 bestimmen */
            int x0 = A[0], y0 = B[S_add[S_mul[0][m]][t]], x1 = A[1], y1 = B[S_add[S_mul[1][m]][t]];
            int m2 = -1;
            for (int mm = 0; mm < 81; mm++) if (S_add[S_mul[x1][mm]][S_neg[S_mul[x0][mm]]] == S_add[y1][S_neg[y0]]) { m2 = mm; break; }
            if (m2 < 0) { fehler++; continue; }
            int t2 = S_add[y0][S_neg[S_mul[x0][m2]]];
            for (int x = 0; x < 81; x++) if (B[S_add[S_mul[x][m]][t]] != S_add[S_mul[A[x]][m2]][t2]) { fehler++; break; }
        }
    }
    /* Gruppe erzeugen (als Paare von Permutationen) */
    static int grp[4096][2][81]; int ngr = 1;
    for (int u = 0; u < 81; u++) grp[0][0][u] = grp[0][1][u] = u;
    for (int i = 0; i < ngr; i++) for (int g = 0; g < ng; g++) {
        int c[2][81];
        for (int u = 0; u < 81; u++) { c[0][u] = gen[g][0][grp[i][0][u]]; c[1][u] = gen[g][1][grp[i][1][u]]; }
        int neu = 1;
        for (int e = 0; e < ngr && neu; e++) if (!memcmp(grp[e], c, sizeof c)) neu = 0;
        if (neu) { if (ngr >= 4096) { fehler++; break; } memcpy(grp[ngr++], c, sizeof c); }
    }
    /* Bahnen auf S \ {0} */
    int bahn[81], nb = 0, rep[81];
    for (int u = 0; u < 81; u++) bahn[u] = -1;
    for (int u = 1; u < 81; u++) if (bahn[u] < 0) { rep[nb] = u; for (int e = 0; e < ngr; e++) bahn[grp[e][0][u]] = nb; nb++; }
    printf("Gruppe G: %d Erzeugende (davon %d Automorphismen phi), Ordnung %d, %d Bahnen auf den 80 sichtbaren Geraden\n", ng, nphi, ngr, nb);
    /* Tiefensuche (rekursiv, siehe such()) */
    G_ngr = ngr; G_nb = nb; G_grp = grp; G_rep = rep;
    for (int u = 0; u < 81; u++) f[u] = -1;
    for (int mu = 1; mu < 9; mu++) { for (int x = 0; x < 81; x++) bekannt[nbek][x] = S_mul[S_mul[x][P(mu, 0)]][x]; nbek++; }
    for (int e = 0; e < nbek; e++) kanon_eintragen(bekannt[e], 1);
    if (nkan != nbek) fehler++;          /* die acht bekannten Schichten sind verschiedene Elationsbahnen */
    t0 = clock(); grenze = limit;
    such(0);
    double sec = (double)(clock() - t0) / CLOCKS_PER_SEC;
    fprintf(stderr, "dickson81: %ld Knoten in %.0f s\n", knoten, sec);
    printf("Suche %s: %ld Knoten; G-invariante Boegen der Form %ld: ergaenzbar ueber a %ld, ueber b %ld, vollstaendig %ld\n",
           abbruch ? "abgebrochen (Zeitgrenze)" : "vollstaendig", knoten, boegen, erg_a, erg_b, voll);
    printf("Kontrolle: bekannte Boegen (x o mu) o x, mu in GF(9)*, gefunden:");
    for (int e = 0; e < nbek; e++) printf(" %d", gefunden[e]);
    { int neu = 0, bek = 0; for (int i = 0; i < nkan; i++) if (kan_bek[i]) bek++; else neu++;
      printf("\nElationsbahnen (= a-regulaere Schichten, Satz 6 (a)) der gefundenen ergaenzbaren Boegen: %d neue ausser den %d bekannten\n", neu, bek); }
    printf("Fehler %ld\n", fehler);
    return fehler != 0;
}
