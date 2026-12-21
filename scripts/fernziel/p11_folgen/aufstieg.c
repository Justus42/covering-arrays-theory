/* aufstieg.c -- Aufstieg eines 4-Netzes der Ordnung P zu einem (5, P^3, 3)_P-Code.
 *
 * Gegeben ein 4-Netz N (49 Woerter auf den Spalten 1..4, Spalte 0 = 0).
 * Gesucht: alle Codes C mit 5 Spalten, |C| = P^3, jede 3-Spaltenprojektion
 * bijektiv (OA Staerke 3, Index 1), mit {c in C : c_0 = 0} = N.
 * Exakte Ueberdeckung (Knuth, Algorithmus X mit tanzenden Verweisen):
 *   Items  = (Spaltentripel T, Wertetripel) , 10 * P^3
 *   Option = Wort in [P]^5 mit c_0 != 0
 * Symmetriebrechung: Die Spalte-0-Werte 1..P-1 werden so benannt, dass das
 * Wort mit (c_0, c_1, c_2) = (a, 0, 0) in Spalte 3 den a-kleinsten der von N
 * freigelassenen Werte traegt (genau eine Benennung je Code).
 * Ausgabe: Zahl der Codes (bis auf diese Benennung), Knoten, Zeit.
 * Aufruf: ./aufstieg <netz> [limit_sekunden] [loesungsdatei]
 *   Loesungen: je Zeile "L" und die Wortcodes (Basis P, Spalte 0 hoechstwertig) ohne N
 *   netz = des   : y = x+c, y = 2x+c (desarguessch, Kontrolle)
 *   netz = fable : Fable Satz 5, p = 7, [A,B] = [3,5]: Klassen x, y, y-x, y-theta(x)
 * nur Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define P 7
#define NW (P * P * P * P * P)
#define NITEMS (10 * P * P * P)
#define MAXNODES (NITEMS + 1 + NW * 10 + 10)

static int L[MAXNODES], R[MAXNODES], U[MAXNODES], D[MAXNODES], C[MAXNODES], RowOf[MAXNODES];
static int S[NITEMS + 1];
static int nnodes;
static int T[10][3];
static long long solutions = 0, knoten = 0;
static clock_t t0;
static double limit = 1e18;
static int abgebrochen = 0;
static int sel[NW], nsel = 0;
static FILE *dump = NULL;

static int item_of(int t, const int *w) {
    return 1 + t * P * P * P + (w[T[t][0]] * P + w[T[t][1]]) * P + w[T[t][2]];
}

static void cover(int c) {
    L[R[c]] = L[c]; R[L[c]] = R[c];
    for (int i = D[c]; i != c; i = D[i])
        for (int j = R[i]; j != i; j = R[j]) { U[D[j]] = U[j]; D[U[j]] = D[j]; S[C[j]]--; }
}
static void uncover(int c) {
    for (int i = U[c]; i != c; i = U[i])
        for (int j = L[i]; j != i; j = L[j]) { S[C[j]]++; U[D[j]] = j; D[U[j]] = j; }
    L[R[c]] = c; R[L[c]] = c;
}

static void search(void) {
    knoten++;
    if ((knoten & 0xFFFFF) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > limit) abgebrochen = 1;
    if (abgebrochen) return;
    if (R[0] == 0) {
        solutions++;
        if (dump) { fprintf(dump, "L"); for (int i = 0; i < nsel; i++) fprintf(dump, " %d", sel[i]); fprintf(dump, "\n"); }
        return;
    }
    int c = R[0], best = S[c];
    for (int j = R[c]; j != 0; j = R[j]) if (S[j] < best) { best = S[j]; c = j; }
    if (best == 0) return;
    cover(c);
    for (int r = D[c]; r != c; r = D[r]) {
        for (int j = R[r]; j != r; j = R[j]) cover(C[j]);
        sel[nsel++] = RowOf[r];
        search();
        nsel--;
        for (int j = L[r]; j != r; j = L[j]) uncover(C[j]);
        if (abgebrochen) break;
    }
    uncover(c);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Aufruf: %s des|fable [limit]\n", argv[0]); return 2; }
    if (argc > 2) limit = atof(argv[2]);
    if (argc > 3) dump = fopen(argv[3], "w");
    int t = 0;
    for (int a = 0; a < 5; a++) for (int b = a + 1; b < 5; b++) for (int c = b + 1; c < 5; c++) {
        T[t][0] = a; T[t][1] = b; T[t][2] = c; t++;
    }
    /* Netz N: Punkte (x,y), Spalten 1..4 = Klassen */
    int theta[P];
    for (int x = 0; x < P; x++) {
        int sq = 0;
        for (int z = 1; z < P; z++) if ((z * z) % P == x) sq = 1;
        theta[x] = (x == 0) ? 0 : ((sq ? 3 : 5) * x) % P;
    }
    int N[P * P][5];
    int netz_des = !strcmp(argv[1], "des");
    if (!netz_des && strcmp(argv[1], "fable")) { fprintf(stderr, "unbekanntes Netz\n"); return 2; }
    for (int x = 0; x < P; x++) for (int y = 0; y < P; y++) {
        int *w = N[x * P + y];
        w[0] = 0; w[1] = x; w[2] = y;
        w[3] = ((y - x) % P + P) % P;
        w[4] = netz_des ? ((y - 2 * x) % P + 2 * P) % P : ((y - theta[x]) % P + P) % P;
    }
    /* Netzaxiom pruefen */
    for (int i = 1; i < 5; i++) for (int j = i + 1; j < 5; j++) {
        int seen[P * P] = {0};
        for (int k = 0; k < P * P; k++) seen[N[k][i] * P + N[k][j]]++;
        for (int k = 0; k < P * P; k++) if (seen[k] != 1) { fprintf(stderr, "kein Netz\n"); return 1; }
    }
    /* von N belegte Items */
    static char belegt[NITEMS + 1];
    for (int k = 0; k < P * P; k++) for (int tt = 0; tt < 10; tt++) belegt[item_of(tt, N[k])] = 1;
    /* Symmetriebrechung: Werte von Spalte 3, die N bei (c1,c2) = (0,0) nicht benutzt */
    int frei[P], nf = 0, used3 = N[0][3];
    for (int v = 0; v < P; v++) if (v != used3) frei[nf++] = v;
    /* Kopfzeile */
    for (int i = 0; i <= NITEMS; i++) { L[i] = i - 1; R[i] = i + 1; U[i] = D[i] = i; C[i] = i; S[i] = 0; }
    L[0] = NITEMS; R[NITEMS] = 0;
    nnodes = NITEMS + 1;
    /* belegte Items aus der Kopfzeile entfernen */
    for (int i = 1; i <= NITEMS; i++) if (belegt[i]) { L[R[i]] = L[i]; R[L[i]] = R[i]; }
    long nopt = 0;
    int w[5];
    for (int code = 0; code < NW; code++) {
        int x = code;
        for (int i = 4; i >= 0; i--) { w[i] = x % P; x /= P; }
        if (w[0] == 0) continue;
        if (w[1] == 0 && w[2] == 0 && w[3] != frei[w[0] - 1]) continue;
        int ok = 1, it[10];
        for (int tt = 0; tt < 10; tt++) { it[tt] = item_of(tt, w); if (belegt[it[tt]]) ok = 0; }
        if (!ok) continue;
        int first = nnodes;
        for (int tt = 0; tt < 10; tt++) {
            int n = nnodes++, c = it[tt];
            C[n] = c; RowOf[n] = code; S[c]++;
            U[n] = U[c]; D[n] = c; D[U[c]] = n; U[c] = n;
            if (tt == 0) { L[n] = R[n] = n; }
            else { L[n] = n - 1; R[n] = first; R[n - 1] = n; L[first] = n; }
        }
        nopt++;
    }
    t0 = clock();
    search();
    double sec = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("netz=%s P=%d optionen=%ld codes=%lld knoten=%lld zeit=%.1fs%s\n",
           argv[1], P, nopt, solutions, knoten, sec, abgebrochen ? " ABGEBROCHEN (Zeitlimit)" : " vollstaendig");
    if (dump) fclose(dump);
    return 0;
}
