/* color2.c: Zerlegung von W (n Wörter der Länge k über [q]) in L Schichten, zwei Wörter derselben Schicht
   mit höchstens T gemeinsamen Koordinaten. Wie color.c, aber für große n:
   Gruppen = Wörter mit gleicher Projektion auf eine (T+1)-Menge; jede Gruppe muss bunt sein (Clique).
   Keine Kantenliste, nur Gruppen. Symmetriebrechung: die erste Gruppe der Größe L bekommt die Farben 0..L-1
   in Reihenfolge (jede Zerlegung färbt sie bunt; so wird jede ungeordnete Zerlegung genau einmal gezählt).
   Suche: Einheitspropagation (Knoten mit einer freien Farbe), Verzweigung am Knoten mit wenigsten Farben
   (Buckets). Am Ende Prüfung: jede Farbklasse hat n/L Wörter.
   Eingabe: n k q T L, dann n Wörter. Ausgabe: je Lösung n Farben. stderr: Lösungen, Verzweigungen, Gruppen. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, k, q, T, L, nsub, ngroups;
static unsigned char *W;
static int *vg;            /* vg[v*nsub + s] = Gruppe von v zur s-ten Teilmenge */
static int *gstart, *gmem; /* Gruppen in CSR */
static signed char *col; static unsigned short *fc; static int *opt;
static int *bn, *bp, bh[64];
static int *trail, ntrail = 0, ncolored = 0;
static long long nsol = 0, nbranch = 0, maxsol = 0;
static unsigned long long *keys; static int *ord;
static int cmp(const void *a, const void *b) { unsigned long long x = keys[*(int*)a], y = keys[*(int*)b]; return x < y ? -1 : x > y; }
static void brem(int v) { int o = opt[v]; if (bp[v] >= 0) bn[bp[v]] = bn[v]; else bh[o] = bn[v]; if (bn[v] >= 0) bp[bn[v]] = bp[v]; }
static void badd(int v) { int o = opt[v]; bp[v] = -1; bn[v] = bh[o]; if (bh[o] >= 0) bp[bh[o]] = v; bh[o] = v; }
static void assign(int v, int c) {
    brem(v); col[v] = c; ncolored++; trail[ntrail++] = v;
    for (int s = 0; s < nsub; s++) { int g = vg[(size_t)v * nsub + s];
        for (int e = gstart[g]; e < gstart[g + 1]; e++) { int u = gmem[e]; if (u == v) continue;
            if (fc[(size_t)u * L + c]++ == 0 && col[u] < 0) { brem(u); opt[u]--; badd(u); } } }
}
static void unassign(void) {
    int v = trail[--ntrail], c = col[v];
    for (int s = 0; s < nsub; s++) { int g = vg[(size_t)v * nsub + s];
        for (int e = gstart[g]; e < gstart[g + 1]; e++) { int u = gmem[e]; if (u == v) continue;
            if (--fc[(size_t)u * L + c] == 0 && col[u] < 0) { brem(u); opt[u]++; badd(u); } } }
    col[v] = -1; ncolored--;
    int o = 0; for (int d = 0; d < L; d++) if (!fc[(size_t)v * L + d]) o++;
    opt[v] = o; badd(v);
}
static int freecol(int v, int from) { for (int c = from; c < L; c++) if (!fc[(size_t)v * L + c]) return c; return -1; }
static int solve(void) {
    int mark = ntrail;
    while (1) {
        if (bh[0] >= 0) { while (ntrail > mark) unassign(); return 0; }
        if (bh[1] >= 0) { int v = bh[1]; assign(v, freecol(v, 0)); continue; }
        break;
    }
    int stop = 0;
    if (ncolored == n) {
        int *cnt = calloc(L, sizeof(int)); int ok = 1;
        for (int v = 0; v < n; v++) cnt[col[v]]++;
        for (int c = 0; c < L; c++) if (cnt[c] * L != n) ok = 0;
        free(cnt);
        if (ok) { nsol++; for (int v = 0; v < n; v++) printf(v ? " %d" : "%d", col[v]); printf("\n"); stop = maxsol && nsol >= maxsol; }
    } else {
        int v = -1; for (int o = 2; o <= L; o++) if (bh[o] >= 0) { v = bh[o]; break; }
        nbranch++;
        int cs[64], nc = 0; for (int c = 0; c < L; c++) if (!fc[(size_t)v * L + c]) cs[nc++] = c;
        for (int i = 0; i < nc && !stop; i++) { int m2 = ntrail; assign(v, cs[i]); stop = solve(); while (ntrail > m2) unassign(); }
    }
    while (ntrail > mark) unassign();
    return stop;
}
int main(int argc, char **argv) {
    if (argc > 1) maxsol = atoll(argv[1]);
    if (scanf("%d %d %d %d %d", &n, &k, &q, &T, &L) != 5) return 1;
    W = malloc((size_t)n * k);
    for (size_t i = 0; i < (size_t)n * k; i++) { int s; if (scanf("%d", &s) != 1) return 1; W[i] = s; }
    int s = T + 1, sub[16]; for (int i = 0; i < s; i++) sub[i] = i;
    nsub = 1; for (int i = 0; i < s; i++) nsub = nsub * (k - i) / (i + 1);
    vg = malloc(sizeof(int) * (size_t)n * nsub);
    keys = malloc(sizeof(unsigned long long) * n); ord = malloc(sizeof(int) * n);
    size_t gcap = 1024; gstart = malloc(sizeof(int) * (gcap + 1)); gmem = malloc(sizeof(int) * (size_t)n * nsub);
    ngroups = 0; size_t nm = 0; gstart[0] = 0; int bad = 0, first_full = -1;
    for (int si = 0; ; si++) {
        for (int v = 0; v < n; v++) { unsigned long long key = 0; for (int i = 0; i < s; i++) key = key * q + W[(size_t)v * k + sub[i]]; keys[v] = key; ord[v] = v; }
        qsort(ord, n, sizeof(int), cmp);
        for (int a = 0; a < n; ) {
            int b = a; while (b < n && keys[ord[b]] == keys[ord[a]]) b++;
            if (b - a > L) bad = 1;
            if ((size_t)ngroups + 1 >= gcap) { gcap *= 2; gstart = realloc(gstart, sizeof(int) * (gcap + 1)); }
            for (int i = a; i < b; i++) { gmem[nm++] = ord[i]; vg[(size_t)ord[i] * nsub + si] = ngroups; }
            if (b - a == L && first_full < 0) first_full = ngroups;
            gstart[++ngroups] = nm; a = b;
        }
        int i = s - 1; while (i >= 0 && sub[i] == k - s + i) i--;
        if (i < 0) break;
        sub[i]++; for (int j = i + 1; j < s; j++) sub[j] = sub[j - 1] + 1;
    }
    col = malloc(n); memset(col, -1, n); fc = calloc((size_t)n * L, sizeof(unsigned short));
    opt = malloc(sizeof(int) * n); bn = malloc(sizeof(int) * n); bp = malloc(sizeof(int) * n); trail = malloc(sizeof(int) * n);
    for (int o = 0; o < 64; o++) bh[o] = -1;
    for (int v = 0; v < n; v++) { opt[v] = L; badd(v); }
    if (!bad && n % L == 0 && first_full >= 0) {
        int g = first_full;
        for (int e = gstart[g], c = 0; e < gstart[g + 1]; e++, c++) assign(gmem[e], c);
        solve();
    }
    fprintf(stderr, "color2: n=%d L=%d T=%d Gruppen=%d%s Lösungen=%lld Verzweigungen=%lld\n", n, L, T, ngroups, bad ? " (Gruppe > L)" : "", nsol, nbranch);
    return 0;
}
