/* planar_bent.c -- alle planaren Funktionen f: F_p^n -> F_p^n (q = 27: p=3, n=3; q = 25: p=5, n=2) bis auf
 * affine Aequivalenz, und Vermutung (S) fuer jede.
 *
 * f planar <=> jede Komponente b.f (b != 0) ist bent.  Die bent-Funktionen modulo affiner Funktionen bilden eine
 * Menge B im Raum V der normierten Funktionen (g(0) = g(e_i) = 0); planare f modulo affiner Abbildungen und
 * Basiswechsel in der Ausgabe <-> n-dim. Teilraeume von V, deren Elemente ausser 0 alle in B liegen.
 * Schritte: (1) B per Tiefensuche (Ableitungen ausgeglichen), Pruefung per Walsh; (2) Vertreter f_1 der Bahnen von
 * AGL(n,p) x F_p^* auf B; (3) alle Teilraeume, die f_1 enthalten; (4) fuer jeden: alle additiven M mit f + M
 * hoechstens 2-zu-1; jedes solche f + M muss punktsymmetrisch sein ((S)).  Dazu Grad der Komponenten.
 * Invariant unter f -> E f(Ax + a) + affin ist nicht (S) fuer ein einzelnes f, sondern die Aussage "(S) fuer alle
 * f + affin"; genau die wird hier fuer jeden Teilraum vollstaendig geprueft (alle additiven M; Konstanten aendern
 * nichts).
 * Aufruf: planar_bent p n.  Nur Standardbibliothek und libm.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#define QM 27
static int p, n, q, lim, PW[8], SUB[QM][QM], ADDV[QM][QM];
typedef struct { unsigned char v[QM]; } Fn;
static Fn *B; static long nb = 0, capb = 0;
static unsigned char g[QM]; static int cntd[QM][8];
static int vadd(int a, int b, int s) { int r = 0, pw = 1; for (int i = 0; i < n; i++) { r += ((a % p + s * (b % p)) % p + p) % p * pw; a /= p; b /= p; pw *= p; } return r; }
static int fixiert(int x) { if (x == 0) return 1; for (int i = 0; i < n; i++) if (x == PW[i]) return 1; return 0; }
static uint64_t key(const Fn *f) { uint64_t k = 0; for (int x = q - 1; x >= 0; x--) k = k * p + f->v[x]; return k; }
/* Hashmenge */
static uint64_t *HK; static long HS;
static void hput(uint64_t k) { long h = (long)((k * 0x9E3779B97F4A7C15ULL) >> 20) % HS; while (HK[h] != UINT64_MAX) { if (HK[h] == k) return; h = (h + 1) % HS; } HK[h] = k; }
static int hhas(uint64_t k) { long h = (long)((k * 0x9E3779B97F4A7C15ULL) >> 20) % HS; while (HK[h] != UINT64_MAX) { if (HK[h] == k) return 1; h = (h + 1) % HS; } return 0; }
static long hidx(uint64_t k) { long h = (long)((k * 0x9E3779B97F4A7C15ULL) >> 20) % HS; while (HK[h] != UINT64_MAX) { if (HK[h] == k) return h; h = (h + 1) % HS; } return -1; }
static void bent_dfs(int x) {
    if (x == q) { if (nb == capb) { capb = capb ? 2 * capb : 1024; B = realloc(B, sizeof(Fn) * capb); } memcpy(B[nb].v, g, QM); nb++; return; }
    int hi = fixiert(x) ? 0 : p - 1;
    for (int v = 0; v <= hi; v++) { g[x] = v; int ok = 1, y;
        for (y = 0; y < x; y++) { int w1 = ((v - g[y]) % p + p) % p; if (++cntd[SUB[x][y]][w1] > lim) ok = 0; if (++cntd[SUB[y][x]][(p - w1) % p] > lim) ok = 0; }
        if (ok) bent_dfs(x + 1);
        for (int z = 0; z < y; z++) { int w1 = ((v - g[z]) % p + p) % p; cntd[SUB[x][z]][w1]--; cntd[SUB[z][x]][(p - w1) % p]--; } }
}
static int walsh_ok(const Fn *f) {
    for (int u = 0; u < q; u++) { double re = 0, im = 0;
        for (int x = 0; x < q; x++) { int dot = 0, a = u, b = x; for (int i = 0; i < n; i++) { dot += (a % p) * (b % p); a /= p; b /= p; }
            double ph = 2 * M_PI * ((f->v[x] + dot) % p) / p; re += cos(ph); im += sin(ph); }
        if (fabs(re * re + im * im - q) > 1e-6) return 0; }
    return 1; }
static void lin(Fn *r, const Fn *a, int s, const Fn *b, int t) { for (int x = 0; x < q; x++) r->v[x] = (s * a->v[x] + t * b->v[x]) % p; }
static void normiere(Fn *h) { int h0 = h->v[0], c[8]; for (int i = 0; i < n; i++) c[i] = (h->v[PW[i]] - h0 + p) % p;
    for (int x = 0; x < q; x++) { int s = h0, t = x; for (int i = 0; i < n; i++) { s += (t % p) * c[i]; t /= p; } h->v[x] = ((h->v[x] - s) % p + p) % p; } }
