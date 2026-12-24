/* typ.c -- Typ und Regularitaet von Schichten einer Lage (Eingabe von lagen.py, stdin).
 *
 * Geprueft wird je Schicht S:
 *   - Schichteigenschaft (jedes Punktpaar auf verschiedenen sichtbaren Geraden in genau einem Bogen),
 *     Bogeneigenschaft (jede Gerade ausserhalb V trifft jeden Bogen hoechstens zweimal);
 *   - Ergaenzungspunkte: A auf a ergaenzt K, wenn jede Gerade durch A den Bogen K hoechstens einmal trifft
 *     (ebenso auf b); Zahl der Boegen mit Ergaenzungspunkt nur auf a / nur auf b / auf beiden / ohne;
 *   - a-regulaer: jeder Bogen hat genau einen Ergaenzungspunkt E(K) auf a, und Boegen mit gleichem E(K)
 *     sind punktfremd (dann ist S mit der Spalte E ein Parabelnetz der Fahne (V,b)); b-regulaer entsprechend;
 *     fuer gerades q (zwei Ergaenzungspunkte) wird je Seite der eine Punkt dieser Seite genommen;
 *   - B*-Fasern: bei a-regulaerem S sei z*(K) die Gerade durch E(K), die K verfehlt (Tangente des Ovals in E(K)),
 *     B*(K) ihr Punkt auf b; geprueft, ob Boegen mit gleichem B* punktfremd sind und je q Boegen ein B* haben.
 * Je Paar von Schichten: gemeinsame Boegen, groesste Uebereinstimmung auf den sichtbaren Geraden,
 *   bei gleicher Regularitaet auch mit der Spalte E, und die Zwei-Fahnen-Bedingung (TT): zwei Parabeln
 *   verschiedener Netze derselben Fahne, die in einem gemeinsamen Punkt dieselbe Tangente haben,
 *   haben keinen weiteren gemeinsamen Punkt (gezaehlt werden die Verletzungen).
 * Nur C-Standardbibliothek, deterministisch.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q, n, Q;
static int *zw;                 /* Q x (n+2): sichtbare Symbole, dann Punkt auf a, Punkt auf b */
static int *pz;                 /* pz[(c*q+s)*q + i]: die q Geraden durch den Punkt (c,s) */
static long fehler = 0;
static int leise = 0;
static long bst_ja = 0, bst_nein = 0;

typedef struct {
    char name[64];
    int *w;                     /* Q x n */
    int *ps;                    /* Boegen durch den Punkt (c,s) */
    int reg[2];                 /* a-regulaer, b-regulaer */
    int *e[2];                  /* Ergaenzungspunkt je Seite (oder -1) */
    int *tang[2];               /* Q x (n+1): echte Tangente je Spalte (sichtbar, dann E-Spalte), je Seite */
} Schicht;

static void *xm(size_t k) { void *p = calloc(k, 1); if (!p) { fprintf(stderr, "Speicher\n"); exit(2); } return p; }

/* Punktlisten und Paarpruefung: jedes Symbolpaar zweier Spalten genau einmal */
static int *listen(const int *w, int breite, const char *was) {
    int *l = xm(sizeof(int) * n * q * q), *anz = xm(sizeof(int) * n * q);
    for (int i = 0; i < Q; i++) for (int c = 0; c < n; c++) {
        int s = w[i * breite + c];
        if (s < 0 || s >= q || anz[c * q + s] >= q) { printf("FEHLER %s: Punktzahl\n", was); fehler++; exit(1); }
        l[(c * q + s) * q + anz[c * q + s]++] = i;
    }
    free(anz);
    char *ges = xm(q * q);
    for (int c = 0; c < n; c++) for (int d = c + 1; d < n; d++) {
        memset(ges, 0, q * q);
        for (int i = 0; i < Q; i++) {
            int k = w[i * breite + c] * q + w[i * breite + d];
            if (ges[k]) { printf("FEHLER %s: Paar doppelt\n", was); fehler++; exit(1); }
            ges[k] = 1;
        }
    }
    free(ges);
    return l;
}

