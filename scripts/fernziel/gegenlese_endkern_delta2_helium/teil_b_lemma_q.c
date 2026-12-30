#include <stdio.h>
#include <stdlib.h>

/*
 * Unabhaengige C99-Vollpruefung fuer Lemma Q (Spaltenschritt p=5,7,11,13).
 * Prueft alle p^6 symmetrischen 3x3-Formen auf H_0 gegen rank(q|_{U_{0,b}^perp}) <= 1
 * fuer alle b in {1, ..., p-1}.
 */

static int modp(int x, int p) {
    int r = x % p;
    return r < 0 ? r + p : r;
}

static int inv_mod(int a, int p) {
    for (int b = 1; b < p; b++)
        if ((a * b) % p == 1) return b;
    return 0;
}

static int rank3(int M[3][3], int p) {
    int A[3][3];
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            A[i][j] = modp(M[i][j], p);
    int r = 0;
    for (int col = 0; col < 3; col++) {
        int piv = -1;
        for (int i = r; i < 3; i++)
            if (A[i][col] != 0) { piv = i; break; }
        if (piv == -1) continue;
        if (piv != r) {
            for (int j = 0; j < 3; j++) {
                int tmp = A[r][j]; A[r][j] = A[piv][j]; A[piv][j] = tmp;
            }
        }
        int inv = inv_mod(A[r][col], p);
        for (int i = r + 1; i < 3; i++) {
            if (A[i][col] != 0) {
                int fac = (A[i][col] * inv) % p;
                for (int j = col; j < 3; j++)
                    A[i][j] = modp(A[i][j] - fac * A[r][j], p);
            }
        }
        r++;
    }
    return r;
}

int main(int argc, char **argv) {
    int p = (argc >= 2) ? atoi(argv[1]) : 13;
    int t2[32], t3[32], t4[32];
    for (int t = 1; t < p; t++) {
        t2[t] = (t * t) % p;
        t3[t] = (t2[t] * t) % p;
        t4[t] = (t2[t] * t2[t]) % p;
    }
    long rc[4] = {0, 0, 0, 0};
    long rk3_tang_ok = 0;
    long total = 0;

    for (int a = 0; a < p; a++)
    for (int b = 0; b < p; b++)
    for (int c = 0; c < p; c++)
    for (int d = 0; d < p; d++)
    for (int e = 0; e < p; e++)
    for (int f = 0; f < p; f++) {
        int ok = 1;
        for (int t = 1; t < p; t++) {
            int q11 = (a * t2[t] - 2 * b * t + c) % p;
            if (q11 < 0) q11 += p;
            int q22 = (a * t4[t] - 2 * d * t2[t] + f) % p;
            if (q22 < 0) q22 += p;
            int q12 = (a * t3[t] - b * t2[t] - d * t + e) % p;
            if (q12 < 0) q12 += p;
            if ((q11 * q22 - q12 * q12) % p != 0) { ok = 0; break; }
        }
        if (ok) {
            int M[3][3] = {{a, b, d}, {b, c, e}, {d, e, f}};
            int rk = rank3(M, p);
            rc[rk]++;
            total++;
            if (rk == 3) {
                int match = 1;
                for (int t = 1; t < p; t++) {
                    int q11 = modp(a * t2[t] - 2 * b * t + c, p);
                    int q22 = modp(a * t4[t] - 2 * d * t2[t] + f, p);
                    int q12 = modp(a * t3[t] - b * t2[t] - d * t + e, p);
                    int l1 = t % p;
                    int l2 = (2 * t2[t]) % p;
                    if (modp(q11 * l2 * l2 - q22 * l1 * l1, p) != 0 ||
                        modp(q12 * l1 - q11 * l2, p) != 0 ||
                        (q11 == 0 && q22 == 0)) {
                        match = 0;
                        break;
                    }
                }
                if (match) rk3_tang_ok++;
            }
        }
    }
    printf("p=%2d Spalte H_0 (C99): gueltig=%ld raenge={0:%ld, 1:%ld, 2:%ld, 3:%ld} rk3_tangenz_ok=%ld\n",
           p, total, rc[0], rc[1], rc[2], rc[3], rk3_tang_ok);
    return 0;
}
