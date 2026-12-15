/* Lokale Suche: Ueberdeckung S fester Groesse b0+m mit moeglichst vielen
 * Kugeln k >= 2 (N_{>=2}).  Instanz von gen.py auf stdin.
 *
 *   sa m schritte seed [T0 T1 W start]   < instanz
 *
 * Ziel: N2 - W * (Zahl unbedeckter Bloecke).  Zug: Tausch eines Punktes von S
 * gegen einen Punkt ausserhalb.  Temperatur geometrisch T0 -> T1.
 * start = 'zuf' (zufaellig) oder Dateiname mit Punktindizes (je Zeile einer).
 * Ausgabe: beste Ueberdeckung (unbedeckt = 0) mit N2, N_k-Histogramm,
 * Paarsumme Pi = sum_B u_B(u_B-1) ueber Bloecke (mit Vielfachheit der
 * Bloecke, wie erzeugt), Quotienten N2/m; die Punktindizes nach 'S '.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static unsigned long long rs;
static inline unsigned long long rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double urnd(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

int n, b0, r, nb, nk;
int *bstart, *bpts;            /* Bloecke CSR */
int *kpts;                     /* Kugeln, je r */
int *pbs, *pb;                 /* Punkt -> Bloecke CSR */
int *pks, *pk;                 /* Punkt -> Kugeln CSR */
int *occ, *kc, *in;
long N2, unc;