static void untersuche(Schicht *S) {
    unsigned char *M = xm((size_t)Q * Q);          /* M[K*Q + z] */
    for (int K = 0; K < Q; K++) for (int c = 0; c < n; c++) {
        const int *l = pz + (c * q + S->w[K * n + c]) * q;
        for (int i = 0; i < q; i++) M[(size_t)K * Q + l[i]]++;
    }
    int mx = 0;
    for (size_t i = 0; i < (size_t)Q * Q; i++) if (M[i] > mx) mx = M[i];
    if (mx > 2) { printf("FEHLER %s: kein Bogen (Schnitt %d)\n", S->name, mx); fehler++; }
    int *gr = xm(sizeof(int) * q), *null = xm(sizeof(int) * q), *nz = xm(sizeof(int) * q);
    int nur[2] = {0, 0}, beide = 0, ohne = 0, mehrfach = 0;
    int *zstar[2];
    for (int s = 0; s < 2; s++) {
        S->e[s] = xm(sizeof(int) * Q); zstar[s] = xm(sizeof(int) * Q);
        for (int K = 0; K < Q; K++) S->e[s][K] = -1;
    }
    for (int K = 0; K < Q; K++) {
        int hat[2] = {0, 0};
        for (int s = 0; s < 2; s++) {
            memset(gr, 0, sizeof(int) * q); memset(nz, 0, sizeof(int) * q);
            for (int z = 0; z < Q; z++) {
                int lab = zw[z * (n + 2) + n + s], m = M[(size_t)K * Q + z];
                if (m > gr[lab]) gr[lab] = m;
                if (m == 0) { null[lab] = z; nz[lab]++; }
            }
            for (int lab = 0; lab < q; lab++) if (gr[lab] <= 1) {
                hat[s]++;
                if (nz[lab] != 1) { printf("FEHLER %s: Nullgerade\n", S->name); fehler++; }
                S->e[s][K] = lab; zstar[s][K] = null[lab];
            }
            if (hat[s] > 1) mehrfach++;
        }
        if (hat[0] && hat[1]) beide++; else if (hat[0]) nur[0]++; else if (hat[1]) nur[1]++; else ohne++;
    }
    /* Regularitaet je Seite; B*-Fasern */
    int bstern[2] = {-1, -1};
    char *ges = xm((size_t)q * n * q);
    int *anz = xm(sizeof(int) * q);
    for (int s = 0; s < 2; s++) {
        int ok = 1;
        memset(ges, 0, (size_t)q * n * q); memset(anz, 0, sizeof(int) * q);
        for (int K = 0; K < Q && ok; K++) {
            int E = S->e[s][K];
            if (E < 0) { ok = 0; break; }
            anz[E]++;
            for (int c = 0; c < n; c++) {
                size_t k = ((size_t)E * n + c) * q + S->w[K * n + c];
                if (ges[k]) { ok = 0; break; }
                ges[k] = 1;
            }
        }
        for (int lab = 0; lab < q && ok; lab++) if (anz[lab] != q) ok = 0;
        S->reg[s] = ok;
        if (!ok) continue;
        int okb = 1;
        memset(ges, 0, (size_t)q * n * q); memset(anz, 0, sizeof(int) * q);
        for (int K = 0; K < Q && okb; K++) {
            int B = zw[zstar[s][K] * (n + 2) + n + 1 - s];
            anz[B]++;
            for (int c = 0; c < n; c++) {
                size_t k = ((size_t)B * n + c) * q + S->w[K * n + c];
                if (ges[k]) { okb = 0; break; }
                ges[k] = 1;
            }
        }
        for (int lab = 0; lab < q && okb; lab++) if (anz[lab] != q) okb = 0;
        bstern[s] = okb;
        if (okb) bst_ja++; else bst_nein++;
        /* echte Tangenten: in jedem Punkt von K genau eine Gerade mit Schnitt 1, die nicht durch E(K) geht */
        S->tang[s] = xm(sizeof(int) * (size_t)Q * (n + 1));
        for (int K = 0; K < Q; K++) {
            for (int c = 0; c < n; c++) {
                const int *l = pz + (c * q + S->w[K * n + c]) * q;
                int zahl = 0, sehne = 0;
                for (int i = 0; i < q; i++) if (M[(size_t)K * Q + l[i]] == 1) {
                    if (zw[l[i] * (n + 2) + n + s] == S->e[s][K]) sehne++;
                    else { zahl++; S->tang[s][(size_t)K * (n + 1) + c] = l[i]; }
                }
                if (zahl != 1 || sehne != 1) { printf("FEHLER %s: Tangentenpaarung\n", S->name); fehler++; }
            }
            S->tang[s][(size_t)K * (n + 1) + n] = zstar[s][K];
        }
    }
    if (!leise) printf("  %-16s Ergaenzung nur a %5d, nur b %5d, beide %5d, keine %5d | a-regulaer %s, b-regulaer %s | B*-Fasern %s\n",
           S->name, nur[0], nur[1], beide, ohne, S->reg[0] ? "ja" : "nein", S->reg[1] ? "ja" : "nein",
           S->reg[0] ? (bstern[0] ? "Klassen" : "keine Klassen") : S->reg[1] ? (bstern[1] ? "Klassen" : "keine Klassen") : "-");
    if ((q & 1) && mehrfach) { printf("FEHLER %s: zwei Ergaenzungspunkte bei ungeradem q\n", S->name); fehler++; }
    free(M); free(gr); free(null); free(nz); free(ges); free(anz); free(zstar[0]); free(zstar[1]);
}

