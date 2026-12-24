/* Gegenlese STAERKE5-SS: endlicher Koerper GF(p^n), n<=3, q<=32, als Tabellen.
   Elemente 0..q-1 = Ziffern zur Basis p (Polynombasis). Eigenbau, nur stdlib. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define GFMAX 32
static int Q, P, NN;
static int ADD[GFMAX][GFMAX], SUB[GFMAX][GFMAX], MUL[GFMAX][GFMAX], NEG[GFMAX], INV[GFMAX];

static void gf_init(int q)
{
    int p = 2, n = 0, t, a, b, i, j, code, found = 0;
    int irr[4] = {0, 0, 0, 0};
    while (q % p) p++;
    for (t = q; t > 1; t /= p) { if (t % p) { fprintf(stderr, "q keine Primzahlpotenz\n"); exit(1); } n++; }
    if (n > 3 || q > GFMAX) { fprintf(stderr, "q zu gross\n"); exit(1); }
    Q = q; P = p; NN = n;
    if (n > 1) {
        /* normiertes Polynom x^n + irr[n-1]x^(n-1)+...+irr[0] ohne Nullstelle in F_p (n<=3: irreduzibel) */
        for (code = 0; code < q && !found; code++) {
            int c[4], r, ok = 1;
            for (i = 0, t = code; i < n; i++, t /= p) c[i] = t % p;
            for (r = 0; r < p && ok; r++) {
                int v = 1, pw; /* Horner */
                v = 1;
                for (i = n - 1; i >= 0; i--) v = (v * r + c[i]) % p;
                (void)pw;
                if (v == 0) ok = 0;
            }
            if (ok) { for (i = 0; i < n; i++) irr[i] = c[i]; found = 1; }
        }
        if (!found) { fprintf(stderr, "kein irreduzibles Polynom\n"); exit(1); }
    }
    for (a = 0; a < q; a++) for (b = 0; b < q; b++) {
        int da[4] = {0,0,0,0}, db[4] = {0,0,0,0}, pr[8] = {0,0,0,0,0,0,0,0}, s = 0, d = 0, m = 0, w;
        for (i = 0, t = a; i < n; i++, t /= p) da[i] = t % p;
        for (i = 0, t = b; i < n; i++, t /= p) db[i] = t % p;
        for (i = n - 1; i >= 0; i--) { s = s * p + (da[i] + db[i]) % p; d = d * p + (da[i] - db[i] + p) % p; }
        ADD[a][b] = s; SUB[a][b] = d;
        for (i = 0; i < n; i++) for (j = 0; j < n; j++) pr[i + j] = (pr[i + j] + da[i] * db[j]) % p;
        for (w = 2 * n - 2; w >= n; w--) { /* x^w = -sum irr[i] x^(w-n+i) */
            int cf = pr[w]; pr[w] = 0;
            for (i = 0; i < n; i++) pr[w - n + i] = ((pr[w - n + i] - cf * irr[i]) % p + p) % p;
        }
        for (i = n - 1; i >= 0; i--) m = m * p + pr[i];
        MUL[a][b] = m;
    }
    for (a = 0; a < q; a++) NEG[a] = SUB[0][a];
    INV[0] = 0;
    for (a = 1; a < q; a++) { int c = 0; for (b = 1; b < q; b++) if (MUL[a][b] == 1) { INV[a] = b; c++; } if (c != 1) { fprintf(stderr, "kein Koerper\n"); exit(1); } }
    /* Selbstkontrolle: Assoziativitaet, Distributivitaet */
    for (a = 0; a < q; a++) for (b = 0; b < q; b++) for (t = 0; t < q; t++) {
        if (MUL[MUL[a][b]][t] != MUL[a][MUL[b][t]] || MUL[a][ADD[b][t]] != ADD[MUL[a][b]][MUL[a][t]] || ADD[ADD[a][b]][t] != ADD[a][ADD[b][t]] || MUL[a][b] != MUL[b][a]) { fprintf(stderr, "Koerperaxiom verletzt\n"); exit(1); }
    }
}
