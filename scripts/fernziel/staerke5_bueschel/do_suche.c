/* do_suche.c -- Dembowski-Ostrom-Teil des Bueschels T (STAERKE5-BUESCHEL).
 *
 * Aufruf:  do_suche <instanz1> [<instanz2> ...]       (Instanzen von koord.py, alle gleicher Ordnung q = p^n)
 * Aus der ersten Instanz werden Koordinaten (Basis ueber GF(p)) auf S0 und C_P gewonnen.  Aufgezaehlt werden
 * alle homogen quadratischen Abbildungen Q: GF(p)^n -> GF(p)^n (p^(n*n(n+1)/2) Stueck), davon die planaren.
 * Fuer jedes planare Q: C(Q) = Menge der linearen M (p^(n*n) Stueck), fuer die Q + M jeden Wert hoechstens
 * zweimal annimmt; geprueft wird, ob C(Q) = {x -> Q(x+c) - Q(x) - Q(c) : c} (= {2B(.,c)}, Satz W im Bericht).
 * Fuer jede Instanz: T_DO = {f = Q + L : Q planar, f(0) = 0, f(x) != 0 fuer x != 0, L - phi_k in C(Q) fuer alle k}
 * (phi_0 = 0, also L in C(Q)); das sind genau die f aus T, deren Koordinatenfunktionen Polynome vom Grad <= 2
 * ohne konstantes Glied sind.  Jedes gefundene f wird an der Instanz als Oval nachgeprueft ("Fehler").
 * Nur Standardbibliothek.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int q, p, n;
static int *addS, *addP, *subP, *negP;
static int coordS[128][8], basP[8], basS[8];
static int scalP[8][128];        /* scalP[c][y] = c*y in C_P */
static long fehler = 0;

static void lies(const char *pfad, int *qq, int **aS, int **aP, int **ph) {
    FILE *fp = fopen(pfad, "r");
    if (!fp || fscanf(fp, "%d", qq) != 1) { fprintf(stderr, "Instanz?\n"); exit(1); }
    int Q = *qq;
    *aS = malloc(sizeof(int) * Q * Q); *aP = malloc(sizeof(int) * Q * Q); *ph = malloc(sizeof(int) * Q * Q);
    for (int i = 0; i < Q * Q; i++) if (fscanf(fp, "%d", &(*aS)[i]) != 1) exit(1);
    for (int i = 0; i < Q * Q; i++) if (fscanf(fp, "%d", &(*aP)[i]) != 1) exit(1);
    for (int i = 0; i < Q * Q; i++) if (fscanf(fp, "%d", &(*ph)[i]) != 1) exit(1);
    fclose(fp);
}

/* Basis einer elementar-abelschen Gruppe (Additionstafel A), Koordinaten je Element */
static void basis(int *A, int *bas, int coord[][8]) {
    int seen[128]; for (int i = 0; i < q; i++) seen[i] = 0;
    int span[128], ns = 1; span[0] = 0; seen[0] = 1;
    int nb = 0;
    int c0[8] = {0};
    memcpy(coord[0], c0, sizeof(c0));
    while (ns < q) {
        int b = 1; while (seen[b]) b++;
        bas[nb] = b;
        int old = ns;
        for (int t = 1; t < p; t++) {           /* span + t*b */
            int tb = 0; for (int s = 0; s < t; s++) tb = A[tb * q + b];
            for (int i = 0; i < old; i++) {
                int v = A[span[i] * q + tb];
                if (seen[v]) { fprintf(stderr, "Basis?\n"); exit(1); }
                seen[v] = 1; span[ns++] = v;
                memcpy(coord[v], coord[span[i]], sizeof(int) * 8); coord[v][nb] = t;
            }
        }
        nb++;
    }
    if (nb != n) { fprintf(stderr, "Dimension?\n"); exit(1); }
}

static int zusammensetzen(const int *vals) { /* Element von C_P aus Koordinaten bzgl. basP */
    int r = 0;
    for (int i = 0; i < n; i++) r = addP[r * q + scalP[vals[i] % p][basP[i]]];
    return r;
}