/* algebraischer Grad (reduziertes Polynom) */
static int grad(const Fn *f) {
    int c[QM]; for (int x = 0; x < q; x++) c[x] = f->v[x];
    int Vi[8][8], A[8][16];
    for (int i = 0; i < p; i++) for (int j = 0; j < 2 * p; j++) { int t = 1; for (int k = 0; k < j; k++) t = t * i % p; A[i][j] = j < p ? t : (j - p == i); }
    for (int col = 0; col < p; col++) { int piv = col; while (!A[piv][col]) piv++; for (int j = 0; j < 2 * p; j++) { int h = A[piv][j]; A[piv][j] = A[col][j]; A[col][j] = h; }
        int inv = 1; while (A[col][col] * inv % p != 1) inv++; for (int j = 0; j < 2 * p; j++) A[col][j] = A[col][j] * inv % p;
        for (int i = 0; i < p; i++) if (i != col && A[i][col]) { int fa = A[i][col]; for (int j = 0; j < 2 * p; j++) A[i][j] = ((A[i][j] - fa * A[col][j]) % p + p) % p; } }
    for (int i = 0; i < p; i++) for (int j = 0; j < p; j++) Vi[i][j] = A[i][j + p];
    for (int v = 0; v < n; v++) { int s = PW[v]; for (int base = 0; base < q; base++) { if ((base / s) % p) continue; int val[8];
        for (int x = 0; x < p; x++) val[x] = c[base + x * s];
        for (int k = 0; k < p; k++) { int t = 0; for (int x = 0; x < p; x++) t += Vi[k][x] * val[x]; c[base + k * s] = t % p; } } }
    int gr = 0; for (int a = 0; a < q; a++) if (c[a]) { int d = 0, t = a; for (int i = 0; i < n; i++) { d += t % p; t /= p; } if (d > gr) gr = d; }
    return gr; }

static long nsub = 0, nquad = 0, s_ok = 0, s_verl = 0, kandM = 0, fehl = 0;
static void pruefe(Fn *bas) {   /* f = (bas[0..n-1]); Planaritaet unabhaengig, Grad, (S) fuer alle f + M */
    nsub++;
    int fv[QM]; for (int x = 0; x < q; x++) { int r2 = 0; for (int i = n - 1; i >= 0; i--) r2 = r2 * p + bas[i].v[x]; fv[x] = r2; }
    for (int d = 1; d < q; d++) { int sn[QM] = {0}; for (int x = 0; x < q; x++) { int w = SUB[fv[ADDV[x][d]]][fv[x]]; if (sn[w]++) { fehl++; break; } } }
    int quad = 1; for (int i = 0; i < n; i++) if (grad(&bas[i]) > 2) quad = 0;
    nquad += quad;
    long tot = 1; for (int i = 0; i < n * n; i++) tot *= p;
    for (long m = 0; m < tot; m++) { int col[8], t = (int)m; for (int i = 0; i < n; i++) { col[i] = t % q; t /= q; }
        int gv[QM], cnt[QM] = {0};
        for (int x = 0; x < q; x++) { int r2 = 0, tt = x; for (int i = 0; i < n; i++) { for (int s = 0; s < tt % p; s++) r2 = ADDV[r2][col[i]]; tt /= p; } gv[x] = ADDV[fv[x]][r2]; cnt[gv[x]]++; }
        int ok = 1, sing = -1; for (int x = 0; x < q; x++) { if (cnt[gv[x]] > 2) { ok = 0; break; } if (cnt[gv[x]] == 1) sing = x; }
        if (!ok) continue; kandM++;
        int sym = 1; for (int x = 0; x < q && sym; x++) if (gv[ADDV[sing][x]] != gv[SUB[sing][x]]) sym = 0;
        if (sym) s_ok++; else { s_verl++; printf("GEGENBEISPIEL zu (S)\n"); } }
}

