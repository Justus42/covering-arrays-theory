/* Lemma Z, Korang 3, Endkern (Opus, 29.12.2026).
 * Vollstaendige Suche nach "Doppeldreiern" im Nukleusmengen-Graph.
 *
 * Ein Doppeldreier von K (|K| = p, PG(2,p)) ist ein Kernpunkt z0 in Z(K) mit
 * zwei verschiedenen Geraden durch z0, die je mindestens drei Punkte von Z(K)
 * tragen. Jede nichtkollineare Komponente des Kerndreier-Hypergraphen von Z
 * (und damit jeder Teilmenge C von Z) enthaelt einen Doppeldreier.
 *
 * Chart von z0: z0 = (0:0:1) (Vertikalrichtung), freie Gerade l_{z0} = Ferngerade,
 * K = Graph von f : F_p -> F_p. Durch z0 gehen die Ferngerade (K-frei) und die
 * p Vertikalen (Tangenten). Zwei Faelle bis auf affine Normierung:
 *   TT: Vertikalen x=0 und x=1 tragen je zwei affine Kernpunkte
 *       (0,b1),(0,b2),(1,b3),(1,b4); normiert f(0)=f(1)=0, b1=1.
 *   TI: Ferngerade traegt die Fernpunkte der Steigungen 0 und 1 (f und f-x
 *       Permutationen), Vertikale x=0 traegt (0,1),(0,b2); normiert f(0)=0.
 * Normierung: (x,y) -> (alpha x + beta, gamma y + delta x + eps) erhaelt z0 und
 * die Ferngerade, bildet Graphen auf Graphen ab.
 * Kernpunktbedingungen: (a,b), b != f(a), ist Kernpunkt <=> x -> (f(x)-b)/(x-a)
 * injektiv auf x != a; Fernpunkt (0:1:m) <=> x -> f(x)-m x injektiv.
 * Backtracking mit Vorwaertspruefung und MRV, keine Schranke, kein Zufall.
 * Ausgabe: jede Loesung f als Zeile "f(0) ... f(p-1)", am Ende Zaehler auf stderr.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int p, ncon;
static int ctype[4], ca[4], cb[4]; /* type 0: vertikal (a,b); type 1: fern m=cb */
static uint32_t used[4];
static int f[32], assigned[32], inv[32];
static long long nodes, sols;
static int mode;

static inline int val(int c, int x, int y) {
    if (ctype[c] == 0) return (int)((long)((y - cb[c] + p) % p) * inv[(x - ca[c] + p) % p] % p);
    return ((y - cb[c] * x) % p + p * p) % p;
}

static int yinv[4][32][32]; /* yinv[c][x][v] = y mit val(c,x,y) = v, -1 falls x = a der Vertikalen */
static uint32_t dom[32][32];   /* Domaenen je Tiefe */

static void build_inv(void) {
    for (int c = 0; c < ncon; c++)
        for (int x = 0; x < p; x++)
            for (int y = 0; y < p; y++) {
                if (ctype[c] == 0 && x == ca[c]) { yinv[c][x][y] = -1; continue; }
                yinv[c][x][val(c, x, y)] = y;
            }
}

static void rec(int left, int depth) {
    nodes++;
    if (left == 0) {
        sols++;
        for (int x = 0; x < p; x++) printf("%d%c", f[x], x == p - 1 ? '\n' : ' ');
        return;
    }
    uint32_t *D = dom[depth];
    int bx = -1, bc = 99;
    for (int x = 0; x < p; x++) if (!assigned[x]) {
        int c = __builtin_popcount(D[x]);
        if (c == 0) return;
        if (c < bc) { bc = c; bx = x; }
    }
    uint32_t bd = D[bx];
    assigned[bx] = 1;
    uint32_t *N = dom[depth + 1];
    for (int y = 0; y < p; y++) if (bd >> y & 1) {
        memcpy(N, D, sizeof(uint32_t) * p);
        for (int c = 0; c < ncon; c++) {
            if (ctype[c] == 0 && bx == ca[c]) continue;
            int v = val(c, bx, y);
            for (int x = 0; x < p; x++) if (!assigned[x]) {
                int yy = yinv[c][x][v];
                if (yy >= 0) N[x] &= ~(1u << yy);
            }
        }
        f[bx] = y;
        rec(left - 1, depth + 1);
    }
    assigned[bx] = 0;
}

static void start(int left) {
    build_inv();
    for (int x = 0; x < p; x++) {
        uint32_t d = 0;
        if (!assigned[x]) for (int y = 0; y < p; y++) {
            int ok = 1;
            for (int c = 0; c < ncon && ok; c++) {
                if (ctype[c] == 0 && x == ca[c]) continue;
                if (used[c] >> val(c, x, y) & 1) ok = 0;
            }
            if (ok) d |= 1u << y;
        }
        dom[0][x] = d;
    }
    rec(left, 0);
}

static int setup_ok(void) {
    /* pre-assigned values must be consistent */
    memset(used, 0, sizeof used);
    for (int c = 0; c < ncon; c++)
        for (int x = 0; x < p; x++) if (assigned[x]) {
            if (ctype[c] == 0 && x == ca[c]) { if (f[x] == cb[c]) return 0; continue; }
            int v = val(c, x, f[x]);
            if (used[c] >> v & 1) return 0;
            used[c] |= 1u << v;
        }
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s p TT|TI [b2lo b2hi]\n", argv[0]); return 2; }
    p = atoi(argv[1]);
    mode = strcmp(argv[2], "TT") == 0 ? 0 : 1;
    int lo = argc > 3 ? atoi(argv[3]) : 2, hi = argc > 4 ? atoi(argv[4]) : 1000; /* Teilbereich fuer b2 */
    if (p < 3 || p > 31) return 2;
    for (int i = 1; i < p; i++) for (int j = 1; j < p; j++) if (i * j % p == 1) inv[i] = j;
    ncon = 4;
    long long setups = 0;
    if (mode == 0) {
        for (int b2 = 2; b2 < p; b2++) if (b2 >= lo && b2 <= hi)
            for (int b3 = 1; b3 < p; b3++)
                for (int b4 = b3 + 1; b4 < p; b4++) {
                    memset(assigned, 0, sizeof assigned);
                    f[0] = 0; f[1] = 0; assigned[0] = assigned[1] = 1;
                    ctype[0] = 0; ca[0] = 0; cb[0] = 1;
                    ctype[1] = 0; ca[1] = 0; cb[1] = b2;
                    ctype[2] = 0; ca[2] = 1; cb[2] = b3;
                    ctype[3] = 0; ca[3] = 1; cb[3] = b4;
                    if (!setup_ok()) continue;
                    setups++;
                    start(p - 2);
                }
    } else {
        for (int b2 = 2; b2 < p; b2++) if (b2 >= lo && b2 <= hi) {
            memset(assigned, 0, sizeof assigned);
            f[0] = 0; assigned[0] = 1;
            ctype[0] = 1; cb[0] = 0;
            ctype[1] = 1; cb[1] = 1;
            ctype[2] = 0; ca[2] = 0; cb[2] = 1;
            ctype[3] = 0; ca[3] = 0; cb[3] = b2;
            if (!setup_ok()) continue;
            setups++;
            start(p - 1);
        }
    }
    fprintf(stderr, "p=%d mode=%s setups=%lld nodes=%lld solutions=%lld\n",
            p, mode == 0 ? "TT" : "TI", setups, nodes, sols);
    return 0;
}