/* Paarvergleich; Rueckgabe ueber Zeiger */
static void paar(const Schicht *S, const Schicht *T, int *gemeinsam, int *mxs, int mxe[2], long tt[2]) {
    int *cnt = xm(sizeof(int) * Q);
    char *fl[2] = {xm(Q), xm(Q)};
    *gemeinsam = 0; *mxs = 0;
    for (int s = 0; s < 2; s++) { mxe[s] = -1; tt[s] = -1; if (S->reg[s] && T->reg[s]) { mxe[s] = 0; tt[s] = 0; } }
    for (int K = 0; K < Q; K++) {
        memset(cnt, 0, sizeof(int) * Q); memset(fl[0], 0, Q); memset(fl[1], 0, Q);
        for (int c = 0; c < n; c++) {
            const int *l = T->ps + (c * q + S->w[K * n + c]) * q;
            for (int i = 0; i < q; i++) {
                cnt[l[i]]++;
                for (int s = 0; s < 2; s++) if (mxe[s] >= 0 &&
                    S->tang[s][(size_t)K * (n + 1) + c] == T->tang[s][(size_t)l[i] * (n + 1) + c]) fl[s][l[i]] = 1;
            }
        }
        for (int L = 0; L < Q; L++) {
            if (cnt[L] == n) (*gemeinsam)++;
            if (cnt[L] > *mxs) *mxs = cnt[L];
            for (int s = 0; s < 2; s++) if (mxe[s] >= 0) {
                int gl = (S->e[s][K] == T->e[s][L]);
                int ext = cnt[L] + gl;
                if (ext > mxe[s]) mxe[s] = ext;
                int f = fl[s][L] || (gl && S->tang[s][(size_t)K * (n + 1) + n] == T->tang[s][(size_t)L * (n + 1) + n]);
                if (f && ext >= 2 && cnt[L] < n) tt[s]++;
            }
        }
    }
    free(cnt); free(fl[0]); free(fl[1]);
}

