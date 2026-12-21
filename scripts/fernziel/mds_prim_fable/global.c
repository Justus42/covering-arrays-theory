/* global.c -- Alle 3-dimensionalen MDS-Codes (|P|+1, q^3, |P|-1)_q, die eine feste desarguessche
 * Ableitung N (alle Geraden y = mx + k ueber P) enthalten.
 *
 * Aufruf: ./global q m [knotenlimit]
 *
 * Zeilen der exakten Ueberdeckung: alle Graphboegen ueber P (Funktionen P -> F_q ohne drei
 * kollineare Graphpunkte). Spalten: nichtkollineare Punkttripel in drei verschiedenen Spalten von P.
 * Lineare Loesungen sind genau die Bahnen der Gruppe Gamma_V (Ordnung (q-1) q^2) auf den Boegen.
 * R(q, P) gilt genau dann, wenn Loesungen = Boegen / ((q-1) q^2). Nur Standardbibliothek. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int q, m, r;
static int inv[64];
static int P[64], Z[64];
static long long node_limit = 2000000000LL, nodes;
static int aborted;

/* ---------- PGL(2,q) auf PG(1,q) = {0..q-1, q = unendlich} ---------- */
static int moeb(int a, int b, int c, int d, int x) {
    int num, den;
    if (x == q) { num = a; den = c; }
    else { num = (a * x + b) % q; den = (c * x + d) % q; }
    if (den == 0) return q;
    return num * inv[den] % q;
}

typedef struct { unsigned zc, pr; } key_t2;
static key_t2 *seen; static int nseen, capseen;

static key_t2 canon(unsigned zc, unsigned pr) {
    key_t2 best = { 0xffffffffu, 0xffffffffu };
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++)
    for (int c = 0; c < 2; c++) for (int d = 0; d < q; d++) {
        /* Vertreter bis auf Skalar: (c, d) = (1, d) oder (0, 1) */
        if (c == 0 && d != 1) continue;
        if ((a * d - b * c) % q == 0) continue;
        unsigned z2 = 0, p2 = 0;
        for (int x = 0; x <= q; x++) {
            if (zc >> x & 1) z2 |= 1u << moeb(a, b, c, d, x);
            if (pr >> x & 1) p2 |= 1u << moeb(a, b, c, d, x);
        }
        if (z2 < best.zc || (z2 == best.zc && p2 < best.pr)) { best.zc = z2; best.pr = p2; }
    }
    return best;
}
static int is_new(key_t2 k) {
    for (int i = 0; i < nseen; i++) if (seen[i].zc == k.zc && seen[i].pr == k.pr) return 0;
    if (nseen == capseen) { capseen = capseen ? 2 * capseen : 1024; seen = realloc(seen, capseen * sizeof *seen); }
    seen[nseen++] = k; return 1;
}


static int *arcs; static long narcs, caparcs;
static int cur[64];

static void arc_dfs(int j) {
    if (j == m) {
        if (narcs == caparcs) { caparcs = caparcs ? 2 * caparcs : 4096; arcs = realloc(arcs, caparcs * m * sizeof(int)); }
        memcpy(arcs + narcs * m, cur, m * sizeof(int)); narcs++; return;
    }
    int xc = P[j];
    for (int y = 0; y < q; y++) {
        int ok = 1;
        for (int a = 0; a < j && ok; a++) for (int b = a + 1; b < j; b++) {
            int l = ((cur[b] - cur[a] + q) % q) * ((xc - P[a] + q) % q) % q;
            int rr = ((y - cur[a] + q) % q) * ((P[b] - P[a] + q) % q) % q;
            if (l == rr) { ok = 0; break; }
        }
        if (ok) { cur[j] = y; arc_dfs(j + 1); }
    }
}

