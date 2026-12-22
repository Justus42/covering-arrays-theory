/* kegel_suche.c -- Kegelcodes: C(S) = Vereinigung der Ebenen <1, v> (v in S) fuer eine (p+1)-Menge S von Punkten
 * in PG(n-2, p) = P(F_p^n / <1>). C(S) hat p^3 Woerter; er ist genau dann ein (n, p^3, n-2)-MDS-Code, wenn kein
 * Punkt von S und keine Sekante von S einen der C(n,3) Unterraeume <E_i : i nicht in T> (|T| = 3) trifft
 * (E_i = Bild des Einheitsvektors e_i; Beweis im Dokument). Gesucht: alle solchen S bis auf S_n (Vertauschung
 * der Spalten), als Cliquen der Groesse p+1 im Vertraeglichkeitsgraphen; Bahnzerlegung nach dem ersten Punkt.
 * Je Clique: zyklische Tripel in allen Zweierschnitten (Gruppentest wie translation.c).
 * Aufruf: kegel_suche p n [zeitlimit_s]
 * Ausgabe: Zeilen "K cyc P1 ... P_{p+1}" (Punktindizes) fuer zyklenfreie S, Summen.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

static int P, N, D;              /* D = n - 1 Koordinaten (c_i - c_0, i = 1..n-1) */
static int npt, (*pt)[8];        /* normierte Punkte */
static int mod(int a) { a %= P; return a < 0 ? a + P : a; }
static int inv(int a) { int r = 1, e = P - 2; a = mod(a); while (e) { if (e & 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }
static int rankMat(int m[][8], int rows, int cols) {
    int a[16][8]; memcpy(a, m, sizeof(int) * 8 * rows); int r = 0;
    for (int c = 0; c < cols && r < rows; c++) {
        int k = -1; for (int i = r; i < rows; i++) if (a[i][c]) { k = i; break; }
        if (k < 0) continue;
        for (int j = 0; j < cols; j++) { int t = a[r][j]; a[r][j] = a[k][j]; a[k][j] = t; }
        int iv = inv(a[r][c]); for (int j = 0; j < cols; j++) a[r][j] = a[r][j] * iv % P;
        for (int i = 0; i < rows; i++) if (i != r && a[i][c]) { int f = a[i][c]; for (int j = 0; j < cols; j++) a[i][j] = mod(a[i][j] - f * a[r][j]); }
        r++;
    }
    return r;
}
static int ptIndex(const int *v) { /* normieren, Index suchen (lineare Kodierung) */
    int w[8], k = -1; for (int i = 0; i < D; i++) if (mod(v[i])) { k = i; break; }
    if (k < 0) return -1; int iv = inv(v[k]); for (int i = 0; i < D; i++) w[i] = mod(v[i]) * iv % P;
    int code = 0; for (int i = 0; i < D; i++) code = code * P + w[i];
    static int *lut; if (!lut) { int tot = 1; for (int i = 0; i < D; i++) tot *= P; lut = malloc(sizeof(int) * tot); for (int i = 0; i < tot; i++) lut[i] = -1;
        for (int q = 0; q < npt; q++) { int c = 0; for (int i = 0; i < D; i++) c = c * P + pt[q][i]; lut[c] = q; } }
    return lut[code];
}
/* Frame */
static int E[8][8], nF, F[64][8];
/* Graph */
static int W64, nv, *vid, *vpos; static uint64_t **adj;
static int isGroupSq(int Lsq[][32]) {
    int inv0[32], Q[32][32], by[32];
    for (int y = 0; y < P; y++) inv0[Lsq[0][y]] = y;
    for (int x = 0; x < P; x++) for (int s = 0; s < P; s++) Q[x][s] = Lsq[x][inv0[s]];
    for (int x = 0; x < P; x++) by[Q[x][0]] = x;
    for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) { int x = by[Q[a][Q[b][0]]];
        for (int s = 0; s < P; s++) if (Q[a][Q[b][s]] != Q[x][s]) return 0; }
    return 1;
}
static int code[1331 * 2][8];
static int cyclicCount(const int *S, int ns) {
    int nc = 0;
    for (int mu = 0; mu < P; mu++) { for (int i = 0; i < N; i++) code[nc][i] = mu; nc++; }
    for (int k = 0; k < ns; k++) for (int lam = 1; lam < P; lam++) for (int mu = 0; mu < P; mu++) {
        code[nc][0] = mu; for (int i = 1; i < N; i++) code[nc][i] = mod(lam * pt[S[k]][i - 1] + mu); nc++; }
    int cyc = 0; static int Lsq[32][32];
    for (int i = 0; i < N; i++) { int rest[8], m = 0; for (int j = 0; j < N; j++) if (j != i) rest[m++] = j;
        for (int a = 0; a < P; a++)
            for (int x = 0; x < m; x++) for (int y = x + 1; y < m; y++) for (int z = y + 1; z < m; z++) {
                for (int q = 0; q < nc; q++) if (code[q][i] == a) Lsq[code[q][rest[x]]][code[q][rest[y]]] = code[q][rest[z]];
                cyc += isGroupSq(Lsq); } }
    return cyc;
}
static long long cliques, acyc, nodes; static int hist[4096]; static int cur[64], depth; static double tLimit; static clock_t t0; static int timedOut;
static void extend(uint64_t *cand, int need) {
    nodes++;
    if ((nodes & 0xFFFF) == 0 && tLimit > 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > tLimit) timedOut = 1;
    if (timedOut) return;
    if (need == 0) {
        cliques++; int S[64]; for (int k = 0; k < depth; k++) S[k] = vid[cur[k]];
        int c = cyclicCount(S, depth); if (c < 4096) hist[c]++;
        if (c == 0) { acyc++; printf("K 0"); for (int k = 0; k < depth; k++) printf(" %d", S[k]); printf("\n"); fflush(stdout); }
        return;
    }
    int cnt = 0; for (int w = 0; w < W64; w++) cnt += __builtin_popcountll(cand[w]);
    if (cnt < need) return;
    uint64_t *nc = malloc(sizeof(uint64_t) * W64);
    for (int w = 0; w < W64; w++) { uint64_t m = cand[w];
        while (m) { int b = __builtin_ctzll(m); m &= m - 1; int v = w * 64 + b;
            /* nur groessere Indizes als v (Cliquen genau einmal) */
            for (int u = 0; u < W64; u++) nc[u] = cand[u] & adj[v][u];
            for (int u = 0; u < w; u++) nc[u] = 0; nc[w] &= (b == 63) ? 0 : ~((2ULL << b) - 1);
            cur[depth++] = v; extend(nc, need - 1); depth--;
            if (timedOut) { free(nc); return; } } }
    free(nc);
}
int main(int argc, char **argv) {
    P = atoi(argv[1]); N = atoi(argv[2]); D = N - 1; tLimit = argc > 3 ? atof(argv[3]) : 0;
    int tot = 1; for (int i = 0; i < D; i++) tot *= P;
    pt = malloc(sizeof(int[8]) * tot); npt = 0;
    for (int c = 1; c < tot; c++) { int v[8], x = c; for (int i = D - 1; i >= 0; i--) { v[i] = x % P; x /= P; }
        int k = 0; while (!v[k]) k++; if (v[k] != 1) continue; memcpy(pt[npt++], v, sizeof v); }
    for (int i = 0; i < D; i++) E[0][i] = P - 1;
    for (int j = 1; j < N; j++) for (int i = 0; i < D; i++) E[j][i] = (i == j - 1);
    /* verbotene Unterraeume: <E_i : i nicht in T>, |T| = 3 */
    nF = 0; for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++) {
        int k = 0; for (int i = 0; i < N; i++) if (i != a && i != b && i != c) F[nF][k++] = i; nF++; }
    int fd = N - 3;
    int *good = malloc(sizeof(int) * npt); nv = 0; vid = malloc(sizeof(int) * npt); vpos = malloc(sizeof(int) * npt);
    for (int q = 0; q < npt; q++) { good[q] = 1; vpos[q] = -1;
        for (int f = 0; f < nF && good[q]; f++) { int m[16][8]; for (int k = 0; k < fd; k++) memcpy(m[k], E[F[f][k]], sizeof m[k]); memcpy(m[fd], pt[q], sizeof m[fd]);
            if (rankMat(m, fd + 1, D) < fd + 1) good[q] = 0; }
        if (good[q]) { vpos[q] = nv; vid[nv++] = q; } }
    W64 = (nv + 63) / 64; adj = malloc(sizeof(uint64_t *) * nv);
    long long edges = 0;
    for (int a = 0; a < nv; a++) adj[a] = calloc(W64, sizeof(uint64_t));
    /* Sekante PQ trifft <E_F> genau dann, wenn det[E_F; P; Q] = P^T M_F Q = 0 (D x D-Determinante, fd + 2 = D).
       M_F[i][j] = det[E_F; e_i; e_j]; je Punkt wird u_F = P^T M_F vorab berechnet. */
    static int MF[64][8][8];
    for (int f = 0; f < nF; f++) for (int i = 0; i < D; i++) for (int j = 0; j < D; j++) {
        int m[16][8]; for (int k = 0; k < fd; k++) memcpy(m[k], E[F[f][k]], sizeof m[k]);
        for (int k = 0; k < D; k++) { m[fd][k] = (k == i); m[fd + 1][k] = (k == j); }
        /* Determinante modulo P durch Elimination */
        int det = 1, a2[8][8]; for (int r = 0; r < D; r++) for (int c = 0; c < D; c++) a2[r][c] = m[r][c];
        for (int c = 0; c < D && det; c++) { int k = -1; for (int r = c; r < D; r++) if (a2[r][c]) { k = r; break; }
            if (k < 0) { det = 0; break; }
            if (k != c) { for (int t = 0; t < D; t++) { int x = a2[k][t]; a2[k][t] = a2[c][t]; a2[c][t] = x; } det = mod(-det); }
            det = det * a2[c][c] % P; int iv = inv(a2[c][c]);
            for (int r = c + 1; r < D; r++) if (a2[r][c]) { int g = a2[r][c] * iv % P; for (int t = c; t < D; t++) a2[r][t] = mod(a2[r][t] - g * a2[c][t]); } }
        MF[f][i][j] = det; }
    int (*u)[64][8] = malloc(sizeof(int[64][8]) * nv);
    for (int a = 0; a < nv; a++) for (int f = 0; f < nF; f++) for (int j = 0; j < D; j++) { int s = 0;
        for (int i = 0; i < D; i++) s += pt[vid[a]][i] * MF[f][i][j]; u[a][f][j] = s % P; }
    for (int a = 0; a < nv; a++) for (int b = a + 1; b < nv; b++) { int ok = 1;
        for (int f = 0; f < nF && ok; f++) { int s = 0; for (int j = 0; j < D; j++) s += u[a][f][j] * pt[vid[b]][j]; if (s % P == 0) ok = 0; }
        if (ok) { adj[a][b / 64] |= 1ULL << (b % 64); adj[b][a / 64] |= 1ULL << (a % 64); edges++; } }
    if (getenv("KONTROLLE")) { /* Stichprobe gegen Rangtest */
        long long bad = 0, tested = 0;
        for (int a = 0; a < nv; a += 7) for (int b = a + 1; b < nv; b += 13) { int ok = 1; tested++;
            for (int f = 0; f < nF && ok; f++) { int m[16][8]; for (int k = 0; k < fd; k++) memcpy(m[k], E[F[f][k]], sizeof m[k]);
                memcpy(m[fd], pt[vid[a]], sizeof m[fd]); memcpy(m[fd + 1], pt[vid[b]], sizeof m[fd + 1]);
                if (rankMat(m, fd + 2, D) < fd + 2) ok = 0; }
            if (ok != (int)((adj[a][b / 64] >> (b % 64)) & 1)) bad++; }
        printf("KONTROLLE Vertraeglichkeit: %lld Paare, Abweichungen %lld\n", tested, bad); }
    /* S_N auf den Punkten: Spaltenpermutation, dann mod <1> */
    int perm[8], nperm = 0; int (*pimg)[5040] = NULL; (void)pimg;
    int *orb = malloc(sizeof(int) * nv); for (int a = 0; a < nv; a++) orb[a] = -1;
    int fact = 1; for (int i = 2; i <= N; i++) fact *= i;
    int **img = malloc(sizeof(int *) * fact);
    for (int g = 0; g < fact; g++) { int avail[8], x = g; for (int i = 0; i < N; i++) avail[i] = i;
        int left = N; for (int i = 0; i < N; i++) { int k = x % left; x /= left; perm[i] = avail[k]; for (int j = k; j < left - 1; j++) avail[j] = avail[j + 1]; left--; }
        img[nperm] = malloc(sizeof(int) * nv);
        for (int a = 0; a < nv; a++) { int c[8], d[8]; c[0] = 0; for (int i = 1; i < N; i++) c[i] = pt[vid[a]][i - 1];
            for (int i = 0; i < N; i++) d[perm[i]] = c[i]; int v[8]; for (int i = 1; i < N; i++) v[i - 1] = mod(d[i] - d[0]);
            int q = ptIndex(v); img[nperm][a] = q < 0 ? -1 : vpos[q]; }
        nperm++; }
    int nOrb = 0, *rep = malloc(sizeof(int) * nv);
    for (int a = 0; a < nv; a++) if (orb[a] < 0) { rep[nOrb] = a; for (int g = 0; g < nperm; g++) orb[img[g][a]] = nOrb; nOrb++; }
    printf("p = %d, n = %d: Punkte PG(%d,%d) %d, zulaessig %d, Kanten %lld, Bahnen unter S_%d: %d\n", P, N, D - 1, P, npt, nv, edges, N, nOrb);
    t0 = clock();
    uint64_t *cand = malloc(sizeof(uint64_t) * W64);
    for (int k = 0; k < nOrb; k++) {
        long long c0 = cliques, a0 = acyc;
        int v = rep[k];
        /* Kandidaten: Nachbarn von v, die nicht in Bahnen < k liegen; Cliquen mit v als erstem Punkt, Rest geordnet */
        for (int u = 0; u < W64; u++) cand[u] = adj[v][u];
        for (int a = 0; a < nv; a++) if (orb[a] < k) cand[a / 64] &= ~(1ULL << (a % 64));
        cur[0] = v; depth = 1; extend(cand, P);
        printf("Bahn %d (Vertreter Punkt %d): Cliquen %lld, zyklenfrei %lld%s\n", k, vid[v], cliques - c0, acyc - a0, timedOut ? " ZEITLIMIT" : "");
        fflush(stdout); if (timedOut) break;
    }
    printf("Summe: Cliquen %lld, zyklenfrei %lld, Knoten %lld, %.1f s%s\nVerteilung zyklische Tripel:", cliques, acyc, nodes,
           (double)(clock() - t0) / CLOCKS_PER_SEC, timedOut ? " (ZEITLIMIT, unvollstaendig)" : "");
    for (int c = 0; c < 4096; c++) if (hist[c]) printf(" %d:%d", c, hist[c]); printf("\n");
    return 0;
}
