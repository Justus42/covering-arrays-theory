/* klass81.c -- Satz W fuer ALLE planaren DO-Funktionen auf F_3^4 (alle kommutativen Halbkoerper der Ordnung 81).
 *
 * Planare homogene quadratische Q: F_3^4 -> F_3^4 <-> 4-dim. Teilraeume A von Sym_4(F_3), deren Elemente ausser 0
 * alle nichtsingulaer sind (A_c = Gram-Matrix der Form c.Q).  Satz W ist invariant unter Q -> E Q P (E, P linear
 * bijektiv), d.h. unter Kongruenz A -> P^T A P und Basiswechsel in A.  Jeder solche Teilraum enthaelt ein Element mit
 * Quadrat-Determinante (genau die Haelfte der c liefert hyperbolische c.Q, siehe Bericht), also nach Kongruenz I.
 * Aufzaehlung: A1 = I; A2 durchlaeuft Vertreter der Buescheln <I,A2> unter O(I) (Kongruenz mit P^T P = I, dazu
 * A2 -> s A2 + c I); A3, A4 je minimaler Vertreter ihrer Nebenklasse, alle neuen Elemente nichtsingulaer.
 * Jeder gefundene Teilraum (zeilenreduzierte Basis, ohne Doppelte) wird mit der Satz-W-Suche geprueft:
 * M(e_0) = 0 (eine Nebenklasse von S je M), Tiefensuche ueber M(e_1..e_3), Paare {x, x+d} muessen disjunkt sein.
 * Ausgabe: Zahl der Teilraeume, Funde, Invarianten (Ordnungen der Idealisatoren I_l, I_r der Spreizmenge).
 * Nur Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define NS 59049
static int EI[10], EJ[10];
static unsigned char NONSING[NS];
static int P3[11];
static int md(int a) { a %= 3; return a < 0 ? a + 3 : a; }
static void idx2m(int id, int m[4][4]) { for (int e = 0; e < 10; e++) { int v = id % 3; id /= 3; m[EI[e]][EJ[e]] = m[EJ[e]][EI[e]] = v; } }
static int m2idx(int m[4][4]) { int id = 0; for (int e = 9; e >= 0; e--) id = id * 3 + md(m[EI[e]][EJ[e]]); return id; }
static int det3(int a[4][4], int r0, int r1, int r2, int c0, int c1, int c2) {
    return a[r0][c0] * (a[r1][c1] * a[r2][c2] - a[r1][c2] * a[r2][c1]) - a[r0][c1] * (a[r1][c0] * a[r2][c2] - a[r1][c2] * a[r2][c0])
         + a[r0][c2] * (a[r1][c0] * a[r2][c1] - a[r1][c1] * a[r2][c0]); }
static int det4(int a[4][4]) {
    return md(a[0][0] * det3(a, 1, 2, 3, 1, 2, 3) - a[0][1] * det3(a, 1, 2, 3, 0, 2, 3) + a[0][2] * det3(a, 1, 2, 3, 0, 1, 3) - a[0][3] * det3(a, 1, 2, 3, 0, 1, 2)); }
static int addi_langsam(int a, int b, int s) { int r = 0; for (int e = 0; e < 10; e++) { r += md(a % 3 + s * (b % 3)) * P3[e]; a /= 3; b /= 3; } return r; }
static int HA[3][243][243]; /* a + s*b auf 5 Ziffern */
static void init_ha(void) { for (int s = 0; s < 3; s++) for (int a = 0; a < 243; a++) for (int b = 0; b < 243; b++) { int r = 0, x = a, y = b, pw = 1;
    for (int e = 0; e < 5; e++) { r += md(x % 3 + s * (y % 3)) * pw; x /= 3; y /= 3; pw *= 3; } HA[s][a][b] = r; } }
static inline int addi(int a, int b, int s) { return HA[s][a % 243][b % 243] + 243 * HA[s][a / 243][b / 243]; }