int main(int argc, char **argv) {
    p = atoi(argv[1]); n = atoi(argv[2]); q = 1; for (int i = 0; i < n; i++) { PW[i] = q; q *= p; } lim = q / p;
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { SUB[a][b] = vadd(a, b, -1); ADDV[a][b] = vadd(a, b, 1); }
    clock_t t0 = clock();
    bent_dfs(0);
    long wf = 0, gr[32] = {0}; for (long i = 0; i < nb; i++) { if (!walsh_ok(&B[i])) wf++; gr[grad(&B[i])]++; }
    printf("q = %d: normierte bent-Funktionen |B| = %ld, Walsh-Fehler %ld; Grade:", q, nb, wf);
    for (int d = 0; d < 32; d++) if (gr[d]) printf(" %d:%ld", d, gr[d]); printf("\n");
    HS = 4 * nb + 7; HK = malloc(sizeof(uint64_t) * HS); for (long i = 0; i < HS; i++) HK[i] = UINT64_MAX;
    for (long i = 0; i < nb; i++) hput(key(&B[i]));
    /* AGL(n,p): Matrizen A (Spalten A e_i), Verschiebung a */
    int ng = 0; int (*GL)[8] = malloc(sizeof(int[8]) * 20000);
    { long tot = 1; for (int i = 0; i < n * n; i++) tot *= p;
      for (long m = 0; m < tot; m++) { int col[8], t = (int)m; for (int i = 0; i < n; i++) { col[i] = t % q; t /= q; }
          /* invertierbar: Bilder aller nichtnull Kombinationen != 0 */
          int ok = 1; for (int c = 1; c < q && ok; c++) { int r = 0, cc = c; for (int i = 0; i < n; i++) { for (int k = 0; k < cc % p; k++) r = ADDV[r][col[i]]; cc /= p; } if (!r) ok = 0; }
          if (ok) { for (int i = 0; i < n; i++) GL[ng][i] = col[i]; ng++; } } }
    int (*IMG)[QM] = malloc(sizeof(int[QM]) * ng);   /* IMG[g][x] = A x */
    for (int k = 0; k < ng; k++) for (int x = 0; x < q; x++) { int r = 0, t = x; for (int i = 0; i < n; i++) { for (int s = 0; s < t % p; s++) r = ADDV[r][GL[k][i]]; t /= p; } IMG[k][x] = r; }
    /* Bahnvertreter */
    unsigned char *seen = calloc(HS, 1); long *rep = malloc(sizeof(long) * nb), nrep = 0;
    long *bahn = calloc(nb, sizeof(long));
    for (long i = 0; i < nb; i++) { long hi = hidx(key(&B[i])); if (seen[hi]) continue; rep[nrep++] = i;
        long vorher = 0; for (long t = 0; t < HS; t++) vorher += seen[t];
        for (int k = 0; k < ng; k++) for (int a = 0; a < q; a++) for (int l = 1; l < p; l++) { Fn h;
            for (int x = 0; x < q; x++) h.v[x] = (l * B[i].v[ADDV[IMG[k][x]][a]]) % p; normiere(&h); long hj = hidx(key(&h));
            if (hj < 0) { printf("FEHLER: Bild nicht bent\n"); return 1; } seen[hj] = 1; }
        long nachher = 0; for (long t = 0; t < HS; t++) nachher += seen[t]; bahn[nrep - 1] = nachher - vorher; }
    printf("|GL(%d,%d)| = %d; Bahnen von AGL x F_p^* auf B: %ld\n", n, p, ng, nrep);
    /* Teilraeume mit f_1 = Vertreter */
    for (long r = 0; r < nrep; r++) { Fn *f1 = &B[rep[r]];
        long *P = malloc(sizeof(long) * nb), np = 0;
        for (long j = 0; j < nb; j++) { int ok = 1; for (int l = 1; l < p && ok; l++) { Fn h; lin(&h, f1, l, &B[j], 1); if (!hhas(key(&h))) ok = 0; } if (ok) P[np++] = j; }
        /* P: g mit l f1 + g in B fuer alle l != 0 (also g nicht in <f1>, da 0 nicht in B) */
        long cnt_r = 0; Fn bas[3];
        for (long a2 = 0; a2 < np; a2++) {
            if (n == 2) { bas[0] = *f1; bas[1] = B[P[a2]]; pruefe(bas); cnt_r++; continue; }
            for (long a3 = a2 + 1; a3 < np; a3++) { int ok = 1;
                for (int x = 0; x < p && ok; x++) for (int y = 0; y < p && ok; y++) { Fn h, h2; lin(&h, f1, x, &B[P[a2]], y); lin(&h2, &h, 1, &B[P[a3]], 1); if (!hhas(key(&h2))) ok = 0; }
                if (!ok) continue;
                bas[0] = *f1; bas[1] = B[P[a2]]; bas[2] = B[P[a3]]; pruefe(bas); cnt_r++; }
        }
        free(P);
        printf("  Vertreter %ld: Grad %d, Bahnlaenge %ld, |P| = %ld, Teilraeume mit diesem ersten Element %ld\n", r, grad(f1), bahn[r], np, cnt_r);
    }
    printf("Teilraeume (planare f, je mit einem Bahnvertreter als erster Komponente, mit Wiederholungen): %ld, davon alle Basiskomponenten quadratisch: %ld\n", nsub, nquad);
    printf("(S): additive M mit f + M hoechstens 2-zu-1: %ld, davon punktsymmetrisch %ld, nicht punktsymmetrisch %ld; Planaritaetsfehler %ld\n", kandM, s_ok, s_verl, fehl);
    fprintf(stderr, "CPU %.1f s\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}
