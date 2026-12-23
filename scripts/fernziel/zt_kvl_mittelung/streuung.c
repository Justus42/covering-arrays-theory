/* Streuung der Paarmasse pi_U in H/U (V1 aus R3_TQ_ZT_GEGENLESE_OPUS.md, Teil 2).
 *
 * H = F_q^6 (Quotientenrang 7), n = q+1 Spaltenpunkte c_i, D = Menge der Sekantenrichtungen.
 * Fuer jeden Unterraum U der Kodimension 3, der mindestens eine Richtung aus D enthaelt
 * (jedes U genau einmal), wird gezaehlt:
 *   coll(l) = Zahl geordneter Paare (a,b), a != b, mit c_a - c_b in (U + l) \ U,
 *             fuer jeden Punkt l der projektiven Ebene P(H/U);
 *   pin     = Zahl ungeordneter Paare mit c_a - c_b in U;
 *   S1      = max coll / (n(n-1)),  Sq = (Summe der q groessten coll) / (n(n-1)),
 *   Qr      = Summe coll^2 / (n(n-1))   (= 2, wenn alle Richtungen modulo U verschieden);
 *   reich   = Anteil der Klassen [f] in P(U^perp) mit N(f) <= pin + 1
 *             (N(f) = Zahl ungeordneter Paare mit f(c_a) = f(c_b));
 *   Lambda  = 2 (max_{[f] in P(U^perp)} N(f) - pin) / (n(n-1)) = groesste Paarmasse auf einer
 *             Geraden von P(H/U), d.h. auf einer Ebene durch null in H/U.
 * Zusaetzlich die Streuung unter den reichen U (Mitgliedskandidaten, pin <= 2, Reichtum >= 1/8
 * bzw. >= 1/4): Anzahl, max S1, max Sq, max Qr.
 * Lagen: M  Momentkurve (t,...,t^6) plus ein Zufallspunkt;
 *        Z  q+1 Zufallspunkte;
 *        HM Momentkurve (t,...,t^5,0) in der Hyperebene x6 = 0 plus ein Punkt mit x6 = 1;
 *        RD Redei-Lage: (s(t), s(t)^((q+1)/2), r(t), 0) mit s(1) = s(0), sonst s = id,
 *           r Zufall, plus ein Punkt mit x6 = 1.
 * Aufruf: streuung q LAGE threads.  Nur std-C, pthreads.  Primzahl q <= 13.
 */
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define D 6
#define MAXN 16
#define MAXP (13 * 13 + 13 + 1)

static int q, n, NP;
static int inv[32];
static int col[MAXN][D];
static int dirv[MAXN * MAXN][D];
static int ndir;
static int pairdir[MAXN][MAXN];
static int ptl[MAXP][14];   /* Geraden durch einen Punkt */
static int nthreads;
static char lage[8];

static uint64_t rs = 20261223ULL;
static int rnd(int m) {
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17;
    return (int)(rs % (uint64_t)m);
}
static int md(long x) { x %= q; return (int)(x < 0 ? x + q : x); }
static int pw(int a, int e) { int r = 1; while (e--) r = md((long)r * a); return r; }

/* projektiver Index eines Vektors aus F_q^3 (nicht null) */
static int pidx(int a, int b, int c) {
    if (a) { int i = inv[a]; return md((long)b * i) * q + md((long)c * i); }
    if (b) { int i = inv[b]; return q * q + md((long)c * i); }
    return q * q + q;
}
static void pvec(int idx, int *v) {
    if (idx < q * q) { v[0] = 1; v[1] = idx / q; v[2] = idx % q; }
    else if (idx < q * q + q) { v[0] = 0; v[1] = 1; v[2] = idx - q * q; }
    else { v[0] = 0; v[1] = 0; v[2] = 1; }
}

static int rank_rows(int rows[][D], int nr) {
    int m[16][D]; memcpy(m, rows, sizeof(int) * D * nr);
    int r = 0;
    for (int c = 0; c < D && r < nr; c++) {
        int pv = -1;
        for (int i = r; i < nr; i++) if (m[i][c]) { pv = i; break; }
        if (pv < 0) continue;
        for (int j = 0; j < D; j++) { int t = m[r][j]; m[r][j] = m[pv][j]; m[pv][j] = t; }
        int iv = inv[m[r][c]];
        for (int j = 0; j < D; j++) m[r][j] = md((long)m[r][j] * iv);
        for (int i = 0; i < nr; i++) if (i != r && m[i][c]) {
            int f = m[i][c];
            for (int j = 0; j < D; j++) m[i][j] = md(m[i][j] - (long)f * m[r][j]);
        }
        r++;
    }
    return r;
}