static void toggle(int x, int add) {
    int s = add ? 1 : -1;
    in[x] = add;
    for (int t = pks[x]; t < pks[x + 1]; t++) {
        int k = pk[t];
        if (add) { if (++kc[k] == 2) N2++; }
        else { if (kc[k]-- == 2) N2--; }
    }
    for (int t = pbs[x]; t < pbs[x + 1]; t++) {
        int b = pb[t];
        if (add) { if (occ[b]++ == 0) unc--; }
        else { if (--occ[b] == 0) unc++; }
    }
    (void)s;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "sa m schritte seed [T0 T1 W start]\n"); return 1; }
    int m = atoi(argv[1]);
    long steps = atol(argv[2]);
    rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[3]) * 2654435761ULL;
    for (int i = 0; i < 10; i++) rnd();
    double T0 = argc > 4 ? atof(argv[4]) : 2.0, T1 = argc > 5 ? atof(argv[5]) : 0.05;
    double W = argc > 6 ? atof(argv[6]) : 0;
    const char *start = argc > 7 ? argv[7] : "zuf";
    char line[1 << 16];
    if (!fgets(line, sizeof line, stdin)) return 1;
    printf("%s", line);
    if (scanf("%d %d %d %d %d", &n, &b0, &r, &nb, &nk) != 5) return 1;
    if (W <= 0) W = 2.0 * r;
    bstart = malloc((nb + 1) * sizeof(int));
    int cap = 0;
    bpts = NULL;
    bstart[0] = 0;
    for (int b = 0; b < nb; b++) {
        int L; if (scanf("%d", &L) != 1) return 1;
        if (bstart[b] + L > cap) { cap = 2 * (bstart[b] + L) + 1024; bpts = realloc(bpts, cap * sizeof(int)); }
        for (int j = 0; j < L; j++) if (scanf("%d", &bpts[bstart[b] + j]) != 1) return 1;
        bstart[b + 1] = bstart[b] + L;
    }
    kpts = malloc((size_t)nk * r * sizeof(int));
    for (long t = 0; t < (long)nk * r; t++) if (scanf("%d", &kpts[t]) != 1) return 1;
    pbs = calloc(n + 1, sizeof(int)); pks = calloc(n + 1, sizeof(int));
    for (int t = 0; t < bstart[nb]; t++) pbs[bpts[t] + 1]++;
    for (long t = 0; t < (long)nk * r; t++) pks[kpts[t] + 1]++;
    for (int i = 0; i < n; i++) { pbs[i + 1] += pbs[i]; pks[i + 1] += pks[i]; }
    pb = malloc(bstart[nb] * sizeof(int)); pk = malloc((size_t)nk * r * sizeof(int));
    int *f1 = calloc(n, sizeof(int)), *f2 = calloc(n, sizeof(int));
    for (int b = 0; b < nb; b++) for (int t = bstart[b]; t < bstart[b + 1]; t++) { int x = bpts[t]; pb[pbs[x] + f1[x]++] = b; }
    for (int k = 0; k < nk; k++) for (int j = 0; j < r; j++) { int x = kpts[k * r + j]; pk[pks[x] + f2[x]++] = k; }
    occ = calloc(nb, sizeof(int)); kc = calloc(nk, sizeof(int)); in = calloc(n, sizeof(int));
    double lam = 0; int varm = 0;
    if (m <= 0) { varm = 1; lam = -m / 100.0; m = n - b0; }
    int size = b0 + m;
    int *Sl = malloc(n * sizeof(int)), *pos = malloc(n * sizeof(int));  /* Sl[0..size) = S, Rest = Komplement */
    for (int i = 0; i < n; i++) { Sl[i] = i; pos[i] = i; }
    unc = nb; N2 = 0;
    if (strcmp(start, "zuf") == 0) {
        for (int i = 0; i < n; i++) { int j = i + rnd() % (n - i); int t = Sl[i]; Sl[i] = Sl[j]; Sl[j] = t; }
    } else {
        FILE *f = fopen(start, "r"); int x, c = 0;
        int *mark = calloc(n, sizeof(int));
        while (fscanf(f, "%d", &x) == 1) { if (!mark[x]) { mark[x] = 1; c++; } }
        fclose(f);
        int a = 0;
        for (int i = 0; i < n; i++) if (mark[i]) Sl[a++] = i;
        for (int i = 0; i < n; i++) if (!mark[i]) Sl[a++] = i;
        if (c < size) { /* zufaellig auffuellen */
            for (int i = c; i < n; i++) { int j = i + rnd() % (n - i); int t = Sl[i]; Sl[i] = Sl[j]; Sl[j] = t; }
        } else if (c > size) {
            for (int i = 0; i < c; i++) { int j = i + rnd() % (c - i); int t = Sl[i]; Sl[i] = Sl[j]; Sl[j] = t; }
        }
        free(mark);
    }
    for (int i = 0; i < n; i++) pos[Sl[i]] = i;
    for (int i = 0; i < size; i++) toggle(Sl[i], 1);
    if (varm) {
        /* Start: alle Punkte (immer Ueberdeckung) */
        for (int i = 0; i < n; i++) if (!in[i]) toggle(i, 1);
        double cur = N2 - lam * (n - b0) - W * unc; double bestr = -1; int bsz = 0;
        int *bS = malloc(n * sizeof(int));
        double lT0 = log(T0), lT1 = log(T1);
        int sz = n;
        for (long st = 0; st < steps; st++) {
            double T = exp(lT0 + (lT1 - lT0) * (double)st / steps);
            int x = rnd() % n;
            int add = !in[x];
            if (!add && sz <= b0 + 1) continue;
            toggle(x, add); sz += add ? 1 : -1;
            double nw = N2 - lam * (sz - b0) - W * unc;
            if (nw >= cur || urnd() < exp((nw - cur) / T)) {
                cur = nw;
                if (unc == 0 && sz > b0 && (double)N2 / (sz - b0) > bestr + 1e-12) {
                    bestr = (double)N2 / (sz - b0); bsz = 0;
                    for (int i = 0; i < n; i++) if (in[i]) bS[bsz++] = i;
                }
            } else { toggle(x, !add); sz += add ? -1 : 1; }
        }
        for (int i = 0; i < n; i++) if (in[i]) toggle(i, 0);
        for (int i = 0; i < bsz; i++) toggle(bS[i], 1);
        m = bsz - b0; size = bsz;
        long hist[64] = {0}; long Pi = 0;
        for (int k = 0; k < nk; k++) hist[kc[k] < 63 ? kc[k] : 63]++;
        for (int b = 0; b < nb; b++) Pi += (long)occ[b] * (occ[b] - 1);
        printf("lam=%.2f m=%d |S|=%d unbedeckt=%ld N2=%ld N2/m=%.4f Pi=%ld Pi/m=%.4f\n", lam, m, size, unc, N2, (double)N2 / m, Pi, (double)Pi / m);
        printf("Nk:");
        for (int k = 0; k <= r; k++) printf(" %ld", hist[k]);
        printf("\nS");
        for (int i = 0; i < size; i++) printf(" %d", bS[i]);
        printf("\n");
        return 0;
    }
    double cur = N2 - W * unc;
    long best = -1; int *bestS = malloc(size * sizeof(int));
    /* Startzustand zaehlt mit (wichtig bei Start in einer Ueberdeckung); keine
       Zufallszahl, die Laeufe mit Zufallsstart bleiben unveraendert */
    if (unc == 0) { best = N2; memcpy(bestS, Sl, size * sizeof(int)); }
    double lT0 = log(T0), lT1 = log(T1);
    for (long st = 0; st < steps; st++) {
        double T = exp(lT0 + (lT1 - lT0) * (double)st / steps);
        int ia = rnd() % size, ib = size + rnd() % (n - size);
        int x = Sl[ia], y = Sl[ib];
        toggle(x, 0); toggle(y, 1);
        double nw = N2 - W * unc;
        if (nw >= cur || urnd() < exp((nw - cur) / T)) {
            cur = nw; Sl[ia] = y; Sl[ib] = x; pos[y] = ia; pos[x] = ib;
            if (unc == 0 && N2 > best) { best = N2; memcpy(bestS, Sl, size * sizeof(int)); }
        } else { toggle(y, 0); toggle(x, 1); }
    }
    if (best < 0) { printf("KEINE Ueberdeckung gefunden (m=%d)\n", m); return 0; }
    /* neu aufbauen und auswerten */
    for (int i = 0; i < n; i++) if (in[i]) toggle(i, 0);
    for (int i = 0; i < size; i++) toggle(bestS[i], 1);
    long hist[64] = {0}; long Pi = 0;
    for (int k = 0; k < nk; k++) hist[kc[k] < 63 ? kc[k] : 63]++;
    for (int b = 0; b < nb; b++) Pi += (long)occ[b] * (occ[b] - 1);
    printf("m=%d |S|=%d unbedeckt=%ld N2=%ld N2/m=%.4f Pi=%ld Pi/m=%.4f\n", m, size, unc, N2, (double)N2 / m, Pi, (double)Pi / m);
    printf("Nk:");
    for (int k = 0; k <= r; k++) printf(" %ld", hist[k]);
    printf("\nS");
    for (int i = 0; i < size; i++) printf(" %d", bestS[i]);
    printf("\n");
    return 0;
}
