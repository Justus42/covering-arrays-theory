/* B4: alle 4-MOLS(9) (6-Netze der Ordnung 9), die ein gegebenes planares Quadrat P als 3-Teilnetz enthalten.
 *
 * Aufruf: b4 <P-Datei> <reps-Datei> <modus> [<zertifikat-ausgabe>]
 *   modus "sym":   A durchlaeuft nur Bahnvertreter der Partner unter G(P); jedes Tripel wird per nauty
 *                  einem der 96 Vertreter zugeordnet, Zertifikat (Spaltenperm. + Symbolperm.) wird intern
 *                  nachgeprueft und ausgegeben.
 *   modus "nosym": A durchlaeuft alle Partner; nur Zaehlung (Knoten, Tripel).
 *   modus "reps":  nur die 96 Vertreter: kanonische Form, Maximalitaet (Existenz einer 7. Klasse).
 *
 * Begriffe. Zellen 0..80 (r*9+c). Transversale von P: 9 Zellen, je eine pro Zeile, Spalte, Symbol.
 * Partner (orthogonaler Partner bis auf Symbolumbenennung) = Zerlegung der 81 Zellen in 9 disjunkte
 * Transversalen; normiert: Klasse durch Zelle (0,c) traegt Symbol c, gespeichert als 9 Transversalen-Nummern.
 * Zwei Partner A, B sind orthogonal  <=>  jede Transversale von B ist Transversale des Quadrats A.
 * Tripel = ungeordnete Menge {A,B,C} paarweise orthogonaler Partner = 4-MOLS mit P (6-Netz P|A|B|C).
 *
 * Suche: Tiefe d waehlt die Transversale durch Zelle (0,d) (jede Transversale trifft Zeile 0 genau einmal,
 * nach d Schritten sind genau (0,0..d-1) bedeckt). Knoten = Aufrufe der Rekursion.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include "nauty.h"
#include "nausparse.h"
#include "traces.h"

typedef unsigned __int128 u128;
#define ONE ((u128)1)

static int P[81];
static int nT = 0, capT = 0;
static u128 *Tm;            /* Zellmaske */
static unsigned char (*Tc)[9]; /* Zelle je Zeile */
static int *T0;             /* Spalte der Zeile-0-Zelle */

static void addT(const unsigned char *cells) {
    if (nT == capT) {
        capT = capT ? 2 * capT : 1024;
        Tm = realloc(Tm, capT * sizeof(u128));
        Tc = realloc(Tc, capT * sizeof(*Tc));
        T0 = realloc(T0, capT * sizeof(int));
    }
    u128 m = 0;
    for (int r = 0; r < 9; r++) { m |= ONE << cells[r]; Tc[nT][r] = cells[r]; }
    Tm[nT] = m; T0[nT] = cells[0] % 9; nT++;
}

/* Transversalen eines Quadrats Q (Zellen in Zeilenreihenfolge, Spalten aufsteigend je Zeile 0) */
static void trans_rec(const int *Q, int r, int colmask, int symmask, unsigned char *cells) {
    if (r == 9) { addT(cells); return; }
    for (int c = 0; c < 9; c++) {
        if (colmask >> c & 1) continue;
        int s = Q[r * 9 + c];
        if (symmask >> s & 1) continue;
        cells[r] = r * 9 + c;
        trans_rec(Q, r + 1, colmask | 1 << c, symmask | 1 << s, cells);
    }
}

/* Listen: Transversalen je Spalte der Zeile-0-Zelle, aufsteigend nach Nummer */
static int *L0[9], nL0[9];

/* ---------- Partner von P ---------- */
typedef struct { uint16_t t[9]; } mate_t;
static mate_t *M; static long nM = 0, capM = 0;
static long nodes_mates = 0;
static char *allow0 = NULL; /* Modus sym2: erlaubte Transversalen durch Zelle (0,0) */

