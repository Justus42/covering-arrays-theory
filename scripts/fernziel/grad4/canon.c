/* Kanonische Bahncodes fuer Multimengen von hoechstens 4 Punkten in
 * H = {x in F_q^(q+1) : sum x = 0} unter G = Translationen x (S_(q+1) x F_q^* x Gal).
 *
 * Eingabe: Tupel von Punktindizes (Laenge 4, -1 = leer).  Modus bin = 1: gleiche Punkte
 * werden zusammengelegt (Mengen, 0/1-Fall); bin = 0: Multimengen (reeller Fall).
 * Code: m in den Bits ab 58, darunter das lexikographische Minimum der sortierten
 * Zeilenvektoren der Differenzmatrix ueber alle Wahlen (Basis, Reihenfolge, Skalar, Galois).
 * Die Zeilen (Koordinaten) sortieren heisst S_(q+1) herausteilen; Basis heisst Translation.
 *
 * Uebersetzen: gcc -O2 -shared -fPIC -o canon.so canon.c
 */
#include <stdint.h>

static int Q, NC;              /* q, q+1 Koordinaten */
static int ADD[8][8], NEG[8];
static int MAPS[16][8], NMAPS; /* c -> a*phi(c) */
static const int *PTS;         /* n x (q+1) volle Koordinaten */

void setup(int q, const int *add, const int *neg, const int *maps, int nmaps, const int *pts) {
    Q = q; NC = q + 1; NMAPS = nmaps; PTS = pts;
    for (int a = 0; a < q; a++) { NEG[a] = neg[a]; for (int b = 0; b < q; b++) ADD[a][b] = add[a * q + b]; }
    for (int m = 0; m < nmaps; m++) for (int c = 0; c < q; c++) MAPS[m][c] = maps[m * q + c];
}

static const int PERM3[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};

static uint64_t canon_one(const int *tup, int bin) {
    int p[4], m = 0;
    for (int i = 0; i < 4; i++) {
        if (tup[i] < 0) continue;
        if (bin) { int dup = 0; for (int j = 0; j < m; j++) if (p[j] == tup[i]) dup = 1; if (dup) continue; }
        p[m++] = tup[i];
    }
    if (m <= 1) return (uint64_t)m << 58;
    uint64_t best = UINT64_MAX;
    int diff[3][8];
    for (int b = 0; b < m; b++) {
        int others[3], no = 0;
        for (int i = 0; i < m; i++) if (i != b) others[no++] = p[i];
        for (int i = 0; i < no; i++)
            for (int c = 0; c < NC; c++)
                diff[i][c] = ADD[PTS[others[i] * NC + c]][NEG[PTS[p[b] * NC + c]]];
        int nperm = (no == 1) ? 1 : (no == 2 ? 2 : 6);
        for (int pi = 0; pi < nperm; pi++) {
            int ord[3];
            if (no == 1) ord[0] = 0;
            else if (no == 2) { ord[0] = pi; ord[1] = 1 - pi; }
            else { ord[0] = PERM3[pi][0]; ord[1] = PERM3[pi][1]; ord[2] = PERM3[pi][2]; }
            for (int mp = 0; mp < NMAPS; mp++) {
                uint64_t rows[8];
                for (int c = 0; c < NC; c++) {
                    uint64_t r = 0;
                    for (int i = 0; i < no; i++) r = r * Q + MAPS[mp][diff[ord[i]][c]];
                    rows[c] = r;
                }
                for (int i = 1; i < NC; i++) {   /* Einfuegesortieren */
                    uint64_t v = rows[i]; int j = i - 1;
                    while (j >= 0 && rows[j] > v) { rows[j + 1] = rows[j]; j--; }
                    rows[j + 1] = v;
                }
                uint64_t base = 1; for (int i = 0; i < no; i++) base *= Q;
                uint64_t code = 0;
                for (int c = 0; c < NC; c++) code = code * base + rows[c];
                if (code < best) best = code;
            }
        }
    }
    return ((uint64_t)m << 58) | best;
}

void canon_many(const int *tups, int64_t cnt, int bin, uint64_t *out) {
    for (int64_t i = 0; i < cnt; i++) out[i] = canon_one(tups + 4 * i, bin);
}