/* O(I) */
static int NO = 0; static int (*OG)[4][4];
static void build_O(void) {
    int vec[81][4], nv = 0;
    for (int x = 0; x < 81; x++) { int v[4], y = x; for (int i = 0; i < 4; i++) { v[i] = y % 3; y /= 3; }
        if (md(v[0] * v[0] + v[1] * v[1] + v[2] * v[2] + v[3] * v[3]) == 1) { memcpy(vec[nv], v, sizeof v); nv++; } }
    OG = malloc(sizeof(int[4][4]) * 2000);
    for (int a = 0; a < nv; a++) for (int b = 0; b < nv; b++) { int *u = vec[a], *v = vec[b];
        if (md(u[0]*v[0]+u[1]*v[1]+u[2]*v[2]+u[3]*v[3])) continue;
        for (int c = 0; c < nv; c++) { int *w = vec[c];
            if (md(u[0]*w[0]+u[1]*w[1]+u[2]*w[2]+u[3]*w[3]) || md(v[0]*w[0]+v[1]*w[1]+v[2]*w[2]+v[3]*w[3])) continue;
            for (int d = 0; d < nv; d++) { int *z = vec[d];
                if (md(u[0]*z[0]+u[1]*z[1]+u[2]*z[2]+u[3]*z[3]) || md(v[0]*z[0]+v[1]*z[1]+v[2]*z[2]+v[3]*z[3]) || md(w[0]*z[0]+w[1]*z[1]+w[2]*z[2]+w[3]*z[3])) continue;
                for (int i = 0; i < 4; i++) { OG[NO][i][0] = u[i]; OG[NO][i][1] = v[i]; OG[NO][i][2] = w[i]; OG[NO][i][3] = z[i]; }
                NO++; } } }
}
static int congr(int id, int P[4][4]) { int a[4][4], t[4][4], r[4][4]; idx2m(id, a);
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) { int s = 0; for (int k = 0; k < 4; k++) s += a[i][k] * P[k][j]; t[i][j] = s; }
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) { int s = 0; for (int k = 0; k < 4; k++) s += P[k][i] * t[k][j]; r[i][j] = md(s); }
    return m2idx(r); }

/* ---- Satz-W-Suche fuer einen Teilraum ---- */
static int ADD[81][81], NEG[81], BT[81][81], QV[81], INV[81][81];
static int vadd(int a, int b) { int r = 0, p = 1; for (int i = 0; i < 4; i++) { r += ((a % 3 + b % 3) % 3) * p; a /= 3; b /= 3; p *= 3; } return r; }
static int used[81], Mv[81]; static long knoten, funde; static int fund[64][4], nf;
static int setze(int i, int m, int *stack) {
    int base = P3[i], ns = 0;
    for (int u = 0; u < base; u++) { int d = u + base; int mu = ADD[Mv[u]][m];
        int w = NEG[ADD[QV[d]][mu]]; int x = INV[d][w], y = ADD[x][d];
        if (used[x] || used[y]) { for (int s = 0; s < ns; s++) used[stack[s]] = 0; return -1; }
        used[x] = used[y] = 1; stack[ns++] = x; stack[ns++] = y; }
    for (int u = 0; u < base; u++) { Mv[u + base] = ADD[Mv[u]][m]; Mv[u + 2 * base] = ADD[Mv[u + base]][m]; }
    return ns;
}
static int MB[4];
static void tiefe(int i) {
    if (i == 4) { if (nf < 64) memcpy(fund[nf], MB, sizeof MB); nf++; funde++; return; }
    int stack[64];
    for (int m = 0; m < 81; m++) { knoten++; int ns = setze(i, m, stack); if (ns < 0) continue; MB[i] = m; tiefe(i + 1);
        for (int s = 0; s < ns; s++) used[stack[s]] = 0; }
}
static int fasern_ok(int *mb) { int cnt[81] = {0}, e = 0, ok = 1;
    for (int x = 0; x < 81; x++) { int r = 0, y = x; for (int t = 0; t < 4; t++) { int c = y % 3; y /= 3; for (int k = 0; k < c; k++) r = ADD[r][mb[t]]; } cnt[ADD[QV[x]][r]]++; }
    for (int v = 0; v < 81; v++) { if (cnt[v] > 2) ok = 0; if (cnt[v] == 1) e++; } return ok && e == 1; }
