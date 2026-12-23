/* arcs.c -- vollstaendige Aufzaehlung von q-Boegen der Form B_P(d).
 *
 * Gegeben eine projektive Ebene der Ordnung q (Datei: "n k", dann n Geraden mit je
 * k = q+1 Punktnummern), ein Punkt V und zwei Geraden A, B durch V.  Die uebrigen
 * q-1 Geraden durch V heissen Erzeuger.  Gesucht sind alle Mengen aus genau einem
 * Punkt (ungleich V) auf jedem Erzeuger, von denen keine drei kollinear sind.  Mit V
 * zusammen ist das genau ein q-Bogen durch V mit den Tangenten A, B in V (jede
 * Gerade durch V traegt ausser V hoechstens einen Bogenpunkt).
 *
 * Aufruf:  arcs EBENE V A B  < AUFGABEN
 *   AUFGABEN: je Zeile "m p1 ... pm": feste sichtbare Punkte auf verschiedenen
 *   Erzeugern.  Ausgegeben werden alle Boegen durch V und diese Punkte, je Zeile
 *   "A <aufgabe> <Punkt auf Erzeuger 0> ... <Punkt auf Erzeuger q-2>", am Ende je
 *   Aufgabe "N <aufgabe> <anzahl> <knoten>".
 * Nur C-Standardbibliothek, deterministisch.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXQ 32
static int n, k, q, ng;
static int **pts;          /* pts[L][i]: Punkte der Geraden L (nach Dualisierung) */
static int *nthr;          /* Zahl der Geraden durch einen Punkt (Pruefung) */
static int16_t *lineof;    /* lineof[p*n+r] */
static int V, A, B;
static int gen[MAXQ];      /* Erzeuger (Geradennummern) */
static int *genof, *posof; /* genof[p] Erzeugerindex oder -1, posof[p] Position */
static int gpt[MAXQ][MAXQ];/* gpt[g][i] = Punkt i auf Erzeuger g */
static int8_t *meet;       /* meet[L*ng+g] = Position von L geschnitten g */
static int *thrV;          /* thrV[L] = 1 falls V auf L */

static unsigned long long nodes, found;
static long taskid;

static void die(const char *m) { fprintf(stderr, "FEHLER: %s\n", m); exit(2); }

static int chosen[MAXQ], nch;
static int assign[MAXQ];

static void emit(void) {
    printf("A %ld", taskid);
    for (int g = 0; g < ng; g++) printf(" %d", assign[g]);
    printf("\n");
    found++;
}

static int rem[MAXQ];        /* noch freie Erzeuger, Plaetze 0..left-1 */

static void dfs(uint32_t *dom, int left) {
    nodes++;
    if (left == 0) { emit(); return; }
    int bi = 0, bc = 99;
    for (int r = 0; r < left; r++) {
        int c = __builtin_popcount(dom[rem[r]]);
        if (c < bc) { bc = c; bi = r; if (c <= 1) break; }
    }
    if (bc == 0) return;
    int best = rem[bi];
    rem[bi] = rem[left - 1]; rem[left - 1] = best;   /* best ans Ende, Rest 0..left-2 */
    uint32_t m = dom[best];
    while (m) {
        int i = __builtin_ctz(m); m &= m - 1;
        int p = gpt[best][i];
        uint32_t nd[MAXQ];
        memcpy(nd, dom, sizeof(uint32_t) * ng);
        int ok = 1;
        const int16_t *lp = lineof + (long)p * n;
        for (int c = 0; c < nch && ok; c++) {
            const int8_t *mm = meet + (long)lp[chosen[c]] * ng;
            for (int r = 0; r < left - 1; r++) {
                int h = rem[r];
                nd[h] &= ~(1u << mm[h]);
                if (!nd[h]) { ok = 0; break; }
            }
        }
        if (!ok) { nodes++; continue; }
        assign[best] = p; chosen[nch++] = p;
        dfs(nd, left - 1);
        nch--; assign[best] = -1;
    }
    rem[left - 1] = rem[bi]; rem[bi] = best;           /* Reihenfolge wiederherstellen */
}

