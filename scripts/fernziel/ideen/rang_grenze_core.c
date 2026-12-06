/* rang_grenze_core.c -- Rechenkern zu rang_grenze.py (std C, keine Bibliotheken).
 *
 * Aufruf: rang_grenze_core s q t n D
 * Liest Befehle zeilenweise von stdin, antwortet je Befehl mit genau einer Zeile.
 *   A e_1 .. e_{2nD}        -> "|A_T|"
 *   F e_1 .. e_{2nD}        -> volle Statistik (siehe print_full)
 *   W pfad e_1 .. e_{2nD}   -> schreibt die Zeilen von A_T (lexikographisch) nach pfad, Antwort "|A_T|"
 * Eintraege in der Reihenfolge i = 0..n-1, r = 0..D-1, c = 0..1 (T_i[r][c]).
 * Koerper: s prim -> Z/s; s = 4 -> F_2[z]/(z^2+z+1), Element b0 + 2 b1 <-> b0 + b1 z.
 * Symbole: a = 0..s-1 <-> u = (1, a); Symbol s <-> u = (0, 1).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXD 16
#define MAXN 12

static int S, Q, TT, N, D;
static int fadd[8][8], fmul[8][8], finv[8], fneg[8];
static unsigned char T[MAXN][MAXD][2];
static long long qp[MAXN + 2];
static unsigned char TC[MAXN][2][MAXD];  /* Spalten von T_i */

