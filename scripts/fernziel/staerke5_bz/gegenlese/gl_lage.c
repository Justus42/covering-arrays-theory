/* gl_lage.c -- Gegenlese zu STAERKE5-BZ: unabhaengige Zaehlungen in einer Lage (V; a, b).
 *
 * Eigenes Programm des Gegenlesers; benutzt weder profil.c noch boegen.c noch ueberdeckung.c.
 *
 * Aufruf: gl_lage EBENE V A B [-m MAX] [-bue] [-trans S] [-w DATEI] [-noarcs]
 *   EBENE: Datei, erste Zeile q, dann q^2+q+1 Geraden zu je q+1 Punktnummern.
 *   V: Punktnummer, A, B: Nummern zweier Geraden durch V (Zusatzgeraden a, b).
 *   -m MAX    Teilboegen nur bis MAX Punkte zaehlen (Voreinstellung q-1)
 *   -bue      Beruehrbueschel je Fahne zaehlen
 *   -trans S  Lemma T (a), (b) an S Pseudozufalls-Transversalen pruefen (nur q ungerade fuer (b));
 *             dazu das Histogramm der groessten Uebereinstimmung mit einer Geraden von Z (Zeile TRANSMAX)
 *   -w DATEI  Boegen der Form als Woerter schreiben (Position je sichtbarer Geraden)
 *   -noarcs   keine Boegen aufzaehlen (nur Teilboegen, Vierecke, Rang)
 * Die Teilboegen (rec, mit Auslassen von Geraden) und die Boegen (arcrec, ohne Auslassen, andere
 * Kollinearitaetspruefung) werden auf zwei getrennten Wegen gezaehlt; bei MAX = q-1 muss M_{q-1} = ARCS sein.
 *
 * Definitionen (aus dem Bericht, §1 und §4, hier neu programmiert):
 *   sichtbare Gerade = Gerade durch V ausser a, b; sichtbarer Punkt = Punkt != V darauf;
 *   Z = Geraden nicht durch V; Teilbogen der Form mit m Punkten = m sichtbare Punkte auf m
 *   verschiedenen sichtbaren Geraden, keine drei kollinear; Bogen der Form: m = q-1.
 *
 * Nur C-Standardbibliothek (und __int128 / __builtin_popcount von gcc), deterministisch.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define QMAX 16
#define NMAX (QMAX * QMAX + QMAX + 1)
typedef unsigned __int128 u128;

static int q, n, nv;
static int L[NMAX][QMAX + 1];
static short jn[NMAX][NMAX];      /* Gerade durch zwei Punkte */
static short mt[NMAX][NMAX];      /* Schnittpunkt zweier Geraden */
static int V, LA, LB;
static int vl[QMAX];              /* sichtbare Geraden */
static int vp[QMAX][QMAX];        /* vp[k][j]: j-ter Punkt != V auf der k-ten sichtbaren Geraden */
static int cls[NMAX];             /* -4: V, -2: auf a, -3: auf b, >= 0: Nummer der sichtbaren Geraden */
static int pos[NMAX];             /* Position auf der sichtbaren Geraden */
static signed char zpos[NMAX][QMAX]; /* zpos[z][k]: Position von z ∩ (k-te sichtbare Gerade), z in Z */
static int durchV[NMAX];

static void halt(const char *s) { fprintf(stderr, "FEHLER: %s\n", s); exit(2); }

/* ---------------------------------------------------------------- Teilboegen, Vierecke */
static unsigned long long M[QMAX + 1];
static int maxm;
static int ch[QMAX];
static unsigned long long E4, F2, G, Fab, Faa, Fbb, quadbad;
static unsigned long long conth[QMAX + 1];

