/* translation.c -- (5, p^3, 3)-MDS-Codes mit einer Translation tau: c -> c + w der Ordnung p.
 * w = (1,1,1,1,1) (Gewicht 5) oder w = (0,1,1,1,1) (Gewicht 4). Gewicht 3 gibt stets ein
 * zyklisches Tripel (siehe Dokument) und wird nicht gesucht.
 *
 * Formulierung: C ist Vereinigung von p^2 Bahnen von <tau>. Zeilen = Bahnen (Vertreter mit
 * c_0 = 0 bei Gewicht 5, c_1 = 0 bei Gewicht 4), Spalten (Items) = (T, Klasse von c_T mod w_T)
 * fuer die zehn 3-Mengen T; jede Bahn deckt je T genau ein Item. Exakte Ueberdeckung (DLX, MRV).
 *
 * Symmetriebrechung unter dem Normalisator von <tau> (std-only):
 *  - Translationen: Nullbahn erzwungen.
 *  - Gruppe G des Stabilisators: gemeinsamer Skalar auf den verschobenen Spalten, Spaltenpermutationen
 *    (S_5 bzw. S_4 auf 1..4), bei Gewicht 4 jede Permutation der Symbole von Spalte 0 mit 0 -> 0.
 *  - Bahnen O_1, O_2, ... der Nicht-Null-Zeilen unter G: Teilproblem k erzwingt den Vertreter von O_k
 *    und verbietet O_1..O_{k-1}. Jede Loesung ist zu einer Loesung genau eines Teilproblems aequivalent.
 *  - Gewicht 4 zusaetzlich: an jedem Knoten nur die kleinste noch unbenutzte Farbe (Symbol in Spalte 0).
 * Blatt: alle 20p Tripel der Zweierschnitte werden auf Gruppenisotopie geprueft (Zeilenabbildungen
 * bilden eine Gruppe). Ausgabe der Loesungen: zyklenfreie immer, alle mit Option "alle".
 *
 * Aufruf: translation p w modus [k_von k_bis] [zeitlimit_s]
 *   modus: zaehl (zaehlen, zyklenfreie ausgeben), alle (jede Loesung ausgeben),
 *          schaetz:S:seed (Knuth-Schaetzer, S Pfade je Teilproblem)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <stdint.h>

static int P, W, NR, NI, NC = 5, NT = 10;      /* NR = p^4 Zeilen, NI = 10 p^2 Items */
static int T3[10][3];
static int wv[5];
static int rowItem[20000][10];
static int rowWord[20000][5];

/* ---------- DLX ---------- */
static int *L_, *R_, *U_, *D_, *C_, *RW, *S_;   /* Knoten 0..NI Kopf/Spalten, dann Zeilenknoten */
static int nNodes;
static int rowFirst[20000];
static int rowDead[20000];

static void build(void) {
    int tot = 1 + NI + NR * NT;
    L_ = malloc(sizeof(int) * tot); R_ = malloc(sizeof(int) * tot); U_ = malloc(sizeof(int) * tot);
    D_ = malloc(sizeof(int) * tot); C_ = malloc(sizeof(int) * tot); RW = malloc(sizeof(int) * tot);
    S_ = calloc(NI + 1, sizeof(int));
    for (int i = 0; i <= NI; i++) { L_[i] = i - 1; R_[i] = i + 1; U_[i] = D_[i] = i; C_[i] = i; }
    L_[0] = NI; R_[NI] = 0;
    nNodes = NI + 1;
    for (int r = 0; r < NR; r++) {
        int first = -1;
        for (int k = 0; k < NT; k++) {
            int c = rowItem[r][k] + 1, x = nNodes++;
            C_[x] = c; RW[x] = r;
            U_[x] = U_[c]; D_[x] = c; D_[U_[c]] = x; U_[c] = x; S_[c]++;
            if (first < 0) { first = x; L_[x] = R_[x] = x; }
            else { L_[x] = L_[first]; R_[x] = first; R_[L_[first]] = x; L_[first] = x; }
        }
        rowFirst[r] = first;
    }
}
static void cover(int c) {
    L_[R_[c]] = L_[c]; R_[L_[c]] = R_[c];
    for (int i = D_[c]; i != c; i = D_[i])
        for (int j = R_[i]; j != i; j = R_[j]) { U_[D_[j]] = U_[j]; D_[U_[j]] = D_[j]; S_[C_[j]]--; }
}
static void uncover(int c) {
    for (int i = U_[c]; i != c; i = U_[i])
        for (int j = L_[i]; j != i; j = L_[j]) { S_[C_[j]]++; U_[D_[j]] = j; D_[U_[j]] = j; }
    L_[R_[c]] = c; R_[L_[c]] = c;
}
static void selectRow(int r) { int x = rowFirst[r]; cover(C_[x]); for (int j = R_[x]; j != x; j = R_[j]) cover(C_[j]); }
static void unselectRow(int r) { int x = rowFirst[r]; for (int j = L_[x]; j != x; j = L_[j]) uncover(C_[j]); uncover(C_[x]); }
/* Zeile entfernen (verbieten): aus allen Spalten aushaengen */
static void killRow(int r) { int x = rowFirst[r]; int j = x; do { U_[D_[j]] = U_[j]; D_[U_[j]] = D_[j]; S_[C_[j]]--; j = R_[j]; } while (j != x); }
static void reviveRow(int r) { int x = rowFirst[r]; int j = L_[x]; do { S_[C_[j]]++; U_[D_[j]] = j; D_[U_[j]] = j; j = L_[j]; } while (j != L_[x]); }

