/* rang2_core.c -- Rechenkern Teil B (r = 2): n = t + 2, D = n + 1, q = s + 1, s in {2, 3, 4}.
 * Angelehnt an scripts/fernziel/ideen/rang_grenze_core.c (gleiche Koerper- und Symbolkonvention).
 *
 * Aufruf: rang2_core s n
 * Befehle (stdin, je Befehl eine Antwortzeile):
 *   A e...        -> |A_T|
 *   F e...        -> |A_T| N_1 .. N_n  unbedeckt  S
 *                    N_d = Zahl der Woerter mit Kerndimension d; unbedeckt = Zahl unbedeckter (t-Menge, Tupel);
 *                    S = Summe_b (s^d(b) - 1)/(s - 1)  (= Zylindersumme, Identitaet §2.1)
 *   W pfad e...   -> schreibt A_T zeilenweise nach pfad, Antwort |A_T|
 * e: 2 n D Eintraege, Reihenfolge i = 0..n-1, r = 0..D-1, c = 0..1 (T_i[r][c]).
 * Koerper: s prim -> Z/s; s = 4 -> F_2[z]/(z^2+z+1), Code b0 + 2 b1 <-> b0 + b1 z.
 * Symbole: a = 0..s-1 <-> u = (1, a); Symbol s <-> u = (0, 1).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXD 12
#define MAXN 11

static int S, Q, TT, N, D;
static int fadd[8][8], fmul[8][8], finv[8], fneg[8];
static unsigned char TC[MAXN][2][MAXD];
static long long qp[MAXN + 2];

static void field_init(void) {
    for (int a = 0; a < S; a++)
        for (int b = 0; b < S; b++) {
            if (S == 4) {
                fadd[a][b] = a ^ b;
                int a0 = a & 1, a1 = a >> 1, b0 = b & 1, b1 = b >> 1;
                int c0 = (a0 & b0) ^ (a1 & b1);
                int c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1);
                fmul[a][b] = c0 | (c1 << 1);
            } else {
                fadd[a][b] = (a + b) % S;
                fmul[a][b] = (a * b) % S;
            }
        }
    for (int a = 0; a < S; a++) {
        finv[a] = 0;
        for (int b = 0; b < S; b++) if (fmul[a][b] == 1) finv[a] = b;
        for (int b = 0; b < S; b++) if (fadd[a][b] == 0) fneg[a] = b;
    }
}

static unsigned char vec[MAXN][MAXD];
static int piv[MAXN];

static void reduce(int l, const unsigned char *v0, unsigned char *out) {
    memcpy(out, v0, D);
    for (int k = 0; k < l; k++) {
        int c = out[piv[k]];
        if (c) {
            int nc = fneg[c];
            const unsigned char *b = vec[k];
            for (int r = 0; r < D; r++) if (b[r]) out[r] = (unsigned char)fadd[out[r]][fmul[nc][b[r]]];
        }
    }
}

/* DFS: l = Spalte, nb = Zahl der Basisvektoren, def = Rangdefekt bisher.
 * mode 0: nur |A| (Abkuerzung beim ersten Defekt); mode 1: volle Statistik (Defekt je Wort). */
static int mode;
static unsigned char *mark;   /* Kerndimension je Wort (0 = nicht in A) */
static long long dfs(int l, int nb, int def, long long prefix) {
    if (l == N) {
        if (mode == 1) mark[prefix] = (unsigned char)def;
        return def > 0;
    }
    long long cnt = 0;
    int rem = N - l - 1;
    unsigned char r0[MAXD], r1[MAXD], v[MAXD];
    reduce(nb, TC[l][0], r0);
    reduce(nb, TC[l][1], r1);
    for (int a = 0; a < Q; a++) {
        long long idx = prefix * Q + a;
        int nz = -1;
        if (a < S) {
            for (int r = 0; r < D; r++) { v[r] = (unsigned char)fadd[r0[r]][fmul[a][r1[r]]]; if (nz < 0 && v[r]) nz = r; }
        } else {
            for (int r = 0; r < D; r++) { v[r] = r1[r]; if (nz < 0 && v[r]) nz = r; }
        }
        if (nz < 0) {
            if (mode == 0) { cnt += qp[rem]; continue; }
            cnt += dfs(l + 1, nb, def + 1, idx);
        } else {
            int iv = finv[v[nz]];
            for (int r = 0; r < D; r++) vec[nb][r] = (unsigned char)fmul[iv][v[r]];
            piv[nb] = nz;
            cnt += dfs(l + 1, nb + 1, def, idx);
        }
    }
    return cnt;
}

