/* ohne_symmetrie.c -- Kosten einer Suche nach allen (5, p^3, 3)-Codes ohne Symmetrieannahme.
 * Exakte Ueberdeckung: Zeilen = alle p^5 Woerter, Items = (T, c_T) fuer die zehn 3-Mengen T (10 p^3).
 * Symmetriebrechung: Nullwort erzwungen; je Spalte darf ein noch unbenutztes Symbol nur das kleinste
 * unbenutzte sein (Symbolvertauschungen je Spalte). Spaltenvertauschungen werden nicht genutzt.
 * Modus: zaehl (vollstaendig, nur kleine p) oder schaetz:S:seed (Knuth-Schaetzer, S Zufallspfade, MRV).
 * Aufruf: ohne_symmetrie p modus
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int P, NR, NI, T3[10][3];
static int *L_, *R_, *U_, *D_, *C_, *RW, *S_, *first, (*word)[5];
static int used[5][32];
static void cover(int c) { L_[R_[c]] = L_[c]; R_[L_[c]] = R_[c];
    for (int i = D_[c]; i != c; i = D_[i]) for (int j = R_[i]; j != i; j = R_[j]) { U_[D_[j]] = U_[j]; D_[U_[j]] = D_[j]; S_[C_[j]]--; } }
static void uncover(int c) { for (int i = U_[c]; i != c; i = U_[i]) for (int j = L_[i]; j != i; j = L_[j]) { S_[C_[j]]++; U_[D_[j]] = j; D_[U_[j]] = j; }
    L_[R_[c]] = c; R_[L_[c]] = c; }
static int allowed(int r) { for (int i = 0; i < 5; i++) { int x = word[r][i]; if (used[i][x]) continue;
    for (int y = 0; y < x; y++) if (!used[i][y]) return 0; } return 1; }
static void use(int r, int d) { for (int i = 0; i < 5; i++) used[i][word[r][i]] += d; }
static uint64_t rng = 88172645463325252ULL;
static uint64_t xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static double eN, eL; static long long nodes, sols;
static int pick(void) { int best = -1, bs = 1 << 30; for (int c = R_[0]; c != 0; c = R_[c]) if (S_[c] < bs) { bs = S_[c]; best = c; if (!bs) break; } return bs ? best : -1; }
static void est(double w) {
    eN += w; if (R_[0] == 0) { eL += w; return; }
    int c = pick(); if (c < 0) return;
    static int cand[1 << 16]; int nc = 0;
    for (int i = D_[c]; i != c; i = D_[i]) if (allowed(RW[i])) cand[nc++] = i;
    if (!nc) return;
    int i = cand[xr() % nc];
    cover(c); for (int j = R_[i]; j != i; j = R_[j]) cover(C_[j]); use(RW[i], 1);
    est(w * nc);
    use(RW[i], -1); for (int j = L_[i]; j != i; j = L_[j]) uncover(C_[j]); uncover(c);
}
static void search(void) {
    nodes++; if (R_[0] == 0) { sols++; return; }
    int c = pick(); if (c < 0) return;
    cover(c);
    for (int i = D_[c]; i != c; i = D_[i]) { if (!allowed(RW[i])) continue;
        for (int j = R_[i]; j != i; j = R_[j]) cover(C_[j]); use(RW[i], 1);
        search();
        use(RW[i], -1); for (int j = L_[i]; j != i; j = L_[j]) uncover(C_[j]); }
    uncover(c);
}
int main(int argc, char **argv) {
    P = atoi(argv[1]); NR = P * P * P * P * P; NI = 10 * P * P * P;
    int t = 0; for (int a = 0; a < 5; a++) for (int b = a + 1; b < 5; b++) for (int c = b + 1; c < 5; c++) { T3[t][0] = a; T3[t][1] = b; T3[t][2] = c; t++; }
    int tot = 1 + NI + NR * 10;
    L_ = malloc(4L * tot); R_ = malloc(4L * tot); U_ = malloc(4L * tot); D_ = malloc(4L * tot); C_ = malloc(4L * tot); RW = malloc(4L * tot);
    S_ = calloc(NI + 1, 4); first = malloc(4L * NR); word = malloc(sizeof(int[5]) * NR);
    for (int i = 0; i <= NI; i++) { L_[i] = i - 1; R_[i] = i + 1; U_[i] = D_[i] = C_[i] = i; } L_[0] = NI; R_[NI] = 0;
    int nn = NI + 1;
    for (int r = 0; r < NR; r++) { int x = r; for (int i = 4; i >= 0; i--) { word[r][i] = x % P; x /= P; }
        int f = -1;
        for (int k = 0; k < 10; k++) { int c = 1 + k * P * P * P + (word[r][T3[k][0]] * P + word[r][T3[k][1]]) * P + word[r][T3[k][2]], x2 = nn++;
            C_[x2] = c; RW[x2] = r; U_[x2] = U_[c]; D_[x2] = c; D_[U_[c]] = x2; U_[c] = x2; S_[c]++;
            if (f < 0) { f = x2; L_[x2] = R_[x2] = x2; } else { L_[x2] = L_[f]; R_[x2] = f; R_[L_[f]] = x2; L_[f] = x2; } }
        first[r] = f; }
    /* Nullwort erzwingen */
    { int x = first[0]; cover(C_[x]); for (int j = R_[x]; j != x; j = R_[j]) cover(C_[j]); use(0, 1); }
    if (!strncmp(argv[2], "schaetz", 7)) { int S = atoi(argv[2] + 8); const char *q = strchr(argv[2] + 8, ':');
        rng ^= (uint64_t)(q ? atoll(q + 1) : 1) * 0x9E3779B97F4A7C15ULL;
        for (int s = 0; s < S; s++) est(1.0);
        printf("p = %d, ohne Symmetrieannahme, Knuth-Schaetzer (%d Pfade): Knoten %.3e, Loesungen %.3e\n", P, S, eN / S, eL / S);
    } else { search(); printf("p = %d, ohne Symmetrieannahme, vollstaendig: Knoten %lld, Loesungen %lld\n", P, nodes, sols); }
    return 0;
}