/* Idealisatoren der Spreizmenge {L_c}, L_c(x) = B(x,c): Dimension des Loesungsraums (wie wsuche.c) */
static int ideal_dim(int rechts) {
    int n = 4, p = 3, N = 2 * n * n, R = n * n * n, L[4][4][4], rang = 0;
    for (int i = 0; i < n; i++) for (int t = 0; t < n; t++) { int v = BT[P3[t]][P3[i]]; for (int s = 0; s < n; s++) { L[i][s][t] = v % p; v /= p; } }
    static int E[64][32]; memset(E, 0, sizeof E);
    for (int i = 0; i < n; i++) for (int s = 0; s < n; s++) for (int t = 0; t < n; t++) { int *z = E[(i * n + s) * n + t];
        for (int u = 0; u < n; u++) { if (!rechts) z[s * n + u] = (z[s * n + u] + L[i][u][t]) % p; else z[u * n + t] = (z[u * n + t] + L[i][s][u]) % p; }
        for (int j = 0; j < n; j++) z[n * n + i * n + j] = (p - L[j][s][t]) % p; }
    for (int c = 0; c < N && rang < R; c++) { int piv = -1; for (int r = rang; r < R; r++) if (E[r][c]) { piv = r; break; } if (piv < 0) continue;
        for (int k = 0; k < N; k++) { int h = E[piv][k]; E[piv][k] = E[rang][k]; E[rang][k] = h; }
        int ai = E[rang][c] == 1 ? 1 : 2; for (int k = 0; k < N; k++) E[rang][k] = E[rang][k] * ai % p;
        for (int r = 0; r < R; r++) if (r != rang && E[r][c]) { int f = E[r][c]; for (int k = 0; k < N; k++) E[r][k] = md(E[r][k] - f * E[rang][k]); }
        rang++; }
    return N - rang; }

/* Teilraeume */
typedef struct { int b[4]; } TR;
static TR *TRS; static int ntr = 0, cap = 0;
static void rref_key(int *basis, int *key) { int r[4][10];
    for (int i = 0; i < 4; i++) { int id = basis[i]; for (int e = 0; e < 10; e++) { r[i][e] = id % 3; id /= 3; } }
    int row = 0; for (int c = 9; c >= 0 && row < 4; c--) { int piv = -1; for (int i = row; i < 4; i++) if (r[i][c]) { piv = i; break; } if (piv < 0) continue;
        for (int e = 0; e < 10; e++) { int h = r[piv][e]; r[piv][e] = r[row][e]; r[row][e] = h; }
        if (r[row][c] == 2) for (int e = 0; e < 10; e++) r[row][e] = md(2 * r[row][e]);
        for (int i = 0; i < 4; i++) if (i != row && r[i][c]) { int f = r[i][c]; for (int e = 0; e < 10; e++) r[i][e] = md(r[i][e] - f * r[row][e]); }
        row++; }
    for (int i = 0; i < 4; i++) { int id = 0; for (int e = 9; e >= 0; e--) id = id * 3 + r[i][e]; key[i] = id; } }
static int cmpTR(const void *a, const void *b) { return memcmp(a, b, sizeof(TR)); }