int main(int argc, char **argv) {
    if (argc != 5) die("Aufruf: arcs EBENE V A B < AUFGABEN");
    FILE *f = fopen(argv[1], "r");
    if (!f) die("Ebene nicht lesbar");
    if (fscanf(f, "%d %d", &n, &k) != 2) die("Kopf");
    q = k - 1; ng = q - 1;
    if (q > MAXQ || q < 3) die("q");
    int **raw = malloc(sizeof(int *) * n);
    for (int L = 0; L < n; L++) {
        raw[L] = malloc(sizeof(int) * k);
        for (int i = 0; i < k; i++) if (fscanf(f, "%d", &raw[L][i]) != 1) die("Datei");
    }
    fclose(f);
    pts = raw;
    nthr = calloc(n, sizeof(int));
    /* Geraden-durch-Punkte-Tabelle und Axiomtest (jedes Punktpaar genau einmal) */
    lineof = malloc(sizeof(int16_t) * (long)n * n);
    for (long i = 0; i < (long)n * n; i++) lineof[i] = -1;
    for (int L = 0; L < n; L++) for (int i = 0; i < k; i++) {
        int p = pts[L][i]; nthr[p]++;
        for (int j = 0; j < k; j++) if (j != i) {
            int r = pts[L][j];
            if (lineof[(long)p * n + r] != -1) die("Punktpaar auf zwei Geraden");
            lineof[(long)p * n + r] = (int16_t)L;
        }
    }
    for (int p = 0; p < n; p++) {
        if (nthr[p] != k) die("Punktgrad");
        for (int r = 0; r < n; r++) if (r != p && lineof[(long)p * n + r] < 0) die("Punktpaar ohne Gerade");
    }
    V = atoi(argv[2]); A = atoi(argv[3]); B = atoi(argv[4]);
    thrV = calloc(n, sizeof(int));
    for (int L = 0; L < n; L++) for (int i = 0; i < k; i++) if (pts[L][i] == V) thrV[L] = 1;
    if (!thrV[A] || !thrV[B] || A == B) die("A, B nicht durch V");
    genof = malloc(sizeof(int) * n); posof = malloc(sizeof(int) * n);
    for (int p = 0; p < n; p++) genof[p] = posof[p] = -1;
    int c = 0;
    for (int L = 0; L < n; L++) if (thrV[L] && L != A && L != B) gen[c++] = L;
    if (c != ng) die("Erzeugerzahl");
    for (int g = 0; g < ng; g++) {
        int i2 = 0;
        for (int i = 0; i < k; i++) {
            int p = pts[gen[g]][i];
            if (p == V) continue;
            genof[p] = g; posof[p] = i2; gpt[g][i2] = p; i2++;
        }
        if (i2 != q) die("Erzeugerpunkte");
    }
    meet = malloc((long)n * ng);
    for (int L = 0; L < n; L++) {
        for (int g = 0; g < ng; g++) meet[(long)L * ng + g] = -1;
        if (thrV[L]) continue;
        for (int i = 0; i < k; i++) {
            int p = pts[L][i];
            if (genof[p] >= 0) {
                if (meet[(long)L * ng + genof[p]] != -1) die("meet");
                meet[(long)L * ng + genof[p]] = (int8_t)posof[p];
            }
        }
        for (int g = 0; g < ng; g++) if (meet[(long)L * ng + g] < 0) die("meet fehlt");
    }
    int m;
    taskid = 0;
    while (scanf("%d", &m) == 1) {
        int fx[MAXQ];
        for (int i = 0; i < m; i++) if (scanf("%d", &fx[i]) != 1) die("Aufgabe");
        for (int g = 0; g < ng; g++) assign[g] = -1;
        uint32_t dom[MAXQ];
        for (int g = 0; g < ng; g++) dom[g] = (q == 32) ? 0xffffffffu : ((1u << q) - 1);
        nch = 0; nodes = 0; found = 0;
        int ok = 1;
        for (int i = 0; i < m; i++) {
            int p = fx[i], g = genof[p];
            if (g < 0 || assign[g] >= 0 || !(dom[g] & (1u << posof[p]))) { ok = 0; break; }
            for (int cc = 0; cc < nch; cc++) {
                int L = lineof[(long)p * n + chosen[cc]];
                for (int h = 0; h < ng; h++) if (assign[h] < 0 && h != g)
                    dom[h] &= ~(1u << meet[(long)L * ng + h]);
            }
            dom[g] = 1u << posof[p];
            assign[g] = p; chosen[nch++] = p;
        }
        if (ok) {
            for (int g = 0; g < ng; g++) if (assign[g] < 0 && !dom[g]) ok = 0;
        }
        if (ok) {
            int r = 0;
            for (int g = 0; g < ng; g++) if (assign[g] < 0) rem[r++] = g;
            dfs(dom, ng - nch);
        }
        printf("N %ld %llu %llu%s\n", taskid, found, nodes, ok ? "" : " ungueltig");
        fflush(stdout);
        taskid++;
    }
    return 0;
}