static void field_init(void) {
    for (int a = 0; a < S; a++)
        for (int b = 0; b < S; b++) {
            if (S == 4) {
                fadd[a][b] = a ^ b;
                /* (a0 + a1 z)(b0 + b1 z), z^2 = z + 1 */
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

static void build_TC(void) {
    for (int i = 0; i < N; i++) {
        for (int r = 0; r < D; r++) { TC[i][0][r] = T[i][r][0]; TC[i][1][r] = T[i][r][1]; }
    }
}

/* Echelon-Stapel: vec[l] mit Pivot piv[l] (Pivot-Eintrag 1, frueher Pivots 0). */
static unsigned char vec[MAXN][MAXD];
static int piv[MAXN];

/* reduziert v gegen vec[0..l-1] (linear in v), Ergebnis nach out. */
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

/* DFS ueber die Spalten cols[0..m-1]; zaehlt abhaengige Tupel; markiert optional bitmap.
 * Da die Reduktion linear ist, werden nur die beiden Spalten von T_i reduziert:
 * red(T_i u_a) = r0 + a r1 (a in K), red(T_i u_s) = r1. */
static int dcols[MAXN], dm;
static unsigned char *dmark;
static long long dfs(int l, long long prefix) {
    long long cnt = 0;
    int rem = dm - l - 1;
    unsigned char r0[MAXD], r1[MAXD], v[MAXD];
    reduce(l, TC[dcols[l]][0], r0);
    reduce(l, TC[dcols[l]][1], r1);
    for (int a = 0; a < Q; a++) {
        long long idx = prefix * Q + a;
        int nz = -1;
        if (a < S) {
            for (int r = 0; r < D; r++) { v[r] = (unsigned char)fadd[r0[r]][fmul[a][r1[r]]]; if (nz < 0 && v[r]) nz = r; }
        } else {
            for (int r = 0; r < D; r++) { v[r] = r1[r]; if (nz < 0 && v[r]) nz = r; }
        }
        if (nz < 0) {
            cnt += qp[rem];
            if (dmark) memset(dmark + idx * qp[rem], 1, (size_t)qp[rem]);
        } else if (rem > 0) {
            int iv = finv[v[nz]];
            for (int r = 0; r < D; r++) vec[l][r] = (unsigned char)fmul[iv][v[r]];
            piv[l] = nz;
            cnt += dfs(l + 1, idx);
        }
    }
    return cnt;
}
static long long count_dep(const int *cols, int m, unsigned char *mark) {
    memcpy(dcols, cols, sizeof(int) * m);
    dm = m;
    dmark = mark;
    if (mark) memset(mark, 0, (size_t)qp[m]);
    return dfs(0, 0);
}

static int read_T(void) {
    for (int i = 0; i < N; i++)
        for (int r = 0; r < D; r++)
            for (int c = 0; c < 2; c++) {
                int x;
                if (scanf("%d", &x) != 1) return 0;
                if (x < 0 || x >= S) { fprintf(stderr, "bad entry\n"); exit(2); }
                T[i][r][c] = (unsigned char)x;
            }
    build_TC();
    return 1;
}

/* Abdeckung der Staerke st auf m Spalten: rows = Liste von Indizes in Q^m. Rueckgabe: Zahl unbedeckter (Teilmenge, Tupel). */
static long long uncovered(const unsigned char *mark, int m, int st) {
    /* Zeilenliste */
    long long tot = qp[m];
    long long nr = 0;
    for (long long x = 0; x < tot; x++) nr += mark[x];
    int *dig = malloc(sizeof(int) * (size_t)(nr * m + 1));
    long long k = 0;
    for (long long x = 0; x < tot; x++) if (mark[x]) {
        long long y = x;
        for (int c = m - 1; c >= 0; c--) { dig[k * m + c] = (int)(y % Q); y /= Q; }
        k++;
    }
    long long unc = 0;
    unsigned char *cov = malloc((size_t)qp[st] + 1);
    int sub[MAXN];
    for (int i = 0; i < st; i++) sub[i] = i;
    for (;;) {
        memset(cov, 0, (size_t)qp[st]);
        for (long long r = 0; r < nr; r++) {
            long long id = 0;
            for (int i = 0; i < st; i++) id = id * Q + dig[r * m + sub[i]];
            cov[id] = 1;
        }
        for (long long id = 0; id < qp[st]; id++) if (!cov[id]) unc++;
        int i = st - 1;
        while (i >= 0 && sub[i] == m - st + i) i--;
        if (i < 0) break;
        sub[i]++;
        for (int j = i + 1; j < st; j++) sub[j] = sub[j - 1] + 1;
    }
    free(cov);
    free(dig);
    return unc;
}

static unsigned char *amark, *bmark[MAXN];

static void full(int do_cov) {
    int cols[MAXN];
    for (int i = 0; i < N; i++) cols[i] = i;
    long long a = count_dep(cols, N, amark);
    long long b[MAXN];
    for (int j = 0; j < N; j++) {
        int m = 0;
        for (int i = 0; i < N; i++) if (i != j) cols[m++] = i;
        b[j] = count_dep(cols, N - 1, bmark[j]);
    }
    printf("%lld", a);
    for (int j = 0; j < N; j++) printf(" %lld", b[j]);
    /* Abdeckung */
    if (do_cov) {
        long long ua = uncovered(amark, N, TT);
        long long ub = 0;
        for (int j = 0; j < N; j++) ub += uncovered(bmark[j], N - 1, TT - 2);
        printf(" %lld %lld", ua, ub);
    } else {
        printf(" -1 -1");
    }
    /* O = max_{j<j'} #{a : a\j in B_j, a\j' in B_j'} */
    long long O = 0;
    int dig[MAXN];
    for (int j = 0; j < N; j++)
        for (int j2 = j + 1; j2 < N; j2++) {
            long long cnt = 0;
            for (long long x = 0; x < qp[N - 1]; x++) if (bmark[j][x]) {
                /* Ziffern von x auf Spalten != j */
                long long y = x;
                for (int c = N - 1; c >= 0; c--) {
                    if (c == j) continue;
                    dig[c] = (int)(y % Q);
                    y /= Q;
                }
                for (int v = 0; v < Q; v++) {
                    dig[j] = v;
                    long long id = 0;
                    for (int c = 0; c < N; c++) if (c != j2) id = id * Q + dig[c];
                    cnt += bmark[j2][id];
                }
            }
            if (cnt > O) O = cnt;
        }
    printf(" %lld", O);
    /* Zelltypen fuer S = letzte drei Spalten, tau = erste t = N-3 Spalten */
    long long ncell = qp[N - 3];
    long long cls[5] = {0, 0, 0, 0, 0}, exc[5] = {0, 0, 0, 0, 0}; /* leer, 1 Zeile, volle Gerade, perm3, sonst */
    int tr[512][3];
    for (long long c = 0; c < ncell; c++) {
        int k = 0;
        for (int z = 0; z < Q * Q * Q; z++) if (amark[c * Q * Q * Q + z]) {
            tr[k][0] = z / (Q * Q); tr[k][1] = (z / Q) % Q; tr[k][2] = z % Q; k++;
        }
        int cl;
        if (k == 0) cl = 0;
        else if (k == 1) cl = 1;
        else {
            int line = 0;
            if (k == Q) {
                for (int free_ = 0; free_ < 3 && !line; free_++) {
                    int ok = 1;
                    for (int r = 1; r < k && ok; r++)
                        for (int e = 0; e < 3; e++) if (e != free_ && tr[r][e] != tr[0][e]) ok = 0;
                    if (ok) line = 1;
                }
            }
            if (line) cl = 2;
            else {
                int p3 = 1;
                for (int r = 0; r < k && p3; r++)
                    for (int r2 = r + 1; r2 < k && p3; r2++)
                        for (int e = 0; e < 3; e++) if (tr[r][e] == tr[r2][e]) p3 = 0;
                cl = p3 ? 3 : 4;
            }
        }
        cls[cl]++;
        if (k > 0) exc[cl] += k - 1;
    }
    for (int i = 0; i < 5; i++) printf(" %lld %lld", cls[i], exc[i]);
    printf("\n");
}

int main(int argc, char **argv) {
    if (argc != 6) { fprintf(stderr, "usage: s q t n D\n"); return 2; }
    S = atoi(argv[1]); Q = atoi(argv[2]); TT = atoi(argv[3]); N = atoi(argv[4]); D = atoi(argv[5]);
    if (Q != S + 1 || N > MAXN || D > MAXD || N != TT + 3) { fprintf(stderr, "bad params\n"); return 2; }
    field_init();
    qp[0] = 1;
    for (int i = 1; i <= MAXN + 1; i++) qp[i] = qp[i - 1] * Q;
    amark = malloc((size_t)qp[N]);
    for (int j = 0; j < N; j++) bmark[j] = malloc((size_t)qp[N - 1]);
    char cmd[16];
    int cols[MAXN];
    for (int i = 0; i < N; i++) cols[i] = i;
    while (scanf("%15s", cmd) == 1) {
        if (cmd[0] == 'A') {
            if (!read_T()) return 3;
            printf("%lld\n", count_dep(cols, N, NULL));
        } else if (cmd[0] == 'F' || cmd[0] == 'G') {
            if (!read_T()) return 3;
            full(cmd[0] == 'F');
        } else if (cmd[0] == 'W') {
            char path[4096];
            if (scanf("%4095s", path) != 1) return 3;
            if (!read_T()) return 3;
            long long a = count_dep(cols, N, amark);
            FILE *f = fopen(path, "w");
            if (!f) return 4;
            for (long long x = 0; x < qp[N]; x++) if (amark[x]) {
                int dg[MAXN];
                long long y = x;
                for (int c = N - 1; c >= 0; c--) { dg[c] = (int)(y % Q); y /= Q; }
                for (int c = 0; c < N; c++) fprintf(f, c ? " %d" : "%d", dg[c]);
                fputc('\n', f);
            }
            fclose(f);
            printf("%lld\n", a);
        } else {
            fprintf(stderr, "unknown cmd\n");
            return 3;
        }
        fflush(stdout);
    }
    return 0;
}