/* ---------- Kodierung ---------- */
static int mod(int a) { a %= P; return a < 0 ? a + P : a; }
static void normWord(int *c) { /* Vertreter der Bahn: Gewicht 5: c_0 = 0; Gewicht 4: c_1 = 0 */
    int s = (W == 5 || NC == 4) ? c[0] : c[1];
    for (int i = 0; i < NC; i++) c[i] = mod(c[i] - s * wv[i]);
}
static int rowOf(const int *c0) { int c[5]; memcpy(c, c0, sizeof c); normWord(c);
    if (NC == 4) return (c[1] * P + c[2]) * P + c[3];
    return W == 5 ? ((c[1] * P + c[2]) * P + c[3]) * P + c[4] : ((c[0] * P + c[2]) * P + c[3]) * P + c[4]; }
static int itemOf(int t, const int *c) {
    int a = c[T3[t][0]], b = c[T3[t][1]], d = c[T3[t][2]];
    int f = -1, v[3] = {a, b, d}, ww[3] = {wv[T3[t][0]], wv[T3[t][1]], wv[T3[t][2]]};
    for (int k = 0; k < 3; k++) if (ww[k]) { f = k; break; }
    int s = v[f];
    for (int k = 0; k < 3; k++) v[k] = mod(v[k] - s * ww[k]);
    int o[2], m = 0; for (int k = 0; k < 3; k++) if (k != f) o[m++] = v[k];
    return t * P * P + o[0] * P + o[1];
}

