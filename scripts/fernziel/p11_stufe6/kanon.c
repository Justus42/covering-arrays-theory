/* kanon.c -- Kanonische Form von (5, p^3, 3)-Codes mit Translation tau = +w unter dem Normalisator von <tau>
 * (Translationen, gemeinsamer Skalar auf den verschobenen Spalten, Spaltenpermutationen, die w festhalten,
 * bei Gewicht 4 beliebige Umbenennung der Symbole in Spalte 0). Zwei Codes mit gleicher Form sind aequivalent;
 * verschiedene Formen schliessen Aequivalenz unter der vollen Gruppe nicht aus.
 * Eingabe (stdin): Zeilen "L cyc r1 r2 ..." (Vertreter wie translation.c). Ausgabe je Zeile: Index und Hash
 * der kanonischen Form (FNV-1a, 64 bit) sowie die kanonische Punktliste.
 * Aufruf: kanon p w < loesungen
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int P, W, wv[5], perms[120][5], nPerm;
static int mod(int a) { a %= P; return a < 0 ? a + P : a; }
static void rowWord(int r, int *x) { int a = r / (P*P*P), b = r / (P*P) % P, c = r / P % P, d = r % P;
    if (W == 5) { x[0] = 0; x[1] = a; x[2] = b; x[3] = c; x[4] = d; } else { x[0] = a; x[1] = 0; x[2] = b; x[3] = c; x[4] = d; } }
static int cmpint(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }
static int cmpset(const void *a, const void *b) { return memcmp(a, b, sizeof(int) * 11); }
int main(int argc, char **argv) {
    P = atoi(argv[1]); W = atoi(argv[2]);
    for (int i = 0; i < 5; i++) wv[i] = (W == 5 || i > 0);
    int q[5]; nPerm = 0;
    for (q[0] = 0; q[0] < 5; q[0]++) for (q[1] = 0; q[1] < 5; q[1]++) for (q[2] = 0; q[2] < 5; q[2]++) for (q[3] = 0; q[3] < 5; q[3]++) {
        q[4] = 10 - q[0] - q[1] - q[2] - q[3]; int u = 0, ok = 1;
        for (int k = 0; k < 5; k++) { if (q[k] < 0 || q[k] > 4 || (u >> q[k] & 1)) { ok = 0; break; } u |= 1 << q[k]; }
        if (ok && (W == 5 || q[0] == 0)) memcpy(perms[nPerm++], q, sizeof q); }
    char line[1 << 16]; int idx = 0, NP = P * P;
    int (*pts)[5] = malloc(sizeof(int[5]) * NP); int *best = malloc(sizeof(int) * NP), *cur = malloc(sizeof(int) * NP);
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] != 'L') continue;
        char *s = line + 2; int n = 0, cyc = (int)strtol(s, &s, 10);
        while (n < NP) { int r = (int)strtol(s, &s, 10); rowWord(r, pts[n++]); }
        int have = 0;
        for (int o = 0; o < NP; o++) for (int g = 0; g < nPerm; g++) for (int m = 1; m < P; m++) {
            int col[32], ncol = 0; for (int i = 0; i < 32; i++) col[i] = -1;
            int tmp[121][5];
            for (int k = 0; k < NP; k++) { int c[5], d[5];
                for (int i = 0; i < 5; i++) c[i] = pts[k][i] - pts[o][i];       /* Translation: Ursprung o */
                for (int i = 0; i < 5; i++) d[perms[g][i]] = c[i];
                for (int i = 0; i < 5; i++) d[i] = mod(wv[i] ? d[i] * m : d[i]);
                int sft = W == 5 ? d[0] : d[1]; for (int i = 0; i < 5; i++) d[i] = mod(d[i] - sft * wv[i]);
                memcpy(tmp[k], d, sizeof d); }
            if (W == 5) {
                for (int k = 0; k < NP; k++) cur[k] = ((tmp[k][1] * P + tmp[k][2]) * P + tmp[k][3]) * P + tmp[k][4];
                qsort(cur, NP, sizeof(int), cmpint);
            } else {   /* Klassen nach Spalte 0, jede Klasse sortiert, Klassen sortiert */
                int sets[11][11], cnt[11]; memset(cnt, 0, sizeof cnt);
                for (int k = 0; k < NP; k++) { int x = tmp[k][0]; if (col[x] < 0) col[x] = ncol++;
                    sets[col[x]][cnt[col[x]]++] = (tmp[k][2] * P + tmp[k][3]) * P + tmp[k][4]; }
                for (int x = 0; x < P; x++) qsort(sets[x], P, sizeof(int), cmpint);
                qsort(sets, P, sizeof(int) * 11, cmpset);
                for (int x = 0; x < P; x++) for (int y = 0; y < P; y++) cur[x * P + y] = sets[x][y];
            }
            if (!have || memcmp(cur, best, sizeof(int) * NP) < 0) { memcpy(best, cur, sizeof(int) * NP); have = 1; }
        }
        uint64_t h = 1469598103934665603ULL; for (int k = 0; k < NP; k++) { h ^= (uint64_t)best[k]; h *= 1099511628211ULL; }
        printf("%d %d %016llx", idx++, cyc, (unsigned long long)h);
        for (int k = 0; k < NP; k++) printf(" %d", best[k]); printf("\n");
    }
    return 0;
}
