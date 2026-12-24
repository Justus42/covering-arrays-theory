/* fahne.c -- Parabeln, Parabelnetze und Boegen der Form in einer projektiven Ebene (STAERKE5-R-PN).
 *
 * Aufruf:
 *   fahne <ebene> parab <V> <b>      eine Fahne (V,b)
 *   fahne <ebene> parab alle         alle Fahnen, Ausgabe zusammengefasst
 *   fahne <ebene> lage <V> <a> <b>   eine Lage (V,{a,b})
 *   fahne <ebene> lage alle          alle Lagen, Ausgabe zusammengefasst
 *   fahne <ebene> datei <V> <b> <d>  wie parab, aber die Parabeln stehen in Datei d (je q Punkte),
 *                                    jede wird an der Geradenliste als Parabel der Fahne geprueft
 * <ebene>: Geradenliste wie von ebenen.py geschrieben ("n q", dann n Zeilen mit q+1 Punkten).
 *
 * Modus parab (Fahne (V,b)): zaehlt alle Parabeln (q Punkte ausserhalb von b, je einer auf jeder
 * Senkrechten = Gerade durch V ausser b, keine drei kollinear), bestimmt in jedem Punkt die Tangente,
 *   m(P,P')  = Zahl gemeinsamer Punkte ausserhalb von b,
 *   ct(P,P') = Zahl gemeinsamer Tangenten (Geraden nicht durch V),
 *   T(u,z)   = Zahl der Parabeln, die z in u beruehren,
 *   Beruehrpaare (gemeinsamer Punkt u mit gemeinsamer Tangente in u) und davon die mit m >= 2,
 * zaehlt alle Parabelnetze (q^2 Parabeln, jedes Punktpaar auf verschiedenen Senkrechten genau einmal;
 * exakte Ueberdeckung, Algorithmus X mit Tanzenden Verweisen), prueft in jedem Netz "ct = m" fuer alle
 * Paare (Satz D) und fuer Paare punktfremder Netze die Summen von m, C(m,2), ct, C(ct,2), (C), (TT),
 * die Paritaet m = ct mod 2 und die Zahl der Beruehrtripel.
 *
 * Modus lage (Lage (V,{a,b})): zaehlt alle Boegen der Form (q-1 Punkte, je einer auf jeder sichtbaren
 * Geraden = Gerade durch V ausser a,b, keine drei kollinear), je Bogen die Ergaenzungspunkte auf a und b,
 * zaehlt alle Schichten (q^2 Boegen, jedes sichtbare Punktpaar auf verschiedenen sichtbaren Geraden
 * genau einmal; exakte Ueberdeckung) und prueft jede Schicht auf Regularitaet:
 *   a-regulaer: jeder Bogen hat einen Ergaenzungspunkt auf a, Boegen mit gleichem Punkt punktfremd.
 *
 * Nur Standardbibliothek.  Kontrollen: Ebenenaxiome beim Einlesen; jede gefundene Parabel/jeder Bogen
 * wird direkt an der Geradenliste nachgeprueft; jedes Netz/jede Schicht wird als Ueberdeckung nachgeprueft.
 * Jede Fehlermeldung zaehlt in "Fehler".
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n, q, k;               /* Punkte = Geraden = n, k = q+1 */
static int *L;                    /* L[l*k + j] Punkte der Geraden l */
static int *PL;                   /* PL[p*k + j] Geraden durch p */
static int *J;                    /* J[a*n+b] Gerade durch a,b */
static long fehler = 0;