/* ---------- Gruppe G auf Zeilen ---------- */
static int perm5[120][5], nPerm;
static void genPerms(void) {
    int a[5] = {0, 1, 2, 3, 4}; nPerm = 0;
    for (int i0 = 0; i0 < 5; i0++) for (int i1 = 0; i1 < 5; i1++) for (int i2 = 0; i2 < 5; i2++) for (int i3 = 0; i3 < 5; i3++) {
        int i4 = 10 - i0 - i1 - i2 - i3; int q[5] = {i0, i1, i2, i3, i4}, u = 0, ok = 1;
        for (int k = 0; k < 5; k++) { if (q[k] < 0 || q[k] > 4 || (u >> q[k] & 1)) { ok = 0; break; } u |= 1 << q[k]; }
        if (!ok) continue;
        if (NC == 5 && W == 4 && q[0] != 0) continue;
        if (NC == 4 && q[4] != 4) continue;
        memcpy(perm5[nPerm++], q, sizeof q);
    }
    (void)a;
}
/* Bahnen unter G: Skalar m, Permutation, bei Gewicht 4 Spalte 0 beliebig mit 0 -> 0 (Klassen {0}, {!=0}) */
static int orbitId[20000], nOrb, orbRep[20000], orbSize[20000];
static void orbits(void) {
    for (int r = 0; r < NR; r++) orbitId[r] = -1;
    nOrb = 0;
    int *stack = malloc(sizeof(int) * NR);
    for (int r = 1; r < NR; r++) {
        int ok = 1; for (int k = 0; k < NT; k++) if (rowItem[r][k] == rowItem[0][k]) ok = 0;
        if (!ok) orbitId[r] = -2;   /* mit der Nullbahn unvertraeglich: in keiner Loesung */
    }
    for (int r = 1; r < NR; r++) {
        if (orbitId[r] != -1) continue;
        int id = nOrb++, sp = 0, size = 0; orbRep[id] = r; orbitId[r] = id; stack[sp++] = r;
        while (sp) {
            int x = stack[--sp]; size++;
            /* Erzeuger: alle Skalare und Permutationen (klein genug) */
            for (int m = 1; m < P; m++) for (int g = 0; g < nPerm; g++) {
                int c[5];
                c[4] = 0;
                for (int i = 0; i < NC; i++) c[perm5[g][i]] = rowWord[x][i];
                for (int i = 0; i < NC; i++) if (wv[i]) c[i] = c[i] * m % P;
                int y = rowOf(c);
                if (W == 4 && NC == 5) {   /* alle Farben !=0 gleichwertig */
                    int cc[5]; memcpy(cc, rowWord[y], sizeof cc);
                    if (cc[0]) for (int col = 1; col < P; col++) { cc[0] = col; int z = rowOf(cc); if (orbitId[z] == -1) { orbitId[z] = id; stack[sp++] = z; } }
                }
                if (orbitId[y] == -1) { orbitId[y] = id; stack[sp++] = y; }
            }
        }
        orbSize[id] = size;
        /* Vertreter: bei Gewicht 4 Farbe 0 oder 1 */
        if (W == 4 && NC == 5) { for (int z = 1; z < NR; z++) if (orbitId[z] == id && rowWord[z][0] <= 1) { orbRep[id] = z; break; } }
    }
    free(stack);
}

/* ---------- Blatt: Tripeltest ---------- */
static int chosen[200], depth;
static int code[1331 * 30][5]; static int nCode;
static int isGroupSq(int Lsq[][32]) {
    int inv0[32], Q[32][32];
    for (int y = 0; y < P; y++) inv0[Lsq[0][y]] = y;
    for (int x = 0; x < P; x++) for (int s = 0; s < P; s++) Q[x][s] = Lsq[x][inv0[s]];
    /* Q[x] sind Permutationen; Gruppe genau dann, wenn Q[a]∘Q[b] in Q fuer alle a,b.
       Index: Q[x] ist durch Q[x][0]... nicht eindeutig; Suche ueber Bild von 0 (Q[x](0) = L[x][inv0[0]] paarweise verschieden) */
    int byImg0[32];
    for (int x = 0; x < P; x++) byImg0[Q[x][0]] = x;
    for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) {
        int c0 = Q[a][Q[b][0]], x = byImg0[c0];
        for (int s = 0; s < P; s++) if (Q[a][Q[b][s]] != Q[x][s]) return 0;
    }
    return 1;
}
static int countCyclic(void) {
    nCode = 0;
    for (int k = 0; k < depth; k++) for (int t = 0; t < P; t++) {
        for (int i = 0; i < NC; i++) code[nCode][i] = mod(rowWord[chosen[k]][i] + t * wv[i]);
        nCode++;
    }
    int cyc = 0; static int Lsq[32][32];
    for (int i = 0; i < NC; i++) {
        int rest[4], m = 0; for (int j = 0; j < NC; j++) if (j != i) rest[m++] = j;
        for (int a = 0; a < P; a++)
            for (int x = 0; x < (NC == 4 ? 1 : NC - 1); x++) {
                int tr[3], mm = 0; for (int j = 0; j < NC - 1; j++) if (j != x || NC == 4) { if (mm < 3) tr[mm++] = rest[j]; }
                for (int q = 0; q < nCode; q++) if (code[q][i] == a) Lsq[code[q][tr[0]]][code[q][tr[1]]] = code[q][tr[2]];
                cyc += isGroupSq(Lsq);
            }
    }
    return cyc;
}

