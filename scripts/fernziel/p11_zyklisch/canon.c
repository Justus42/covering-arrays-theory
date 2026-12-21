/* canon.c -- Kanonische Form, |Aut| und zyklische Tripel fuer Netze der Primordnung p,
 * die mindestens ein zyklisches 3-Teilnetz haben.
 *
 * Eingabe (stdin): erste Zeile "p k", dann je Netz eine Zeile mit k Woertern zu p*p Zeichen
 * ('a' + Linienlabel des Punktes (x, y) an Stelle x*p + y).
 * Ausgabe je Netz: "<kanonische Form> aut=<|Aut|> zyk=<Zahl> <Tripel ...>"; die Tripel als i.j.k
 * (Klassenindizes der Eingabe, 0-basiert).
 *
 * Zyklizitaet (Pruefweg A dieses Programms, Albert): Das Tripel (A, B, C) ist genau dann zu (Z_p, +)
 * isotop, wenn die Hauptloop am Punkt 0 assoziativ ist (eine Gruppe der Primordnung p ist Z_p).
 * Kanonische Form: Ein Rahmen ist (geordnetes zyklisches Tripel (A, B, C), Ursprung O, Erzeuger g
 * der Hauptloop an O). Er legt Koordinaten fest: Isotopie zur Tafel x + y mit O -> (0, 0), eindeutig,
 * weil die Autotopien von Z_p mit (0, 0) -> (0, 0) genau die Skalare sind (Wahl von g).
 * Kodierung: die uebrigen k - 3 Klassen als Labelfolge (Labels nach erstem Auftreten), sortiert.
 * Kanonische Form = lexikographisches Minimum ueber alle Rahmen; |Aut| = Zahl der Rahmen mit Minimum
 * (Automorphismen operieren frei auf Rahmen). std-only C.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXK 14
static int P, NP, K;
static unsigned char cls[MAXK][128];      /* Label je Punkt */
static int at[MAXK][MAXK][16][16];        /* Punkt auf Linie i von A und Linie j von B */

static void build_at(void) {
    for (int a = 0; a < K; a++) for (int b = 0; b < K; b++) if (a != b)
        for (int q = 0; q < NP; q++) at[a][b][cls[a][q]][cls[b][q]] = q;
}

/* Hauptloop an O fuer (A, B, C): op[c1][c2]; Rueckgabe Identitaet */
static int loop_at(int A, int B, int C, int O, int op[16][16]) {
    int i0 = cls[A][O], j0 = cls[B][O];
    int iu[16], jv[16];
    for (int i = 0; i < P; i++) iu[cls[C][at[A][B][i][j0]]] = i;
    for (int j = 0; j < P; j++) jv[cls[C][at[A][B][i0][j]]] = j;
    for (int c1 = 0; c1 < P; c1++) for (int c2 = 0; c2 < P; c2++) op[c1][c2] = cls[C][at[A][B][iu[c1]][jv[c2]]];
    return cls[C][O];
}

static int cyclic_albert(int A, int B, int C) {
    int op[16][16]; loop_at(A, B, C, 0, op);
    for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) for (int c = 0; c < P; c++)
        if (op[op[a][b]][c] != op[a][op[b][c]]) return 0;
    return 1;
}

static unsigned char best[MAXK][128]; static int haveBest; static long long autCount;

int main(void) {
    if (scanf("%d %d", &P, &K) != 2) return 1;
    NP = P * P;
    static char buf[MAXK * 130 + 16];
    while (1) {
        int ok = 1;
        for (int c = 0; c < K; c++) { if (scanf("%s", buf) != 1) { ok = 0; break; } for (int q = 0; q < NP; q++) cls[c][q] = (unsigned char)(buf[q] - 'a'); }
        if (!ok) break;
        build_at();
        int tri[512][3], nt = 0;
        for (int a = 0; a < K; a++) for (int b = a + 1; b < K; b++) for (int c = b + 1; c < K; c++)
            if (cyclic_albert(a, b, c)) { tri[nt][0] = a; tri[nt][1] = b; tri[nt][2] = c; nt++; }
        haveBest = 0; autCount = 0;
        static const int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
        for (int t = 0; t < nt; t++) for (int pm = 0; pm < 6; pm++) {
            int A = tri[t][perm[pm][0]], B = tri[t][perm[pm][1]], C = tri[t][perm[pm][2]];
            int others[MAXK], no = 0; for (int d = 0; d < K; d++) if (d != A && d != B && d != C) others[no++] = d;
            for (int O = 0; O < NP; O++) {
                int op[16][16]; int e = loop_at(A, B, C, O, op);
                int i0 = cls[A][O], j0 = cls[B][O];
                int ucoord[16], vcoord[16];
                for (int g = 0; g < P; g++) {
                    if (g == e) continue;
                    int gam[16]; for (int z = 0; z < P; z++) gam[z] = -1;
                    gam[e] = 0; int xg = g, k = 1;
                    while (xg != e) { if (gam[xg] >= 0) { fprintf(stderr, "Loop nicht zyklisch\n"); return 2; } gam[xg] = k++; xg = op[xg][g]; }
                    if (k != P) { fprintf(stderr, "Erzeuger erzeugt nicht\n"); return 2; }
                    for (int i = 0; i < P; i++) ucoord[i] = gam[cls[C][at[A][B][i][j0]]];
                    for (int j = 0; j < P; j++) vcoord[j] = gam[cls[C][at[A][B][i0][j]]];
                    /* Kodierung der uebrigen Klassen */
                    unsigned char enc[MAXK][128];
                    int pt[128]; /* neuer Index -> alter Punkt */
                    for (int q = 0; q < NP; q++) pt[ucoord[cls[A][q]] * P + vcoord[cls[B][q]]] = q;
                    for (int r = 0; r < no; r++) {
                        int map[16]; for (int z = 0; z < P; z++) map[z] = -1; int nx = 0;
                        for (int q = 0; q < NP; q++) { int l = cls[others[r]][pt[q]]; if (map[l] < 0) map[l] = nx++; enc[r][q] = (unsigned char)map[l]; }
                    }
                    /* sortieren */
                    for (int a = 1; a < no; a++) { unsigned char tmp[128]; memcpy(tmp, enc[a], NP); int b = a; while (b > 0 && memcmp(enc[b - 1], tmp, NP) > 0) { memcpy(enc[b], enc[b - 1], NP); b--; } memcpy(enc[b], tmp, NP); }
                    int cmp = 0;
                    if (haveBest) { for (int r = 0; r < no && !cmp; r++) cmp = memcmp(enc[r], best[r], NP); }
                    if (!haveBest || cmp < 0) { for (int r = 0; r < no; r++) memcpy(best[r], enc[r], NP); haveBest = 1; autCount = 1; }
                    else if (cmp == 0) autCount++;
                }
            }
        }
        if (!haveBest) printf("KEIN_ZYKLISCHES_TRIPEL");
        else for (int r = 0; r < K - 3; r++) { if (r) putchar('.'); for (int q = 0; q < NP; q++) putchar('a' + best[r][q]); }
        printf(" aut=%lld zyk=%d", autCount, nt);
        for (int t = 0; t < nt; t++) printf(" %d.%d.%d", tri[t][0], tri[t][1], tri[t][2]);
        printf("\n"); fflush(stdout);
    }
    return 0;
}
