/* rangbau.c -- Rang-Array A_T = {b in PG(1,s)^n : Rang(T_1 u_{b_1},...,T_n u_{b_n}) < n} ueber F_s, s in {2,3,4,5,7,8,9}.
 * Eingabe (stdin): s n, dann n Zeilen mit je 2(n+1) Koerperelementen: p_i = T_i(1,0), d_i = T_i(0,1).
 * Symbol a < s: u = (1,a), Vektor p_i + a d_i; Symbol s: u = (0,1), Vektor d_i.
 * Ausgabe (stdout): die Woerter von A_T, eine Zeile je Wort (kanonisches Format). stderr: |A_T|, N_d (Kerndimension d), Zylindersumme.
 * Nur Standardbibliothek. Auftrag IDEEN-FERN (P5), 08.12.2026. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 12
static int s, n, D;
static unsigned char add[9][9], mul[9][9], inv[9], neg[9];
static void field(void) {
    int a, b;
    if (s == 4 || s == 8 || s == 9) {
        /* F_4 = F_2[x]/(x^2+x+1), F_8 = F_2[x]/(x^3+x+1), F_9 = F_3[x]/(x^2+1): Elemente als Ziffernfolgen zur Basis p */
        int p = (s == 9) ? 3 : 2, e = (s == 4) ? 2 : (s == 8 ? 3 : 2);
        for (a = 0; a < s; a++) for (b = 0; b < s; b++) {
            int da[3] = {0,0,0}, db[3] = {0,0,0}, pr[5] = {0,0,0,0,0}, i, j, x = a, y = b, r = 0, m = 1;
            for (i = 0; i < e; i++) { da[i] = x % p; x /= p; db[i] = y % p; y /= p; }
            for (i = 0; i < e; i++) { r += ((da[i] + db[i]) % p) * m; m *= p; }
            add[a][b] = (unsigned char)r;
            for (i = 0; i < e; i++) for (j = 0; j < e; j++) pr[i + j] = (pr[i + j] + da[i] * db[j]) % p;
            if (s == 4) { /* x^2 = x+1 */ pr[1] = (pr[1] + pr[2]) % 2; pr[0] = (pr[0] + pr[2]) % 2; }
            else if (s == 8) { /* x^3 = x+1, x^4 = x^2+x */ pr[2] = (pr[2] + pr[4]) % 2; pr[1] = (pr[1] + pr[4]) % 2; pr[1] = (pr[1] + pr[3]) % 2; pr[0] = (pr[0] + pr[3]) % 2; }
            else { /* x^2 = -1 = 2 */ pr[0] = (pr[0] + 2 * pr[2]) % 3; }
            r = 0; m = 1; for (i = 0; i < e; i++) { r += pr[i] * m; m *= p; }
            mul[a][b] = (unsigned char)r;
        }
    } else {
        for (a = 0; a < s; a++) for (b = 0; b < s; b++) { add[a][b] = (unsigned char)((a + b) % s); mul[a][b] = (unsigned char)((a * b) % s); }
    }
    for (a = 0; a < s; a++) for (b = 0; b < s; b++) { if (add[a][b] == 0) neg[a] = (unsigned char)b; if (a && mul[a][b] == 1) inv[a] = (unsigned char)b; }
}
static unsigned char P[MAXN][MAXN + 1], Dv[MAXN][MAXN + 1], V[MAXN][10][MAXN + 1];
static int rank_of(const int *w) {
    unsigned char M[MAXN][MAXN + 1]; int i, j, c, rk = 0;
    for (i = 0; i < n; i++) memcpy(M[i], V[i][w[i]], (size_t)D);
    for (c = 0; c < D && rk < n; c++) {
        int piv = -1; for (i = rk; i < n; i++) if (M[i][c]) { piv = i; break; }
        if (piv < 0) continue;
        if (piv != rk) { unsigned char t[MAXN + 1]; memcpy(t, M[piv], (size_t)D); memcpy(M[piv], M[rk], (size_t)D); memcpy(M[rk], t, (size_t)D); }
        { unsigned char iv = inv[M[rk][c]]; for (j = c; j < D; j++) M[rk][j] = mul[iv][M[rk][j]]; }
        for (i = rk + 1; i < n; i++) if (M[i][c]) { unsigned char f = neg[M[i][c]]; for (j = c; j < D; j++) M[i][j] = add[M[i][j]][mul[f][M[rk][j]]]; }
        rk++;
    }
    return rk;
}
int main(void) {
    int i, j, a, w[MAXN]; long long cnt = 0, Nd[MAXN + 1], total = 1; double S = 0;
    if (scanf("%d %d", &s, &n) != 2 || n > MAXN) return 2;
    D = n + 1; field();
    for (i = 0; i < n; i++) { int x; for (j = 0; j < D; j++) { if (scanf("%d", &x) != 1) return 2; P[i][j] = (unsigned char)x; } for (j = 0; j < D; j++) { if (scanf("%d", &x) != 1) return 2; Dv[i][j] = (unsigned char)x; } }
    for (i = 0; i < n; i++) { for (a = 0; a < s; a++) for (j = 0; j < D; j++) V[i][a][j] = add[P[i][j]][mul[a][Dv[i][j]]]; for (j = 0; j < D; j++) V[i][s][j] = Dv[i][j]; }
    memset(Nd, 0, sizeof Nd); memset(w, 0, sizeof w);
    for (i = 0; i < n; i++) total *= (s + 1);
    for (long long t = 0; t < total; t++) {
        int rk = rank_of(w);
        if (rk < n) { cnt++; Nd[n - rk]++; for (i = 0; i < n; i++) printf(i ? " %d" : "%d", w[i]); printf("\n"); }
        for (i = n - 1; i >= 0; i--) { if (++w[i] <= s) break; w[i] = 0; }
    }
    fprintf(stderr, "s=%d n=%d |A_T|=%lld", s, n, cnt);
    for (i = 1; i <= n; i++) if (Nd[i]) { double pd = 1; for (j = 0; j < i; j++) pd *= s; S += (double)Nd[i] * (pd - 1) / (s - 1); fprintf(stderr, " N_%d=%lld", i, Nd[i]); }
    fprintf(stderr, " S=%.0f\n", S);
    return 0;
}