int main(int argc, char **argv) {
    (void)argc; (void)argv;
    if (scanf("%d %d", &q, &n) != 2) return 2;
    Q = q * q;
    zw = xm(sizeof(int) * (size_t)Q * (n + 2));
    for (int z = 0; z < Q; z++) {
        if (scanf("%d %d", &zw[z * (n + 2) + n], &zw[z * (n + 2) + n + 1]) != 2) return 2;
        for (int c = 0; c < n; c++) if (scanf("%d", &zw[z * (n + 2) + c]) != 1) return 2;
    }
    pz = listen(zw, n + 2, "Geraden");
    /* Klassen: Geraden durch denselben Punkt von a (oder b) sind auf den sichtbaren Geraden punktfremd */
    for (int s = 0; s < 2; s++) {
        char *ges = xm((size_t)q * n * q); int *anz = xm(sizeof(int) * q);
        for (int z = 0; z < Q; z++) {
            int lab = zw[z * (n + 2) + n + s]; anz[lab]++;
            for (int c = 0; c < n; c++) {
                size_t k = ((size_t)lab * n + c) * q + zw[z * (n + 2) + c];
                if (ges[k]) { printf("FEHLER Geraden: Klasse %d\n", s); fehler++; }
                ges[k] = 1;
            }
        }
        for (int lab = 0; lab < q; lab++) if (anz[lab] != q) { printf("FEHLER Geraden: Klassengroesse\n"); fehler++; }
        free(ges); free(anz);
    }
    int ns;
    if (scanf("%d", &ns) != 1) return 2;
    printf("  q = %d, %d sichtbare Geraden, %d Schichten; Geradenliste: Netz und beide Klassen geprueft\n", q, n, ns);
    leise = ns > 40;              /* bei vielen Schichten nur die Summen */
    Schicht *S = xm(sizeof(Schicht) * ns);
    long zahl[2][2] = {{0, 0}, {0, 0}};
    for (int k = 0; k < ns; k++) {
        char kopf[8];
        if (scanf("%7s %63s", kopf, S[k].name) != 2) return 2;
        S[k].w = xm(sizeof(int) * (size_t)Q * n);
        for (int i = 0; i < Q * n; i++) if (scanf("%d", &S[k].w[i]) != 1) return 2;
        S[k].ps = listen(S[k].w, n, S[k].name);
        untersuche(&S[k]);
        zahl[S[k].reg[0]][S[k].reg[1]]++;
    }
    printf("  Schichten: a-regulaer und b-regulaer %ld, nur a-regulaer %ld, nur b-regulaer %ld, nicht regulaer %ld\n",
           zahl[1][1], zahl[1][0], zahl[0][1], zahl[0][0]);
    printf("  B*-Fasern (Boegen mit parallelen Tangenten im Ergaenzungspunkt) sind Klassen: in %ld von %ld regulaeren Faellen\n",
           bst_ja, bst_ja + bst_nein);
    if (ns > 1 && ns <= 200) {
        /* Paare nach Typ: gleich (beide a-regulaer oder beide b-regulaer) / verschieden */
        long np[2] = {0, 0}, fremd[2] = {0, 0}, vertr[2] = {0, 0}, vertre = 0, ttv = 0, ttp = 0, ttbeide = 0; int mxmax[2] = {0, 0}, mxemax = 0;
        for (int i = 0; i < ns; i++) for (int j = i + 1; j < ns; j++) {
            int g, mxs, mxe[2]; long tt[2];
            paar(&S[i], &S[j], &g, &mxs, mxe, tt);
            int gleich = (mxe[0] >= 0 || mxe[1] >= 0) ? 0 : 1;      /* Index 0: gleicher Typ, 1: verschiedener Typ */
            np[gleich]++; if (g == 0) fremd[gleich]++; if (mxs <= 2) vertr[gleich]++;
            if (mxs > mxmax[gleich]) mxmax[gleich] = mxs;
            for (int s = 0; s < 2; s++) if (mxe[s] >= 0) {
                ttp++; if (mxe[s] <= 2) vertre++; if (mxe[s] > mxemax) mxemax = mxe[s]; if (tt[s] > 0) ttv++;
                if (tt[s] > 0 && mxe[s] <= 2) ttbeide++;
            }
        }
        printf("  Paare gleichen Typs: %ld, bogenfremd %ld, vertraeglich %ld (groesste Uebereinstimmung %d); "
               "als Parabelnetze derselben Fahne: %ld Faelle, vertraeglich mit Spalte E %ld (groesste %d), (TT) verletzt in %ld, "
               "davon in vertraeglichen %ld\n",
               np[0], fremd[0], vertr[0], mxmax[0], ttp, vertre, mxemax, ttv, ttbeide);
        printf("  Paare verschiedenen Typs: %ld, bogenfremd %ld, vertraeglich %ld (groesste Uebereinstimmung %d)\n",
               np[1], fremd[1], vertr[1], mxmax[1]);
    }
    printf("  Fehler %ld\n", fehler);
    return fehler != 0;
}
