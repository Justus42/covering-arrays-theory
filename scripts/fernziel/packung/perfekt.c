/* perfekt.c - Tiefensuche nach Punktmengen P = {u_1..u_r} in F_q^2 (q prim)
 * mit Bedingung (M) aus dem Bericht:
 *   fuer alle i != j liegen die r-1 Werte det(u_k, u_i - u_j), k != j,
 *   in paarweise verschiedenen Nebenklassen der Untergruppe Delta vom
 *   Index r-1 in F_q^* (insbesondere sind sie != 0).
 * Dann ist C = {0} u Delta*P eine perfekte Cliquen-Pflasterung
 * (|C| = q + (q-1)/(r-1)), und S(C) hat vc = (r-1) e.
 *
 * u_1 = (1,0), u_2 = (0,1) ohne Einschraenkung.  Weitere Punkte in
 * aufsteigender Reihenfolge.
 *
 * Aufruf: perfekt q r [anzahl] [startversatz] [zeige]
 * Ausgabe: je Loesung eine Zeile "P q r: a1 b1 a2 b2 ..." (hoechstens
 * 'zeige' Zeilen, Vorgabe alle), am Ende Zahl der Loesungen und Knoten.
 * Die Suche ist vollstaendig, wenn gefunden < anzahl.
 * Uebersetzen: cc -O2 -o perfekt perfekt.c
 */
#include <stdio.h>
#include <stdlib.h>

static int q, r, n, want, found;
static int *cls;              /* Klasse von v != 0, -1 fuer 0 */
static int ua[16], ub[16];
static unsigned mask[16][16][16]; /* mask[tiefe][i][j] */
static unsigned long long nodes;
static long versatz;
static int zeige = 1 << 30;

static inline int det(int xa, int xb, int ya, int yb) {
    long long v = (long long)xa * yb - (long long)xb * ya;
    v %= q; if (v < 0) v += q; return (int)v;
}

static void rec(int m, long ab) {
    if (found >= want) return;
    if (m == r) {
        found++;
        if (found <= zeige) {
            printf("P %d %d:", q, r);
            for (int i = 0; i < r; i++) printf(" %d %d", ua[i], ub[i]);
            printf("\n"); fflush(stdout);
        }
        return;
    }
    long tot = (long)q * q;
    for (long t0 = ab; t0 < tot; t0++) {
        long t = t0;
        int a = (int)(t / q), b = (int)(t % q);
        if (a == 0 && b == 0) continue;
        nodes++;
        ua[m] = a; ub[m] = b;
        int ok = 1;
        /* alte Paare */
        for (int i = 0; i < m && ok; i++)
            for (int j = i + 1; j < m; j++) {
                int da = ua[i] - ua[j], db = ub[i] - ub[j];
                int v = det(a, b, ((da % q) + q) % q, ((db % q) + q) % q);
                if (v == 0) { ok = 0; break; }
                unsigned bit = 1u << cls[v];
                if (mask[m - 1][i][j] & bit) { ok = 0; break; }
                mask[m][i][j] = mask[m - 1][i][j] | bit;
            }
        /* neue Paare (i, m) */
        for (int i = 0; i < m && ok; i++) {
            int da = ((ua[i] - a) % q + q) % q, db = ((ub[i] - b) % q + q) % q;
            unsigned mk = 0;
            for (int k = 0; k < m; k++) {
                int v = det(ua[k], ub[k], da, db);
                if (v == 0) { ok = 0; break; }
                unsigned bit = 1u << cls[v];
                if (mk & bit) { ok = 0; break; }
                mk |= bit;
            }
            mask[m][i][m] = mk;
        }
        if (ok) rec(m + 1, t0 + 1);
        if (found >= want) return;
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "perfekt q r [anzahl] [start] [zeige]\n"); return 2; }
    q = atoi(argv[1]); r = atoi(argv[2]);
    want = argc > 3 ? atoi(argv[3]) : 1;
    versatz = argc > 4 ? atol(argv[4]) : 0;
    if (argc > 5) zeige = atoi(argv[5]);
    n = r - 1;
    if ((q - 1) % n) { printf("q-1 nicht durch r-1 teilbar\n"); return 1; }
    cls = malloc(q * sizeof(int));
    int g;
    for (g = 2; g < q; g++) {
        long long x = 1; int ord = 0;
        do { x = x * g % q; ord++; } while (x != 1);
        if (ord == q - 1) break;
    }
    cls[0] = -1;
    { long long x = 1; for (int i = 0; i < q - 1; i++) { cls[x] = i % n; x = x * g % q; } }
    ua[0] = 1; ub[0] = 0; ua[1] = 0; ub[1] = 1;
    /* Paar (0,1): Werte fuer k = 0: det(u_0, u_0 - u_1) */
    { int v = det(1, 0, 1, q - 1); mask[1][0][1] = 1u << cls[v]; }
    rec(2, versatz);
    printf("ENDE q=%d r=%d gefunden=%d knoten=%llu primitiv=%d\n", q, r, found, nodes, g);
    return 0;
}