static void lies(const char *pfad) {
    FILE *f = fopen(pfad, "r");
    if (!f) { perror(pfad); exit(1); }
    if (fscanf(f, "%d %d", &n, &q) != 2) exit(1);
    k = q + 1;
    L = malloc(sizeof(int) * n * k);
    PL = malloc(sizeof(int) * n * k);
    J = malloc(sizeof(int) * (size_t)n * n);
    int *cnt = calloc(n, sizeof(int));
    for (int l = 0; l < n; l++)
        for (int j = 0; j < k; j++) {
            if (fscanf(f, "%d", &L[l * k + j]) != 1) exit(1);
            int p = L[l * k + j];
            if (cnt[p] >= k) { fprintf(stderr, "Punkt zu oft\n"); exit(1); }
            PL[p * k + cnt[p]++] = l;
        }
    fclose(f);
    for (size_t i = 0; i < (size_t)n * n; i++) J[i] = -1;
    for (int l = 0; l < n; l++)
        for (int a = 0; a < k; a++)
            for (int b = 0; b < k; b++) if (a != b) {
                int x = L[l * k + a], y = L[l * k + b];
                if (J[(size_t)x * n + y] != -1) { fprintf(stderr, "Axiom verletzt\n"); exit(1); }
                J[(size_t)x * n + y] = l;
            }
    for (int x = 0; x < n; x++) for (int y = 0; y < n; y++)
        if (x != y && J[(size_t)x * n + y] < 0) { fprintf(stderr, "Axiom verletzt\n"); exit(1); }
    free(cnt);
}

static int auf(int p, int l) { for (int j = 0; j < k; j++) if (L[l * k + j] == p) return 1; return 0; }

/* ---------------------------------------------------------------- Algorithmus X (DLX) */
typedef struct { int *Lf, *Rt, *U, *D, *C, *S, *row; int ncol, nnode, cap; } DLX;
static void dlx_init(DLX *d, int ncol, int cap) {
    d->ncol = ncol; d->cap = ncol + 1 + cap;
    d->Lf = malloc(sizeof(int) * d->cap); d->Rt = malloc(sizeof(int) * d->cap);
    d->U = malloc(sizeof(int) * d->cap); d->D = malloc(sizeof(int) * d->cap);
    d->C = malloc(sizeof(int) * d->cap); d->S = calloc(ncol + 1, sizeof(int));
    d->row = malloc(sizeof(int) * d->cap);
    for (int i = 0; i <= ncol; i++) { d->Lf[i] = i - 1; d->Rt[i] = i + 1; d->U[i] = d->D[i] = i; d->C[i] = i; }
    d->Lf[0] = ncol; d->Rt[ncol] = 0; d->nnode = ncol + 1;
}
static void dlx_row(DLX *d, int r, const int *cols, int m) {
    int first = -1;
    for (int i = 0; i < m; i++) {
        int c = cols[i] + 1, x = d->nnode++;
        d->C[x] = c; d->row[x] = r; d->S[c]++;
        d->U[x] = d->U[c]; d->D[x] = c; d->D[d->U[c]] = x; d->U[c] = x;
        if (first < 0) { first = x; d->Lf[x] = d->Rt[x] = x; }
        else { d->Lf[x] = d->Lf[first]; d->Rt[x] = first; d->Rt[d->Lf[first]] = x; d->Lf[first] = x; }
    }
}
static void cover(DLX *d, int c) {
    d->Rt[d->Lf[c]] = d->Rt[c]; d->Lf[d->Rt[c]] = d->Lf[c];
    for (int i = d->D[c]; i != c; i = d->D[i])
        for (int j = d->Rt[i]; j != i; j = d->Rt[j]) { d->D[d->U[j]] = d->D[j]; d->U[d->D[j]] = d->U[j]; d->S[d->C[j]]--; }
}
static void uncover(DLX *d, int c) {
    for (int i = d->U[c]; i != c; i = d->U[i])
        for (int j = d->Lf[i]; j != i; j = d->Lf[j]) { d->S[d->C[j]]++; d->D[d->U[j]] = j; d->U[d->D[j]] = j; }
    d->Rt[d->Lf[c]] = c; d->Lf[d->Rt[c]] = c;
}
static int *sol_rows;
static long n_sol; static int **sols; static int sol_cap, sol_len;
static void dlx_search(DLX *d, int depth) {
    if (d->Rt[0] == 0) {
        if (n_sol < sol_cap) { sols[n_sol] = malloc(sizeof(int) * depth); memcpy(sols[n_sol], sol_rows, sizeof(int) * depth); }
        sol_len = depth; n_sol++; return;
    }
    int c = d->Rt[0], best = d->S[c];
    for (int j = d->Rt[c]; j != 0; j = d->Rt[j]) if (d->S[j] < best) { best = d->S[j]; c = j; }
    if (best == 0) return;
    cover(d, c);
    for (int r = d->D[c]; r != c; r = d->D[r]) {
        sol_rows[depth] = d->row[r];
        for (int j = d->Rt[r]; j != r; j = d->Rt[j]) cover(d, d->C[j]);
        dlx_search(d, depth + 1);
        for (int j = d->Lf[r]; j != r; j = d->Lf[j]) uncover(d, d->C[j]);
    }
    uncover(d, c);
}
static void dlx_free(DLX *d) { free(d->Lf); free(d->Rt); free(d->U); free(d->D); free(d->C); free(d->S); free(d->row); }

