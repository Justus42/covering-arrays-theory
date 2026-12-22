/* Vollstaendige Aufzaehlung der 4- und 5-Netze der Ordnung 7 (Kalibrierung der Rangroute).
 *
 * Ein 4-Netz ist (Zeile, Spalte, L, M) mit orthogonalen lateinischen Quadraten L, M. Bis auf Umbenennung
 * von Zeilen, Spalten und Symbolen ist L reduziert (erste Zeile und erste Spalte 0..6); M ist bis auf
 * Symbolumbenennung eine Zerlegung von L in 7 disjunkte Transversalen. Aufgezaehlt wird:
 *   alle 16 927 968 reduzierten Quadrate L  x  alle Transversalenzerlegungen von L.
 * Jedes 4-Netz bis auf Isomorphie kommt mindestens einmal vor (gezaehlt wird mit Vielfachheit).
 * Fuer jedes 4-Netz: Zahl der zyklischen Tripel (0..4), v = 25 - rang_7.
 * 5-Netze: zu jedem 4-Netz alle weiteren Klassen = Zerlegungen in 7 gemeinsame Transversalen von L und M.
 * Fuer jedes 5-Netz: Zahl der zyklischen Tripel (0..10), v = 31 - rang_7.
 * Aufruf: p7_netze [limit|-1] [L11|-1] [Zeugendatei]; mit L11 in {0,2,3,4,5,6} nur der Teil mit L[1][1] = L11 (zum Teilen auf Kerne).
 * Ausgabe: Histogramme (zyklische Tripel, v) -> Anzahl (mit Vielfachheit).
 * Zyklizitaet eines Tripels: Rang 3p-3 = 18 statt 19 (Moorhouse Thm. 3.3).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define P 7
#define NP 49
typedef unsigned long long u64;

static int L[P][P];
static int rowmask[P], colmask[P];
static u64 n_red = 0, n_with_trans = 0, n4 = 0, n5 = 0;
static u64 h4[5][8], h5[11][16];
static long limit = -1;
static FILE *dump = NULL;    /* erstes 4-Netz je Signatur (zyklische Tripel, v) */
static int want11 = -1;     /* Teilung: nur Quadrate mit L[1][1] = want11 */

static int inv7[7] = {0, 1, 4, 5, 2, 3, 6};

static int rank_mod7(int k, const unsigned char cls[][NP]) {
    static int A[NP][5 * P];
    int cols = k * P, r = 0;
    for (int i = 0; i < NP; i++) {
        memset(A[i], 0, sizeof(int) * cols);
        for (int j = 0; j < k; j++) A[i][j * P + cls[j][i]] = 1;
    }
    for (int c = 0; c < cols && r < NP; c++) {
        int piv = -1;
        for (int i = r; i < NP; i++) if (A[i][c]) { piv = i; break; }
        if (piv < 0) continue;
        if (piv != r) for (int j = c; j < cols; j++) { int t = A[r][j]; A[r][j] = A[piv][j]; A[piv][j] = t; }
        int iv = inv7[A[r][c]];
        for (int j = c; j < cols; j++) A[r][j] = A[r][j] * iv % P;
        for (int i = r + 1; i < NP; i++) if (A[i][c]) {
            int f = A[i][c];
            for (int j = c; j < cols; j++) A[i][j] = (A[i][j] + (P - f) * A[r][j]) % P;
        }
        r++;
    }
    return r;
}

static int cyc_count(int k, const unsigned char cls[][NP]) {
    unsigned char t[3][NP];
    int c = 0;
    for (int a = 0; a < k; a++) for (int b = a + 1; b < k; b++) for (int d = b + 1; d < k; d++) {
        memcpy(t[0], cls[a], NP); memcpy(t[1], cls[b], NP); memcpy(t[2], cls[d], NP);
        if (rank_mod7(3, (const unsigned char (*)[NP])t) == 18) c++;
    }
    return c;
}

/* Transversalen von L als 49-Bit-Masken */
static u64 tr[4096]; static int ntr;
static void find_trans(int r, int cm, int sm, u64 mask) {
    if (r == P) { tr[ntr++] = mask; return; }
    for (int c = 0; c < P; c++) if (!(cm >> c & 1)) {
        int s = L[r][c];
        if (sm >> s & 1) continue;
        find_trans(r + 1, cm | 1 << c, sm | 1 << s, mask | 1ULL << (r * P + c));
    }
}

static unsigned char cls[5][NP];
static u64 tr2[4096]; static int ntr2;   /* gemeinsame Transversalen von L und M */
static u64 sel2[P];