int main(void) {
    int e = 0; for (int i = 0; i < 4; i++) for (int j = i; j < 4; j++) { EI[e] = i; EJ[e] = j; e++; }
    P3[0] = 1; for (int i = 1; i <= 10; i++) P3[i] = P3[i - 1] * 3;
    init_ha(); for (int r = 0; r < 100000; r++) { int a = rand() % NS, b = rand() % NS, c = rand() % 3; if (addi(a, b, c) != addi_langsam(a, b, c)) { printf("addi Fehler\n"); return 1; } }
    long nns = 0; for (int id = 0; id < NS; id++) { int m[4][4]; idx2m(id, m); NONSING[id] = det4(m) != 0; nns += NONSING[id]; }
    int Im[4][4] = {{1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1}}; int I = m2idx(Im), I2 = addi(0, I, 2);
    build_O();
    printf("nichtsingulaere symmetrische 4x4 ueber F_3: %ld von %d; |O(I)| = %d\n", nns, NS, NO);
    /* A2: Bueschel-Vertreter */
    int *a2 = malloc(sizeof(int) * NS), na2 = 0, nkand = 0;
    for (int A = 0; A < NS; A++) {
        if (!NONSING[A] || !NONSING[addi(A, I, 1)] || !NONSING[addi(A, I, 2)]) continue;
        nkand++;
        int best = NS, var[6], nvv = 0; for (int s = 1; s <= 2; s++) for (int c = 0; c < 3; c++) var[nvv++] = addi(addi(0, A, s), I, c);
        for (int g = 0; g < NO && best >= A; g++) for (int v = 0; v < 6; v++) { int t = congr(var[v], OG[g]); if (t < best) best = t; }
        if (best == A || getenv("VOLL")) a2[na2++] = A;
    }
    printf("A2-Kandidaten (Bueschel <I,A2> nichtsingulaer): %d; Bueschelklassen unter O(I): %d\n", nkand, na2);
    (void)I2;
    long n3 = 0, n4 = 0;
    int TI = 0, TK = 1; { const char *te = getenv("TEIL"); if (te) sscanf(te, "%d/%d", &TI, &TK); }
    for (int t2 = 0; t2 < na2; t2++) { int A2 = a2[t2]; if (t2 % TK != TI) continue;
        int span2[9], k = 0; for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) span2[k++] = addi(addi(0, I, a), A2, b);
        for (int A3 = 0; A3 < NS; A3++) { int ok = 1, mn = 1;
            for (int s = 0; s < 9 && ok; s++) { int t = addi(A3, span2[s], 1); if (!NONSING[t]) ok = 0; if (t < A3) mn = 0; }
            if (!ok || !mn) continue;
            n3++;
            int span3[27]; k = 0; for (int s = 0; s < 9; s++) for (int c = 0; c < 3; c++) span3[k++] = addi(span2[s], A3, c);
            for (int A4 = 0; A4 < NS; A4++) { int ok4 = 1, mn4 = 1;
                for (int s = 0; s < 27; s++) { int t = addi(A4, span3[s], 1); if (!NONSING[t]) { ok4 = 0; break; } if (t < A4) { mn4 = 0; break; } }
                if (!ok4 || !mn4) continue;
                n4++;
                int basis[4] = {I, A2, A3, A4}; TR tr; rref_key(basis, tr.b);
                if (ntr == cap) { cap = cap ? 2 * cap : 1024; TRS = realloc(TRS, sizeof(TR) * cap); }
                TRS[ntr++] = tr; } } }
    qsort(TRS, ntr, sizeof(TR), cmpTR);
    int nd = 0; for (int i = 0; i < ntr; i++) if (i == 0 || memcmp(&TRS[i], &TRS[i - 1], sizeof(TR))) TRS[nd++] = TRS[i];
    printf("Teilraeume: A3-Stufe %ld, vollstaendig %ld, verschieden %d\n", n3, n4, nd);
    if (getenv("VOLL")) { printf("VOLL: Teilraeume mit I (ohne Bueschel-Kanonisierung): %d\n", nd);
        for (int t = 0; t < nd; t++) printf("TR %d %d %d %d\n", TRS[t].b[0], TRS[t].b[1], TRS[t].b[2], TRS[t].b[3]);
        return 0; }
    if (getenv("BAHN")) { /* O(I)-Bahnen der gefundenen Teilraeume (sie enthalten I) */
        TR *B = malloc(sizeof(TR) * (size_t)nd * NO); long nb = 0;
        for (int t = 0; t < nd; t++) for (int g = 0; g < NO; g++) { int bs[4]; for (int k2 = 0; k2 < 4; k2++) bs[k2] = congr(TRS[t].b[k2], OG[g]); rref_key(bs, B[nb++].b); }
        qsort(B, nb, sizeof(TR), cmpTR); long nbd = 0; for (long i = 0; i < nb; i++) if (i == 0 || memcmp(&B[i], &B[i - 1], sizeof(TR))) B[nbd++] = B[i];
        printf("BAHN: Vereinigung der O(I)-Bahnen: %ld verschiedene Teilraeume mit I\n", nbd);
        for (long t = 0; t < nbd; t++) printf("TR %d %d %d %d\n", B[t].b[0], B[t].b[1], B[t].b[2], B[t].b[3]);
        return 0; }
    /* Satz W je Teilraum */
    for (int a = 0; a < 81; a++) for (int b = 0; b < 81; b++) ADD[a][b] = vadd(a, b);
    for (int a = 0; a < 81; a++) { NEG[a] = vadd(a, a); } /* -a = 2a in F_3 */
    long verl = 0, fehler = 0, halb = 0, inv[5][5] = {{0}}; clock_t t0 = clock();
    for (int t = 0; t < nd; t++) {
        int A[4][4][4]; for (int k2 = 0; k2 < 4; k2++) idx2m(TRS[t].b[k2], A[k2]);
        int planar = 1;
        for (int x = 0; x < 81; x++) for (int y = 0; y < 81; y++) { int xv[4], yv[4], xx = x, yy = y;
            for (int i = 0; i < 4; i++) { xv[i] = xx % 3; xx /= 3; yv[i] = yy % 3; yy /= 3; }
            int r = 0; for (int k2 = 3; k2 >= 0; k2--) { int s = 0; for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) s += xv[i] * A[k2][i][j] * yv[j]; r = r * 3 + md(s); }
            BT[x][y] = r; }
        for (int x = 0; x < 81; x++) QV[x] = NEG[BT[x][x]]; /* B(x,x)/2 = 2 B(x,x) = -B(x,x) */
        for (int d = 1; d < 81; d++) { for (int w = 0; w < 81; w++) INV[d][w] = -1;
            for (int x = 0; x < 81; x++) { int w = BT[x][d]; if (INV[d][w] != -1) planar = 0; INV[d][w] = x; } }
        if (!planar) { fehler++; continue; }
        memset(used, 0, sizeof used); memset(Mv, 0, sizeof Mv); nf = 0;
        int stack[8]; if (setze(0, 0, stack) < 0) { fehler++; continue; }
        tiefe(1);
        int nur0 = nf == 1 && !fund[0][1] && !fund[0][2] && !fund[0][3];
        int z[4] = {0}; if (!fasern_ok(z)) fehler++;
        for (int f = 0; f < nf && f < 64; f++) if (!fasern_ok(fund[f])) fehler++;
        if (!nur0) { verl++; printf("VERLETZT Teilraum %d %d %d %d, Funde %d\n", TRS[t].b[0], TRS[t].b[1], TRS[t].b[2], TRS[t].b[3], nf); }
        int dl = ideal_dim(0), dr = ideal_dim(1); inv[dl][dr]++;
        /* Pruefung: genau 20 der 40 projektiven Elemente haben Quadrat-Determinante (hyperbolisch) */
        { int nq = 0, nz = 0; for (int c = 1; c < 81; c++) { int cv[4], cc = c, M4[4][4];
              for (int i = 0; i < 4; i++) { cv[i] = cc % 3; cc /= 3; }
              for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) { int s2 = 0; for (int k2 = 0; k2 < 4; k2++) s2 += cv[k2] * A[k2][i][j]; M4[i][j] = md(s2); }
              int dt = det4(M4); if (!dt) nz++; else if (dt == 1) nq++; }
          if (nz || nq != 40) fehler++; else halb++; }
        /* Positivkontrolle der Suche (erster Teilraum): ohne Normierung M(e_0) = 0 muss die Suche q = 81 Funde liefern */
        if (t == 0) { long f0 = funde; int nfa = 0;
            for (int m0 = 0; m0 < 81; m0++) { memset(used, 0, sizeof used); memset(Mv, 0, sizeof Mv); nf = 0;
                int st[8]; if (setze(0, m0, st) < 0) continue; tiefe(1); nfa += nf; }
            printf("Positivkontrolle (Teilraum 0, alle M(e_0)): %d Funde (erwartet 81 = |S|)\n", nfa); if (nfa != 81) fehler++; funde = f0; }
    }
    printf("Satz W: geprueft %d Teilraeume, verletzt %ld, Fehler %ld; Haelfte-Pruefung (20 von 40 Quadrat-Det.) bestanden: %ld\n", nd, verl, fehler, halb);
    printf("Invarianten (|I_l|, |I_r|) -> Zahl der Teilraeume:");
    for (int a = 0; a < 5; a++) for (int b = 0; b < 5; b++) if (inv[a][b]) printf(" (3^%d,3^%d):%ld", a, b, inv[a][b]);
    printf("\n");
    fprintf(stderr, "Knoten %ld, CPU %.1f s\n", knoten, (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