static int read_T(void) {
    for (int i = 0; i < N; i++)
        for (int r = 0; r < D; r++)
            for (int c = 0; c < 2; c++) {
                int x;
                if (scanf("%d", &x) != 1) return 0;
                if (x < 0 || x >= S) { fprintf(stderr, "bad entry\n"); exit(2); }
                TC[i][c][r] = (unsigned char)x;
            }
    return 1;
}

static long long uncovered(void) {
    long long tot = qp[N], nr = 0;
    for (long long x = 0; x < tot; x++) nr += mark[x] > 0;
    int *dig = malloc(sizeof(int) * (size_t)(nr * N + 1));
    long long k = 0;
    for (long long x = 0; x < tot; x++) if (mark[x]) {
        long long y = x;
        for (int c = N - 1; c >= 0; c--) { dig[k * N + c] = (int)(y % Q); y /= Q; }
        k++;
    }
    long long unc = 0;
    unsigned char *cov = malloc((size_t)qp[TT] + 1);
    int sub[MAXN];
    for (int i = 0; i < TT; i++) sub[i] = i;
    for (;;) {
        memset(cov, 0, (size_t)qp[TT]);
        for (long long r = 0; r < nr; r++) {
            long long id = 0;
            for (int i = 0; i < TT; i++) id = id * Q + dig[r * N + sub[i]];
            cov[id] = 1;
        }
        for (long long id = 0; id < qp[TT]; id++) if (!cov[id]) unc++;
        int i = TT - 1;
        while (i >= 0 && sub[i] == N - TT + i) i--;
        if (i < 0) break;
        sub[i]++;
        for (int j = i + 1; j < TT; j++) sub[j] = sub[j - 1] + 1;
    }
    free(cov);
    free(dig);
    return unc;
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: s n\n"); return 2; }
    S = atoi(argv[1]); N = atoi(argv[2]); Q = S + 1; TT = N - 2; D = N + 1;
    if (N > MAXN || D > MAXD || (S != 2 && S != 3 && S != 4)) { fprintf(stderr, "bad params\n"); return 2; }
    field_init();
    qp[0] = 1;
    for (int i = 1; i <= MAXN + 1; i++) qp[i] = qp[i - 1] * Q;
    mark = malloc((size_t)qp[N]);
    char cmd[16];
    while (scanf("%15s", cmd) == 1) {
        if (cmd[0] == 'A') {
            if (!read_T()) return 3;
            mode = 0;
            printf("%lld\n", dfs(0, 0, 0, 0));
        } else if (cmd[0] == 'F' || cmd[0] == 'W') {
            char path[4096];
            if (cmd[0] == 'W' && scanf("%4095s", path) != 1) return 3;
            if (!read_T()) return 3;
            mode = 1;
            memset(mark, 0, (size_t)qp[N]);
            long long a = dfs(0, 0, 0, 0);
            if (cmd[0] == 'W') {
                FILE *f = fopen(path, "w");
                if (!f) return 4;
                for (long long x = 0; x < qp[N]; x++) if (mark[x]) {
                    int dg[MAXN];
                    long long y = x;
                    for (int c = N - 1; c >= 0; c--) { dg[c] = (int)(y % Q); y /= Q; }
                    for (int c = 0; c < N; c++) fprintf(f, c ? " %d" : "%d", dg[c]);
                    fputc('\n', f);
                }
                fclose(f);
                printf("%lld\n", a);
            } else {
                long long Nd[MAXN + 1] = {0}, Ssum = 0, sp[MAXN + 2];
                sp[0] = 1;
                for (int i = 1; i <= MAXN + 1; i++) sp[i] = sp[i - 1] * S;
                for (long long x = 0; x < qp[N]; x++) if (mark[x]) { Nd[mark[x]]++; Ssum += (sp[mark[x]] - 1) / (S - 1); }
                printf("%lld", a);
                for (int d = 1; d <= N; d++) printf(" %lld", Nd[d]);
                printf(" %lld %lld\n", uncovered(), Ssum);
            }
        } else {
            fprintf(stderr, "unknown cmd\n");
            return 3;
        }
        fflush(stdout);
    }
    return 0;
}