static void mates_rec(int d, u128 cov, uint16_t *cur) {
    nodes_mates++;
    if (d == 9) {
        if (nM == capM) { capM = capM ? 2 * capM : 1 << 16; M = realloc(M, capM * sizeof(mate_t)); }
        memcpy(M[nM].t, cur, 18); nM++;
        return;
    }
    for (int i = 0; i < nL0[d]; i++) {
        int t = L0[d][i];
        if (Tm[t] & cov) continue;
        if (d == 0 && allow0 && !allow0[t]) continue;
        cur[d] = t;
        mates_rec(d + 1, cov | Tm[t], cur);
    }
}

static int cmp_mate(const mate_t *a, const mate_t *b) {
    for (int i = 0; i < 9; i++) if (a->t[i] != b->t[i]) return a->t[i] < b->t[i] ? -1 : 1;
    return 0;
}
static long find_mate(const mate_t *x) {
    long lo = 0, hi = nM - 1;
    while (lo <= hi) {
        long mid = (lo + hi) / 2;
        int c = cmp_mate(&M[mid], x);
        if (!c) return mid;
        if (c < 0) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}

/* Transversale per Maske finden (Hash) */
static int *H; static long Hs;
static uint64_t hmask(u128 m) { uint64_t a = (uint64_t)m, b = (uint64_t)(m >> 64); return (a * 0x9E3779B97F4A7C15ULL) ^ (b * 0xC2B2AE3D27D4EB4FULL) ^ (a >> 29); }
static void hbuild(void) {
    Hs = 1; while (Hs < 4 * nT) Hs <<= 1;
    H = malloc(Hs * sizeof(int)); for (long i = 0; i < Hs; i++) H[i] = -1;
    for (int t = 0; t < nT; t++) { long h = hmask(Tm[t]) & (Hs - 1); while (H[h] >= 0) h = (h + 1) & (Hs - 1); H[h] = t; }
}
static int hfind(u128 m) { long h = hmask(m) & (Hs - 1); while (H[h] >= 0) { if (Tm[H[h]] == m) return H[h]; h = (h + 1) & (Hs - 1); } return -1; }

/* ---------- Union-Find fuer Bahnen ---------- */
static uint32_t *uf;
static uint32_t ufind(uint32_t x) { while (uf[x] != x) { uf[x] = uf[uf[x]]; x = uf[x]; } return x; }

/* ---------- Traces: kanonische Form eines 6-Netzes ----------
   Graph: Wortknoten 0..80, Symbolknoten 81+9j+s (Spalte j, Symbol s), Spaltenknoten 135+j;
   Kanten Wort-Symbol und Symbol-Spalte; Farben: Woerter | Symbole | Spalten. Isomorphismen dieses Graphen
   sind genau die Aequivalenzen der Codes (Spaltenpermutation + Symbolpermutation je Spalte). */
#define NV (81 + 54 + 6)
#define NE (2 * (81 * 6 + 54))
typedef struct { int d[NV]; int e[NE]; int lab[NV]; } canon_t;

static void canon6(const int (*w)[6], canon_t *out) {
    static int v_[NV], d_[NV], e_[NE], cv[NV], cd[NV], ce[NE];
    int lab[NV], ptn[NV], orbits[NV];
    static DEFAULTOPTIONS_TRACES(options);
    TracesStats stats;
    sparsegraph sg, cg;
    options.getcanon = TRUE; options.defaultptn = FALSE;
    /* Adjazenzlisten */
    int deg[NV]; memset(deg, 0, sizeof deg);
    for (int i = 0; i < 81; i++) deg[i] = 6;
    for (int j = 0; j < 6; j++) for (int s = 0; s < 9; s++) deg[81 + 9 * j + s] = 10;
    for (int j = 0; j < 6; j++) deg[135 + j] = 9;
    int pos = 0; for (int v = 0; v < NV; v++) { v_[v] = pos; d_[v] = 0; pos += deg[v]; }
    #define ADDE(a, b) do { e_[v_[a] + d_[a]++] = (b); e_[v_[b] + d_[b]++] = (a); } while (0)
    for (int i = 0; i < 81; i++) for (int j = 0; j < 6; j++) ADDE(i, 81 + 9 * j + w[i][j]);
    for (int j = 0; j < 6; j++) for (int s = 0; s < 9; s++) ADDE(81 + 9 * j + s, 135 + j);
    SG_INIT(sg); sg.nv = NV; sg.nde = NE; sg.v = (size_t *)NULL;
    static size_t vv[NV], cvv[NV];
    for (int v = 0; v < NV; v++) vv[v] = v_[v];
    sg.v = vv; sg.d = d_; sg.e = e_; sg.vlen = NV; sg.dlen = NV; sg.elen = NE;
    SG_INIT(cg); cg.v = cvv; cg.d = cd; cg.e = ce; cg.vlen = NV; cg.dlen = NV; cg.elen = NE;
    for (int i = 0; i < NV; i++) { lab[i] = i; ptn[i] = 1; }
    ptn[80] = 0; ptn[134] = 0; ptn[NV - 1] = 0;
    Traces(&sg, lab, ptn, orbits, &options, &stats, &cg);
    sortlists_sg(&cg);
    /* normierte Ablage: Grade und Nachbarlisten in Knotenreihenfolge */
    int p = 0;
    for (int v = 0; v < NV; v++) { out->d[v] = cg.d[v]; for (int k = 0; k < cg.d[v]; k++) out->e[p++] = cg.e[cg.v[v] + k]; }
    memcpy(out->lab, lab, sizeof lab);
    (void)cv;
}
static int canon_eq(const canon_t *a, const canon_t *b) { return !memcmp(a->d, b->d, sizeof a->d) && !memcmp(a->e, b->e, sizeof a->e); }

/* 96 Vertreter */
static int R[96][81][6]; static char Rid[96][16]; static canon_t Rc[96];
static int ncanon_calls = 0;

static int read_reps(const char *fn) {
    FILE *f = fopen(fn, "r"); if (!f) { perror(fn); exit(1); }
    for (int k = 0; k < 96; k++) {
        if (fscanf(f, "%15s", Rid[k]) != 1) { fprintf(stderr, "reps\n"); exit(1); }
        for (int i = 0; i < 81; i++) for (int j = 0; j < 6; j++) if (fscanf(f, "%d", &R[k][i][j]) != 1) exit(1);
        canon6((const int (*)[6])R[k], &Rc[k]);
    }
    fclose(f);
    for (int a = 0; a < 96; a++) for (int b = a + 1; b < 96; b++)
        if (canon_eq(&Rc[a], &Rc[b])) { fprintf(stderr, "Vertreter %d und %d aequivalent!\n", a, b); exit(1); }
    return 96;
}

/* Zuordnung: liefert Vertreter k und Zertifikat (pi[6], sig[6][9]) mit  w[i] -> w', w'[pi[j]] = sig[j][w[i][j]],
   Bildmenge = Woerter von R[k]. Rueckgabe -1 wenn keiner passt. Zertifikat wird hier nachgeprueft. */
static int identify(const int (*w)[6], int *pi, int (*sig)[9]) {
    canon_t c; canon6(w, &c); ncanon_calls++;
    int k;
    for (k = 0; k < 96; k++) if (canon_eq(&c, &Rc[k])) break;
    if (k == 96) return -1;
    int img[NV];
    for (int i = 0; i < NV; i++) img[c.lab[i]] = Rc[k].lab[i];
    for (int j = 0; j < 6; j++) pi[j] = img[135 + j] - 135;
    for (int j = 0; j < 6; j++) for (int s = 0; s < 9; s++) {
        int v = img[81 + j * 9 + s] - 81;
        if (v / 9 != pi[j]) { fprintf(stderr, "Zertifikat: Spalte\n"); exit(1); }
        sig[j][s] = v % 9;
    }
    /* Nachpruefung: Bild als Menge gleich R[k] */
    static char seen[9 * 9 * 9 * 9 * 9 * 9 / 8 + 1];
    long keys[81];
    for (int i = 0; i < 81; i++) {
        int x[6]; for (int j = 0; j < 6; j++) x[pi[j]] = sig[j][w[i][j]];
        long key = 0; for (int j = 0; j < 6; j++) key = key * 9 + x[j];
        keys[i] = key;
    }
    for (int i = 0; i < 81; i++) { long key = 0; for (int j = 0; j < 6; j++) key = key * 9 + R[k][i][j]; seen[key >> 3] |= 1 << (key & 7); }
    int ok = 1;
    for (int i = 0; i < 81; i++) if (!(seen[keys[i] >> 3] >> (keys[i] & 7) & 1)) ok = 0;
    for (int i = 0; i < 81; i++) { long key = 0; for (int j = 0; j < 6; j++) key = key * 9 + R[k][i][j]; seen[key >> 3] = 0; }
    if (!ok) { fprintf(stderr, "Zertifikat falsch!\n"); exit(1); }
    return k;
}

/* ---------- Maximalitaet eines 6-Netzes: gibt es eine Zerlegung in 9 gemeinsame Transversalen? ---------- */
static int has_cover(const int (*w)[6]) {
    /* Zellen: Index i (Wort); Transversale = 9 Woerter mit je verschiedenen Symbolen in allen 6 Spalten */
    static u128 tm[20000]; int nt = 0; static int t0[20000];
    int idx[9][9]; /* Wort mit (w0,w1) */
    for (int i = 0; i < 81; i++) idx[w[i][0]][w[i][1]] = i;
    /* Rekursion ueber Spalte 0 = Zeile */
    int stack[9], cm[9];
    int r = 0; int choice[10]; int used[6] = {0};
    (void)stack; (void)cm;
    choice[0] = -1;
    int usedS[10][6]; memset(usedS, 0, sizeof usedS);
    while (r >= 0) {
        choice[r]++;
        if (choice[r] >= 9) { r--; continue; }
        int i = idx[r][choice[r]]; int ok = 1;
        for (int j = 1; j < 6; j++) if (usedS[r][j] >> w[i][j] & 1) { ok = 0; break; }
        if (!ok) continue;
        for (int j = 1; j < 6; j++) usedS[r + 1][j] = usedS[r][j] | 1 << w[i][j];
        stack[r] = i;
        if (r == 8) {
            u128 m = 0; for (int a = 0; a < 9; a++) m |= ONE << stack[a];
            tm[nt] = m; t0[nt] = w[stack[0]][1]; nt++;
            continue;
        }
        r++; choice[r] = -1;
    }
    (void)used;
    /* exakte Ueberdeckung: Tiefe d = Wort (0,d) */
    int pos[10]; u128 cov[10]; int d = 0; pos[0] = -1; cov[0] = 0;
    while (d >= 0) {
        pos[d]++;
        while (pos[d] < nt && (t0[pos[d]] != d || (tm[pos[d]] & cov[d]))) pos[d]++;
        if (pos[d] >= nt) { d--; continue; }
        if (d == 8) return 1;
        cov[d + 1] = cov[d] | tm[pos[d]]; d++; pos[d] = -1;
    }
    return 0;
}

/* ---------- Tripelsuche ---------- */
static long nodes_B = 0, nodes_C = 0, pairs_ordered = 0;
static int *LA[9], nLA[9], *LB[9], nLB[9];
static uint16_t curB[9], curC[9];
static int labA[81], labB[81], labC[81];
static int mode_sym, mode; static FILE *cert; /* mode: 0 nosym, 1 sym, 2 sym2 */
static long Aidx;
static long species_hits[96]; static long triples_rec = 0;
static int is_trans_of(int t, const int *lab) { int m = 0; for (int r = 0; r < 9; r++) m |= 1 << lab[Tc[t][r]]; return m == 511; }

static void labels(const uint16_t *m, int *lab) { for (int c = 0; c < 9; c++) for (int r = 0; r < 9; r++) lab[Tc[m[c]][r]] = c; }

static void emit_triple(void) {
    int w[81][6];
    for (int i = 0; i < 81; i++) { w[i][0] = i / 9; w[i][1] = i % 9; w[i][2] = P[i]; w[i][3] = labA[i]; w[i][4] = labB[i]; w[i][5] = labC[i]; }
    int pi[6], sig[6][9];
    int k = identify((const int (*)[6])w, pi, sig);
    if (k < 0) { fprintf(stderr, "NEUE SPEZIES bei A=%ld\n", Aidx); printf("NEUE SPEZIES\n"); exit(2); }
    species_hits[k]++; triples_rec++;
    if (cert) {
        /* Zeile: A B C (je 81 Ziffern) Vertreter pi sig */
        char buf[600]; int p = 0;
        for (int i = 0; i < 81; i++) { buf[p++] = '0' + labA[i]; } buf[p++] = ' ';
        for (int i = 0; i < 81; i++) { buf[p++] = '0' + labB[i]; } buf[p++] = ' ';
        for (int i = 0; i < 81; i++) { buf[p++] = '0' + labC[i]; } buf[p++] = ' ';
        p += sprintf(buf + p, "%s ", Rid[k]);
        for (int j = 0; j < 6; j++) { buf[p++] = '0' + pi[j]; } buf[p++] = ' ';
        for (int j = 0; j < 6; j++) for (int s = 0; s < 9; s++) buf[p++] = '0' + sig[j][s];
        buf[p++] = '\n'; fwrite(buf, 1, p, cert);
    }
}

static void C_rec(int d, u128 cov) {
    nodes_C++;
    if (d == 9) {
        pairs_ordered++;
        int c = memcmp(curB, curC, 0); (void)c;
        int cmp = 0; for (int i = 0; i < 9; i++) if (curB[i] != curC[i]) { cmp = curB[i] < curC[i] ? -1 : 1; break; }
        if (cmp < 0 && mode_sym) { labels(curC, labC); emit_triple(); }
        return;
    }
    for (int i = 0; i < nLB[d]; i++) { int t = LB[d][i]; if (Tm[t] & cov) continue; curC[d] = t; C_rec(d + 1, cov | Tm[t]); }
}

static void B_rec(int d, u128 cov) {
    nodes_B++;
    if (d == 9) {
        labels(curB, labB);
        for (int e = 0; e < 9; e++) { nLB[e] = 0; for (int i = 0; i < nLA[e]; i++) { int t = LA[e][i]; if (is_trans_of(t, labB)) LB[e][nLB[e]++] = t; } }
        C_rec(0, 0);
        return;
    }
    for (int i = 0; i < nLA[d]; i++) { int t = LA[d][i]; if (Tm[t] & cov) continue; curB[d] = t; B_rec(d + 1, cov | Tm[t]); }
}

static double now(void) { struct timespec ts; clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: b4 P reps sym|nosym|reps [cert]\n"); return 1; }
    double t0 = now();
    read_reps(argv[2]);
    if (!strcmp(argv[3], "reps")) {
        int nmax = 0;
        for (int k = 0; k < 96; k++) { int c = has_cover((const int (*)[6])R[k]); nmax += !c; printf("%s %s\n", Rid[k], c ? "nicht-maximal" : "maximal"); }
        printf("maximal %d, nicht maximal %d\n", nmax, 96 - nmax);
        return 0;
    }
    mode = !strcmp(argv[3], "sym") ? 1 : !strcmp(argv[3], "sym2") ? 2 : 0;
    mode_sym = mode >= 1;
    FILE *f = fopen(argv[1], "r"); if (!f) { perror(argv[1]); return 1; }
    for (int i = 0; i < 81; i++) if (fscanf(f, "%d", &P[i]) != 1) return 1;
    int ng; if (fscanf(f, "%d", &ng) != 1) return 1;
    int (*gen)[81] = malloc(ng * sizeof *gen);
    for (int g = 0; g < ng; g++) for (int i = 0; i < 81; i++) if (fscanf(f, "%d", &gen[g][i]) != 1) return 1;
    fclose(f);
    if (argc > 4 && mode == 1) cert = fopen(argv[4], "w");

    unsigned char cells[9];
    trans_rec(P, 0, 0, 0, cells);
    for (int c = 0; c < 9; c++) { L0[c] = malloc(nT * sizeof(int)); nL0[c] = 0; }
    for (int t = 0; t < nT; t++) L0[T0[t]][nL0[T0[t]]++] = t;
    for (int c = 0; c < 9; c++) { LA[c] = malloc(nT * sizeof(int)); LB[c] = malloc(nT * sizeof(int)); }
    printf("Transversalen: %d\n", nT);

    hbuild();
    if (mode == 2) {
        /* ganze Gruppe G(P) als Zellpermutationen (Abschluss der Erzeuger), dann Bahnen des Stabilisators
           von Zelle 0 auf den Transversalen durch Zelle 0; nur Bahnvertreter (kleinste Nummer) zulassen. */
        long cap = 1 << 16, ng2 = 1; unsigned char (*E)[81] = malloc(cap * 81);
        for (int i = 0; i < 81; i++) E[0][i] = i;
        long hs = 1 << 18; long *hh = malloc(hs * sizeof(long)); for (long i = 0; i < hs; i++) hh[i] = -1;
        #define HP(p) ({ uint64_t h_ = 1469598103934665603ULL; for (int k_ = 0; k_ < 81; k_++) h_ = (h_ ^ (p)[k_]) * 1099511628211ULL; h_; })
        { long h = HP(E[0]) & (hs - 1); hh[h] = 0; }
        for (long a = 0; a < ng2; a++) for (int g = 0; g < ng; g++) {
            unsigned char x[81]; for (int i = 0; i < 81; i++) x[i] = gen[g][E[a][i]];
            long h = HP(x) & (hs - 1); int found = 0;
            while (hh[h] >= 0) { if (!memcmp(E[hh[h]], x, 81)) { found = 1; break; } h = (h + 1) & (hs - 1); }
            if (found) continue;
            if (ng2 == cap) { cap *= 2; E = realloc(E, cap * 81); }
            memcpy(E[ng2], x, 81); hh[h] = ng2++;
            if (ng2 * 2 > hs) { fprintf(stderr, "Gruppe zu gross\n"); return 1; }
        }
        long nst = 0;
        allow0 = calloc(nT, 1);
        char *done = calloc(nT, 1); int nrep0 = 0;
        for (int i = 0; i < nL0[0]; i++) {
            int t = L0[0][i]; if (done[t]) continue;
            allow0[t] = 1; nrep0++;
            for (long a = 0; a < ng2; a++) {
                if (E[a][0] != 0) continue;
                u128 m = 0; for (int r = 0; r < 9; r++) m |= ONE << E[a][Tc[t][r]];
                int u = hfind(m); if (u < 0 || T0[u] != 0) { fprintf(stderr, "Stabilisator\n"); return 1; }
                done[u] = 1;
            }
        }
        for (long a = 0; a < ng2; a++) nst += E[a][0] == 0;
        printf("|G(P)| aus Abschluss: %ld, |Stab(Zelle 0)| = %ld; Transversalen durch Zelle 0: %d, davon Bahnvertreter %d\n",
               ng2, nst, nL0[0], nrep0);
    }
    uint16_t cur[9];
    double t1 = now();
    mates_rec(0, 0, cur);
    for (long i = 1; i < nM; i++) if (cmp_mate(&M[i - 1], &M[i]) >= 0) { fprintf(stderr, "Partner nicht sortiert\n"); return 1; }
    printf("Partner: %ld (Knoten %ld, %.2f s)\n", nM, nodes_mates, now() - t1);

    /* Bahnen unter G(P) (Modus sym und nosym; sym2 braucht sie nicht) */
    long *osz = NULL;
    if (mode != 2) {
    int *tperm = malloc((size_t)ng * nT * sizeof(int));
    for (int g = 0; g < ng; g++) for (int t = 0; t < nT; t++) {
        u128 m = 0; for (int r = 0; r < 9; r++) m |= ONE << gen[g][Tc[t][r]];
        int u = hfind(m); if (u < 0) { fprintf(stderr, "Bild keine Transversale\n"); return 1; }
        tperm[g * nT + t] = u;
    }
    uf = malloc(nM * sizeof(uint32_t)); for (long i = 0; i < nM; i++) uf[i] = i;
    for (long i = 0; i < nM; i++) for (int g = 0; g < ng; g++) {
        mate_t x;
        for (int c = 0; c < 9; c++) { int u = tperm[g * nT + M[i].t[c]]; x.t[T0[u]] = u; }
        long j = find_mate(&x); if (j < 0) { fprintf(stderr, "Bild kein Partner\n"); return 1; }
        uint32_t a = ufind(i), b = ufind(j); if (a != b) { if (a < b) uf[b] = a; else uf[a] = b; }
    }
    osz = calloc(nM, sizeof(long)); long norb = 0;
    for (long i = 0; i < nM; i++) { osz[ufind(i)]++; }
    for (long i = 0; i < nM; i++) if (ufind(i) == i) norb++;
    printf("Bahnen der Partner unter G(P): %ld\n", norb);
    }

    double t2 = now();
    long sum_pairs_weighted = 0; /* Summe ueber A (mit Bahngewicht) der geordneten (B,C)-Paare */
    long nA = 0, A_with = 0;
    for (long a = 0; a < nM; a++) {
        if (mode == 1 && ufind(a) != a) continue;
        Aidx = a; nA++;
        labels(M[a].t, labA);
        for (int e = 0; e < 9; e++) { nLA[e] = 0; for (int i = 0; i < nL0[e]; i++) { int t = L0[e][i]; if (is_trans_of(t, labA)) LA[e][nLA[e]++] = t; } }
        long before = pairs_ordered;
        B_rec(0, 0);
        long pa = pairs_ordered - before;
        if (pa) A_with++;
        sum_pairs_weighted += pa * (mode == 1 ? osz[a] : 1);
    }
    double t3 = now();
    if (mode != 2 && sum_pairs_weighted % 6) { fprintf(stderr, "Summe nicht durch 6 teilbar\n"); return 1; }
    printf("A durchlaufen: %ld (davon mit Tripel %ld)\n", nA, A_with);
    printf("Knoten B-Stufe %ld, C-Stufe %ld, zusammen %ld\n", nodes_B, nodes_C, nodes_B + nodes_C);
    printf("geordnete (B,C)-Paare im Lauf: %ld\n", pairs_ordered);
    if (mode != 2) printf("Tripel {A,B,C} insgesamt (ohne Symmetrie gezaehlt bzw. hochgerechnet): %ld\n", sum_pairs_weighted / 6);
    if (mode_sym) {
        int ns = 0; for (int k = 0; k < 96; k++) ns += species_hits[k] > 0;
        printf("%s: %ld; Traces-Aufrufe %d; Spezies gefunden: %d\n", mode == 1 ? "Tripel mit A = Bahnvertreter (je {B,C} einmal)" : "Tripel im Lauf (je {B,C} einmal)", triples_rec, ncanon_calls, ns);
        printf("Spezies:");
        for (int k = 0; k < 96; k++) if (species_hits[k]) printf(" %s", Rid[k] + 5);
        printf("\n");
    }
    printf("Zeit: Tripelsuche %.2f s, gesamt %.2f s\n", t3 - t2, now() - t0);
    if (cert) fclose(cert);
    return 0;
}
