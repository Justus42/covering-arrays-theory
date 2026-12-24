/* Gegenlese STAERKE5-SS, Aufgabe 2 (d) optional: PG(2,8), Lage ((oo),{x=0,l_oo}).
   1. alle Boegen der Form (Funktionen auf F_8*, keine drei Punkte kollinear) durch Tiefensuche;
   2. alle Netze = exakte Ueberdeckungen der 1344 Punktpaare durch Boegen (Algorithmus X, verkettete Listen);
   3. je Netz: a-regulaer und b-regulaer? (Ergaenzungspunkt je Bogen durch Probieren; gleiche Punkte => punktfremd)
   Eigenbau, unabhaengig von ueberdeckung.c / typ.c. */
#include "gl_gf.h"

#define NX 7
#define MAXB 20000
static unsigned char bw[MAXB][NX]; static int nb = 0;
static int Ea[MAXB], Eb[MAXB], nEa[MAXB], nEb[MAXB], cls[MAXB];
static int cur[NX];

static void gen(int k)
{
    int y, i, j;
    if (k == NX) { for (i = 0; i < NX; i++) bw[nb][i] = (unsigned char)cur[i]; nb++; return; }
    for (y = 0; y < Q; y++) {
        int ok = 1;
        for (i = 0; i < k && ok; i++) for (j = i + 1; j < k && ok; j++) {
            /* Punkte (i+1,cur[i]), (j+1,cur[j]), (k+1,y) kollinear? */
            int xi = i + 1, xj = j + 1, xk = k + 1;
            if (MUL[SUB[cur[j]][cur[i]]][SUB[xk][xi]] == MUL[SUB[y][cur[i]]][SUB[xj][xi]]) ok = 0;
        }
        if (ok) { cur[k] = y; gen(k + 1); }
    }
}

/* Algorithmus X */
#define NCOL 1344
#define MAXN (NCOL + 1 + MAXB * 21 + 8)
static int Lf[MAXN], Rt[MAXN], Up[MAXN], Dn[MAXN], Cl[MAXN], Rw[MAXN], Sz[NCOL + 1];
static int sol[64];
static long long nsol = 0, nnodes = 0, n_areg = 0, n_breg = 0, n_both = 0, n_pure = 0, n_fiber_bad = 0;

static void cover(int c)
{
    int i, j;
    Rt[Lf[c]] = Rt[c]; Lf[Rt[c]] = Lf[c];
    for (i = Dn[c]; i != c; i = Dn[i]) for (j = Rt[i]; j != i; j = Rt[j]) { Dn[Up[j]] = Dn[j]; Up[Dn[j]] = Up[j]; Sz[Cl[j]]--; }
}
static void uncover(int c)
{
    int i, j;
    for (i = Up[c]; i != c; i = Up[i]) for (j = Lf[i]; j != i; j = Lf[j]) { Sz[Cl[j]]++; Dn[Up[j]] = j; Up[Dn[j]] = j; }
    Rt[Lf[c]] = c; Lf[Rt[c]] = c;
}

static int regular(const int *E)
{
    /* Boegen mit gleichem Ergaenzungspunkt punktfremd; je Punkt genau 8 Boegen */
    int cnt[8], i, k, e, ok = 1; unsigned seen[8][NX];
    memset(cnt, 0, sizeof cnt); memset(seen, 0, sizeof seen);
    for (i = 0; i < 64; i++) {
        int b = sol[i]; e = E[b]; cnt[e]++;
        for (k = 0; k < NX; k++) { if (seen[e][k] >> bw[b][k] & 1u) ok = 0; seen[e][k] |= 1u << bw[b][k]; }
    }
    for (e = 0; e < 8; e++) if (cnt[e] != 8) { ok = 0; }
    return ok;
}

static void solution(void)
{
    int i, a, b, pure = 1;
    nsol++;
    for (i = 0; i < 64; i++) if (nEa[sol[i]] != 1 || nEb[sol[i]] != 1) n_fiber_bad++;
    a = regular(Ea); b = regular(Eb);
    n_areg += a; n_breg += b; n_both += (a && b);
    for (i = 1; i < 64; i++) if (cls[sol[i]] != cls[sol[0]]) pure = 0;
    n_pure += pure;
}

static void search(int k)
{
    int c, best = -1, bs = 1 << 30, r, j;
    nnodes++;
    if (Rt[0] == 0) { solution(); return; }
    for (c = Rt[0]; c != 0; c = Rt[c]) if (Sz[c] < bs) { bs = Sz[c]; best = c; }
    if (bs == 0) return;
    cover(best);
    for (r = Dn[best]; r != best; r = Dn[r]) {
        sol[k] = Rw[r];
        for (j = Rt[r]; j != r; j = Rt[j]) cover(Cl[j]);
        search(k + 1);
        for (j = Lf[r]; j != r; j = Lf[j]) uncover(Cl[j]);
    }
    uncover(best);
}