static void quad(void)
{
    int d[3], e = 0, x, y, i;
    d[0] = mt[jn[ch[0]][ch[1]]][jn[ch[2]][ch[3]]];
    d[1] = mt[jn[ch[0]][ch[2]]][jn[ch[1]][ch[3]]];
    d[2] = mt[jn[ch[0]][ch[3]]][jn[ch[1]][ch[2]]];
    /* Behauptungen des Berichts: verschieden, keiner V, keiner auf einer der vier sichtbaren Geraden */
    if (d[0] == d[1] || d[0] == d[2] || d[1] == d[2]) quadbad++;
    for (x = 0; x < 3; x++) {
        if (cls[d[x]] == -4) quadbad++;
        for (i = 0; i < 4; i++) if (cls[d[x]] == cls[ch[i]]) quadbad++;
        if (cls[d[x]] < 0) e++;
    }
    E4 += e;
    for (x = 0; x < 3; x++) for (y = x + 1; y < 3; y++) {
        int cx = cls[d[x]], cy = cls[d[y]];
        if (cx < 0 && cy < 0) {
            F2++;
            if (cx != cy) Fab++; else if (cx == -2) Faa++; else Fbb++;
        }
        if (cx >= 0 && cx == cy) G++;
    }
}

static void rec(int start, int m, const unsigned *alw, unsigned used)
{
    int k, j, r, k2;
    M[m]++;
    if (m == 4) quad();
    if (m == nv - 1) {            /* genau eine freie sichtbare Gerade: Zahl der Fortsetzungen */
        for (k = 0; k < nv; k++) if (!(used >> k & 1)) conth[__builtin_popcount(alw[k])]++;
    }
    if (m == maxm) return;
    if (m == maxm - 1 && maxm >= 5) {
        for (k = start; k < nv; k++) M[maxm] += __builtin_popcount(alw[k]);
        return;
    }
    for (k = start; k < nv; k++) {
        unsigned a = alw[k];
        while (a) {
            unsigned nal[QMAX];
            int p;
            j = __builtin_ctz(a); a &= a - 1;
            p = vp[k][j];
            memcpy(nal, alw, sizeof(unsigned) * nv);
            for (r = 0; r < m; r++) {
                int z = jn[p][ch[r]];
                for (k2 = 0; k2 < nv; k2++) nal[k2] &= ~(1u << zpos[z][k2]);
            }
            ch[m] = p;
            rec(k + 1, m + 1, nal, used | 1u << k);
        }
    }
}

/* ---------------------------------------------------------------- Boegen der Form (zweiter Weg) */
static unsigned char *arcs; static long na, capa;   /* Woerter, je nv Positionen */
static int word[QMAX];
static int stamp[NMAX], stampc;  /* Marken: Verbindungsgeraden des neuen Punkts mit den frueheren muessen verschieden sein */

static void arcrec(int k)
{
    int j, r;
    if (k == nv) {
        if (na == capa) { capa = capa ? 2 * capa : 1024; arcs = realloc(arcs, capa * nv); if (!arcs) halt("Speicher"); }
        for (j = 0; j < nv; j++) arcs[na * nv + j] = (unsigned char)word[j];
        na++;
        return;
    }
    for (j = 0; j < q; j++) {
        int p = vp[k][j], ok = 1;
        stampc++;
        for (r = 0; r < k; r++) {
            int z = jn[p][vp[r][word[r]]];
            if (stamp[z] == stampc) { ok = 0; break; }   /* zwei fruehere Punkte auf derselben Geraden durch p */
            stamp[z] = stampc;
        }
        if (!ok) continue;
        word[k] = j;
        arcrec(k + 1);
    }
}

/* ---------------------------------------------------------------- Cliquen (Beruehrbueschel) */
static u128 adj[128];
static int pc128(u128 x) { return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); }
static int low128(u128 x) { uint64_t lo = (uint64_t)x; return lo ? __builtin_ctzll(lo) : 64 + __builtin_ctzll((uint64_t)(x >> 64)); }
static unsigned long long cliq(int size, u128 cand)
{
    unsigned long long t = 0;
    if (size == 0) return 1;
    while (cand) {
        int v = low128(cand);
        u128 nc;
        cand &= ~((u128)1 << v);
        nc = cand & adj[v];
        if (pc128(nc) >= size - 1) t += cliq(size - 1, nc);
    }
    return t;
}