static void cover2(int depth, u64 used) {
    if (depth == P) {
        for (int t = 0; t < P; t++) for (int i = 0; i < NP; i++) if (sel2[t] >> i & 1) cls[4][i] = t;
        int c = cyc_count(5, (const unsigned char (*)[NP])cls);
        int v = 31 - rank_mod7(5, (const unsigned char (*)[NP])cls);
        h5[c][v]++; n5++;
        return;
    }
    int cell = __builtin_ctzll(~used);
    for (int t = 0; t < ntr2; t++) if ((tr2[t] >> cell & 1) && !(tr2[t] & used)) {
        sel2[depth] = tr2[t];
        cover2(depth + 1, used | tr2[t]);
    }
}

static u64 sel[P];
static void cover(int depth, u64 used) {
    if (depth == P) {
        /* M: Symbol t auf Transversale t */
        for (int t = 0; t < P; t++) for (int i = 0; i < NP; i++) if (sel[t] >> i & 1) cls[3][i] = t;
        int c = cyc_count(4, (const unsigned char (*)[NP])cls);
        int v = 25 - rank_mod7(4, (const unsigned char (*)[NP])cls);
        if (dump && !h4[c][v]) {
            fprintf(dump, "# 4-Netz, zyklische Tripel %d, v %d\n", c, v);
            for (int j = 0; j < 4; j++) { for (int i = 0; i < NP; i++) fprintf(dump, "%d", cls[j][i]); fprintf(dump, "\n"); }
        }
        h4[c][v]++; n4++;
        /* gemeinsame Transversalen von L und M: Transversalen von L, die jede gewaehlte Transversale einmal treffen */
        ntr2 = 0;
        for (int t = 0; t < ntr; t++) {
            int ok = 1;
            for (int s = 0; s < P && ok; s++) if (__builtin_popcountll(tr[t] & sel[s]) != 1) ok = 0;
            if (ok) tr2[ntr2++] = tr[t];
        }
        if (ntr2 >= P) cover2(0, 0);
        return;
    }
    int cell = __builtin_ctzll(~used);
    for (int t = 0; t < ntr; t++) if ((tr[t] >> cell & 1) && !(tr[t] & used)) {
        sel[depth] = tr[t];
        cover(depth + 1, used | tr[t]);
    }
}

static void process(void) {
    n_red++;
    ntr = 0;
    find_trans(0, 0, 0, 0);
    if (ntr < P) return;
    n_with_trans++;
    for (int r = 0; r < P; r++) for (int c = 0; c < P; c++) {
        cls[0][r * P + c] = r; cls[1][r * P + c] = c; cls[2][r * P + c] = L[r][c];
    }
    cover(0, 0);
}

static void fill(int r, int c) {
    if (limit >= 0 && (long)n_red >= limit) return;
    if (r == P) { process(); return; }
    int nr = r, nc = c + 1;
    if (nc == P) { nr = r + 1; nc = 1; }
    int avail = ~(rowmask[r] | colmask[c]) & 0x7f;
    while (avail) {
        int s = __builtin_ctz(avail); avail &= avail - 1;
        if (r == 1 && c == 1 && want11 >= 0 && s != want11) continue;
        L[r][c] = s; rowmask[r] |= 1 << s; colmask[c] |= 1 << s;
        fill(nr, nc);
        rowmask[r] &= ~(1 << s); colmask[c] &= ~(1 << s);
    }
}

int main(int argc, char **argv) {
    if (argc > 1) limit = atol(argv[1]);
    if (argc > 2) want11 = atoi(argv[2]);
    if (argc > 3) dump = fopen(argv[3], "w");
    for (int i = 0; i < P; i++) {
        L[0][i] = i; L[i][0] = i;
        rowmask[i] = 1 << i; colmask[i] = 1 << i;
    }
    rowmask[0] = 0x7f;
    fill(1, 1);
    if (dump) fclose(dump);
    printf("reduzierte Quadrate: %llu\n", n_red);
    printf("davon mit mindestens 7 Transversalen: %llu\n", n_with_trans);
    printf("4-Netze (L reduziert, mit Vielfachheit): %llu\n", n4);
    printf("zyklische Tripel | v | Anzahl\n");
    for (int c = 0; c < 5; c++) for (int v = 0; v < 8; v++) if (h4[c][v]) printf("4-Netz | %d | %d | %llu\n", c, v, h4[c][v]);
    printf("5-Netze (mit Vielfachheit): %llu\n", n5);
    for (int c = 0; c < 11; c++) for (int v = 0; v < 16; v++) if (h5[c][v]) printf("5-Netz | %d | %d | %llu\n", c, v, h5[c][v]);
    return 0;
}
