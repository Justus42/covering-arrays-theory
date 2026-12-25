/* ssuche.c -- Vermutung (S) fuer alle planaren Funktionen f: F_p^n -> F_p^n kleiner Ordnung (q = 25, 27).
 *
 * (S): f planar und hoechstens 2-zu-1 => f punktsymmetrisch.  Gegenbeispiel normiert (Verschiebung in Ein- und
 * Ausgabe): Einzelpunkt 0, f(0) = 0, und ein Paar {a, b} (f(a) = f(b)) mit a + b != 0 (sonst waeren nach Lemma 0
 * alle Paare {x, -x}).  Bis auf GL(n,p) in der Eingabe: {a,b} = {e_1, e_2} oder (b in <a>) {e_1, c e_1}, c != 0, +-1.
 * Ausgabe: f(a) = e_1; jeder neue Wert ausserhalb des bisherigen Spanns <e_1..e_k> ist e_{k+1} (GL(n,p) in der
 * Ausgabe, die den Spann punktweise festhaelt).  Tiefensuche ueber die uebrigen Punkte mit
 *   - Fasergroesse <= 2, Wert 0 nur bei x = 0;
 *   - Planaritaet: fuer jedes d != 0 sind die Differenzen f(x+d) - f(x) paarweise verschieden.
 * Jede gefundene Loesung ist eine planare 2-zu-1-Funktion, die nicht punktsymmetrisch ist (Gegenbeispiel zu (S)).
 * Kontrolle (KONTROLLE=1): Paar {e_1, -e_1} statt {a,b}: dann muessen Loesungen existieren (z.B. x^2); die Suche
 * bricht nach der ersten Loesung ab und prueft sie unabhaengig.
 * Aufruf: ssuche p n fall   (fall 0: {e_1,e_2}; fall c>=2: {e_1, c e_1}).  Nur Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int p, n, q, ADD[64][64], SUB[64][64], NEG[64];
static int f[64], cnt[64], ord[64], nord;
static unsigned char DU[64][64];   /* DU[d][delta]: Differenz delta fuer Verschiebung d schon benutzt */
static int span_dim, E[8];         /* E[k] = Index des Basisvektors e_{k+1} */
static unsigned char INSPAN[8][64];/* INSPAN[k][v]: v in <e_1..e_k> */
static long knoten = 0, loesungen = 0; static int kontrolle = 0, stopp = 0;
static int vadd(int a, int b, int s) { int r = 0, pw = 1; for (int i = 0; i < n; i++) { r += ((a % p + s * (b % p)) % p + p) % p * pw; a /= p; b /= p; pw *= p; } return r; }