/* ---------------------------------------------------------------- Tiefensuche: Punktmengen mit je einem
   Punkt auf jeder der s Geraden durch V (Liste lin), keine drei kollinear (V eingeschlossen). */
static int s_lin, *lin_pts;       /* lin_pts[i*q + j]: Punkte der i-ten Geraden ausser V */
static int *blk;                  /* blk[p] > 0: p liegt auf einer Sekante */
static int *cur, *used;
static int **res; static long nres, capres;
static void speichere(void) {
    if (nres == capres) { capres = capres ? 2 * capres : 1024; res = realloc(res, sizeof(int *) * capres); }
    res[nres] = malloc(sizeof(int) * s_lin); memcpy(res[nres], cur, sizeof(int) * s_lin); nres++;
}
static void setze(int i, int x, int d) {
    for (int j = 0; j < s_lin; j++) if (used[j] && j != i) {
        int l = J[(size_t)x * n + cur[j]];
        for (int t = 0; t < k; t++) blk[L[l * k + t]] += d;
    }
}
static void dfs(int depth) {
    if (depth == s_lin) { speichere(); return; }
    int bi = -1, bc = 1 << 30;
    for (int i = 0; i < s_lin; i++) if (!used[i]) {
        int c = 0;
        for (int j = 0; j < q; j++) if (!blk[lin_pts[i * q + j]]) c++;
        if (c < bc) { bc = c; bi = i; }
        if (c == 0) return;
    }
    used[bi] = 1;
    for (int j = 0; j < q; j++) {
        int x = lin_pts[bi * q + j];
        if (blk[x]) continue;
        cur[bi] = x; setze(bi, x, +1); dfs(depth + 1); setze(bi, x, -1);
    }
    used[bi] = 0;
}
static void zaehle(int V, const int *lines, int s) {
    s_lin = s;
    for (int i = 0; i < s; i++) { int c = 0; for (int j = 0; j < k; j++) { int p = L[lines[i] * k + j]; if (p != V) lin_pts[i * q + c++] = p; } }
    memset(blk, 0, sizeof(int) * n); memset(used, 0, sizeof(int) * s);
    for (long i = 0; i < nres; i++) free(res[i]);
    nres = 0; dfs(0);
}
/* direkte Nachpruefung: keine drei kollinear (mit V) */
static void pruefe_bogen(int V, const int *P, int s) {
    for (int a = 0; a < s; a++) for (int b = a + 1; b < s; b++) {
        int l = J[(size_t)P[a] * n + P[b]];
        if (auf(V, l)) { fehler++; }
        for (int c = b + 1; c < s; c++) if (auf(P[c], l)) fehler++;
    }
}

/* ---------------------------------------------------------------- Modus parab */
typedef struct {
    long P, pairs_m[8], pU3, touch, touchbad, maxT, nets, netD_bad, netD_pairs;
    long cross_pairs, cross_C, cross_TT, cross_par, cross_touch, sum_m, sum_m2, sum_ct, sum_ct2, maxm_cross, maxct_cross;
} PStat;

static int lines_by_V(int V, int excl1, int excl2, int *out) {
    int s = 0;
    for (int j = 0; j < k; j++) { int l = PL[V * k + j]; if (l != excl1 && l != excl2) out[s++] = l; }
    return s;
}

