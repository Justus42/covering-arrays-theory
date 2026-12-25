/* bent.c -- alle bent-Funktionen g: F_p^n -> F_p (kleine p^n), bis auf Addition affiner Funktionen, mit Grad.
 *
 * g bent <=> jede Ableitung D_a g(x) = g(x+a) - g(x), a != 0, ist ausgeglichen (jeder Wert genau p^(n-1) mal).
 * Normierung: g(0) = g(e_i) = 0 (Abzug der affinen Funktion durch diese Werte; Bentheit bleibt).
 * Tiefensuche ueber die Werte in Indexreihenfolge; Zaehler je (a, Wert) duerfen p^(n-1) nicht ueberschreiten.
 * Danach: unabhaengige Pruefung ueber die Walsh-Betraege (|W_g(u)|^2 = p^n fuer alle u, komplex gerechnet) und
 * algebraischer Grad (reduziertes Polynom, Exponenten < p).  Ausgabe: Zahl je Grad.
 * Aufruf: bent p n.  Nur Standardbibliothek und libm.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int p, n, q, lim, g[256], ADD[256][256], SUB[256][256], cntd[256][8], PW[8];
static long knoten, anz, grad[32], walshfehler;
static int vadd(int a, int b, int s) { int r = 0, pw = 1; for (int i = 0; i < n; i++) { r += ((a % p + s * (b % p)) % p + p) % p * pw; a /= p; b /= p; pw *= p; } return r; }
static int fixiert(int x) { if (x == 0) return 1; for (int i = 0; i < n; i++) if (x == PW[i]) return 1; return 0; }
static int grad_von(void) {   /* Koeffizienten des reduzierten Polynoms per Lagrange je Variable */
    static int c[256]; memcpy(c, g, sizeof(int) * q);
    /* je Variable: Werte (v(0..p-1)) -> Koeffizienten von x^0..x^(p-1): loese Vandermonde mod p */
    int V[8][8], Vi[8][8];
    for (int x = 0; x < p; x++) { int t = 1; for (int k = 0; k < p; k++) { V[x][k] = t; t = t * x % p; } }
    /* Invertiere V mod p */
    int A[8][16]; for (int i = 0; i < p; i++) for (int j = 0; j < 2 * p; j++) A[i][j] = j < p ? V[i][j] : (j - p == i);
    for (int col = 0; col < p; col++) { int piv = col; while (!A[piv][col]) piv++; for (int j = 0; j < 2 * p; j++) { int h = A[piv][j]; A[piv][j] = A[col][j]; A[col][j] = h; }
        int inv = 1; while (A[col][col] * inv % p != 1) inv++; for (int j = 0; j < 2 * p; j++) A[col][j] = A[col][j] * inv % p;
        for (int i = 0; i < p; i++) if (i != col && A[i][col]) { int fa = A[i][col]; for (int j = 0; j < 2 * p; j++) A[i][j] = ((A[i][j] - fa * A[col][j]) % p + p) % p; } }
    for (int i = 0; i < p; i++) for (int j = 0; j < p; j++) Vi[i][j] = A[i][j + p];   /* Koeff k = sum_x Vi[k][x] v(x) */
    for (int v = 0; v < n; v++) { int s = PW[v];
        for (int base = 0; base < q; base++) { if ((base / s) % p) continue; int val[8], co[8];
            for (int x = 0; x < p; x++) val[x] = c[base + x * s];
            for (int k = 0; k < p; k++) { int t = 0; for (int x = 0; x < p; x++) t += Vi[k][x] * val[x]; co[k] = t % p; }
            for (int k = 0; k < p; k++) c[base + k * s] = co[k]; } }
    int gr = 0; for (int a = 0; a < q; a++) if (c[a]) { int d = 0, t = a; for (int i = 0; i < n; i++) { d += t % p; t /= p; } if (d > gr) gr = d; }
    return gr;
}
static int walsh_ok(void) {
    for (int u = 0; u < q; u++) { double re = 0, im = 0;
        for (int x = 0; x < q; x++) { int dot = 0, a = u, b = x; for (int i = 0; i < n; i++) { dot += (a % p) * (b % p); a /= p; b /= p; }
            double ph = 2 * M_PI * ((g[x] + dot) % p) / p; re += cos(ph); im += sin(ph); }
        if (fabs(re * re + im * im - q) > 1e-6) return 0; }
    return 1; }
static int SPLIT = -1, TI = 0, TK = 1; static long zweig = 0;
static void tiefe(int x) {
    knoten++;
    if (x == SPLIT) { if (zweig++ % TK != TI) return; if (getenv("FORTSCHRITT") && zweig % 1000 == 1) fprintf(stderr, "zweig %ld\n", zweig); }
    if (x == q) { anz++; if (!walsh_ok()) walshfehler++; grad[grad_von()]++; return; }
    int lo = 0, hi = p - 1; if (fixiert(x)) hi = 0;
    for (int v = lo; v <= hi; v++) {
        g[x] = v; int ok = 1, a;
        /* neue Ableitungswerte: Paare (y, x) mit y < x: D_{x-y} g(y) = g(x) - g(y) und D_{y-x} g(x) = g(y) - g(x) */
        for (a = 0; a < x && ok; a++) { int y = a, d1 = SUB[x][y], d2 = SUB[y][x];
            int w1 = ((v - g[y]) % p + p) % p, w2 = (p - w1) % p;
            if (++cntd[d1][w1] > lim) ok = 0; if (++cntd[d2][w2] > lim) ok = 0; }
        if (ok) tiefe(x + 1);
        for (int y = 0; y < a; y++) { int d1 = SUB[x][y], d2 = SUB[y][x]; int w1 = ((v - g[y]) % p + p) % p; cntd[d1][w1]--; cntd[d2][(p - w1) % p]--; }
    }
}
int main(int argc, char **argv) {
    p = atoi(argv[1]); n = atoi(argv[2]); q = 1; for (int i = 0; i < n; i++) { PW[i] = q; q *= p; } lim = q / p;
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { ADD[a][b] = vadd(a, b, 1); SUB[a][b] = vadd(a, b, -1); }
    { const char *e = getenv("SPLIT"); if (e) SPLIT = atoi(e); e = getenv("TEIL"); if (e) sscanf(e, "%d/%d", &TI, &TK); }
    tiefe(0);
    if (SPLIT >= 0) printf("Zweige auf Tiefe %d: %ld (Teil %d/%d)\n", SPLIT, zweig, TI, TK);
    printf("bent p=%d n=%d: normierte bent-Funktionen %ld (Walsh-Pruefung Fehler %ld); nach Grad:", p, n, anz, walshfehler);
    for (int d = 0; d < 32; d++) if (grad[d]) printf(" Grad %d: %ld", d, grad[d]); printf("\n");
    fprintf(stderr, "  Knoten %ld\n", knoten);
    return 0;
}
