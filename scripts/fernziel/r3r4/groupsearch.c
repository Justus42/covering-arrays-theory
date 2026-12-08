/* R3R4-RECHNUNG A2: vollstaendige Suche nach Gruppenfaerbungen im Wortmodell.
 *
 * Eingabe (stdin): Datei aus export_groups.g (alle Gruppen |G| <= 60, Untergruppen mit Index 6..43).
 * Fuer q = 3..7, jede Gruppe G, jede Untergruppe H (Klasse mit allen Konjugierten, H = 1 eingeschlossen,
 * falls |G| im Bereich) mit Index M in [Tq+1, q^2-q+1] (Tq = Summenfaser-Wert) und jede Menge
 * S = {1} u {g_1..g_{q-1}} (g_i paarweise verschieden, ungeordnet) wird geprueft:
 *     H' S b S = G  fuer jede Konjugierte H' von H und jedes b in G.
 * (Aequivalent zu H a S b S = G fuer alle a, b; Begruendung im Bericht.)
 * Ausgabe: jede gefundene (G, H, S) und je (q, |G|, |H|) die Zahl geprufter Mengen.
 * Bitmasken: |G| <= 64.
 * Aufruf: groupsearch QMIN QMAX < groups60.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
static int n, gid, abel, mult[64][64];
static char name[256];
static int nconj; static u64 conjH[64]; static int conjlist[64][64], conjsz;
static int q, Mtarget;
static int S[8];
static long long tested, found;
static u64 full;

/* left mult by bitmask set X: X*g */
static u64 setmul_r(u64 X, int g) { u64 r = 0; while (X) { int x = __builtin_ctzll(X); X &= X - 1; r |= 1ULL << mult[x][g]; } return r; }
static u64 setmul_l(int g, u64 X) { u64 r = 0; while (X) { int x = __builtin_ctzll(X); X &= X - 1; r |= 1ULL << mult[g][x]; } return r; }

static int check(void) {
    /* S set as bitmask */
    u64 Sm = 0; for (int i = 0; i < q; i++) Sm |= 1ULL << S[i];
    for (int b = 0; b < n; b++) {
        u64 SbS = 0;
        for (int i = 0; i < q; i++) { int sb = mult[S[i]][b]; SbS |= setmul_l(sb, Sm); }
        for (int c = 0; c < nconj; c++) {
            u64 R = 0;
            /* H' * SbS */
            for (int j = 0; j < conjsz; j++) R |= setmul_l(conjlist[c][j], SbS);
            if (R != full) return 0;
        }
    }
    return 1;
}

static int Tq[9] = {0, 0, 3, 5, 9, 13, 19, 21, 0}; /* zyklische Summenfaser, q = 6 eigene Rechnung */
static int qmin = 3, qmax = 7;

/* quick necessary filter for b = 1 and H' = first conjugate: H S S = G */
static void rec(int pos, int start, u64 SS) {
    if (pos == q) {
        tested++;
        u64 R = 0; for (int j = 0; j < conjsz; j++) R |= setmul_l(conjlist[0][j], SS);
        if (R != full) return;
        if (check()) {
            found++;
            printf("FOUND q=%d G=SmallGroup(%d,%d) [%s] abelian=%d |H|=%d M=%d S=", q, n, gid, name, abel, conjsz, Mtarget);
            for (int i = 0; i < q; i++) printf("%d%s", S[i], i + 1 < q ? "," : "");
            printf(" H=");
            for (int j = 0; j < conjsz; j++) printf("%d%s", conjlist[0][j], j + 1 < conjsz ? "," : "");
            printf("\n");
            fflush(stdout);
        }
        return;
    }
    /* pruning: |H||SS| bound. remaining r elements add at most r*(2*pos+r) - ... products */
    int r = q - pos;
    int cur = __builtin_popcountll(SS);
    if ((long)conjsz * (cur + r * (2 * pos + r)) < n) return;
    for (int g = start; g < n; g++) {
        S[pos] = g;
        u64 add = 1ULL << mult[g][g];
        for (int i = 0; i < pos; i++) add |= (1ULL << mult[g][S[i]]) | (1ULL << mult[S[i]][g]);
        rec(pos + 1, g + 1, SS | add);
    }
}

static void run_for_H(void) {
    for (q = qmin; q <= qmax; q++) {
        int cap = q * q - q + 1;
        if (Mtarget <= Tq[q] || Mtarget > cap) continue;
        long long t0 = tested, f0 = found;
        S[0] = 0;
        rec(1, 1, 1ULL);
        printf("DONE q=%d G=SmallGroup(%d,%d) |H|=%d M=%d tested=%lld found=%lld\n", q, n, gid, conjsz, Mtarget, tested - t0, found - f0);
    }
}

int main(int argc, char **argv) {
    if (argc > 2) { qmin = atoi(argv[1]); qmax = atoi(argv[2]); }
    if (argc > 3) { int off = atoi(argv[3]); for (int i = 0; i < 9; i++) Tq[i] -= off; } /* Kontrolle: Schwelle senken */
    char line[100000];
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] != 'G') continue;
        int ncls; char ab[16];
        sscanf(line, "G %d %d %15s %d %255[^\n]", &n, &gid, ab, &ncls, name);
        abel = (ab[0] == 't');
        full = (n == 64) ? ~0ULL : ((1ULL << n) - 1);
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (scanf("%d", &mult[i][j]) != 1) return 1;
        /* H = 1 */
        nconj = 1; conjsz = 1; conjlist[0][0] = 0; Mtarget = n;
        if (n >= 6 && n <= 43) run_for_H();
        for (int c = 0; c < ncls; c++) {
            int hs, cs;
            if (scanf(" C %d %d", &hs, &cs) != 2) return 2;
            nconj = cs; conjsz = hs;
            for (int a = 0; a < cs; a++) for (int j = 0; j < hs; j++) if (scanf("%d", &conjlist[a][j]) != 1) return 3;
            Mtarget = n / hs;
            if (hs > 1) run_for_H();
        }
    }
    fprintf(stderr, "total tested=%lld found=%lld\n", tested, found);
    return 0;
}
