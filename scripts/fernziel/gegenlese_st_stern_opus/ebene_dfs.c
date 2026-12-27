/* Ebenes Modell: alle W-Schichten W in AG(2,p), |W| = p+d, die jede Gerade
 * mit Richtung in D treffen und keine volle Gerade mit Richtung ausserhalb D
 * enthalten (= reine Schichten, tau_W > d).  Vorausgesetzt 0, inf in D, d >= 1;
 * Translation: (0,0) in W, Spalte 0 mit mindestens zwei Punkten.  Spaltenweise Tiefensuche mit Ueberschussbudget d
 * je Richtung.  Aufruf: ebene_dfs p d s1 s2 ...  (endliche Steigungen in D
 * ausser 0; 0 und inf sind immer dabei).  Ausgabe: Zahl der Loesungen und die
 * ersten bis zu 3 Loesungen.  Umgebung: SPLIT=y legt die kleinste Zeile y > 0
 * in Spalte 0 fest (Aufteilung, Zaehlung exakt); FORCE=y verlangt (0,y) in W
 * (Existenztest bei Symmetrie y -> lambda*y, Zaehlung nicht kanonisch).      */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXP 32
static int p, d, nD, Ds[MAXP], nN, Ns[MAXP], inD[MAXP];
static int cntD[MAXP][MAXP], excD[MAXP], emptyD[MAXP];
static int cntN[MAXP][MAXP];
static int rowsel[MAXP * 2][2], npts;
static long long nsol, nodes;
static int split = -1; /* optional: zweite Zeile in Spalte 0 festlegen */
static int force = -1; /* optional: Spalte 0 enthaelt (0,force), nicht notwendig als zweite */

static void add(int x, int y, int sgn) {
    for (int i = 0; i < nD; i++) {
        int s = Ds[i], c = ((y - s * x) % p + p) % p;
        if (sgn > 0) {
            if (cntD[i][c] == 0) emptyD[i]--; else excD[i]++;
            cntD[i][c]++;
        } else {
            cntD[i][c]--;
            if (cntD[i][c] == 0) emptyD[i]++; else excD[i]--;
        }
    }
    for (int i = 0; i < nN; i++) {
        int s = Ns[i], c = ((y - s * x) % p + p) % p;
        cntN[i][c] += sgn;
    }
}
static int capN;
static int ok_point(int x, int y) { /* nach add pruefen */
    for (int i = 0; i < nD; i++) if (excD[i] > d) return 0;
    /* Lemma (Gegenlese): Liegen p-j Punkte einer reinen Schicht auf einer
     * Nicht-D-Geraden, so j*m <= (d+j)*j, also j >= m-d.  Daher hoechstens
     * p-m+d Punkte auf jeder Nicht-D-Geraden (m = |D| mit inf).           */
    for (int i = 0; i < nN; i++) {
        int s = Ns[i], c = ((y - s * x) % p + p) % p;
        if (cntN[i][c] > capN) return 0;
    }
    return 1;
}
static void dfs(int x, int extra);
static void choose(int x, int extra, int ymin, int k) {
    /* k = noch zu waehlende Punkte in Spalte x (>=0); ymin naechste Zeile */
    if (k == 0) {
        if (x == 0 && force >= 0) {
            int has = 0;
            for (int j = 0; j < npts; j++) if (rowsel[j][1] == force) has = 1;
            if (!has) return;
        }
        dfs(x + 1, extra); return;
    }
    for (int y = ymin; y < p; y++) {
        if (x == 0 && npts == 0 && y != 0) break; /* (0,0) in W */
        if (x == 0 && npts == 1 && split >= 0 && y != split) continue; /* Aufteilung */
        add(x, y, 1);
        rowsel[npts][0] = x; rowsel[npts][1] = y; npts++;
        if (ok_point(x, y)) choose(x, extra, y + 1, k - 1);
        npts--; add(x, y, -1);
    }
}
static unsigned rotm(unsigned m, int k) {
    k %= p; if (k == 0) return m;
    return ((m << k) | (m >> (p - k))) & ((1u << p) - 1);
}
/* Vorausschau: jeder Punkt (x',y) einer kuenftigen Spalte, der in Richtung s
 * keine leere Gerade trifft, verbraucht Budget r_s = d - exc_s.  Notwendig:
 * Summe ueber kuenftige Spalten von min_y viol(x',y) <= Summe_s r_s.        */
static int lookahead(int x) {
    unsigned emask[MAXP];
    int budget = 0;
    for (int i = 0; i < nD; i++) {
        emask[i] = 0;
        for (int c = 0; c < p; c++) if (cntD[i][c] == 0) emask[i] |= 1u << c;
        budget += d - excD[i];
    }
    int need = 0;
    for (int xp = x; xp < p; xp++) {
        int cnt[MAXP];
        memset(cnt, 0, sizeof cnt);
        for (int i = 0; i < nD; i++) {
            unsigned R = rotm(emask[i], (Ds[i] * xp) % p);
            for (int y = 0; y < p; y++) if (!(R >> y & 1)) cnt[y]++;
        }
        int mn = 1 << 30;
        for (int y = 0; y < p; y++) if (cnt[y] < mn) mn = cnt[y];
        need += mn;
        if (need > budget) return 0;
    }
    return 1;
}
static void dfs(int x, int extra) {
    nodes++;
    int remaining = p + d - npts;
    for (int i = 0; i < nD; i++) if (emptyD[i] > remaining) return;
    if (x < p && !lookahead(x)) return;
    if (x == p) {
        if (npts != p + d) return;
        for (int i = 0; i < nN; i++)
            for (int c = 0; c < p; c++) if (cntN[i][c] == p) return;
        nsol++;
        if (nsol <= 3) {
            printf("  W:");
            for (int j = 0; j < npts; j++) printf(" (%d,%d)", rowsel[j][0], rowsel[j][1]);
            printf("\n");
        }
        return;
    }
    if (remaining < p - x) return;
    int maxk = 1 + (d - extra);
    if (x == p - 1) { if (remaining > maxk) return; maxk = remaining; }
    /* Translation: Spalte 0 ist eine Ueberschussspalte (inf in D, d >= 1)
     * und enthaelt (0,0).                                                  */
    for (int k = (x == 0 ? 2 : 1); k <= maxk && k <= remaining; k++)
        choose(x, extra + (k - 1), 0, k);
}
int main(int argc, char **argv) {
    p = atoi(argv[1]); d = atoi(argv[2]);
    if (getenv("SPLIT")) split = atoi(getenv("SPLIT"));
    if (getenv("FORCE")) force = atoi(getenv("FORCE"));
    memset(inD, 0, sizeof inD);
    Ds[nD++] = 0; inD[0] = 1;
    for (int i = 3; i < argc; i++) { int s = atoi(argv[i]); if (!inD[s]) { inD[s] = 1; Ds[nD++] = s; } }
    for (int s = 0; s < p; s++) if (!inD[s]) Ns[nN++] = s;
    for (int i = 0; i < nD; i++) emptyD[i] = p;
    capN = p - (nD + 1) + d;
    dfs(0, 0);
    printf("  Loesungen=%lld Knoten=%lld\n", nsol, nodes);
    return 0;
}
