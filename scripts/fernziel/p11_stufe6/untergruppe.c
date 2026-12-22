/* untergruppe.c -- (5, p^3, 3)-Codes mit Translation tau = +(1,1,1,1,1) (Gewicht 5), die zusaetzlich
 * unter einer Untergruppe H des Normalisators von <tau> invariant sind. Teilergebnis fuer den
 * Gewichtsfall 5, dessen volle Suche zu gross ist (siehe Dokument).
 *   H = zykel : zyklische Vertauschung der Spalten 0->1->2->3->4 (Ordnung 5)
 *   H = mul:m : c -> m c (Ordnung von m in F_p^*)
 * Punkte = Bahnen von tau (Vertreter c_0 = 0), Zeilen = H-Bahnen von Punkten (in sich vertraeglich),
 * Items wie in translation.c. Der Nullpunkt ist der einzige H-Fixpunkt und liegt in jeder Loesung
 * (|D| = p^2 = 1 mod |H| fuer |H| = 5, 2, 10 und p = 11), er wird erzwungen. Keine weitere Symmetriebrechung.
 * Aufruf: untergruppe p H modus [zeitlimit_s]   modus: zaehl | schaetz:S:seed
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <stdint.h>

static int P, NPT, NI, NROW;
static int T3[10][3];
static int ptWord[20000][5], ptItem[20000][10];
static int rowPts[20000][10], rowNP[20000];
static int *L_, *R_, *U_, *D_, *C_, *RW, *S_, nNodes, rowFirst[20000];
static int mod(int a) { a %= P; return a < 0 ? a + P : a; }
static int ptOf(const int *c) { int s = c[0], d[5]; for (int i = 0; i < 5; i++) d[i] = mod(c[i] - s); return ((d[1] * P + d[2]) * P + d[3]) * P + d[4]; }
static int itemOf(int t, const int *c) { int a = c[T3[t][0]], b = c[T3[t][1]], d = c[T3[t][2]]; return t * P * P + mod(b - a) * P + mod(d - a); }
static void cover(int c) { L_[R_[c]] = L_[c]; R_[L_[c]] = R_[c];
    for (int i = D_[c]; i != c; i = D_[i]) for (int j = R_[i]; j != i; j = R_[j]) { U_[D_[j]] = U_[j]; D_[U_[j]] = D_[j]; S_[C_[j]]--; } }
static void uncover(int c) { for (int i = U_[c]; i != c; i = U_[i]) for (int j = L_[i]; j != i; j = L_[j]) { S_[C_[j]]++; U_[D_[j]] = j; D_[U_[j]] = j; }
    L_[R_[c]] = c; R_[L_[c]] = c; }
static void selectRow(int r) { int x = rowFirst[r]; cover(C_[x]); for (int j = R_[x]; j != x; j = R_[j]) cover(C_[j]); }

static int chosen[200], depth; static int code[1331 * 30][5], nCode;
static int isGroupSq(int Lsq[][32]) {
    int inv0[32], Q[32][32], byImg0[32];
    for (int y = 0; y < P; y++) inv0[Lsq[0][y]] = y;
    for (int x = 0; x < P; x++) for (int s = 0; s < P; s++) Q[x][s] = Lsq[x][inv0[s]];
    for (int x = 0; x < P; x++) byImg0[Q[x][0]] = x;
    for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) { int x = byImg0[Q[a][Q[b][0]]];
        for (int s = 0; s < P; s++) if (Q[a][Q[b][s]] != Q[x][s]) return 0; }
    return 1;
}
static int countCyclic(void) {
    nCode = 0;
    for (int k = 0; k < depth; k++) for (int q = 0; q < rowNP[chosen[k]]; q++) for (int t = 0; t < P; t++) {
        for (int i = 0; i < 5; i++) code[nCode][i] = mod(ptWord[rowPts[chosen[k]][q]][i] + t); nCode++; }
    int cyc = 0; static int Lsq[32][32];
    for (int i = 0; i < 5; i++) { int rest[4], m = 0; for (int j = 0; j < 5; j++) if (j != i) rest[m++] = j;
        for (int a = 0; a < P; a++) for (int x = 0; x < 4; x++) {
            int tr[3], mm = 0; for (int j = 0; j < 4; j++) if (j != x) tr[mm++] = rest[j];
            for (int q = 0; q < nCode; q++) if (code[q][i] == a) Lsq[code[q][tr[0]]][code[q][tr[1]]] = code[q][tr[2]];
            cyc += isGroupSq(Lsq); } }
    return cyc;
}
static long long nodes, sols, acyc; static int hist[1000]; static double tLimit; static clock_t t0; static int timedOut;
static uint64_t rng = 88172645463325252ULL;
static uint64_t xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static int pickBest(void) { int best = -1, bs = 1 << 30;
    for (int c = R_[0]; c != 0; c = R_[c]) if (S_[c] < bs) { bs = S_[c]; best = c; if (!bs) break; }
    return bs ? best : -1; }
static void leaf(void) { sols++; int c = countCyclic(); if (c < 1000) hist[c]++; if (!c) { acyc++;
    printf("L 0"); for (int k = 0; k < depth; k++) for (int q = 0; q < rowNP[chosen[k]]; q++) printf(" %d", rowPts[chosen[k]][q]); printf("\n"); fflush(stdout); } }
static void search(void) {
    nodes++;
    if ((nodes & 0xFFFF) == 0 && tLimit > 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > tLimit) timedOut = 1;
    if (timedOut) return;
    if (R_[0] == 0) { leaf(); return; }
    int best = pickBest(); if (best < 0) return;
    cover(best);
    for (int i = D_[best]; i != best; i = D_[i]) {
        for (int j = R_[i]; j != i; j = R_[j]) cover(C_[j]);
        chosen[depth++] = RW[i]; search(); depth--;
        for (int j = L_[i]; j != i; j = L_[j]) uncover(C_[j]);
    }
    uncover(best);
}
static double eN, eL, eA;
static void estimate(double w) {
    eN += w;
    if (R_[0] == 0) { eL += w; if (!countCyclic()) eA += w; return; }
    int best = pickBest(); if (best < 0) return;
    int nc = S_[best], pick = xr() % nc, i = D_[best]; while (pick--) i = D_[i];
    cover(best); for (int j = R_[i]; j != i; j = R_[j]) cover(C_[j]);
    chosen[depth++] = RW[i]; estimate(w * nc); depth--;
    for (int j = L_[i]; j != i; j = L_[j]) uncover(C_[j]); uncover(best);
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: untergruppe p H modus [zeitlimit]\n"); return 2; }
    P = atoi(argv[1]); NPT = P * P * P * P; NI = 10 * P * P;
    int t = 0; for (int a = 0; a < 5; a++) for (int b = a + 1; b < 5; b++) for (int c = b + 1; c < 5; c++) { T3[t][0] = a; T3[t][1] = b; T3[t][2] = c; t++; }
    for (int r = 0; r < NPT; r++) { int *x = ptWord[r]; x[0] = 0; x[1] = r / (P * P * P); x[2] = r / (P * P) % P; x[3] = r / P % P; x[4] = r % P;
        for (int k = 0; k < 10; k++) ptItem[r][k] = itemOf(k, x); }
    int isShift = !strcmp(argv[2], "zykel"), m = isShift ? 1 : atoi(argv[2] + 4);
    int *img = malloc(sizeof(int) * NPT);
    for (int r = 0; r < NPT; r++) { int c[5];
        if (isShift) for (int i = 0; i < 5; i++) c[(i + 1) % 5] = ptWord[r][i];
        else for (int i = 0; i < 5; i++) c[i] = ptWord[r][i] * m % P;
        img[r] = ptOf(c); }
    int *seen = calloc(NPT, sizeof(int)); NROW = 0; int bad = 0, maxo = 0;
    for (int r = 0; r < NPT; r++) { if (seen[r]) continue;
        int pts[64], n = 0, x = r; do { pts[n++] = x; seen[x] = 1; x = img[x]; } while (x != r);
        int ok = 1; for (int a = 0; a < n && ok; a++) for (int b = a + 1; b < n && ok; b++) for (int k = 0; k < 10; k++) if (ptItem[pts[a]][k] == ptItem[pts[b]][k]) ok = 0;
        if (!ok) { bad++; continue; }
        memcpy(rowPts[NROW], pts, sizeof(int) * n); rowNP[NROW++] = n; if (n > maxo) maxo = n; }
    int tot = 1 + NI + NROW * 10 * maxo;
    L_ = malloc(sizeof(int) * tot); R_ = malloc(sizeof(int) * tot); U_ = malloc(sizeof(int) * tot); D_ = malloc(sizeof(int) * tot);
    C_ = malloc(sizeof(int) * tot); RW = malloc(sizeof(int) * tot); S_ = calloc(NI + 1, sizeof(int));
    for (int i = 0; i <= NI; i++) { L_[i] = i - 1; R_[i] = i + 1; U_[i] = D_[i] = C_[i] = i; } L_[0] = NI; R_[NI] = 0; nNodes = NI + 1;
    for (int r = 0; r < NROW; r++) { int first = -1;
        for (int q = 0; q < rowNP[r]; q++) for (int k = 0; k < 10; k++) { int c = ptItem[rowPts[r][q]][k] + 1, x = nNodes++;
            C_[x] = c; RW[x] = r; U_[x] = U_[c]; D_[x] = c; D_[U_[c]] = x; U_[c] = x; S_[c]++;
            if (first < 0) { first = x; L_[x] = R_[x] = x; } else { L_[x] = L_[first]; R_[x] = first; R_[L_[first]] = x; L_[first] = x; } }
        rowFirst[r] = first; }
    printf("p = %d, H = %s, Zeilen (H-Bahnen, vertraeglich) %d, unvertraegliche Bahnen %d\n", P, argv[2], NROW, bad);
    int zero = -1; for (int r = 0; r < NROW; r++) if (rowNP[r] == 1 && rowPts[r][0] == 0) zero = r;
    selectRow(zero); chosen[depth++] = zero;
    tLimit = argc >= 5 ? atof(argv[4]) : 0; t0 = clock();
    if (!strncmp(argv[3], "schaetz", 7)) { int S = atoi(argv[3] + 8); const char *q = strchr(argv[3] + 8, ':');
        rng ^= (uint64_t)(q ? atoll(q + 1) : 1) * 0x9E3779B97F4A7C15ULL;
        for (int s = 0; s < S; s++) estimate(1.0);
        printf("Schaetzung (%d Pfade): Knoten %.3e, Loesungen %.3e, zyklenfrei %.3e\n", S, eN / S, eL / S, eA / S);
    } else { search();
        printf("Knoten %lld, Loesungen %lld, zyklenfrei %lld, %.1f s%s\n", nodes, sols, acyc, (double)(clock() - t0) / CLOCKS_PER_SEC, timedOut ? " ZEITLIMIT (unvollstaendig)" : "");
        printf("Verteilung zyklische Tripel:"); for (int c = 0; c < 1000; c++) if (hist[c]) printf(" %d:%d", c, hist[c]); printf("\n"); }
    return 0;
}