static const char *vorgabe = NULL;   /* Datei mit vorgegebenen Parabeln statt Aufzaehlung */
static void lies_vorgabe(int V, const int *lines) {
    FILE *f = fopen(vorgabe, "r");
    if (!f) { perror(vorgabe); exit(1); }
    s_lin = q;
    for (int i = 0; i < q; i++) { int c = 0; for (int j = 0; j < k; j++) { int p = L[lines[i] * k + j]; if (p != V) lin_pts[i * q + c++] = p; } }
    for (long i = 0; i < nres; i++) free(res[i]);
    nres = 0;
    int x;
    while (fscanf(f, "%d", &x) == 1) {
        cur[0] = x;
        for (int j = 1; j < q; j++) if (fscanf(f, "%d", &cur[j]) != 1) exit(1);
        int tmp[64];
        for (int i = 0; i < q; i++) { tmp[i] = -1; for (int j = 0; j < q; j++) if (auf(cur[j], lines[i])) tmp[i] = cur[j]; if (tmp[i] < 0) fehler++; }
        memcpy(cur, tmp, sizeof(int) * q);
        speichere();
    }
    fclose(f);
}
static void parab(int V, int b, PStat *st, int verbose, int netcap) {
    int lines[64]; int s = lines_by_V(V, b, -1, lines);
    if (s != q) { fehler++; return; }
    if (vorgabe) lies_vorgabe(V, lines); else zaehle(V, lines, s);
    long P = nres; st->P = P;
    for (long i = 0; i < P; i++) pruefe_bogen(V, res[i], q);
    /* Omega-Index: Punkt auf Senkrechte i an Stelle j -> i*q+j */
    int *om = malloc(sizeof(int) * n); for (int p = 0; p < n; p++) om[p] = -1;
    for (int i = 0; i < q; i++) for (int j = 0; j < q; j++) om[lin_pts[i * q + j]] = i * q + j;
    /* Tangenten */
    int *tg = malloc(sizeof(int) * P * q);
    int *mark = calloc(n, sizeof(int)); int stamp = 0;
    for (long r = 0; r < P; r++) for (int i = 0; i < q; i++) {
        int u = res[r][i]; stamp++;
        for (int j = 0; j < q; j++) if (j != i) mark[J[(size_t)u * n + res[r][j]]] = stamp;
        int t = -1, c = 0;
        for (int j = 0; j < k; j++) { int l = PL[u * k + j]; if (l == lines[i]) continue; if (mark[l] != stamp) { t = l; c++; } }
        if (c != 1) fehler++;
        tg[r * q + i] = t;
    }
    /* Paare: m */
    int W = (q * q + 63) / 64;
    uint64_t *bs = calloc((size_t)P * W, 8);
    for (long r = 0; r < P; r++) for (int i = 0; i < q; i++) { int o = om[res[r][i]]; bs[r * W + o / 64] |= 1ULL << (o % 64); }
    memset(st->pairs_m, 0, sizeof st->pairs_m); st->pU3 = 0;
    for (long r = 0; r < P; r++) for (long r2 = r + 1; r2 < P; r2++) {
        int m = 0; for (int w = 0; w < W; w++) m += __builtin_popcountll(bs[r * W + w] & bs[r2 * W + w]);
        st->pairs_m[m < 7 ? m : 7]++; if (m >= 3) st->pU3++;
    }
    /* T(u,z), Beruehrpaare */
    long *Tc = calloc((size_t)n * n, sizeof(long));
    st->maxT = 0;
    for (long r = 0; r < P; r++) for (int i = 0; i < q; i++) { long key = (long)res[r][i] * n + tg[r * q + i]; Tc[key]++; if (Tc[key] > st->maxT) st->maxT = Tc[key]; }
    st->touch = st->touchbad = 0;
    /* Beruehrpaare: je Paar mit gemeinsamem Punkt pruefen */
    for (long r = 0; r < P; r++) for (long r2 = r + 1; r2 < P; r2++) {
        int m = 0; for (int w = 0; w < W; w++) m += __builtin_popcountll(bs[r * W + w] & bs[r2 * W + w]);
        if (!m) continue;
        int th = 0; for (int i = 0; i < q; i++) if (res[r][i] == res[r2][i] && tg[r * q + i] == tg[r2 * q + i]) th++;
        if (th) { st->touch++; if (m >= 2) st->touchbad++; }
    }
    /* Netze */
    int ncol = q * q * q * (q - 1) / 2;
    int *pid = malloc(sizeof(int) * q * q * q * q); /* Paarindex fuer (o1,o2) */
    int c = 0;
    for (int o1 = 0; o1 < q * q; o1++) for (int o2 = 0; o2 < q * q; o2++) {
        pid[o1 * q * q + o2] = -1;
        if (o1 / q != o2 / q && o1 < o2) pid[o1 * q * q + o2] = c++;
    }
    if (c != ncol) fehler++;
    for (int o1 = 0; o1 < q * q; o1++) for (int o2 = 0; o2 < o1; o2++) pid[o1 * q * q + o2] = pid[o2 * q * q + o1];
    DLX d; dlx_init(&d, ncol, (int)(P * q * (q - 1) / 2) + 1);
    int *cols = malloc(sizeof(int) * q * q);
    for (long r = 0; r < P; r++) {
        int m = 0;
        for (int i = 0; i < q; i++) for (int j = i + 1; j < q; j++) cols[m++] = pid[om[res[r][i]] * q * q + om[res[r][j]]];
        dlx_row(&d, (int)r, cols, m);
    }
    sol_rows = malloc(sizeof(int) * (q * q + 1)); n_sol = 0; sol_cap = netcap; sols = malloc(sizeof(int *) * (netcap + 1));
    dlx_search(&d, 0);
    st->nets = n_sol;
    long ns = n_sol < sol_cap ? n_sol : sol_cap;
    /* Netze pruefen, Satz D */
    st->netD_bad = st->netD_pairs = 0;
    int *tmark = calloc(n, sizeof(int)); int ts = 0;
    for (long a = 0; a < ns; a++) {
        if (sol_len != q * q) fehler++;
        /* Ueberdeckung */
        char *cov = calloc(ncol, 1);
        for (int x = 0; x < q * q; x++) { int r = sols[a][x];
            for (int i = 0; i < q; i++) for (int j = i + 1; j < q; j++) cov[pid[om[res[r][i]] * q * q + om[res[r][j]]]]++; }
        for (int x = 0; x < ncol; x++) if (cov[x] != 1) fehler++;
        free(cov);
        for (int x = 0; x < q * q; x++) for (int y = x + 1; y < q * q; y++) {
            int r = sols[a][x], r2 = sols[a][y];
            int m = 0; for (int w = 0; w < W; w++) m += __builtin_popcountll(bs[(long)r * W + w] & bs[(long)r2 * W + w]);
            ts++; for (int i = 0; i < q; i++) tmark[tg[(long)r * q + i]] = ts;
            int ct = 0; for (int i = 0; i < q; i++) if (tmark[tg[(long)r2 * q + i]] == ts) ct++;
            st->netD_pairs++; if (ct != m) st->netD_bad++;
        }
    }
    /* Paare punktfremder Netze */
    st->cross_pairs = st->cross_C = st->cross_TT = st->cross_par = st->cross_touch = 0;
    st->sum_m = st->sum_m2 = st->sum_ct = st->sum_ct2 = st->maxm_cross = st->maxct_cross = 0;
    char *inA = calloc(P, 1);
    for (long a = 0; a < ns; a++) for (long b2 = a + 1; b2 < ns; b2++) {
        memset(inA, 0, P); for (int x = 0; x < q * q; x++) inA[sols[a][x]] = 1;
        int dis = 1; for (int x = 0; x < q * q; x++) if (inA[sols[b2][x]]) dis = 0;
        if (!dis) continue;
        st->cross_pairs++;
        for (int x = 0; x < q * q; x++) for (int y = 0; y < q * q; y++) {
            int r = sols[a][x], r2 = sols[b2][y];
            int m = 0; for (int w = 0; w < W; w++) m += __builtin_popcountll(bs[(long)r * W + w] & bs[(long)r2 * W + w]);
            ts++; for (int i = 0; i < q; i++) tmark[tg[(long)r * q + i]] = ts;
            int ct = 0; for (int i = 0; i < q; i++) if (tmark[tg[(long)r2 * q + i]] == ts) ct++;
            int th = 0; for (int i = 0; i < q; i++) if (res[r][i] == res[r2][i] && tg[(long)r * q + i] == tg[(long)r2 * q + i]) th++;
            st->sum_m += m; st->sum_m2 += m * (m - 1) / 2; st->sum_ct += ct; st->sum_ct2 += ct * (ct - 1) / 2;
            if (m > st->maxm_cross) st->maxm_cross = m;
            if (ct > st->maxct_cross) st->maxct_cross = ct;
            if (m >= 3) st->cross_C++;
            if (th && m >= 2) st->cross_TT++;
            if ((m - ct) & 1) st->cross_par++;
            st->cross_touch += th;
        }
    }
    if (verbose) {
        printf("Fahne V=%d b=%d: Parabeln %ld (q^2(q-1)=%d), Paare m=0..4: %ld %ld %ld %ld %ld, m>=3: %ld, max T(u,z) %ld,"
               " Beruehrpaare %ld, davon m>=2: %ld, Netze %ld",
               V, b, P, q * q * (q - 1), st->pairs_m[0], st->pairs_m[1], st->pairs_m[2], st->pairs_m[3], st->pairs_m[4],
               st->pU3, st->maxT, st->touch, st->touchbad, st->nets);
        if (st->nets) printf(" (geprueft %ld), Satz D: %ld von %ld Paaren mit ct != m", ns, st->netD_bad, st->netD_pairs);
        printf("\n");
        if (st->cross_pairs) {
            long N4 = st->cross_pairs * (long)q * q * q * q;
            printf("  Paare punktfremder Netze %ld: je Paar Summe m = %ld (q^4 = %d), Summe C(m,2) = %ld (q^3(q-1)/2 = %d),"
                   " Summe ct = %ld, Summe C(ct,2) = %ld, Beruehrtripel %ld (q^3 = %d)\n",
                   st->cross_pairs, st->sum_m / st->cross_pairs, q * q * q * q, st->sum_m2 / st->cross_pairs, q * q * q * (q - 1) / 2,
                   st->sum_ct / st->cross_pairs, st->sum_ct2 / st->cross_pairs, st->cross_touch / st->cross_pairs, q * q * q);
            printf("  ueber Kreuz: max m %ld, max ct %ld, Paare mit m>=3 (C verletzt) %ld, beruehrend mit m>=2 (TT verletzt) %ld,"
                   " m-ct ungerade %ld (von %ld Parabelpaaren)\n",
                   st->maxm_cross, st->maxct_cross, st->cross_C, st->cross_TT, st->cross_par, N4);
            if (st->sum_m % st->cross_pairs || st->sum_m2 % st->cross_pairs) fehler++;
        }
    }
    for (long a = 0; a < ns; a++) free(sols[a]);
    free(sols); free(sol_rows); free(inA); free(tmark); free(cols); free(pid); dlx_free(&d);
    free(Tc); free(bs); free(mark); free(tg); free(om);
}