int main(int argc, char **argv) {
    if (argc < 2) return 1;
    int *aS, *aP, *ph0;
    lies(argv[1], &q, &aS, &aP, &ph0);
    addS = aS; addP = aP;
    p = 0; for (int d = 2; d <= q; d++) if (q % d == 0) { p = d; break; }
    n = 0; for (int t = 1; t < q; t *= p) n++;
    subP = malloc(sizeof(int) * q * q); negP = malloc(sizeof(int) * q);
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) subP[addP[a * q + b] * q + b] = a;
    for (int a = 0; a < q; a++) negP[a] = subP[0 * q + a];
    static int coordP[128][8];
    basis(addS, basS, coordS);
    basis(addP, basP, coordP);
    for (int c = 0; c < p; c++) for (int y = 0; y < q; y++) { int r = 0; for (int s = 0; s < c; s++) r = addP[r * q + y]; scalP[c][y] = r; }
    int nm = n * (n + 1) / 2;
    int mi[36], mj[36], t = 0;
    for (int i = 0; i < n; i++) for (int j = i; j < n; j++) { mi[t] = i; mj[t] = j; t++; }
    long nQ = 1; for (int i = 0; i < n * nm; i++) nQ *= p;
    long nM = 1; for (int i = 0; i < n * n; i++) nM *= p;
    /* lineare Abbildungen: Tabellen */
    int *Mtab = malloc(sizeof(int) * nM * q);
    for (long m = 0; m < nM; m++) {
        int col[8]; long r = m;
        for (int i = 0; i < n; i++) { col[i] = r % q; r /= q; }     /* Bild von basS[i] */
        for (int x = 0; x < q; x++) {
            int v = 0;
            for (int i = 0; i < n; i++) v = addP[v * q + scalP[coordS[x][i]][col[i]]];
            Mtab[m * q + x] = v;
        }
    }
    /* Code einer linearen Abbildung (Tabelle) = Bilder der Basis */
    #define CODE(T) ({ long _c = 0, _f = 1; for (int _i = 0; _i < n; _i++) { _c += (T)[basS[_i]] * _f; _f *= q; } _c; })
    int ninst = argc - 1;
    int **phis = malloc(sizeof(int *) * ninst);
    phis[0] = ph0;
    for (int a = 1; a < ninst; a++) {
        int qq, *s1, *s2; lies(argv[a + 1], &qq, &s1, &s2, &phis[a]);
        if (qq != q || memcmp(s1, addS, sizeof(int) * q * q) || memcmp(s2, addP, sizeof(int) * q * q)) {
            /* andere Indizierung: nur gleiche Additionstafeln zugelassen */
            fprintf(stderr, "Instanz %s: andere Additionstafeln\n", argv[a + 1]); return 1;
        }
    }
    long *Tdo = calloc(ninst, sizeof(long));
    long nplanar = 0, wahr = 0, falsch = 0, Chist[4096] = {0};
    int Qv[128];
    char *inC = calloc(nM, 1);
    long *Clist = malloc(sizeof(long) * nM);
    int cnt[128];
    for (long Qi = 0; Qi < nQ; Qi++) {
        /* Koeffizienten: fuer jedes Monom t ein Element von C_P in Koordinaten (n Ziffern) */
        long r = Qi; int coef[36][8];
        for (int s = 0; s < nm; s++) for (int i = 0; i < n; i++) { coef[s][i] = r % p; r /= p; }
        for (int x = 0; x < q; x++) {
            int vals[8] = {0};
            for (int s = 0; s < nm; s++) {
                int mono = coordS[x][mi[s]] * coordS[x][mj[s]] % p;
                for (int i = 0; i < n; i++) vals[i] = (vals[i] + mono * coef[s][i]) % p;
            }
            Qv[x] = zusammensetzen(vals);
        }
        /* planar? */
        int ok = 1;
        for (int a = 1; a < q && ok; a++) {
            memset(cnt, 0, sizeof(int) * q);
            for (int x = 0; x < q; x++) if (cnt[subP[Qv[addS[x * q + a]] * q + Qv[x]]]++) { ok = 0; break; }
        }
        if (!ok) continue;
        nplanar++;
        /* C(Q) */
        long nc = 0;
        for (long m = 0; m < nM; m++) {
            int *M = Mtab + m * q, good = 1;
            memset(cnt, 0, sizeof(int) * q);
            for (int x = 0; x < q; x++) if (++cnt[addP[Qv[x] * q + M[x]]] > 2) { good = 0; break; }
            if (good) { inC[m] = 1; Clist[nc++] = m; }
        }
        if (nc < 4096) Chist[nc]++;
        /* Satz W: C(Q) = {x -> Q(x+c) - Q(x) - Q(c)} */
        int w = (nc == q);
        for (int c = 0; c < q && w; c++) {
            int T[128];
            for (int x = 0; x < q; x++) T[x] = subP[subP[Qv[addS[x * q + c]] * q + Qv[x]] * q + Qv[c]];
            long cd = CODE(T);
            /* T linear? */
            for (int x = 0; x < q; x++) if (Mtab[cd * q + x] != T[x]) { w = 0; break; }
            if (w && !inC[cd]) w = 0;
        }
        if (w) wahr++; else falsch++;
        /* Instanzen */
        for (int a = 0; a < ninst; a++) {
            int *ph = phis[a];
            for (long ci = 0; ci < nc; ci++) {
                long L = Clist[ci];
                int *Lt = Mtab + L * q, good = 1;
                for (int x = 1; x < q; x++) if (addP[Qv[x] * q + Lt[x]] == 0) { good = 0; break; }
                for (int k = 1; k < q && good; k++) {
                    long cd = 0, fa = 1;
                    for (int i = 0; i < n; i++) { cd += subP[Lt[basS[i]] * q + ph[k * q + basS[i]]] * fa; fa *= q; }
                    if (!inC[cd]) good = 0;
                }
                if (!good) continue;
                /* direkte Nachpruefung als Oval */
                int f[128]; for (int x = 0; x < q; x++) f[x] = addP[Qv[x] * q + Lt[x]];
                for (int k = 0; k < q; k++) {
                    memset(cnt, 0, sizeof(int) * q);
                    for (int x = 0; x < q; x++) if (++cnt[subP[f[x] * q + ph[k * q + x]]] > 2) { fehler++; break; }
                }
                Tdo[a]++;
            }
        }
        for (long ci = 0; ci < nc; ci++) inC[Clist[ci]] = 0;
    }
    printf("q %d = %d^%d: homogen quadratische Q %ld, davon planar %ld; |C(Q)|:", q, p, n, nQ, nplanar);
    for (int i = 0; i < 4096; i++) if (Chist[i]) printf(" %d:%ld", i, Chist[i]);
    printf("; Satz W (C(Q) = {2B(.,c)}) gilt fuer %ld, verletzt fuer %ld\n", wahr, falsch);
    for (int a = 0; a < ninst; a++) {
        const char *b = strrchr(argv[a + 1], '/');
        printf("  %s: |T_DO| %ld\n", b ? b + 1 : argv[a + 1], Tdo[a]);
    }
    printf("  Fehler %ld\n", fehler);
    return 0;
}