/* ---------------------------------------------------------------- Rang ueber GF(2) */
static int rang_lage(void)
{
    static uint64_t rows[NMAX][5];
    int nr = 0, z, i, c, r, rank = 0, w = (n + 63) / 64;
    for (z = 0; z < n; z++) if (!durchV[z]) {
        memset(rows[nr], 0, sizeof rows[nr]);
        for (i = 0; i <= q; i++) rows[nr][L[z][i] / 64] |= 1ull << (L[z][i] % 64);   /* V kommt nicht vor */
        nr++;
    }
    for (c = 0; c < n && rank < nr; c++) {
        int piv = -1;
        for (r = rank; r < nr; r++) if (rows[r][c / 64] >> (c % 64) & 1) { piv = r; break; }
        if (piv < 0) continue;
        if (piv != rank) { uint64_t t[5]; memcpy(t, rows[piv], sizeof t); memcpy(rows[piv], rows[rank], sizeof t); memcpy(rows[rank], t, sizeof t); }
        for (r = 0; r < nr; r++) if (r != rank && (rows[r][c / 64] >> (c % 64) & 1))
            for (i = 0; i < w; i++) rows[r][i] ^= rows[rank][i];
        rank++;
    }
    return rank;
}

int main(int argc, char **argv)
{
    FILE *f;
    int i, j, k, l, m, p, r, z, bue = 0, trans = 0, noarcs = 0;
    const char *wfile = NULL;
    if (argc < 5) halt("Aufruf: gl_lage EBENE V A B [-m MAX] [-bue] [-trans S] [-w DATEI]");
    f = fopen(argv[1], "r");
    if (!f || fscanf(f, "%d", &q) != 1 || q < 3 || q > QMAX) halt("Ebene");
    n = q * q + q + 1; nv = q - 1; maxm = nv;
    V = atoi(argv[2]); LA = atoi(argv[3]); LB = atoi(argv[4]);
    for (i = 5; i < argc; i++) {
        if (!strcmp(argv[i], "-m")) maxm = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-bue")) bue = 1;
        else if (!strcmp(argv[i], "-trans")) trans = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-w")) wfile = argv[++i];
        else if (!strcmp(argv[i], "-noarcs")) noarcs = 1;
        else halt("Option");
    }
    if (maxm > nv) maxm = nv;
    for (l = 0; l < n; l++) for (i = 0; i <= q; i++)
        if (fscanf(f, "%d", &L[l][i]) != 1 || L[l][i] < 0 || L[l][i] >= n) halt("Geradenliste");
    fclose(f);
    /* Axiome: je zwei Punkte auf genau einer Geraden, je zwei Geraden genau ein Schnittpunkt */
    memset(jn, -1, sizeof jn); memset(mt, -1, sizeof mt);
    for (l = 0; l < n; l++) for (i = 0; i <= q; i++) for (j = 0; j <= q; j++) if (i != j) {
        if (L[l][i] == L[l][j] || jn[L[l][i]][L[l][j]] != -1) halt("Axiom Punktpaar");
        jn[L[l][i]][L[l][j]] = (short)l;
    }
    for (p = 0; p < n; p++) for (r = 0; r < n; r++) if (p != r && jn[p][r] < 0) halt("Axiom Verbindung");
    for (l = 0; l < n; l++) for (m = 0; m < n; m++) if (l != m) {
        int c = 0;
        for (i = 0; i <= q; i++) for (j = 0; j <= q; j++) if (L[l][i] == L[m][j]) { mt[l][m] = (short)L[l][i]; c++; }
        if (c != 1) halt("Axiom Schnitt");
    }
    /* Lage */
    for (l = 0; l < n; l++) { durchV[l] = 0; for (i = 0; i <= q; i++) if (L[l][i] == V) durchV[l] = 1; }
    if (LA == LB || !durchV[LA] || !durchV[LB]) halt("Lage");
    for (p = 0; p < n; p++) cls[p] = -9;
    cls[V] = -4; k = 0;
    for (l = 0; l < n; l++) if (durchV[l]) {
        if (l == LA || l == LB) { for (i = 0; i <= q; i++) if (L[l][i] != V) cls[L[l][i]] = (l == LA) ? -2 : -3; }
        else {
            j = 0;
            for (i = 0; i <= q; i++) if (L[l][i] != V) { vp[k][j] = L[l][i]; cls[L[l][i]] = k; pos[L[l][i]] = j; j++; }
            vl[k++] = l;
        }
    }
    if (k != nv) halt("sichtbare Geraden");
    for (p = 0; p < n; p++) if (cls[p] == -9) halt("Klassen");
    for (z = 0; z < n; z++) if (!durchV[z]) for (k = 0; k < nv; k++) zpos[z][k] = (signed char)pos[mt[z][vl[k]]];
    printf("Q %d\nLAGE %d %d %d\n", q, V, LA, LB);

    /* 1. Teilboegen M_m und Formvierecke (E4, F2, G) */
    {
        unsigned alw[QMAX];
        for (k = 0; k < nv; k++) alw[k] = (1u << q) - 1;
        rec(0, 0, alw, 0);
        printf("M");
        for (m = 0; m <= maxm; m++) printf(" %llu", M[m]);
        printf("\nQUAD %llu %llu %llu %llu %llu %llu %llu\n", E4, F2, G, Fab, Faa, Fbb, quadbad);
        if (maxm == nv) { printf("CONT"); for (i = 0; i <= q; i++) printf(" %llu", conth[i]); printf("\n"); }
    }

    /* 2. Viereckszahlen H, Psi, PhiA, PhiB nach der Definition im Bericht, dazu die beiden Zahlen,
     *    die im Ein- und Ausschluss von Lemma G (c) tatsaechlich auftreten (PsiAA, PsiBB). */
    {
        unsigned long long H = 0, Psi = 0, PhiA = 0, PhiB = 0, PsiAA = 0, PsiBB = 0;
        int s, s2, x, y, x2, y2, ia, ib, ja, jb;
        int pa[QMAX], pb[QMAX];
        j = 0; for (i = 0; i <= q; i++) if (L[LA][i] != V) pa[j++] = L[LA][i];
        j = 0; for (i = 0; i <= q; i++) if (L[LB][i] != V) pb[j++] = L[LB][i];
        /* Vierecke {X,Y} auf s, {X',Y'} auf s': Diagonalpunkte V, XX'∩YY', XY'∩YX' */
        for (s = 0; s < nv; s++) for (s2 = s + 1; s2 < nv; s2++)
            for (x = 0; x < q; x++) for (y = x + 1; y < q; y++)
                for (x2 = 0; x2 < q; x2++) for (y2 = x2 + 1; y2 < q; y2++) {
                    int X = vp[s][x], Y = vp[s][y], X2 = vp[s2][x2], Y2 = vp[s2][y2];
                    int c1 = cls[mt[jn[X][X2]][jn[Y][Y2]]], c2 = cls[mt[jn[X][Y2]][jn[Y][X2]]];
                    if ((c1 == -2 && c2 == -3) || (c1 == -3 && c2 == -2)) H++;
                    if (c1 == -2 && c2 == -2) PhiA++;
                    if (c1 == -3 && c2 == -3) PhiB++;
                }
        /* Psi: zwei Ecken auf a, zwei auf b; Diagonalpunkte V, AB∩A'B', AB'∩A'B; die beiden letzten mit V kollinear */
        for (ia = 0; ia < q; ia++) for (ja = ia + 1; ja < q; ja++)
            for (ib = 0; ib < q; ib++) for (jb = ib + 1; jb < q; jb++) {
                int d1 = mt[jn[pa[ia]][pb[ib]]][jn[pa[ja]][pb[jb]]], d2 = mt[jn[pa[ia]][pb[jb]]][jn[pa[ja]][pb[ib]]];
                if (cls[d1] < 0 || cls[d2] < 0) halt("Psi: Diagonalpunkt nicht sichtbar");
                if (cls[d1] == cls[d2]) Psi++;
            }
        /* PsiAA: zwei Ecken X, Y auf einer sichtbaren Geraden, Diagonalpunkte A, A' auf a, die beiden
         * uebrigen Ecken AX∩A'Y und AY∩A'X auf b.  PsiBB entsprechend. */
        for (ia = 0; ia < q; ia++) for (ja = ia + 1; ja < q; ja++)
            for (s = 0; s < nv; s++) for (x = 0; x < q; x++) for (y = x + 1; y < q; y++) {
                int X = vp[s][x], Y = vp[s][y];
                if (cls[mt[jn[pa[ia]][X]][jn[pa[ja]][Y]]] == -3 && cls[mt[jn[pa[ia]][Y]][jn[pa[ja]][X]]] == -3) PsiAA++;
                if (cls[mt[jn[pb[ia]][X]][jn[pb[ja]][Y]]] == -2 && cls[mt[jn[pb[ia]][Y]][jn[pb[ja]][X]]] == -2) PsiBB++;
            }
        printf("INV %llu %llu %llu %llu %llu %llu\n", H, Psi, PhiA, PhiB, PsiAA, PsiBB);
    }

    /* 3. Rang ueber GF(2): Geraden von Z gegen Punkte != V */
    printf("RANG %d\n", rang_lage());

    /* 4. Lemma T (a), (b) an Pseudozufalls-Transversalen */
    if (trans > 0) {
        uint64_t st = 88172645463325252ull;
        long bad = 0, narc = 0, mxh[QMAX + 1];
        int t;
        memset(mxh, 0, sizeof mxh);
        for (t = 0; t < trans; t++) {
            int w[QMAX], iz[NMAX], cnt[NMAX], odd = 0, mx = 0;
            for (k = 0; k < nv; k++) { st ^= st << 13; st ^= st >> 7; st ^= st << 17; w[k] = (int)(st % (uint64_t)q); }
            memset(iz, 0, sizeof iz); memset(cnt, 0, sizeof cnt);
            for (z = 0; z < n; z++) if (!durchV[z]) {
                for (k = 0; k < nv; k++) if (zpos[z][k] == w[k]) iz[z]++;
                if (iz[z] & 1) { odd++; for (i = 0; i <= q; i++) cnt[L[z][i]]++; }
                if (iz[z] > mx) mx = iz[z];
            }
            if (odd < 2 * (q - 1)) bad++;
            if ((odd == 2 * (q - 1)) != (mx <= 2)) bad++;
            if (mx <= 2) narc++;
            mxh[mx]++;
            if (q & 1) for (p = 0; p < n; p++) if (p != V) {
                int inK = cls[p] >= 0 && w[cls[p]] == pos[p];
                int soll_gerade = cls[p] < 0 || inK;
                if (((cnt[p] & 1) == 0) != soll_gerade) bad++;
            }
        }
        printf("TRANS %d %ld %ld\n", trans, bad, narc);
        /* Stichprobe: Transversalen nach der groessten Zahl von Punkten auf einer Geraden von Z (0..q-1) */
        printf("TRANSMAX"); for (k = 0; k <= nv; k++) printf(" %ld", mxh[k]); printf("\n");
    }
    if (noarcs) return 0;

    /* 5. Boegen der Form, zweiter Weg (ohne Auslassen), Paare, Punkte, Fahnen */
    arcrec(0);
    printf("ARCS %ld\n", na);
    if (wfile) {
        FILE *g = fopen(wfile, "w");
        long a;
        if (!g) halt("Ausgabedatei");
        for (a = 0; a < na; a++) { for (k = 0; k < nv; k++) fprintf(g, "%d ", arcs[a * nv + k]); fprintf(g, "\n"); }
        fclose(g);
    }
    {
        int nvp = nv * q;
        long *c2 = calloc((size_t)nvp * nvp, sizeof(long)), *c1 = calloc(nvp, sizeof(long));
        long *T = calloc((size_t)nvp * n, sizeof(long));
        long a, b, pmin = -1, pmax = 0, pge = 0, pall = 0, umin = -1, umax = 0, uge = 0, uall = 0, ufull = 0;
        long fmin = -1, fmax = 0, fge = 0, fall = 0, fsum = 0;
        unsigned long long agr[QMAX + 1];
        if (!c2 || !c1 || !T) halt("Speicher");
        for (a = 0; a < na; a++) {
            unsigned char *w = arcs + a * nv;
            int iz[NMAX];
            memset(iz, 0, sizeof iz);
            for (k = 0; k < nv; k++) {
                int u = k * q + w[k];
                c1[u]++;
                for (l = k + 1; l < nv; l++) c2[(long)u * nvp + l * q + w[l]]++;
            }
            for (z = 0; z < n; z++) if (!durchV[z]) for (k = 0; k < nv; k++) if (zpos[z][k] == w[k]) iz[z]++;
            for (z = 0; z < n; z++) if (iz[z] > 2) halt("Bogen mit drei kollinearen Punkten");
            for (z = 0; z < n; z++) if (!durchV[z] && iz[z] == 1)
                for (k = 0; k < nv; k++) if (zpos[z][k] == w[k]) T[(long)(k * q + w[k]) * n + z]++;
        }
        for (k = 0; k < nv; k++) for (i = 0; i < q; i++) {
            int u = k * q + i;
            uall++; if (umin < 0 || c1[u] < umin) umin = c1[u]; if (c1[u] > umax) umax = c1[u];
            if (c1[u] >= 3 * q * (q - 1)) uge++;
            if (na > 0 && c1[u] == na) ufull++;
            for (l = k + 1; l < nv; l++) for (j = 0; j < q; j++) {
                long c = c2[(long)u * nvp + l * q + j];
                pall++; if (pmin < 0 || c < pmin) pmin = c; if (c > pmax) pmax = c; if (c >= 3 * (q - 1)) pge++;
            }
            for (z = 0; z < n; z++) if (!durchV[z] && zpos[z][k] == i) {
                long c = T[(long)u * n + z];
                fall++; fsum += c; if (fmin < 0 || c < fmin) fmin = c; if (c > fmax) fmax = c; if (c >= 6 * (q - 1)) fge++;
            }
        }
        printf("PAAR %ld %ld %ld %ld\n", pmin, pmax, pge, pall);
        printf("PUNKT %ld %ld %ld %ld %ld\n", umin, umax, uge, uall, ufull);
        printf("FAHNE %ld %ld %ld %ld %ld\n", fmin, fmax, fge, fall, fsum);
        /* Zahl gemeinsamer Punkte zweier verschiedener Boegen */
        memset(agr, 0, sizeof agr);
        for (a = 0; a < na; a++) for (b = a + 1; b < na; b++) {
            int c = 0;
            for (k = 0; k < nv; k++) c += arcs[a * nv + k] == arcs[b * nv + k];
            agr[c]++;
        }
        printf("AGR"); for (k = 0; k <= nv; k++) printf(" %llu", agr[k]); printf("\n");
        /* 6. Beruehrbueschel: q-1 Boegen durch u, jeder trifft t nur in u, paarweise nur u gemeinsam */
        if (bue) {
            long hist[10];
            long *lst = malloc(sizeof(long) * (na + 1));
            memset(hist, 0, sizeof hist);
            for (k = 0; k < nv; k++) for (i = 0; i < q; i++) for (z = 0; z < n; z++) if (!durchV[z] && zpos[z][k] == i) {
                int cnt = 0, x, y;
                unsigned long long c;
                for (a = 0; a < na; a++) if (arcs[a * nv + k] == i) {
                    int iz = 0;
                    for (l = 0; l < nv; l++) if (zpos[z][l] == arcs[a * nv + l]) iz++;
                    if (iz == 1) lst[cnt++] = a;
                }
                if (cnt != T[(long)(k * q + i) * n + z]) halt("Fahnenzahl widerspruechlich");
                if (cnt > 128) halt("mehr als 128 Boegen an einer Fahne");
                for (x = 0; x < cnt; x++) adj[x] = 0;
                for (x = 0; x < cnt; x++) for (y = x + 1; y < cnt; y++) {
                    int c0 = 0;
                    for (l = 0; l < nv; l++) c0 += arcs[lst[x] * nv + l] == arcs[lst[y] * nv + l];
                    if (c0 == 1) { adj[x] |= (u128)1 << y; adj[y] |= (u128)1 << x; }
                }
                c = cliq(nv, cnt >= 128 ? ~(u128)0 : (((u128)1 << cnt) - 1));
                hist[c > 9 ? 9 : c]++;
            }
            printf("BUE"); for (k = 0; k < 10; k++) printf(" %ld", hist[k]); printf("\n");
            free(lst);
        }
        free(c2); free(c1); free(T);
    }
    return 0;
}
