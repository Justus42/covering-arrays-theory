/* Nachtrag IDEEN-FERN (08.12.2026): vollstaendige Suche nach S in G mit |S| = q, 1 in S, S b S = G fuer alle b.
 * (S -> g S h erhaelt die Eigenschaft, also ohne Einschraenkung 1 in S.)
 * Tiefensuche in aufsteigender Elementfolge. Schnitt: fuer jedes b ist |S b S| <= |P b P| + q^2 - |P|^2 fuer die Teilmenge P.
 * Eingabe (stdin): m q limit, dann die Multiplikationstafel (m x m, Element 0 = Eins). limit = Loesungen, nach denen abgebrochen wird (0 = alle zaehlen).
 * Ausgabe: Zahl der Loesungen, Knoten, erste Loesung.
 * Bau: gcc -O2 -o gruppen_exakt gruppen_exakt.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MM 160
static int m, q;
static unsigned char T[MM][MM];
static unsigned short cnt[MM][MM]; /* cnt[b][g] = Darstellungen von g in P b P */
static int cov[MM], P[MM], first[MM];
static long long nodes, sols, limit;
static unsigned int stamp[MM], tok;

static void add(int x, int j, int sign) { /* x zu P (Groesse j vor dem Hinzufuegen) oder wieder weg */
    for (int b = 0; b < m; b++) {
        int xb = T[x][b];
        unsigned short *c = cnt[b];
        for (int i = 0; i < j; i++) {
            int g1 = T[xb][P[i]], g2 = T[T[P[i]][b]][x];
            if (sign > 0) { if (c[g1]++ == 0) cov[b]++; if (c[g2]++ == 0) cov[b]++; }
            else { if (--c[g1] == 0) cov[b]--; if (--c[g2] == 0) cov[b]--; }
        }
        int g = T[xb][x];
        if (sign > 0) { if (c[g]++ == 0) cov[b]++; } else { if (--c[g] == 0) cov[b]--; }
    }
}

static void dfs(int j, int start) {
    nodes++;
    int rest = q * q - j * j;
    for (int b = 0; b < m; b++) if (cov[b] + rest < m) return;
    if (j == q - 1) { /* letzte Stufe: je Kandidat x und je b nur zaehlen, Abbruch beim ersten b mit Luecke */
        for (int x = start; x < m; x++) {
            int ok = 1;
            nodes++;
            for (int b = 0; b < m && ok; b++) {
                int need = m - cov[b], c = 0, xb = T[x][b];
                if (!need) continue;
                unsigned short *cb = cnt[b];
                tok++;
                for (int i = 0; i < j; i++) {
                    int g1 = T[xb][P[i]], g2 = T[T[P[i]][b]][x];
                    if (!cb[g1] && stamp[g1] != tok) { stamp[g1] = tok; c++; }
                    if (!cb[g2] && stamp[g2] != tok) { stamp[g2] = tok; c++; }
                }
                int g = T[xb][x];
                if (!cb[g] && stamp[g] != tok) c++;
                if (c < need) ok = 0;
            }
            if (ok) { P[j] = x; if (sols++ == 0) memcpy(first, P, sizeof(int) * q); if (limit && sols >= limit) return; }
        }
        return;
    }
    for (int x = start; x <= m - (q - j); x++) {
        add(x, j, 1); P[j] = x;
        dfs(j + 1, x + 1);
        add(x, j, -1);
        if (limit && sols >= limit) return;
    }
}

int main(void) {
    if (scanf("%d %d %lld", &m, &q, &limit) != 3 || m > MM) return 2;
    for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) { int v; if (scanf("%d", &v) != 1) return 2; T[i][j] = (unsigned char)v; }
    add(0, 0, 1); P[0] = 0;
    dfs(1, 1);
    printf("Loesungen=%lld%s Knoten=%lld", sols, (limit && sols >= limit) ? " (Abbruch nach Limit)" : " (vollstaendig)", nodes);
    if (sols) { printf(" erste="); for (int i = 0; i < q; i++) printf("%d%s", first[i], i + 1 < q ? "," : ""); }
    printf("\n");
    return 0;
}