static void baue_lage(void) {
    int ok;
    do {
        ok = 1;
        int phi_e = (q + 1) / 2;
        for (int t = 0; t < q; t++) {
            if (!strcmp(lage, "M")) { int x = 1; for (int j = 0; j < D; j++) { x = md((long)x * t); col[t][j] = x; } }
            else if (!strcmp(lage, "Z")) { for (int j = 0; j < D; j++) col[t][j] = rnd(q); }
            else if (!strcmp(lage, "HM")) { int x = 1; for (int j = 0; j < 5; j++) { x = md((long)x * t); col[t][j] = x; } col[t][5] = 0; }
            else if (!strcmp(lage, "RD")) {
                int s = (t == 1) ? 0 : t;
                col[t][0] = s; col[t][1] = pw(s, phi_e);
                col[t][2] = rnd(q); col[t][3] = rnd(q); col[t][4] = rnd(q); col[t][5] = 0;
            }
        }
        for (int j = 0; j < D; j++) col[q][j] = rnd(q);
        if (!strcmp(lage, "HM") || !strcmp(lage, "RD")) col[q][5] = 1;
        /* verschieden, affin aufspannend */
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++)
            if (!memcmp(col[a], col[b], sizeof(int) * D)) ok = 0;
        int rows[16][D];
        for (int a = 1; a < n; a++) for (int j = 0; j < D; j++) rows[a - 1][j] = md(col[a][j] - col[0][j]);
        if (rank_rows(rows, n - 1 < 16 ? n - 1 : 16) < D) ok = 0;
    } while (!ok);
    /* Richtungen */
    ndir = 0;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
        int v[D]; for (int j = 0; j < D; j++) v[j] = md(col[b][j] - col[a][j]);
        int f = 0; while (!v[f]) f++;
        int iv = inv[v[f]]; for (int j = 0; j < D; j++) v[j] = md((long)v[j] * iv);
        int found = -1;
        for (int e = 0; e < ndir; e++) if (!memcmp(dirv[e], v, sizeof(v))) { found = e; break; }
        if (found < 0) { memcpy(dirv[ndir], v, sizeof(v)); found = ndir++; }
        pairdir[a][b] = pairdir[b][a] = found;
    }
}

typedef struct {
    int tid;
    long long nU[4];            /* pin = 1, 2, >=3 ; [0] gesamt */
    long long nU_pi0;           /* U in Pi0 (x6 in U^perp) */
    double maxS1[2], maxSq[2], maxQr[2], maxLam[2];   /* [0] pin<=2, [1] alle */
    double maxLam_nopi0;
    double maxSq_pi0, minSq_pi0, maxreich_pi0, minLam_pi0;
    double sumreich; long long nreich;
    long long hist[11];          /* Lambda-Histogramm, pin<=2 */
    long long nkonz;             /* Lambda >= 1/2, pin<=2 */
    double maxreich_konz;
    long long nkonz_reich;       /* Lambda >= 1/2 und reich >= 1/4 */
    long long nkonz_reich_nopi0;
    double spez_S1, spez_Sq, spez_Qr, spez_reich, spez_Lam; int spez_pin, spez_bild; int spez_hit;
    long long nr[2]; double r_S1[2], r_Sq[2], r_Qr[2];   /* reiche U, pin<=2: [0] >= 1/8, [1] >= 1/4 */
} Erg;

