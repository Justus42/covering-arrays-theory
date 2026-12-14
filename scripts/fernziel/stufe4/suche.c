/* Stufe 4: lokale Suche nach S im r-Flach der Summenhuelle mit grossem
 * sigma_r(S) - lambda * e(S).
 *
 * Huelle L = {x in G^r : sum x_i = 0}, G = Z_q (q prim), (Z_2)^h (q = 4, 8)
 * oder (Z_3)^2 (q = 9).  S ⊆ L trifft jede 2-Flaeche (harte Bedingung, in
 * jedem Schritt erhalten).  Kugelbild: k(a) = Zahl der S-Punkte im Abstand 1
 * von a (a nicht in L); (p, m) ist bedient, wenn p nicht in S und auf der
 * Achsengerade durch p in Richtung m ein a mit k(a) >= 2 liegt.
 *
 * Simuliertes Abkuehlen ueber Einzelschritte (Punkt hinzu / Punkt weg) und
 * Tausch.  Start: lineare Transversale (g = (0,1,...,r-1), q prim) oder S = L
 * (Schalter start=voll), oder Datei.
 *
 * Aufruf: suche q r lambda schritte seed [T0] [T1] [start: mds|voll|DATEI] [e_fest]
 * Mit e_fest > 0: |S| = q^(r-2) + e_fest bleibt fest (nur Tausch, beliebige
 * Paare), Zielwert ist sigma; lambda wird dann nicht benutzt.
 * Ausgabe: bester Zielwert, e, sigma, |S| und die Punkte von S (eine Zeile
 * je Punkt, Koordinaten durch Leerzeichen getrennt) nach "S:".
 *
 * Nur Standardbibliothek.  cc -O2 -o suche suche.c -lm
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define RMAX 8
static int q, r, NP;          /* NP = q^r */
static int pw[RMAX + 1];
static int addt[32][32], negt[32];
static uint8_t *inL, *inS;    /* je Punkt von [q]^r */
static int8_t *kk;            /* k(a) */
static int *cnt;              /* je Achsengerade: Zahl der a mit k >= 2 */
static int *lpt;              /* je Achsengerade: ihr L-Punkt */
static int *uF;               /* je 2-Flaeche: |S ∩ F| */
static int nS, sigma;
static int npairs, pi_[64], pj_[64];
static int *Lpts, nL;