/* ---------------------------------------------------------------- Modus lage */
typedef struct { long N, na, nb, nab, nv, layers, reg_a, reg_b, irr, mixed, r1nr2; } LStat;

static void lage(int V, int a, int b, LStat *st, int verbose) {
    int lines[64]; int s = lines_by_V(V, a, b, lines);
    if (s != q - 1) { fehler++; return; }
    zaehle(V, lines, s);
    long N = nres; memset(st, 0, sizeof *st); st->N = N;
    int *Ea = malloc(sizeof(int) * (N + 1)), *Eb = malloc(sizeof(int) * (N + 1));
    for (long r = 0; r < N; r++) {
        pruefe_bogen(V, res[r], s);
        int ca = 0, cb = 0; Ea[r] = Eb[r] = -1;
        for (int side = 0; side < 2; side++) {
            int l = side ? b : a;
            for (int j = 0; j < k; j++) {
                int A = L[l * k + j]; if (A == V) continue;
                int ok = 1;
                for (int x = 0; x < s && ok; x++) for (int y = x + 1; y < s && ok; y++) if (auf(A, J[(size_t)res[r][x] * n + res[r][y]])) ok = 0;
                if (ok) { if (side) { cb++; Eb[r] = A; } else { ca++; Ea[r] = A; } }
            }
        }
        if (q % 2 && q >= 5 && ca + cb > 1) fehler++;   /* Lemma 1 fuer ungerades q */
        if (ca && cb) st->nab++; else if (ca) st->na++; else if (cb) st->nb++; else st->nv++;
    }
    /* Schichten */
    int *om = malloc(sizeof(int) * n); for (int p = 0; p < n; p++) om[p] = -1;
    for (int i = 0; i < s; i++) for (int j = 0; j < q; j++) om[lin_pts[i * q + j]] = i * q + j;
    int M = s * q;
    int *pid = malloc(sizeof(int) * M * M); int c = 0;
    for (int o1 = 0; o1 < M; o1++) for (int o2 = 0; o2 < M; o2++) pid[o1 * M + o2] = (o1 / q != o2 / q && o1 < o2) ? c++ : -1;
    for (int o1 = 0; o1 < M; o1++) for (int o2 = 0; o2 < o1; o2++) pid[o1 * M + o2] = pid[o2 * M + o1];
    int ncol = c;
    DLX d; dlx_init(&d, ncol, (int)(N * s * (s - 1) / 2) + 1);
    int *cols = malloc(sizeof(int) * M);
    for (long r = 0; r < N; r++) {
        int m = 0;
        for (int i = 0; i < s; i++) for (int j = i + 1; j < s; j++) cols[m++] = pid[om[res[r][i]] * M + om[res[r][j]]];
        dlx_row(&d, (int)r, cols, m);
    }
    sol_rows = malloc(sizeof(int) * (q * q + 1)); n_sol = 0; sol_cap = 100000; sols = malloc(sizeof(int *) * (sol_cap + 1));
    dlx_search(&d, 0);
    st->layers = n_sol;
    long ns = n_sol < sol_cap ? n_sol : sol_cap;
    for (long t = 0; t < ns; t++) {
        if (sol_len != q * q) fehler++;
        int alla = 1, allb = 1, anyc = 0;
        for (int x = 0; x < q * q; x++) { int r = sols[t][x]; if (Ea[r] < 0) alla = 0; if (Eb[r] < 0) allb = 0; if (Ea[r] >= 0 || Eb[r] >= 0) anyc++; }
        int rega = 0, regb = 0;
        for (int side = 0; side < 2; side++) {
            int ok = side ? allb : alla;
            int *E = side ? Eb : Ea;
            for (int x = 0; x < q * q && ok; x++) for (int y = x + 1; y < q * q && ok; y++) {
                int r = sols[t][x], r2 = sols[t][y];
                if (E[r] != E[r2]) continue;
                for (int i = 0; i < s; i++) if (res[r][i] == res[r2][i]) ok = 0;
            }
            if (side) regb = ok; else rega = ok;
        }
        if (rega) st->reg_a++;
        if (regb) st->reg_b++;
        if (!rega && !regb) {
            st->irr++;
            if (anyc == q * q && !alla && !allb) st->mixed++;
            if (alla || allb) st->r1nr2++;
        }
    }
    if (verbose)
        printf("Lage V=%d a=%d b=%d: Boegen %ld (a %ld, b %ld, a und b %ld, vollstaendig %ld), Schichten %ld"
               " (a-regulaer %ld, b-regulaer %ld, nicht regulaer %ld)\n",
               V, a, b, N, st->na, st->nb, st->nab, st->nv, st->layers, st->reg_a, st->reg_b, st->irr);
    for (long t = 0; t < ns; t++) free(sols[t]);
    free(sols); free(sol_rows); free(cols); free(pid); dlx_free(&d); free(om); free(Ea); free(Eb);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "Aufruf siehe Kopf\n"); return 1; }
    lies(argv[1]);
    blk = calloc(n, sizeof(int)); cur = calloc(64, sizeof(int)); used = calloc(64, sizeof(int)); lin_pts = malloc(sizeof(int) * 64 * q);
    if (!strcmp(argv[2], "datei")) {      /* fahne <ebene> datei <V> <b> <parabeldatei> */
        vorgabe = argv[5];
        PStat st; parab(atoi(argv[3]), atoi(argv[4]), &st, 1, 200);
    } else if (!strcmp(argv[2], "parab")) {
        int netcap = 200;
        if (strcmp(argv[3], "alle")) {
            PStat st; parab(atoi(argv[3]), atoi(argv[4]), &st, 1, netcap);
        } else {
            /* Zusammenfassung ueber alle Fahnen: Signatur (P, max m, max T, Beruehrpaare m>=2, Netze) */
            long nf = 0, Pmin = 1L << 60, Pmax = 0, Tmax = 0, mmax = 0, u3 = 0, bad = 0, nets = 0, over = 0, Pover = 0;
            typedef struct { long P, mm, T, tb, nets, cnt; } Sig;
            Sig sig[4096]; int nsig = 0;
            for (int V = 0; V < n; V++) for (int j = 0; j < k; j++) {
                int b = PL[V * k + j]; PStat st; parab(V, b, &st, 0, 0);
                nf++;
                long mm = 0; for (int x = 7; x >= 0; x--) if (st.pairs_m[x]) { mm = x; break; }
                if (st.P < Pmin) Pmin = st.P;
                if (st.P > Pmax) Pmax = st.P;
                if (st.maxT > Tmax) Tmax = st.maxT;
                if (mm > mmax) mmax = mm;
                if (st.pU3) u3++;
                if (st.touchbad) bad++;
                if (st.maxT > q - 1) over++;
                if (st.P > (long)q * q * (q - 1)) Pover++;
                nets += st.nets;
                int f = -1;
                for (int x = 0; x < nsig; x++) if (sig[x].P == st.P && sig[x].mm == mm && sig[x].T == st.maxT && sig[x].tb == st.touchbad && sig[x].nets == st.nets) f = x;
                if (f < 0 && nsig < 4096) { f = nsig++; sig[f] = (Sig){st.P, mm, st.maxT, st.touchbad, st.nets, 0}; }
                if (f >= 0) sig[f].cnt++;
            }
            printf("alle %ld Fahnen: Parabeln je Fahne %ld..%ld (q^2(q-1) = %d; ueberschritten an %ld Fahnen),"
                   " max m %ld (Fahnen mit m>=3: %ld), max T(u,z) %ld (> q-1 an %ld Fahnen),"
                   " Fahnen mit Beruehrpaar m>=2: %ld, Netze insgesamt %ld\n",
                   nf, Pmin, Pmax, q * q * (q - 1), Pover, mmax, u3, Tmax, over, bad, nets);
            printf("  Signaturen (Parabeln, max m, max T, Beruehrpaare mit m>=2, Netze: Zahl der Fahnen):\n");
            for (int x = 0; x < nsig; x++)
                printf("    (%ld, %ld, %ld, %ld, %ld): %ld\n", sig[x].P, sig[x].mm, sig[x].T, sig[x].tb, sig[x].nets, sig[x].cnt);
        }
    } else if (!strcmp(argv[2], "lage")) {
        if (strcmp(argv[3], "alle")) {
            LStat st; lage(atoi(argv[3]), atoi(argv[4]), atoi(argv[5]), &st, 1);
        } else {
            long nl = 0, N = 0, Nmax = 0, nv = 0, lv = 0, lay = 0, ra = 0, rb = 0, ir = 0, mix = 0, r1 = 0, lwith = 0;
            for (int V = 0; V < n; V++) for (int i = 0; i < k; i++) for (int j = i + 1; j < k; j++) {
                LStat st; lage(V, PL[V * k + i], PL[V * k + j], &st, 0);
                nl++; N += st.N; if (st.N > Nmax) Nmax = st.N; nv += st.nv; if (st.nv) lv++;
                lay += st.layers; ra += st.reg_a; rb += st.reg_b; ir += st.irr; mix += st.mixed; r1 += st.r1nr2;
                if (st.layers) lwith++;
            }
            printf("alle %ld Lagen: Boegen der Form %ld (max %ld je Lage), vollstaendige q-Boegen %ld (in %ld Lagen),"
                   " Schichten %ld (in %ld Lagen; regulaer %ld, nicht regulaer %ld, davon gemischt %ld, R1 ohne R2 %ld)\n",
                   nl, N, Nmax, nv, lv, lay, lwith, ra + rb, ir, mix, r1);
        }
    }
    printf("Fehler %ld\n", fehler);
    return fehler != 0;
}