static int *L, *R, *U, *D, *Cc, *S;
static long long nsol;
static void cover(int c) {
    L[R[c]] = L[c]; R[L[c]] = R[c];
    for (int i = D[c]; i != c; i = D[i]) for (int j = R[i]; j != i; j = R[j]) { U[D[j]] = U[j]; D[U[j]] = D[j]; S[Cc[j]]--; }
}
static void uncover(int c) {
    for (int i = U[c]; i != c; i = U[i]) for (int j = L[i]; j != i; j = L[j]) { S[Cc[j]]++; U[D[j]] = j; D[U[j]] = j; }
    L[R[c]] = c; R[L[c]] = c;
}
static void search(void) {
    if (aborted) return;
    if (++nodes > node_limit) { aborted = 1; return; }
    if (R[0] == 0) { nsol++; return; }
    int c = R[0], best = S[c];
    for (int j = R[c]; j != 0 && best > 1; j = R[j]) if (S[j] < best) { best = S[j]; c = j; }
    if (best == 0) return;
    cover(c);
    for (int i = D[c]; i != c; i = D[i]) {
        for (int j = R[i]; j != i; j = R[j]) cover(Cc[j]);
        search();
        for (int j = L[i]; j != i; j = L[j]) uncover(Cc[j]);
    }
    uncover(c);
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "Aufruf: %s q m [knotenlimit]\n", argv[0]); return 2; }
    q = atoi(argv[1]); m = atoi(argv[2]); if (argc > 3) node_limit = atoll(argv[3]);
    r = q + 1 - m;
    if (q > 31 || m < 5 || m > q) { fprintf(stderr, "Parameter ausserhalb des Bereichs\n"); return 2; }
    for (int a = 1; a < q; a++) for (int b = 1; b < q; b++) if (a * b % q == 1) inv[a] = b;
    printf("q = %d, |P| = %d, Codes (%d, %d^3, %d), r = %d\n", q, m, m + 1, q, m - 1, r);
    int classes = 0, lin = 0, nonlin = 0, open = 0;
    int ntr = m * (m - 1) * (m - 2) / 6, q3 = q * q * q;
    int *colid = malloc((size_t)ntr * q3 * sizeof(int));
    for (unsigned zm = 0; zm < (1u << q); zm++) {
        if (__builtin_popcount(zm) != r - 1) continue;
        if (!is_new(canon(zm | (1u << q), 0))) continue;
        classes++;
        int np = 0, nz = 0;
        for (int x = 0; x < q; x++) { if (zm >> x & 1) Z[nz++] = x; else P[np++] = x; }
        narcs = 0; arc_dfs(0);
        int ncol = 0, t = 0;
        for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) for (int c = b + 1; c < m; c++, t++)
            for (int v = 0; v < q3; v++) {
                int ya = v / (q * q), yb = v / q % q, yc = v % q;
                int l = ((yb - ya + q) % q) * ((P[c] - P[a] + q) % q) % q;
                int rr = ((yc - ya + q) % q) * ((P[b] - P[a] + q) % q) % q;
                colid[t * q3 + v] = (l == rr) ? 0 : ++ncol;
            }
        long nn = 1 + ncol + narcs * (long)ntr;
        L = realloc(L, nn * sizeof(int)); R = realloc(R, nn * sizeof(int)); U = realloc(U, nn * sizeof(int));
        D = realloc(D, nn * sizeof(int)); Cc = realloc(Cc, nn * sizeof(int)); S = realloc(S, (ncol + 1) * sizeof(int));
        for (int c = 0; c <= ncol; c++) { L[c] = c ? c - 1 : ncol; R[c] = c == ncol ? 0 : c + 1; U[c] = D[c] = c; Cc[c] = c; S[c] = 0; }
        int p = ncol + 1;
        for (long ai = 0; ai < narcs; ai++) {
            int first = p, *f = arcs + ai * m; t = 0;
            for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) for (int c = b + 1; c < m; c++, t++) {
                int col = colid[t * q3 + f[a] * q * q + f[b] * q + f[c]];
                Cc[p] = col; U[p] = U[col]; D[p] = col; D[U[col]] = p; U[col] = p; S[col]++;
                L[p] = (p == first) ? p : p - 1; R[p] = first;
                if (p > first) R[p - 1] = p;
                L[first] = p; p++;
            }
        }
        nsol = 0; nodes = 0; aborted = 0;
        search();
        long long orbits = narcs / ((long long)(q - 1) * q * q);
        printf("  Klasse %d: Z = {", classes);
        for (int s = 0; s < nz; s++) printf("%s%d", s ? "," : "", Z[s]);
        printf("}: Boegen %ld = %lld Bahnen, Spalten %d, Loesungen %lld%s, Knoten %lld -> %s\n", narcs, orbits, ncol, nsol,
               aborted ? "+ (abgebrochen)" : "", nodes,
               nsol > orbits ? "NICHTLINEARE LOESUNG" : aborted ? "offen" : "alle linear");
        fflush(stdout);
        if (nsol > orbits) nonlin++; else if (aborted) open++; else lin++;
    }
    printf("Summe q = %d, |P| = %d: %d Klassen von P; alle Codes linear: %d, mit nichtlinearer Loesung: %d, offen: %d\n",
           q, m, classes, lin, nonlin, open);
    return 0;
}