static uint64_t rs;
static inline uint64_t rnd(void) {
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs;
}
static inline double rnd01(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static inline int coord(int x, int i) { return (x / pw[i]) % q; }
static inline int lineid(int x, int m) { return (x - coord(x, m) * pw[m]) * r + m; }
static inline int faceid(int x, int t) {
    int i = pi_[t], j = pj_[t];
    return (x - coord(x, i) * pw[i] - coord(x, j) * pw[j]) * npairs + t;
}
static int summe(int x) {
    int t = 0;
    for (int i = 0; i < r; i++) t = addt[t][coord(x, i)];
    return t;
}

/* k(a) aendert sich um d; Achsengeraden nachfuehren */
static inline void kchange(int a, int d) {
    int alt = kk[a], neu = alt + d;
    kk[a] = (int8_t)neu;
    if ((alt >= 2) == (neu >= 2)) return;
    int s = (neu >= 2) ? 1 : -1;
    for (int m = 0; m < r; m++) {
        int l = lineid(a, m);
        int c0 = cnt[l];
        cnt[l] = c0 + s;
        if (!inS[lpt[l]]) {
            if (c0 == 0 && s == 1) sigma++;
            else if (c0 == 1 && s == -1) sigma--;
        }
    }
}

static void toggle(int x) {   /* x in L */
    int d = inS[x] ? -1 : 1;
    /* Achsengeraden durch x: ihr L-Punkt ist x */
    for (int m = 0; m < r; m++) {
        int l = lineid(x, m);
        if (cnt[l] > 0) sigma -= d;   /* hinzu: nicht mehr Loch; weg: Loch */
    }
    inS[x] = (uint8_t)(1 - inS[x]);
    nS += d;
    for (int t = 0; t < npairs; t++) uF[faceid(x, t)] += d;
    for (int i = 0; i < r; i++) {
        int xi = coord(x, i), base = x - xi * pw[i];
        for (int c = 0; c < q; c++)
            if (c != xi) kchange(base + c * pw[i], d);
    }
}

static inline int entfernbar(int x) {
    for (int t = 0; t < npairs; t++)
        if (uF[faceid(x, t)] < 2) return 0;
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "suche q r lambda schritte seed [T0] [T1] [start]\n"); return 2; }
    q = atoi(argv[1]); r = atoi(argv[2]);
    double lambda = atof(argv[3]);
    long long schritte = atoll(argv[4]);
    rs = 88172645463325252ULL ^ (uint64_t)atoll(argv[5]) * 0x9E3779B97F4A7C15ULL;
    double T0 = argc > 6 ? atof(argv[6]) : 3.0, T1 = argc > 7 ? atof(argv[7]) : 0.2;
    const char *start = argc > 8 ? argv[8] : "mds";
    int efest = argc > 9 ? atoi(argv[9]) : 0;
    for (int i = 0; i < 20; i++) rnd();

    /* Gruppe */
    int p = (q == 4 || q == 8) ? 2 : (q == 9 ? 3 : q);
    for (int a = 0; a < q; a++)
        for (int b = 0; b < q; b++) {
            int s = 0, m = 1, x = a, y = b;
            while (x || y) { s += ((x % p + y % p) % p) * m; m *= p; x /= p; y /= p; }
            addt[a][b] = s;
        }
    for (int a = 0; a < q; a++)
        for (int b = 0; b < q; b++) if (addt[a][b] == 0) negt[a] = b;
    pw[0] = 1; for (int i = 1; i <= r; i++) pw[i] = pw[i - 1] * q;
    NP = pw[r];
    npairs = 0;
    for (int i = 0; i < r; i++) for (int j = i + 1; j < r; j++) { pi_[npairs] = i; pj_[npairs] = j; npairs++; }

    inL = calloc(NP, 1); inS = calloc(NP, 1); kk = calloc(NP, 1);
    cnt = calloc((size_t)NP * r, sizeof(int)); lpt = calloc((size_t)NP * r, sizeof(int));
    uF = calloc((size_t)NP * npairs, sizeof(int));
    Lpts = malloc(sizeof(int) * (NP / q)); nL = 0;
    for (int x = 0; x < NP; x++) if (summe(x) == 0) { inL[x] = 1; Lpts[nL++] = x; }
    for (int li = 0; li < nL; li++) {
        int x = Lpts[li];
        for (int m = 0; m < r; m++) lpt[lineid(x, m)] = x;
    }
    nS = 0; sigma = 0;
    int base = pw[r - 2];

    if (!strcmp(start, "voll")) {
        for (int li = 0; li < nL; li++) toggle(Lpts[li]);
    } else if (!strcmp(start, "mds")) {
        if (p != q || r > q) { fprintf(stderr, "mds nur fuer q prim, r <= q\n"); return 2; }
        for (int li = 0; li < nL; li++) {
            int x = Lpts[li], t = 0;
            for (int i = 0; i < r; i++) t = (t + i * coord(x, i)) % q;
            if (t == 0) toggle(x);
        }
    } else {
        FILE *f = fopen(start, "r");
        if (!f) { perror(start); return 2; }
        int v, i = 0, x = 0;
        while (fscanf(f, "%d", &v) == 1) {
            x += v * pw[i]; i++;
            if (i == r) { if (!inL[x] || inS[x]) { fprintf(stderr, "Startdatei fehlerhaft\n"); return 2; } toggle(x); i = 0; x = 0; }
        }
        fclose(f);
    }
    for (int li = 0; li < nL; li++)
        for (int t = 0; t < npairs; t++)
            if (uF[faceid(Lpts[li], t)] < 1) { fprintf(stderr, "Start trifft nicht jede Flaeche\n"); return 2; }

    if (efest > 0) {
        lambda = 0.0;
        while (nS < base + efest) { int x = Lpts[rnd() % nL]; if (!inS[x]) toggle(x); }
        /* Ausduennen: entfernbare Punkte streichen; steckt die Menge fest
         * (minimal blockierend, aber zu gross), dann Zufallstausch innerhalb
         * einer Flaeche und weiter streichen.  Hoechstens `schritte` Versuche. */
        long long versuche = 0;
        while (nS > base + efest && versuche < schritte) {
            versuche++;
            int x = Lpts[rnd() % nL];
            if (!inS[x]) continue;
            if (entfernbar(x)) { toggle(x); continue; }
            int t = (int)(rnd() % npairs), i = pi_[t], j = pj_[t];
            int c = (int)(rnd() % q), xi = coord(x, i), xj = coord(x, j);
            if (c == xi) continue;
            int nj = addt[xj][addt[xi][negt[c]]];
            int y = x + (c - xi) * pw[i] + (nj - xj) * pw[j];
            if (inS[y]) continue;
            toggle(y);
            if (!entfernbar(x)) { toggle(y); continue; }
            toggle(x);
        }
        if (nS > base + efest) {
            printf("Ausduennen erreicht e_fest nicht: e=%d nach %lld Versuchen\n", nS - base, versuche);
            return 1;
        }
        printf("Ausduennen: %lld Versuche bis e=%d\n", versuche, nS - base);
    }
    double obj = sigma - lambda * (nS - base), best = -1e30;
    uint8_t *bestS = malloc(NP);
    int beste = 0, bests = 0;
    long long acc = 0;
    for (long long it = 0; it < schritte; it++) {
        double T = T0 * pow(T1 / T0, (double)it / (double)schritte);
        int x = Lpts[rnd() % nL];
        int y = -1;
        if (efest > 0) {
            if (!inS[x]) continue;
            if (rnd() & 1) {
                y = Lpts[rnd() % nL];
            } else {
                int t = (int)(rnd() % npairs), i = pi_[t], j = pj_[t];
                int c = (int)(rnd() % q), xi = coord(x, i), xj = coord(x, j);
                if (c == xi) continue;
                int nj = addt[xj][addt[xi][negt[c]]];
                y = x + (c - xi) * pw[i] + (nj - xj) * pw[j];
            }
            if (inS[y]) continue;
            toggle(y);
            if (!entfernbar(x)) { toggle(y); continue; }
            toggle(x);
        } else if (inS[x]) {
            /* weg, oder Tausch mit einem Punkt einer Flaeche durch x */
            if (rnd() & 1) {
                int t = (int)(rnd() % npairs), i = pi_[t], j = pj_[t];
                int c = (int)(rnd() % q), xi = coord(x, i), xj = coord(x, j);
                if (c == xi) continue;
                /* y: i-Wert c, j-Wert so, dass Summe bleibt */
                int nj = addt[xj][addt[xi][negt[c]]];
                y = x + (c - xi) * pw[i] + (nj - xj) * pw[j];
                if (inS[y]) continue;
                toggle(y);
                if (!entfernbar(x)) { toggle(y); continue; }
                toggle(x);
            } else {
                if (!entfernbar(x)) continue;
                toggle(x);
            }
        } else {
            toggle(x);
        }
        double neu = sigma - lambda * (nS - base);
        if (neu >= obj || rnd01() < exp((neu - obj) / T)) {
            obj = neu; acc++;
            if (obj > best && nS > base) {
                best = obj; beste = nS - base; bests = sigma;
                memcpy(bestS, inS, NP);
            }
        } else {
            toggle(x);
            if (y >= 0) toggle(y);
        }
    }
    printf("q=%d r=%d lambda=%g schritte=%lld seed=%s T0=%g T1=%g start=%s e_fest=%d\n",
           q, r, lambda, schritte, argv[5], T0, T1, start, efest);
    printf("bester Zielwert=%g e=%d sigma=%d sigma/e=%.4f angenommen=%lld\n",
           best, beste, bests, beste ? (double)bests / beste : 0.0, acc);
    printf("S:\n");
    for (int li = 0; li < nL; li++) {
        int x = Lpts[li];
        if (bestS[x]) {
            for (int i = 0; i < r; i++) printf(i ? " %d" : "%d", coord(x, i));
            printf("\n");
        }
    }
    return 0;
}
