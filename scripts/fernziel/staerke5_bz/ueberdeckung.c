/* ueberdeckung.c -- alle exakten Ueberdeckungen (Knuth, Algorithmus X mit tanzenden Zeigern).
 *
 * Eingabe (stdin): "S Z K", dann Z Zeilen zu je K Spaltennummern (0..S-1).
 * Ausgabe: je Loesung eine Zeile "L i1 i2 ..." (Zeilennummern, aufsteigend), am Ende "ANZAHL n KNOTEN k".
 * Mit Argument GRENZE bricht die Suche nach GRENZE Knoten ab ("ABBRUCH").
 * Nur C-Standardbibliothek, deterministisch.
 */
#include <stdio.h>
#include <stdlib.h>

static int *L, *R, *U, *D, *C, *ZL, *GR;
static int S, Z, K, *wahl, tiefe;
static unsigned long long knoten, loesungen, grenze;

static void decke(int c) {
    L[R[c]] = L[c]; R[L[c]] = R[c];
    for (int i = D[c]; i != c; i = D[i]) for (int j = R[i]; j != i; j = R[j]) { U[D[j]] = U[j]; D[U[j]] = D[j]; GR[C[j]]--; }
}
static void oeffne(int c) {
    for (int i = U[c]; i != c; i = U[i]) for (int j = L[i]; j != i; j = L[j]) { GR[C[j]]++; U[D[j]] = j; D[U[j]] = j; }
    L[R[c]] = c; R[L[c]] = c;
}
static int vgl(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }
static int suche(void) {
    if (grenze && ++knoten > grenze) return 1;
    if (!grenze) knoten++;
    if (R[0] == 0) {
        loesungen++;
        int *s = malloc(sizeof(int) * tiefe);
        for (int i = 0; i < tiefe; i++) s[i] = wahl[i];
        qsort(s, tiefe, sizeof(int), vgl);
        printf("L"); for (int i = 0; i < tiefe; i++) printf(" %d", s[i]); printf("\n");
        free(s); return 0;
    }
    int c = R[0];
    for (int j = R[0]; j != 0; j = R[j]) if (GR[j] < GR[c]) c = j;
    if (GR[c] == 0) return 0;
    decke(c);
    for (int r = D[c]; r != c; r = D[r]) {
        wahl[tiefe++] = ZL[r];
        for (int j = R[r]; j != r; j = R[j]) decke(C[j]);
        int ab = suche();
        for (int j = L[r]; j != r; j = L[j]) oeffne(C[j]);
        tiefe--;
        if (ab) { oeffne(c); return 1; }
    }
    oeffne(c);
    return 0;
}
int main(int argc, char **argv) {
    grenze = argc > 1 ? strtoull(argv[1], NULL, 10) : 0;
    if (scanf("%d %d %d", &S, &Z, &K) != 3) return 2;
    long N = 1 + S + (long)Z * K;
    L = malloc(sizeof(int) * N); R = malloc(sizeof(int) * N); U = malloc(sizeof(int) * N); D = malloc(sizeof(int) * N);
    C = malloc(sizeof(int) * N); ZL = malloc(sizeof(int) * N); GR = calloc(S + 1, sizeof(int)); wahl = malloc(sizeof(int) * (Z + 1));
    for (int c = 0; c <= S; c++) { L[c] = c ? c - 1 : S; R[c] = c == S ? 0 : c + 1; U[c] = D[c] = c; C[c] = c; }
    int x = S + 1;
    for (int z = 0; z < Z; z++) {
        int erst = x;
        for (int i = 0; i < K; i++, x++) {
            int c; if (scanf("%d", &c) != 1 || c < 0 || c >= S) return 2;
            c++; C[x] = c; ZL[x] = z; GR[c]++;
            U[x] = U[c]; D[x] = c; D[U[c]] = x; U[c] = x;
            L[x] = i ? x - 1 : erst + K - 1; R[x] = i == K - 1 ? erst : x + 1;
        }
    }
    int ab = suche();
    printf("%s %llu KNOTEN %llu\n", ab ? "ABBRUCH" : "ANZAHL", loesungen, knoten);
    return 0;
}