int main(void)
{
    int i, j, k, v, m, nn, b, hEa[9], hEb[9], g, c, a0, b0, x, x0, ncls = 0, unclassified = 0, pairs70 = 1 << 30, pmax = 0;
    static int paircnt[NCOL];
    gf_init(8);
    gen(0);
    memset(hEa, 0, sizeof hEa); memset(hEb, 0, sizeof hEb);
    for (b = 0; b < nb; b++) {
        nEa[b] = nEb[b] = 0; cls[b] = -1;
        for (v = 0; v < 8; v++) { /* (0,v): Steigungen (f(x)-v)/x verschieden */
            unsigned seen = 0; int ok = 1;
            for (k = 0; k < NX; k++) { int s = MUL[SUB[bw[b][k]][v]][INV[k + 1]]; if (seen >> s & 1u) ok = 0; seen |= 1u << s; }
            if (ok) { nEa[b]++; Ea[b] = v; }
        }
        for (m = 0; m < 8; m++) { /* (m): f(x)-mx verschieden */
            unsigned seen = 0; int ok = 1;
            for (k = 0; k < NX; k++) { int d = SUB[bw[b][k]][MUL[m][k + 1]]; if (seen >> d & 1u) ok = 0; seen |= 1u << d; }
            if (ok) { nEb[b]++; Eb[b] = m; }
        }
        hEa[nEa[b]]++; hEb[nEb[b]]++;
    }
    /* Klassen (g,c) der reinen Netze */
    for (g = 0; g < 10; g++) for (c = 1; c < 8; c++) {
        for (a0 = 0; a0 < 8; a0++) for (b0 = 0; b0 < 8; b0++) {
            unsigned char w[NX];
            for (x = 1; x < 8; x++) {
                int gv;
                if (g == 0) gv = MUL[x][x];
                else if (g == 1) gv = MUL[MUL[x][x]][MUL[x][x]];
                else { x0 = g - 2; gv = (x == x0) ? 0 : INV[ADD[x][x0]]; }
                w[x - 1] = (unsigned char)ADD[ADD[a0][MUL[b0][x]]][MUL[c][gv]];
            }
            for (b = 0; b < nb; b++) if (!memcmp(bw[b], w, NX)) { if (cls[b] >= 0 && cls[b] != ncls) unclassified += 1000000; cls[b] = ncls; break; }
            if (b == nb) unclassified += 1000;
        }
        ncls++;
    }
    for (b = 0; b < nb; b++) if (cls[b] < 0) unclassified++;
    printf("PG(2,8), Lage ((oo),{x=0,l_oo}): Boegen der Form %d (erwartet 4480 = 10*8^2*7)\n", nb);
    printf("  Ergaenzungspunkte auf a je Bogen (Anzahl 0,1,2,..): %d %d %d %d; auf l_oo: %d %d %d %d\n", hEa[0], hEa[1], hEa[2], hEa[3], hEb[0], hEb[1], hEb[2], hEb[3]);
    printf("  Boegen ausserhalb der 70 reinen Netze / Zuordnungsfehler: %d\n", unclassified);
    /* Spalten: Paar (i<j, yi, yj) */
    nn = NCOL + 1;
    for (c = 0; c <= NCOL; c++) { Lf[c] = c - 1; Rt[c] = c + 1; Up[c] = Dn[c] = c; Sz[c] = 0; }
    Lf[0] = NCOL; Rt[NCOL] = 0;
    for (b = 0; b < nb; b++) {
        int first = -1, pi = 0;
        for (i = 0; i < NX; i++) for (j = i + 1; j < NX; j++, pi++) {
            int col = 1 + pi * 64 + bw[b][i] * 8 + bw[b][j];
            paircnt[col - 1]++;
            Cl[nn] = col; Rw[nn] = b; Up[nn] = Up[col]; Dn[nn] = col; Dn[Up[col]] = nn; Up[col] = nn; Sz[col]++;
            if (first < 0) { first = nn; Lf[nn] = Rt[nn] = nn; }
            else { Lf[nn] = Lf[first]; Rt[nn] = first; Rt[Lf[first]] = nn; Lf[first] = nn; }
            nn++;
        }
    }
    for (c = 0; c < NCOL; c++) { if (paircnt[c] < pairs70) pairs70 = paircnt[c]; if (paircnt[c] > pmax) pmax = paircnt[c]; }
    printf("  Boegen je Punktpaar: min %d max %d (erwartet 70)\n", pairs70, pmax);
    search(0);
    printf("  Netze (exakte Ueberdeckungen der 1344 Punktpaare): %lld, Suchknoten %lld\n", nsol, nnodes);
    printf("  davon rein (alle 64 Boegen aus einem der 70 reinen Netze): %lld, gemischt: %lld\n", n_pure, nsol - n_pure);
    printf("  a-regulaer: %lld, b-regulaer: %lld, beides: %lld; Boegen in Netzen ohne eindeutigen Ergaenzungspunkt: %lld\n", n_areg, n_breg, n_both, n_fiber_bad);
    return 0;
}