/* Gewicht 4: Zweierschnitt an Spalte 0 mit Wert x (alle Woerter bekannt, sobald Farbe x voll ist) zyklisch? */
static int sliceCyclic(int x) {
    static int Lsq[32][32]; int words[1331][5], nw = 0;
    for (int k = 0; k < depth; k++) if (rowWord[chosen[k]][0] == x)
        for (int t = 0; t < P; t++) { for (int i = 0; i < 5; i++) words[nw][i] = mod(rowWord[chosen[k]][i] + t * wv[i]); nw++; }
    for (int y = 1; y <= 4; y++) {
        int tr[3], m = 0; for (int j = 1; j <= 4; j++) if (j != y) tr[m++] = j;
        for (int q = 0; q < nw; q++) Lsq[words[q][tr[0]]][words[q][tr[1]]] = words[q][tr[2]];
        if (isGroupSq(Lsq)) return 1;
    }
    return 0;
}
/* Schnelltest (Lemma Q): Zweierschnitt an Spalte 0, Wert x, ist genau dann zyklisch (in einem seiner vier
   Tripel), wenn die Klasse E_x (Punkte (e2,e3,e4)) laengs einer der Richtungen (1,0,0), (0,1,0), (0,0,1),
   (1,1,1) auf eine Gerade projiziert wird. Mit KONTROLLE wird jedes Mal gegen sliceCyclic geprueft. */
static int kontrolle;
static int sliceCyclicFast(int x) {
    int q[32][2], n = 0;
    for (int d = 0; d < 4; d++) {
        n = 0;
        for (int k = 0; k < depth; k++) if (rowWord[chosen[k]][0] == x) {
            const int *e = rowWord[chosen[k]] + 2;
            if (d == 0) { q[n][0] = e[1]; q[n][1] = e[2]; }
            else if (d == 1) { q[n][0] = e[0]; q[n][1] = e[2]; }
            else if (d == 2) { q[n][0] = e[0]; q[n][1] = e[1]; }
            else { q[n][0] = mod(e[1] - e[0]); q[n][1] = mod(e[2] - e[0]); }
            n++;
        }
        int a0 = mod(q[1][0] - q[0][0]), a1 = mod(q[1][1] - q[0][1]), col = 1;
        for (int k = 2; k < n && col; k++) if (mod(a0 * (q[k][1] - q[0][1]) - a1 * (q[k][0] - q[0][0]))) col = 0;
        if (col) return 1;
    }
    return 0;
}
static int sliceTest(int x) {
    int f = sliceCyclicFast(x);
    if (kontrolle && f != sliceCyclic(x)) { fprintf(stderr, "KONTROLLE: Schnelltest weicht ab\n"); exit(3); }
    return f;
}
/* ---------- Suche ---------- */
static long long nodes, sols, solsAcyc, pruned, splitCtr; static int splitDepth = 3; static int printAll, zfMode, splitN = 1, splitJ = 0;
static int colorCnt[32];
static int target;
static int histCyc[1000];
static FILE *out;
static double tLimit; static clock_t t0; static int timedOut;
static uint64_t rng = 88172645463325252ULL;
static uint64_t xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }

static int allowedColor(int r) {
    if (W != 4 || NC != 5) return 1;
    int x = rowWord[r][0];
    if (colorCnt[x]) return 1;
    int mn = -1; for (int y = 0; y < P; y++) if (!colorCnt[y]) { mn = y; break; }
    return x == mn;
}
static void leaf(void) {
    sols++;
    int cyc = countCyclic();
    if (cyc < 1000) histCyc[cyc]++;
    if (cyc == 0) solsAcyc++;
    if (printAll || cyc == 0) {
        fprintf(out, "L %d", cyc);
        for (int k = 0; k < depth; k++) fprintf(out, " %d", chosen[k]);
        fprintf(out, "\n"); fflush(out);
    }
}
static void search(void) {
    nodes++;
    if ((nodes & 0xFFFF) == 0 && tLimit > 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > tLimit) timedOut = 1;
    if (timedOut) return;
    if (R_[0] == 0) { leaf(); return; }
    int best = -1, bs = 1 << 30;
    for (int c = R_[0]; c != 0; c = R_[c]) if (S_[c] < bs) { bs = S_[c]; best = c; if (bs == 0) break; }
    if (bs == 0) return;
    cover(best);
    for (int i = D_[best]; i != best; i = D_[i]) {
        int r = RW[i];
        if (!allowedColor(r)) continue;
        for (int j = R_[i]; j != i; j = R_[j]) cover(C_[j]);
        chosen[depth++] = r; colorCnt[rowWord[r][0]]++;
        int skip = 0;
        if (depth == splitDepth && splitN > 1) { skip = (splitCtr++ % splitN) != splitJ; }
        if (!skip && zfMode && NC == 5 && W == 4 && colorCnt[rowWord[r][0]] == P && sliceTest(rowWord[r][0])) { skip = 1; pruned++; }
        if (!skip) search();
        depth--; colorCnt[rowWord[r][0]]--;
        for (int j = L_[i]; j != i; j = L_[j]) uncover(C_[j]);
    }
    uncover(best);
}
/* Knuth-Schaetzer: zufaelliger Pfad, Gewicht = Produkt der Verzweigungsgrade */
static double estNodes, estLeaves, estAcyc;
static void estimate(double w) {
    estNodes += w;
    if (R_[0] == 0) { estLeaves += w; if (countCyclic() == 0) estAcyc += w; return; }
    int best = -1, bs = 1 << 30;
    for (int c = R_[0]; c != 0; c = R_[c]) if (S_[c] < bs) { bs = S_[c]; best = c; if (bs == 0) break; }
    if (bs == 0) return;
    int cand[2000], nc = 0;
    for (int i = D_[best]; i != best; i = D_[i]) if (allowedColor(RW[i])) cand[nc++] = i;
    if (!nc) return;
    int i = cand[xr() % nc];
    int r = RW[i];
    cover(best);
    for (int j = R_[i]; j != i; j = R_[j]) cover(C_[j]);
    chosen[depth++] = r; colorCnt[rowWord[r][0]]++;
    if (!(zfMode && NC == 5 && W == 4 && colorCnt[rowWord[r][0]] == P && sliceTest(rowWord[r][0])))
        estimate(w * nc);
    else estNodes += w * nc;
    depth--; colorCnt[rowWord[r][0]]--;
    for (int j = L_[i]; j != i; j = L_[j]) uncover(C_[j]);
    uncover(best);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf: translation p w modus [k_von k_bis] [zeitlimit]\n"); return 2; }
    P = atoi(argv[1]); W = atoi(argv[2]);
    if (W == 44) { NC = 4; NT = 4; W = 4; }   /* Wuerfel: 4 Spalten, w = (1,1,1,1) */
    const char *modus = argv[3];
    for (int i = 0; i < 5; i++) wv[i] = (W == 5 || NC == 4 || i > 0) ? 1 : 0;
    int t = 0; for (int a = 0; a < NC; a++) for (int b = a + 1; b < NC; b++) for (int c = b + 1; c < NC; c++) { T3[t][0] = a; T3[t][1] = b; T3[t][2] = c; t++; }
    NR = NC == 5 ? P * P * P * P : P * P * P; NI = NT * P * P; target = P * P;
    for (int r = 0; r < NR; r++) {
        int a = r / (P * P * P), b = r / (P * P) % P, c = r / P % P, d = r % P, *x = rowWord[r];
        if (NC == 4) { x[0] = 0; x[1] = b; x[2] = c; x[3] = d; x[4] = 0; (void)a; }
        else if (W == 5) { x[0] = 0; x[1] = a; x[2] = b; x[3] = c; x[4] = d; }
        else { x[0] = a; x[1] = 0; x[2] = b; x[3] = c; x[4] = d; }
        if (rowOf(x) != r) { fprintf(stderr, "Kodierungsfehler\n"); return 1; }
        for (int k = 0; k < NT; k++) rowItem[r][k] = itemOf(k, x);
    }
    /* Kontrolle: jedes Item hat genau p^2 Zeilen */
    { int *cnt = calloc(NI, sizeof(int)); for (int r = 0; r < NR; r++) for (int k = 0; k < NT; k++) cnt[rowItem[r][k]]++;
      for (int i = 0; i < NI; i++) if (cnt[i] != NR / (P * P)) { fprintf(stderr, "Itemzaehlung falsch\n"); return 1; }
      free(cnt); }
    genPerms(); orbits();
    build();
    int kFrom = 0, kTo = nOrb - 1;
    if (argc >= 6) { kFrom = atoi(argv[4]); kTo = atoi(argv[5]); if (kTo >= nOrb) kTo = nOrb - 1; }
    tLimit = argc >= 7 ? atof(argv[6]) : 0;
    out = stdout;
    int est = !strncmp(modus, "schaetz", 7) || !strncmp(modus, "zfschaetz", 9); int S = 0;
    if (!strncmp(modus, "zfschaetz", 9)) { zfMode = 1; modus += 2; }
    if (est) { S = atoi(modus + 8); const char *q = strchr(modus + 8, ':'); rng ^= (uint64_t)(q ? atoll(q + 1) : 1) * 0x9E3779B97F4A7C15ULL; }
    printAll = !strcmp(modus, "alle");
    if (!strcmp(modus, "zyklenfrei")) zfMode = 1;
    kontrolle = getenv("KONTROLLE") != NULL;
    { const char *e = getenv("SPLIT"); if (e) sscanf(e, "%d/%d", &splitJ, &splitN);
      e = getenv("SPLITTIEFE"); if (e) splitDepth = atoi(e); }
    printf("p = %d, Gewicht %d, |G| = %d (ohne Spalte-0-Permutationen), Bahnen der Nicht-Null-Zeilen: %d\n",
           P, W, (P - 1) * nPerm, nOrb);
    t0 = clock();
    selectRow(0); chosen[0] = 0; depth = 1; colorCnt[0]++;
    double totN = 0, totL = 0, totA = 0;
    for (int k = 0; k <= kTo; k++) {
        /* Bahn k: verbiete alle Zeilen der Bahnen < k, erzwinge Vertreter von k */
        if (k >= kFrom) {
            int r = orbRep[k];
            long long n0 = nodes, s0 = sols, a0 = solsAcyc; clock_t c1 = clock();
            /* Vertreter muss noch verfuegbar sein (verbotene Bahnen sind ausgehaengt) */
            selectRow(r); chosen[depth++] = r; colorCnt[rowWord[r][0]]++;
            if (est) {
                estNodes = estLeaves = estAcyc = 0;
                for (int s = 0; s < S; s++) estimate(1.0);
                printf("Bahn %d (Groesse %d, Vertreter %d): Schaetzung Knoten %.3e, Loesungen %.3e, zyklenfrei %.3e\n",
                       k, orbSize[k], r, estNodes / S, estLeaves / S, estAcyc / S);
                totN += estNodes / S; totL += estLeaves / S; totA += estAcyc / S;
            } else {
                search();
                printf("Bahn %d (Groesse %d, Vertreter %d): Knoten %lld, Loesungen %lld, zyklenfrei %lld, %.1f s%s\n",
                       k, orbSize[k], r, nodes - n0, sols - s0, solsAcyc - a0, (double)(clock() - c1) / CLOCKS_PER_SEC,
                       timedOut ? " ZEITLIMIT" : "");
            }
            fflush(stdout);
            depth--; colorCnt[rowWord[r][0]]--; unselectRow(r);
            if (timedOut) break;
        }
        /* Bahn k verbieten */
        for (int r = 1; r < NR; r++) if (orbitId[r] == k) killRow(r);
    }
    if (est) printf("Summe Schaetzung: Knoten %.3e, Loesungen %.3e, zyklenfrei %.3e\n", totN, totL, totA);
    else {
        printf("Summe: Knoten %lld, Loesungen %lld, zyklenfrei %lld, beschnitten %lld, Teil %d/%d (Tiefe %d, Zweige %lld), %.1f s%s\n", nodes, sols, solsAcyc, pruned, splitJ, splitN, splitDepth, splitCtr,
               (double)(clock() - t0) / CLOCKS_PER_SEC, timedOut ? " (ZEITLIMIT, unvollstaendig)" : "");
        printf("Verteilung zyklische Tripel (Zahl: Loesungen):");
        for (int c = 0; c < 1000; c++) if (histCyc[c]) printf(" %d:%d", c, histCyc[c]);
        printf("\n");
    }
    return 0;
}