static void *arbeite(void *arg) {
    Erg *E = (Erg *)arg;
    int coll[MAXP], N[MAXP], touched[MAXP];
    memset(coll, 0, sizeof(coll));
    for (int vi = E->tid; vi < ndir; vi += nthreads) {
        int *v = dirv[vi];
        int p0 = 0; while (!v[p0]) p0++;           /* v[p0] = 1 */
        int B[5][D], bv[5][MAXN], nb = 0;
        for (int j = 0; j < D; j++) if (j != p0) {
            memset(B[nb], 0, sizeof(B[nb]));
            B[nb][j] = 1; B[nb][p0] = md(-v[j]);
            for (int i = 0; i < n; i++) { long s = 0; for (int t = 0; t < D; t++) s += (long)B[nb][t] * col[i][t]; bv[nb][i] = md(s); }
            nb++;
        }
        /* alle 3-dim Unterraeume von F_q^5 (RREF) */
        for (int p1 = 0; p1 < 5; p1++) for (int p2 = p1 + 1; p2 < 5; p2++) for (int p3 = p2 + 1; p3 < 5; p3++) {
            int piv[3] = {p1, p2, p3};
            int fr[3][5], nf[3];
            for (int k = 0; k < 3; k++) { nf[k] = 0; for (int j = piv[k] + 1; j < 5; j++) if (j != p1 && j != p2 && j != p3) fr[k][nf[k]++] = j; }
            int tot = nf[0] + nf[1] + nf[2];
            long long cnt = 1; for (int t = 0; t < tot; t++) cnt *= q;
            for (long long z = 0; z < cnt; z++) {
                int R[3][5]; memset(R, 0, sizeof(R));
                long long zz = z;
                for (int k = 0; k < 3; k++) { R[k][piv[k]] = 1; for (int t = 0; t < nf[k]; t++) { R[k][fr[k][t]] = (int)(zz % q); zz /= q; } }
                int P[MAXN][3];
                for (int i = 0; i < n; i++) for (int k = 0; k < 3; k++) { long s = 0; for (int j = 0; j < 5; j++) s += (long)R[k][j] * bv[j][i]; P[i][k] = md(s); }
                /* Paare in U; nur verarbeiten, wenn vi die kleinste Richtung in U ist */
                int pin = 0, mind = 1 << 30;
                for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++)
                    if (P[a][0] == P[b][0] && P[a][1] == P[b][1] && P[a][2] == P[b][2]) { pin++; if (pairdir[a][b] < mind) mind = pairdir[a][b]; }
                if (mind != vi) continue;
                int nt = 0;
                for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
                    int x = md(P[a][0] - P[b][0]), y = md(P[a][1] - P[b][1]), w = md(P[a][2] - P[b][2]);
                    if (!x && !y && !w) continue;
                    int id = pidx(x, y, w);
                    if (!coll[id]) touched[nt++] = id;
                    coll[id] += 2;
                }
                int nn = n * (n - 1);
                int mx = 0; long Q = 0; int cnts[MAXN * MAXN + 2]; memset(cnts, 0, sizeof(int) * (nn + 2));
                for (int t = 0; t < nt; t++) { int c = coll[touched[t]]; if (c > mx) mx = c; Q += (long)c * c; cnts[c]++; }
                long top = 0; int need = q;
                for (int c = nn; c > 0 && need > 0; c--) { int take = cnts[c] < need ? cnts[c] : need; top += (long)take * c; need -= take; }
                double S1 = (double)mx / nn, Sq = (double)top / nn, Qr = (double)Q / nn;
                /* U in Pi0? Formen in Originalkoordinaten */
                int rows[4][D];
                for (int k = 0; k < 3; k++) for (int t = 0; t < D; t++) { long s = 0; for (int j = 0; j < 5; j++) s += (long)R[k][j] * B[j][t]; rows[k][t] = md(s); }
                memset(rows[3], 0, sizeof(rows[3])); rows[3][5] = 1;
                int inpi0 = (rank_rows(rows, 4) == 3);
                int spez = 1;   /* U^perp = <x1, x2, x6> ? */
                for (int k = 0; k < 3; k++) if (rows[k][2] || rows[k][3] || rows[k][4]) spez = 0;
                /* Reichtum: N(Linie) = pin + Summe coll/2 ueber Punkte der Linie */
                double reich, Lam;
                {
                    for (int L = 0; L < NP; L++) N[L] = pin;
                    for (int t = 0; t < nt; t++) { int id = touched[t]; for (int s = 0; s <= q; s++) N[ptl[id][s]] += coll[id] / 2; }
                    int rc = 0, mxN = 0; for (int L = 0; L < NP; L++) { if (N[L] <= pin + 1) rc++; if (N[L] > mxN) mxN = N[L]; }
                    reich = (double)rc / NP;
                    Lam = 2.0 * (mxN - pin) / nn;
                    E->sumreich += reich; E->nreich++;
                }
                if (spez) {
                    E->spez_hit = 1; E->spez_S1 = S1; E->spez_Sq = Sq; E->spez_Qr = Qr; E->spez_reich = reich; E->spez_pin = pin; E->spez_Lam = Lam;
                    int bild = nt; E->spez_bild = bild;
                }
                for (int t = 0; t < nt; t++) coll[touched[t]] = 0;
                E->nU[0]++; E->nU[pin >= 3 ? 3 : pin]++;
                for (int s = 0; s < 2; s++) {
                    if (s == 0 && pin > 2) continue;
                    if (S1 > E->maxS1[s]) E->maxS1[s] = S1;
                    if (Sq > E->maxSq[s]) E->maxSq[s] = Sq;
                    if (Qr > E->maxQr[s]) E->maxQr[s] = Qr;
                    if (Lam > E->maxLam[s]) E->maxLam[s] = Lam;
                }
                if (pin <= 2) {
                    for (int r = 0; r < 2; r++) if (reich >= (r ? 0.25 : 0.125)) {
                        E->nr[r]++;
                        if (S1 > E->r_S1[r]) E->r_S1[r] = S1;
                        if (Sq > E->r_Sq[r]) E->r_Sq[r] = Sq;
                        if (Qr > E->r_Qr[r]) E->r_Qr[r] = Qr;
                    }
                    if (!inpi0 && Lam > E->maxLam_nopi0) E->maxLam_nopi0 = Lam;
                    int h = (int)(Lam * 10); if (h > 10) h = 10; E->hist[h]++;
                    if (Lam >= 0.5) {
                        E->nkonz++;
                        if (reich > E->maxreich_konz) E->maxreich_konz = reich;
                        if (reich >= 0.25) { E->nkonz_reich++; if (!inpi0) E->nkonz_reich_nopi0++; }
                    }
                }
                if (inpi0) {
                    E->nU_pi0++;
                    if (Sq > E->maxSq_pi0) E->maxSq_pi0 = Sq;
                    if (Sq < E->minSq_pi0) E->minSq_pi0 = Sq;
                    if (reich > E->maxreich_pi0) E->maxreich_pi0 = reich;
                    if (Lam < E->minLam_pi0) E->minLam_pi0 = Lam;
                }
            }
        }
    }
    return NULL;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: streuung q LAGE threads\n"); return 1; }
    q = atoi(argv[1]); strncpy(lage, argv[2], 7); nthreads = atoi(argv[3]);
    n = q + 1; NP = q * q + q + 1;
    for (int a = 1; a < q; a++) for (int b = 1; b < q; b++) if (a * b % q == 1) inv[a] = b;
    /* Geraden durch Punkte */
    for (int P = 0; P < NP; P++) {
        int pv[3]; pvec(P, pv); int c = 0;
        for (int L = 0; L < NP; L++) { int lv[3]; pvec(L, lv); if (md((long)pv[0] * lv[0] + (long)pv[1] * lv[1] + (long)pv[2] * lv[2]) == 0) ptl[P][c++] = L; }
        if (c != q + 1) { fprintf(stderr, "Inzidenzfehler\n"); return 1; }
    }
    baue_lage();
    pthread_t th[64]; Erg E[64];
    for (int t = 0; t < nthreads; t++) {
        memset(&E[t], 0, sizeof(Erg)); E[t].tid = t; E[t].minSq_pi0 = 9; E[t].minLam_pi0 = 9; E[t].maxreich_konz = -1; E[t].maxreich_pi0 = -1;
        pthread_create(&th[t], NULL, arbeite, &E[t]);
    }
    Erg G; memset(&G, 0, sizeof(G)); G.minSq_pi0 = 9; G.minLam_pi0 = 9; G.maxreich_konz = -1; G.maxreich_pi0 = -1;
    for (int t = 0; t < nthreads; t++) {
        pthread_join(th[t], NULL);
        for (int s = 0; s < 4; s++) G.nU[s] += E[t].nU[s];
        G.nU_pi0 += E[t].nU_pi0;
        for (int s = 0; s < 2; s++) {
            if (E[t].maxS1[s] > G.maxS1[s]) G.maxS1[s] = E[t].maxS1[s];
            if (E[t].maxSq[s] > G.maxSq[s]) G.maxSq[s] = E[t].maxSq[s];
            if (E[t].maxQr[s] > G.maxQr[s]) G.maxQr[s] = E[t].maxQr[s];
            if (E[t].maxLam[s] > G.maxLam[s]) G.maxLam[s] = E[t].maxLam[s];
        }
        if (E[t].maxLam_nopi0 > G.maxLam_nopi0) G.maxLam_nopi0 = E[t].maxLam_nopi0;
        if (E[t].minLam_pi0 < G.minLam_pi0) G.minLam_pi0 = E[t].minLam_pi0;
        if (E[t].maxSq_pi0 > G.maxSq_pi0) G.maxSq_pi0 = E[t].maxSq_pi0;
        if (E[t].minSq_pi0 < G.minSq_pi0) G.minSq_pi0 = E[t].minSq_pi0;
        if (E[t].maxreich_pi0 > G.maxreich_pi0) G.maxreich_pi0 = E[t].maxreich_pi0;
        G.sumreich += E[t].sumreich; G.nreich += E[t].nreich;
        for (int h = 0; h < 11; h++) G.hist[h] += E[t].hist[h];
        G.nkonz += E[t].nkonz; G.nkonz_reich += E[t].nkonz_reich; G.nkonz_reich_nopi0 += E[t].nkonz_reich_nopi0;
        if (E[t].maxreich_konz > G.maxreich_konz) G.maxreich_konz = E[t].maxreich_konz;
        for (int r = 0; r < 2; r++) {
            G.nr[r] += E[t].nr[r];
            if (E[t].r_S1[r] > G.r_S1[r]) G.r_S1[r] = E[t].r_S1[r];
            if (E[t].r_Sq[r] > G.r_Sq[r]) G.r_Sq[r] = E[t].r_Sq[r];
            if (E[t].r_Qr[r] > G.r_Qr[r]) G.r_Qr[r] = E[t].r_Qr[r];
        }
        if (E[t].spez_hit) { G.spez_hit = 1; G.spez_S1 = E[t].spez_S1; G.spez_Sq = E[t].spez_Sq; G.spez_Qr = E[t].spez_Qr; G.spez_reich = E[t].spez_reich; G.spez_Lam = E[t].spez_Lam; G.spez_pin = E[t].spez_pin; G.spez_bild = E[t].spez_bild; }
    }
    printf("q=%d Lage=%s n=%d k=%d (C(n,2)=%d)\n", q, lage, n, ndir, n * (n - 1) / 2);
    printf("  Spalten:"); for (int i = 0; i < n; i++) { printf(" ("); for (int j = 0; j < D; j++) printf("%d%s", col[i][j], j < D - 1 ? "," : ")"); } printf("\n");
    printf("  U (Kodim. 3, >=1 Richtung): %lld; pin=1: %lld, pin=2: %lld, pin>=3: %lld\n", G.nU[0], G.nU[1], G.nU[2], G.nU[3]);
    printf("  max S1 = %.4f / %.4f, max Sq = %.4f / %.4f, max Qr = %.3f / %.3f, max Lambda = %.4f / %.4f  (pin<=2 / alle)\n",
           G.maxS1[0], G.maxS1[1], G.maxSq[0], G.maxSq[1], G.maxQr[0], G.maxQr[1], G.maxLam[0], G.maxLam[1]);
    printf("  max Lambda ausserhalb Pi0 (pin<=2): %.4f\n", G.maxLam_nopi0);
    printf("  Lambda-Histogramm (pin<=2, Breite 0.1):");
    for (int h = 0; h < 11; h++) printf(" %lld", G.hist[h]);
    printf("\n");
    printf("  mittlerer Reichtum (%lld U): %.4f\n", G.nreich, G.nreich ? G.sumreich / G.nreich : -1.0);
    printf("  konzentriert (Lambda>=1/2, pin<=2): %lld; max Reichtum dort %.4f; davon reich (>=1/4): %lld, ausserhalb Pi0: %lld\n",
           G.nkonz, G.maxreich_konz, G.nkonz_reich, G.nkonz_reich_nopi0);
    printf("  U in Pi0 = {x6 = 0}: %lld; Sq in [%.4f, %.4f]; min Lambda %.4f; max Reichtum %.4f\n", G.nU_pi0, G.nU_pi0 ? G.minSq_pi0 : 0.0, G.maxSq_pi0, G.nU_pi0 ? G.minLam_pi0 : 0.0, G.maxreich_pi0);
    for (int r = 0; r < 2; r++)
        printf("  reich (>= %s, pin<=2): %lld U; max S1 %.4f, max Sq %.4f, max Qr %.3f\n",
               r ? "1/4" : "1/8", G.nr[r], G.r_S1[r], G.r_Sq[r], G.r_Qr[r]);
    if (G.spez_hit)
        printf("  U = <e3,e4,e5>: pin=%d, S1=%.4f, Sq=%.4f, Qr=%.3f, Lambda=%.4f, Bildpunkte=%d, Reichtum=%.4f\n",
               G.spez_pin, G.spez_S1, G.spez_Sq, G.spez_Qr, G.spez_Lam, G.spez_bild, G.spez_reich);
    return 0;
}