static int pruefe_unabhaengig(void) {   /* planar und 2-zu-1, Einzelpunkt 0 */
    for (int d = 1; d < q; d++) { int seen[64] = {0}; for (int x = 0; x < q; x++) { int v = vadd(f[vadd(x, d, 1)], f[x], -1); if (seen[v]++) return 0; } }
    int c[64] = {0}; for (int x = 0; x < q; x++) c[f[x]]++; int e = 0; for (int v = 0; v < q; v++) { if (c[v] > 2) return 0; if (c[v] == 1) e++; }
    return e == 1 && c[0] == 1;
}
static unsigned char zugew[64];
static int erlaubt(int x, int v) {   /* v fuer x zulaessig gegen alle zugewiesenen Punkte? */
    if (cnt[v] >= 2) return 0;
    if (!INSPAN[span_dim][v] && (span_dim >= n || v != E[span_dim])) return 0;
    for (int t = 0; t < nord; t++) { int y = ord[t]; if (!zugew[y]) continue;
        int de = SUB[v][f[y]]; if (DU[SUB[x][y]][de] || DU[SUB[y][x]][NEG[de]]) return 0; }
    return 1;
}
static void tiefe(int k) {
    if (stopp) return;
    knoten++;
    if (k == nord) {
        loesungen++;
        if (!pruefe_unabhaengig()) { printf("FEHLER: Loesung besteht Pruefung nicht\n"); exit(1); }
        if (loesungen <= 3) { printf("  Loesung:"); for (int x = 0; x < q; x++) printf(" %d", f[x]); printf("\n"); }
        if (kontrolle) stopp = 1;
        return;
    }
    /* MRV: Punkt mit kleinstem Wertebereich; offene Werte (cnt == 1) brauchen einen moeglichen Partner */
    int bx = -1, bn = 1000, dom[64][64], dn[64], partner[64] = {0};
    for (int x = 1; x < q; x++) { if (zugew[x]) continue; dn[x] = 0;
        for (int v = 1; v < q; v++) if (erlaubt(x, v)) { dom[x][dn[x]++] = v; if (cnt[v] == 1) partner[v] = 1; }
        if (dn[x] < bn) { bn = dn[x]; bx = x; } if (bn == 0) return; }
    for (int v = 1; v < q; v++) if (cnt[v] == 1 && !partner[v]) return;
    int x = bx, sd = span_dim;
    for (int iv = 0; iv < dn[x]; iv++) { int v = dom[x][iv];
        int nm = 0, m[128][2], konflikt = 0;
        /* neue Differenzen eintragen; zwei neue Paare im selben Schritt koennen sich auch gegenseitig stoeren */
        for (int t = 0; t < nord && !konflikt; t++) { int y = ord[t]; if (!zugew[y]) continue;
            int d1 = SUB[x][y], de1 = SUB[v][f[y]], d2 = SUB[y][x], de2 = NEG[de1];
            if (DU[d1][de1] || DU[d2][de2]) { konflikt = 1; break; }
            DU[d1][de1] = 1; m[nm][0] = d1; m[nm][1] = de1; nm++; DU[d2][de2] = 1; m[nm][0] = d2; m[nm][1] = de2; nm++; }
        if (!konflikt) {
            f[x] = v; cnt[v]++; zugew[x] = 1; if (!INSPAN[sd][v]) span_dim++;
            tiefe(k + 1);
            span_dim = sd; cnt[v]--; f[x] = -1; zugew[x] = 0; }
        for (int s2 = 0; s2 < nm; s2++) DU[m[s2][0]][m[s2][1]] = 0;
        if (stopp) return;
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: ssuche p n fall\n"); return 2; }
    p = atoi(argv[1]); n = atoi(argv[2]); int fall = atoi(argv[3]); kontrolle = getenv("KONTROLLE") != NULL;
    q = 1; for (int i = 0; i < n; i++) q *= p;
    for (int a = 0; a < q; a++) { NEG[a] = vadd(0, a, -1); for (int b = 0; b < q; b++) { ADD[a][b] = vadd(a, b, 1); SUB[a][b] = vadd(a, b, -1); } }
    int pw = 1; for (int k = 0; k < n; k++) { E[k] = pw; pw *= p; }
    for (int k = 0; k <= n; k++) { int lim = 1; for (int i = 0; i < k; i++) lim *= p; for (int v = 0; v < q; v++) INSPAN[k][v] = v < lim; }
    if (fall != 0 && (fall % p == 0 || fall % p == 1 || fall % p == p - 1)) { printf("fall %d unzulaessig (c = 0, 1, -1 mod p)\n", fall); return 2; }
    if (fall == 0 && n < 2) { printf("fall 0 braucht n >= 2\n"); return 2; }
    int a = E[0], b = fall == 0 ? E[1] : vadd(0, E[0], fall);
    if (kontrolle) b = NEG[E[0]];
    for (int x = 0; x < q; x++) f[x] = -1;
    f[0] = 0; cnt[0] = 1;
    /* a und b: Wert e_1; Differenzen der gesetzten Punkte eintragen */
    int pre[3] = {0, a, b}; f[a] = E[0]; f[b] = E[0]; cnt[E[0]] = 2; span_dim = 1;
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (i != j) { int d = SUB[pre[j]][pre[i]], de = SUB[f[pre[j]]][f[pre[i]]];
        if (DU[d][de]) { printf("Vorgabe widerspruechlich\n"); return 1; } DU[d][de] = 1; }
    /* Reihenfolge: uebrige Punkte, zuerst die kleinen Indizes */
    nord = 0; for (int i = 0; i < 3; i++) ord[nord++] = pre[i];
    for (int x = 1; x < q; x++) if (x != a && x != b) ord[nord++] = x;
    clock_t t0 = clock();
    for (int i = 0; i < 3; i++) zugew[pre[i]] = 1;
    nord = q;
    tiefe(3);
    printf("ssuche p=%d n=%d %s: Paar {%d,%d}: Loesungen %ld%s\n", p, n, kontrolle ? "KONTROLLE" : "", a, b, loesungen,
           kontrolle ? (loesungen ? " (Kontrolle bestanden)" : " (KONTROLLE FEHLGESCHLAGEN)") : (loesungen ? " -- GEGENBEISPIEL ZU (S)" : ""));
    fprintf(stderr, "  Knoten %ld, CPU %.1f s\n", knoten, (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
